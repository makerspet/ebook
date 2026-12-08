# Nederlandse editie: glossarium

Lees eerst `../i18n/TRANSLATION.md`. Dit bestand is de enige bron van termen voor `nl/`. Elke
vertaler volgt het; heb je een terugkerende term nodig die hier niet staat, kies er een en meld die
in je rapport.

## Taal en toon

- Standaardnederlands dat in Nederland en Vlaanderen goed leest. Spreek de lezer aan met **je/jij**
  (niet "u"). Stappen in de gebiedende wijs: "Sluit ... aan", "Open", "Klik op". De auteur spreekt
  in de eerste persoon ("ik").
- Beknopt en helder, zoals het Engels. Geen uitleg toevoegen, geen feiten, getallen of
  waarschuwingen weglaten. Natuurlijk Nederlands zoals een Nederlandse maker het schrijft, niet
  woord voor woord.
- Koppen in zinsopbouw: alleen het eerste woord en eigennamen met hoofdletter. Hoofdstuk- en
  bijlagekoppen in de onbepaalde wijs ("De robot in elkaar zetten"), zoals in Nederlandse
  handleidingen gebruikelijk.
- Getallen, eenheden en decimale punten blijven zoals in het Engels (0.25 m, 2.4 GHz, 2.0.17),
  omdat dezelfde getallen in programma- en terminaluitvoer staan. Gebruik dus geen decimale komma.
  Schrijf liever "een wifinetwerk op 2.4 GHz" dan een samenstelling met een getal erin.
- Aanhalingstekens in lopende tekst: rechte dubbele "…", zoals in het Engels. Geciteerde Engelse
  schermtekst houdt zijn Engelse woorden: de sectie "Download Files for 3D Printing".
- Spelling volgens het Groene Boekje: "pc" (klein: de pc, Windows-pc, Ubuntu-pc), "wifi" in lopende
  tekst (het wifinetwerk, de wifi-instellingen); schermlabels, netwerknamen en uitvoer houden
  "WiFi". Samenstellingen met afkortingen, cijfers of productnamen krijgen een koppelteken:
  ESP32-module, LiDAR-scan, Docker-image, USB-kabel, AA-batterijen, 3D-printer, ROS 2-pc.
- Leenwoorden die makers gebruiken blijven: firmware, sketch, slicer, LiDAR, container, image,
  encoder, header, connector. Werkwoorden vervoegen: uploaden (geüpload), flashen (geflasht),
  committen (gecommit), forken (geforkt).
- Schermlabels en toetsen blijven Engels en vet zoals in de bron: **Tools → Serial Monitor**,
  **Upload**, **Nav2 Goal**, **Ctrl+C**. Een korte Nederlandse toelichting tussen haakjes bij het
  eerste gebruik mag.

## Vaste regels

| English | Nederlands |
|---|---|
| `Video: [title](url)` | `Video (in het Engels): [title](url)` (YouTube-titel blijft Engels) |
| `Companion article: [title](url)` | `Begeleidend artikel (in het Engels): [title](url)` |
| `!!! update "Since the video was recorded"` | `!!! update "Sinds de video-opname"` |
| `!!! update "Since the video was recorded: X"` | `!!! update "Sinds de video-opname: X"` |
| `!!! draft "Question for Ilia"` | `!!! draft "Vraag voor Ilia"` |
| Chapter 3 / Chapters 6 and 7 | hoofdstuk 3 / hoofdstukken 6 en 7 (hoofdletter aan het begin van een zin en in tabellen) |
| Appendix B | bijlage B (hoofdletter aan het begin van een zin en in tabellen); "zie bijlage D", "in bijlage B" |
| section B.4 | paragraaf B.4 (nummers blijven gelijk) |
| Happy building! | Veel bouwplezier! |

Calloutwoorden (via `edition.txt`): tip → **Tip**, note → **Opmerking**, warning → **Let op**.

## Titels van boek, hoofdstukken en bijlagen

Boektitel: **Bouw en programmeer een zelfrijdende robot**

