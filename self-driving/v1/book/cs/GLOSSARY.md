# Czech edition: glossary

Read `../i18n/TRANSLATION.md` first. This file is the single source of terms for `cs/`.

## Language and voice

- Standard Czech, addressing the reader as **vy** (plural of politeness, lowercase "vy/vám/váš").
  Steps use the imperative: "Připojte", "Otevřete", "Klikněte na". The author speaks in the first
  person ("já": "natočil jsem", "doporučuji").
- Concise and natural, as a Czech maker or teacher would write it. Not word-for-word. Prefer short
  verbal phrasing over noun chains ("Uložte mapu", not "Provedení uložení mapy").
- Headings in sentence case (only the first word and proper nouns capitalized), as usual in Czech.
- Units, numbers and decimal points stay as in the English (0.25 m, 2.4 GHz, 2.0.17, 8.14V): the
  same numbers appear in program and terminal output. No decimal comma.

## Typography

- Quotes in prose: „…“ (low-high, U+201E … U+201C). Quoted English on-screen text keeps its English
  words: „Download Files for 3D Printing“. Never change quotes inside code, commands or labels.
- No-break space (U+00A0) after one-letter prepositions and conjunctions **k, s, v, z, o, u, a, i**
  (also capitalized) when the next word follows on the same line, in prose only (never in code,
  commands, URLs, figure sources or markup). Example: "v`U+00A0`kapitole 3", "s`U+00A0`robotem".
- Dash in prose: spaced en dash " – " where English uses an em dash; ranges stay as in the English.
- Arrows in paths stay as in the English: **Tools → Serial Monitor**, kapitoly 1 → 2 → 3.
- Inflect brand and product names normally: LiDAR, LiDARu, LiDARem; ESP32 and PC are
  indeclinable (to ESP32, na PC); WiFi is indeclinable (připojte se k WiFi).

## Recurring lines

| English | Česky |
|---|---|
| `Video: [title](url)` | `Video (v angličtině): [title](url)` |
| `Companion article: [title](url)` | `Doprovodný článek (v angličtině): [title](url)` |
| `!!! update "Since the video was recorded"` | `!!! update "Od natočení videa"` |
| `!!! update "Since the video was recorded: X"` | `!!! update "Od natočení videa: X"` |
| `!!! draft "Question for Ilia"` | `!!! draft "Otázka pro Iliu"` |
| Chapter 3 / Chapters 6 and 7 | kapitola 3 / kapitoly 6 a 7, inflected: "v kapitole 3", "viz kapitolu 8", "z kapitoly 1", "v kapitolách 6 a 7" (capital K at the start of a sentence) |
| Appendix B | příloha B, inflected: "v příloze B", "viz přílohu D" (capital P at the start of a sentence) |
| B.4 (section numbers in Appendix B) | B.4 (unchanged): "viz B.6" |
| Happy building! | Hodně zdaru při stavbě! |
| tip / note / warning (untitled callouts, edition.txt) | Tip / Poznámka / Upozornění |

## Chapter and appendix titles

Use these exactly as the `# ` heading of each file and in every cross-reference that quotes a title.

| File | English | Česky |
|---|---|---|
| 00-preface.md | About This Book | `# O této knize` |
| 01-assembly.md | 1. Assemble the Robot | `# 1. Sestavte robota` |
| 02-windows-software.md | 2. Set Up the Software on a Windows PC | `# 2. Nainstalujte software na PC s Windows` |
| 03-bring-up.md | 3. Upload the Firmware and Bring Up the Robot | `# 3. Nahrajte firmware a oživte robota` |
| 04-manual-mapping.md | 4. Map Your Place by Driving the Robot | `# 4. Zmapujte okolí ručním řízením robota` |
| 05-self-driving.md | 5. Let the Robot Explore and Self-Drive | `# 5. Nechte robota prozkoumávat a jezdit samostatně` |
| 06-simulation.md | 6. Practice in Simulation (No Robot Needed) | `# 6. Trénujte v simulaci (bez robota)` |
| 07-programming.md | 7. Program Your Robot | `# 7. Naprogramujte svého robota` |
| 08-ubuntu.md | 8. Using an Ubuntu PC Instead | `# 8. Použijte místo toho PC s Ubuntu` |
| 09-appendix-a-ubuntu-vm.md | Appendix A. Run Ubuntu in a Virtual Machine on Windows | `# Příloha A. Spusťte Ubuntu ve virtuálním počítači ve Windows` |
| 10-appendix-b-troubleshooting.md | Appendix B. Troubleshooting and FAQ | `# Příloha B. Řešení problémů a časté dotazy` |
| 11-appendix-c-reference.md | Appendix C. Quick Reference | `# Příloha C. Rychlý přehled` |
| 12-appendix-d-3d-printing.md | Appendix D. 3D Print the Robot Parts | `# Příloha D. Vytiskněte díly robota na 3D tiskárně` |

The preface table, like the English, shortens chapter 6 to "6. Trénujte v simulaci".

Book title: **Postavte a naprogramujte autonomního robota**.

## Terms (use consistently)

