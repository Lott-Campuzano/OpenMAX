/*
 * OpenVisual - Puente Node for Max ([node.script]) multiplataforma (macOS, Windows y Linux).
 *
 * Nota de agente: Este cambio fue realizado por Antigravity (agente de Google DeepMind)
 * con el modelo Gemini cargado en la sesion.
 *
 * Reemplaza el objeto inexistente [python] (que tenia incrustada una ruta local de Windows)
 * por [node.script openvisual_node.js], incluido de serie en Max 8 / Max 9.
 */

"use strict";

const fs = require("fs");
const os = require("os");
const path = require("path");
const { spawn } = require("child_process");

let maxApi = null;
try {
    maxApi = require("max-api");
} catch (_) {
    maxApi = {
        post: (msg) => console.log(msg),
        outlet: (...args) => console.log(...args),
        addHandlers: () => {},
    };
}

function findRepoRoot() {
    const candidates = [
        process.env.OPENMAX_ROOT,
        path.resolve(__dirname, ".."),
        __dirname,
        path.join(os.homedir(), "OpenMAX"),
        path.join(os.homedir(), "Documents", "OpenMAX"),
        path.join(os.homedir(), "Documentos", "OpenMAX"),
        path.join(os.homedir(), "Music", "OpenMAX"),
        path.join(os.homedir(), "Desktop", "OpenMAX"),
    ].filter(Boolean);

    for (const dir of candidates) {
        const engine = path.join(dir, "src", "openvisual_engine.py");
        if (fs.existsSync(engine)) {
            return dir;
        }
    }
    return null;
}

const repoRoot = findRepoRoot();
const controlDir = repoRoot
    ? path.join(repoRoot, "devices")
    : path.join(os.tmpdir(), "openmax");
const controlPath = process.env.OPENVISUAL_CONTROL || path.join(controlDir, "openvisual_control.json");
const enginePath = repoRoot
    ? path.join(repoRoot, "src", "openvisual_engine.py")
    : "";

const state = {
    version: 1,
    running: false,
    modo: "letras",
    lyrics_path: "letras.txt",
    svg_path: "fondo.svg",
    color: [255, 255, 255],
    duracion: 180.0,
    fps: 30,
    time: 0.0,
    output: "",
    effects: {
        grain: false,
        grain_amt: 0.15,
        chromatic: false,
        chromatic_amt: 3.0,
        fisheye: false,
        fisheye_amt: 0.6,
        gaussian: false,
        gaussian_amt: 4.0,
    },
};

let engineProc = null;

function writeControl() {
    try {
        fs.mkdirSync(path.dirname(controlPath), { recursive: true });
        const tmp = controlPath + ".tmp";
        fs.writeFileSync(tmp, JSON.stringify(state, null, 2), "utf8");
        fs.renameSync(tmp, controlPath);
    } catch (err) {
        maxApi.post("OpenVisual: error escribiendo JSON: " + err.message);
    }
}

function normalizeMode(val) {
    const s = String(val).trim().toLowerCase();
    if (s === "0" || s.indexOf("marcadas") >= 0 || s === "letras") return "letras";
    if (s === "1" || s.indexOf("auto") >= 0 || s.indexOf("plano") >= 0) return "auto";
    if (s === "2" || s.indexOf("svg") >= 0) return "svg";
    return "letras";
}

function resolvePythonCommand() {
    if (process.env.OPENMAX_PYTHON) return [process.env.OPENMAX_PYTHON, []];
    if (process.platform === "win32") return ["py", ["-3"]];
    return ["python3", []];
}

function stopEngine() {
    state.running = false;
    writeControl();
    if (engineProc) {
        try {
            engineProc.kill("SIGTERM");
        } catch (_) {}
        engineProc = null;
    }
    maxApi.outlet("status", "Motor detenido");
}

function launchEngine() {
    state.running = true;
    writeControl();
    if (!enginePath || !fs.existsSync(enginePath)) {
        maxApi.post(
            "OpenVisual: JSON actualizado en " + controlPath +
            ". Define OPENMAX_ROOT o ejecuta: python3 src/openvisual_engine.py --control \"" + controlPath + "\""
        );
        maxApi.outlet("status", "JSON listo en: " + controlPath);
        return;
    }
    if (engineProc) {
        try {
            engineProc.kill("SIGTERM");
        } catch (_) {}
        engineProc = null;
    }
    const [cmd, prefixArgs] = resolvePythonCommand();
    engineProc = spawn(cmd, [...prefixArgs, enginePath, "--control", controlPath], {
        cwd: repoRoot || os.homedir(),
        stdio: "ignore",
    });
    engineProc.on("error", (err) => {
        maxApi.post("OpenVisual: no se pudo lanzar Python (" + err.message + ")");
    });
    maxApi.outlet("status", "Motor OpenCV activo");
}

maxApi.addHandlers({
    time: (t) => {
        const num = Number(t);
        if (!Number.isNaN(num)) {
            state.time = num;
            writeControl();
        }
    },
    set_mode: (v) => { state.modo = normalizeMode(v); writeControl(); },
    set_lyrics: (...args) => { state.lyrics_path = args.join(" ").trim(); writeControl(); },
    set_svg: (...args) => { state.svg_path = args.join(" ").trim(); writeControl(); },
    set_r: (v) => { state.color[0] = Math.max(0, Math.min(255, Math.round(Number(v) || 0))); writeControl(); },
    set_g: (v) => { state.color[1] = Math.max(0, Math.min(255, Math.round(Number(v) || 0))); writeControl(); },
    set_b: (v) => { state.color[2] = Math.max(0, Math.min(255, Math.round(Number(v) || 0))); writeControl(); },
    set_grain: (v) => { state.effects.grain = Boolean(Math.round(Number(v) || 0)); writeControl(); },
    set_grain_amt: (v) => { state.effects.grain_amt = (Number(v) || 0) / 100.0; writeControl(); },
    set_chromatic: (v) => { state.effects.chromatic = Boolean(Math.round(Number(v) || 0)); writeControl(); },
    set_chromatic_amt: (v) => { state.effects.chromatic_amt = Number(v) || 0; writeControl(); },
    set_fisheye: (v) => { state.effects.fisheye = Boolean(Math.round(Number(v) || 0)); writeControl(); },
    set_fisheye_amt: (v) => { state.effects.fisheye_amt = (Number(v) || 0) / 100.0; writeControl(); },
    set_gaussian: (v) => { state.effects.gaussian = Boolean(Math.round(Number(v) || 0)); writeControl(); },
    set_gaussian_amt: (v) => { state.effects.gaussian_amt = Number(v) || 0; writeControl(); },
    launch: () => launchEngine(),
    stop: () => stopEngine(),
});

writeControl();

module.exports = { state, normalizeMode, controlPath };