Gebruik deze koppen precies zo als `# `-regel van elk bestand en in elke kruisverwijzing die een
titel noemt.

| Bestand | English | Nederlands |
|---|---|---|
| 00-preface.md | About This Book | `# Over dit boek` |
| 01-assembly.md | 1. Assemble the Robot | `# 1. De robot in elkaar zetten` |
| 02-windows-software.md | 2. Set Up the Software on a Windows PC | `# 2. De software installeren op een Windows-pc` |
| 03-bring-up.md | 3. Upload the Firmware and Bring Up the Robot | `# 3. De firmware uploaden en de robot in gebruik nemen` |
| 04-manual-mapping.md | 4. Map Your Place by Driving the Robot | `# 4. Je huis in kaart brengen door de robot te besturen` |
| 05-self-driving.md | 5. Let the Robot Explore and Self-Drive | `# 5. De robot zelf laten verkennen en rijden` |
| 06-simulation.md | 6. Practice in Simulation (No Robot Needed) | `# 6. Oefenen in simulatie (geen robot nodig)` |
| 07-programming.md | 7. Program Your Robot | `# 7. Je robot programmeren` |
| 08-ubuntu.md | 8. Using an Ubuntu PC Instead | `# 8. In plaats daarvan een Ubuntu-pc gebruiken` |
| 09-appendix-a-ubuntu-vm.md | Appendix A. Run Ubuntu in a Virtual Machine on Windows | `# Bijlage A. Ubuntu draaien in een virtuele machine op Windows` |
| 10-appendix-b-troubleshooting.md | Appendix B. Troubleshooting and FAQ | `# Bijlage B. Problemen oplossen en veelgestelde vragen` |
| 11-appendix-c-reference.md | Appendix C. Quick Reference | `# Bijlage C. Beknopt naslagwerk` |
| 12-appendix-d-3d-printing.md | Appendix D. 3D Print the Robot Parts | `# Bijlage D. De robotonderdelen 3D-printen` |

De tabel in het voorwoord kort hoofdstuk 6 af, net als het Engels: "6. Oefenen in simulatie".

## Termen (consequent gebruiken)

