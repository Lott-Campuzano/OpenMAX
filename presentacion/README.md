# OpenMAX — Presentación

> **9 dispositivos** Max for Live + **Modo Nativo Ableton Live 12 Standard** · **versión 1.1.0** · 09/12/2026
>
> Generados con **Python + py2max**. Cada recurso entrega su `.amxd` congelado con cabecera completa (`ampf` + `meta` + `ptch`), su `.maxpat` para Max y su equivalente nativo para **Ableton Live 12 Standard** (`remote_script/OpenMAX` + `src/openmax_standard.py` + `standard/midi/`).
>
> **Nota de agente:** La revisión y corrección de compatibilidad con **Ableton Live 12 Standard** fueron realizadas por **Antigravity** (agente de codificación de Google DeepMind) con el modelo **Gemini** cargado en la sesión.

OpenMAX nace de una idea simple: **que el patch sea código**. En lugar de
arrastrar objetos dentro de Max, todo el dispositivo se describe en
`src/build_devices.py` y se reconstruye con un comando:

```bash
pip install py2max
python3 src/build_devices.py
```

El resultado son **18 archivos de patch** (9 dispositivos × 2 formatos) más el **puente nativo y 13 clips `.mid`** para usar las 9 herramientas directamente en **Ableton Live 12 Standard** (incluso sin tener comprada la licencia adicional de Max for Live).

---

## Resumen

| # | Recurso | Tipo | Versión | Utilidad en una línea |
|---|---|---|---|---|
| 01 | **OpenDrummer** | Efecto MIDI | `1.1.0` | Batería de 16 pasos con 5 patrones |
| 02 | **OpenSynth** | Instrumento | `1.1.0` | Sintetizador sustractivo monofónico |
| 03 | **OpenChord** | Efecto MIDI | `1.1.0` | Convierte cada nota en un acorde |
| 04 | **OpenGrain** | Instrumento | `1.1.0` | Granulador de samples con MIDI y 9 efectos |
| 05 | **OpenVisual** | Efecto de audio | `1.1.0` | Video de letras con OpenCV + Node for Max |
| 06 | **OpenGrowl** | Efecto de audio | `1.1.0` | Growls de Dubstep / DnB / Trap |
| 07 | **OpenColor** | Efecto de audio | `1.1.0` | Color Bass y Chiptune |
| 08 | **OpenNature** | Efecto de audio | `1.1.0` | Naturaleza y ambiente estilo *Nurture* |
| 09 | **OpenGenius** | Efecto de audio | `1.1.0` | Asistente de sonidos compatible con Live 12 Standard (`Drum Rack` + `Drift` / `Simpler`) |

### Compatibilidad

| Pieza | Versión / requisito |
|---|---|
| Ableton Live 12 Standard (**sin** Max for Live) | Modo nativo incluido: `python3 src/openmax_standard.py install` + `standard/midi/*.mid` |
| Ableton Live 10, 11 o 12 (**con** Max for Live / Suite) | Archivos `.amxd` corregidos en `devices/` (con chunk `meta` y scripts congelados) |
| Max independiente | 8.5+ / 9.x abriendo `.maxpat` en `devices/` |
| Python (para OpenVisual) | Python 3.10+ con `opencv-python` y `numpy` |
| Generador | `py2max` sobre Python 3.10+ |

---

## 01 · OpenDrummer

**Tipo:** efecto MIDI · **Versión:** `1.0.0` · **Archivos:** `OpenDrummer.amxd` / `.maxpat`

**Utilidad:** secuenciador de batería de 16 pasos con 4 voces (kick, snare,
closed hat, open hat) y 5 patrones predefinidos. Se sincroniza con el
transporte de Live, así que sirve como base rítmica inmediata sin cargar un
secuenciador externo. Se coloca **antes** de un Drum Rack o sampler.

**Cómo se ve:**

```text
  OpenDrummer ········································
  [Pattern ▾]                     ◉ Run
  ⬤ Velocity                      ⬤ Decay
  ···················································
  Sincronizado con el transporte de Live:
  pulsa Play y Run para que suene.
```

