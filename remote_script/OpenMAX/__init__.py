# -*- coding: utf-8 -*-
"""OpenMAX Remote Script (Control Surface) para Ableton Live 12 Standard / Suite.

Nota de agente:
    Este cambio fue realizado por Antigravity (agente de codificacion de Google DeepMind)
    con el modelo Gemini cargado en la sesion.

Por que existe este Remote Script:
    Ableton Live 12 Standard NO incluye licencia de Max for Live por defecto (solo Live Suite
    la trae integrada, o se adquiere como complemento aparte). Sin esa licencia, Ableton Live 12
    Standard bloquea cualquier archivo .amxd externo con el aviso:
        "Este dispositivo no esta disponible en esta version de Live."

    En cambio, Ableton Live 12 Standard SI ejecuta nativamente MIDI Remote Scripts en Python
    dentro de `User Library/Remote Scripts/OpenMAX` con acceso completo al Live Object Model.
    Este script expone un puente local seguro (127.0.0.1:9881) para instanciar y controlar
    las 9 utilidades de OpenMAX usando exclusivamente dispositivos nativos de Live 12 Standard
    (Drift, Simpler, Drum Rack, Chord, Arpeggiator, Saturator, Auto Filter, Redux, Delay,
    Reverb, Chorus-Ensemble, Overdrive, Auto Pan-Tremolo y Utility), clips MIDI y transporte.
"""

from __future__ import absolute_import, print_function, unicode_literals

import json
import os
import socket
import threading
import traceback

try:
    import queue
except ImportError:
    import Queue as queue

from _Framework.ControlSurface import ControlSurface

HOST = "127.0.0.1"
PORT = int(os.environ.get("OPENMAX_PORT", "9881"))
SCRIPT_VERSION = "1.1.0-antigravity"


def create_instance(c_instance):
    """Punto de entrada oficial requerido por Ableton Live."""
    return OpenMAXControlSurface(c_instance)


