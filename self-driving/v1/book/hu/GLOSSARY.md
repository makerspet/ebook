# Hungarian edition: glossary

Read `../i18n/TRANSLATION.md` first. This file is the single source of terms for `hu/`.

## Language and voice

- Standard Hungarian, addressing the reader as **te** (tegező). Steps use the imperative:
  "Csatlakoztasd", "Nyisd meg", "Kattints a ... gombra". The author speaks in the first person
  ("én", usually only in the verb: "összegyűjtöttem").
- Concise and natural, as a Hungarian maker or teacher would write it. Not word-for-word; Hungarian
  word order is free, so put the new information where it reads naturally.
- Headings in sentence case (only the first word and proper nouns capitalized).
- Units, numbers and decimal points stay as in the English (0.25 m, 2.4 GHz, 2.0.17), because the
  same numbers appear in program and terminal output. Write the unit after the number with a space;
  adjectival forms take a hyphenated suffix: "2.4 GHz-es WiFi-hálózat", "120 mm-es robot".

## Typography

- Quote prose with Hungarian quotes „…” (U+201E, U+201D); nested quotes »…«. Never inside code,
  commands, URLs or on-screen labels. Quoted English on-screen text keeps its English words:
  „Download Files for 3D Printing”.
- Dash in prose: spaced en dash ( – ). Ranges keep the English form.
- Suffixes on Latin names, abbreviations and numbers go after a hyphen when the word ends in a letter
  that isn't pronounced as written, or is an abbreviation or digit: ESP32-t, ESP32-vel, PC-n, PC-re,
  LiDAR-t, LiDAR-ral, USB-n, LED-et, firmware-t, firmware-rel, Docker-image, ROS 2-t.
  Ordinary-looking loanwords take suffixes directly: robotot, szoftvert, sketchet, konténert.
- Article a/az follows pronunciation: az ESP32, az USB, az X-szerver, az RViz, az Arduino IDE,
  az 1. fejezet, az 5. fejezet, az A függelék; but a PC, a LiDAR, a LED, a WiFi, a SLAM, a Nav2,
  a ROS 2, a Docker, a 2./3./4./6./7./8. fejezet, a B/C/D függelék.
- Keys and on-screen labels stay in English, in bold, as in the screenshots: **Ctrl+C**,
  **Tools → Serial Monitor**, **Upload**. A short Hungarian gloss in parentheses on first use is
  fine. Suffixes on a bold label go outside the bold, with a hyphen if needed: **Upload** gombra,
  **Boards Manager**-ben (prefer "a **Boards Manager** ablakban" to avoid the hyphen).

## Recurring lines

| English | Magyar |
|---|---|
| `Video: [title](url)` | `Videó (angolul): [title](url)` |
| `Companion article: [title](url)` | `Kapcsolódó cikk (angolul): [title](url)` |
| `!!! update "Since the video was recorded"` | `!!! update "A videó felvétele óta"` |
| `!!! update "Since the video was recorded: X"` | `!!! update "A videó felvétele óta: X"` |
| `!!! draft "Question for Ilia"` | `!!! draft "Kérdés Iliának"` |
| Happy building! | Jó építést! |

### Cross-references

Hungarian puts the number or letter before the noun, and the noun takes the suffix:

| English | Magyar |
|---|---|
| Chapter 3 | a 3. fejezet |
| in Chapter 3 / from Chapter 3 / to Chapter 3 | a 3. fejezetben / a 3. fejezetből / a 3. fejezethez |
| see Chapter 8 | lásd a 8. fejezetet |
| Chapter 1 / Chapter 5 | az 1. fejezet / az 5. fejezet |
| Chapters 6 and 7 | a 6. és a 7. fejezet (in: a 6. és a 7. fejezetben) |
| Chapters 2 and 3 | a 2. és a 3. fejezet |
| Appendix B | a B függelék (in: a B függelékben; see: lásd a B függeléket) |
| Appendix A | az A függelék (in: az A függelékben) |
| Appendix D | a D függelék (listed in: a D függelékben) |
| Section B.6 | B.6 (unchanged: „lásd: B.6”) |