| Control | Rango | Para qué |
|---|---|---|
| Pattern | Rock · Funk · Techno · Hip Hop · Breaks | Elige el patrón de 16 pasos |
| Run | on / off | Arranca o detiene la secuencia |
| Velocity | 1–127 | Velocidad de todas las notas |
| Decay | 10–1000 ms | Duración de cada golpe |

**Por dentro:** `live.object` lee el transporte, un `metro` avanza los pasos y
un `coll` guarda los 5 patrones; cada paso dispara `makenote` → `midiout`.

---

## 02 · OpenSynth

**Tipo:** instrumento · **Versión:** `1.0.0` · **Archivos:** `OpenSynth.amxd` / `.maxpat`

**Utilidad:** sintetizador sustractivo monofónico para bajos, leads y pads
sencillos. La última nota pulsada gana y la velocidad del teclado controla la
envolvente, de modo que responde al toque sin configurar nada.

**Cómo se ve:**

```text
  OpenSynth ··········································
  [Wave ▾]   ⬤ Cutoff   ⬤ Resonance   ⬤ Level
  ···················································
  Instrumento: colócalo en una pista MIDI y toca.
```

| Control | Rango | Para qué |
|---|---|---|
| Wave | Saw · Sine | Forma del oscilador |
| Cutoff | 20 Hz – 18 kHz | Frecuencia de corte del filtro |
| Resonance | 0–1 | Resonancia en el corte |
| Level | 0–1 | Volumen de salida |

**Por dentro:** `notein` → `mtof` → `saw~` / `cycle~` → `selector~` →
`lores~` → `line~` (envolvente) → `plugout~`.

---

## 03 · OpenChord

**Tipo:** efecto MIDI · **Versión:** `1.0.0` · **Archivos:** `OpenChord.amxd` / `.maxpat`

**Utilidad:** armoniza en vivo. Cada nota que tocas sigue sonando tal cual y
encima se añaden 3 notas superiores según el acorde elegido. Ideal para
bosquejar progresiones con un dedo.

**Cómo se ve:**

```text
  OpenChord ··········································
  [Chord ▾]        ⬤ Velocity      ⬤ Hold
  ···················································
  La nota original pasa tal cual; se añaden 3
  notas superiores con el acorde elegido.
```

| Control | Rango | Para qué |
|---|---|---|
| Chord | Major · Minor · Dom 7 · Major 7 · Minor 7 · Sus 4 · Dim · Aug | Tipo de acorde |
| Velocity | 1–127 | Velocidad de las notas añadidas |
| Hold | 50–4000 ms | Cuánto suena cada nota del acorde |

**Por dentro:** `midiin` → `midiout` (thru) y en paralelo `midiparse` →
`stripnote` → `+ intervalo` → 3 × `makenote` → `midiformat` → `midiout`.

---

## 04 · OpenGrain

**Tipo:** instrumento · **Versión:** `1.0.0` · **Archivos:** `OpenGrain.amxd` / `.maxpat`

**Utilidad:** convierte cualquier sample en texturas granulares. Arrastras un
WAV/AIFF/MP3 al recuadro, ajustas posición, dispersión, tamaño de grano y
densidad, y obtienes pads, nubes y glitches. Trae 9 efectos con interruptor y
cantidad, más un sidechain rítmico interno que no necesita entrada externa.

**Cómo se ve:**

```text
  OpenGrain ··········································
  SAMPLE
  ┌ Arrastra un WAV / AIFF / MP3 ─────────────────┐
  └───────────────────────────────────────────────┘
  ⬤ Position ⬤ Spray ⬤ Grain ⬤ Pitch ⬤ Density ⬤ Level  ◉ Play
  ···················································
  FILTRO:  ⬤ Cutoff   ⬤ Resonance
  EFECTOS: ◉ Reverb  ◉ Exciter  ◉ Bitcrush  ◉ Delay
           ◉ Saturation  ◉ Fuzz  ◉ Chorus  ◉ Tremolo  ◉ Sidechain
  ⬤ Reverb Size ⬤ Delay Time ⬤ Delay FB ⬤ Chorus Rate
  ⬤ Tremolo Rate ⬤ Sidechain Rate
```

