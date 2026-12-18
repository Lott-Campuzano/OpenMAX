#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""OpenMAX Standard Edition — Instalador y lanzador nativo para Ableton Live 12 Standard.

Nota de agente:
    Este diagnostico y correccion fueron realizados por Antigravity
    (agente de codificacion de Google DeepMind) con el modelo Gemini cargado en la sesion.

Permite usar las 9 utilidades de OpenMAX directamente en Ableton Live 12 Standard
INCLUSO SIN tener comprada la licencia adicional de Max for Live (evitando el error
"Este dispositivo no esta disponible en esta version de Live" al cargar archivos .amxd).

Uso rapido:
    1. Instalar la superficie de control en Ableton User Library:
           python3 src/openmax_standard.py install
    2. En Ableton Live 12 Standard:
           Ajustes (Cmd+, / Ctrl+,) -> Link, Tempo y MIDI -> Superficie de control -> OpenMAX
    3. Lanzar el menu interactivo o cualquiera de los 9 dispositivos:
           python3 src/openmax_standard.py
           python3 src/openmax_standard.py drummer --pattern Techno
           python3 src/openmax_standard.py synth --wave Saw --cutoff 2400
           python3 src/openmax_standard.py chord --type "Minor 7"
           python3 src/openmax_standard.py growl --mode Dubstep
           python3 src/openmax_standard.py color --mode "Color Bass"
           python3 src/openmax_standard.py nature --mode Agua
           python3 src/openmax_standard.py grain
           python3 src/openmax_standard.py genius "bajo profundo y oscuro" --tipo Todo
           python3 src/openmax_standard.py visual --lyrics devices/letras_ejemplo.txt
