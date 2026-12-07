# Turkish edition: glossary

Single source of terms for `book/tr/`. Read `book/i18n/TRANSLATION.md` first, then this file.

## Voice and conventions

- Address the reader with the polite plural imperative: "Takın", "Açın", "Tıklayın", "Bağlayın".
  The author speaks in the first person singular ("ben": "videoları kaydettim").
- Sentence case for headings (only the first word and proper names capitalised), as in the table
  below.
- Apostrophe before suffixes on names, numbers, letters and code: `ESP32'yi`, `PC'nize`,
  `Bölüm 3'te`, `Ek B'ye`, `Docker'ı`, `` `ros2` ile başlayan ``. Follow how the word is read aloud:
  `Ek A'da`, `Ek B'de`, `Ek C'de`, `Ek D'de`; `Bölüm 1'de`, `2'de`, `3'te`, `4'te`, `5'te`, `6'da`,
  `7'de`, `8'de`.
- Numbers, units and decimal points stay as in the English (0.25 m, 2.0.17, 2.4 GHz). Do not switch
  to decimal commas: the same numbers appear in commands and on screen.
- Cross references: "Chapter 3" → **Bölüm 3** ("Bölüm 3'te", "Bölüm 6 ve 7'ye"); "Appendix B" →
  **Ek B** ("Ek B'ye bakın").
- `Video: [title](url)` → `Video (İngilizce): [title](url)`. "Companion article:" →
  `İlgili makale (İngilizce):`.
- On-screen labels stay in English and bold; add a short Turkish gloss in parentheses the first
  time it helps: **Boards Manager** (kart yöneticisi).

## Book, chapter and appendix titles

| English | Türkçe |
|---|---|
| Build, Program a Self-Driving Robot (book title) | Otonom Bir Robot Yapın, Programlayın |
| About This Book | `# Bu kitap hakkında` |
| 1. Assemble the Robot | `# 1. Robotu monte edin` |
| 2. Set Up the Software on a Windows PC | `# 2. Windows PC'ye yazılımı kurun` |
| 3. Upload the Firmware and Bring Up the Robot | `# 3. Firmware'i yükleyin ve robotu ilk kez çalıştırın` |
| 4. Map Your Place by Driving the Robot | `# 4. Robotu sürerek evinizin haritasını çıkarın` |
| 5. Let the Robot Explore and Self-Drive | `# 5. Robot kendi başına keşfetsin ve gitsin` |
| 6. Practice in Simulation (No Robot Needed) | `# 6. Simülasyonda pratik yapın (robot gerekmez)` |
| 7. Program Your Robot | `# 7. Robotunuzu programlayın` |
| 8. Using an Ubuntu PC Instead | `# 8. Windows yerine Ubuntu PC kullanın` |
| Appendix A. Run Ubuntu in a Virtual Machine on Windows | `# Ek A. Ubuntu'yu Windows'ta sanal makinede çalıştırın` |
| Appendix B. Troubleshooting and FAQ | `# Ek B. Sorun giderme ve SSS` |
| Appendix C. Quick Reference | `# Ek C. Hızlı başvuru` |
| Appendix D. 3D Print the Robot Parts | `# Ek D. Robot parçalarını 3D yazıcıda basın` |

The preface's chapter table uses these titles without the `#`; Chapter 6 there is shortened, as
in the English, to "6. Simülasyonda pratik yapın".

## Terms (use consistently)

| English | Türkçe |
|---|---|
| self-driving robot | otonom robot |
| build pack / kit | montaj kiti / kit |
| board (PCB) / driver board | kart / sürücü kartı |
| dev kit module (ESP32) | geliştirme kartı modülü (short: geliştirme kartı) |
| screw terminal | vidalı klemens |
| base plate / base | taban plakası / taban |
| board posts / LiDAR posts | kart direkleri / LiDAR direkleri |
| caster roller / caster mounts | denge makarası / makara tutucuları |
| motor clamp | motor kelepçesi |
| wheel / tire | tekerlek / lastik |
| LiDAR skirt | LiDAR halkası |
| battery case / AA batteries | pil kutusu / AA pil |
| battery holder backstop (2S, 18650 mod) | pil tutucu dayanağı |
| power switch | açma/kapama anahtarı |
| countersunk / hex button screws | havşa başlı vidalar / alyan bombe başlı vidalar |
| wire stripper | kablo sıyırıcı |
| screwdriver | tornavida |
| N20 gear motor | N20 redüktörlü motor |
| firmware / sketch / sketch data | firmware / sketch / sketch verileri |
| upload (to the ESP32) | yüklemek ("firmware'i ESP32'ye yükleyin") |
| flash (the ESP32) | ESP32'ye yazmak / programlamak |
| Serial Monitor | Serial Monitor (seri monitör) |
| COM port | COM portu |
| container (Docker) / image | konteyner / imaj |
| shell / terminal / pane | terminal / terminal / panel |
| window (PowerShell, terminal) | pencere |
| teleoperation / teleop | teleoperasyon (klavyeyle sürüş) |
| drive (the robot) | sürmek |
| map / mapping | harita / haritalama, "haritasını çıkarmak" |
| frontier exploration | sınır (frontier) keşfi |
| navigation / navigate | navigasyon / gitmek, navigasyon yapmak |
| goal (Nav2) | hedef |
| obstacle | engel |
| simulation / simulator | simülasyon / simülatör |
| troubleshooting / FAQ | sorun giderme / SSS (sıkça sorulan sorular) |
| bring-up | ilk çalıştırma |
| encoder | enkoder |
| AP mode / hotspot | AP modu / erişim noktası |
| activity LED | etkinlik LED'i |
| reset (EN) button / BOOT button | reset (EN) düğmesi / BOOT düğmesi |
| X server | X sunucusu |
| launch file / node / topic / parameter | launch dosyası / node / topic / parametre |
| odometry | odometri |
| AI assistant | yapay zekâ asistanı |
| robot software | robot yazılımı |
| physical robot / simulated robot | fiziksel robot / simüle robot |
| build notes / build guide | montaj notları / montaj kılavuzu |
| support forum | destek forumu |
| edition (of this book) | baskı |
| 3D printer / print (verb) | 3D yazıcı / basmak (3D yazıcıda basmak) |
| filament / slicer / seam | filament / slicer / dikiş (seam) |
| rechargeable cells | şarj edilebilir piller |
| SLAM, Nav2, ROS 2, RViz, Gazebo, LiDAR, WiFi, PC, LED, Docker, WSL2 | unchanged |
| "Since the video was recorded" (callout title) | "Video çekildiğinden beri" |
| "Question for Ilia" (draft title) | "Ilia'ya soru" |