| Control | Rango | Para qué |
|---|---|---|
| Sample | WAV · AIFF · MP3 | Material de origen |
| Position | 0–100 % | Punto de lectura del sample |
| Spray | 0–100 % | Dispersión aleatoria alrededor de la posición |
| Grain | 20–500 ms | Duración de cada grano |
| Pitch | 0.25–4× | Transposición del grano |
| Density | 1–60 granos/s | Granos disparados por segundo |
| Play | on / off | Arranca o detiene el motor |
| Cutoff / Resonance | 20 Hz–18 kHz / 0–1 | Filtro tipo sampler |
| Efectos | 9 interruptores + cantidad | Reverb, Exciter, Bitcrush, Delay, Saturation, Fuzz, Chorus, Tremolo, Sidechain |
| Reverb Size · Delay Time · Delay FB · Chorus Rate · Tremolo Rate · Sidechain Rate | 300–8000 ms · 40–800 ms · 0–90 % · 0.1–5 Hz · 0.1–12 Hz · 0.25–8 Hz | Ajuste fino de cada efecto |

**Por dentro:** motor de granos con `poly~`/`groove~` y una cadena de efectos
en serie; el sidechain usa un LFO con envolvente rápida para bombear el nivel.

---

## 05 · OpenVisual

**Tipo:** efecto de audio · **Versión:** `1.0.0` · **Archivos:** `OpenVisual.amxd` / `.maxpat`

**Utilidad:** genera el video de la canción en tiempo real. Lee un `.txt` con
letras marcadas por tiempo o las reparte automáticamente; si la canción no
tiene letra, usa un `.svg` como fondo. Aplica grano, aberración cromática, ojo
de pez y desenfoque gaussiano, y puede grabar a MP4.

**Cómo se ve:**

```text
  OpenVisual ·········································
  [Modo ▾]              letras.txt        fondo.svg
  ···················································
  ⬤ R  ⬤ G  ⬤ B
  ◉ Grano        ◉ Aber. Cromática   ◉ Ojo de Pez
  ◉ Desenfoque   ◉ Sync Transporte
  [ Iniciar Motor ]  [ Detener Motor ]
  ···················································
  Preview en ventana OpenCV aparte.
```

| Control | Rango | Para qué |
|---|---|---|
| Modo | Letras (marcadas) · Texto plano (auto) · SVG (sin letra) | Fuente del texto/fondo |
| Archivo de letras | `.txt` | Líneas `[mm:ss] texto`, `[mm:ss.ms] texto` o `MM:SS texto` |
| Archivo SVG | `.svg` | Fondo para canciones sin letra (extrae `<text>`) |
| Color R / G / B | 0–255 | Color de las letras |
| Grano · Aber. Cromática · Ojo de Pez · Desenfoque | interruptor + cantidad | Efectos visuales |
| Sync Transporte | on / off | Avanza con el tiempo de Live |
| Iniciar / Detener Motor | botón | Lanza o para el motor OpenCV |

**Por dentro:** el dispositivo escribe `devices/openvisual_control.json`; el
motor `src/openvisual_engine.py` lo lee y renderiza cada frame con OpenCV
(ruido gaussiano, desplazamiento R/B, remap de barril, `GaussianBlur`).

**Requisito extra:** `py -3.13 -m pip install opencv-python numpy`.

---

## 06 · OpenGrowl

**Tipo:** efecto de audio · **Versión:** `1.0.0` · **Archivos:** `OpenGrowl.amxd` / `.maxpat`

**Utilidad:** convierte cualquier sample o sonido en growls de **Dubstep**,
**Drum & Bass** o **Hybrid Trap** (estilo Bassify). Drive, filtro con wobble
modulado y bitcrush en un solo dispositivo, para basses agresivos y
transiciones.

**Cómo se ve:**

