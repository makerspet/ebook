# Ediția în limba română: glosar

Citiți mai întâi `../i18n/TRANSLATION.md`. Acest fișier este sursa unică a termenilor pentru `ro/`.
Fiecare traducător îl urmează întocmai; dacă aveți nevoie de un termen recurent care lipsește,
alegeți-l și menționați-l în raport.

## Limbă și ton

- Română standard, firească, așa cum ar scrie un maker sau un profesor din România. Cititorul este
  abordat cu **dumneavoastră**; pașii folosesc imperativul de politețe: „Conectați”, „Deschideți”,
  „Faceți clic pe”. Autorul vorbește la persoana întâi („eu”, „am înregistrat”).
- Concis și clar, ca în engleză. Nu adăugați explicații, nu omiteți fapte, numere sau avertismente.
  Pașii scurți rămân scurți. Nu traduceți cuvânt cu cuvânt.
- Diacritice corecte, cu virgulă dedesubt: **ș ț Ș Ț** (U+0219, U+021B, U+0218, U+021A), niciodată
  cu sedilă (U+015F, U+0163). Și ă, â, î.
- Ghilimele românești în proză: „…” (U+201E deschidere, U+201D închidere). Textul de pe ecran citat
  rămâne în engleză: „Download Files for 3D Printing”. Niciodată ghilimele în cod, comenzi sau URL-uri.
- Numerele, unitățile și punctul zecimal rămân ca în engleză (0.25 m, 2.4 GHz, 2.0.17).
- Titlurile: doar primul cuvânt și numele proprii cu majusculă.
- Cuvintele străine neadaptate și siglele se articulează cu cratimă: LiDAR-ul, ESP32-ul, PC-ul,
  WiFi-ul, firmware-ul, software-ul, sketch-ul, slicer-ul, LED-ul. Cuvintele adaptate se articulează
  fără cratimă: containerul, driverul, encoderul, terminalul. „Arduino IDE” se articulează
  „Arduino IDE-ul” doar când fraza o cere.
- Etichetele de pe ecran (meniuri, butoane, ferestre) rămân în engleză, îngroșate ca în original:
  **Tools → Serial Monitor**, **Upload**. Prima dată se poate adăuga o scurtă glosă în paranteză.

## Rânduri fixe și casete

| English | Română |
|---|---|
| `Video: [title](url)` | `Videoclip (în engleză): [title](url)` (titlul YouTube rămâne în engleză) |
| `Companion article: [title](url)` | `Articol însoțitor (în engleză): [title](url)` |
| `!!! update "Since the video was recorded"` | `!!! update "De la înregistrarea videoclipului"` |
| `!!! update "Since the video was recorded: X"` | `!!! update "De la înregistrarea videoclipului: X"` |
| `!!! draft "Question for Ilia"` | `!!! draft "Întrebare pentru Ilia"` |
| tip / note / warning (casete, `edition.txt`) | Sfat / Notă / Atenție |
| Happy building! | Spor la construit! |

## Titlurile capitolelor și anexelor

Folosiți-le exact ca titlu `# ` al fiecărui fișier și în orice trimitere care citează titlul.

| Fișier | English | Română |
|---|---|---|
| 00-preface.md | About This Book | `# Despre această carte` |
| 01-assembly.md | 1. Assemble the Robot | `# 1. Asamblați robotul` |
| 02-windows-software.md | 2. Set Up the Software on a Windows PC | `# 2. Instalați software-ul pe un PC cu Windows` |
| 03-bring-up.md | 3. Upload the Firmware and Bring Up the Robot | `# 3. Încărcați firmware-ul și puneți robotul în funcțiune` |
| 04-manual-mapping.md | 4. Map Your Place by Driving the Robot | `# 4. Cartografiați-vă locuința conducând robotul` |
| 05-self-driving.md | 5. Let the Robot Explore and Self-Drive | `# 5. Lăsați robotul să exploreze și să se deplaseze singur` |
| 06-simulation.md | 6. Practice in Simulation (No Robot Needed) | `# 6. Exersați în simulare (fără robot)` |
| 07-programming.md | 7. Program Your Robot | `# 7. Programați-vă robotul` |
| 08-ubuntu.md | 8. Using an Ubuntu PC Instead | `# 8. Folosiți un PC cu Ubuntu` |
| 09-appendix-a-ubuntu-vm.md | Appendix A. Run Ubuntu in a Virtual Machine on Windows | `# Anexa A. Rulați Ubuntu într-o mașină virtuală pe Windows` |
| 10-appendix-b-troubleshooting.md | Appendix B. Troubleshooting and FAQ | `# Anexa B. Depanare și întrebări frecvente` |
| 11-appendix-c-reference.md | Appendix C. Quick Reference | `# Anexa C. Referință rapidă` |
| 12-appendix-d-3d-printing.md | Appendix D. 3D Print the Robot Parts | `# Anexa D. Imprimați 3D piesele robotului` |

Tabelul din prefață, ca în engleză, scurtează capitolul 6 la „6. Exersați în simulare”.

Titlul cărții: **Construiți și programați un robot autonom** (copertă: „Construiți și programați” /
„un robot autonom”).

## Trimiteri

