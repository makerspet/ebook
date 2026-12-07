# German edition: glossary

Read `../i18n/TRANSLATION.md` first. This table is the single source of German terms; use them
consistently. Address the reader as **du** (lowercase), imperatives "Schließe ... an", "Öffne",
"Klicke auf". The author speaks as "ich".

## Book, chapter and appendix titles

Book title: **Autonome Roboter bauen & programmieren**

Use these headings exactly (the `# ` line of each file), and the same wording in the preface table
and in cross-references where a title is quoted.

| File | English heading | German heading |
|---|---|---|
| 00-preface.md | # About This Book | # Über dieses Buch |
| 01-assembly.md | # 1. Assemble the Robot | # 1. Den Roboter zusammenbauen |
| 02-windows-software.md | # 2. Set Up the Software on a Windows PC | # 2. Die Software auf einem Windows-PC einrichten |
| 03-bring-up.md | # 3. Upload the Firmware and Bring Up the Robot | # 3. Die Firmware hochladen und den Roboter in Betrieb nehmen |
| 04-manual-mapping.md | # 4. Map Your Place by Driving the Robot | # 4. Deine Umgebung per Fernsteuerung kartieren |
| 05-self-driving.md | # 5. Let the Robot Explore and Self-Drive | # 5. Den Roboter erkunden und selbst fahren lassen |
| 06-simulation.md | # 6. Practice in Simulation (No Robot Needed) | # 6. In der Simulation üben (ohne Roboter) |
| 07-programming.md | # 7. Program Your Robot | # 7. Deinen Roboter programmieren |
| 08-ubuntu.md | # 8. Using an Ubuntu PC Instead | # 8. Stattdessen einen Ubuntu-PC verwenden |
| 09-appendix-a-ubuntu-vm.md | # Appendix A. Run Ubuntu in a Virtual Machine on Windows | # Anhang A. Ubuntu in einer virtuellen Maschine unter Windows ausführen |
| 10-appendix-b-troubleshooting.md | # Appendix B. Troubleshooting and FAQ | # Anhang B. Fehlerbehebung und FAQ |
| 11-appendix-c-reference.md | # Appendix C. Quick Reference | # Anhang C. Kurzreferenz |
| 12-appendix-d-3d-printing.md | # Appendix D. 3D Print the Robot Parts | # Anhang D. Die Roboterteile im 3D-Druck herstellen |

Cross-references: "Chapter 3" → "Kapitel 3", "Chapters 6 and 7" → "Kapitel 6 und 7",
"Appendix B" → "Anhang B" (with the right case: "in Anhang B", "siehe Anhang D").
Section numbers in Appendix B stay as they are ("B.4").

## Terms

| English | Deutsch |
|---|---|
| Build, Program a Self-Driving Robot (book) | Autonome Roboter bauen & programmieren |
| self-driving robot | autonomer Roboter |
| self-drive / drive itself | selbst fahren / autonom fahren |
| build pack / kit | Bausatz / Kit |
| board (PCB) / driver board | Platine / Treiberplatine |
| dev kit module (ESP32) | Dev-Kit-Modul |
| screw terminal | Schraubklemme |
| base plate / base | Grundplatte |
| board posts / LiDAR posts | Platinen-Abstandshalter / LiDAR-Abstandshalter |
| caster roller / caster mounts | Stützrolle / Stützrollenhalter |
| motor clamp | Motorklemme |
| wheel / tire | Rad / Reifen |
| LiDAR skirt | LiDAR-Ring |
| battery case / AA batteries | Batteriehalter / AA-Batterien |
| battery holder backstop (18650 mod) | Batteriehalter-Anschlag |
| rechargeable battery / 18650 battery holder mod | Akku / Umbau auf 18650-Akkuhalter |
| power switch | Ein/Aus-Schalter |
| countersunk / hex button screws | Senkkopfschrauben / Linsenkopfschrauben mit Innensechskant |
| wire stripper | Abisolierzange |
| screwdriver | Schraubendreher |
| gear motor | Getriebemotor |
| breakout cable (LiDAR) | Adapterkabel |
| firmware / sketch / sketch data | Firmware / Sketch / Sketch-Daten |
| upload (to the ESP32) | hochladen |
| flash (the ESP32) | flashen |
| compile | kompilieren |
| board package (Arduino) | Board-Paket |
| Serial Monitor | Serial Monitor (serieller Monitor) on first use, then Serial Monitor |
| COM port | COM-Port |
| container (Docker) / image | Container / Image (das Image) |
| shell / terminal / pane | Shell / Terminal / Teilfenster |
| teleoperation / teleop | Fernsteuerung (package and command names stay `teleop`) |
| map / mapping / to map | Karte / Kartierung / kartieren |
| frontier exploration | Frontier-Exploration |
| SLAM, Nav2, ROS 2, RViz, Gazebo, LiDAR, PC, Docker Desktop, WSL2 | unchanged (der PC, der LiDAR) |
| WiFi | WLAN in prose; on-screen labels, network names and output stay "WiFi" |
| WiFi network / WiFi settings | WLAN-Netz / WLAN-Einstellungen |
| X server | X-Server |
| goal (Nav2) | Ziel |
| navigation / navigate | Navigation / navigieren |
| obstacle | Hindernis |
| simulation | Simulation |
| troubleshooting | Fehlerbehebung |
| FAQ | FAQ |
| bring-up / bring up the robot | Inbetriebnahme / den Roboter in Betrieb nehmen |
| encoder | Encoder |
| AP mode / hotspot | AP-Modus / Hotspot |
| activity LED | Aktivitäts-LED |
| reset (EN) button | Reset-Taste (EN) |
| BOOT button | BOOT-Taste |
| shut down | herunterfahren / alles beenden |
| launch (a ROS 2 launch file) | starten |
| build notes / build guide (website) | Bauhinweise / Bauanleitung |
| support forum | Support-Forum |
| AI assistant | KI-Assistent |
| virtual machine (VM) | virtuelle Maschine (VM) |
| workbench | Werkbank |
| "Since the video was recorded" (callout title) | "Seit der Videoaufnahme" |
| "Since the video was recorded: X" | "Seit der Videoaufnahme: X" |
| "Question for Ilia" (draft title) | "Frage an Ilia" |
| `Video:` line | `Video (auf Englisch):` |
| `Companion article:` line | `Begleitartikel (auf Englisch):` |

## Conventions

- Keys and on-screen labels stay in English as in the screenshots: **Ctrl+C** (not Strg+C),
  **Tools → Serial Monitor**, **Upload**. A short German gloss in parentheses on first use is fine.
- Numbers: keep decimal points and units exactly as in the English (2.4 GHz, 0.25 m, 8.14V,
  2.0.17), because the same numbers appear in program and terminal output. Prefer phrasings
  like "ein WLAN mit 2.4 GHz" over hyphenated number compounds.
- Compound nouns with product names take hyphens: ESP32-Modul, LiDAR-Scan, Docker-Image,
  ROS-2-PC, Arduino-IDE (die Arduino IDE in running text is also fine; pick "die Arduino IDE").