```text
  OpenGrowl ··········································
  [Modo ▾]
  ⬤ Drive   ⬤ Filtro Hz   ⬤ Resonancia      ⬤ Nivel
  ⬤ Wobble rate   ⬤ Wobble depth   ⬤ Bitcrush
```

| Control | Rango | Para qué |
|---|---|---|
| Modo | Dubstep · Drum & Bass · Hybrid Trap | Carácter del growl |
| Drive | 0–1 | Saturación y distorsión |
| Filtro Hz | 20 Hz – 18 kHz | Corte del pasa-bajos |
| Resonancia | 0–1 | Resonancia del filtro |
| Wobble rate | 0–20 Hz | Velocidad de la modulación |
| Wobble depth | 0–1 | Profundidad del wobble |
| Bitcrush | 0–1 | Reducción de bits |
| Nivel | 0–1 | Volumen de salida |

**Por dentro:** `plugin~` → `*~` (drive) → `tanh~` → `lores~` modulado por
`cycle~` (wobble) → `degrade~` (bitcrush) → `plugout~`.

---

## 07 · OpenColor

**Tipo:** efecto de audio · **Versión:** `1.1.0` · **Archivos:** `OpenColor.amxd` / `.maxpat`

**Utilidad:** crea texturas de **Color Bass** y **Chiptune** a partir de
cualquier muestra. Osciladores, bitcrush, arpegiador y filtro resonante para
sonidos lo-fi y coloridos.

**Cómo se ve:**

```text
  OpenColor ··········································
  [Modo ▾]     [Osc ▾]
  ⬤ Bitcrush   ⬤ Arp rate   ⬤ Filtro Hz
  ⬤ Resonancia   ⬤ Mix seco/wet   ⬤ Nivel
```

| Control | Rango | Para qué |
|---|---|---|
| Modo | Color Bass · Chiptune | Paleta general |
| Osc | Pulse · Square · Saw · Noise | Oscilador |
| Bitcrush | 0–24 | Reducción de bits (`degrade~`) |
| Arp rate | 0.2–30 Hz | Velocidad del arpegiador |
| Filtro Hz | 100 Hz – 10 kHz | Corte del filtro |
| Resonancia | 0–0.95 | Resonancia |
| Mix seco/wet | 0–100 % | Balance original/procesado |
| Nivel | 0–1 | Volumen de salida |

**Por dentro:** `plugin~` + seguidor de envolvente → selector de 4 osciladores (`rect~`/`saw~`/`noise~`) con `phasor~` cuantizado → `degrade~` → `lores~` → mezcla seco/wet → `plugout~`.

---

## 08 · OpenNature

**Tipo:** efecto de audio · **Versión:** `1.1.0` · **Archivos:** `OpenNature.amxd` / `.maxpat`

**Utilidad:** sonidos naturales inspirados en el álbum *Nurture* de Porter
Robinson. Agua, pasto/viento y ambiente con ruido filtrado, pads armónicos y
un delay espacial. Perfecto para intros, breakdowns y colchones ambientales.

**Cómo se ve:**

```text
  OpenNature ·········································
  [Modo ▾]
  ⬤ Flujo   ⬤ Filtro Hz   ⬤ Resonancia
  ⬤ Pad     ⬤ Espacio     ⬤ Nivel
```

| Control | Rango | Para qué |
|---|---|---|
| Modo | Agua · Pasto/Viento · Ambiente | Tipo de paisaje |
| Flujo | 0–100 % | Intensidad del ruido base |
| Filtro Hz | 200 Hz – 6 kHz | Corte del filtro |
| Resonancia | 0–0.9 | Resonancia |
| Pad | 0–100 % | Cantidad de pad armónico |
| Espacio | 0–100 % | Retroalimentación del delay |
| Nivel | 0–1 | Volumen de salida |

**Por dentro:** `plugin~` + `noise~` → `lores~` (flujo) + 2 × `cycle~` → `+~` (pad) →
`tapin~`/`tapout~` con retroalimentación (espacio) → suma → `plugout~`.

---

## 09 · OpenGenius

