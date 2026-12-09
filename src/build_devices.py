#!/usr/bin/env python3
"""Genera los tres dispositivos .amxd de OpenCreativa usando py2max.

Ejecutar con:  py -3.13 build_devices.py
"""
import os
import sys
import json

from py2max import Patcher, Box
from py2max.m4l import write_amxd, add_to_presentation, read_amxd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEV = os.path.join(ROOT, "devices")
os.makedirs(DEV, exist_ok=True)


# --------------------------------------------------------------------------
# helpers de interfaz
# --------------------------------------------------------------------------
def ui(p, *, maxclass, longname, valueof, numoutlets, outlettype,
       rect, pres, comment=None, crect=None, **extra):
    """Crea un objeto de interfaz con su parametro de Live y lo pone en presentation."""
    v = {
        "parameter_linknames": 1,
        "parameter_longname": longname,
        "parameter_shortname": longname,
    }
    v.update(valueof)
    box = Box(
        maxclass=maxclass,
        numinlets=1,
        numoutlets=numoutlets,
        id=p.get_id(maxclass),
        outlettype=list(outlettype),
        parameter_enable=1,
        patching_rect=list(rect),
        saved_attribute_attributes={"valueof": v},
        varname=longname,
        **extra,
    )
    p.add_box(box)
    add_to_presentation(box, list(pres))
    if comment:
        c = p.add_comment(
            comment,
            patching_rect=[rect[0], rect[1] + rect[3] + 4, max(rect[2], 70), 14],
        )
        add_to_presentation(c, list(crect or pres))
    return box


def title(p, text, w=150):
    c = p.add_comment(text, patching_rect=[10, 10, w, 22], fontsize=16, fontface=1)
    add_to_presentation(c, [10, 6, w, 22])
    return c


def note(p, text, rect, pres):
    c = p.add_comment(text, patching_rect=list(rect))
    add_to_presentation(c, list(pres))
    return c


def dial(p, longname, minimum, maximum, initial, rect, pres, annotation=""):
    return ui(
        p, maxclass="live.dial", longname=longname,
        valueof={
            "parameter_type": 0,
            "parameter_mmin": float(minimum),
            "parameter_mmax": float(maximum),
            "parameter_initial": [float(initial)],
            "parameter_initial_enable": 1,
        },
        numoutlets=2, outlettype=["", "float"],
        rect=rect, pres=pres, comment=longname,
        crect=[pres[0], pres[1] + pres[3] + 4, 80, 14],
        annotation=annotation,
    )


def menu(p, longname, items, rect, pres, initial=0):
    return ui(
        p, maxclass="live.menu", longname=longname,
        valueof={
            "parameter_type": 2,
            "parameter_enum": list(items),
            "parameter_initial": [initial],
            "parameter_initial_enable": 1,
            "parameter_speedlim": 0.0,
        },
        numoutlets=3, outlettype=["", "", "float"],
        rect=rect, pres=pres, comment=longname,
        crect=[pres[0], pres[1] + pres[3] + 4, max(pres[2], 80), 14],
    )


def runtoggle(p, rect, pres):
    return ui(
        p, maxclass="live.toggle", longname="Run",
        valueof={
            "parameter_type": 2,
            "parameter_enum": ["off", "on"],
            "parameter_mmax": 1.0,
            "parameter_initial": [0],
            "parameter_initial_enable": 1,
        },
        numoutlets=1, outlettype=[""],
        rect=rect, pres=pres, comment="Run",
        crect=[pres[0] + 22, pres[1] + 1, 50, 14],
        rounded=32.0,
        annotation="Arranca y detiene la secuencia.",
    )


def coll_box(p, name, entries):
    """coll con datos incrustados: entries = {clave: [valores...]}"""
    data = {
        "count": len(entries),
        "data": [{"key": k, "value": list(v)} for k, v in sorted(entries.items())],
    }
    return p.add(
        "coll %s" % name,
        coll_data=data,
        saved_object_attributes={"embed": 1},
    )


def link(p, src, dst, inlet=0, outlet=0):
    return p.link(src, dst, inlet=inlet, outlet=outlet)


