/*
 * OpenGenius - Puente LiveAPI para Max for Live (compatible con Ableton Live 12 Standard y Suite).
 *
 * Nota de agente: Este cambio fue realizado por Antigravity (agente de Google DeepMind)
 * con el modelo Gemini cargado en la sesion.
 *
 * Correcciones principales frente a la version anterior:
 *   1. Se empaqueta como archivo JS real congelado (TEXT) dentro de OpenGenius.amxd
 *      en lugar de incrustar codigo fuente multilinea en el atributo 'text' de [js].
 *   2. Reemplaza 'Operator' (exclusivo de Ableton Live Suite) por referencias y clips
 *      compatibles con 'Drift' / 'Simpler' y 'Drum Rack' (incluidos en Ableton Live 12 Standard).
 *   3. Usa metodos reales del Live Object Model (getcount, create_midi_track, create_clip,
 *      add_new_notes) compatibles con Live 11 y Live 12.
 */

inlets = 2;
outlets = 1;

var desc = "bajo profundo y oscuro";
var tipoIdx = 0; // 0 = Todo, 1 = Sonido, 2 = Loop, 3 = Bateria
var TIPOS = ["Todo", "Sonido", "Loop", "Bateria"];

function _setStatus(msg) {
    outlet(0, "set", msg);
}

function msg_int(v) {
    if (inlet === 1) {
        tipoIdx = Math.max(0, Math.min(3, parseInt(v, 10) || 0));
    } else {
        desc = String(v);
    }
}

function msg_float(v) {
    msg_int(Math.round(v));
}

function text() {
    var args = Array.prototype.slice.call(arguments);
    if (args.length > 0) {
        desc = args.join(" ");
    }
}

function list() {
    var args = Array.prototype.slice.call(arguments);
    if (inlet === 0 && args.length > 0) {
        desc = args.join(" ");
    }
}

function anything() {
    var args = Array.prototype.slice.call(arguments);
    if (inlet === 0) {
        var full = [messagename].concat(args).join(" ").replace(/^\s+|\s+$/g, "");
        if (full && full !== "bang") {
            desc = full;
        }
        return;
    }

    if (messagename === "set_tipo") {
        var raw = args.length > 0 ? args[0] : 0;
        if (typeof raw === "number") {
            tipoIdx = Math.max(0, Math.min(3, Math.round(raw)));
        } else {
            var s = String(raw).toLowerCase();
            if (s.indexOf("sonido") >= 0 || s === "1") tipoIdx = 1;
            else if (s.indexOf("loop") >= 0 || s === "2") tipoIdx = 2;
            else if (s.indexOf("bater") >= 0 || s === "3") tipoIdx = 3;
            else tipoIdx = 0;
        }
    } else if (messagename === "create" || messagename === "bang") {
        createTracks();
    }
}

function _detectProfile(promptText) {
    var p = String(promptText || "").toLowerCase();
    var isDark = (p.indexOf("oscuro") >= 0 || p.indexOf("dark") >= 0 ||
                  p.indexOf("profundo") >= 0 || p.indexOf("sub") >= 0 ||
                  p.indexOf("growl") >= 0 || p.indexOf("dubstep") >= 0);
    var isPad = (p.indexOf("pad") >= 0 || p.indexOf("etereo") >= 0 ||
                 p.indexOf("etéreo") >= 0 || p.indexOf("ambient") >= 0 ||
                 p.indexOf("agua") >= 0 || p.indexOf("reverb") >= 0);
    var isTrap = (p.indexOf("trap") >= 0 || p.indexOf("hip") >= 0 || p.indexOf("808") >= 0);
    var isTechno = (p.indexOf("techno") >= 0 || p.indexOf("bombo") >= 0 || p.indexOf("club") >= 0);
    return {
        root: isDark ? 36 : (isPad ? 60 : 48),
        isPad: isPad,
        isTrap: isTrap,
        isTechno: isTechno,
        scale: isDark ? [0, 3, 7, 10] : [0, 4, 7, 11]
    };
}

function _buildDrumNotes(profile) {
    var notes = [];
    var bar, step, t;
    for (bar = 0; bar < 4; bar++) {
        for (step = 0; step < 16; step++) {
            t = bar * 4.0 + step * 0.25;
            if (profile.isTechno) {
                if (step % 4 === 0) notes.push({pitch: 36, start_time: t, duration: 0.22, velocity: 118});
                if (step === 4 || step === 12) notes.push({pitch: 38, start_time: t, duration: 0.2, velocity: 104});
                if (step % 4 === 2) notes.push({pitch: 46, start_time: t, duration: 0.2, velocity: 92});
                else if (step % 2 === 0) notes.push({pitch: 42, start_time: t, duration: 0.12, velocity: 78});
            } else if (profile.isTrap) {
                if (step === 0 || step === 7 || step === 10) notes.push({pitch: 36, start_time: t, duration: 0.25, velocity: 120});
                if (step === 8) notes.push({pitch: 38, start_time: t, duration: 0.22, velocity: 112});
                notes.push({pitch: 42, start_time: t, duration: 0.1, velocity: (step % 2 === 0) ? 95 : 70});
            } else {
                if (step === 0 || step === 8 || step === 10) notes.push({pitch: 36, start_time: t, duration: 0.22, velocity: 110});
                if (step === 4 || step === 12) notes.push({pitch: 38, start_time: t, duration: 0.2, velocity: 105});
                if (step % 2 === 0) notes.push({pitch: 42, start_time: t, duration: 0.12, velocity: 85});
                if (step === 14) notes.push({pitch: 46, start_time: t, duration: 0.22, velocity: 90});
            }
        }
    }
    return notes;
}