**Tipo:** efecto de audio · **Versión:** `1.1.0` · **Archivos:** `OpenGenius.amxd` / `.maxpat`

**Utilidad:** asistente de sonidos estilo **iTunes Genius**. Escribes con tus
palabras qué buscas ("bajo profundo y oscuro", "pad etéreo con reverb") y crea
**3 pistas MIDI** con clips de 4 compases orientados a dispositivos incluidos en
**Ableton Live 12 Standard**: Drum Kit (`Drum Rack`), Sonido (`Drift` / `Simpler`)
y Loop (`Simpler` / `Arpeggiator`), sin depender de `Operator` (exclusivo de Suite).

**Cómo se ve:**

```text
  OpenGenius ·········································
  Describe el sonido que buscas:
  ┌───────────────────────────────────────────────┐
  │ bajo profundo y oscuro                        │
  └───────────────────────────────────────────────┘
  Tipo: [Todo ▾]        [ Crear pistas ]
  Listo: escribe una idea y pulsa el botón Crear.
```

| Control | Rango | Para qué |
|---|---|---|
| Describe el sonido | texto libre (`textedit`) | La intención del usuario |
| Tipo | Todo · Sonido · Loop · Batería | Filtra qué pistas crear |
| Crear pistas | botón | Genera Drum Kit + Sonido + Loop |

**Por dentro:** `[js opengenius.js]` congelado en el `.amxd` usa `LiveAPI` (`create_midi_track`, `create_clip`, `add_new_notes`) manteniendo el paso de audio `plugin~` → `plugout~`.

---

## Estructura del repositorio

```text
OpenMAX/
├── devices/                    # 9 *.amxd + 9 *.maxpat + scripts JS congelados
│   ├── OpenDrummer.amxd / .maxpat
│   ├── OpenSynth.amxd   / .maxpat
│   ├── OpenChord.amxd   / .maxpat
│   ├── OpenGrain.amxd   / .maxpat
│   ├── OpenVisual.amxd  / .maxpat + openvisual_node.js
│   ├── OpenGrowl.amxd   / .maxpat
│   ├── OpenColor.amxd   / .maxpat
│   ├── OpenNature.amxd  / .maxpat
│   └── OpenGenius.amxd  / .maxpat + opengenius.js
├── remote_script/
│   └── OpenMAX/__init__.py     # Control Surface nativa para Ableton Live 12 Standard (sin M4L)
├── standard/
│   └── midi/                   # 13 archivos .mid (OpenDrummer y OpenChord)
├── src/
│   ├── build_devices.py        # generador y verificador de los 9 dispositivos + MIDI
│   ├── openmax_standard.py     # instalador y lanzador nativo para Ableton Live 12 Standard
│   ├── opengenius.js           # puente LiveAPI congelado en OpenGenius.amxd
│   ├── openvisual_node.js      # puente Node for Max congelado en OpenVisual.amxd
│   ├── openvisual_engine.py    # motor de video OpenCV
│   └── openvisual_bridge.py    # utilidades JSON compartidas con el motor OpenCV
├── presentacion/
│   └── README.md               # este documento
├── README.md
└── LICENSE (MIT)
```

## Instalación rápida

- **En Ableton Live 12 Standard (sin Max for Live):**
  1. Ejecuta `python3 src/openmax_standard.py install`.
  2. En Live → *Ajustes → Link, Tempo y MIDI → Superficie de control → OpenMAX*.
  3. Lanza cualquiera de los 9 dispositivos con `python3 src/openmax_standard.py` o arrastra los `.mid` de `standard/midi/`.
- **En Ableton Live con Max for Live (Standard + add-on o Suite):**
  1. Copia los `.amxd` de `devices/` a tu `User Library` (`Max MIDI Effects`, `Max Instruments`, `Max Audio Effects`).
  2. Arrastra el dispositivo desde el navegador de Live a la pista adecuada.
  3. Para OpenVisual instala además `opencv-python` y `numpy`.

## Licencia

MIT. Úsalo, modifícalo y publica tu música.
