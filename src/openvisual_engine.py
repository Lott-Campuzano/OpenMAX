#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OpenVisual - motor de síntesis de video para letras (OpenCV).

Genera visuales de video en tiempo real para canciones:
  * Lee un archivo de texto con marcas de tiempo (LRC "[mm:ss] texto"
    o "MM:SS texto") y muestra la linea activa segun el tiempo de reproduccion.
  * Si el archivo de texto NO tiene marcas, las reparte automaticamente
    a lo largo de la duracion (modo auto).
  * Soporta un archivo SVG como fondo/grafica para canciones SIN letra.
  * Aplica efectos de video con OpenCV: grano, aberracion cromatica,
    deformacion ojo de pez y desenfoque gaussiano.
  * Se controla mediante el archivo JSON "openvisual_control.json" que
    escribe el dispositivo Max for Live (OpenVisual), asi el artista
    controla todo desde Ableton Live sin salir del set.

Uso standalone (para probar sin Ableton):
    py -3.13 src/openvisual_engine.py --lyrics letras.txt --duracion 120 --output salida.mp4
"""

import argparse
import json
import os
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

import cv2
import numpy as np

# ---------------------------------------------------------------------------
# Constantes
# ---------------------------------------------------------------------------
W, H = 1280, 720                 # resolucion del visual
FPS = 30
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # carpeta OpenCreativa
DEVICES = os.path.join(ROOT, "devices")
DEFAULT_CONTROL = os.path.join(DEVICES, "openvisual_control.json")
COLOR_DEFECTO = (255, 255, 255)  # blanco en RGB (el motor convierte a BGR)

# ---------------------------------------------------------------------------
# Utilidades de color y dibujo
# ---------------------------------------------------------------------------

def hex_to_bgr(hex_color):
    """Convierte '#RRGGBB' o 'RRGGBB' a tupla BGR de OpenCV."""
    h = hex_color.lstrip("#")
    if len(h) != 6:
        h = "FFFFFF"
    r = int(h[0:2], 16); g = int(h[2:4], 16); b = int(h[4:6], 16)
    return (b, g, r)


def rgb_to_bgr(rgb):
    r, g, b = rgb
    return (int(b), int(g), int(r))


def texto_centrado(frame, texto, y, color_bgr, escala=1.6, grosor=3,
                   fuente=cv2.FONT_HERSHEY_SIMPLEX):
    """Dibuja texto centrado horizontalmente."""
    if not texto:
        return frame
    (tw, th), _ = cv2.getTextSize(texto, fuente, escala, grosor)
    x = max(0, (W - tw) // 2)
    cv2.putText(frame, texto, (x, y), fuente, escala, color_bgr, grosor,
                cv2.LINE_AA)
    return frame


# ---------------------------------------------------------------------------
# Efectos de video (OpenCV)
# ---------------------------------------------------------------------------

def aplicar_grano(frame, intensidad):
    """Anea ruido gaussiano proporcional a intensidad (0..1)."""
    if intensidad <= 0:
        return frame
    ruido = np.random.normal(0, intensidad * 40, frame.shape).astype(np.float32)
    salida = frame.astype(np.float32) + ruido
    return np.clip(salida, 0, 255).astype(np.uint8)


def aplicar_aberracion_cromatica(frame, cantidad):
    """
    Desplaza los canales rojo y azul en direcciones opuestas para simular
    aberracion cromatica. cantidad en pixeles (0..~10).
    """
    if cantidad <= 0:
        return frame
    c = int(round(cantidad))
    b, g, r = cv2.split(frame)
    # desplazar rojo a la derecha, azul a la izquierda
    r = np.roll(r, c, axis=1); r[:, :c] = r[:, c:c + 1] if c else r[:, :c]
    b = np.roll(b, -c, axis=1); b[:, -c:] = b[:, -c - 1:-c] if c else b[:, -c:]
    return cv2.merge([b, g, r])


def _mapa_fisheye(cantidad):
    """Genera mapas de remap para deformacion ojo de pez (barril)."""
    cantidad = float(cantidad)
    if cantidad <= 0:
        return None
    xs, ys = np.meshgrid(np.arange(W), np.arange(H))
    xn = (xs - W / 2) / (W / 2)
    yn = (ys - H / 2) / (H / 2)
    r = np.sqrt(xn ** 2 + yn ** 2)
    # factor de barril: cuanto mas lejos del centro, mas distorsion
    factor = 1 + cantidad * (r ** 2)
    factor = np.clip(factor, 0.1, 5.0)
    xd = (xn * factor) * (W / 2) + W / 2
    yd = (yn * factor) * (H / 2) + H / 2
    map_x = xd.astype(np.float32)
    map_y = yd.astype(np.float32)
    return map_x, map_y


def aplicar_ojo_de_pez(frame, cantidad):
    if cantidad <= 0:
        return frame
    mapa = _mapa_fisheye(cantidad)
    if mapa is None:
        return frame
    return cv2.remap(frame, mapa[0], mapa[1], cv2.INTER_LINEAR,
                     borderMode=cv2.BORDER_REFLECT)


def aplicar_desenfoque_gaussiano(frame, cantidad):
    """cantidad: radio del desenfoque (0..~25)."""
    if cantidad <= 0:
        return frame
    k = int(round(cantidad)) * 2 + 1   # impar
    return cv2.GaussianBlur(frame, (k, k), 0)


def aplicar_efectos(frame, fx, color_bgr):
    """Aplica todos los efectos activos en orden."""
    if fx.get("grain"):
        frame = aplicar_grano(frame, fx.get("grain_amt", 0.15))
    if fx.get("chromatic"):
        frame = aplicar_aberracion_cromatica(frame, fx.get("chromatic_amt", 3.0))
    if fx.get("fisheye"):
        frame = aplicar_ojo_de_pez(frame, fx.get("fisheye_amt", 0.6))
    if fx.get("gaussian"):
        frame = aplicar_desenfoque_gaussiano(frame, fx.get("gaussian_amt", 4.0))
    return frame


# ---------------------------------------------------------------------------
# Lectura de letras y SVG
# ---------------------------------------------------------------------------

def parsear_texto_tiempo(linea):
    """
    Devuelve (segundos, texto) o (None, texto).
    Soporta: [mm:ss], [mm:ss.ms], MM:SS texto.
    """
    linea = linea.strip()
    if not linea:
        return None, ""
    m = re.match(r"^\[(\d+):(\d{2})(?:\.(\d+))?\]\s*(.*)$", linea)
    if m:
        mins = int(m.group(1)); segs = int(m.group(2))
        ms = m.group(3)
        segundos = mins * 60 + segs
        if ms:
            segundos += int(ms) / (10 ** len(ms))
        return segundos, m.group(4).strip()
    m = re.match(r"^(\d+):(\d{2})\s+(.*)$", linea)
    if m:
        return int(m.group(1)) * 60 + int(m.group(2)), m.group(3).strip()
    return None, linea


def leer_letras(path):
    """Lee archivo de letras. Devuelve lista de (segundos_o_None, texto)."""
    entradas = []
    if not path or not os.path.exists(path):
        return entradas
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for linea in f:
            seg, txt = parsear_texto_tiempo(linea)
            if txt:
                entradas.append((seg, txt))
    return entradas


def marcas_automaticas(entradas, duracion):
    """Si ninguna entrada tiene marca, reparte las lineas uniformemente."""
    if not entradas:
        return []
    if any(seg is not None for seg, _ in entradas):
        return entradas
    n = len(entradas)
    paso = duracion / max(n, 1)
    return [(i * paso, txt) for i, (_, txt) in enumerate(entradas)]


def letra_activa(entradas, t):
    """Devuelve el texto de la letra activa en el tiempo t (segundos)."""
    activa = ""
    for seg, txt in entradas:
        if seg is None:
            continue
        if seg <= t:
            activa = txt
        else:
            break
    return activa


def extraer_texto_svg(path):
    """
    Extrae elementos <text> de un SVG (x, y, fill, contenido) para usarlos
    como grafica de fondo en canciones sin letra.
    """
    items = []
    if not path or not os.path.exists(path):
        return items
    try:
        tree = ET.parse(path)
        root = tree.getroot()
        ns = "{http://www.w3.org/2000/svg}"
        for el in root.iter(ns + "text"):
            contenido = "".join(el.itertext()).strip()
            if not contenido:
                continue
            x = float(el.get("x", "50"))
            y = float(el.get("y", "60"))
            fill = el.get("fill", "#FFFFFF")
            items.append({"x": x, "y": y, "fill": fill, "texto": contenido})
    except Exception:
        # fallback: regex simple si el XML falla
        try:
            with open(path, "r", encoding="utf-8", errors="replace") as f:
                data = f.read()
            for m in re.finditer(
                r'<text\b[^>]*x="([\d.]+)"[^>]*y="([\d.]+)"[^>]*>(.*?)</text>',
                data, re.S | re.I):
                x = float(m.group(1)); y = float(m.group(2))
                texto = re.sub(r"<[^>]+>", "", m.group(3)).strip()
                fill_m = re.search(r'fill="([^"]+)"', m.group(0))
                fill = fill_m.group(1) if fill_m else "#FFFFFF"
                if texto:
                    items.append({"x": x, "y": y, "fill": fill, "texto": texto})
        except Exception:
            pass
    return items


def dibujar_svg(frame, items, escala_x=1.0, escala_y=1.0):
    """Dibuja los textos extraidos del SVG sobre el frame."""
    for it in items:
        x = int(it["x"] * escala_x)
        y = int(it["y"] * escala_y)
        color = hex_to_bgr(it["fill"])
        cv2.putText(frame, it["texto"], (x, y), cv2.FONT_HERSHEY_SIMPLEX,
                    1.0, color, 2, cv2.LINE_AA)
    return frame


# ---------------------------------------------------------------------------
# Generacion de un frame
# ---------------------------------------------------------------------------

def generar_frame(t, modo, letras, svg_items, color_rgb, fx, duracion):
    """Construye el frame (BGR) para el instante t."""
    frame = np.zeros((H, W, 3), dtype=np.uint8)

    color_bgr = rgb_to_bgr(color_rgb)

    if modo == "svg" and svg_items:
        dibujar_svg(frame, svg_items, W / 1000.0, H / 1000.0)
        return aplicar_efectos(frame, fx, color_bgr)

    if modo in ("letras", "auto"):
        texto = letra_activa(letras, t)
        if texto:
            texto_centrado(frame, texto, int(H * 0.5), color_bgr, escala=1.8)
        else:
            texto_centrado(frame, "OpenVisual - sin letra", int(H * 0.5),
                           color_bgr, escala=1.2)
        # marca de tiempo actual en esquina
        cv2.putText(frame, "%.2f s" % t, (20, H - 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (120, 120, 120), 2)
        return aplicar_efectos(frame, fx, color_bgr)

    return aplicar_efectos(frame, fx, color_bgr)


# ---------------------------------------------------------------------------
# Archivo de control compartido con Max for Live
# ---------------------------------------------------------------------------

def control_default():
    return {
        "version": 1,
        "running": False,
        "modo": "letras",            # letras | svg | auto
        "lyrics_path": "",
        "svg_path": "",
        "color": [255, 255, 255],    # RGB
        "duracion": 180.0,           # segundos para modo auto
        "fps": FPS,
        "time": 0.0,                 # tiempo de reproduccion actual (segun el set)
        "output": "",                # ruta para grabar video (vacío = solo preview)
        "effects": {
            "grain": False,
            "grain_amt": 0.15,
            "chromatic": False,
            "chromatic_amt": 3.0,
            "fisheye": False,
            "fisheye_amt": 0.6,
            "gaussian": False,
            "gaussian_amt": 4.0,
        },
    }


def leer_control(path=DEFAULT_CONTROL):
    if not os.path.exists(path):
        return control_default()
    try:
        with open(path, "r", encoding="utf-8") as f:
            datos = json.load(f)
        base = control_default()
        base.update(datos)
        if "effects" in datos:
            base["effects"].update(datos["effects"])
        return base
    except Exception:
        return control_default()


def escribir_control(datos, path=DEFAULT_CONTROL):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=1)
    os.replace(tmp, path)


# ---------------------------------------------------------------------------
# Motor principal
# ---------------------------------------------------------------------------

class OpenVisualEngine:
    def __init__(self, control_path=DEFAULT_CONTROL, ventana=True):
        self.control_path = control_path
        self.ventana = ventana
        self.cap_salida = None
        self.proceso = None
        self.t_inicio = time.time()

    def iniciar_grabacion(self, output_path):
        if self.cap_salida is not None:
            return
        cuatrocc = cv2.VideoWriter_fourcc(*"mp4v")
        self.cap_salida = cv2.VideoWriter(output_path, cuatrocc, FPS, (W, H))

    def detener_grabacion(self):
        if self.cap_salida is not None:
            self.cap_salida.release()
            self.cap_salida = None

    def bucle(self, una_vez=False):
        """Bucle principal. Lee control, renderiza y muestra/escribe frame."""
        os.makedirs(os.path.dirname(self.control_path), exist_ok=True)
        nombre_ventana = "OpenVisual"
        if self.ventana:
            cv2.namedWindow(nombre_ventana, cv2.WINDOW_NORMAL)
            cv2.resizeWindow(nombre_ventana, W, H)

        letras = []
        svg_items = []
        modo_actual = "letras"
        lyrics_mtime = None
        svg_mtime = None

        while True:
            ctrl = leer_control(self.control_path)
            running = bool(ctrl.get("running", False))
            if not running:
                if self.ventana:
                    cv2.destroyWindow(nombre_ventana)
                self.detener_grabacion()
                if una_vez:
                    break
                time.sleep(0.25)
                continue

            modo = ctrl.get("modo", "letras")
            color = tuple(ctrl.get("color", COLOR_DEFECTO))
            fx = ctrl.get("effects", {})
            t = float(ctrl.get("time", 0.0))
            duracion = float(ctrl.get("duracion", 180.0))
            output = ctrl.get("output", "")

            # recargar letras/SVG si cambiaron de archivo
            lp = ctrl.get("lyrics_path", "") or ""
            sp = ctrl.get("svg_path", "") or ""

            if modo in ("letras", "auto") and lp:
                mt = os.path.getmtime(lp) if os.path.exists(lp) else None
                if mt != lyrics_mtime:
                    letras = leer_letras(lp)
                    if modo == "auto":
                        letras = marcas_automaticas(letras, duracion)
                    lyrics_mtime = mt
            else:
                letras = []
                lyrics_mtime = None

            if modo == "svg" and sp:
                mt = os.path.getmtime(sp) if os.path.exists(sp) else None
                if mt != svg_mtime:
                    svg_items = extraer_texto_svg(sp)
                    svg_mtime = mt
            else:
                svg_items = []
                svg_mtime = None

            frame = generar_frame(t, modo, letras, svg_items, color, fx, duracion)

            if output:
                self.iniciar_grabacion(output)
                self.cap_salida.write(frame)
            else:
                self.detener_grabacion()

            if self.ventana:
                cv2.imshow(nombre_ventana, frame)
                tecla = cv2.waitKey(max(1, int(1000 / FPS))) & 0xFF
                if tecla in (27, ord("q")):  # ESC o q
                    escribir_control({**ctrl, "running": False}, self.control_path)
                    break

            if una_vez:
                break

        self.detener_grabacion()
        if self.ventana:
            cv2.destroyAllWindows()


def main():
    parser = argparse.ArgumentParser(description="OpenVisual motor OpenCV")
    parser.add_argument("--lyrics", default="", help="archivo de letras con marcas de tiempo")
    parser.add_argument("--svg", default="", help="archivo SVG para canciones sin letra")
    parser.add_argument("--color", default="255,255,255",
                        help="color R,G,B (ej. 255,100,50)")
    parser.add_argument("--duracion", type=float, default=180.0,
                        help="duracion en segundos para modo auto")
    parser.add_argument("--fps", type=int, default=FPS)
    parser.add_argument("--output", default="",
                        help="ruta MP4 para grabar el video (vacío = solo preview)")
    parser.add_argument("--control", default=DEFAULT_CONTROL,
                        help="archivo JSON de control compartido con Max")
    parser.add_argument("--no-window", action="store_true",
                        help="no mostrar ventana de preview")
    parser.add_argument("--effects", default="",
                        help="efectos activos separados por comas: grain,chromatic,fisheye,gaussian")
    parser.add_argument("--time", type=float, default=0.0,
                        help="tiempo inicial en segundos")
    args = parser.parse_args()

    color = tuple(int(x) for x in args.color.split(","))
    fx = {
        "grain": "grain" in args.effects,
        "grain_amt": 0.15,
        "chromatic": "chromatic" in args.effects,
        "chromatic_amt": 3.0,
        "fisheye": "fisheye" in args.effects,
        "fisheye_amt": 0.6,
        "gaussian": "gaussian" in args.effects,
        "gaussian_amt": 4.0,
    }

    escribir_control({
        "running": True,
        "modo": "svg" if args.svg else ("auto" if args.lyrics else "letras"),
        "lyrics_path": args.lyrics,
        "svg_path": args.svg,
        "color": list(color),
        "duracion": args.duracion,
        "fps": args.fps,
        "time": args.time,
        "output": args.output,
        "effects": fx,
    }, args.control)

    motor = OpenVisualEngine(control_path=args.control, ventana=not args.no_window)
    motor.bucle(una_vez=bool(args.output))


if __name__ == "__main__":
    main()
