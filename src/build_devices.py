#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera los 9 dispositivos Max for Live (.amxd y .maxpat) y recursos MIDI de OpenMAX.

Nota de agente:
    Este diagnostico y correccion fueron realizados por Antigravity
    (agente de codificacion de Google DeepMind) con el modelo Gemini cargado en la sesion.

Correcciones clave para Ableton Live 12 Standard y Max for Live:
  1. Contenedor binario .amxd completo con chunk 'meta' (ampf -> meta -> ptch -> mx@c -> dlst),
     compatible byte a byte con dispositivos congelados (frozen) por Ableton Live / Max.
  2. Soporte de dependencias JavaScript/Node congeladas ('TEXT' en dlst + dependency_cache)
     para OpenGenius (opengenius.js) y OpenVisual (openvisual_node.js), eliminando el codigo
     multilinea invalido dentro de cajas [newobj] y rutas locales de Windows incrustadas.
  3. Reemplazo de 'Operator' (exclusivo de Live Suite) por 'Drift' / 'Simpler' y 'Drum Rack'
     (incluidos en Ableton Live 12 Standard) en OpenGenius.
  4. Correccion de objetos Max/MSP invalidos o desconectados:
     - degrade~ en lugar del inexistente downsample~ (OpenGrowl, OpenColor).
     - tapin~/tapout~ en lugar de realimentacion ilegal sobre delay~ (OpenNature).
     - textedit + route text en lugar de cajas newobj invalidas (OpenVisual, OpenGenius).
     - Paso de audio estereo plugin~ -> plugout~ en utilidades audio_effect (OpenVisual, OpenGenius).
     - pack 0. 10 (float) en vez de pack 0 10 (int, que silenciaba velocidades < 127 en OpenSynth).
     - Conexion real de todos los controles de interfaz en OpenGrowl, OpenColor y OpenNature,
       mas soporte MIDI notein en OpenGrain.
  5. Exportacion adicional de patrones MIDI estandar (.mid) en standard/midi/ para arrastrar
     directamente en Ableton Live 12 Standard sin requerir licencia de Max for Live.

Ejecutar con:
    python3 src/build_devices.py