| English | Nederlands |
|---|---|
| Build, Program a Self-Driving Robot (book) | Bouw en programmeer een zelfrijdende robot |
| self-driving robot | zelfrijdende robot |
| self-drive / drive itself / autonomous | zelf rijden / zelfstandig rijden / autonoom |
| build pack / kit | bouwpakket / kit |
| assemble / assembly | in elkaar zetten / montage (het in elkaar zetten) |
| builders (people who built the kit) | bouwers |
| board (PCB) / driver board | board (het board) / driverboard |
| dev kit module (ESP32) | devkitmodule (ESP32-devkitmodule; "30-pin dev kit module" → devkitmodule met 30 pinnen) |
| microcontroller | microcontroller |
| screw terminal | schroefklem |
| base plate / base | grondplaat / basis |
| board posts / LiDAR posts | afstandsbussen van het board / afstandsbussen van de LiDAR |
| caster roller / caster mounts | steunrol / steunrolhouders |
| motor clamp | motorklem |
| wheel / tire | wiel / band |
| LiDAR skirt / wider LiDAR skirt | LiDAR-ring / bredere LiDAR-ring |
| battery case / AA batteries | batterijhouder / AA-batterijen |
| 18650 battery holder mod / battery holder backstop | ombouw naar 18650-accuhouder / aanslag van de accuhouder |
| rechargeable cells / 18650 cells | oplaadbare cellen / 18650-cellen (accu's) |
| power switch | aan/uit-schakelaar |
| countersunk / hex button screws | verzonken schroeven / bolkopschroeven met binnenzeskant |
| hex key / hex bit | inbussleutel / inbusbit |
| hardware (screws, nuts) | bevestigingsmateriaal |
| screwdriver | schroevendraaier |
| wire stripper | striptang |
| gear motor (N20) | reductiemotor (N20-reductiemotor) |
| gearbox / gears / core shaft | tandwielkast / tandwielen / motoras |
| motor cable / breakout cable (LiDAR) | motorkabel / adapterkabel |
| connector / connector housing | connector / connectorbehuizing |
| header (`LIDAR` header) / header pin | header (de `LIDAR`-header) / headerpin |
| firmware / sketch / sketch data | firmware / sketch / sketchdata |
| upload (to the ESP32) | uploaden (geüpload) |
| flash (the ESP32) | flashen (geflasht) |
| compile | compileren |
| board package (Arduino, "esp32 by Espressif") | boardpakket |
| Serial Monitor | Serial Monitor (seriële monitor) bij eerste gebruik, daarna Serial Monitor |
| COM port / serial port | COM-poort / seriële poort |
| baud rate | baudrate |
| container (Docker) / image | container / image (de image) |
| commit a container | een container committen (`docker container commit`) |
| shell / terminal / pane | shell / terminal / deelvenster |
| window (PowerShell) | venster |
| X server | X-server |
| launch (ROS 2 launch file, a container) | starten |
| launch file | launchbestand |
| node / topic / package (ROS 2) | node / topic / pakket |
| teleoperation / teleop | op afstand besturen (zelfstandig: teleoperatie); pakket- en commandonamen blijven `teleop` |
| drive (the robot by hand) | besturen / rijden met |
| map / mapping / to map | kaart / het in kaart brengen (kartering) / in kaart brengen |
| map your place | je huis in kaart brengen (neutraal: "je ruimte") |
| frontier exploration / explore | frontier-exploratie (verkennen van grenzen) / verkennen |
| SLAM, Nav2, ROS 2, RViz, Gazebo, LiDAR, Docker, Docker Desktop, WSL2, Arduino IDE | ongewijzigd (de LiDAR, de ESP32, de Arduino IDE) |
| PC / Windows PC / ROS 2 PC | pc / Windows-pc / ROS 2-pc |
| WiFi / WiFi network / WiFi settings | wifi / wifinetwerk / wifi-instellingen (schermlabels en uitvoer: "WiFi") |
| client isolation | clientisolatie ("client isolation") |
| goal (Nav2) | doel |
| navigation / navigate | navigatie / navigeren |
| obstacle | obstakel |
| localization / pose / odometry | lokalisatie / pose / odometrie |
| costmap / inflation radius | costmap / inflation radius (afstand die de robot tot obstakels houdt) |
| simulation / simulated robot | simulatie / gesimuleerde robot |
| troubleshooting | problemen oplossen |
| FAQ | veelgestelde vragen (FAQ) |
| bring-up / bring up the robot | ingebruikname / de robot in gebruik nemen |
| encoder | encoder |
| AP mode / hotspot | AP-modus / hotspot |
| activity LED / solid on / slow blink / fast blink | activiteits-LED (de LED) / brandt continu / knippert langzaam / knippert snel |
| reset (EN) button / BOOT button | resetknop (EN) / BOOT-knop |
| shut down | afsluiten / alles stoppen |
| AI assistant / AI coding assistant | AI-assistent / AI-codeerassistent |
| "Face the closest object" (program 1) | "Draai naar het dichtstbijzijnde object" |
| "Follow me" (program 2) | "Volg mij" |
| cheat sheet / command cheat sheet | spiekbriefje / spiekbriefje met commando's |
| build guide / build notes | bouwhandleiding / bouwnotities |
| support forum | supportforum |
| open source | open source (het project is open source; open-sourcesoftware) |
| fork (a repo) | forken |
| workbench | werkbank |
| 3D print / print files | 3D-printen / printbestanden |
| filament, PLA, PETG, 3MF | ongewijzigd |
| slicer / seam | slicer / naad |
| virtual machine (VM) | virtuele machine (VM) |
| tip / warning (in prose) | tip / waarschuwing |
| "Since the video was recorded" (callout title) | "Sinds de video-opname" |
| "Question for Ilia" (draft title) | "Vraag voor Ilia" |
