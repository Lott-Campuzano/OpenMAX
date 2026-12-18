# OpenMAX

Nueve dispositivos **Max for Live** y utilidades nativas para **Ableton Live 12 Standard** y **Suite**, de código abierto y generados por código (Python + [py2max](https://github.com/shakfu/py2max)).

> **Nota de agente:** Este cambio, diagnóstico y corrección de compatibilidad para **Ableton Live 12 Standard** fueron realizados por **Antigravity** (agente de codificación de Google DeepMind) con el modelo **Gemini** cargado en la sesión.

| Dispositivo | Tipo | Qué hace |
|---|---|---|
| **OpenDrummer** | Efecto MIDI | Secuenciador de batería de 16 pasos con 4 voces y 5 patrones, sincronizado al transporte de Live |
| **OpenSynth** | Instrumento | Sintetizador sustractivo monofónico (sierra/seno, filtro resonante, envolvente por velocidad) |
| **OpenChord** | Efecto MIDI | Convierte cada nota en un acorde de 3 notas superiores (8 tipos), la nota original pasa intacta |
| **OpenVisual** | Efecto de audio | Generador de visuales de video para letras con OpenCV: grano, aberración cromática, ojo de pez y desenfoque gaussiano; soporta letras con marcas de tiempo, detección automática y archivo SVG para canciones sin letra |
| **OpenGrowl** | Efecto de audio | Convierte cualquier sample o sonido en growls de Dubstep, Drum & Bass o Hybrid Trap (estilo Bassify) con drive, filtro, wobble y bitcrush |
| **OpenColor** | Efecto de audio | Convierte cualquier sample o sonido en texturas de Color Bass y Chiptune con bitcrush, arpegiador, filtro y osciladores |
| **OpenNature** | Efecto de audio | Crea sonidos naturales inspirados en el álbum *Nurture* de Porter Robinson: agua, pasto/viento y ambiente con ruido, pads y delay espacial |
| **OpenGrain** | Instrumento | Sampler granular con soporte MIDI (`notein`): carga un sample y genera nubes de granos con posición, spray, tamaño, pitch y densidad; filtro tipo sampler y 9 efectos (reverb, exciter, bitcrush, delay, saturación, fuzz, chorus, tremolo y sidechain) |
| **OpenGenius** | Efecto de audio | Asistente de sonidos estilo iTunes Genius: describe el sonido que buscas y crea 3 pistas (Drum Kit, Sonido y Loop) usando dispositivos compatibles con **Ableton Live 12 Standard** (`Drum Rack`, `Drift` / `Simpler`) |

---

## ¿Por qué aparecía *"Este dispositivo no está disponible en esta versión de Live."* en Ableton Live 12 Standard?

Al arrastrar los `.amxd` originales a **Ableton Live 12 Standard** se presentaban **dos problemas combinados**:

1. **Restricción de licencia de edición en Ableton Live 12 Standard (sin el complemento Max for Live):**
   - **Max for Live** viene incluido de fábrica únicamente en **Ableton Live Suite**, o como compra adicional (*Max for Live add-on*) para **Live Standard**.
   - Aunque Live 12 Standard ejecuta internamente algunos dispositivos de fábrica firmados por Ableton (`LFO`, `Shaper`, `MIDI Monitor`), **bloquea cualquier archivo `.amxd` externo** con el aviso *"Este dispositivo no está disponible en esta versión de Live."* si la cuenta no tiene activada la licencia de Max for Live.
   - **Solución incluida en este repositorio (`OpenMAX Standard Edition`):** se añadieron **`remote_script/OpenMAX/`**, **`src/openmax_standard.py`** y **`standard/midi/*.mid`**, que usan el motor Python oficial de **Superficies de Control (MIDI Remote Scripts)** integrado en **Ableton Live 12 Standard** para instanciar y controlar las **9 utilidades** con dispositivos 100 % nativos de Live 12 Standard (`Drift`, `Simpler`, `Drum Rack`, `Chord`, `Arpeggiator`, `Saturator`, `Auto Filter`, `Redux`, `Chorus-Ensemble`, `Overdrive`, `Delay`, `Reverb`, `Auto Pan-Tremolo` y `Utility`), **sin requerir licencia de Max for Live**.

2. **Errores técnicos en los archivos `.amxd` y patches Max (corregidos para Live 12 Standard + Max for Live y Live 12 Suite):**
   - **Cabecera binaria `.amxd` sin chunk `meta`:** `py2max` escribía `ampf` seguido directamente de `ptch`, omitiendo el chunk `meta` (`meta` = `7` para contenedores congelados `mx@c`) que Ableton Live genera en sus dispositivos `.amxd`. Ahora `src/build_devices.py` empaqueta la estructura completa `ampf` → `meta` → `ptch` → `mx@c` → `dlst`.
   - **Dispositivo exclusivo de Suite en `OpenGenius`:** `OpenGenius` intentaba cargar **`Operator`** (exclusivo de Ableton Live Suite, no disponible en Live 12 Standard). Se reemplazó por **`Drift` / `Simpler`** y **`Drum Rack`**, incluidos en Live 12 Standard, además de usar llamadas reales del Live Object Model (`create_midi_track`, `create_clip`, `add_new_notes`).
   - **Scripts JS/Node congelados y rutas multiplataforma:** `OpenGenius` y `OpenVisual` incrustaban código fuente multilínea directamente como nombre de objeto `[newobj]` (y `OpenVisual` tenía una ruta local de Windows `C:\Users\PC\...` para un objeto `[python]` inexistente). Ahora empaquetan `opengenius.js` (`[js opengenius.js]`) y `openvisual_node.js` (`[node.script openvisual_node.js @autostart 1]`) congelados dentro del propio `.amxd` y compatibles con **macOS, Windows y Linux**, usando cuadros reales `textedit` y paso de audio estéreo `plugin~` → `plugout~`.
   - **Objetos MSP y cableado corregidos:** se reemplazó `downsample~` (inexistente en Max/MSP) por `degrade~` en `OpenGrowl` y `OpenColor`; `hip~` (de Pure Data) por `svf~` y operadores de señal `!-~`/`*~` en el sidechain de `OpenGrain`; `tapin~`/`tapout~` en lugar de realimentación directa sobre `delay~` en `OpenNature`; `pack 0. 10` flotante en `OpenSynth` (antes truncaba a `0` cualquier velocidad `< 127`); y se conectaron todos los controles de interfaz en `OpenGrowl`, `OpenColor` y `OpenNature`.

---

## Instalación y uso

### Opción A — Ableton Live 12 Standard **SIN** licencia de Max for Live (modo nativo)

1. Instala la superficie de control `OpenMAX` en tu `User Library`:
   ```bash
   python3 src/openmax_standard.py install
   ```
   *(Copia automáticamente `remote_script/OpenMAX` a `~/Music/Ableton/User Library/Remote Scripts/OpenMAX` en macOS o `Documentos\Ableton\User Library\Remote Scripts\OpenMAX` en Windows).*
2. Reinicia **Ableton Live 12 Standard**, abre **Ajustes (`Cmd + ,` / `Ctrl + ,`) → Link, Tempo y MIDI**, y en **Superficie de control** selecciona **`OpenMAX`** (deja Entrada y Salida en *Ninguno*).
3. Lanza el menú interactivo o cualquiera de los 9 dispositivos desde la terminal:
   ```bash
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
   ```
4. Además, en [`standard/midi/`](standard/midi/) tienes los **13 archivos MIDI estándar (`.mid`)** de **OpenDrummer** (5 patrones) y **OpenChord** (8 tipos de acorde) listos para arrastrar directamente a cualquier pista en Live 12 Standard sin configurar nada.

### Opción B — Ableton Live 12 Standard **CON** complemento Max for Live (o Ableton Live Suite)

1. Copia los archivos `.amxd` de [`devices/`](devices/) a tu biblioteca de usuario:
   - **macOS:** `~/Music/Ableton/User Library/Presets/...` (o carpetas `Max MIDI Effects`, `Max Instruments`, `Max Audio Effects` dentro de `User Library`)
   - **Windows:** `Documentos\Ableton\User Library\...`
   - **OpenDrummer.amxd** y **OpenChord.amxd** → `Max MIDI Effects/`
   - **OpenSynth.amxd** y **OpenGrain.amxd** → `Max Instruments/`
   - **OpenVisual.amxd**, **OpenGrowl.amxd**, **OpenColor.amxd**, **OpenNature.amxd** y **OpenGenius.amxd** → `Max Audio Effects/`
2. En Live, arrastra el dispositivo desde el navegador de la izquierda a la pista correspondiente.
3. Para **OpenVisual** instala también OpenCV en Python (`python3 -m pip install opencv-python numpy`).

Los archivos `.maxpat` (junto con `opengenius.js` y `openvisual_node.js` en `devices/`) se abren directamente en Max 8 / Max 9 independiente si quieres inspeccionar o editar el patch.

---

## Controles

### OpenDrummer (efecto MIDI)
- **Pattern** – elige entre Rock, Funk, Techno, Hip Hop o Breaks.
- **Run** – arranca/detiene la secuencia.
- **Velocity** (1–127) – velocidad de todas las notas.
- **Decay** (10–1000 ms) – duración de cada golpe.

Funciona sincronizado al transporte de Live (incluye paso `midiin` → `midiout`). Colócalo antes de un Drum Rack o sampler.

### OpenSynth (instrumento)
- **Wave** – Saw o Sine.
- **Cutoff** (20 Hz – 18 kHz) – frecuencia de corte del filtro.
- **Resonance** (0–0.95) – resonancia en el corte.
- **Level** (0–1) – volumen de salida.

Monofónico con envolvente sensible a todo el rango de velocidad MIDI (1–127).

### OpenChord (efecto MIDI)
- **Chord** – Major, Minor, Dom 7, Major 7, Minor 7, Sus 4, Dim o Aug.
- **Velocity** (1–127) – velocidad de las notas añadidas.
- **Hold** (50–4000 ms) – cuánto suena cada nota del acorde antes de soltarse.

### OpenVisual (efecto de audio)
- **Modo** – elige entre "Letras (marcadas)", "Texto plano (auto)" o "SVG (sin letra)".
- **Letras (`.txt`)** – ruta a un `.txt` con marcas `[mm:ss] texto`, `[mm:ss.ms] texto` o `MM:SS texto` (o texto plano repartido automáticamente).
- **Fondo (`.svg`)** – ruta a un `.svg` para canciones sin letra.
- **Color R / G / B** – color de las letras (0–255 cada uno).
- **Grano / Aber. Cromática / Ojo de Pez / Desenfoque** – interruptor + dial de cantidad.
- **Sync Transporte** – sincroniza con `current_song_time` de Live sin cortar el audio de la pista (`plugin~` → `plugout~`).
- **Iniciar / Detener** – lanza o detiene el motor OpenCV mediante Node for Max (`openvisual_node.js`).

### OpenGrowl (efecto de audio)
- **Modo** – Dubstep, Drum & Bass o Hybrid Trap (ajusta la ganancia de saturación y el rango de barrido del wobble).
- **Drive** – saturación previa a `tanh~`.
- **Filtro Hz** y **Resonancia** – frecuencia base y resonancia del filtro `lores~`.
- **Wobble rate** y **Wobble depth** – velocidad y profundidad del LFO sobre el filtro.
- **Bitcrush** – reducción de frecuencia de muestreo y bits con `degrade~`.
- **Nivel** – volumen de salida estéreo.

### OpenColor (efecto de audio)
- **Modo** – Color Bass (modulación armónica sobre el audio entrante) o Chiptune (sintetizador 8-bit disparado por el seguidor de envolvente del audio entrante).
- **Osc** – Pulse, Square, Saw o Noise.
- **Bitcrush** – reducción lo-fi con `degrade~`.
- **Arp rate** – velocidad del arpegiador cuantizado.
- **Filtro Hz** y **Resonancia** – corte y resonancia de `lores~`.
- **Mix seco/wet** – mezcla real entre la señal original de la pista y la señal procesada.
- **Nivel** – volumen de salida.

### OpenNature (efecto de audio)
- **Modo** – Agua, Pasto/Viento o Ambiente (ajusta la modulación orgánica y las frecuencias del pad).
- **Flujo** – intensidad del ruido orgánico filtrado.
- **Filtro Hz** y **Resonancia** – corte y resonancia del filtro.
- **Pad** – nivel del colchón armónico dual.
- **Espacio** – realimentación espacial con `tapin~` / `tapout~`.
- **Nivel** – volumen de salida mezclado con el audio de la pista.

### OpenGrain (instrumento)
- **Sample** – arrastra un WAV, AIFF o MP3 al recuadro (`live.drop`).
- **MIDI (`notein`)** – tocar notas MIDI transpone cromáticamente los granos (C3 / nota 60 = pitch original) y dispara granos al instante.
- **Position**, **Spray**, **Grain**, **Pitch**, **Density**, **Level** y **Play** – controles del motor granular de 4 voces `play~`.
- **Cutoff** y **Resonance** – filtro pasa-bajos tipo sampler.
- **9 Efectos** – Chorus, Exciter (`svf~` + `overdrive~`), Bitcrush (`degrade~`), Saturation, Fuzz, Delay, Reverb (`cverb~`), Tremolo y Sidechain rítmico interno.

### OpenGenius (efecto de audio)
- **Describe el sonido que buscas** – cuadro `textedit` de texto libre (ej. *"bajo profundo y oscuro"*, *"pad etéreo con mucho reverb"*, *"bombo techno contundente"*).
- **Tipo** – Todo, Sonido, Loop o Batería.
- **Crear pistas** – genera pistas MIDI con clips de 4 compases adaptados a tu descripción, orientados a dispositivos incluidos en **Ableton Live 12 Standard** (`Drum Rack`, `Drift` y `Simpler`, sin depender de `Operator`). Mantiene el audio de la pista intacto (`plugin~` → `plugout~`).

---

## Construir desde el código

```bash
pip install py2max
python3 src/build_devices.py
```

El script genera y verifica los **9 `.amxd`** (con chunk `meta` y scripts congelados), los **9 `.maxpat`**, los scripts auxiliares en `devices/` y los **13 archivos `.mid`** en `standard/midi/`.

## Estructura

```text
OpenMAX/
├── devices/
│   ├── OpenDrummer.amxd / .maxpat
│   ├── OpenSynth.amxd   / .maxpat
│   ├── OpenChord.amxd   / .maxpat
│   ├── OpenVisual.amxd  / .maxpat + openvisual_node.js
│   ├── OpenGrowl.amxd   / .maxpat
│   ├── OpenColor.amxd   / .maxpat
│   ├── OpenNature.amxd  / .maxpat
│   ├── OpenGrain.amxd   / .maxpat
│   └── OpenGenius.amxd  / .maxpat + opengenius.js
├── remote_script/
│   └── OpenMAX/__init__.py        # Control Surface nativa para Ableton Live 12 Standard (sin M4L)
├── standard/
│   └── midi/                      # 13 patrones y acordes .mid para arrastrar en Live 12 Standard
├── src/
│   ├── build_devices.py           # generador y verificador de los 9 dispositivos + MIDI
│   ├── openmax_standard.py        # instalador y lanzador nativo para Ableton Live 12 Standard
│   ├── opengenius.js              # puente LiveAPI congelado en OpenGenius.amxd
│   ├── openvisual_node.js         # puente Node for Max congelado en OpenVisual.amxd
│   ├── openvisual_engine.py       # motor de video OpenCV
│   └── openvisual_bridge.py       # utilidades JSON compartidas con el motor OpenCV
├── presentacion/
│   └── README.md                  # ficha detallada de cada dispositivo
├── README.md
└── LICENSE
```

## Proyectos similares y créditos

- [py2max](https://github.com/shakfu/py2max) – shakfu.
- [fors-fm/lode](https://github.com/fors-fm/lode) – plantilla y sintetizador M4L (MIT).
- [versioduo/max4live](https://github.com/versioduo/max4live) – colección abierta de dispositivos M4L.
- [AffeZwei/AZ-Devices](https://github.com/AffeZwei/AZ-Devices) – LFOs, delay y secuenciadores M4L.

## Licencia

[MIT](LICENSE) – úsalos, modifícalos y publica tu propia música con ellos.