"""

import json
import os
import shutil
import struct
import sys

from py2max import Patcher, Box
from py2max.m4l import (
    DEVICE_TYPES,
    add_to_presentation,
    ensure_amxd_project_block,
    read_amxd,
    unix_to_max_time,
)

AGENT_NOTE = (
    "Nota de agente: corregido por Antigravity (Google DeepMind) "
    "con el modelo Gemini cargado en la sesion — compatibilidad Ableton Live 12 Standard."
)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
DEV = os.path.join(ROOT, "devices")
STD_MIDI = os.path.join(ROOT, "standard", "midi")
os.makedirs(DEV, exist_ok=True)
os.makedirs(STD_MIDI, exist_ok=True)

MXC_HEADER_SIZE = 16


# --------------------------------------------------------------------------
# Empaquetador binario .amxd compatible con Ableton Live (incluye chunk meta)
# --------------------------------------------------------------------------
def _le32(n):
    return struct.pack("<I", int(n))


def _be32(n):
    return struct.pack(">I", int(n))


def _be64(n):
    return struct.pack(">Q", int(n))


def _pad4(raw):
    rem = len(raw) % 4
    return raw + (b"\x00" * (4 - rem) if rem else b"")


def _iff_field(tag, payload):
    return tag.encode("ascii") + _be32(8 + len(payload)) + payload


def _make_dire_entry(file_type, filename, size, offset, flag, mtime_hfs):
    fields = b"".join([
        _iff_field("type", file_type.encode("ascii")),
        _iff_field("fnam", _pad4(filename.encode("utf-8") + b"\x00")),
        _iff_field("sz32", _be32(size)),
        _iff_field("of32", _be32(offset)),
        _iff_field("vers", _be32(0)),
        _iff_field("flag", _be32(flag)),
        _iff_field("mdat", _be32(mtime_hfs)),
    ])
    return b"dire" + _be32(8 + len(fields)) + fields


def write_amxd_ableton(path, patcher_dict, *, device_type, dependencies=None, mtime=None):
    """Escribe un archivo .amxd congelado con cabecera completa ampf + meta + ptch."""
    if mtime is None:
        mtime = unix_to_max_time()

    dependencies = list(dependencies or [])
    ensure_amxd_project_block(patcher_dict, device_type=device_type, mtime=mtime)
    inner = patcher_dict["patcher"]

    if dependencies:
        inner["dependency_cache"] = [
            {"name": fname, "bootpath": ".", "type": "TEXT", "implicit": 1}
            for fname, _ in dependencies
        ]
        proj_contents = inner.get("project", {}).setdefault("contents", {})
        code_map = proj_contents.setdefault("code", {})
        for fname, _ in dependencies:
            code_map[fname] = {"kind": "javascript", "local": 1}

    json_bytes = json.dumps(patcher_dict, ensure_ascii=False, indent=2).encode("utf-8")
    json_with_nul = json_bytes + b"\x00"

    files = [("JSON", os.path.basename(path), json_with_nul, 0x11)]
    for dep_name, dep_bytes in dependencies:
        files.append(("TEXT", dep_name, dep_bytes, 0x00))

    data_region = bytearray()
    dire_chunks = []
    for ftype, fname, fdata, flag in files:
        offset = MXC_HEADER_SIZE + len(data_region)
        data_region.extend(fdata)
        dire_chunks.append(_make_dire_entry(ftype, fname, len(fdata), offset, flag, mtime))

    dire_all = b"".join(dire_chunks)
    dlst = b"dlst" + _be32(8 + len(dire_all)) + dire_all
    footer_offset = MXC_HEADER_SIZE + len(data_region)

    mxc_blob = (
        b"mx@c"
        + _be32(MXC_HEADER_SIZE)
        + _be64(footer_offset)
        + bytes(data_region)
        + dlst
    )

    tag = DEVICE_TYPES[device_type]
    out = bytearray()
    out += b"ampf" + _le32(4) + tag
    out += b"meta" + _le32(4) + _le32(7)
    out += b"ptch" + _le32(len(mxc_blob)) + mxc_blob

    with open(path, "wb") as f:
        f.write(bytes(out))


# --------------------------------------------------------------------------
# Exportador MIDI estandar (.mid SMF formato 0) para Ableton Live 12 Standard
# --------------------------------------------------------------------------
def _vlq(val):
    val = int(val)
    out = [val & 0x7F]
    val >>= 7
    while val > 0:
        out.append((val & 0x7F) | 0x80)
        val >>= 7
    out.reverse()
    return bytes(out)


def write_midi_file(path, notes, bpm=120, ppq=480, total_beats=16.0):
    """Escribe un archivo MIDI estandar (.mid) sin dependencias externas.

    notes: lista de (pitch, start_beat, duration_beats, velocity)
    """
    events = []
    us_per_beat = int(round(60_000_000 / float(bpm)))
    events.append((0, 0, b"\xFF\x51\x03" + struct.pack(">I", us_per_beat)[1:]))

    for pitch, start_b, dur_b, vel in notes:
        t_on = max(0, int(round(start_b * ppq)))
        t_off = max(t_on + 1, int(round((start_b + dur_b) * ppq)))
        p = max(0, min(127, int(pitch)))
        v = max(1, min(127, int(vel)))
        events.append((t_on, 2, bytes([0x90, p, v])))
        events.append((t_off, 1, bytes([0x80, p, 0])))

    end_tick = max(int(round(total_beats * ppq)), max((e[0] for e in events), default=0) + 1)
    events.sort(key=lambda e: (e[0], e[1]))

    track_data = bytearray()
    last_tick = 0
    for tick, _, payload in events:
        track_data.extend(_vlq(tick - last_tick))
        track_data.extend(payload)
        last_tick = tick

    track_data.extend(_vlq(max(0, end_tick - last_tick)))
    track_data.extend(b"\xFF\x2F\x00")

    header = b"MThd" + struct.pack(">IHHH", 6, 0, 1, ppq)
    track = b"MTrk" + struct.pack(">I", len(track_data)) + bytes(track_data)
    with open(path, "wb") as f:
        f.write(header + track)


# --------------------------------------------------------------------------
# Helpers de interfaz Max for Live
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
        patching_rect=[int(round(x)) for x in rect],
        saved_attribute_attributes={"valueof": v},
        varname=longname,
        **extra,
    )
    p.add_box(box)
    add_to_presentation(box, [int(round(x)) for x in pres])
    if comment:
        c = p.add_comment(
            comment,
            patching_rect=[int(round(rect[0])), int(round(rect[1] + rect[3] + 4)),
                           int(round(max(rect[2], 70))), 14],
        )
        add_to_presentation(c, [int(round(x)) for x in (crect or pres)])
    return box


def title(p, text, w=180):
    c = p.add_comment(text, patching_rect=[10, 10, w, 22], fontsize=16, fontface=1)
    add_to_presentation(c, [10, 6, w, 22])
    return c


def note(p, text, rect, pres):
    c = p.add_comment(text, patching_rect=[int(round(x)) for x in rect])
    add_to_presentation(c, [int(round(x)) for x in pres])
    return c


def agent_stamp(p):
    """Deja constancia del agente y modelo en la vista de edicion del patch."""
    return p.add_comment(AGENT_NOTE, patching_rect=[10, 560, 680, 18])


def text_input(p, initial_text, rect, pres):
    """Cuadro de entrada de texto real (textedit) en lugar de newobj/live.text roto."""
    box = Box(
        maxclass="textedit",
        text=initial_text,
        numinlets=1,
        numoutlets=4,
        outlettype=["", "int", "", ""],
        id=p.get_id("textedit"),
        patching_rect=[int(round(x)) for x in rect],
        lines=1,
        keymode=1,
    )
    p.add_box(box)
    add_to_presentation(box, [int(round(x)) for x in pres])
    return box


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
        "coll %s @embed 1" % name,
        coll_data=data,
        saved_object_attributes={"embed": 1},
    )


def link(p, src, dst, inlet=0, outlet=0):
    return p.link(src, dst, inlet=inlet, outlet=outlet)


def finish(p, path, device_type, width, dependencies=None):
    agent_stamp(p)
    p.enable_presentation(devicewidth=width)
    p.enforce_integer_coords()
    data = p.to_dict()

    deps_payload = []
    for dep_src in (dependencies or []):
        dep_name = os.path.basename(dep_src)
        with open(dep_src, "rb") as df:
            raw = df.read()
        deps_payload.append((dep_name, raw))
        dst_copy = os.path.join(DEV, dep_name)
        if os.path.abspath(dep_src) != os.path.abspath(dst_copy):
            shutil.copyfile(dep_src, dst_copy)

    write_amxd_ableton(
        path,
        data,
        device_type=device_type,
        dependencies=deps_payload,
    )

    maxpat = os.path.splitext(path)[0] + ".maxpat"
    with open(maxpat, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    return path


def verify(path, device_type):
    raw = open(path, "rb").read()
    has_meta = (raw[12:16] == b"meta" and raw[24:28] == b"ptch")
    d, dt = read_amxd(path)
    inner = d["patcher"]
    boxes = inner.get("boxes", [])
    lines = inner.get("lines", [])
    ui_boxes = [b["box"] for b in boxes if b["box"].get("presentation")]
    bad_ui = [
        b.get("varname")
        for b in ui_boxes
        if b.get("parameter_enable") and "saved_attribute_attributes" not in b
    ]
    bad_newobj = []
    for b in boxes:
        bx = b["box"]
        if bx.get("maxclass") == "newobj":
            txt = bx.get("text", "")
            first = txt.split()[0] if txt.strip() else ""
            if "\n" in txt or first in ("downsample~", "python", "letras.txt", "fondo.svg", "var"):
                bad_newobj.append(txt[:40])
    ids = [b["box"].get("id") for b in boxes]
    return {
        "file": os.path.basename(path),
        "type": dt,
        "ok_type": dt == device_type,
        "has_meta_chunk": has_meta,
        "boxes": len(boxes),
        "lines": len(lines),
        "ids_unicos": len(ids) == len(set(ids)),
        "ui_presentacion": len(ui_boxes),
        "ui_sin_param": bad_ui,
        "bad_newobj": bad_newobj,
        "openinpresentation": inner.get("openinpresentation"),
        "devicewidth": inner.get("devicewidth"),
        "bytes": os.path.getsize(path),
    }


# ==========================================================================
# Datos compartidos de patrones y acordes (usados por .amxd y standard/midi)
# ==========================================================================
DRUM_PATTERNS = ["Rock", "Funk", "Techno", "Hip Hop", "Breaks"]
DRUM_NOTES = {"kick": 36, "snare": 38, "chat": 42, "ohat": 46}
DRUM_STEPS = [
    {"kick": [0, 8],         "snare": [4, 12],     "chat": [0, 2, 4, 6, 8, 10, 12, 14], "ohat": []},
    {"kick": [0, 6, 10],     "snare": [4, 12],     "chat": [0, 2, 4, 6, 8, 10, 12, 14], "ohat": [14]},
    {"kick": [0, 4, 8, 12],  "snare": [8],         "chat": [2, 6, 10, 14],              "ohat": []},
    {"kick": [0, 7, 10],     "snare": [4, 12],     "chat": [0, 2, 4, 6, 8, 10, 12, 14], "ohat": []},
    {"kick": [0, 10],        "snare": [4, 11, 12], "chat": [0, 2, 4, 6, 8, 10, 12, 14], "ohat": [14]},
]

CHORD_NAMES = ["Major", "Minor", "Dom 7", "Major 7", "Minor 7", "Sus 4", "Dim", "Aug"]
CHORD_INTERVALS = [
    [4, 7, 12],   # Major
    [3, 7, 12],   # Minor
    [4, 7, 10],   # Dom 7
    [4, 7, 11],   # Major 7
    [3, 7, 10],   # Minor 7
    [5, 7, 12],   # Sus 4
    [3, 6, 9],    # Dim
    [4, 8, 12],   # Aug
]


def export_standard_midi_files():
    """Genera clips .mid listos para arrastrar en Ableton Live 12 Standard."""
    generated = []
    for idx, name in enumerate(DRUM_PATTERNS):
        pat = DRUM_STEPS[idx]
        notes = []
        for bar in range(4):
            for step in range(16):
                beat = bar * 4.0 + step * 0.25
                for voice, pitch in DRUM_NOTES.items():
                    if step in pat[voice]:
                        vel = 112 if voice in ("kick", "snare") else 86
                        notes.append((pitch, beat, 0.2, vel))
        slug = name.replace(" ", "")
        out = os.path.join(STD_MIDI, "OpenDrummer_%02d_%s.mid" % (idx + 1, slug))
        write_midi_file(out, notes, bpm=120, total_beats=16.0)
        generated.append(os.path.basename(out))

    roots = [60, 57, 65, 67]  # C4 - A3 - F4 - G4
    for idx, name in enumerate(CHORD_NAMES):
        ivs = [0] + CHORD_INTERVALS[idx]
        notes = []
        for bar, root in enumerate(roots):
            for iv in ivs:
                notes.append((root + iv, bar * 4.0, 3.85, 96))
        slug = name.replace(" ", "")
        out = os.path.join(STD_MIDI, "OpenChord_%02d_%s.mid" % (idx + 1, slug))
        write_midi_file(out, notes, bpm=120, total_beats=16.0)
        generated.append(os.path.basename(out))
    return generated


# ==========================================================================
# 1) OpenDrummer  --  efecto MIDI, secuenciador de bateria de 16 pasos
# ==========================================================================
def build_drummer():
    p = Patcher()

    title(p, "OpenDrummer")
    m_pat = menu(p, "Pattern", DRUM_PATTERNS, rect=[20, 60, 120, 15], pres=[10, 38, 120, 15])
    m_run = runtoggle(p, rect=[170, 58, 16, 16], pres=[150, 36, 16, 16])
    d_vel = dial(p, "Velocity", 1, 127, 100, rect=[220, 58, 44, 47], pres=[210, 34, 44, 47])
    d_dec = dial(p, "Decay", 10, 1000, 100, rect=[290, 58, 44, 47], pres=[280, 34, 44, 47])
    note(p, "Sincronizado con el transporte de Live:\npulsa Play y Run para que suene.",
         rect=[20, 130, 260, 34], pres=[10, 112, 320, 34])

    mi = p.add("midiin")
    metro = p.add("metro 16n @autostart 0 @quantize 16n")
    cnt = p.add("counter 0 15")
    mul = p.add("* 16")
    add = p.add("+ 0")
    sel = p.add("select 0")
    mn = p.add("makenote 100 100")
    pk = p.add("pack 0 0")
    mf = p.add("midiformat")
    mo = p.add("midiout")

    link(p, mi, mo, inlet=0, outlet=0)            # MIDI thru para no bloquear notas entrantes
    link(p, m_run, metro, inlet=0, outlet=0)
    link(p, metro, cnt, inlet=0, outlet=0)
    link(p, m_pat, mul, inlet=0, outlet=0)
    link(p, mul, add, inlet=1, outlet=0)
    link(p, cnt, add, inlet=0, outlet=0)

    colls = []
    for voice in ("kick", "snare", "chat", "ohat"):
        entries = {}
        for pi, pat in enumerate(DRUM_STEPS):
            for st in range(16):
                entries[pi * 16 + st] = [DRUM_NOTES[voice] if st in pat[voice] else 0]
        colls.append(coll_box(p, voice, entries))

    for c in colls:
        link(p, add, c, inlet=0, outlet=0)
        link(p, c, sel, inlet=0, outlet=0)

    link(p, sel, mn, inlet=0, outlet=1)
    link(p, d_vel, mn, inlet=1, outlet=0)
    link(p, d_dec, mn, inlet=2, outlet=0)
    link(p, mn, pk, inlet=0, outlet=0)
    link(p, mn, pk, inlet=1, outlet=1)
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
    d_res = dial(p, "Resonance", 0, 0.95, 0.15, rect=[190, 58, 44, 47], pres=[180, 34, 44, 47])
    d_lvl = dial(p, "Level", 0, 1, 0.7, rect=[260, 58, 44, 47], pres=[250, 34, 44, 47])
    note(p, "Instrumento: colocalo en una pista MIDI\ny toca con tu teclado.",
         rect=[20, 130, 260, 34], pres=[10, 112, 320, 34])

    ni = p.add("notein")
    mf2f = p.add("mtof")
    saw = p.add("saw~")
    cyc = p.add("cycle~")
    wsel = p.add("+ 1")
    ssel = p.add("selector~ 2")
    ini = p.add("loadmess 1")
    lo = p.add("lores~ 2500 0.15")

    link(p, ni, mf2f, inlet=0, outlet=0)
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

    # Envolvente: pack 0. 10 (float) para no truncar velocidades < 127 a cero
    scl = p.add("scale 0 127 0. 1.")
    pkA = p.add("pack 0. 10")
    selz = p.add("select 0")
    msgOff = p.add_message("0. 100")
    ln = p.add("line~")

    link(p, ni, selz, inlet=0, outlet=1)
    link(p, selz, msgOff, inlet=0, outlet=0)
    link(p, msgOff, ln, inlet=0, outlet=0)
    link(p, selz, scl, inlet=0, outlet=1)
    link(p, scl, pkA, inlet=0, outlet=0)
    link(p, pkA, ln, inlet=0, outlet=0)

    va = p.add("*~ 0.7")
    aud = p.add("*~")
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

    title(p, "OpenChord")
    m_ch = menu(p, "Chord", CHORD_NAMES, rect=[20, 60, 130, 15], pres=[10, 38, 130, 15])
    d_vel = dial(p, "Velocity", 1, 127, 100, rect=[180, 58, 44, 47], pres=[170, 34, 44, 47])
    d_hld = dial(p, "Hold", 50, 4000, 600, rect=[250, 58, 44, 47], pres=[240, 34, 44, 47])
    note(p, "La nota original pasa tal cual; se anaden\n3 notas superiores con el acorde elegido.",
         rect=[20, 130, 320, 34], pres=[10, 112, 360, 34])

    mi = p.add("midiin")
    mo = p.add("midiout")
    link(p, mi, mo, inlet=0, outlet=0)

    mp = p.add("midiparse")
    un = p.add("unpack 0 0")
    st = p.add("stripnote")
    link(p, mi, mp, inlet=0, outlet=0)
    link(p, mp, un, inlet=0, outlet=0)
    link(p, un, st, inlet=0, outlet=0)
    link(p, un, st, inlet=1, outlet=1)

    cch = coll_box(p, "chords", {i: iv for i, iv in enumerate(CHORD_INTERVALS)})
    init_ch = p.add("loadmess 0")
    un3 = p.add("unpack 0 0 0")
    link(p, init_ch, cch, inlet=0, outlet=0)
    link(p, m_ch, cch, inlet=0, outlet=0)
    link(p, cch, un3, inlet=0, outlet=0)

    mf = p.add("midiformat")
    pk = p.add("pack 0 0")
    link(p, pk, mf, inlet=0, outlet=0)
    link(p, mf, mo, inlet=0, outlet=0)

    for i, iv in enumerate([4, 7, 12]):
        adder = p.add("+ %d" % iv)
        mn = p.add("makenote 100 600")
        link(p, un3, adder, inlet=1, outlet=i)
        link(p, st, adder, inlet=0, outlet=0)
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
def build_openvisual():
    p = Patcher()

    MODOS = ["Letras (marcadas)", "Texto plano (auto)", "SVG (sin letra)"]

    title(p, "OpenVisual", w=260)

    m_mode = menu(p, "Modo", MODOS, rect=[20, 50, 190, 18],
                  pres=[10, 38, 190, 18], initial=0)
    note(p, "Letras (.txt):", rect=[220, 34, 100, 14], pres=[210, 22, 100, 14])
    f_lyr = text_input(p, "letras.txt", rect=[220, 50, 280, 20], pres=[210, 38, 280, 20])
    note(p, "Fondo (.svg):", rect=[510, 34, 100, 14], pres=[500, 22, 100, 14])
    f_svg = text_input(p, "fondo.svg", rect=[510, 50, 220, 20], pres=[500, 38, 220, 20])

    d_r = dial(p, "Color R", 0, 255, 255, rect=[20, 96, 44, 47], pres=[10, 82, 44, 47])
    d_g = dial(p, "Color G", 0, 255, 255, rect=[80, 96, 44, 47], pres=[70, 82, 44, 47])
    d_b = dial(p, "Color B", 0, 255, 255, rect=[140, 96, 44, 47], pres=[130, 82, 44, 47])

    def efecto(nombre, longname, x, xdial, vmin, vmax, vinit):
        t = ui(p, maxclass="live.toggle", longname=longname,
               valueof={"parameter_type": 2, "parameter_enum": ["off", "on"],
                        "parameter_mmax": 1.0, "parameter_initial": [0],
                        "parameter_initial_enable": 1},
               numoutlets=1, outlettype=[""],
               rect=[x, 98, 16, 16],
               pres=[x, 86, 16, 16], comment=longname,
               crect=[x, 134, 85, 14], rounded=32.0,
               annotation="Activa/desactiva %s." % nombre)
        d = ui(p, maxclass="live.dial", longname=longname + " amt",
               valueof={"parameter_type": 0,
                        "parameter_mmin": float(vmin),
                        "parameter_mmax": float(vmax),
                        "parameter_initial": [float(vinit)],
                        "parameter_initial_enable": 1},
               numoutlets=2, outlettype=["", "float"],
               rect=[xdial, 86, 44, 47], pres=[xdial, 82, 44, 47],
               annotation="Cantidad de %s." % nombre)
        return t, d

    t_gr, d_gr = efecto("grano", "Grano", 210, 232, 0, 100, 15)
    t_cr, d_cr = efecto("cromatica", "Aber. Cromatica", 300, 322, 0, 20, 3)
    t_fs, d_fs = efecto("fisheye", "Ojo de Pez", 390, 412, 0, 100, 60)
    t_gs, d_gs = efecto("gaussiano", "Desenfoque", 480, 502, 0, 25, 4)

    t_sync = ui(p, maxclass="live.toggle", longname="Sync Transporte",
                valueof={"parameter_type": 2, "parameter_enum": ["off", "on"],
                         "parameter_mmax": 1.0, "parameter_initial": [1],
                         "parameter_initial_enable": 1},
                numoutlets=1, outlettype=[""],
                rect=[575, 88, 16, 16], pres=[570, 86, 16, 16],
                comment="Sync", crect=[590, 86, 45, 14], rounded=32.0,
                annotation="Sincroniza con el transporte de Ableton.")

    btn_iniciar = ui(p, maxclass="live.button", longname="Iniciar Motor",
                     valueof={"parameter_type": 2, "parameter_enum": ["off", "on"],
                              "parameter_mmax": 1.0,
                              "parameter_initial_enable": 0},
                     numoutlets=1, outlettype=[""],
                     rect=[650, 84, 24, 24], pres=[645, 82, 24, 24],
                     comment="Iniciar", crect=[674, 86, 55, 14],
                     annotation="Lanza el motor OpenCV con los valores actuales.")
    btn_detener = ui(p, maxclass="live.button", longname="Detener Motor",
                     valueof={"parameter_type": 2, "parameter_enum": ["off", "on"],
                              "parameter_mmax": 1.0,
                              "parameter_initial_enable": 0},
                     numoutlets=1, outlettype=[""],
                     rect=[650, 116, 24, 24], pres=[645, 114, 24, 24],
                     comment="Detener", crect=[674, 118, 55, 14],
                     annotation="Detiene el motor OpenCV.")

    status_lbl = note(
        p,
        "Audio thru activo | Motor OpenCV multiplataforma (Node for Max)",
        rect=[20, 170, 520, 18],
        pres=[10, 150, 710, 18],
    )

    # Paso de audio estereo intacto (evita silenciar la pista de audio en Live)
    ai = p.add("plugin~", patching_rect=[20, 220, 60, 20])
    po = p.add("plugout~", patching_rect=[100, 220, 60, 20])
    link(p, ai, po, inlet=0, outlet=0)
    link(p, ai, po, inlet=1, outlet=1)

    # Lectura reglamentaria de current_song_time via live.thisdevice -> live.path -> live.object
    thisdev = p.add("live.thisdevice", patching_rect=[200, 220, 95, 20],
                    numinlets=1, numoutlets=2, outlettype=["bang", "int"])
    msg_path = p.add_message("path live_set", patching_rect=[200, 248, 85, 20])
    lpath = p.add("live.path", patching_rect=[200, 276, 65, 20],
                  numinlets=1, numoutlets=3, outlettype=["", "", ""])
    lobj = p.add("live.object", patching_rect=[200, 308, 80, 20],
                 numinlets=2, numoutlets=1, outlettype=[""])
    rt_time = p.add("route current_song_time", patching_rect=[200, 336, 150, 20])
    pp_time = p.add("prepend time", patching_rect=[200, 364, 95, 20])

    lm_sync = p.add("loadmess 1", patching_rect=[320, 220, 75, 20])
    metro = p.add("metro 200", patching_rect=[320, 248, 75, 20])
    msg_get = p.add_message("get current_song_time", patching_rect=[320, 276, 135, 20])

    link(p, thisdev, msg_path, inlet=0, outlet=0)
    link(p, msg_path, lpath, inlet=0, outlet=0)
    link(p, lpath, lobj, inlet=1, outlet=0)
    link(p, lm_sync, metro, inlet=0, outlet=0)
    link(p, t_sync, metro, inlet=0, outlet=0)
    link(p, metro, msg_get, inlet=0, outlet=0)
    link(p, msg_get, lobj, inlet=0, outlet=0)
    link(p, lobj, rt_time, inlet=0, outlet=0)
    link(p, rt_time, pp_time, inlet=0, outlet=0)

    # Puente Node for Max congelado en el .amxd (sin rutas locales de Windows)
    puente = p.add("node.script openvisual_node.js @autostart 1",
                   patching_rect=[480, 308, 250, 22],
                   numinlets=1, numoutlets=2, outlettype=["", ""])
    rt_status = p.add("route status", patching_rect=[480, 340, 90, 20])
    pp_set = p.add("prepend set", patching_rect=[480, 368, 85, 20])
    link(p, pp_time, puente, inlet=0, outlet=0)
    link(p, puente, rt_status, inlet=0, outlet=0)
    link(p, rt_status, pp_set, inlet=0, outlet=0)
    link(p, pp_set, status_lbl, inlet=0, outlet=0)

    rt_lyr = p.add("route text", patching_rect=[20, 260, 75, 20])
    rt_svg = p.add("route text", patching_rect=[110, 260, 75, 20])
    link(p, f_lyr, rt_lyr, inlet=0, outlet=0)
    link(p, f_svg, rt_svg, inlet=0, outlet=0)

    pp_y = 300

    def wire_param(cmd_name, src_box):
        nonlocal pp_y
        pp = p.add("prepend %s" % cmd_name, patching_rect=[20, pp_y, 160, 20])
        pp_y += 22
        link(p, src_box, pp, inlet=0, outlet=0)
        link(p, pp, puente, inlet=0, outlet=0)

    wire_param("set_mode", m_mode)
    wire_param("set_lyrics", rt_lyr)
    wire_param("set_svg", rt_svg)
    wire_param("set_r", d_r)
    wire_param("set_g", d_g)
    wire_param("set_b", d_b)
    wire_param("set_grain", t_gr)
    wire_param("set_grain_amt", d_gr)
    wire_param("set_chromatic", t_cr)
    wire_param("set_chromatic_amt", d_cr)
    wire_param("set_fisheye", t_fs)
    wire_param("set_fisheye_amt", d_fs)
    wire_param("set_gaussian", t_gs)
    wire_param("set_gaussian_amt", d_gs)

    # Al pulsar Iniciar, volcamos primero ambos textedit y luego enviamos launch
    trig_start = p.add("t b b", patching_rect=[500, 220, 50, 20])
    msg_launch = p.add_message("launch", patching_rect=[500, 252, 55, 20])
    msg_stop = p.add_message("stop", patching_rect=[580, 252, 45, 20])

    link(p, btn_iniciar, trig_start, inlet=0, outlet=0)
    link(p, trig_start, f_lyr, inlet=0, outlet=1)
    link(p, trig_start, f_svg, inlet=0, outlet=1)
    link(p, trig_start, msg_launch, inlet=0, outlet=0)
    link(p, msg_launch, puente, inlet=0, outlet=0)
    link(p, btn_detener, msg_stop, inlet=0, outlet=0)
    link(p, msg_stop, puente, inlet=0, outlet=0)

    path = os.path.join(DEV, "OpenVisual.amxd")
    finish(
        p,
        path,
        "audio_effect",
        740,
        dependencies=[os.path.join(SRC, "openvisual_node.js")],
    )
    return verify(path, "audio_effect")


# ==========================================================================
# 5) OpenGrowl  --  efecto de audio, growls de Dubstep / DnB / Hybrid Trap
# ==========================================================================
def build_growl():
    p = Patcher()

    MODOS = ["Dubstep", "Drum & Bass", "Hybrid Trap"]

    title(p, "OpenGrowl", w=240)
    m_mode = menu(p, "Modo", MODOS, rect=[20, 50, 150, 18], pres=[10, 36, 150, 18], initial=0)
    d_drive = dial(p, "Drive", 0, 100, 40, rect=[20, 95, 44, 47], pres=[10, 76, 44, 47])
    d_cut = dial(p, "Filtro Hz", 60, 8000, 800, rect=[80, 95, 44, 47], pres=[72, 76, 44, 47])
    d_res = dial(p, "Resonancia", 0, 0.95, 0.45, rect=[140, 95, 44, 47], pres=[134, 76, 44, 47])
    d_rate = dial(p, "Wobble rate", 0.1, 20, 6, rect=[200, 95, 44, 47], pres=[196, 76, 44, 47])
    d_depth = dial(p, "Wobble depth", 0, 100, 55, rect=[260, 95, 44, 47], pres=[258, 76, 44, 47])
    d_bit = dial(p, "Bitcrush", 0, 24, 6, rect=[320, 95, 44, 47], pres=[320, 76, 44, 47])
    d_lvl = dial(p, "Nivel", 0, 1, 0.8, rect=[380, 95, 44, 47], pres=[382, 76, 44, 47])

    # Modo ajusta caracter de drive y amplitud de wobble: [factor_drive, factor_wobble_hz]
    cmode = coll_box(p, "growl_modes", {
        0: [1.0, 14.0],   # Dubstep: wobble profundo
        1: [1.35, 22.0],  # Drum & Bass: barrido neuro mas abierto
        2: [1.75, 9.0],   # Hybrid Trap: saturacion agresiva y filtro cerrado
    })
    lm_mode = p.add("loadmess 0", patching_rect=[20, 200, 70, 20])
    un_mode = p.add("unpack 1. 14.", patching_rect=[20, 260, 95, 20])
    link(p, lm_mode, cmode, inlet=0, outlet=0)
    link(p, m_mode, cmode, inlet=0, outlet=0)
    link(p, cmode, un_mode, inlet=0, outlet=0)

    # Entrada estereo sumada y procesada con saturacion tanh~, wobble lores~ y degrade~
    ai = p.add("plugin~", patching_rect=[150, 200, 60, 20])
    in_sum = p.add("+~", patching_rect=[150, 232, 40, 20])
    in_half = p.add("*~ 0.5", patching_rect=[150, 262, 55, 20])
    link(p, ai, in_sum, inlet=0, outlet=0)
    link(p, ai, in_sum, inlet=1, outlet=1)
    link(p, in_sum, in_half, inlet=0, outlet=0)

    drv_expr = p.add("expr (1. + $f1 * 0.12) * $f2", patching_rect=[240, 232, 180, 20])
    dist = p.add("*~ 2.0", patching_rect=[240, 262, 55, 20])
    tanh = p.add("tanh~", patching_rect=[240, 292, 50, 20])
    link(p, d_drive, drv_expr, inlet=0, outlet=0)
    link(p, un_mode, drv_expr, inlet=1, outlet=0)
    link(p, in_half, dist, inlet=0, outlet=0)
    link(p, drv_expr, dist, inlet=1, outlet=0)
    link(p, dist, tanh, inlet=0, outlet=0)

    lfo = p.add("cycle~ 6", patching_rect=[440, 200, 65, 20])
    wob_hz = p.add("expr $f1 * $f2", patching_rect=[440, 232, 110, 20])
    lfo_amp = p.add("*~ 400", patching_rect=[440, 262, 60, 20])
    lfo_off = p.add("+~ 800", patching_rect=[440, 292, 60, 20])
    cut_clip = p.add("clip~ 50. 12000.", patching_rect=[440, 322, 110, 20])
    lf = p.add("lores~ 800 0.45", patching_rect=[240, 352, 105, 20])

    link(p, d_rate, lfo, inlet=0, outlet=0)
    link(p, d_depth, wob_hz, inlet=0, outlet=0)
    link(p, un_mode, wob_hz, inlet=1, outlet=1)
    link(p, lfo, lfo_amp, inlet=0, outlet=0)
    link(p, wob_hz, lfo_amp, inlet=1, outlet=0)
    link(p, lfo_amp, lfo_off, inlet=0, outlet=0)
    link(p, d_cut, lfo_off, inlet=1, outlet=0)
    link(p, lfo_off, cut_clip, inlet=0, outlet=0)

    link(p, tanh, lf, inlet=0, outlet=0)
    link(p, cut_clip, lf, inlet=1, outlet=0)
    link(p, d_res, lf, inlet=2, outlet=0)

    # Bitcrush real en MSP: degrade~ <sr_ratio> <bits> (reemplaza downsample~ inexistente)
    sr_expr = p.add("expr 1. - ($f1 / 24.) * 0.85", patching_rect=[440, 352, 175, 20])
    bt_expr = p.add("expr 24. - ($f1 * 0.83)", patching_rect=[440, 382, 160, 20])
    deg = p.add("degrade~ 1. 16", patching_rect=[240, 392, 105, 20])
    gain = p.add("*~ 0.8", patching_rect=[240, 426, 60, 20])
    po = p.add("plugout~", patching_rect=[240, 460, 65, 20])

    link(p, d_bit, sr_expr, inlet=0, outlet=0)
    link(p, d_bit, bt_expr, inlet=0, outlet=0)
    link(p, lf, deg, inlet=0, outlet=0)
    link(p, sr_expr, deg, inlet=1, outlet=0)
    link(p, bt_expr, deg, inlet=2, outlet=0)
    link(p, deg, gain, inlet=0, outlet=0)
    link(p, d_lvl, gain, inlet=1, outlet=0)
    link(p, gain, po, inlet=0, outlet=0)
    link(p, gain, po, inlet=1, outlet=0)

    path = os.path.join(DEV, "OpenGrowl.amxd")
    finish(p, path, "audio_effect", 450)
    return verify(path, "audio_effect")


# ==========================================================================
# 6) OpenColor  --  efecto de audio, Color Bass y Chiptune
# ==========================================================================
def build_color():
    p = Patcher()

    MODOS = ["Color Bass", "Chiptune"]
    WAVES = ["Pulse", "Square", "Saw", "Noise"]

    title(p, "OpenColor", w=240)
    m_mode = menu(p, "Modo", MODOS, rect=[20, 50, 120, 18], pres=[10, 36, 120, 18], initial=0)
    m_wave = menu(p, "Osc", WAVES, rect=[160, 50, 110, 18], pres=[142, 36, 110, 18], initial=0)
    d_bit = dial(p, "Bitcrush", 0, 24, 6, rect=[20, 95, 44, 47], pres=[10, 76, 44, 47])
    d_rate = dial(p, "Arp rate", 0.2, 30, 8, rect=[80, 95, 44, 47], pres=[72, 76, 44, 47])
    d_cut = dial(p, "Filtro Hz", 100, 10000, 1800, rect=[140, 95, 44, 47], pres=[134, 76, 44, 47])
    d_res = dial(p, "Resonancia", 0, 0.95, 0.6, rect=[200, 95, 44, 47], pres=[196, 76, 44, 47])
    d_mix = dial(p, "Mix seco/wet", 0, 100, 55, rect=[260, 95, 44, 47], pres=[258, 76, 44, 47])
    d_lvl = dial(p, "Nivel", 0, 1, 0.8, rect=[320, 95, 44, 47], pres=[320, 76, 44, 47])

    # Entrada real desde la pista de audio (antes estaba desconectada)
    ai = p.add("plugin~", patching_rect=[20, 200, 60, 20])
    in_sum = p.add("+~", patching_rect=[20, 232, 40, 20])
    dry = p.add("*~ 0.5", patching_rect=[20, 262, 55, 20])
    link(p, ai, in_sum, inlet=0, outlet=0)
    link(p, ai, in_sum, inlet=1, outlet=1)
    link(p, in_sum, dry, inlet=0, outlet=0)

    # Seguidor de envolvente para que Chiptune solo suene cuando entra audio
    ab = p.add("abs~", patching_rect=[100, 232, 45, 20])
    env = p.add("slide~ 32 2048", patching_rect=[100, 262, 95, 20])
    env_boost = p.add("*~ 2.2", patching_rect=[100, 292, 55, 20])
    env_clip = p.add("clip~ 0. 1.", patching_rect=[100, 322, 75, 20])
    link(p, dry, ab, inlet=0, outlet=0)
    link(p, ab, env, inlet=0, outlet=0)
    link(p, env, env_boost, inlet=0, outlet=0)
    link(p, env_boost, env_clip, inlet=0, outlet=0)

    # Arpegiador escalonado por cuantizacion de phasor~ (acorde Color Bass)
    arp = p.add("phasor~ 8", patching_rect=[230, 200, 75, 20])
    arp_step = p.add("*~ 4.", patching_rect=[230, 230, 50, 20])
    arp_tr = p.add("trunc~", patching_rect=[230, 260, 55, 20])
    arp_semi = p.add("*~ 4.", patching_rect=[230, 290, 50, 20])
    arp_freq = p.add("+~ 220.", patching_rect=[230, 320, 65, 20])
    link(p, d_rate, arp, inlet=0, outlet=0)
    link(p, arp, arp_step, inlet=0, outlet=0)
    link(p, arp_step, arp_tr, inlet=0, outlet=0)
    link(p, arp_tr, arp_semi, inlet=0, outlet=0)
    link(p, arp_semi, arp_freq, inlet=0, outlet=0)

    # 4 osciladores reales correspondientes a WAVES = [Pulse, Square, Saw, Noise]
    osc_pulse = p.add("rect~ 220 0.25", patching_rect=[340, 200, 95, 20])
    osc_sq = p.add("rect~ 220 0.5", patching_rect=[340, 228, 95, 20])
    osc_saw = p.add("saw~ 220", patching_rect=[340, 256, 75, 20])
    osc_noise = p.add("noise~", patching_rect=[340, 284, 55, 20])
    wsel = p.add("+ 1", patching_rect=[460, 200, 35, 20])
    lm_w = p.add("loadmess 1", patching_rect=[505, 200, 75, 20])
    sel_osc = p.add("selector~ 4", patching_rect=[460, 256, 85, 20])

    link(p, arp_freq, osc_pulse, inlet=0, outlet=0)
    link(p, arp_freq, osc_sq, inlet=0, outlet=0)
    link(p, arp_freq, osc_saw, inlet=0, outlet=0)
    link(p, m_wave, wsel, inlet=0, outlet=0)
    link(p, wsel, sel_osc, inlet=0, outlet=0)
    link(p, lm_w, sel_osc, inlet=0, outlet=0)
    link(p, osc_pulse, sel_osc, inlet=1, outlet=0)
    link(p, osc_sq, sel_osc, inlet=2, outlet=0)
    link(p, osc_saw, sel_osc, inlet=3, outlet=0)
    link(p, osc_noise, sel_osc, inlet=4, outlet=0)

    # Modo 0 (Color Bass): modulacion en anillo con el audio entrante
    # Modo 1 (Chiptune): sintetizador 8-bit disparado por la envolvente del audio entrante
    color_mod = p.add("*~", patching_rect=[460, 296, 40, 20])
    chip_mod = p.add("*~", patching_rect=[520, 296, 40, 20])
    msel = p.add("+ 1", patching_rect=[580, 264, 35, 20])
    lm_m = p.add("loadmess 1", patching_rect=[625, 264, 75, 20])
    sel_mode = p.add("selector~ 2", patching_rect=[460, 330, 85, 20])

    link(p, dry, color_mod, inlet=0, outlet=0)
    link(p, sel_osc, color_mod, inlet=1, outlet=0)
    link(p, sel_osc, chip_mod, inlet=0, outlet=0)
    link(p, env_clip, chip_mod, inlet=1, outlet=0)
    link(p, m_mode, msel, inlet=0, outlet=0)
    link(p, msel, sel_mode, inlet=0, outlet=0)
    link(p, lm_m, sel_mode, inlet=0, outlet=0)
    link(p, color_mod, sel_mode, inlet=1, outlet=0)
    link(p, chip_mod, sel_mode, inlet=2, outlet=0)

    # Bitcrush degrade~ + filtro resonante lores~ + mezcla seco/wet real
    sr_expr = p.add("expr 1. - ($f1 / 24.) * 0.88", patching_rect=[580, 330, 175, 20])
    bt_expr = p.add("expr 16. - ($f1 * 0.5)", patching_rect=[580, 358, 155, 20])
    deg = p.add("degrade~ 1. 12", patching_rect=[460, 366, 100, 20])
    lf = p.add("lores~ 1800 0.6", patching_rect=[460, 398, 105, 20])

    link(p, d_bit, sr_expr, inlet=0, outlet=0)
    link(p, d_bit, bt_expr, inlet=0, outlet=0)
    link(p, sel_mode, deg, inlet=0, outlet=0)
    link(p, sr_expr, deg, inlet=1, outlet=0)
    link(p, bt_expr, deg, inlet=2, outlet=0)
    link(p, deg, lf, inlet=0, outlet=0)
    link(p, d_cut, lf, inlet=1, outlet=0)
    link(p, d_res, lf, inlet=2, outlet=0)

    wet_amt = p.add("* 0.01", patching_rect=[260, 398, 55, 20])
    dry_amt = p.add("!- 1.", patching_rect=[325, 398, 50, 20])
    dry_g = p.add("*~ 0.45", patching_rect=[260, 430, 55, 20])
    wet_g = p.add("*~ 0.55", patching_rect=[330, 430, 55, 20])
    mix_sum = p.add("+~", patching_rect=[295, 462, 45, 20])
    gain = p.add("*~ 0.8", patching_rect=[295, 492, 60, 20])
    po = p.add("plugout~", patching_rect=[295, 522, 65, 20])

    link(p, d_mix, wet_amt, inlet=0, outlet=0)
    link(p, wet_amt, dry_amt, inlet=0, outlet=0)
    link(p, dry, dry_g, inlet=0, outlet=0)
    link(p, dry_amt, dry_g, inlet=1, outlet=0)
    link(p, lf, wet_g, inlet=0, outlet=0)
    link(p, wet_amt, wet_g, inlet=1, outlet=0)
    link(p, dry_g, mix_sum, inlet=0, outlet=0)
    link(p, wet_g, mix_sum, inlet=1, outlet=0)
    link(p, mix_sum, gain, inlet=0, outlet=0)
    link(p, d_lvl, gain, inlet=1, outlet=0)
    link(p, gain, po, inlet=0, outlet=0)
    link(p, gain, po, inlet=1, outlet=0)

    path = os.path.join(DEV, "OpenColor.amxd")
    finish(p, path, "audio_effect", 390)
    return verify(path, "audio_effect")


# ==========================================================================
# 7) OpenNature  --  efecto de audio, sonidos naturales (Nurture style)
# ==========================================================================
def build_nature():
    p = Patcher()

    MODOS = ["Agua", "Pasto/Viento", "Ambiente"]

    title(p, "OpenNature", w=240)
    m_mode = menu(p, "Modo", MODOS, rect=[20, 50, 150, 18], pres=[10, 36, 150, 18], initial=0)
    d_flow = dial(p, "Flujo", 0, 100, 35, rect=[20, 95, 44, 47], pres=[10, 76, 44, 47])
    d_cut = dial(p, "Filtro Hz", 200, 6000, 1100, rect=[80, 95, 44, 47], pres=[72, 76, 44, 47])
    d_res = dial(p, "Resonancia", 0, 0.9, 0.35, rect=[140, 95, 44, 47], pres=[134, 76, 44, 47])
    d_pad = dial(p, "Pad", 0, 100, 25, rect=[200, 95, 44, 47], pres=[196, 76, 44, 47])
    d_space = dial(p, "Espacio", 0, 100, 40, rect=[260, 95, 44, 47], pres=[258, 76, 44, 47])
    d_lvl = dial(p, "Nivel", 0, 1, 0.75, rect=[320, 95, 44, 47], pres=[320, 76, 44, 47])

    # Modo configura [lfo_rate_hz, freq_pad_1, freq_pad_2]
    cmode = coll_box(p, "nature_modes", {
        0: [2.4, 220.0, 329.63],   # Agua: murmullo fluido + quinta luminosa
        1: [0.35, 146.83, 220.0],  # Pasto/Viento: brisa lenta
        2: [0.15, 110.0, 164.81],  # Ambiente: colchon profundo
    })
    lm_m = p.add("loadmess 0", patching_rect=[20, 200, 75, 20])
    un_m = p.add("unpack 2.4 220. 329.63", patching_rect=[20, 260, 155, 20])
    link(p, lm_m, cmode, inlet=0, outlet=0)
    link(p, m_mode, cmode, inlet=0, outlet=0)
    link(p, cmode, un_m, inlet=0, outlet=0)

    ai = p.add("plugin~", patching_rect=[200, 200, 60, 20])
    in_sum = p.add("+~", patching_rect=[200, 232, 40, 20])
    in_half = p.add("*~ 0.5", patching_rect=[200, 262, 55, 20])
    link(p, ai, in_sum, inlet=0, outlet=0)
    link(p, ai, in_sum, inlet=1, outlet=1)
    link(p, in_sum, in_half, inlet=0, outlet=0)

    # Flujo organico: ruido modulado suavemente en frecuencia de corte
    noise = p.add("noise~", patching_rect=[300, 200, 55, 20])
    flow_lfo = p.add("cycle~ 2.4", patching_rect=[370, 200, 70, 20])
    flow_mod = p.add("*~ 260.", patching_rect=[370, 232, 60, 20])
    flow_cut = p.add("+~ 1100.", patching_rect=[370, 262, 65, 20])
    lf = p.add("lores~ 1100 0.35", patching_rect=[300, 294, 110, 20])
    flow_amt = p.add("* 0.004", patching_rect=[430, 294, 60, 20])
    flow_sig = p.add("*~ 0.14", patching_rect=[300, 326, 60, 20])

    link(p, un_m, flow_lfo, inlet=0, outlet=0)
    link(p, flow_lfo, flow_mod, inlet=0, outlet=0)
    link(p, flow_mod, flow_cut, inlet=0, outlet=0)
    link(p, d_cut, flow_cut, inlet=1, outlet=0)
    link(p, noise, lf, inlet=0, outlet=0)
    link(p, flow_cut, lf, inlet=1, outlet=0)
    link(p, d_res, lf, inlet=2, outlet=0)
    link(p, d_flow, flow_amt, inlet=0, outlet=0)
    link(p, lf, flow_sig, inlet=0, outlet=0)
    link(p, flow_amt, flow_sig, inlet=1, outlet=0)

    # Pad armonico suave
    osc1 = p.add("cycle~ 220.", patching_rect=[520, 200, 75, 20])
    osc2 = p.add("cycle~ 329.63", patching_rect=[610, 200, 90, 20])
    pad_sum = p.add("+~", patching_rect=[520, 236, 40, 20])
    pad_amt = p.add("* 0.0025", patching_rect=[580, 236, 65, 20])
    pad_sig = p.add("*~ 0.06", patching_rect=[520, 270, 60, 20])

    link(p, un_m, osc1, inlet=0, outlet=1)
    link(p, un_m, osc2, inlet=0, outlet=2)
    link(p, osc1, pad_sum, inlet=0, outlet=0)
    link(p, osc2, pad_sum, inlet=1, outlet=0)
    link(p, d_pad, pad_amt, inlet=0, outlet=0)
    link(p, pad_sum, pad_sig, inlet=0, outlet=0)
    link(p, pad_amt, pad_sig, inlet=1, outlet=0)

    # Suma real (+~) de entrada + flujo + pad (antes multiplicaba con *~)
    bed_sum = p.add("+~", patching_rect=[300, 364, 40, 20])
    all_sum = p.add("+~", patching_rect=[200, 396, 40, 20])
    link(p, flow_sig, bed_sum, inlet=0, outlet=0)
    link(p, pad_sig, bed_sum, inlet=1, outlet=0)
    link(p, in_half, all_sum, inlet=0, outlet=0)
    link(p, bed_sum, all_sum, inlet=1, outlet=0)

    # Delay espacial legal en MSP con tapin~/tapout~ (reemplaza bucle ilegal sobre delay~)
    dl_in = p.add("+~", patching_rect=[300, 426, 40, 20])
    ti = p.add("tapin~ 1000", patching_rect=[300, 456, 85, 20])
    to = p.add("tapout~ 360", patching_rect=[300, 486, 85, 20])
    fb_amt = p.add("* 0.008", patching_rect=[410, 456, 60, 20])
    fb_sig = p.add("*~ 0.32", patching_rect=[410, 486, 60, 20])
    out_sum = p.add("+~", patching_rect=[200, 516, 40, 20])
    gain = p.add("*~ 0.75", patching_rect=[260, 516, 60, 20])
    po = p.add("plugout~", patching_rect=[340, 516, 65, 20])

    link(p, all_sum, dl_in, inlet=0, outlet=0)
    link(p, fb_sig, dl_in, inlet=1, outlet=0)
    link(p, dl_in, ti, inlet=0, outlet=0)
    link(p, ti, to, inlet=0, outlet=0)
    link(p, d_space, fb_amt, inlet=0, outlet=0)
    link(p, to, fb_sig, inlet=0, outlet=0)
    link(p, fb_amt, fb_sig, inlet=1, outlet=0)
    link(p, all_sum, out_sum, inlet=0, outlet=0)
    link(p, fb_sig, out_sum, inlet=1, outlet=0)
    link(p, out_sum, gain, inlet=0, outlet=0)
    link(p, d_lvl, gain, inlet=1, outlet=0)
    link(p, gain, po, inlet=0, outlet=0)
    link(p, gain, po, inlet=1, outlet=0)

    path = os.path.join(DEV, "OpenNature.amxd")
    finish(p, path, "audio_effect", 390)
    return verify(path, "audio_effect")


# ==========================================================================
# 8) OpenGrain  --  instrumento, sampler granular con MIDI + 9 efectos
# ==========================================================================
def build_grain():
    p = Patcher()

    FX = ["Reverb", "Exciter", "Bitcrush", "Delay", "Saturation",
          "Fuzz", "Chorus", "Tremolo", "Sidechain"]
    FX_INIT = {"Reverb": 30, "Exciter": 25, "Bitcrush": 0, "Delay": 30,
               "Saturation": 20, "Fuzz": 0, "Chorus": 35, "Tremolo": 0,
               "Sidechain": 0}
    VOICES = 4

    title(p, "OpenGrain", w=240)
    note(p, "SAMPLE", rect=[10, 30, 100, 14], pres=[10, 30, 100, 14])

    drop = Box(
        maxclass="live.drop",
        numinlets=1,
        numoutlets=2,
        outlettype=["", ""],
        parameter_enable=0,
        id=p.get_id("live.drop"),
        patching_rect=[10, 48, 260, 56],
    )
    p.add_box(drop)
    add_to_presentation(drop, [10, 48, 260, 56])
    note(p, "Arrastra un WAV / AIFF / MP3 (y toca notas MIDI o activa Play)",
         rect=[10, 108, 360, 14], pres=[10, 108, 360, 14])

    d_pos = dial(p, "Position", 0, 100, 40, rect=[10, 130, 44, 47], pres=[10, 130, 44, 47],
                 annotation="Punto de lectura del sample (0-100%).")
    d_spray = dial(p, "Spray", 0, 100, 20, rect=[70, 130, 44, 47], pres=[70, 130, 44, 47],
                   annotation="Dispersion aleatoria alrededor de Position.")
    d_grain = dial(p, "Grain", 20, 500, 120, rect=[130, 130, 44, 47], pres=[130, 130, 44, 47],
                   annotation="Duracion del grano en milisegundos.")
    d_pitch = dial(p, "Pitch", 0.25, 4, 1, rect=[190, 130, 44, 47], pres=[190, 130, 44, 47],
                   annotation="Velocidad base de lectura del grano (0.25-4x).")
    d_dens = dial(p, "Density", 1, 60, 20, rect=[250, 130, 44, 47], pres=[250, 130, 44, 47],
                  annotation="Granos por segundo.")
    d_lvl = dial(p, "Level", 0, 1, 0.8, rect=[310, 130, 44, 47], pres=[310, 130, 44, 47],
                 annotation="Volumen de salida.")
    t_play = ui(p, maxclass="live.toggle", longname="Play",
                valueof={"parameter_type": 2, "parameter_enum": ["off", "on"],
                         "parameter_mmax": 1.0, "parameter_initial": [1],
                         "parameter_initial_enable": 1},
                numoutlets=1, outlettype=[""],
                rect=[370, 134, 16, 16], pres=[370, 132, 16, 16],
                comment="Play", crect=[370, 152, 50, 14], rounded=32.0,
                annotation="Arranca o detiene el motor continuo de granos.")

    note(p, "FILTRO (SAMPLER)", rect=[10, 196, 200, 14], pres=[10, 196, 200, 14])
    d_cut = dial(p, "Cutoff", 20, 18000, 8000, rect=[10, 214, 44, 47], pres=[10, 214, 44, 47],
                 annotation="Corte del filtro pasa-bajos.")
    d_res = dial(p, "Resonance", 0, 0.95, 0.2, rect=[70, 214, 44, 47], pres=[70, 214, 44, 47],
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

    d_rvsz = dial(p, "Reverb Size", 300, 8000, 2500, rect=[10, 374, 44, 47], pres=[10, 374, 44, 47])
    d_dtime = dial(p, "Delay Time", 40, 800, 320, rect=[76, 374, 44, 47], pres=[76, 374, 44, 47])
    d_dfb = dial(p, "Delay FB", 0, 90, 35, rect=[142, 374, 44, 47], pres=[142, 374, 44, 47])
    d_crate = dial(p, "Chorus Rate", 0.1, 5, 0.6, rect=[208, 374, 44, 47], pres=[208, 374, 44, 47])
    d_trate = dial(p, "Tremolo Rate", 0.1, 12, 4, rect=[274, 374, 44, 47], pres=[274, 374, 44, 47])
    d_srate = dial(p, "Sidechain Rate", 0.25, 8, 2, rect=[340, 374, 44, 47], pres=[340, 374, 44, 47])
    note(p, "Sidechain = ducker ritmico interno.\nMIDI C3 (60) = Pitch original.",
         rect=[410, 374, 300, 30], pres=[410, 374, 300, 30])

    px = [20, 600]

    def box(text, **kw):
        b = p.add(text, patching_rect=[px[0], px[1], 130, 20], **kw)
        px[0] += 150
        if px[0] > 900:
            px[0] = 20
            px[1] += 36
        return b

    # Carga del sample
    buf = box("buffer~ opengrain 5000")
    rep = box("prepend replace")
    info = box("info~ opengrain", numinlets=1, numoutlets=10)
    imetro = box("metro 1000")
    ilm = box("loadmess 1")
    link(p, drop, rep, inlet=0, outlet=0)
    link(p, rep, buf, inlet=0, outlet=0)
    link(p, ilm, imetro, inlet=0, outlet=0)
    link(p, imetro, info, inlet=0, outlet=0)

    # Soporte MIDI (notein): transpone el pitch respecto a C3 (60) y dispara granos al tocar
    ni = box("notein")
    st_ni = box("stripnote")
    midi_ratio = box("expr pow(2., ($f1 - 60.) / 12.)")
    lm_ratio = box("loadmess 1.")
    eff_pitch = box("expr $f1 * $f2")
    note_bang = box("t b")

    link(p, ni, st_ni, inlet=0, outlet=0)
    link(p, ni, st_ni, inlet=1, outlet=1)
    link(p, st_ni, midi_ratio, inlet=0, outlet=0)
    link(p, st_ni, note_bang, inlet=0, outlet=0)
    link(p, d_pitch, eff_pitch, inlet=0, outlet=0)
    link(p, lm_ratio, eff_pitch, inlet=1, outlet=0)
    link(p, midi_ratio, eff_pitch, inlet=1, outlet=0)

    # Reloj de granos y seleccion de voz
    dens = box("expr 1000./$f1")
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
    link(p, note_bang, tbb, inlet=0, outlet=0)
    link(p, tbb, rnd, inlet=0, outlet=1)
    link(p, tbb, cnt, inlet=0, outlet=0)
    link(p, cnt, vsel, inlet=0, outlet=0)

    posexpr = box("expr max(0.,min($f2-$f5*$f6,"
                  "($f1/100.*$f2)+(($f3/500.-1.)*($f4/100.)*$f2*0.5)))")
    endexpr = box("expr $f1+$f2*$f3")
    link(p, d_pos, posexpr, inlet=0, outlet=0)
    link(p, info, posexpr, inlet=1, outlet=6)
    link(p, rnd, posexpr, inlet=2, outlet=0)
    link(p, d_spray, posexpr, inlet=3, outlet=0)
    link(p, d_grain, posexpr, inlet=4, outlet=0)
    link(p, eff_pitch, posexpr, inlet=5, outlet=0)
    link(p, posexpr, endexpr, inlet=0, outlet=0)
    link(p, d_grain, endexpr, inlet=1, outlet=0)
    link(p, eff_pitch, endexpr, inlet=2, outlet=0)

    mixbus = None
    for i in range(VOICES):
        pl = box("play~ opengrain")
        env = box("line~")
        envpk = box("pack 1. 5 0. 120.")
        strpk = box("pack 0. 0. 120.")
        fpos = box("f 0.")
        trig = box("t b b")
        smsg = box("prepend start")
        link(p, d_grain, envpk, inlet=3, outlet=0)
        link(p, posexpr, fpos, inlet=1, outlet=0)
        link(p, fpos, strpk, inlet=0, outlet=0)
        link(p, endexpr, strpk, inlet=1, outlet=0)
        link(p, d_grain, strpk, inlet=2, outlet=0)
        link(p, vsel, trig, inlet=0, outlet=i)
        link(p, trig, envpk, inlet=0, outlet=1)
        link(p, trig, fpos, inlet=0, outlet=0)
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

    lev = box("*~ 0.8")
    link(p, mixbus, lev, inlet=0, outlet=0)
    link(p, d_lvl, lev, inlet=1, outlet=0)

    lo = box("lores~ 8000 0.2")
    link(p, lev, lo, inlet=0, outlet=0)
    link(p, d_cut, lo, inlet=1, outlet=0)
    link(p, d_res, lo, inlet=2, outlet=0)
    sig = lo

    def amt01(d):
        n = box("* 0.01")
        link(p, d, n, inlet=0, outlet=0)
        return n

    def stage(inp, wet, toggle, amt):
        inv = box("!- 1.")
        dryg = box("*~ 1.")
        wetg = box("*~ 0.")
        mix = box("+~")
        idx = box("+ 1")
        ti = box("t i")
        lm_s = box("loadmess 1")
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
        link(p, lm_s, sel, inlet=0, outlet=0)
        link(p, ti, sel, inlet=0, outlet=0)
        link(p, inp, sel, inlet=1, outlet=0)
        link(p, mix, sel, inlet=2, outlet=0)
        return sel

    # 1) Chorus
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
    link(p, ch_off, ch_to, inlet=0, outlet=0)
    sig = stage(sig, ch_to, fx_t["Chorus"], a_ch)

    # 2) Exciter (svf~ outlet 1 = highpass en MSP; hip~ era de Pure Data, no Max)
    a_ex = amt01(fx_a["Exciter"])
    ex_hp = box("svf~ 3000 0.5")
    ex_od = box("overdrive~ 1")
    ex_dr = box("expr 1.+$f1*0.09")
    link(p, sig, ex_hp, inlet=0, outlet=0)
    link(p, ex_hp, ex_od, inlet=0, outlet=1)
    link(p, fx_a["Exciter"], ex_dr, inlet=0, outlet=0)
    link(p, ex_dr, ex_od, inlet=1, outlet=0)
    sig = stage(sig, ex_od, fx_t["Exciter"], a_ex)

    # 3) Bitcrush
    a_bc = amt01(fx_a["Bitcrush"])
    bc_ratio = box("expr 1.-$f1*0.0095")
    bc_bits = box("expr 16.-$f1*0.14")
    bc = box("degrade~ 1. 24")
    bc_g = box("*~ 0.7")
    link(p, fx_a["Bitcrush"], bc_ratio, inlet=0, outlet=0)
    link(p, fx_a["Bitcrush"], bc_bits, inlet=0, outlet=0)
    link(p, sig, bc, inlet=0, outlet=0)
    link(p, bc_ratio, bc, inlet=1, outlet=0)
    link(p, bc_bits, bc, inlet=2, outlet=0)
    link(p, bc, bc_g, inlet=0, outlet=0)
    sig = stage(sig, bc_g, fx_t["Bitcrush"], a_bc)

    # 4) Saturation
    a_sat = amt01(fx_a["Saturation"])
    sat = box("overdrive~ 1")
    sat_dr = box("expr 1.+$f1*0.09")
    link(p, sig, sat, inlet=0, outlet=0)
    link(p, fx_a["Saturation"], sat_dr, inlet=0, outlet=0)
    link(p, sat_dr, sat, inlet=1, outlet=0)
    sig = stage(sig, sat, fx_t["Saturation"], a_sat)

    # 5) Fuzz
    a_fz = amt01(fx_a["Fuzz"])
    fz_g = box("*~ 1.")
    fz_dr = box("expr 1.+$f1*0.09")
    fz_clip = box("clip~ -0.6 0.6")
    fz_post = box("*~ 0.8")
    link(p, sig, fz_g, inlet=0, outlet=0)
    link(p, fx_a["Fuzz"], fz_dr, inlet=0, outlet=0)
    link(p, fz_dr, fz_g, inlet=1, outlet=0)
    link(p, fz_g, fz_clip, inlet=0, outlet=0)
    link(p, fz_clip, fz_post, inlet=0, outlet=0)
    sig = stage(sig, fz_post, fx_t["Fuzz"], a_fz)

    # 6) Delay
    a_dl = amt01(fx_a["Delay"])
    dl_sum = box("+~")
    dl_ti = box("tapin~ 1200")
    dl_to = box("tapout~ 320")
    dl_fb = box("*~ 0.35")
    dl_fbg = box("* 0.01")
    link(p, sig, dl_sum, inlet=0, outlet=0)
    link(p, dl_fb, dl_sum, inlet=1, outlet=0)
    link(p, dl_sum, dl_ti, inlet=0, outlet=0)
    link(p, dl_ti, dl_to, inlet=0, outlet=0)
    link(p, d_dtime, dl_to, inlet=0, outlet=0)
    link(p, dl_to, dl_fb, inlet=0, outlet=0)
    link(p, d_dfb, dl_fbg, inlet=0, outlet=0)
    link(p, dl_fbg, dl_fb, inlet=1, outlet=0)
    sig = stage(sig, dl_to, fx_t["Delay"], a_dl)

    # 7) Reverb
    a_rv = amt01(fx_a["Reverb"])
    rv = box("cverb~ 2500")
    link(p, sig, rv, inlet=0, outlet=0)
    link(p, d_rvsz, rv, inlet=1, outlet=0)
    sig = stage(sig, rv, fx_t["Reverb"], a_rv)

    # 8) Tremolo
    a_tr = amt01(fx_a["Tremolo"])
    tr_lfo = box("cycle~ 4")
    tr_uni = box("*~ 0.5")
    tr_off = box("+~ 0.5")
    tr_dep = box("*~")
    tr_neg = box("*~ -1.")
    tr_one = box("+~ 1.")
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

    # 9) Sidechain (operadores MSP !-~ y *~ porque line~ entrega senal de audio)
    a_sc = amt01(fx_a["Sidechain"])
    sc_rate = box("expr 1000./$f1")
    sc_metro = box("metro 500")
    sc_lm = box("loadmess 1")
    sc_msg = p.add_message("0. 5 1. 260", patching_rect=[px[0], px[1], 110, 20])
    px[0] += 150
    sc_env = box("line~ 1.")
    sc_inv = box("!-~ 1.")
    sc_amt = box("*~ 0.")
    sc_tog = box("*~ 0.")
    sc_one = box("!-~ 1.")
    sc_g = box("*~ 1.")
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

    master = box("*~ 0.6")
    po = p.add("plugout~", patching_rect=[940, px[1], 60, 20])
    link(p, sig, master, inlet=0, outlet=0)
    link(p, master, po, inlet=0, outlet=0)
    link(p, master, po, inlet=1, outlet=0)

    path = os.path.join(DEV, "OpenGrain.amxd")
    finish(p, path, "instrument", 1080)
    return verify(path, "instrument")


# ==========================================================================
# 9) OpenGenius  --  asistente de sonidos compatible con Ableton 12 Standard
# ==========================================================================
def build_genius():
    p = Patcher()

    TIPOS = ["Todo", "Sonido", "Loop", "Batería"]

    title(p, "OpenGenius", w=320)

    note(p, "Describe el sonido que buscas (compatible con Live 12 Standard):",
         rect=[20, 38, 380, 14], pres=[14, 28, 380, 14])
    f_desc = text_input(
        p,
        "bajo profundo y oscuro",
        rect=[20, 56, 440, 26],
        pres=[14, 44, 440, 26],
    )

    note(p, "Tipo:", rect=[20, 96, 45, 14], pres=[14, 82, 45, 14])
    m_tipo = menu(p, "Tipo", TIPOS, rect=[70, 92, 140, 18], pres=[60, 80, 140, 18], initial=0)

    btn = ui(p, maxclass="live.button", longname="Crear 3 pistas",
             valueof={"parameter_type": 2, "parameter_enum": ["off", "on"],
                      "parameter_mmax": 1.0,
                      "parameter_initial_enable": 0},
             numoutlets=1, outlettype=[""],
             rect=[240, 88, 26, 26], pres=[230, 76, 26, 26],
             comment="Crear pistas (Drum Rack + Drift/Simpler + Loop)",
             crect=[264, 82, 260, 14],
             annotation="Crea pistas MIDI con clips adaptados usando recursos compatibles con Live 12 Standard")

    f_out = note(
        p,
        "Listo: escribe una idea y pulsa el boton Crear.",
        rect=[20, 138, 500, 22],
        pres=[14, 122, 500, 22],
    )

    # Paso de audio estereo intacto (evita silenciar la pista de audio en Live)
    ai = p.add("plugin~", patching_rect=[20, 210, 60, 20])
    po = p.add("plugout~", patching_rect=[100, 210, 60, 20])
    link(p, ai, po, inlet=0, outlet=0)
    link(p, ai, po, inlet=1, outlet=1)

    # Puente JS empaquetado como archivo congelado opengenius.js dentro del .amxd
    rt_txt = p.add("route text", patching_rect=[20, 250, 80, 20])
    pp_tipo = p.add("prepend set_tipo", patching_rect=[130, 250, 115, 20])
    trig = p.add("t b b", patching_rect=[270, 250, 50, 20])
    msg_create = p.add_message("create", patching_rect=[270, 282, 55, 20])
    puente = p.add("js opengenius.js", patching_rect=[130, 320, 130, 22],
                   numinlets=2, numoutlets=1, outlettype=[""])

    link(p, f_desc, rt_txt, inlet=0, outlet=0)
    link(p, rt_txt, puente, inlet=0, outlet=0)
    link(p, m_tipo, pp_tipo, inlet=0, outlet=0)
    link(p, pp_tipo, puente, inlet=1, outlet=0)
    link(p, btn, trig, inlet=0, outlet=0)
    link(p, trig, f_desc, inlet=0, outlet=1)
    link(p, trig, msg_create, inlet=0, outlet=0)
    link(p, msg_create, puente, inlet=1, outlet=0)
    link(p, puente, f_out, inlet=0, outlet=0)

    path = os.path.join(DEV, "OpenGenius.amxd")
    finish(
        p,
        path,
        "audio_effect",
        540,
        dependencies=[os.path.join(SRC, "opengenius.js")],
    )
    return verify(path, "audio_effect")


if __name__ == "__main__":
    for fn in (build_drummer, build_synth, build_chord, build_openvisual,
               build_growl, build_color, build_nature, build_grain,
               build_genius):
        info = fn()
        print(json.dumps(info, ensure_ascii=False))
        if not info["ok_type"] or not info["has_meta_chunk"] or info["bad_newobj"] or info["ui_sin_param"]:
            raise RuntimeError("Fallo de verificacion en %s: %s" % (info["file"], info))
    midis = export_standard_midi_files()
    print(json.dumps({"standard_midi_files": len(midis), "files": midis}, ensure_ascii=False))