Capital at the start of a sentence: "A 3. fejezet ...", "Az A függelék ...". In the preface table
the left column reads "A függelék", "B függelék", ... (no article).

## Chapter and appendix titles

Use these exactly as the `# ` heading of each file and in every quoted cross-reference.

| File | English | Magyar |
|---|---|---|
| 00-preface.md | About This Book | `# A könyvről` |
| 01-assembly.md | 1. Assemble the Robot | `# 1. Szereld össze a robotot` |
| 02-windows-software.md | 2. Set Up the Software on a Windows PC | `# 2. Telepítsd a szoftvereket Windows PC-re` |
| 03-bring-up.md | 3. Upload the Firmware and Bring Up the Robot | `# 3. Töltsd fel a firmware-t, és helyezd üzembe a robotot` |
| 04-manual-mapping.md | 4. Map Your Place by Driving the Robot | `# 4. Térképezd fel az otthonod a robot kézi vezetésével` |
| 05-self-driving.md | 5. Let the Robot Explore and Self-Drive | `# 5. Hagyd, hogy a robot felfedezzen és önállóan közlekedjen` |
| 06-simulation.md | 6. Practice in Simulation (No Robot Needed) | `# 6. Gyakorolj szimulációban (robot nélkül)` |
| 07-programming.md | 7. Program Your Robot | `# 7. Programozd a robotodat` |
| 08-ubuntu.md | 8. Using an Ubuntu PC Instead | `# 8. Ha inkább Ubuntu PC-t használsz` |
| 09-appendix-a-ubuntu-vm.md | Appendix A. Run Ubuntu in a Virtual Machine on Windows | `# A függelék. Futtasd az Ubuntut virtuális gépen Windows alatt` |
| 10-appendix-b-troubleshooting.md | Appendix B. Troubleshooting and FAQ | `# B függelék. Hibaelhárítás és GYIK` |
| 11-appendix-c-reference.md | Appendix C. Quick Reference | `# C függelék. Gyorsreferencia` |
| 12-appendix-d-3d-printing.md | Appendix D. 3D Print the Robot Parts | `# D függelék. Nyomtasd ki a robot alkatrészeit 3D-nyomtatóval` |

The preface table, like the English, shortens chapter 6 to "6. Gyakorolj szimulációban".

## Terms (use consistently)