| English | Česky |
|---|---|
| Build, Program a Self-Driving Robot (book) | Postavte a naprogramujte autonomního robota |
| self-driving robot / drive itself | autonomní robot / jezdit samostatně, dojet sám |
| build pack / kit | stavebnice / kit |
| board (PCB) / driver board | deska / řídicí deska |
| dev kit module (ESP32) / 30-pin | vývojový modul / se 30 piny |
| microcontroller | mikrokontrolér |
| screw terminal | šroubová svorkovnice |
| base plate / base | základna |
| board posts / LiDAR posts | distanční sloupky desky / sloupky LiDARu |
| caster roller / caster mounts | opěrný váleček / držáky válečku |
| roller's metal shaft | kovová osička válečku |
| motor clamp | příchytka motoru |
| wheel / tire | kolo / pneumatika |
| LiDAR skirt / wider LiDAR skirt | límec LiDARu / širší límec LiDARu |
| battery case / AA batteries | bateriové pouzdro / baterie AA (alkalické baterie AA) |
| 18650 battery holder mod / 18650 cells / backstop | úprava na držák článků 18650 / články 18650 / zarážka (zarážka držáku článků) |
| rechargeable cells / battery | nabíjecí články / akumulátor (akumulátory) |
| power switch | vypínač |
| countersunk / hex button screws | šrouby se zápustnou hlavou / šrouby s půlkulatou hlavou s vnitřním šestihranem |
| hex key / hex bit | imbusový klíč / imbusový bit |
| screwdriver | šroubovák |
| wire stripper | odizolovací kleště |
| hardware (screws, nuts) | spojovací materiál |
| gear motor / gearbox | motor s převodovkou (převodový motor) / převodovka |
| connector / plug / connector housing | konektor / zástrčka (konektor) / pouzdro konektoru |
| header (pin header, e.g. `LIDAR` header) / header pin | kolíková lišta (lišta `LIDAR`) / pin lišty |
| motor cable / breakout cable (LiDAR) | kabel motoru / propojovací kabel |
| USB data cable | datový kabel USB |
| firmware / sketch / sketch data | firmware / sketch (ve sketchi, sketche) / data sketche |
| upload (to the ESP32) | nahrát (nahrávání) |
| flash (the ESP32) | flashnout (nahrát firmware) |
| compile | zkompilovat |
| board package (Arduino, "esp32 by Espressif") | balíček desek |
| Arduino IDE | Arduino IDE (v Arduino IDE) |
| Serial Monitor | Serial Monitor (sériový monitor) on first use, then Serial Monitor |
| COM port / serial port | port COM / sériový port |
| container (Docker) / image | kontejner / obraz (Docker image; "obraz `kaiaai/kaiaai:iron`") |
| commit a container | uložit kontejner do obrazu (příkazem `docker container commit`) |
| shell / terminal / pane | shell / terminál / panel |
| teleoperation / teleop | dálkové ovládání (package and command names stay `teleop`) |
| teleop keys | klávesy dálkového ovládání |
| map / mapping / to map | mapa / mapování / zmapovat (mapovat) |
| frontier exploration | průzkum hranic (frontier exploration) on first use |
| SLAM, Nav2, ROS 2, RViz, Gazebo, LiDAR, WiFi, PC, Docker, Docker Desktop, WSL2 | unchanged (ten LiDAR, to PC) |
| WiFi network / WiFi settings | síť WiFi / nastavení WiFi |
| client isolation | izolace klientů |
| X server | X server |
| goal (Nav2) | cíl |
| navigation / navigate | navigace / navigovat |
| obstacle | překážka |
| inflation radius | poloměr nafouknutí překážek (inflation radius) |
| costmap | mapa nákladů (costmap) |
| localization / pose / odometry | lokalizace / poloha (pose) / odometrie |
| node / topic / service / message | uzel / topic / služba / zpráva |
| package (ROS 2) / launch file | balíček / launch soubor |
| parameter | parametr |
| launch (a ROS 2 launch file) | spustit |
| shut down | vypnout / ukončit vše |
| simulation / simulated robot | simulace / simulovaný robot |
| troubleshooting / FAQ | řešení problémů / časté dotazy (FAQ) |
| bring-up / bring up the robot | oživení / oživit robota |
| encoder | enkodér |
| AP mode / hotspot | režim AP / hotspot |
| activity LED / solid on / blink | LED aktivity (ta LED) / svítí trvale / bliká (blikání) |
| reset (EN) button / BOOT button | tlačítko reset (EN) / tlačítko BOOT |
| AI assistant / AI coding assistant | AI asistent / AI asistent pro programování |
| program names "Face the closest object" / "Follow me" | „Otoč se k nejbližšímu předmětu“ / „Následuj mě“ (heading: "Program 1: otoč se k nejbližšímu předmětu") |
| video course | videokurz |
| builders (people who built the kit) | ti, kdo robota postavili / stavitelé |
| build guide / build notes | návod ke stavbě / poznámky ke stavbě |
| support forum | fórum podpory |
| cheat sheet / quick reference | tahák / rychlý přehled |
| slicer / seam / Seam Position | slicer / šev / **Seam Position** (poloha švu) |
| filament, PLA, PETG, 3MF, Fusion 360 | unchanged |
| open source | open source (otevřený zdrojový kód) |
| fork (a repo) | forknout |
| workbench | pracovní stůl |
| tip / warning (in prose) | tip / upozornění |
| virtual machine (VM) | virtuální počítač (VM) |
