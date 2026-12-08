# OpenCreativa

Tres dispositivos **Max for Live** de código abierto, generados por código
(Python + [py2max](https://github.com/shakfu/py2max)) y listos para usar en
Ableton Live.

| Dispositivo | Tipo | Qué hace |
|---|---|---|
| **OpenDrummer** | Efecto MIDI | Secuenciador de batería de 16 pasos con 4 voces y 5 patrones, sincronizado al transporte de Live |
| **OpenSynth** | Instrumento | Sintetizador sustractivo monofónico (sierra/seno, filtro resonante, envolvente por velocidad) |
| **OpenChord** | Efecto MIDI | Convierte cada nota en un acorde de 3 notas (8 tipos), la nota original pasa intacta |
| **OpenVisual** | Efecto de audio | Generador de visuales de video para letras con OpenCV: grano, aberración cromática, ojo de pez y desenfoque gaussiano; soporta letras con marcas de tiempo, detección automática y archivo SVG para canciones sin letra |

## Instalación

1. Copia los archivos `.amxd` de [`devices/`](devices/) a tu biblioteca de usuario:
   - **OpenDrummer.amxd** y **OpenChord.amxd** → `Documentos\Ableton\User Library\Max MIDI Effects\`
   - **OpenSynth.amxd** → `Documentos\Ableton\User Library\Max Instruments\`
   - **OpenVisual.amxd** → `Documentos\Ableton\User Library\Max Audio Effects\`
2. En Live, arrastra el dispositivo desde el navegador de la izquierda:
   - Efectos MIDI → cualquier pista MIDI (antes de un instrumento).
   - Instrumento → una pista MIDI.
   - Efectos de audio → cualquier pista de audio (OpenVisual lee el tiempo de transporte).
3. Requisitos: **Ableton Live 10, 11 o 12** con **Max for Live** incluido.
4. Para OpenVisual también necesitas **Python 3 con OpenCV** (`py -3.13 -m pip install opencv-python numpy`), ya que el motor de síntesis de video se ejecuta fuera de Max.

Los archivos `.maxpat` de la misma carpeta se abren directamente en Max (sin
Live) si quieres ver o editar el patch.

## Controles

### OpenDrummer (efecto MIDI)
- **Pattern** – elige entre Rock, Funk, Techno, Hip Hop o Breaks.
- **Run** – arranca/detiene la secuencia.
- **Velocity** (1–127) – velocidad de todas las notas.
- **Decay** (10–1000 ms) – duración de cada golpe.

Funciona con el transporte de Live: pulsa **Play** en Live y **Run** en el
dispositivo. Colócalo antes de un drum rack o de un sampler.

### OpenSynth (instrumento)
- **Wave** – Saw o Sine.
- **Cutoff** (20 Hz – 18 kHz) – frecuencia de corte del filtro.
- **Resonance** (0–1) – resonancia en el corte.
- **Level** (0–1) – volumen de salida.

Es monofónico: la última nota pulsada gana. La velocidad del teclado controla
la envolvente (ataque 10 ms, caída 100 ms al soltar).

### OpenChord (efecto MIDI)
- **Chord** – Major, Minor, Dom 7, Major 7, Minor 7, Sus 4, Dim o Aug.
- **Velocity** (1–127) – velocidad de las notas añadidas.
- **Hold** (50–4000 ms) – cuánto suena cada nota del acorde antes de soltarse.

La nota que entra sigue saliendo tal cual (thru); encima se añaden 3 notas
superiores según el intervalo elegido. Los note-off se filtran con `stripnote`.

### OpenVisual (efecto de audio)

- **Modo** – elige entre "Letras (marcadas)", "Texto plano (auto)" o "SVG (sin letra)".
- **Archivo de letras** – ruta a un `.txt` con marcas de tiempo. Formatos aceptados:
  `[mm:ss] texto`, `[mm:ss.ms] texto` o `MM:SS texto` (uno por línea).
- **Archivo SVG** – ruta a un `.svg` que se usará como gráfico/fondo en canciones
  sin letra (se extraen sus elementos `<text>`).
- **Color R / G / B** – color de las letras (0–255 cada uno).
- **Grano / Aber. Cromática / Ojo de Pez / Desenfoque Gaussiano** – cada uno
  tiene un interruptor (encender/apagar) y un dial de cantidad. Son los efectos
  de vídeo que OpenCV aplica frame a frame.
- **Sync Transporte** – cuando está activo, el visual avanza con el tiempo de
  reproducción de Live.
- **Iniciar Motor / Detener Motor** – lanza o detiene el motor OpenCV. El
  motor renderiza en su propia ventana y lee los ajustes del archivo
  `devices/openvisual_control.json` (se crea automáticamente).

**Letras automáticas:** si el archivo de texto no tiene marcas de tiempo,
OpenVisual reparte las líneas uniformemente a lo largo de la duración
configurada.

**Canciones sin letra:** elige el modo "SVG (sin letra)" y apunta a un archivo
SVG; se usará como fondo gráfico. También puedes elegir un color fijo.


## Construir desde el código

```powershell
py -3.13 -m pip install py2max
py -3.13 src/build_devices.py
```

El script genera los 8 archivos (`4 *.amxd` + `4 *.maxpat`) en `devices/`.
Todo el patch vive en Python: cambiar un patrón, añadir un control o tocar el
cableado es editar `src/build_devices.py` y volver a ejecutarlo.

OpenVisual además usa dos módulos de Python fuera de Max:
- `src/openvisual_engine.py` – motor de síntesis de video con OpenCV.
- `src/openvisual_bridge.py` – puente entre la interfaz de Max y el motor
  (escribe/lee `devices/openvisual_control.json`).

## Estructura

```
OpenCreativa/
├── devices/
│   ├── OpenDrummer.amxd / .maxpat
│   ├── OpenSynth.amxd   / .maxpat
│   ├── OpenChord.amxd   / .maxpat
│   └── OpenVisual.amxd  / .maxpat   (efecto de audio + openvisual_control.json)
├── src/
│   ├── build_devices.py    # generador de los 4 dispositivos
│   ├── openvisual_engine.py        # motor de video OpenCV
│   └── openvisual_bridge.py        # puente Max <-> motor OpenCV
├── README.md
└── LICENSE
```

## Cómo funciona por dentro

- **OpenDrummer** – `metro 16n` (tiempo relativo al transporte de Live) →
  `counter 0 15` → `+` con el desplazamiento del patrón → 4 `coll` con los
  datos incrustados (clave = patrón·16 + paso, valor = nota o 0) →
  `select 0` descarta los silencios → `makenote` → `pack` → `midiformat` →
  `midiout`.
- **OpenSynth** – `notein` → `mtof` → `saw~`/`cycle~` elegidos por
  `selector~` → `lores~` (cutoff/resonancia desde los dials) → multiplicado
  por la envolvente `line~` → `plugout~`.
- **OpenChord** – `midiin` → `midiout` (paso directo) y en paralelo
  `midiparse` → `unpack` → `stripnote` (solo note-on) → `+ intervalo` →
  3 × `makenote` → `pack` → `midiformat` → `midiout`. Los intervalos salen
  de un `coll` según el menú.

- **OpenVisual** – `live.object` lee `current_song_time` del set de Live y un
  `metro` lo reconsulta cada 200 ms; el tiempo viaja al objeto `[python]`,
  que actualiza `devices/openvisual_control.json`. Desde ahí, el motor
  `openvisual_engine.py` (OpenCV) renderiza el frame del instante actual:
  lee la línea de letra activa (marcadas o repartidas automáticamente) o los
  textos del SVG, pinta el color elegido y aplica los efectos activos
  (grano = ruido gaussiano; aberración cromática = desplazamiento de canales
  R/B; ojo de pez = remap de barril; desenfoque gaussiano = `GaussianBlur`).
  El resultado se muestra en una ventana OpenCV y, opcionalmente, se graba a
  MP4. Todo el cableado MIDI/Jitter sigue generándose con `py2max` como el
  resto de dispositivos.

## Proyectos similares y créditos

- [py2max](https://github.com/shakfu/py2max) – shakfu. La librería que
  convierte estos patches Python en `.amxd` válidos (formato reingenierizado
  byte a byte, ver [docs/notes/amxd.md](https://github.com/shakfu/py2max/blob/main/docs/notes/amxd.md)).
- [fors-fm/lode](https://github.com/fors-fm/lode) – sintetizador monofónico
  de bajo y plantilla de dispositivo M4L (MIT).
- [versioduo/max4live](https://github.com/versioduo/max4live) – colección de
  dispositivos M4L de código abierto.
- [AffeZwei/AZ-Devices](https://github.com/AffeZwei/AZ-Devices) – LFOs,
  delay y secuenciadores M4L.
- [little-scale/littlescale-max-for-live](https://github.com/little-scale/littlescale-max-for-live)
  – dispositivos M4L de little-scale.
- [MikCas/generative-synth](https://github.com/MikCas/generative-synth) –
  sintetizador FM generativo M4L (MIT).
- [adriananders/Aukward-Max-For-Live](https://github.com/adriananders/Aukward-Max-For-Live)
  – secuenciador de tempo paso a paso (MIT).
- [zchrome/modulation_sequencer](https://github.com/zchrome/modulation_sequencer)
  – secuenciador de modulación M4L (GPL-3.0).
- [albincorreya/Freesound_M4L_Devices](https://github.com/albincorreya/Freesound_M4L_Devices)
  – búsqueda de sonidos de Freesound dentro de Live.
- Tema [max-for-live en GitHub](https://github.com/topics/max-for-live) –
  más secuenciadores, acordes y efectos abiertos.

La sintaxis de cableado MIDI (`makenote → pack → midiformat → midiout`) sigue
el patrón de los dispositivos oficiales de Ableton (Max MIDI Sender/Receiver,
Analogue Drums) y de los patches BEAP.

## Licencia

[MIT](LICENSE) – úsalos, modifícalos y publica tu propia música con ellos.
