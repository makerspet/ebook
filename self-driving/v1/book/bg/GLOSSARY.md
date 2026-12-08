# Bulgarian edition: glossary

Read `../i18n/TRANSLATION.md` first. This file is the single source of terms for `bg/`.

## Language and voice

- Standard Bulgarian, addressing the reader as **вие** (lowercase, as in technical books).
  Steps use the plural imperative: "Свържете", "Отворете", "Щракнете върху". The author speaks in
  the first person ("аз": "записах", "събрах").
- Concise and natural, as a Bulgarian maker or teacher would write it. Not word-for-word.
- Quotes in prose: „…“ (low-high). Quoted English on-screen text keeps its English words:
  „Download Files for 3D Printing“. Never change quotes inside code, commands or URLs.
- Dash in prose: " – " (en dash with spaces).
- Units, numbers and decimal points stay as in the English (0.25 m, 2.4 GHz, 2.0.17), because the
  same numbers appear in program and terminal output. Units stay Latin (mm, cm, m, GHz, V), except video durations in prose and tables: "5 мин".
- Headings in sentence case (only the first word and proper nouns capitalized).
- Latin-script names and the definite article: prefer a Bulgarian noun in front
  ("модулът ESP32", "сензорът LiDAR", "образът на Docker", "контейнерът"). Where an article is
  unavoidable, attach it with a hyphen: LiDAR-ът / LiDAR-а. For "the PC" write "компютърът".
- Appendix letters are LATIN A, B, C, D (never Cyrillic А, В, С), also in prose:
  "приложение B", "приложение C".

## Recurring lines

| English | Български |
|---|---|
| `Video: [title](url)` | `Видео (на английски): [title](url)` |
| `Companion article: [title](url)` | `Придружаваща статия (на английски): [title](url)` |
| `!!! update "Since the video was recorded"` | `!!! update "След записа на видеото"` |
| `!!! update "Since the video was recorded: X"` | `!!! update "След записа на видеото: X"` |
| `!!! draft "Question for Ilia"` | `!!! draft "Въпрос към Ilia"` |
| Chapter 3 / Chapters 6 and 7 | глава 3 / глави 6 и 7 (capital Г at the start of a sentence); "в глава 3", "вижте глава 8" |
| Appendix B | приложение B (capital П at the start of a sentence); "в приложение D" |
| Section B.6 | раздел B.6 |
| Happy building! | Приятно сглобяване! |

## Chapter and appendix titles

Use these exactly as the `# ` heading of each file and in every cross-reference.

| File | English | Български |
|---|---|---|
| 00-preface.md | About This Book | `# За тази книга` |
| 01-assembly.md | 1. Assemble the Robot | `# 1. Сглобете робота` |
| 02-windows-software.md | 2. Set Up the Software on a Windows PC | `# 2. Инсталирайте софтуера на компютър с Windows` |
| 03-bring-up.md | 3. Upload the Firmware and Bring Up the Robot | `# 3. Качете фърмуера и пуснете робота в действие` |
| 04-manual-mapping.md | 4. Map Your Place by Driving the Robot | `# 4. Картографирайте дома си, като управлявате робота` |
| 05-self-driving.md | 5. Let the Robot Explore and Self-Drive | `# 5. Оставете робота сам да изследва и да се движи` |
| 06-simulation.md | 6. Practice in Simulation (No Robot Needed) | `# 6. Упражнявайте се в симулация (без робот)` |
| 07-programming.md | 7. Program Your Robot | `# 7. Програмирайте робота си` |
| 08-ubuntu.md | 8. Using an Ubuntu PC Instead | `# 8. Използвайте компютър с Ubuntu` |
| 09-appendix-a-ubuntu-vm.md | Appendix A. Run Ubuntu in a Virtual Machine on Windows | `# Приложение A. Стартирайте Ubuntu във виртуална машина под Windows` |
| 10-appendix-b-troubleshooting.md | Appendix B. Troubleshooting and FAQ | `# Приложение B. Отстраняване на проблеми и често задавани въпроси` |
| 11-appendix-c-reference.md | Appendix C. Quick Reference | `# Приложение C. Кратък справочник` |
| 12-appendix-d-3d-printing.md | Appendix D. 3D Print the Robot Parts | `# Приложение D. Отпечатайте частите на робота на 3D принтер` |

The preface table, like the English, shortens chapter 6 to "6. Упражнявайте се в симулация".

## Terms (use consistently)