"""

import argparse
import json
import os
import platform
import shutil
import socket
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REMOTE_SRC = os.path.join(ROOT, "remote_script", "OpenMAX")
DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = int(os.environ.get("OPENMAX_PORT", "9881"))

DRUM_PATTERNS = {
    "rock":    {"kick": [0, 8],         "snare": [4, 12],     "chat": [0, 2, 4, 6, 8, 10, 12, 14], "ohat": []},
    "funk":    {"kick": [0, 6, 10],     "snare": [4, 12],     "chat": [0, 2, 4, 6, 8, 10, 12, 14], "ohat": [14]},
    "techno":  {"kick": [0, 4, 8, 12],  "snare": [8],         "chat": [2, 6, 10, 14],              "ohat": []},
    "hip hop": {"kick": [0, 7, 10],     "snare": [4, 12],     "chat": [0, 2, 4, 6, 8, 10, 12, 14], "ohat": []},
    "breaks":  {"kick": [0, 10],        "snare": [4, 11, 12], "chat": [0, 2, 4, 6, 8, 10, 12, 14], "ohat": [14]},
}
DRUM_NOTES = {"kick": 36, "snare": 38, "chat": 42, "ohat": 46}

CHORD_INTERVALS = {
    "major":   [4, 7, 12],
    "minor":   [3, 7, 12],
    "dom 7":   [4, 7, 10],
    "major 7": [4, 7, 11],
    "minor 7": [3, 7, 10],
    "sus 4":   [5, 7, 12],
    "dim":     [3, 6, 9],
    "aug":     [4, 8, 12],
}


def detect_remote_scripts_dir():
    """Detecta la carpeta User Library/Remote Scripts en macOS, Windows o Linux."""
    home = os.path.expanduser("~")
    system = platform.system()
    candidates = []
    if system == "Darwin":
        candidates.extend([
            os.path.join(home, "Music", "Ableton", "User Library", "Remote Scripts"),
            os.path.join(home, "Documents", "Ableton", "User Library", "Remote Scripts"),
        ])
    elif system == "Windows":
        for docs in ("Documents", "Documentos"):
            candidates.append(os.path.join(home, docs, "Ableton", "User Library", "Remote Scripts"))
            onedrive = os.environ.get("OneDrive") or os.path.join(home, "OneDrive")
            candidates.append(os.path.join(onedrive, docs, "Ableton", "User Library", "Remote Scripts"))
    else:
        candidates.append(os.path.join(home, "Ableton", "User Library", "Remote Scripts"))

    for c in candidates:
        parent = os.path.dirname(c)
        if os.path.isdir(parent):
            return c
    return candidates[0]


def install_remote_script(target_dir=None):
    base = target_dir or detect_remote_scripts_dir()
    dest = os.path.join(base, "OpenMAX")
    os.makedirs(dest, exist_ok=True)
    shutil.copyfile(
        os.path.join(REMOTE_SRC, "__init__.py"),
        os.path.join(dest, "__init__.py"),
    )
    print("OpenMAX Remote Script instalado en:")
    print("  %s" % dest)
    print("\nSiguiente paso en Ableton Live 12 Standard:")
    print("  1. Reinicia Ableton Live 12 Standard (si estaba abierto).")
    print("  2. Abre Ajustes (Cmd+, en macOS / Ctrl+, en Windows) -> pestana 'Link, Tempo y MIDI'.")
    print("  3. En 'Superficie de control' elige 'OpenMAX' (deja Entrada y Salida en 'Ninguno').")
    print("  4. Ejecuta: python3 src/openmax_standard.py")
    return dest


def send_cmd(cmd, args=None, host=DEFAULT_HOST, port=DEFAULT_PORT, timeout=8.0):
    payload = json.dumps({"cmd": cmd, "args": args or {}}, ensure_ascii=False) + "\n"
    sock = socket.create_connection((host, port), timeout=timeout)
    try:
        sock.sendall(payload.encode("utf-8"))
        buf = b""
        while b"\n" not in buf:
            chunk = sock.recv(4096)
            if not chunk:
                break
            buf += chunk
    finally:
        sock.close()
    resp = json.loads(buf.decode("utf-8"))
    if not resp.get("ok"):
        raise RuntimeError(resp.get("error", "Error desconocido desde Ableton Live"))
    return resp["result"]


# --------------------------------------------------------------------------
# Los 9 dispositivos construidos con recursos 100% nativos de Live 12 Standard
# --------------------------------------------------------------------------
def build_drum_clip_notes(pattern_name, velocity=100, decay_ms=100):
    pat = DRUM_PATTERNS.get(pattern_name.strip().lower(), DRUM_PATTERNS["rock"])
    dur_beats = max(0.05, min(2.0, (float(decay_ms) / 1000.0) * 2.0))
    notes = []
    for bar in range(4):
        for step in range(16):
            t = bar * 4.0 + step * 0.25
            for voice, pitch in DRUM_NOTES.items():
                if step in pat[voice]:
                    notes.append({
                        "pitch": pitch,
                        "start_time": t,
                        "duration": dur_beats,
                        "velocity": int(velocity),
                    })
    return notes


def launch_drummer(pattern="Rock", velocity=100, decay=100, host=DEFAULT_HOST, port=DEFAULT_PORT):
    notes = build_drum_clip_notes(pattern, velocity=velocity, decay_ms=decay)
    return send_cmd("build_chain", {
        "track_kind": "midi",
        "track_name": "OpenDrummer (%s)" % pattern,
        "devices": [
            {"category": "drums", "names": ["808 Core Kit", "909 Core Kit", "Drum Rack"]},
        ],
        "clip": {
            "slot": 0,
            "length": 16.0,
            "name": "OpenDrummer - %s" % pattern,
            "notes": notes,
        },
    }, host=host, port=port)


def launch_synth(wave="Saw", cutoff=2500.0, resonance=0.15, level=0.7, host=DEFAULT_HOST, port=DEFAULT_PORT):
    # Drift esta incluido de serie en Ableton Live 12 Standard
    norm_cut = max(0.05, min(1.0, float(cutoff) / 18000.0))
    return send_cmd("build_chain", {
        "track_kind": "midi",
        "track_name": "OpenSynth (%s - Drift)" % wave,
        "devices": [
            {
                "category": "instruments",
                "names": ["Drift", "Simpler"],
                "params": {
                    "LP Freq": {"norm": norm_cut},
                    "LP Res": {"norm": float(resonance)},
                    "Volume": {"norm": float(level)},
                },
            },
        ],
    }, host=host, port=port)


def launch_chord(chord_type="Major", track_kind="midi", host=DEFAULT_HOST, port=DEFAULT_PORT):
    # El efecto MIDI nativo 'Chord' viene incluido en Ableton Live 12 Standard
    ivs = CHORD_INTERVALS.get(chord_type.strip().lower(), CHORD_INTERVALS["major"])
    return send_cmd("build_chain", {
        "track_kind": track_kind,
        "track_name": "OpenChord (%s)" % chord_type,
        "devices": [
            {
                "category": "midi_effects",
                "names": ["Chord"],
                "params": {
                    "Shift1": ivs[0],
                    "Shift2": ivs[1],
                    "Shift3": ivs[2],
                },
            },
            {"category": "instruments", "names": ["Drift"]},
        ],
    }, host=host, port=port)


def launch_growl(mode="Dubstep", drive=40.0, cutoff=800.0, wobble_rate=6.0, bitcrush=8.0,
                 host=DEFAULT_HOST, port=DEFAULT_PORT):
    # Saturator + Auto Filter (LFO wobble) + Redux + Utility son 100% nativos en Live 12 Standard
    return send_cmd("build_chain", {
        "track_kind": "audio",
        "track_name": "OpenGrowl (%s)" % mode,
        "devices": [
            {"category": "audio_effects", "names": ["Saturator"], "params": {"Drive": min(36.0, float(drive) * 0.35)}},
            {
                "category": "audio_effects",
                "names": ["Auto Filter"],
                "params": {
                    "Frequency": {"norm": max(0.1, min(0.9, float(cutoff) / 8000.0))},
                    "Resonance": {"norm": 0.45},
                    "LFO Amount": {"norm": 0.65},
                    "LFO Frequency": float(wobble_rate),
                },
            },
            {"category": "audio_effects", "names": ["Redux"], "params": {"Bit Depth": max(4.0, 16.0 - float(bitcrush) * 0.45)}},
            {"category": "audio_effects", "names": ["Utility"]},
        ],
    }, host=host, port=port)


def launch_color(mode="Color Bass", bitcrush=6.0, cutoff=1800.0, mix=55.0,
                 host=DEFAULT_HOST, port=DEFAULT_PORT):
    return send_cmd("build_chain", {
        "track_kind": "audio",
        "track_name": "OpenColor (%s)" % mode,
        "devices": [
            {"category": "audio_effects", "names": ["Chorus-Ensemble"], "params": {"Dry/Wet": {"norm": float(mix) / 100.0}}},
            {"category": "audio_effects", "names": ["Redux"], "params": {"Bit Depth": max(4.0, 16.0 - float(bitcrush) * 0.5)}},
            {"category": "audio_effects", "names": ["Auto Filter"], "params": {"Frequency": {"norm": min(0.95, float(cutoff) / 10000.0)}, "Resonance": {"norm": 0.6}}},
            {"category": "audio_effects", "names": ["Auto Pan-Tremolo", "Auto Pan"]},
            {"category": "audio_effects", "names": ["Utility"]},
        ],
    }, host=host, port=port)


def launch_nature(mode="Agua", space=40.0, host=DEFAULT_HOST, port=DEFAULT_PORT):
    return send_cmd("build_chain", {
        "track_kind": "audio",
        "track_name": "OpenNature (%s)" % mode,
        "devices": [
            {"category": "audio_effects", "names": ["Auto Filter"], "params": {"Resonance": {"norm": 0.35}, "LFO Amount": {"norm": 0.25}}},
            {"category": "audio_effects", "names": ["Chorus-Ensemble"], "params": {"Dry/Wet": {"norm": 0.4}}},
            {"category": "audio_effects", "names": ["Delay"], "params": {"Feedback": {"norm": min(0.85, float(space) / 100.0)}, "Dry/Wet": {"norm": 0.35}}},
            {"category": "audio_effects", "names": ["Reverb"], "params": {"Dry/Wet": {"norm": 0.45}}},
            {"category": "audio_effects", "names": ["Utility"]},
        ],
    }, host=host, port=port)


def launch_grain(host=DEFAULT_HOST, port=DEFAULT_PORT):
    return send_cmd("build_chain", {
        "track_kind": "midi",
        "track_name": "OpenGrain (Simpler + 9 FX Standard)",
        "devices": [
            {"category": "instruments", "names": ["Simpler"]},
            {"category": "audio_effects", "names": ["Auto Filter"]},
            {"category": "audio_effects", "names": ["Chorus-Ensemble"], "params": {"Dry/Wet": {"norm": 0.35}}},
            {"category": "audio_effects", "names": ["Overdrive"], "params": {"Dry/Wet": {"norm": 0.2}}},
            {"category": "audio_effects", "names": ["Redux"], "params": {"Dry/Wet": {"norm": 0.0}}},
            {"category": "audio_effects", "names": ["Saturator"]},
            {"category": "audio_effects", "names": ["Delay"], "params": {"Dry/Wet": {"norm": 0.3}}},
            {"category": "audio_effects", "names": ["Reverb"], "params": {"Dry/Wet": {"norm": 0.3}}},
            {"category": "audio_effects", "names": ["Auto Pan-Tremolo", "Auto Pan"]},
        ],
    }, host=host, port=port)


def launch_genius(prompt="bajo profundo y oscuro", tipo="Todo", host=DEFAULT_HOST, port=DEFAULT_PORT):
    p = prompt.lower()
    is_dark = any(k in p for k in ("oscuro", "profundo", "sub", "growl", "dubstep", "dark"))
    is_pad = any(k in p for k in ("pad", "etereo", "etéreo", "ambient", "agua", "reverb"))
    pat_name = "Techno" if ("techno" in p or "bombo" in p) else ("Hip Hop" if ("trap" in p or "808" in p) else "Funk")
    root = 36 if is_dark else (60 if is_pad else 48)
    scale = [0, 3, 7, 10] if is_dark else [0, 4, 7, 11]

    created = []
    t_norm = tipo.strip().lower()

    if t_norm in ("todo", "bateria", "batería"):
        res_d = send_cmd("build_chain", {
            "track_kind": "midi",
            "track_name": "Drum Kit: %s" % prompt,
            "devices": [{"category": "drums", "names": ["808 Core Kit", "909 Core Kit", "Drum Rack"]}],
            "clip": {
                "slot": 0,
                "length": 16.0,
                "name": "Genius Drums - %s" % prompt,
                "notes": build_drum_clip_notes(pat_name, velocity=110),
            },
        }, host=host, port=port)
        created.append(res_d)

    if t_norm in ("todo", "sonido"):
        synth_notes = []
        for bar in range(4):
            if is_pad:
                for iv in scale:
                    synth_notes.append({"pitch": root + iv, "start_time": bar * 4.0, "duration": 3.85, "velocity": 88})
            else:
                for idx_s, st in enumerate((0.0, 0.75, 1.5, 2.5, 3.0, 3.5)):
                    synth_notes.append({
                        "pitch": root + scale[idx_s % len(scale)],
                        "start_time": bar * 4.0 + st,
                        "duration": 0.45,
                        "velocity": 112 if idx_s == 0 else 95,
                    })
        synth_fx = [{"category": "instruments", "names": ["Drift", "Simpler"]}]
        if is_dark:
            synth_fx.append({"category": "audio_effects", "names": ["Saturator"]})
        if is_pad:
            synth_fx.append({"category": "audio_effects", "names": ["Reverb"], "params": {"Dry/Wet": {"norm": 0.5}}})
        res_s = send_cmd("build_chain", {
            "track_kind": "midi",
            "track_name": "Sonido (Drift): %s" % prompt,
            "devices": synth_fx,
            "clip": {
                "slot": 0,
                "length": 16.0,
                "name": "Genius Synth - %s" % prompt,
                "notes": synth_notes,
            },
        }, host=host, port=port)
        created.append(res_s)

    if t_norm in ("todo", "loop"):
        loop_notes = [
            {"pitch": root + 12 + scale[s % len(scale)], "start_time": s * 0.5, "duration": 0.35, "velocity": 92}
            for s in range(32)
        ]
        res_l = send_cmd("build_chain", {
            "track_kind": "midi",
            "track_name": "Loop: %s" % prompt,
            "devices": [
                {"category": "midi_effects", "names": ["Arpeggiator"]},
                {"category": "instruments", "names": ["Drift", "Simpler"]},
                {"category": "audio_effects", "names": ["Delay"], "params": {"Dry/Wet": {"norm": 0.3}}},
            ],
            "clip": {
                "slot": 0,
                "length": 16.0,
                "name": "Genius Loop - %s" % prompt,
                "notes": loop_notes,
            },
        }, host=host, port=port)
        created.append(res_l)

    return created


def launch_visual_sync(lyrics="", svg="", host=DEFAULT_HOST, port=DEFAULT_PORT):
    from openvisual_bridge import escribir_control, leer_control
    ctrl_path = os.path.join(ROOT, "devices", "openvisual_control.json")
    ctrl = leer_control(ctrl_path)
    ctrl["running"] = True
    if svg:
        ctrl["modo"] = "svg"
        ctrl["svg_path"] = svg
    elif lyrics:
        ctrl["lyrics_path"] = lyrics
    escribir_control(ctrl, ctrl_path)

    engine_script = os.path.join(ROOT, "src", "openvisual_engine.py")
    proc = subprocess.Popen([sys.executable, engine_script, "--control", ctrl_path], cwd=ROOT)
    print("OpenVisual sincronizando transporte desde Ableton Live 12 Standard (Ctrl+C para salir)...")
    try:
        while proc.poll() is None:
            tr = send_cmd("get_transport", host=host, port=port)
            tempo = max(20.0, float(tr.get("tempo", 120.0)))
            beats = float(tr.get("current_song_time", 0.0))
            ctrl = leer_control(ctrl_path)
            ctrl["time"] = beats * (60.0 / tempo)
            escribir_control(ctrl, ctrl_path)
            time.sleep(0.1)
    except KeyboardInterrupt:
        pass
    finally:
        ctrl = leer_control(ctrl_path)
        ctrl["running"] = False
        escribir_control(ctrl, ctrl_path)
        try:
            proc.terminate()
        except Exception:
            pass


def interactive_menu():
    print("==============================================================")
    print(" OpenMAX Standard Edition — Ableton Live 12 Standard (sin M4L)")
    print(" Corregido por Antigravity (Google DeepMind · Gemini)")
    print("==============================================================")
    try:
        info = send_cmd("ping")
        print("Conectado a Ableton Live | Tempo: %.1f BPM | Pistas: %d\n" % (info["tempo"], info["tracks"]))
    except Exception as exc:
        print("Aviso: aun no responde Ableton Live en %s:%d (%s)" % (DEFAULT_HOST, DEFAULT_PORT, exc))
        print("Ejecuta primero: python3 src/openmax_standard.py install")
        print("y selecciona 'OpenMAX' en Ajustes -> Link, Tempo y MIDI -> Superficie de control.\n")
        return 1

    options = [
        ("1", "OpenDrummer (Drum Rack + clip 16 pasos)", lambda: launch_drummer(input("Patron [Rock/Funk/Techno/Hip Hop/Breaks]: ") or "Rock")),
        ("2", "OpenSynth (Drift sustractivo)", lambda: launch_synth(input("Onda [Saw/Sine]: ") or "Saw")),
        ("3", "OpenChord (Efecto MIDI Chord + Drift)", lambda: launch_chord(input("Acorde [Major/Minor/Dom 7/Major 7/Minor 7/Sus 4/Dim/Aug]: ") or "Major")),
        ("4", "OpenVisual (OpenCV sincronizado al transporte)", lambda: launch_visual_sync(lyrics=os.path.join(ROOT, "devices", "letras_ejemplo.txt"))),
        ("5", "OpenGrowl (Saturator + Auto Filter Wobble + Redux)", lambda: launch_growl(input("Modo [Dubstep/Drum & Bass/Hybrid Trap]: ") or "Dubstep")),
        ("6", "OpenColor (Chorus + Redux + Auto Filter + Tremolo)", lambda: launch_color(input("Modo [Color Bass/Chiptune]: ") or "Color Bass")),
        ("7", "OpenNature (Auto Filter + Chorus + Delay + Reverb)", lambda: launch_nature(input("Modo [Agua/Pasto/Viento/Ambiente]: ") or "Agua")),
        ("8", "OpenGrain (Simpler + cadena de efectos)", launch_grain),
        ("9", "OpenGenius (Crea 3 pistas nativas por descripcion)", lambda: launch_genius(input("Describe el sonido: ") or "bajo profundo y oscuro")),
    ]
    for key, label, _ in options:
        print("  [%s] %s" % (key, label))
    choice = (input("\nElige un dispositivo (1-9) o Enter para salir: ") or "").strip()
    for key, _, fn in options:
        if choice == key:
            res = fn()
            print(json.dumps(res, ensure_ascii=False, indent=2))
            return 0
    return 0


def main():
    parser = argparse.ArgumentParser(description="OpenMAX para Ableton Live 12 Standard (sin Max for Live)")
    sub = parser.add_subparsers(dest="command")

    p_inst = sub.add_parser("install", help="Instala el Remote Script OpenMAX en User Library de Ableton")
    p_inst.add_argument("--target", default="", help="Carpeta Remote Scripts personalizada")

    sub.add_parser("ping", help="Verifica conexion con Ableton Live 12 Standard")

    p_dr = sub.add_parser("drummer", help="Crea pista OpenDrummer nativa")
    p_dr.add_argument("--pattern", default="Rock")
    p_dr.add_argument("--velocity", type=int, default=100)
    p_dr.add_argument("--decay", type=int, default=100)

    p_sy = sub.add_parser("synth", help="Crea pista OpenSynth (Drift)")
    p_sy.add_argument("--wave", default="Saw")
    p_sy.add_argument("--cutoff", type=float, default=2500.0)
    p_sy.add_argument("--resonance", type=float, default=0.15)
    p_sy.add_argument("--level", type=float, default=0.7)

    p_ch = sub.add_parser("chord", help="Crea pista OpenChord (Chord nativo)")
    p_ch.add_argument("--type", default="Major")

    p_vi = sub.add_parser("visual", help="Lanza OpenVisual sincronizado a Live 12 Standard")
    p_vi.add_argument("--lyrics", default="")
    p_vi.add_argument("--svg", default="")

    p_gr = sub.add_parser("growl", help="Crea cadena de audio OpenGrowl")
    p_gr.add_argument("--mode", default="Dubstep")

    p_co = sub.add_parser("color", help="Crea cadena de audio OpenColor")
    p_co.add_argument("--mode", default="Color Bass")

    p_na = sub.add_parser("nature", help="Crea cadena de audio OpenNature")
    p_na.add_argument("--mode", default="Agua")

    sub.add_parser("grain", help="Crea instrumento OpenGrain (Simpler + FX)")

    p_ge = sub.add_parser("genius", help="Crea las 3 pistas nativas de OpenGenius")
    p_ge.add_argument("prompt", nargs="?", default="bajo profundo y oscuro")
    p_ge.add_argument("--tipo", default="Todo")

    args = parser.parse_args()
    if args.command == "install":
        install_remote_script(args.target or None)
        return 0
    if args.command == "ping":
        print(json.dumps(send_cmd("ping"), ensure_ascii=False, indent=2))
        return 0
    if args.command == "drummer":
        print(json.dumps(launch_drummer(args.pattern, args.velocity, args.decay), ensure_ascii=False, indent=2))
        return 0
    if args.command == "synth":
        print(json.dumps(launch_synth(args.wave, args.cutoff, args.resonance, args.level), ensure_ascii=False, indent=2))
        return 0
    if args.command == "chord":
        print(json.dumps(launch_chord(args.type), ensure_ascii=False, indent=2))
        return 0
    if args.command == "visual":
        sys.path.insert(0, os.path.join(ROOT, "src"))
        launch_visual_sync(lyrics=args.lyrics, svg=args.svg)
        return 0
    if args.command == "growl":
        print(json.dumps(launch_growl(args.mode), ensure_ascii=False, indent=2))
        return 0
    if args.command == "color":
        print(json.dumps(launch_color(args.mode), ensure_ascii=False, indent=2))
        return 0
    if args.command == "nature":
        print(json.dumps(launch_nature(args.mode), ensure_ascii=False, indent=2))
        return 0
    if args.command == "grain":
        print(json.dumps(launch_grain(), ensure_ascii=False, indent=2))
        return 0
    if args.command == "genius":
        print(json.dumps(launch_genius(args.prompt, args.tipo), ensure_ascii=False, indent=2))
        return 0

    return interactive_menu()


if __name__ == "__main__":
    sys.exit(main())