- „Chapter 3” → „capitolul 3” (în capitolul 3, din capitolul 3, vezi capitolul 3); „Chapters 6 and 7”
  → „capitolele 6 și 7”; „Chapter 1 → 8 → 4 → 5” → „capitolele 1 → 8 → 4 → 5”.
- „Appendix B” → „anexa B” (în anexa B, din anexa B).
- Cu majusculă la început de propoziție sau în tabel: „Capitolul 6”, „Anexa B”.

## Termeni (folosiți-i consecvent)

| English | Română |
|---|---|
| Build, Program a Self-Driving Robot (book) | Construiți și programați un robot autonom |
| self-driving robot | robot autonom |
| build pack / kit | kit de asamblare / kit |
| board (PCB) / driver board | placă / placă de comandă |
| dev kit module (ESP32) | modul de dezvoltare |
| screw terminal | clemă cu șurub |
| base plate / base | bază |
| board posts / LiDAR posts | distanțierele plăcii / distanțierele LiDAR-ului |
| caster roller / caster mounts | rolă / suporturile rolei |
| motor clamp | brida motorului (bride de motor) |
| wheel / tire | roată / anvelopă |
| LiDAR skirt | inelul LiDAR-ului |
| battery case / AA batteries | suport de baterii / baterii AA |
| alkaline batteries | baterii alcaline |
| 18650 cells / battery holder / backstop | acumulatori 18650 / suport de acumulatori / opritor |
| rechargeable cells | acumulatori (celule reîncărcabile) |
| power switch | întrerupător de alimentare |
| countersunk / hex button screws | șuruburi cu cap înecat / șuruburi cu cap semirotund și locaș hexagonal |
| hex key / hex bit | cheie imbus / bit imbus |
| screwdriver | șurubelniță |
| wire stripper | clește de dezizolat |
| hardware (screws, nuts) | elemente de asamblare (șuruburi, piulițe) |
| hardware (physical robot, vs software) | hardware (partea fizică) |
| gear motor (N20) | motoreductor |
| gearbox | reductor (cutia de viteze a motorului: „reductorul”) |
| connector / connector housing | conector / carcasa conectorului |
| header (pin header on the board) / header pin | conector cu pini / pin |
| header file (C/C++) | fișier header |
| breakout cable (LiDAR) | cablu adaptor |
| firmware / sketch / sketch data | firmware / sketch / datele sketch-ului |
| upload (to the ESP32) | a încărca (încărcarea) |
| flash (the ESP32) | a programa (ESP32-ul) / a scrie firmware-ul |
| compile | a compila (compilarea) |
| board package (Arduino) | pachetul de plăci |
| toolchain | toolchain (lanțul de compilare) |
| Serial Monitor | Serial Monitor (monitorul serial) |
| COM port / serial port | port COM / port serial |
| baud rate | baud rate (viteză de transmisie) |
| container (Docker) / image | container / imagine |
| commit a container (Docker) | a face commit containerului (salvează modificările în imagine) |
| shell / terminal / pane | shell / terminal / panou |
| window (PowerShell) | fereastră |
| X server | server X |
| teleoperation / teleop | teleoperare |
| map / mapping / to map | hartă / cartografiere / a cartografia |
| map your place | a vă cartografia locuința (sau „spațiul” unde e nevoie de un termen neutru) |
| SLAM, Nav2, ROS 2, RViz, Gazebo, LiDAR, WiFi, PC, Docker, WSL2 | neschimbate (LiDAR-ul, WiFi-ul, PC-ul) |
| goal (Nav2) | obiectiv (mesajul „Goal Failed” rămâne) |
| navigation / navigate | navigare / a naviga |
| frontier exploration | explorarea frontierelor |
| localization | localizare |
| obstacle | obstacol |
| inflation radius (Nav2) | raza de inflare (inflation radius) |
| simulation / simulated robot | simulare / robot simulat |
| troubleshooting | depanare |
| FAQ | întrebări frecvente |
| bring-up / bring up | punere în funcțiune / a pune în funcțiune |
| encoder | encoder |
| AP mode / hotspot | mod AP / hotspot |
| client isolation (WiFi) | izolarea clienților |
| activity LED / solid on / blink | LED-ul de activitate / aprins continuu / clipire (clipește) |
| reset (EN) button / BOOT button | butonul de reset (EN) / butonul BOOT |
| AI assistant | asistent AI |
| AI coding assistant | asistent AI de programare |
| program 1: face the closest object | programul 1: „întoarce-te spre cel mai apropiat obiect” |
| program 2: follow me | programul 2: „urmează-mă” |
| build guide / build notes | ghid de asamblare / note de asamblare |
| builders (people who built the kit) | cei care au construit robotul |
| support forum | forum de suport |
| command cheat sheet | fișă cu comenzi |
| quick reference | referință rapidă |
| open source | open source |
| fork (a repo) | a face fork |
| workbench | banc de lucru |
| filament, PLA, PETG, 3MF, Fusion 360 | neschimbate |
| 3D print (verb) | a imprima 3D |
| slicer / seam | slicer / cusătură (seam) |
| tip / warning (in prose) | sfat / avertisment |
| virtual machine (VM) | mașină virtuală (VM) |
