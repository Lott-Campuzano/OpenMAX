#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OpenVisual - puente entre Max for Live y el motor OpenCV.

Este modulo se importa desde el objeto [python] del dispositivo OpenVisual.
Expone:
  * control_default()      - valores por defecto del visual
  * escribir_control / leer_control - archivo JSON compartido
  * Bridge                 - aplica cambios de la interfaz, lanza/detiene el
                             motor OpenCV y sincroniza el tiempo de transporte

El dispositivo Max escribe los valores de la interfaz en
devices/openvisual_control.json (llamando a apply/launch/stop desde [python]),
y el motor OpenCV (openvisual_engine.py) lee ese JSON y renderiza el visual.
"""

import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # OpenCreativa
DEVICES = os.path.join(ROOT, "devices")
CONTROL_DEFAULT_PATH = os.path.join(DEVICES, "openvisual_control.json")
ENGINE_PATH = os.path.join(ROOT, "src", "openvisual_engine.py")
PYTHON_EXE = sys.executable

COLOR_DEFECTO = [255, 255, 255]


def control_default():
    return {
        "version": 1,
        "running": False,
        "modo": "letras",            # letras | svg | auto
        "lyrics_path": "",
        "svg_path": "",
        "color": list(COLOR_DEFECTO),  # RGB
        "duracion": 180.0,
        "fps": 30,
        "time": 0.0,
        "output": "",
        "effects": {
            "grain": False, "grain_amt": 0.15,
            "chromatic": False, "chromatic_amt": 3.0,
            "fisheye": False, "fisheye_amt": 0.6,
            "gaussian": False, "gaussian_amt": 4.0,
        },
    }


def leer_control(path=CONTROL_DEFAULT_PATH):
    if not os.path.exists(path):
        return control_default()
    try:
        with open(path, "r", encoding="utf-8") as f:
            datos = json.load(f)
        base = control_default()
        base.update(datos)
        if isinstance(datos.get("effects"), dict):
            base["effects"].update(datos["effects"])
        return base
    except Exception:
        return control_default()


def escribir_control(datos, path=CONTROL_DEFAULT_PATH):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=1)
    os.replace(tmp, path)


class Bridge:
    def __init__(self, control_path=CONTROL_DEFAULT_PATH,
                 engine_path=ENGINE_PATH, python_exe=PYTHON_EXE):
        self.control_path = control_path
        self.engine_path = engine_path
        self.python_exe = python_exe
        self.proc = None
        # escribe los valores por defecto al arrancar el dispositivo
        escribir_control(control_default(), self.control_path)

    def apply(self, state, name, args):
        """Aplica un cambio de parametro proveniente de la interfaz de Max."""
        if not args:
            return
        valor = args[0]
        try:
            if isinstance(valor, str):
                valor = valor.strip()
        except Exception:
            pass

        if name == "set_mode":
            # Nota de agente: corregido por Antigravity (Google DeepMind · Gemini)
            # live.menu envia indice 0/1/2 o texto de etiqueta; normalizamos a letras|auto|svg.
            s = str(valor).strip().lower()
            if s in ("0", "letras") or "marcadas" in s:
                state["modo"] = "letras"
            elif s in ("1", "auto") or "auto" in s or "plano" in s:
                state["modo"] = "auto"
            elif s in ("2", "svg") or "svg" in s:
                state["modo"] = "svg"
            else:
                state["modo"] = "letras"
        elif name == "set_lyrics":
            state["lyrics_path"] = str(valor)
        elif name == "set_svg":
            state["svg_path"] = str(valor)
        elif name == "set_r":
            state["color"][0] = int(float(valor))
        elif name == "set_g":
            state["color"][1] = int(float(valor))
        elif name == "set_b":
            state["color"][2] = int(float(valor))
        elif name == "set_grain":
            state["effects"]["grain"] = bool(int(float(valor)))
        elif name == "set_grain_amt":
            state["effects"]["grain_amt"] = float(valor) / 100.0
        elif name == "set_chromatic":
            state["effects"]["chromatic"] = bool(int(float(valor)))
        elif name == "set_chromatic_amt":
            state["effects"]["chromatic_amt"] = float(valor)
        elif name == "set_fisheye":
            state["effects"]["fisheye"] = bool(int(float(valor)))
        elif name == "set_fisheye_amt":
            state["effects"]["fisheye_amt"] = float(valor) / 100.0
        elif name == "set_gaussian":
            state["effects"]["gaussian"] = bool(int(float(valor)))
        elif name == "set_gaussian_amt":
            state["effects"]["gaussian_amt"] = float(valor)
        elif name == "set_duracion":
            state["duracion"] = float(valor)

    def launch(self, state):
        state["running"] = True
        escribir_control(state, self.control_path)
        if self.proc is not None:
            try:
                self.proc.terminate()
            except Exception:
                pass
        self.proc = subprocess.Popen(
            [self.python_exe, self.engine_path, "--control", self.control_path],
            cwd=ROOT,
        )

    def stop(self, state):
        state["running"] = False
        escribir_control(state, self.control_path)
        if self.proc is not None:
            try:
                self.proc.terminate()
                self.proc.wait(timeout=3)
            except Exception:
                try:
                    self.proc.kill()
                except Exception:
                    pass
            self.proc = None