| English | Magyar |
|---|---|
| Build, Program a Self-Driving Robot (book) | Építs és programozz önvezető robotot |
| self-driving robot | önvezető robot |
| self-drive / drive itself | önállóan közlekedik / magától eljut (valahová) |
| build pack / kit | építőkészlet / készlet (kit) |
| board (PCB) / driver board | panel / meghajtópanel |
| dev kit module (ESP32) | fejlesztőmodul (ESP32-E fejlesztőmodul) |
| screw terminal | csavaros sorkapocs |
| base plate / base | alaplemez / alap |
| board posts / LiDAR posts | a panel távtartói / a LiDAR távtartói |
| caster roller / caster mounts | támasztógörgő / görgőtartók |
| motor clamp | motorbilincs |
| wheel / tire | kerék / gumiabroncs (abroncs) |
| LiDAR skirt / wider LiDAR skirt | LiDAR-gyűrű / szélesebb LiDAR-gyűrű |
| battery case / AA batteries | elemtartó / AA elemek (ceruzaelemek); AA alkaline: AA alkáli elem |
| 18650 cells / battery holder / backstop | 18650-es cellák / akkutartó / ütköző (akkutartó-ütköző) |
| 2×18650 battery holder mod | 2×18650-es akkutartós átalakítás |
| rechargeable battery / cells | akkumulátor (akku) / cellák |
| power switch | főkapcsoló |
| countersunk / hex button screws | süllyesztett fejű csavarok / lencsefejű imbuszcsavarok |
| hex key / hex bit | imbuszkulcs / imbuszbit |
| screwdriver | csavarhúzó |
| wire stripper | blankolófogó |
| gear motor / gearbox | hajtóműves motor / hajtómű |
| connector / connector housing / plug | csatlakozó / csatlakozóház / dugó |
| header (pin header on the board) / header pin | tüskesor / tüske |
| header (C/C++ `#include` file) | fejlécfájl |
| breakout cable (LiDAR) | adapterkábel |
| USB data cable | USB-adatkábel |
| firmware / sketch / sketch data | firmware / sketch / a sketch adatai (`data` mappa) |
| upload (to the ESP32) | feltölt (feltöltés) |
| flash (the ESP32) | flashel (flashelés) |
| compile | lefordít (fordítás) |
| board package (Arduino) | panelcsomag (ESP32 panelcsomag) |
| Serial Monitor | Serial Monitor (soros monitor) on first use, then Serial Monitor |
| COM port / serial port | COM-port / soros port |
| container (Docker) / image | konténer / image (az image, image-et, Docker-image) |
| commit a container | a konténer commitolása; "commitold a konténert" (`docker container commit`) |
| shell / terminal / pane | shell / terminál / panel |
| teleoperation / teleop | távirányítás (package and command names stay `teleop`) |
| map / mapping / to map | térkép / térképezés / feltérképez |
| frontier exploration | frontier-alapú felfedezés |
| SLAM, Nav2, ROS 2, RViz, Gazebo, LiDAR, WiFi, PC, Docker, Docker Desktop, WSL2 | unchanged (a PC, a LiDAR, a WiFi, WiFi-hálózat) |
| WiFi network / WiFi settings | WiFi-hálózat / WiFi-beállítások |
| X server | X-szerver |
| goal (Nav2) | célpont |
| navigation / navigate | navigáció / navigál |
| obstacle | akadály |
| LiDAR scan | LiDAR-szken (a LiDAR mérései); topic names like `/scan` unchanged |
| inflation radius (Nav2) | biztonsági sáv sugara (inflation radius) on first use |
| simulation / simulated robot | szimuláció / szimulált robot |
| troubleshooting | hibaelhárítás |
| FAQ | GYIK (gyakran ismételt kérdések) |
| bring-up / bring up the robot | üzembe helyezés / üzembe helyezi a robotot |
| encoder | enkóder |
| AP mode / hotspot | AP mód / hotspot (hozzáférési pont) |
| client isolation (WiFi) | kliensek elkülönítése (client isolation) |
| activity LED / solid on / blink | aktivitásjelző LED (a LED) / folyamatosan világít / villog (villogás) |
| reset (EN) button / BOOT button | reset (EN) gomb / BOOT gomb |
| launch (a ROS 2 launch file) | elindít |
| shut down | leállít |
| AI assistant | MI-asszisztens |
| AI coding assistant | MI-alapú programozási asszisztens |
| "Face the closest object" (program 1) | „Fordulj a legközelebbi tárgy felé” |
| "Follow me" (program 2) | „Kövess engem” |
| cheat sheet | parancsösszefoglaló |
| build guide / build notes | összeszerelési útmutató / összeszerelési jegyzetek |
| support forum | támogatási fórum |
| slicer / seam | szeletelőprogram (slicer) / varrat |
| filament, PLA, PETG, 3MF | unchanged |
| 3D printer / 3D printing | 3D-nyomtató / 3D-nyomtatás |
| open source | nyílt forráskódú |
| fork (a repo) | forkol |
| workbench | munkapad |
| tip / note / warning (in prose) | tipp / megjegyzés / figyelmeztetés |
| virtual machine (VM) | virtuális gép (VM) |