class OpenMAXControlSurface(ControlSurface):
    """Superficie de control local para usar OpenMAX en Ableton Live 12 Standard sin M4L."""

    def __init__(self, c_instance):
        ControlSurface.__init__(self, c_instance)
        self._queue = queue.Queue()
        self._running = True
        self._server = None
        self._thread = None
        self._start_server()
        self.log_message("OpenMAX Standard Bridge activo en %s:%d (%s)" % (HOST, PORT, SCRIPT_VERSION))
        self.show_message("OpenMAX Standard listo (puerto %d)" % PORT)
        self.schedule_message(2, self._tick)

    def disconnect(self):
        self._running = False
        if self._server is not None:
            try:
                self._server.close()
            except Exception:
                pass
            self._server = None
        ControlSurface.disconnect(self)

    def _start_server(self):
        try:
            srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            srv.bind((HOST, PORT))
            srv.listen(5)
            srv.settimeout(0.5)
            self._server = srv
            self._thread = threading.Thread(target=self._accept_loop, name="OpenMAXSocket")
            self._thread.daemon = True
            self._thread.start()
        except Exception as exc:
            self.log_message("OpenMAX: no se pudo abrir puerto %d: %s" % (PORT, exc))

    def _accept_loop(self):
        while self._running and self._server is not None:
            try:
                conn, _ = self._server.accept()
            except socket.timeout:
                continue
            except Exception:
                break
            t = threading.Thread(target=self._handle_client, args=(conn,))
            t.daemon = True
            t.start()

    def _handle_client(self, conn):
        try:
            conn.settimeout(10.0)
            buf = b""
            while len(buf) < 1024 * 1024:
                chunk = conn.recv(4096)
                if not chunk:
                    break
                buf += chunk
                if b"\n" in buf:
                    break
            line = buf.split(b"\n", 1)[0].decode("utf-8", errors="replace").strip()
            if not line:
                return
            req = json.loads(line)
            cmd = req.get("cmd", "")
            args = req.get("args", {}) or {}

            # Lecturas ligeras o mutaciones en hilo principal de Live
            done = threading.Event()
            box = {"res": None, "err": None}
            self._queue.put((cmd, args, box, done))
            if done.wait(timeout=12.0):
                if box["err"] is not None:
                    resp = {"ok": False, "error": box["err"]}
                else:
                    resp = {"ok": True, "result": box["res"]}
            else:
                resp = {"ok": False, "error": "Tiempo de espera agotado en hilo principal de Live"}
            conn.sendall((json.dumps(resp, ensure_ascii=False) + "\n").encode("utf-8"))
        except Exception as exc:
            try:
                err_msg = json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False) + "\n"
                conn.sendall(err_msg.encode("utf-8"))
            except Exception:
                pass
        finally:
            try:
                conn.close()
            except Exception:
                pass

    def _tick(self):
        if not self._running:
            return
        processed = 0
        while processed < 8:
            try:
                cmd, args, box, done = self._queue.get_nowait()
            except queue.Empty:
                break
            try:
                box["res"] = self._dispatch(cmd, args)
            except Exception as exc:
                self.log_message("OpenMAX error en %s: %s\n%s" % (cmd, exc, traceback.format_exc()))
                box["err"] = str(exc)
            finally:
                done.set()
            processed += 1
        if self._running:
            self.schedule_message(1, self._tick)

    # ------------------------------------------------------------------
    # Despacho de comandos en el hilo principal de Ableton Live
    # ------------------------------------------------------------------
    def _dispatch(self, cmd, args):
        song = self.song()
        if cmd == "ping":
            return {
                "version": SCRIPT_VERSION,
                "agent": "Antigravity (Google DeepMind · Gemini)",
                "tempo": float(song.tempo),
                "is_playing": bool(song.is_playing),
                "current_song_time": float(song.current_song_time),
                "tracks": len(song.tracks),
            }
        if cmd == "get_transport":
            return {
                "tempo": float(song.tempo),
                "is_playing": bool(song.is_playing),
                "current_song_time": float(song.current_song_time),
            }
        if cmd == "build_chain":
            return self._cmd_build_chain(song, args)
        if cmd == "write_clip":
            return self._cmd_write_clip(song, args)
        raise ValueError("Comando desconocido: %s" % cmd)

    def _find_native_browser_item(self, category_name, target_names):
        app = self.application()
        browser = app.browser
        roots = []
        cat_map = {
            "instruments": getattr(browser, "instruments", None),
            "audio_effects": getattr(browser, "audio_effects", None),
            "midi_effects": getattr(browser, "midi_effects", None),
            "drums": getattr(browser, "drums", None),
        }
        if category_name in cat_map and cat_map[category_name] is not None:
            roots.append(cat_map[category_name])
        for r in cat_map.values():
            if r is not None and r not in roots:
                roots.append(r)

        wanted = [str(n).strip().lower() for n in target_names if n]

        def walk(item, depth):
            if depth > 4 or item is None:
                return None
            name = getattr(item, "name", "") or ""
            low = name.strip().lower()
            # Evitar .amxd para no disparar bloqueo de licencia si el usuario no tiene Max for Live
            if not low.endswith(".amxd") and getattr(item, "is_loadable", False):
                for w in wanted:
                    if low == w or low == w + ".adv" or low == w + ".adg":
                        return item
            children = getattr(item, "children", None) or []
            for ch in children:
                hit = walk(ch, depth + 1)
                if hit is not None:
                    return hit
            return None

        for root in roots:
            found = walk(root, 0)
            if found is not None:
                return found

        # Segunda pasada por coincidencia parcial
        def walk_partial(item, depth):
            if depth > 3 or item is None:
                return None
            name = getattr(item, "name", "") or ""
            low = name.strip().lower()
            if not low.endswith(".amxd") and getattr(item, "is_loadable", False):
                for w in wanted:
                    if w in low:
                        return item
            for ch in (getattr(item, "children", None) or []):
                hit = walk_partial(ch, depth + 1)
                if hit is not None:
                    return hit
            return None

        for root in roots:
            found = walk_partial(root, 0)
            if found is not None:
                return found
        return None

    def _apply_params(self, device, param_dict):
        if not param_dict:
            return []
        applied = []
        params = list(getattr(device, "parameters", []) or [])
        for key, val in param_dict.items():
            k_low = str(key).strip().lower()
            for p in params:
                p_name = (getattr(p, "name", "") or "").strip().lower()
                p_orig = (getattr(p, "original_name", "") or "").strip().lower()
                if k_low == p_name or k_low == p_orig or k_low in p_name:
                    try:
                        mn = float(p.min)
                        mx = float(p.max)
                        fv = float(val)
                        if isinstance(val, dict) and "norm" in val:
                            fv = mn + float(val["norm"]) * (mx - mn)
                        fv = max(mn, min(mx, fv))
                        p.value = fv
                        applied.append(p.name)
                    except Exception:
                        pass
                    break
        return applied

    def _cmd_build_chain(self, song, args):
        track_kind = args.get("track_kind", "midi")  # midi | audio | selected
        track_name = args.get("track_name", "OpenMAX")
        devices_spec = args.get("devices", []) or []
        clip_spec = args.get("clip")

        if track_kind == "selected" and song.view.selected_track is not None:
            track = song.view.selected_track
            tracks_list = list(song.tracks)
            track_idx = tracks_list.index(track) if track in tracks_list else -1
        elif track_kind == "audio":
            track = song.create_audio_track(-1)
            track_idx = len(song.tracks) - 1
        else:
            track = song.create_midi_track(-1)
            track_idx = len(song.tracks) - 1

        if track_name:
            track.name = str(track_name)
        song.view.selected_track = track

        loaded_devices = []
        browser = self.application().browser
        for dspec in devices_spec:
            names = dspec.get("names") or [dspec.get("name", "")]
            cat = dspec.get("category", "audio_effects")
            item = self._find_native_browser_item(cat, names)
            if item is not None:
                before_len = len(track.devices)
                browser.load_item(item)
                if len(track.devices) > before_len:
                    new_dev = track.devices[-1]
                    self._apply_params(new_dev, dspec.get("params") or {})
                    loaded_devices.append(new_dev.name)
                else:
                    loaded_devices.append(item.name)

        clip_info = None
        if clip_spec and getattr(track, "has_midi_input", False):
            clip_info = self._write_clip_on_track(
                track,
                slot_index=int(clip_spec.get("slot", 0)),
                length=float(clip_spec.get("length", 16.0)),
                name=str(clip_spec.get("name", track_name)),
                notes=clip_spec.get("notes") or [],
            )

        self.show_message("OpenMAX Standard: %s (%s)" % (track.name, ", ".join(loaded_devices) or "pista lista"))
        return {
            "track_index": track_idx,
            "track_name": track.name,
            "loaded_devices": loaded_devices,
            "clip": clip_info,
        }

    def _cmd_write_clip(self, song, args):
        track_idx = int(args.get("track_index", len(song.tracks) - 1))
        track = song.tracks[track_idx]
        return self._write_clip_on_track(
            track,
            slot_index=int(args.get("slot", 0)),
            length=float(args.get("length", 16.0)),
            name=str(args.get("name", "OpenMAX Clip")),
            notes=args.get("notes") or [],
        )

    def _write_clip_on_track(self, track, slot_index, length, name, notes):
        slot = track.clip_slots[slot_index]
        if not slot.has_clip:
            slot.create_clip(length)
        clip = slot.clip
        clip.name = name

        try:
            clip.remove_notes_extended(0, 128, 0.0, max(length, float(clip.length)))
        except Exception:
            try:
                clip.select_all_notes()
                clip.replace_selected_notes(tuple())
            except Exception:
                pass

        try:
            import Live
            Spec = Live.Clip.MidiNoteSpecification
            spec_list = tuple(
                Spec(
                    pitch=int(n["pitch"]),
                    start_time=float(n["start_time"]),
                    duration=float(n["duration"]),
                    velocity=int(n.get("velocity", 100)),
                    mute=bool(n.get("mute", False)),
                )
                for n in notes
            )
            clip.add_new_notes(spec_list)
        except Exception:
            legacy = tuple(
                (
                    int(n["pitch"]),
                    float(n["start_time"]),
                    float(n["duration"]),
                    int(n.get("velocity", 100)),
                    bool(n.get("mute", False)),
                )
                for n in notes
            )
            clip.set_notes(legacy)

        return {"name": clip.name, "notes": len(notes), "length": length}