def finish(p, path, device_type, width):
    p.enable_presentation(devicewidth=width)
    data = p.to_dict()
    write_amxd(path, data, device_type=device_type,
               patcher_filename=os.path.basename(path))
    # tambien la version .maxpat (se abre en Max sin Live)
    maxpat = os.path.splitext(path)[0] + ".maxpat"
    with open(maxpat, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    return path


def verify(path, device_type):
    d, dt = read_amxd(path)
    inner = d["patcher"]
    boxes = inner.get("boxes", [])
    lines = inner.get("lines", [])
    ui_boxes = [b["box"] for b in boxes if b["box"].get("presentation")]
    bad = [b.get("varname") for b in ui_boxes
           if "saved_attribute_attributes" not in b]
    ids = [b["box"].get("id") for b in boxes]
    return {
        "file": os.path.basename(path),
        "type": dt,
        "ok_type": dt == device_type,
        "boxes": len(boxes),
        "lines": len(lines),
        "ids_unicos": len(ids) == len(set(ids)),
        "ui_presentacion": len(ui_boxes),
        "ui_sin_param": bad,
        "openinpresentation": inner.get("openinpresentation"),
        "devicewidth": inner.get("devicewidth"),
        "bytes": os.path.getsize(path),
    }


# ==========================================================================
# 1) OpenDrummer  --  efecto MIDI, secuenciador de bateria de 16 pasos
# ==========================================================================
def build_drummer():
    p = Patcher()

    PATTERNS = ["Rock", "Funk", "Techno", "Hip Hop", "Breaks"]
    NOTES = {"kick": 36, "snare": 38, "chat": 42, "ohat": 46}
    STEPS = [
        {"kick": [0, 8],         "snare": [4, 12],    "chat": [0, 2, 4, 6, 8, 10, 12, 14], "ohat": []},
        {"kick": [0, 6, 10],     "snare": [4, 12],    "chat": [0, 2, 4, 6, 8, 10, 12, 14], "ohat": [14]},
        {"kick": [0, 4, 8, 12],  "snare": [8],        "chat": [2, 6, 10, 14],              "ohat": []},
        {"kick": [0, 7, 10],     "snare": [4, 12],    "chat": [0, 2, 4, 6, 8, 10, 12, 14], "ohat": []},
        {"kick": [0, 10],        "snare": [4, 11, 12],"chat": [0, 2, 4, 6, 8, 10, 12, 14], "ohat": [14]},
    ]

    # ---- interfaz -------------------------------------------------------
    title(p, "OpenDrummer")
    m_pat = menu(p, "Pattern", PATTERNS, rect=[20, 60, 120, 15], pres=[10, 38, 120, 15])
    m_run = runtoggle(p, rect=[170, 58, 16, 16], pres=[150, 36, 16, 16])
    d_vel = dial(p, "Velocity", 1, 127, 100, rect=[220, 58, 44, 47], pres=[210, 34, 44, 47])
    d_dec = dial(p, "Decay", 10, 1000, 100, rect=[290, 58, 44, 47], pres=[280, 34, 44, 47])
    note(p, "Sincronizado con el transporte de Live:\npulsa Play y Run para que suene.",
         rect=[20, 130, 240, 34], pres=[10, 112, 300, 34])

    # ---- logica ---------------------------------------------------------
    metro = p.add("metro 16n")
    cnt = p.add("counter 0 15")
    mul = p.add("* 16")
    add = p.add("+ 0")
    sel = p.add("select 0")
    mn = p.add("makenote 100 100")
    pk = p.add("pack 0 0")
    mf = p.add("midiformat")
    mo = p.add("midiout")

    link(p, m_run, metro, inlet=0, outlet=0)      # Run (0/1) -> arranque
    link(p, metro, cnt, inlet=0, outlet=0)        # reloj -> contador
    link(p, m_pat, mul, inlet=0, outlet=0)        # patron -> *16
    link(p, mul, add, inlet=1, outlet=0)          # desplazamiento (inlet derecho)
    link(p, cnt, add, inlet=0, outlet=0)          # paso -> suma -> clave

    colls = []
    for voice in ("kick", "snare", "chat", "ohat"):
        entries = {}
        for pi, pat in enumerate(STEPS):
            for st in range(16):
                entries[pi * 16 + st] = [NOTES[voice] if st in pat[voice] else 0]
        colls.append(coll_box(p, voice, entries))

    for c in colls:
        link(p, add, c, inlet=0, outlet=0)        # clave -> coll
        link(p, c, sel, inlet=0, outlet=0)        # nota (0 = nada) -> select

    link(p, sel, mn, inlet=0, outlet=1)           # select: distinto de 0 -> makenote
    link(p, d_vel, mn, inlet=1, outlet=0)
    link(p, d_dec, mn, inlet=2, outlet=0)
    link(p, mn, pk, inlet=0, outlet=0)            # pitch
    link(p, mn, pk, inlet=1, outlet=1)            # velocidad
    link(p, pk, mf, inlet=0, outlet=0)
    link(p, mf, mo, inlet=0, outlet=0)

    path = os.path.join(DEV, "OpenDrummer.amxd")
    finish(p, path, "midi_effect", 440)
    return verify(path, "midi_effect")


# ==========================================================================
# 2) OpenSynth  --  instrumento, sintetizador sustractivo monofonico
# ==========================================================================
def build_synth():
    p = Patcher()

    title(p, "OpenSynth")
    m_wave = menu(p, "Wave", ["Saw", "Sine"], rect=[20, 60, 80, 15], pres=[10, 38, 80, 15])
    d_cut = dial(p, "Cutoff", 20, 18000, 2500, rect=[120, 58, 44, 47], pres=[110, 34, 44, 47])
    d_res = dial(p, "Resonance", 0, 1, 0.15, rect=[190, 58, 44, 47], pres=[180, 34, 44, 47])
    d_lvl = dial(p, "Level", 0, 1, 0.7, rect=[260, 58, 44, 47], pres=[250, 34, 44, 47])
    note(p, "Instrumento: colocalo en una pista MIDI\ny toca con tu teclado.",
         rect=[20, 130, 260, 34], pres=[10, 112, 320, 34])

    # ---- oscilador / filtro --------------------------------------------
    ni = p.add("notein")
    mf2f = p.add("mtof")
    saw = p.add("saw~")
    cyc = p.add("cycle~")
    wsel = p.add("+ 1")                 # menu 0/1 -> selector~ 1/2
    ssel = p.add("selector~ 2")
    ini = p.add("loadmess 1")           # arranque en Saw por defecto
    lo = p.add("lores~ 2500 0.15")

    link(p, ni, mf2f, inlet=0, outlet=0)     # altura -> frecuencia
    link(p, mf2f, saw, inlet=0, outlet=0)
    link(p, mf2f, cyc, inlet=0, outlet=0)
    link(p, m_wave, wsel, inlet=0, outlet=0)
    link(p, wsel, ssel, inlet=0, outlet=0)
    link(p, ini, ssel, inlet=0, outlet=0)
    link(p, saw, ssel, inlet=1, outlet=0)
    link(p, cyc, ssel, inlet=2, outlet=0)
    link(p, ssel, lo, inlet=0, outlet=0)
    link(p, d_cut, lo, inlet=1, outlet=0)
    link(p, d_res, lo, inlet=2, outlet=0)

    # ---- envolvente (velocidad -> attack, vel 0 -> release) -------------
    scl = p.add("scale 0 127 0. 1.")
    pkA = p.add("pack 0 10")
    selz = p.add("select 0")
    msgOff = p.add_message("0 100")
    ln = p.add("line~")

    link(p, ni, selz, inlet=0, outlet=1)      # velocidad -> select 0
    link(p, selz, msgOff, inlet=0, outlet=0)  # nota apagada -> mensaje
    link(p, msgOff, ln, inlet=0, outlet=0)
    link(p, selz, scl, inlet=0, outlet=1)     # nota encendida -> escala
    link(p, scl, pkA, inlet=0, outlet=0)
    link(p, pkA, ln, inlet=0, outlet=0)

    # ---- VCA + salida ---------------------------------------------------
    va = p.add("*~ 0.7")       # envolvente * nivel
    aud = p.add("*~")          # audio * envolvente
    po = p.add("plugout~")

    link(p, ln, va, inlet=0, outlet=0)
    link(p, d_lvl, va, inlet=1, outlet=0)
    link(p, lo, aud, inlet=0, outlet=0)
    link(p, va, aud, inlet=1, outlet=0)
    link(p, aud, po, inlet=0, outlet=0)
    link(p, aud, po, inlet=1, outlet=0)

    path = os.path.join(DEV, "OpenSynth.amxd")
    finish(p, path, "instrument", 470)
    return verify(path, "instrument")


# ==========================================================================
# 3) OpenChord  --  efecto MIDI, convierte notas en acordes
# ==========================================================================
def build_chord():
    p = Patcher()

    CHORDS = ["Major", "Minor", "Dom 7", "Major 7", "Minor 7", "Sus 4", "Dim", "Aug"]
    INTERVALS = [
        [4, 7, 12],    # Major
        [3, 7, 12],    # Minor
        [4, 7, 10],    # Dom 7
        [4, 7, 11],    # Major 7
        [3, 7, 10],    # Minor 7
        [5, 7, 12],    # Sus 4
        [3, 6, 9],     # Dim
        [4, 8, 12],    # Aug
    ]

    title(p, "OpenChord")
    m_ch = menu(p, "Chord", CHORDS, rect=[20, 60, 130, 15], pres=[10, 38, 130, 15])
    d_vel = dial(p, "Velocity", 1, 127, 100, rect=[180, 58, 44, 47], pres=[170, 34, 44, 47])
    d_hld = dial(p, "Hold", 50, 4000, 600, rect=[250, 58, 44, 47], pres=[240, 34, 44, 47])
    note(p, "La nota original pasa tal cual; se anaden\n3 notas superiores con el acorde elegido.",
         rect=[20, 130, 320, 34], pres=[10, 112, 360, 34])

    # ---- la nota original pasa intacta ---------------------------------
    mi = p.add("midiin")
    mo = p.add("midiout")
    link(p, mi, mo, inlet=0, outlet=0)

    # ---- rama de acordes: filtra note-offs con stripnote ---------------
    mp = p.add("midiparse")
    un = p.add("unpack 0 0")
    st = p.add("stripnote")
    link(p, mi, mp, inlet=0, outlet=0)
    link(p, mp, un, inlet=0, outlet=0)          # out0 = lista [pitch, vel]
    link(p, un, st, inlet=0, outlet=0)          # pitch
    link(p, un, st, inlet=1, outlet=1)          # velocidad (solo note-on pasa)

    cch = coll_box(p, "chords", {i: iv for i, iv in enumerate(INTERVALS)})
    un3 = p.add("unpack 0 0 0")
    link(p, m_ch, cch, inlet=0, outlet=0)
    link(p, cch, un3, inlet=0, outlet=0)

    mf = p.add("midiformat")
    pk = p.add("pack 0 0")
    link(p, pk, mf, inlet=0, outlet=0)
    link(p, mf, mo, inlet=0, outlet=0)

    # args = intervalos de Major (coincide con el menu en initial 0)
    for i, iv in enumerate([4, 7, 12]):
        adder = p.add("+ %d" % iv)
        mn = p.add("makenote 100 600")
        link(p, un3, adder, inlet=1, outlet=i)  # intervalo i desde coll
        link(p, st, adder, inlet=0, outlet=0)   # pitch (solo note-on)
        link(p, adder, mn, inlet=0, outlet=0)
        link(p, d_vel, mn, inlet=1, outlet=0)
        link(p, d_hld, mn, inlet=2, outlet=0)
        link(p, mn, pk, inlet=0, outlet=0)
        link(p, mn, pk, inlet=1, outlet=1)

    path = os.path.join(DEV, "OpenChord.amxd")
    finish(p, path, "midi_effect", 470)
    return verify(path, "midi_effect")


# ==========================================================================
# 4) OpenVisual  --  utilidad de video para letras (Max for Live + OpenCV)
# ==========================================================================
# Nota: este dispositivo es un "audio_effect" que aloja la interfaz de
# control y lanza el motor de sintesis de video de OpenCV
# (src/openvisual_engine.py) a traves de un puente [python]. Los valores de
# la interfaz se escriben en devices/openvisual_control.json y el motor los
# lee para renderizar el visual en tiempo real.
# ==========================================================================
def build_openvisual():
    p = Patcher()

    MODOS = ["Letras (marcadas)", "Texto plano (auto)", "SVG (sin letra)"]

    # ---- interfaz --------------------------------------------------------
    title(p, "OpenVisual", w=260)

    m_mode = menu(p, "Modo", MODOS, rect=[20, 50, 200, 18],
                  pres=[10, 38, 200, 18], initial=0)
    f_lyr = p.add("live.text", text="letras.txt",
                  patching_rect=[240, 50, 300, 18], numinlets=1,
                  numoutlets=1, parameter_enable=0,
                  id=p.get_id("live.text"))
    add_to_presentation(f_lyr, [230, 38, 300, 18])
    f_svg = p.add("live.text", text="fondo.svg",
                  patching_rect=[240, 78, 300, 18], numinlets=1,
                  numoutlets=1, parameter_enable=0,
                  id=p.get_id("live.text"))
    add_to_presentation(f_svg, [230, 66, 300, 18])

    # color RGB
    d_r = dial(p, "Color R", 0, 255, 255, rect=[20, 110, 44, 47],
               pres=[10, 98, 44, 47])
    d_g = dial(p, "Color G", 0, 255, 255, rect=[80, 110, 44, 47],
               pres=[70, 98, 44, 47])
    d_b = dial(p, "Color B", 0, 255, 255, rect=[140, 110, 44, 47],
               pres=[130, 98, 44, 47])
    note(p, "R   G   B", rect=[20, 158, 40, 14], pres=[20, 146, 40, 14])
    note(p, "G", rect=[80, 158, 20, 14], pres=[90, 146, 20, 14])
    note(p, "B", rect=[140, 158, 20, 14], pres=[150, 146, 20, 14])

    # efectos: toggle + cantidad (se construyen con ui() para llevar
    # comment/crect, igual que dial() y runtoggle())
    def efecto(p, nombre, longname, x, xdial, vmin, vmax, vinit):
        t = ui(p, maxclass="live.toggle", longname=longname,
               valueof={"parameter_type": 2, "parameter_enum": ["off", "on"],
                        "parameter_mmax": 1.0, "parameter_initial": [0],
                        "parameter_initial_enable": 1},
               numoutlets=1, outlettype=[""],
               rect=[x, 168, 16, 16],
               pres=[x - 10, 156, 16, 16], comment=longname,
               crect=[x - 10 + 2, 174, 50, 14], rounded=32.0,
               annotation="Activa/desactiva %s." % nombre)
        d = ui(p, maxclass="live.dial", longname=longname + " amt",
               valueof={"parameter_type": 0,
                        "parameter_mmin": float(vmin),
                        "parameter_mmax": float(vmax),
                        "parameter_initial": [float(vinit)],
                        "parameter_initial_enable": 1},
               numoutlets=2, outlettype=["", "float"],
               rect=[xdial, 166, 60, 20], pres=[xdial - 10, 154, 60, 20],
               comment=longname + " cantidad",
               crect=[xdial - 10, 174, 60, 14],
               annotation="Cantidad de %s." % nombre)
        return t, d

    t_gr, d_gr = efecto(p, "grano", "Grano", 20, 50, 0, 100, 15)
    t_cr, d_cr = efecto(p, "cromatica", "Aber. Cromatica", 130, 160, 0, 20, 3)
    t_fs, d_fs = efecto(p, "fisheye", "Ojo de Pez", 240, 270, 0, 100, 60)
    t_gs, d_gs = efecto(p, "gaussiano", "Desenfoque Gaussiano", 350, 380,
                        0, 25, 4)

    t_sync = ui(p, maxclass="live.toggle", longname="Sync Transporte",
                valueof={"parameter_type": 2, "parameter_enum": ["off", "on"],
                         "parameter_mmax": 1.0, "parameter_initial": [1],
                         "parameter_initial_enable": 1},
                numoutlets=1, outlettype=[""],
                rect=[470, 168, 16, 16], pres=[460, 156, 16, 16],
                comment="Sync Transporte",
                crect=[472, 174, 80, 14], rounded=32.0,
                annotation="Sincroniza con el transporte de Ableton.")

    btn_iniciar = ui(p, maxclass="live.button", longname="Iniciar Motor",
                     valueof={"parameter_type": 2, "parameter_enum": ["off"],
                              "parameter_mmax": 1.0,
                              "parameter_initial_enable": 1},
                     numoutlets=1, outlettype=[""],
                     rect=[520, 166, 90, 24], pres=[510, 154, 90, 24],
                     comment="Iniciar Motor",
                     crect=[510, 178, 90, 14],
                     annotation="Lanza el motor OpenCV con los valores actuales.")
    btn_detener = ui(p, maxclass="live.button", longname="Detener Motor",
                     valueof={"parameter_type": 2, "parameter_enum": ["off"],
                              "parameter_mmax": 1.0,
                              "parameter_initial_enable": 1},
                     numoutlets=1, outlettype=[""],
                     rect=[620, 166, 90, 24], pres=[610, 154, 90, 24],
                     comment="Detener Motor",
                     crect=[610, 178, 90, 14],
                     annotation="Detiene el motor OpenCV.")

    note(p, "Archivo de letras:", rect=[20, 40, 110, 14], pres=[20, 28, 110, 14])
    note(p, "Archivo SVG:", rect=[20, 68, 80, 14], pres=[20, 56, 80, 14])

    # ---- puente con el motor OpenCV -------------------------------------
    # live.object lee current_song_time del set y lo envia al puente python.
    tr_time = p.add("live.object live_set current_song_time",
                    patching_rect=[700, 50, 40, 20],
                    numinlets=1, numoutlets=1,
                    id=p.get_id("live.object"))

    msg_get = p.add_message("get", patching_rect=[700, 24, 30, 14])
    metro = p.add("metro 200", patching_rect=[700, 0, 50, 14])

    # columna de prepends en area de logica (no se muestra en presentation)
    pp_y = 320

    def prepend(nombre, target):
        nonlocal pp_y
        pp = p.add_message("prepend %s" % nombre,
                           patching_rect=[20, pp_y, 150, 14])
        pp_y += 20
        link(p, target, pp, inlet=0, outlet=0)
        link(p, pp, puente, inlet=2, outlet=0)
        return pp

    # puente python: entrada 0 = tiempo, 1 = launch/stop, 2 = parametros
    SRC = os.path.join(ROOT, "src")
    CONTROL = os.path.join(DEV, "openvisual_control.json")
    ENGINE = os.path.join(SRC, "openvisual_engine.py")
    PYTHON = sys.executable

    PUENTE_CODE = (
        "import sys, os, subprocess\n"
        "src = r\"%s\"\n"
        "if src not in sys.path: sys.path.insert(0, src)\n"
        "from openvisual_bridge import control_default, escribir_control, Bridge\n"
        "_br = Bridge(r\"%s\", r\"%s\", r\"%s\")\n"
        "state = control_default(); proc = None\n"
        "def float(x):\n"
        "    global state\n"
        "    state[\"time\"] = float(x); escribir_control(state, r\"%s\")\n"
        "def anything(name, *args):\n"
        "    global state\n"
        "    _br.apply(state, name, args); escribir_control(state, r\"%s\")\n"
        "def bang():\n"
        "    global proc, state\n"
        "    state[\"running\"] = True; escribir_control(state, r\"%s\")\n"
        "    proc = subprocess.Popen([r\"%s\", r\"%s\", \"--control\", r\"%s\"])\n"
        "def stop():\n"
        "    global proc, state\n"
        "    state[\"running\"] = False; escribir_control(state, r\"%s\")\n"
        "    if proc:\n"
        "        try: proc.terminate()\n"
        "        except Exception: pass\n"
        "        proc = None\n"
    ) % (SRC, CONTROL, ENGINE, PYTHON, CONTROL, CONTROL, CONTROL,
         PYTHON, ENGINE, CONTROL, CONTROL)

    puente = p.add("python", text=PUENTE_CODE,
                   patching_rect=[740, 120, 230, 110],
                   numinlets=3, numoutlets=2,
                   id=p.get_id("python"))

    prepend("set_mode", m_mode)
    prepend("set_lyrics", f_lyr)
    prepend("set_svg", f_svg)
    prepend("set_r", d_r); prepend("set_g", d_g); prepend("set_b", d_b)
    prepend("set_grain", t_gr); prepend("set_grain_amt", d_gr)
    prepend("set_chromatic", t_cr); prepend("set_chromatic_amt", d_cr)
    prepend("set_fisheye", t_fs); prepend("set_fisheye_amt", d_fs)
    prepend("set_gaussian", t_gs); prepend("set_gaussian_amt", d_gs)

    # entrada 0: tiempo del transporte (float)
    link(p, tr_time, puente, inlet=0, outlet=0)
    link(p, metro, msg_get, inlet=0, outlet=0)
    link(p, msg_get, tr_time, inlet=0, outlet=0)

    # botones -> mensajes launch / stop
    msg_launch = p.add_message("launch", patching_rect=[520, 144, 50, 14])
    msg_stop = p.add_message("stop", patching_rect=[620, 144, 40, 14])
    link(p, btn_iniciar, msg_launch, inlet=0, outlet=0)
    link(p, btn_detener, msg_stop, inlet=0, outlet=0)
    link(p, msg_launch, puente, inlet=1, outlet=0)
    link(p, msg_stop, puente, inlet=1, outlet=0)

    # ventana de preview (Jitter) - el motor OpenCV dibuja en su propia
    # ventana; este pwindow es solo referencia visual dentro del dispositivo.
    pw = p.add("jit.pwindow", patching_rect=[760, 50, 200, 150],
               numinlets=1, numoutlets=0,
               id=p.get_id("jit.pwindow"))
    note(p, "Preview (el motor renderiza en ventana OpenCV aparte)",
         rect=[760, 204, 240, 24], pres=[760, 190, 240, 24])

    path = os.path.join(DEV, "OpenVisual.amxd")
    finish(p, path, "audio_effect", 1000)
    return verify(path, "audio_effect")


# ==========================================================================
# 5) OpenGrowl  --  efecto de audio, growls de Dubstep / DnB / Hybrid Trap
# ==========================================================================
def build_growl():
    p = Patcher()

    MODOS = ["Dubstep", "Drum & Bass", "Hybrid Trap"]

    # ---- interfaz --------------------------------------------------------
    title(p, "OpenGrowl", w=260)

    m_mode = menu(p, "Modo", MODOS, rect=[20, 50, 160, 18],
                  pres=[10, 38, 160, 18], initial=0)
    d_drive = dial(p, "Drive", 0, 100, 40, rect=[20, 90, 44, 47],
                   pres=[10, 78, 44, 47])
    d_cut = dial(p, "Filtro Hz", 40, 8000, 800, rect=[80, 90, 44, 47],
                 pres=[70, 78, 44, 47])
    d_res = dial(p, "Resonancia", 0, 1, 0.4, rect=[140, 90, 44, 47],
                 pres=[130, 78, 44, 47])
    note(p, "Drive   Filtro   Res", rect=[20, 138, 90, 14], pres=[20, 126, 90, 14])

    d_rate = dial(p, "Wobble rate", 0, 20, 6, rect=[20, 158, 44, 47],
                  pres=[10, 146, 44, 47])
    d_depth = dial(p, "Wobble depth", 0, 100, 50, rect=[80, 158, 44, 47],
                   pres=[70, 146, 44, 47])
    d_bit = dial(p, "Bitcrush", 0, 24, 8, rect=[140, 158, 44, 47],
                 pres=[130, 146, 44, 47])
    note(p, "Rate   Depth   Bit", rect=[20, 206, 90, 14], pres=[20, 194, 90, 14])

    d_lvl = dial(p, "Nivel", 0, 1, 0.8, rect=[200, 110, 44, 47],
                 pres=[190, 98, 44, 47])
    note(p, "Nivel", rect=[200, 158, 40, 14], pres=[190, 146, 40, 14])

    # ---- procesamiento de audio ------------------------------------------
    ai = p.add("plugin~", patching_rect=[20, 250, 60, 20], numinlets=2,
               numoutlets=2, id=p.get_id("plugin~"))
    dist = p.add("*~ 2.0", patching_rect=[100, 250, 60, 20], numinlets=1,
                 numoutlets=1, id=p.get_id("*~"))
    tanh = p.add("tanh~", patching_rect=[180, 250, 60, 20], numinlets=1,
                 numoutlets=1, id=p.get_id("tanh~"))

    lf = p.add("lores~ 800 0.4", patching_rect=[260, 250, 80, 20], numinlets=3,
               numoutlets=1, id=p.get_id("lores~"))
    lfo = p.add("cycle~ 6", patching_rect=[360, 250, 60, 20], numinlets=1,
                numoutlets=1, id=p.get_id("cycle~"))
    lfo_amp = p.add("*~ 400", patching_rect=[440, 250, 60, 20], numinlets=2,
                    numoutlets=1, id=p.get_id("*~"))
    lfo_off = p.add("+~ 800", patching_rect=[520, 250, 60, 20], numinlets=2,
                    numoutlets=1, id=p.get_id("+~"))

    bit = p.add("downsample~ 8", patching_rect=[600, 250, 80, 20], numinlets=1,
                numoutlets=1, id=p.get_id("downsample~"))
    gain = p.add("*~ 0.8", patching_rect=[700, 250, 60, 20], numinlets=2,
                 numoutlets=1, id=p.get_id("*~"))
    po = p.add("plugout~", patching_rect=[780, 250, 60, 20], numinlets=2,
               numoutlets=0, id=p.get_id("plugout~"))

    link(p, ai, dist, inlet=0, outlet=0)
    link(p, dist, tanh, inlet=0, outlet=0)
    link(p, tanh, lf, inlet=0, outlet=0)

    link(p, lfo, lfo_amp, inlet=0, outlet=0)
    link(p, d_rate, lfo, inlet=0, outlet=0)
    link(p, d_depth, lfo_amp, inlet=1, outlet=0)
    link(p, lfo_amp, lfo_off, inlet=1, outlet=0)
    link(p, lfo_off, lf, inlet=1, outlet=0)

    link(p, lf, bit, inlet=0, outlet=0)
    link(p, d_bit, bit, inlet=0, outlet=0)
    link(p, bit, gain, inlet=0, outlet=0)
    link(p, d_lvl, gain, inlet=1, outlet=0)
    link(p, gain, po, inlet=0, outlet=0)
    link(p, gain, po, inlet=1, outlet=0)

    path = os.path.join(DEV, "OpenGrowl.amxd")
    finish(p, path, "audio_effect", 880)
    return verify(path, "audio_effect")


# ==========================================================================
# 6) OpenColor  --  efecto de audio, Color Bass y Chiptune
# ==========================================================================
def build_color():
    p = Patcher()

    MODOS = ["Color Bass", "Chiptune"]
    WAVES = ["Pulse", "Square", "Saw", "Noise"]

    # ---- interfaz --------------------------------------------------------
    title(p, "OpenColor", w=260)

    m_mode = menu(p, "Modo", MODOS, rect=[20, 50, 140, 18],
                  pres=[10, 38, 140, 18], initial=0)
    m_wave = menu(p, "Osc", WAVES, rect=[180, 50, 120, 18],
                  pres=[170, 38, 120, 18], initial=0)
    d_bit = dial(p, "Bitcrush", 0, 24, 4, rect=[20, 90, 44, 47],
                 pres=[10, 78, 44, 47])
    d_rate = dial(p, "Arp rate", 0, 30, 8, rect=[80, 90, 44, 47],
                  pres=[70, 78, 44, 47])
    d_cut = dial(p, "Filtro Hz", 100, 6000, 1200, rect=[140, 90, 44, 47],
                 pres=[130, 78, 44, 47])
    note(p, "Bit   Arp   Filtro", rect=[20, 138, 100, 14], pres=[20, 126, 100, 14])

    d_res = dial(p, "Resonancia", 0, 1, 0.6, rect=[20, 158, 44, 47],
                 pres=[10, 146, 44, 47])
    d_mix = dial(p, "Mix seco/wet", 0, 100, 50, rect=[80, 158, 44, 47],
                 pres=[70, 146, 44, 47])
    d_lvl = dial(p, "Nivel", 0, 1, 0.8, rect=[140, 158, 44, 47],
                 pres=[130, 146, 44, 47])
    note(p, "Res   Mix   Nivel", rect=[20, 206, 110, 14], pres=[20, 194, 110, 14])

    # ---- procesamiento de audio ------------------------------------------
    ai = p.add("plugin~", patching_rect=[20, 250, 60, 20], numinlets=2,
               numoutlets=2, id=p.get_id("plugin~"))
    osc = p.add("saw~ 220", patching_rect=[100, 250, 70, 20], numinlets=1,
                numoutlets=1, id=p.get_id("saw~"))
    noise = p.add("noise~", patching_rect=[190, 250, 60, 20], numinlets=0,
                  numoutlets=1, id=p.get_id("noise~"))
    sel = p.add("selector~ 2", patching_rect=[270, 250, 80, 20], numinlets=3,
                numoutlets=1, id=p.get_id("selector~"))
    link(p, m_wave, sel, inlet=0, outlet=0)
    link(p, osc, sel, inlet=1, outlet=0)
    link(p, noise, sel, inlet=2, outlet=0)

    bit = p.add("downsample~ 4", patching_rect=[370, 250, 90, 20], numinlets=1,
                numoutlets=1, id=p.get_id("downsample~"))
    link(p, d_bit, bit, inlet=0, outlet=0)
    link(p, sel, bit, inlet=0, outlet=0)

    lf = p.add("lores~ 1200 0.6", patching_rect=[480, 250, 80, 20], numinlets=3,
               numoutlets=1, id=p.get_id("lores~"))
    link(p, bit, lf, inlet=0, outlet=0)
    link(p, d_cut, lf, inlet=1, outlet=0)
    link(p, d_res, lf, inlet=2, outlet=0)

    arp = p.add("phasor~ 8", patching_rect=[580, 250, 70, 20], numinlets=1,
                numoutlets=1, id=p.get_id("phasor~"))
    link(p, d_rate, arp, inlet=0, outlet=0)

    mix = p.add("*~ 0.5", patching_rect=[670, 250, 60, 20], numinlets=2,
                numoutlets=1, id=p.get_id("*~"))
    link(p, arp, mix, inlet=0, outlet=0)
    link(p, d_mix, mix, inlet=1, outlet=0)

    gain = p.add("*~ 0.8", patching_rect=[750, 250, 60, 20], numinlets=2,
                 numoutlets=1, id=p.get_id("*~"))
    link(p, lf, gain, inlet=0, outlet=0)
    link(p, d_lvl, gain, inlet=1, outlet=0)

    po = p.add("plugout~", patching_rect=[830, 250, 60, 20], numinlets=2,
               numoutlets=0, id=p.get_id("plugout~"))
    link(p, gain, po, inlet=0, outlet=0)
    link(p, gain, po, inlet=1, outlet=0)

    path = os.path.join(DEV, "OpenColor.amxd")
    finish(p, path, "audio_effect", 920)
    return verify(path, "audio_effect")


# ==========================================================================
# 7) OpenNature  --  efecto de audio, sonidos naturales (Nurture style)
# ==========================================================================
def build_nature():
    p = Patcher()

    MODOS = ["Agua", "Pasto/Viento", "Ambiente"]

    # ---- interfaz --------------------------------------------------------
    title(p, "OpenNature", w=260)

    m_mode = menu(p, "Modo", MODOS, rect=[20, 50, 160, 18],
                  pres=[10, 38, 160, 18], initial=0)
    d_rate = dial(p, "Flujo", 0, 100, 40, rect=[20, 90, 44, 47],
                  pres=[10, 78, 44, 47])
    d_cut = dial(p, "Filtro Hz", 200, 5000, 800, rect=[80, 90, 44, 47],
                 pres=[70, 78, 44, 47])
    d_res = dial(p, "Resonancia", 0, 1, 0.3, rect=[140, 90, 44, 47],
                 pres=[130, 78, 44, 47])
    note(p, "Flujo   Filtro   Res", rect=[20, 138, 110, 14], pres=[20, 126, 110, 14])

    d_pad = dial(p, "Pad", 0, 100, 30, rect=[20, 158, 44, 47],
                 pres=[10, 146, 44, 47])
    d_space = dial(p, "Espacio", 0, 100, 40, rect=[80, 158, 44, 47],
                   pres=[70, 146, 44, 47])
    d_lvl = dial(p, "Nivel", 0, 1, 0.7, rect=[140, 158, 44, 47],
                 pres=[130, 146, 44, 47])
    note(p, "Pad   Espacio   Nivel", rect=[20, 206, 120, 14], pres=[20, 194, 120, 14])

    # ---- procesamiento de audio ------------------------------------------
    ai = p.add("plugin~", patching_rect=[20, 250, 60, 20], numinlets=2,
               numoutlets=2, id=p.get_id("plugin~"))

    noise = p.add("noise~", patching_rect=[100, 250, 60, 20], numinlets=0,
                  numoutlets=1, id=p.get_id("noise~"))
    lf = p.add("lores~ 800 0.3", patching_rect=[180, 250, 80, 20], numinlets=3,
               numoutlets=1, id=p.get_id("lores~"))
    link(p, noise, lf, inlet=0, outlet=0)
    link(p, d_cut, lf, inlet=1, outlet=0)
    link(p, d_res, lf, inlet=2, outlet=0)

    osc1 = p.add("cycle~ 110", patching_rect=[280, 250, 70, 20], numinlets=1,
                 numoutlets=1, id=p.get_id("cycle~"))
    osc2 = p.add("cycle~ 220", patching_rect=[370, 250, 70, 20], numinlets=1,
                 numoutlets=1, id=p.get_id("cycle~"))
    padmix = p.add("+~", patching_rect=[460, 250, 50, 20], numinlets=2,
                   numoutlets=1, id=p.get_id("+~"))
    link(p, osc1, padmix, inlet=0, outlet=0)
    link(p, osc2, padmix, inlet=1, outlet=0)
    link(p, d_pad, padmix, inlet=1, outlet=0)

    del1 = p.add("delay~ 300", patching_rect=[540, 250, 70, 20], numinlets=2,
                 numoutlets=1, id=p.get_id("delay~"))
    fb1 = p.add("*~ 0.4", patching_rect=[630, 250, 60, 20], numinlets=2,
                numoutlets=1, id=p.get_id("*~"))
    link(p, padmix, del1, inlet=0, outlet=0)
    link(p, d_space, fb1, inlet=0, outlet=0)
    link(p, del1, fb1, inlet=1, outlet=0)
    link(p, fb1, del1, inlet=1, outlet=0)

    mix = p.add("*~ 0.6", patching_rect=[710, 250, 60, 20], numinlets=2,
                numoutlets=1, id=p.get_id("*~"))
    link(p, lf, mix, inlet=0, outlet=0)
    link(p, del1, mix, inlet=1, outlet=0)

    gain = p.add("*~ 0.7", patching_rect=[790, 250, 60, 20], numinlets=2,
                 numoutlets=1, id=p.get_id("*~"))
    link(p, mix, gain, inlet=0, outlet=0)
    link(p, d_lvl, gain, inlet=1, outlet=0)

    po = p.add("plugout~", patching_rect=[870, 250, 60, 20], numinlets=2,
               numoutlets=0, id=p.get_id("plugout~"))
    link(p, gain, po, inlet=0, outlet=0)
    link(p, gain, po, inlet=1, outlet=0)

    path = os.path.join(DEV, "OpenNature.amxd")
    finish(p, path, "audio_effect", 960)
    return verify(path, "audio_effect")


# ==========================================================================
# 8) OpenGrain  --  instrumento, sampler granular con cadena de efectos
# ==========================================================================
# Motor: buffer~ + 4 voces play~ con ventana line~ (granos solapados).
# Cada voz toca un segmento "start <pos> <fin> <ms>" y se apaga con la
# envolvente, asi que el grano no se corta al disparar la siguiente voz.
# Cadena: lores~ (cutoff tipo sampler) -> chorus -> excitador -> bitcrush ->
# saturacion -> fuzz -> delay -> reverb -> tremolo -> sidechain.
# Cada efecto tiene interruptor y cantidad; la senal seca se conserva y se
# mezcla con la procesada (crossfade), asi que activar un efecto no corta el
# grano. El "sidechain" es un ducker ritmico (no necesita entrada externa).
# ==========================================================================
def build_grain():
    p = Patcher()

    FX = ["Reverb", "Exciter", "Bitcrush", "Delay", "Saturation",
          "Fuzz", "Chorus", "Tremolo", "Sidechain"]
    FX_INIT = {"Reverb": 30, "Exciter": 25, "Bitcrush": 0, "Delay": 30,
               "Saturation": 20, "Fuzz": 0, "Chorus": 35, "Tremolo": 0,
               "Sidechain": 0}
    VOICES = 4

    # ---- interfaz --------------------------------------------------------
    title(p, "OpenGrain", w=240)
    note(p, "SAMPLE", rect=[10, 30, 100, 14], pres=[10, 30, 100, 14])

    drop = p.add("live.drop", patching_rect=[10, 48, 260, 56],
                 numinlets=1, numoutlets=2, id=p.get_id("live.drop"))
    add_to_presentation(drop, [10, 48, 260, 56])
    note(p, "Arrastra un WAV / AIFF / MP3", rect=[10, 108, 260, 14],
         pres=[10, 108, 260, 14])

    d_pos = dial(p, "Position", 0, 100, 40, rect=[10, 130, 44, 47],
                 pres=[10, 130, 44, 47],
                 annotation="Punto de lectura del sample (0-100%).")
    d_spray = dial(p, "Spray", 0, 100, 20, rect=[70, 130, 44, 47],
                   pres=[70, 130, 44, 47],
                   annotation="Dispersion aleatoria alrededor de Position.")
    d_grain = dial(p, "Grain", 20, 500, 120, rect=[130, 130, 44, 47],
                   pres=[130, 130, 44, 47],
                   annotation="Duracion del grano en milisegundos.")
    d_pitch = dial(p, "Pitch", 0.25, 4, 1, rect=[190, 130, 44, 47],
                   pres=[190, 130, 44, 47],
                   annotation="Velocidad de lectura del grano (0.25-4x).")
    d_dens = dial(p, "Density", 1, 60, 20, rect=[250, 130, 44, 47],
                  pres=[250, 130, 44, 47],
                  annotation="Granos por segundo.")
    d_lvl = dial(p, "Level", 0, 1, 0.8, rect=[310, 130, 44, 47],
                 pres=[310, 130, 44, 47],
                 annotation="Volumen de salida.")
    t_play = ui(p, maxclass="live.toggle", longname="Play",
                valueof={"parameter_type": 2, "parameter_enum": ["off", "on"],
                         "parameter_mmax": 1.0, "parameter_initial": [1],
                         "parameter_initial_enable": 1},
                numoutlets=1, outlettype=[""],
                rect=[370, 134, 16, 16], pres=[370, 132, 16, 16],
                comment="Play", crect=[370, 152, 50, 14], rounded=32.0,
                annotation="Arranca o detiene el motor de granos.")

    note(p, "FILTRO (SAMPLER)", rect=[10, 196, 200, 14],
         pres=[10, 196, 200, 14])
    d_cut = dial(p, "Cutoff", 20, 18000, 8000, rect=[10, 214, 44, 47],
                 pres=[10, 214, 44, 47],
                 annotation="Corte del filtro pasa-bajos, como un sampler.")
    d_res = dial(p, "Resonance", 0, 1, 0.2, rect=[70, 214, 44, 47],
                 pres=[70, 214, 44, 47],
                 annotation="Resonancia del filtro.")

    note(p, "EFECTOS", rect=[10, 280, 200, 14], pres=[10, 280, 200, 14])
    fx_t = {}
    fx_a = {}
    for i, name in enumerate(FX):
        x = 10 + i * 116
        fx_t[name] = ui(
            p, maxclass="live.toggle", longname=name,
            valueof={"parameter_type": 2, "parameter_enum": ["off", "on"],
                     "parameter_mmax": 1.0, "parameter_initial": [0],
                     "parameter_initial_enable": 1},
            numoutlets=1, outlettype=[""],
            rect=[x, 302, 16, 16], pres=[x, 302, 16, 16],
            rounded=32.0,
            annotation="Activa o desactiva %s." % name)
        fx_a[name] = ui(
            p, maxclass="live.dial", longname=name + " amt",
            valueof={"parameter_type": 0, "parameter_mmin": 0.0,
                     "parameter_mmax": 100.0,
                     "parameter_initial": [float(FX_INIT[name])],
                     "parameter_initial_enable": 1},
            numoutlets=2, outlettype=["", "float"],
            rect=[x + 22, 296, 44, 47], pres=[x + 22, 296, 44, 47],
            annotation="Cantidad de %s." % name)
        note(p, name, rect=[x, 348, 110, 14], pres=[x, 348, 110, 14])

    d_rvsz = dial(p, "Reverb Size", 300, 8000, 2500,
                  rect=[10, 374, 44, 47], pres=[10, 374, 44, 47],
                  annotation="Tiempo de reverberacion en milisegundos.")
    d_dtime = dial(p, "Delay Time", 40, 800, 320,
                   rect=[76, 374, 44, 47], pres=[76, 374, 44, 47],
                   annotation="Tiempo del delay en milisegundos.")
    d_dfb = dial(p, "Delay FB", 0, 90, 35,
                 rect=[142, 374, 44, 47], pres=[142, 374, 44, 47],
                 annotation="Retroalimentacion del delay.")
    d_crate = dial(p, "Chorus Rate", 0.1, 5, 0.6,
                   rect=[208, 374, 44, 47], pres=[208, 374, 44, 47],
                   annotation="Velocidad del LFO del chorus.")
    d_trate = dial(p, "Tremolo Rate", 0.1, 12, 4,
                   rect=[274, 374, 44, 47], pres=[274, 374, 44, 47],
                   annotation="Velocidad del tremolo.")
    d_srate = dial(p, "Sidechain Rate", 0.25, 8, 2,
                   rect=[340, 374, 44, 47], pres=[340, 374, 44, 47],
                   annotation="Velocidad del ducker ritmico.")
    note(p, "Sidechain = ducker ritmico;\nno usa entrada externa.",
         rect=[410, 374, 300, 30], pres=[410, 374, 300, 30])

    # ---- layout del patch (no presentacion) ------------------------------
    px = [20, 20]

    def box(text, **kw):
        b = p.add(text, patching_rect=[px[0], px[1], 130, 20], **kw)
        px[0] += 150
        if px[0] > 900:
            px[0] = 20
            px[1] += 40
        return b

    # ---- carga del sample ------------------------------------------------
    buf = box("buffer~ opengrain 5000")
    rep = box("prepend replace")
    info = box("info~ opengrain", numinlets=1, numoutlets=10)
    imetro = box("metro 1000")
    ilm = box("loadmess 1")
    link(p, drop, rep, inlet=0, outlet=0)
    link(p, rep, buf, inlet=0, outlet=0)
    link(p, ilm, imetro, inlet=0, outlet=0)
    link(p, imetro, info, inlet=0, outlet=0)

    # ---- reloj de granos y seleccion de voz -----------------------------
    dens = box("expr 1000/$f1")
    metro = box("metro 50")
    plm = box("loadmess 1")
    tbb = box("t b b")
    rnd = box("random 1001")
    cnt = box("counter 0 3")
    vsel = box("sel 0 1 2 3")
    link(p, d_dens, dens, inlet=0, outlet=0)
    link(p, dens, metro, inlet=1, outlet=0)
    link(p, t_play, metro, inlet=0, outlet=0)
    link(p, plm, metro, inlet=0, outlet=0)
    link(p, metro, tbb, inlet=0, outlet=0)
    link(p, tbb, rnd, inlet=0, outlet=1)      # primero el azar...
    link(p, tbb, cnt, inlet=0, outlet=0)      # ...luego el disparo de voz
    link(p, cnt, vsel, inlet=0, outlet=0)

    # ---- posicion, fin y duracion del grano ------------------------------
    posexpr = box("expr max(0,min($f2-$f5*$f6,"
                  "($f1/100*$f2)+(($f3/500-1)*($f4/100)*$f2*0.5)))")
    endexpr = box("expr $f1+$f2*$f3")
    link(p, d_pos, posexpr, inlet=0, outlet=0)
    link(p, info, posexpr, inlet=1, outlet=6)   # duracion total del buffer
    link(p, rnd, posexpr, inlet=2, outlet=0)
    link(p, d_spray, posexpr, inlet=3, outlet=0)
    link(p, d_grain, posexpr, inlet=4, outlet=0)
    link(p, d_pitch, posexpr, inlet=5, outlet=0)
    link(p, posexpr, endexpr, inlet=0, outlet=0)
    link(p, d_grain, endexpr, inlet=1, outlet=0)
    link(p, d_pitch, endexpr, inlet=2, outlet=0)

    # ---- 4 voces: play~ + ventana line~ ---------------------------------
    mixbus = None
    for i in range(VOICES):
        pl = box("play~ opengrain")
        env = box("line~")
        envpk = box("pack 1 5 0. 0.")
        strpk = box("pack 0. 0. 5.")
        fpos = box("f 0.")
        trig = box("t b b")
        smsg = box("prepend start")
        link(p, d_grain, envpk, inlet=3, outlet=0)
        link(p, posexpr, fpos, inlet=1, outlet=0)   # guarda sin disparar
        link(p, fpos, strpk, inlet=0, outlet=0)
        link(p, endexpr, strpk, inlet=1, outlet=0)
        link(p, d_grain, strpk, inlet=2, outlet=0)
        link(p, vsel, trig, inlet=0, outlet=i)
        link(p, trig, envpk, inlet=0, outlet=1)     # derecha: envolvente
        link(p, trig, fpos, inlet=0, outlet=0)      # izquierda: posicion
        link(p, envpk, env, inlet=0, outlet=0)
        link(p, strpk, smsg, inlet=0, outlet=0)
        link(p, smsg, pl, inlet=0, outlet=0)
        vca = box("*~")
        link(p, pl, vca, inlet=0, outlet=0)
        link(p, env, vca, inlet=1, outlet=0)
        if mixbus is None:
            mixbus = vca
        else:
            ns = box("+~")
            link(p, mixbus, ns, inlet=0, outlet=0)
            link(p, vca, ns, inlet=1, outlet=0)
            mixbus = ns

    lev = box("*~")
    link(p, mixbus, lev, inlet=0, outlet=0)
    link(p, d_lvl, lev, inlet=1, outlet=0)

    # ---- filtro tipo sampler --------------------------------------------
    lo = box("lores~ 8000 0.2")
    link(p, lev, lo, inlet=0, outlet=0)
    link(p, d_cut, lo, inlet=1, outlet=0)
    link(p, d_res, lo, inlet=2, outlet=0)
    sig = lo

    # ---- helpers de efectos ---------------------------------------------
    def amt01(d):
        n = box("* 0.01")
        link(p, d, n, inlet=0, outlet=0)
        return n

    def stage(inp, wet, toggle, amt):
        inv = box("!- 1")
        dryg = box("*~")
        wetg = box("*~")
        mix = box("+~")
        idx = box("+ 1")
        ti = box("t i")
        sel = box("selector~ 2")
        link(p, amt, inv, inlet=0, outlet=0)
        link(p, inp, dryg, inlet=0, outlet=0)
        link(p, inv, dryg, inlet=1, outlet=0)
        link(p, wet, wetg, inlet=0, outlet=0)
        link(p, amt, wetg, inlet=1, outlet=0)
        link(p, dryg, mix, inlet=0, outlet=0)
        link(p, wetg, mix, inlet=1, outlet=0)
        link(p, toggle, idx, inlet=0, outlet=0)
        link(p, idx, ti, inlet=0, outlet=0)
        link(p, ti, sel, inlet=0, outlet=0)
        link(p, inp, sel, inlet=1, outlet=0)
        link(p, mix, sel, inlet=2, outlet=0)
        return sel

    # 1) Chorus: tapin~/tapout~ con LFO
    a_ch = amt01(fx_a["Chorus"])
    ch_ti = box("tapin~ 80")
    ch_to = box("tapout~ 20")
    ch_lfo = box("cycle~ 0.6")
    ch_dep = box("*~ 6")
    ch_off = box("+~ 18")
    link(p, sig, ch_ti, inlet=0, outlet=0)
    link(p, ch_ti, ch_to, inlet=0, outlet=0)
    link(p, d_crate, ch_lfo, inlet=0, outlet=0)
    link(p, ch_lfo, ch_dep, inlet=0, outlet=0)
    link(p, ch_dep, ch_off, inlet=0, outlet=0)
    link(p, ch_off, ch_to, inlet=0, outlet=0)   # tiempo de retardo (ms)
    sig = stage(sig, ch_to, fx_t["Chorus"], a_ch)

    # 2) Excitador: paso-alto + overdrive
    a_ex = amt01(fx_a["Exciter"])
    ex_hp = box("hip~ 3000")
    ex_od = box("overdrive~ 1")
    ex_dr = box("expr 1+$f1*0.09")
    link(p, sig, ex_hp, inlet=0, outlet=0)
    link(p, ex_hp, ex_od, inlet=0, outlet=0)
    link(p, fx_a["Exciter"], ex_dr, inlet=0, outlet=0)
    link(p, ex_dr, ex_od, inlet=1, outlet=0)
    sig = stage(sig, ex_od, fx_t["Exciter"], a_ex)

    # 3) Bitcrush: degrade~ (ratio + bits)
    a_bc = amt01(fx_a["Bitcrush"])
    bc_ratio = box("expr 1-$f1*0.0095")
    bc_bits = box("expr 16-$f1*0.14")
    bc = box("degrade~ 1 24")
    bc_g = box("*~ 0.7")
    link(p, fx_a["Bitcrush"], bc_ratio, inlet=0, outlet=0)
    link(p, fx_a["Bitcrush"], bc_bits, inlet=0, outlet=0)
    link(p, sig, bc, inlet=0, outlet=0)
    link(p, bc_ratio, bc, inlet=1, outlet=0)
    link(p, bc_bits, bc, inlet=2, outlet=0)
    link(p, bc, bc_g, inlet=0, outlet=0)
    sig = stage(sig, bc_g, fx_t["Bitcrush"], a_bc)

    # 4) Saturacion: overdrive~
    a_sat = amt01(fx_a["Saturation"])
    sat = box("overdrive~ 1")
    sat_dr = box("expr 1+$f1*0.09")
    link(p, sig, sat, inlet=0, outlet=0)
    link(p, fx_a["Saturation"], sat_dr, inlet=0, outlet=0)
    link(p, sat_dr, sat, inlet=1, outlet=0)
    sig = stage(sig, sat, fx_t["Saturation"], a_sat)

    # 5) Fuzz: ganancia + clip duro
    a_fz = amt01(fx_a["Fuzz"])
    fz_g = box("*~ 1")
    fz_dr = box("expr 1+$f1*0.09")
    fz_clip = box("clip~ -0.6 0.6")
    fz_post = box("*~ 0.8")
    link(p, sig, fz_g, inlet=0, outlet=0)
    link(p, fx_a["Fuzz"], fz_dr, inlet=0, outlet=0)
    link(p, fz_dr, fz_g, inlet=1, outlet=0)
    link(p, fz_g, fz_clip, inlet=0, outlet=0)
    link(p, fz_clip, fz_post, inlet=0, outlet=0)
    sig = stage(sig, fz_post, fx_t["Fuzz"], a_fz)

    # 6) Delay con retroalimentacion
    a_dl = amt01(fx_a["Delay"])
    dl_sum = box("+~")
    dl_ti = box("tapin~ 1200")
    dl_to = box("tapout~ 320")
    dl_fb = box("*~")
    dl_fbg = box("* 0.01")
    link(p, sig, dl_sum, inlet=0, outlet=0)
    link(p, dl_fb, dl_sum, inlet=1, outlet=0)
    link(p, dl_sum, dl_ti, inlet=0, outlet=0)
    link(p, dl_ti, dl_to, inlet=0, outlet=0)
    link(p, d_dtime, dl_to, inlet=0, outlet=0)   # tiempo de retardo (ms)
    link(p, dl_to, dl_fb, inlet=0, outlet=0)
    link(p, d_dfb, dl_fbg, inlet=0, outlet=0)
    link(p, dl_fbg, dl_fb, inlet=1, outlet=0)
    sig = stage(sig, dl_to, fx_t["Delay"], a_dl)

    # 7) Reverb: cverb~ (tiempo ajustable)
    a_rv = amt01(fx_a["Reverb"])
    rv = box("cverb~ 2500")
    link(p, sig, rv, inlet=0, outlet=0)
    link(p, d_rvsz, rv, inlet=1, outlet=0)
    sig = stage(sig, rv, fx_t["Reverb"], a_rv)

    # 8) Tremolo: LFO unipolar
    a_tr = amt01(fx_a["Tremolo"])
    tr_lfo = box("cycle~ 4")
    tr_uni = box("*~ 0.5")
    tr_off = box("+~ 0.5")
    tr_dep = box("*~")
    tr_neg = box("*~ -1")
    tr_one = box("+~ 1")
    tr_g = box("*~")
    link(p, d_trate, tr_lfo, inlet=0, outlet=0)
    link(p, tr_lfo, tr_uni, inlet=0, outlet=0)
    link(p, tr_uni, tr_off, inlet=0, outlet=0)
    link(p, tr_off, tr_dep, inlet=0, outlet=0)
    link(p, a_tr, tr_dep, inlet=1, outlet=0)
    link(p, tr_dep, tr_neg, inlet=0, outlet=0)
    link(p, tr_neg, tr_one, inlet=0, outlet=0)
    link(p, sig, tr_g, inlet=0, outlet=0)
    link(p, tr_one, tr_g, inlet=1, outlet=0)
    sig = stage(sig, tr_g, fx_t["Tremolo"], a_tr)

    # 9) Sidechain: ducker ritmico (envolvente rapida + recuperacion)
    a_sc = amt01(fx_a["Sidechain"])
    sc_rate = box("expr 1000/$f1")
    sc_metro = box("metro 500")
    sc_lm = box("loadmess 1")
    sc_msg = p.add_message("0 5 1 260",
                           patching_rect=[px[0], px[1], 110, 20])
    px[0] += 150
    sc_env = box("line~")
    sc_inv = box("!- 1")
    sc_amt = box("*")
    sc_tog = box("*")
    sc_one = box("!- 1")
    sc_g = box("*~")
    link(p, d_srate, sc_rate, inlet=0, outlet=0)
    link(p, sc_rate, sc_metro, inlet=1, outlet=0)
    link(p, sc_lm, sc_metro, inlet=0, outlet=0)
    link(p, sc_metro, sc_msg, inlet=0, outlet=0)
    link(p, sc_msg, sc_env, inlet=0, outlet=0)
    link(p, sc_env, sc_inv, inlet=0, outlet=0)
    link(p, sc_inv, sc_amt, inlet=0, outlet=0)
    link(p, a_sc, sc_amt, inlet=1, outlet=0)
    link(p, sc_amt, sc_tog, inlet=0, outlet=0)
    link(p, fx_t["Sidechain"], sc_tog, inlet=1, outlet=0)
    link(p, sc_tog, sc_one, inlet=0, outlet=0)
    link(p, sig, sc_g, inlet=0, outlet=0)
    link(p, sc_one, sc_g, inlet=1, outlet=0)
    sig = sc_g

    # ---- salida ----------------------------------------------------------
    master = box("*~ 0.6")
    po = p.add("plugout~", patching_rect=[940, px[1], 60, 20], numinlets=2,
               numoutlets=0, id=p.get_id("plugout~"))
    link(p, sig, master, inlet=0, outlet=0)
    link(p, master, po, inlet=0, outlet=0)
    link(p, master, po, inlet=1, outlet=0)

    path = os.path.join(DEV, "OpenGrain.amxd")
    finish(p, path, "instrument", 1080)
    return verify(path, "instrument")


# ==========================================================================
# 10) OpenGenius  --  asistente de sonidos de Ableton (estilo iTunes Genius)
# ==========================================================================
# Usa exclusivamente dispositivos, presets, samples y efectos nativos de
# Ableton Live (licencia propia). No descarga, no mueve ni instala nada.
# Crea 3 pistas (kit de batería, sonido, loop) usando LiveAPI a traves de
# [js], segun la descripcion del usuario y el tipo seleccionado.
# ==========================================================================
def build_genius():
    p = Patcher()

    TIPOS = ["Todo", "Sonido", "Loop", "Batería"]

    # ---- interfaz --------------------------------------------------------
    title(p, "OpenGenius", w=320)

    note(p, "Describe el sonido que buscas:", rect=[20, 40, 260, 14],
         pres=[20, 28, 260, 14])
    f_desc = Box(
        maxclass="live.text", text="",
        numinlets=1, numoutlets=1, parameter_enable=0,
        id=p.get_id("live.text.desc"),
        patching_rect=[20, 54, 460, 44],
    )
    p.add_box(f_desc)
    add_to_presentation(f_desc, [20, 42, 460, 44])

    note(p, "Tipo:", rect=[20, 108, 40, 14], pres=[20, 96, 40, 14])
    m_tipo = menu(p, "Tipo", TIPOS, rect=[70, 102, 150, 18],
                  pres=[60, 90, 150, 18], initial=0)

    btn = ui(p, maxclass="live.button", longname="Crear 3 pistas",
             valueof={"parameter_type": 2, "parameter_enum": ["off"],
                      "parameter_mmax": 1.0,
                      "parameter_initial_enable": 1},
             numoutlets=1, outlettype=[""],
             rect=[240, 100, 130, 26], pres=[230, 88, 130, 26],
             comment="Crear", crect=[230, 114, 130, 14],
             annotation="Crea 3 pistas usando solo dispositivos de Ableton")

    note(p, "Resultado:", rect=[20, 142, 80, 14], pres=[20, 130, 80, 14])
    f_out = Box(
        maxclass="live.text", text="Esperando instruccion...",
        numinlets=1, numoutlets=1, parameter_enable=0,
        id=p.get_id("live.text.out"),
        patching_rect=[20, 156, 460, 44],
    )
    p.add_box(f_out)
    add_to_presentation(f_out, [20, 144, 460, 44])

    # ---- puente JS con LiveAPI -------------------------------------------
    JS_CODE = (
        "var desc = \"\";\n"
        "var tipo = \"Todo\";\n"
        "\n"
        "function msg_string(s) {\n"
        "    desc = String(s);\n"
        "}\n"
        "\n"
        "function anything(name, args) {\n"
        "    if (name === \"set_tipo\") {\n"
        "        tipo = String(args[0]);\n"
        "    } else if (name === \"create\") {\n"
        "        createTracks();\n"
        "    }\n"
        "}\n"
        "\n"
        "function createTracks() {\n"
        "    var api = new LiveAPI(this.patcher, notify);\n"
        "    api.path = \"live_set\";\n"
        "    var indices = [];\n"
        "    for (var i = 0; i < 3; i++) {\n"
        "        var idx = api.call(\"count\", \"tracks\");\n"
        "        api.call(\"create_midi_track\", idx);\n"
        "        indices.push(idx);\n"
        "    }\n"
        "    if (tipo === \"Bateria\" || tipo === \"Todo\") {\n"
        "        addDevice(indices[0], \"Drum Rack\");\n"
        "        setTrackName(indices[0], \"Drum Kit: \" + desc);\n"
        "    }\n"
        "    if (tipo === \"Sonido\" || tipo === \"Todo\") {\n"
        "        addDevice(indices[1], \"Operator\");\n"
        "        setTrackName(indices[1], \"Sonido: \" + desc);\n"
        "    }\n"
        "    if (tipo === \"Loop\" || tipo === \"Todo\") {\n"
        "        api.path = \"live_set tracks \" + indices[2];\n"
        "        api.call(\"create_audio_clip\", 0, 4);\n"
        "        setTrackName(indices[2], \"Loop: \" + desc);\n"
        "    }\n"
        "    outlet(0, \"Creado: \" + tipo + \" | \" + desc);\n"
        "    api.close();\n"
        "}\n"
        "\n"
        "function addDevice(trackIdx, deviceName) {\n"
        "    var api = new LiveAPI(this.patcher, notify);\n"
        "    api.path = \"live_set tracks \" + trackIdx + \" devices\";\n"
        "    api.call(\"add_device\", deviceName);\n"
        "    api.close();\n"
        "}\n"
        "\n"
        "function setTrackName(trackIdx, name) {\n"
        "    var api = new LiveAPI(this.patcher, notify);\n"
        "    api.path = \"live_set tracks \" + trackIdx;\n"
        "    api.set(\"name\", name);\n"
        "    api.close();\n"
        "}\n"
        "\n"
        "function notify() {}\n"
    )

    puente = p.add("js", text=JS_CODE,
                   patching_rect=[510, 40, 220, 220],
                   numinlets=2, numoutlets=1,
                   id=p.get_id("js"))

    # descripcion -> inlet 0 del js
    link(p, f_desc, puente, inlet=0, outlet=0)
    # tipo -> prepend set_tipo -> inlet 1 del js
    pp_tipo = p.add_message("prepend set_tipo",
                            patching_rect=[230, 130, 120, 14])
    link(p, m_tipo, pp_tipo, inlet=0, outlet=0)
    link(p, pp_tipo, puente, inlet=1, outlet=0)
    # boton -> mensaje create -> inlet 1 del js
    msg_create = p.add_message("create", patching_rect=[240, 130, 50, 14])
    link(p, btn, msg_create, inlet=0, outlet=0)
    link(p, msg_create, puente, inlet=1, outlet=0)
    # salida del js -> campo de resultado
    link(p, puente, f_out, inlet=0, outlet=0)

    path = os.path.join(DEV, "OpenGenius.amxd")
    finish(p, path, "audio_effect", 720)
    return verify(path, "audio_effect")


if __name__ == "__main__":
    for fn in (build_drummer, build_synth, build_chord, build_openvisual,
               build_growl, build_color, build_nature, build_grain,
               build_genius):
        try:
            info = fn()
            print(json.dumps(info, ensure_ascii=False))
        except Exception as e:
            import traceback
            print("ERROR en %s: %s" % (fn.__name__, e))
            traceback.print_exc()
