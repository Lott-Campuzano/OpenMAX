# OpenMAX

Nueve dispositivos **Max for Live** de código abierto, generados por código
(Python + [py2max](https://github.com/shakfu/py2max)) y listos para usar en
Ableton Live.

| Dispositivo | Tipo | Qué hace |
|---|---|---|
| **OpenDrummer** | Efecto MIDI | Secuenciador de batería de 16 pasos con 4 voces y 5 patrones, sincronizado al transporte de Live |
| **OpenSynth** | Instrumento | Sintetizador sustractivo monofónico (sierra/seno, filtro resonante, envolvente por velocidad) |
| **OpenChord** | Efecto MIDI | Convierte cada nota en un acorde de 3 notas (8 tipos), la nota original pasa intacta |
| **OpenVisual** | Efecto de audio | Generador de visuales de video para letras con OpenCV: grano, aberración cromática, ojo de pez y desenfoque gaussiano; soporta letras con marcas de tiempo, detección automática y archivo SVG para canciones sin letra |
| **OpenGrowl** | Efecto de audio | Convierte cualquier sample o sonido en growls de Dubstep, Drum & Bass o Hybrid Trap (estilo Bassify) con drive, filtro, wobble y bitcrush |
| **OpenColor** | Efecto de audio | Convierte cualquier sample o sonido en texturas de Color Bass y Chiptune con bitcrush, arpegiador, filtro y osciladores |
| **OpenNature** | Efecto de audio | Crea sonidos naturales inspirados en el álbum *Nurture* de Porter Robinson: agua, pasto/viento y ambiente con ruido, pads y delay espacial |
| **OpenGrain** | Instrumento | Sampler granular: carga un sample y genera nubes de granos con posición, spray, tamaño, pitch y densidad; filtro tipo sampler y 9 efectos (reverb, exciter, bitcrush, delay, saturación, fuzz, chorus, tremolo y sidechain) |
| **OpenGenius** | Efecto de audio | Asistente de sonidos estilo iTunes Genius: describe el sonido que buscas y crea 3 pistas (kit de batería, sonido y loop) usando solo dispositivos nativos de Ableton Live |

## Instalación

1. Copia los archivos `.amxd` de [`devices/`](devices/) a tu biblioteca de usuario:
   - **OpenDrummer.amxd** y **OpenChord.amxd** → `Documentos\Ableton\User Library\Max MIDI Effects\`
   - **OpenSynth.amxd** y **OpenGrain.amxd** → `Documentos\Ableton\User Library\Max Instruments\`
   - **OpenVisual.amxd**, **OpenGrowl.amxd**, **OpenColor.amxd**, **OpenNature.amxd** y **OpenGenius.amxd** → `Documentos\Ableton\User Library\Max Audio Effects\`
2. En Live, arrastra el dispositivo desde el navegador de la izquierda:
   - Efectos MIDI → cualquier pista MIDI (antes de un instrumento).
   - Instrumento → una pista MIDI.
   - Efectos de audio → cualquier pista de audio.
3. Requisitos: **Ableton Live 10, 11 o 12** con **Max for Live** incluido.
4. Para **OpenVisual** también necesitas **Python 3 con OpenCV** (`py -3.13 -m pip install opencv-python numpy`), ya que su motor de síntesis de video se ejecuta fuera de Max.

Los archivos `.maxpat` de la misma carpeta se abren directamente en Max (sin Live) si quieres ver o editar el patch.

## Controles

### OpenDrummer (efecto MIDI)
- **Pattern** – elige entre Rock, Funk, Techno, Hip Hop o Breaks.
- **Run** – arranca/detiene la secuencia.
- **Velocity** (1–127) – velocidad de todas las notas.
- **Decay** (10–1000 ms) – duración de cada golpe.

Funciona con el transporte de Live: pulsa **Play** en Live y **Run** en el dispositivo. Colócalo antes de un drum rack o de un sampler.

### OpenSynth (instrumento)
- **Wave** – Saw o Sine.
- **Cutoff** (20 Hz – 18 kHz) – frecuencia de corte del filtro.
- **Resonance** (0–1) – resonancia en el corte.
- **Level** (0–1) – volumen de salida.

Es monofónico: la última nota pulsada gana. La velocidad del teclado controla la envolvente (ataque 10 ms, caída 100 ms al soltar).

### OpenChord (efecto MIDI)
- **Chord** – Major, Minor, Dom 7, Major 7, Minor 7, Sus 4, Dim o Aug.
- **Velocity** (1–127) – velocidad de las notas añadidas.
- **Hold** (50–4000 ms) – cuánto suena cada nota del acorde antes de soltarse.

La nota que entra sigue saliendo tal cual (thru); encima se añaden 3 notas superiores según el intervalo elegido. Los note-off se filtran con `stripnote`.

### OpenVisual (efecto de audio)
- **Modo** – elige entre "Letras (marcadas)", "Texto plano (auto)" o "SVG (sin letra)".
- **Archivo de letras** – ruta a un `.txt` con marcas de tiempo. Formatos aceptados: `[mm:ss] texto`, `[mm:ss.ms] texto` o `MM:SS texto` (uno por línea).
- **Archivo SVG** – ruta a un `.svg` que se usará como gráfico/fondo en canciones sin letra (se extraen sus elementos `<text>`).
- **Color R / G / B** – color de las letras (0–255 cada uno).
- **Grano / Aber. Cromática / Ojo de Pez / Desenfoque Gaussiano** – cada uno tiene un interruptor (encender/apagar) y un dial de cantidad.
- **Sync Transporte** – cuando está activo, el visual avanza con el tiempo de reproducción de Live.
- **Iniciar Motor / Detener Motor** – lanza o detiene el motor OpenCV.

**Letras automáticas:** si el archivo de texto no tiene marcas de tiempo, OpenVisual reparte las líneas uniformemente a lo largo de la duración configurada.

### OpenGrowl (efecto de audio)
- **Modo** – Dubstep, Drum & Bass o Hybrid Trap.
- **Drive** – saturación y distorsión del growl.
- **Filtro Hz** – frecuencia de corte del filtro pasa-bajos.
- **Resonancia** – resonancia del filtro.
- **Wobble rate** – velocidad de modulación del filtro.
- **Wobble depth** – profundidad de la modulación wobble.
- **Bitcrush** – reducción de bits para textura cruda.
- **Nivel** – volumen de salida.

### OpenColor (efecto de audio)
- **Modo** – Color Bass o Chiptune.
- **Osc** – tipo de oscilador: Pulse, Square, Saw o Noise.
- **Bitcrush** – reducción de bits para sonido lo-fi/chiptune.
- **Arp rate** – velocidad del arpegiador.
- **Filtro Hz** – frecuencia de corte del filtro.
- **Resonancia** – resonancia del filtro.
- **Mix seco/wet** – balance entre señal original y procesada.
- **Nivel** – volumen de salida.

### OpenNature (efecto de audio)
- **Modo** – Agua, Pasto/Viento o Ambiente.
- **Flujo** – intensidad del flujo base (ruido filtrado).
- **Filtro Hz** – frecuencia de corte del filtro.
- **Resonancia** – resonancia del filtro.
- **Pad** – cantidad de pad armónico suave (ciclos).
- **Espacio** – retroalimentación del delay espacial.
- **Nivel** – volumen de salida.

### OpenGrain (instrumento)
- **Sample** – arrastra un WAV, AIFF o MP3 al recuadro (desde el navegador de Live o del sistema).
- **Position** (0–100 %) – punto de lectura del sample.
- **Spray** (0–100 %) – dispersión aleatoria alrededor de la posición.
- **Grain** (20–500 ms) – duración de cada grano.
- **Pitch** (0.25–4×) – velocidad de lectura del grano (transposición).
- **Density** (1–60 granos/s) – cuántos granos se disparan por segundo.
- **Level** (0–1) – volumen de salida.
- **Play** – arranca o detiene el motor de granos.
- **Cutoff** (20 Hz – 18 kHz) y **Resonance** (0–1) – filtro pasa-bajos tipo sampler.
- **Efectos** – cada uno tiene su interruptor y su dial de cantidad:
  - **Reverb**, **Exciter**, **Bitcrush**, **Delay**, **Saturation**, **Fuzz**, **Chorus**, **Tremolo** y **Sidechain**.
- **Reverb Size** (300–8000 ms), **Delay Time** (40–800 ms), **Delay FB** (0–90 %), **Chorus Rate** (0.1–5 Hz), **Tremolo Rate** (0.1–12 Hz) y **Sidechain Rate** (0.25–8 Hz) ajustan cada efecto.

El **Sidechain** es un ducker rítmico interno (no necesita una entrada externa): baja el volumen al ritmo de *Sidechain Rate* y lo recupera con una envolvente rápida.

### OpenGenius (efecto de audio)
- **Describe el sonido que buscas** – escribe en texto libre qué sonido necesitas (ej. "bajo profundo y oscuro", "pad etéreo con mucho reverb", "bombo técnico contundente").
- **Tipo** – elige entre "Todo", "Sonido", "Loop" o "Batería" para filtrar qué pistas crear.
- **Crear 3 pistas** – genera automáticamente 3 pistas MIDI usando exclusivamente dispositivos nativos de Ableton Live:
  - **Pista 1: Drum Kit** – con Drum Rack cargado.
  - **Pista 2: Sonido** – con Operator cargado.
  - **Pista 3: Loop** – con un clip de audio de 4 compases.
- Todo usa solo la licencia de Ableton: no descarga, no mueve ni instala nada externo.

## Construir desde el código

```powershell
py -3.13 -m pip install py2max
py -3.13 src/build_devices.py
```

El script genera los 18 archivos (`9 *.amxd` + `9 *.maxpat`) en `devices/`.
Todo el patch vive en Python: cambiar un patrón, añadir un control o tocar el cableado es editar `src/build_devices.py` y volver a ejecutarlo.

OpenVisual además usa dos módulos de Python fuera de Max:
- `src/openvisual_engine.py` – motor de síntesis de video con OpenCV.
- `src/openvisual_bridge.py` – puente entre la interfaz de Max y el motor (escribe/lee `devices/openvisual_control.json`).

## Estructura

```
OpenMAX/
├── devices/
│   ├── OpenDrummer.amxd / .maxpat
│   ├── OpenSynth.amxd   / .maxpat
│   ├── OpenChord.amxd   / .maxpat
│   ├── OpenVisual.amxd  / .maxpat   (efecto de audio + openvisual_control.json)
│   ├── OpenGrowl.amxd   / .maxpat
│   ├── OpenColor.amxd   / .maxpat
│   ├── OpenNature.amxd  / .maxpat
│   ├── OpenGrain.amxd   / .maxpat   (instrumento de granulación)
│   └── OpenGenius.amxd  / .maxpat   (asistente de sonidos estilo Genius)
├── src/
│   ├── build_devices.py           # generador de los 9 dispositivos
│   ├── openvisual_engine.py       # motor de video OpenCV
│   └── openvisual_bridge.py       # puente Max <-> motor OpenCV
├── README.md
├── LICENSE
└── presentacion/                  # ficha de cada dispositivo (Markdown)
    └── README.md
```

## Cómo funciona por dentro

- **OpenDrummer** – `metro 16n` → `counter 0 15` → `+` con desplazamiento del patrón → 4 `coll` con datos incrustados → `select 0` descarta silencios → `makenote` → `pack` → `midiformat` → `midiout`.
- **OpenSynth** – `notein` → `mtof` → `saw~`/`cycle~` → `selector~` → `lores~` (cutoff/resonancia) → `line~` (envolvente) → `plugout~`.
- **OpenChord** – `midiin` → `midiout` (paso directo) y en paralelo `midiparse` → `unpack` → `stripnote` (solo note-on) → `+ intervalo` → 3 × `makenote` → `pack` → `midiformat` → `midiout`. Los intervalos salen de un `coll` según el menú.
- **OpenVisual** – `live.object` lee `current_song_time` del set de Live y un `metro` lo reconsulta cada 200 ms; el tiempo viaja al objeto `[python]`, que actualiza `devices/openvisual_control.json`. Desde ahí, el motor `openvisual_engine.py` (OpenCV) renderiza el frame del instante actual: lee la línea de letra activa (marcadas o repartidas automáticamente) o los textos del SVG, pinta el color elegido y aplica los efectos activos (grano = ruido gaussiano; aberración cromática = desplazamiento de canales R/B; ojo de pez = remap de barril; desenfoque gaussiano = `GaussianBlur`). El resultado se muestra en una ventana OpenCV y, opcionalmente, se graba a MP4.
- **OpenGrowl** – `plugin~` (entrada de audio) → `*~` (drive) → `tanh~` (distorsión suave) → `lores~` (filtro modulado por LFO con wobble) → `downsample~` (bitcrush) → `*~` (ganancia) → `plugout~`.
- **OpenColor** – `plugin~` → `selector~` (oscilador: pulse/square/saw/noise) → `downsample~` (bitcrush) → `lores~` (filtro) → `phasor~` (arpegiador) → `*~` (mix seco/wet) → `*~` (ganancia) → `plugout~`.
- **OpenNature** – `plugin~` → `noise~` → `lores~` (flujo de agua/pasto) y `cycle~` ×2 → `+~` (pad armónico) → `delay~` con retroalimentación (espacio) → `*~` (mezcla) → `*~` (ganancia) → `plugout~`.
- **OpenGrain** – `buffer~` cargado con `live.drop`; `info~` mide la duración y 4 voces `play~` tocan segmentos (`start <posición> <fin> <ms>`) con ventana `line~` y rotación de voces por `counter`/`sel`. El filtro `lores~` hace de corte tipo sampler y después encadenan chorus (`tapin~`/`tapout~` + `cycle~`), excitador (`hip~` + `overdrive~`), bitcrush (`degrade~`), saturación (`overdrive~`), fuzz (`clip~`), delay con realimentación, reverb (`cverb~`), tremolo (`cycle~`) y un ducker rítmico (`line~` + `metro`). Cada efecto mezcla seco/procesado con `selector~`, así que activarlo no corta el grano.
- **OpenGenius** – campo de texto + selector de tipo → `[js]` con `LiveAPI` que crea 3 pistas MIDI (`Drum Rack`, `Operator`, clip de audio) y las nombra según la descripción del usuario. Usa exclusivamente dispositivos nativos de Ableton Live; no descarga ni mueve archivos externos.

La sintaxis de cableado MIDI (`makenote → pack → midiformat → midiout`) sigue el patrón de los dispositivos oficiales de Ableton (Max MIDI Sender/Receiver, Analogue Drums) y de los patches BEAP.

## Proyectos similares y créditos

- [py2max](https://github.com/shakfu/py2max) – shakfu. La librería que convierte estos patches Python en `.amxd` válidos.
- [fors-fm/lode](https://github.com/fors-fm/lode) – sintetizador monofónico de bajo y plantilla de dispositivo M4L (MIT).
- [versioduo/max4live](https://github.com/versioduo/max4live) – colección de dispositivos M4L de código abierto.
- [AffeZwei/AZ-Devices](https://github.com/AffeZwei/AZ-Devices) – LFOs, delay y secuenciadores M4L.
- [little-scale/littlescale-max-for-live](https://github.com/little-scale/littlescale-max-for-live) – dispositivos M4L de little-scale.
- [MikCas/generative-synth](https://github.com/MikCas/generative-synth) – sintetizador FM generativo M4L (MIT).
- [adriananders/Aukward-Max-For-Live](https://github.com/adriananders/Aukward-Max-For-Live) – secuenciador de tempo paso a paso (MIT).
- [zchrome/modulation_sequencer](https://github.com/zchrome/modulation_sequencer) – secuenciador de modulación M4L (GPL-3.0).
- [albincorreya/Freesound_M4L_Devices](https://github.com/albincorreya/Freesound_M4L_Devices) – búsqueda de sonidos de Freesound dentro de Live.
- Tema [max-for-live en GitHub](https://github.com/topics/max-for-live) – más secuenciadores, acordes y efectos abiertos.

## Licencia

[MIT](LICENSE) – úsalos, modifícalos y publica tu propia música con ellos.