| English | Български |
|---|---|
| Build, Program a Self-Driving Robot (book) | Сглобете и програмирайте автономен робот |
| self-driving robot | автономен робот |
| self-drive / drive itself | движи се сам / движи се автономно |
| build pack / kit | комплект за сглобяване / комплект |
| board (PCB) / driver board | платка / драйверна платка |
| dev kit module (ESP32) | развойна платка (модул) ESP32 |
| screw terminal | винтова клема |
| base plate / base | основа |
| board posts / LiDAR posts | дистанционни за платката / дистанционни за LiDAR-а |
| caster roller / caster mounts | опорна ролка / държачи на ролката |
| motor clamp | скоба за мотора |
| wheel / tire | колело / гума |
| LiDAR skirt | пръстен на LiDAR-а |
| battery case / AA batteries | кутия за батерии / батерии AA |
| 18650 cells / battery holder / backstop | акумулатори 18650 / държач за акумулатори / ограничител (на държача) |
| rechargeable cells | акумулаторни батерии (акумулатори) |
| power switch | ключ за захранването |
| countersunk / hex button screws | винтове с потъваща глава / винтове с полуобла глава и шестостен |
| hex key / hex bit | шестостенен ключ (имбус) / шестостенен накрайник |
| screwdriver | отвертка |
| wire stripper | клещи за сваляне на изолация |
| gear motor | мотор с редуктор |
| gearbox | редуктор |
| connector / plug / connector housing | конектор / щекер / корпус на конектора |
| header (board pins) / header pin | пинова рейка / пин |
| header (C/C++ `#include` file) | заглавен файл |
| breakout cable (LiDAR) | кабел-адаптер |
| firmware / sketch / sketch data | фърмуер / скеч / данни на скеча |
| upload (to the ESP32) | качване / качете |
| flash (the ESP32) | флашване / флашнете |
| compile | компилиране / компилирайте |
| board package (Arduino) | пакет за платки (board package) |
| library | библиотека |
| Serial Monitor | Serial Monitor (сериен монитор) on first use, then Serial Monitor |
| COM port / serial port | COM порт / сериен порт |
| container (Docker) / image | контейнер / образ (образът `kaiaai/kaiaai:iron`) |
| commit a container | запазете контейнера в образ с commit ("направете commit на контейнера") |
| shell / terminal / pane | команден ред (shell) / терминал / панел |
| window (PowerShell) | прозорец |
| teleoperation / teleop | дистанционно управление (package and command names stay `teleop`) |
| teleop keys | клавиши за управление |
| map / mapping / to map | карта / картографиране / картографирам |
| frontier exploration | изследване на границите (frontier exploration) |
| SLAM, Nav2, ROS 2, RViz, Gazebo, LiDAR, WiFi, Docker, Docker Desktop, WSL2 | unchanged (LiDAR-ът, мрежата WiFi) |
| PC | компютър (компютърът); "ROS 2 PC" = компютърът с ROS 2 |
| WiFi network / WiFi settings | WiFi мрежа / настройки на WiFi |
| X server | X сървър |
| goal (Nav2) | цел |
| navigation / navigate | навигация / навигирам |
| obstacle | препятствие |
| inflation radius (Nav2) | радиус на разширение на препятствията (inflation radius) on first use, then радиус на разширение |
| simulation / simulated robot | симулация / симулиран робот |
| troubleshooting | отстраняване на проблеми |
| FAQ | често задавани въпроси |
| bring-up / bring up the robot | пускане в действие / пуснете робота в действие |
| encoder | енкодер |
| AP mode / hotspot | режим AP (точка за достъп) / мобилна точка за достъп (hotspot) |
| client isolation | изолация на клиентите (client isolation) |
| activity LED / solid on / blink | светодиод за активност (светодиодът) / свети постоянно / мига |
| reset (EN) button / BOOT button | бутон за рестарт (EN) / бутон BOOT |
| shut down | изключете / спрете всичко |
| launch (a ROS 2 launch file) | стартирайте |
| AI assistant | AI асистент |
| AI coding assistant | AI асистент за програмиране |
| "Face the closest object" (program 1) | „Обърни се към най-близкия обект“ |
| "Follow me" (program 2) | „Следвай ме“ |
| cheat sheet | кратък справочник; "command cheat sheets" = справочници с команди |
| build guide / build notes (website) | ръководство за сглобяване / бележки за сглобяване |
| support forum | форум за поддръжка |
| slicer / seam | слайсер / шев |
| filament, PLA, PETG, 3MF | unchanged (филамент in prose is fine) |
| open source | с отворен код |
| fork (a repo) | направете fork (форкнете) |
| workbench | работна маса |
| tip / note / warning (in prose) | съвет / забележка / предупреждение |
| virtual machine (VM) | виртуална машина (VM) |

## Conventions

- Keys and on-screen labels stay in English as in the screenshots: **Ctrl+C**,
  **Tools → Serial Monitor**, **Upload**. A short Bulgarian gloss in parentheses on first use is
  fine: **Boards Manager** (мениджър на платките).
- "Click" = щракнете (върху); "double-click" = щракнете двукратно; "type" = въведете;
  "press" = натиснете.
