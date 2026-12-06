# Spanish edition: translation brief

Translate `../NN-*.md` (English) into `es/NN-*.md` (same file names). The book is by Ilia O.,
author of the Maker's Pet robot kit; it speaks in his first person ("yo").

## Language and voice

- Neutral Latin American Spanish, addressing the reader as **tú** (imperatives: "Conecta",
  "Abre", "Haz clic"). No voseo, no vosotros.
- Concise and clear, like the English. Respect the reader's time. Don't add explanations,
  don't drop facts. Short imperative steps stay short.
- Natural Spanish, not word-for-word. Keep the meaning, every fact, number and warning.

## Never change

- Commands, code blocks, file and folder names, paths, URLs, package/topic/parameter names,
  config keys, error messages and Serial Monitor/terminal output (these are what the reader
  sees on screen, in English).
- Figure sources: `![caption](yt:...)`, `![caption](frames/...)`, `![caption](https://...)`.
  Translate only the caption text inside `[ ]`.
- Markup: `<div class="page-break"></div>`, `<div class="keep" markdown="1">`, `<div class="pair"
  markdown="1">`, `{: .video-link }`, `{: #id }`, tables' structure, list numbering, indentation
  (code fences inside lists are indented 4 spaces; keep them exactly).
- Callout syntax `!!! update "…"`, `!!! tip`, `!!! note`, `!!! warning`, `!!! draft "…"`. Translate the
  quoted title and the body. `!!! draft` boxes are author notes: translate them too.

## On-screen labels stay in English

The screenshots show English software, so menu items, buttons and dialog labels keep their English
text, in bold as in the source: **Tools → Serial Monitor**, **Upload**, **Install Now**,
**Nav2 Goal**. You may add a short Spanish gloss in parentheses the first time it helps, e.g.
**Boards Manager** (gestor de placas). Keyboard keys: **Ctrl+C**, **Alt+Shift+-**.

## Links and headings

- Translate headings. If a heading is the target of an internal link (`](#some-slug)`), append
  `{: #some-slug }` with the ORIGINAL English slug to the translated heading so the link still
  works. Example: `## Download the robot firmware project` linked as `#download-the-robot-firmware-project`
  becomes `## Descarga el proyecto del firmware del robot {: #download-the-robot-firmware-project }`.
  Check every `](#...)` in your file and make sure its target heading carries that id.
- Chapter headings: `# 1. Ensambla el robot`; appendices: `# Apéndice A. ...`.
- `Video: [title](url)` line: translate "Video:" as "Video (en inglés):" and keep the YouTube title
  in English.
- Cross references: "Chapter 3" → "capítulo 3"; "Appendix B" → "apéndice B".

## Glossary (use consistently)

| English | Español |
|---|---|
| Build, Program a Self-Driving Robot (book) | Construye y programa un robot autónomo |
| self-driving robot | robot autónomo |
| build pack / kit | kit de montaje / kit |
| board (PCB) / driver board | placa / placa controladora |
| dev kit module (ESP32) | módulo de desarrollo |
| screw terminal | bornera de tornillo |
| base plate / base | base |
| board posts / LiDAR posts | postes de la placa / postes del LiDAR |
| caster roller / caster mounts | rodillo / soportes del rodillo |
| motor clamp | abrazadera del motor |
| wheel / tire | rueda / neumático |
| LiDAR skirt | aro del LiDAR |
| battery case / AA batteries | portapilas / pilas AA |
| power switch | interruptor de encendido |
| countersunk / hex button screws | tornillos avellanados / tornillos de cabeza redonda hexagonal |
| wire stripper | pelacables |
| firmware / sketch / sketch data | firmware / sketch / datos del sketch |
| upload (to the ESP32) | subir |
| Serial Monitor | Serial Monitor (monitor serie) |
| COM port | puerto COM |
| container (Docker) / image | contenedor / imagen |
| shell / terminal / pane | terminal / terminal / panel |
| teleoperation / teleop | teleoperación |
| map / mapping | mapa / mapeo |
| SLAM, Nav2, ROS 2, RViz, Gazebo, LiDAR, WiFi, PC | unchanged |
| goal (Nav2) | objetivo |
| simulation | simulación |
| troubleshooting | solución de problemas |
| bring-up | puesta en marcha |
| encoder | encoder |
| AP mode / hotspot | modo AP / punto de acceso |
| "Since the video was recorded" (callout title) | "Desde que se grabó el video" |
| "Question for Ilia" (draft title) | "Pregunta para Ilia" |

Units, numbers and decimal points stay as in the English (0.25 m, 2.0.17).