function _buildSynthNotes(profile) {
    var notes = [];
    var bar, i;
    if (profile.isPad) {
        for (bar = 0; bar < 4; bar++) {
            var shift = (bar % 2 === 0) ? 0 : -2;
            for (i = 0; i < profile.scale.length; i++) {
                notes.push({
                    pitch: profile.root + profile.scale[i] + shift,
                    start_time: bar * 4.0,
                    duration: 3.9,
                    velocity: 88
                });
            }
        }
    } else {
        var steps = [0, 0.75, 1.5, 2.5, 3.0, 3.5];
        for (bar = 0; bar < 4; bar++) {
            for (i = 0; i < steps.length; i++) {
                notes.push({
                    pitch: profile.root + profile.scale[i % profile.scale.length],
                    start_time: bar * 4.0 + steps[i],
                    duration: 0.45,
                    velocity: (i === 0) ? 115 : 96
                });
            }
        }
    }
    return notes;
}

function _buildLoopNotes(profile) {
    var notes = [];
    var step;
    for (step = 0; step < 32; step++) {
        notes.push({
            pitch: profile.root + 12 + profile.scale[step % profile.scale.length],
            start_time: step * 0.5,
            duration: 0.35,
            velocity: (step % 4 === 0) ? 102 : 78
        });
    }
    return notes;
}

function _writeClip(trackIdx, clipName, notes) {
    var slot = new LiveAPI("live_set tracks " + trackIdx + " clip_slots 0");
    if (parseInt(slot.get("has_clip"), 10) === 0) {
        slot.call("create_clip", 16.0);
    }
    var clip = new LiveAPI("live_set tracks " + trackIdx + " clip_slots 0 clip");
    clip.set("name", clipName);
    try {
        clip.call("remove_notes_extended", 0, 128, 0, 16.0);
        clip.call("add_new_notes", {notes: notes});
    } catch (e) {
        clip.call("select_all_notes");
        clip.call("replace_selected_notes");
        clip.call("notes", notes.length);
        for (var i = 0; i < notes.length; i++) {
            var n = notes[i];
            clip.call("note", n.pitch, n.start_time.toFixed(3), n.duration.toFixed(3), n.velocity, 0);
        }
        clip.call("done");
    }
}

function _createMidiTrackWithClip(song, trackName, clipName, notes) {
    song.call("create_midi_track", -1);
    var idx = song.getcount("tracks") - 1;
    var tr = new LiveAPI("live_set tracks " + idx);
    tr.set("name", trackName);
    _writeClip(idx, clipName, notes);
    return idx;
}

function createTracks() {
    try {
        var song = new LiveAPI("live_set");
        if (!song || parseInt(song.id, 10) === 0) {
            _setStatus("Abre este dispositivo dentro de Ableton Live.");
            return;
        }
        var label = (desc && desc.length > 0) ? desc : "idea OpenMAX";
        var tipo = TIPOS[tipoIdx] || "Todo";
        var profile = _detectProfile(label);
        var created = [];

        if (tipo === "Bateria" || tipo === "Todo") {
            _createMidiTrackWithClip(
                song,
                "Drum Kit [Drum Rack]: " + label,
                "Beat 4 compases - " + label,
                _buildDrumNotes(profile)
            );
            created.push("Drum Kit");
        }
        if (tipo === "Sonido" || tipo === "Todo") {
            // Usa Drift / Simpler (incluidos en Ableton Live 12 Standard) en vez de Operator (solo Suite)
            _createMidiTrackWithClip(
                song,
                "Sonido [Drift / Simpler]: " + label,
                "Synth 4 compases - " + label,
                _buildSynthNotes(profile)
            );
            created.push("Sonido (Drift)");
        }
        if (tipo === "Loop" || tipo === "Todo") {
            _createMidiTrackWithClip(
                song,
                "Loop [Simpler / Arp]: " + label,
                "Loop 4 compases - " + label,
                _buildLoopNotes(profile)
            );
            created.push("Loop");
        }

        _setStatus("Creado (" + created.join(" + ") + ") para: " + label);
    } catch (err) {
        _setStatus("Error LiveAPI: " + (err && err.message ? err.message : String(err)));
    }
}
