# Vietnamese edition: glossary

Read `../i18n/TRANSLATION.md` first. This file is the single source of terms for `vi/`.

## Language and voice

- Standard Vietnamese, addressing the reader as **bạn**. Steps are short imperatives without
  "hãy" padding: "Cắm cáp…", "Mở…", "Nhấp **Upload**". Use "hãy" only where a bare verb sounds
  abrupt. The author speaks in the first person as **tôi**.
- Concise and natural, as a Vietnamese maker or lecturer would write it. Not word-for-word.
- Keep the English loanwords Vietnamese Arduino/ROS makers use every day: firmware, sketch,
  encoder, LiDAR, container, image, terminal, shell, node, topic, package, slicer, fork, commit.
  Don't invent Vietnamese calques for them.
- Unicode NFC (precomposed letters), modern tone placement: hòa, khỏe, thủy (not hoà, khoẻ, thuỷ).
- Punctuation as in English: no space before `:` `;` `!` `?`. Quote prose with “ ”; quoted English
  on-screen text keeps its English words: phần “Download Files for 3D Printing”.
- Units, numbers and decimal points stay as in the English (0.25 m, 2.4 GHz, 2.0.17), with a space
  before the unit. "6 AA batteries" → 6 pin AA.
- Headings in sentence case (capitalize only the first word and proper nouns).
- On-screen labels stay English and bold: **Tools → Serial Monitor**, **Upload**. Add a short gloss
  in parentheses the first time it helps: **Boards Manager** (trình quản lý board).
- Callouts without a title (`!!! tip`, `!!! note`, `!!! warning`) stay untitled; the build prints
  Mẹo / Lưu ý / Cảnh báo (see `edition.txt`).

## Recurring lines

| English | Tiếng Việt |
|---|---|
| `Video: [title](url)` | `Video (tiếng Anh): [title](url)` |
| `Companion article: [title](url)` | `Bài viết đi kèm (tiếng Anh): [title](url)` |
| `!!! update "Since the video was recorded"` | `!!! update "Cập nhật sau khi quay video"` |
| `!!! update "Since the video was recorded: X"` | `!!! update "Cập nhật sau khi quay video: X"` |
| `!!! draft "Question for Ilia"` | `!!! draft "Câu hỏi cho Ilia"` |
| Chapter 3 / Chapters 6 and 7 / Chapters 1 → 2 → 3 | chương 3 / chương 6 và 7 / chương 1 → 2 → 3 (capital C at the start of a sentence or bold lead-in) |
| Appendix B / section B.6 | phụ lục B / mục B.6 (capital P at the start of a sentence) |
| Happy building! | Chúc bạn lắp ráp vui vẻ! |

## Chapter and appendix titles

Use these exactly as the `# ` heading of each file and in every cross-reference.

| File | English | Tiếng Việt |
|---|---|---|
| 00-preface.md | About This Book | `# Về cuốn sách này` |
| 01-assembly.md | 1. Assemble the Robot | `# 1. Lắp ráp robot` |
| 02-windows-software.md | 2. Set Up the Software on a Windows PC | `# 2. Cài đặt phần mềm trên máy tính Windows` |
| 03-bring-up.md | 3. Upload the Firmware and Bring Up the Robot | `# 3. Nạp firmware và chạy thử robot` |
| 04-manual-mapping.md | 4. Map Your Place by Driving the Robot | `# 4. Lái robot để lập bản đồ nơi ở của bạn` |
| 05-self-driving.md | 5. Let the Robot Explore and Self-Drive | `# 5. Để robot tự khám phá và tự hành` |
| 06-simulation.md | 6. Practice in Simulation (No Robot Needed) | `# 6. Thực hành trên mô phỏng (không cần robot)` |
| 07-programming.md | 7. Program Your Robot | `# 7. Lập trình robot của bạn` |
| 08-ubuntu.md | 8. Using an Ubuntu PC Instead | `# 8. Chuyển sang dùng máy tính Ubuntu` |
| 09-appendix-a-ubuntu-vm.md | Appendix A. Run Ubuntu in a Virtual Machine on Windows | `# Phụ lục A. Chạy Ubuntu trong máy ảo trên Windows` |
| 10-appendix-b-troubleshooting.md | Appendix B. Troubleshooting and FAQ | `# Phụ lục B. Khắc phục sự cố và câu hỏi thường gặp` |
| 11-appendix-c-reference.md | Appendix C. Quick Reference | `# Phụ lục C. Tra cứu nhanh` |
| 12-appendix-d-3d-printing.md | Appendix D. 3D Print the Robot Parts | `# Phụ lục D. In 3D các chi tiết của robot` |

The preface table, like the English, shortens chapter 6 to "6. Thực hành trên mô phỏng".

## Terms (the Spanish glossary list)

| English | Tiếng Việt |
|---|---|
| Build, Program a Self-Driving Robot (book) | Lắp ráp và lập trình robot tự hành |
| self-driving robot | robot tự hành |
| build pack / kit | bộ kit lắp ráp / bộ kit |
| board (PCB) / driver board | bo mạch (mạch) / bo mạch điều khiển |
| dev kit module (ESP32) | kit phát triển ESP32 (module); "30-pin dev kit module" → kit phát triển 30 chân |
| screw terminal | terminal vít (cầu đấu dây bắt vít) |
| base plate / base | đế robot / đế |
| board posts / LiDAR posts | cột đỡ bo mạch / cột đỡ LiDAR |
| caster roller / caster mounts | con lăn / giá đỡ con lăn |
| motor clamp | kẹp động cơ |
| wheel / tire | bánh xe / lốp |
| LiDAR skirt | vành bao LiDAR |
| battery case / AA batteries | hộp pin / pin AA |
| power switch | công tắc nguồn |
| countersunk / hex button screws | vít đầu bằng (đầu côn) / vít lục giác đầu tròn |
| wire stripper | kìm tuốt dây |
| firmware / sketch / sketch data | firmware / sketch / dữ liệu sketch |
| upload (to the ESP32) | nạp (nạp sketch, nạp firmware) |
| Serial Monitor | Serial Monitor (cửa sổ theo dõi cổng serial) |
| COM port | cổng COM |
| container (Docker) / image | container / image |
| shell / terminal / pane | shell / terminal / khung (pane) |
| teleoperation / teleop | điều khiển từ xa / teleop |
| map / mapping / to map | bản đồ / lập bản đồ / lập bản đồ |
| SLAM, Nav2, ROS 2, RViz, Gazebo, LiDAR, WiFi | unchanged |
| PC | máy tính ("Windows PC" → máy tính Windows; "the ROS 2 PC" → máy tính chạy ROS 2) |
| goal (Nav2) | điểm đích |
| simulation | mô phỏng |
| troubleshooting | khắc phục sự cố |
| bring-up / bring up | chạy thử / chạy thử robot (first power-up and checks) |
| encoder | encoder |
| AP mode / hotspot | chế độ AP / điểm phát WiFi (hotspot) |
| "Since the video was recorded" (callout title) | "Cập nhật sau khi quay video" |
| "Question for Ilia" (draft title) | "Câu hỏi cho Ilia" |

## Other recurring terms

| English | Tiếng Việt |
|---|---|
| video course | khóa học video |
| builder (someone who built the kit) | người lắp ráp (bạn đọc đã lắp kit) |
| build guide / build notes | hướng dẫn lắp ráp / ghi chú lắp ráp |
| support forum | diễn đàn hỗ trợ |
| microcontroller | vi điều khiển |
| gear motor (N20) / gearbox | động cơ giảm tốc (N20) / hộp số |
| shaft / flat (on the shaft) / hub | trục / mặt vát / moay-ơ |
| motor cable / breakout cable | cáp động cơ / cáp chuyển đổi |
| connector / plug / connector housing | đầu nối / đầu cắm / vỏ nhựa của đầu nối |
| header (pin header) / header pin | header / chân header |
| jumper | jumper |
| 18650 cells / battery holder / backstop | cell 18650 / giá pin / tấm chặn pin |
| rechargeable cells | pin sạc |
| screwdriver / hex key / hex bit | tua vít / khóa lục giác / mũi vít lục giác |
| flash (the ESP32) | nạp (flash) |
| compile | biên dịch |
| board package (Arduino, "esp32 by Espressif") | gói board ESP32 |
| library (Arduino) | thư viện |
| serial port | cổng serial |
| reset (EN) button / BOOT button | nút reset (EN) / nút BOOT |
| activity LED / solid on / blink | LED trạng thái / sáng liên tục / nhấp nháy |
| WiFi credentials | thông tin đăng nhập WiFi (tên mạng và mật khẩu) |
| client isolation | cách ly client (client isolation) |
| frontier / frontier exploration | vùng biên (frontier) / khám phá vùng biên |
| navigation / navigate | điều hướng / điều hướng (tự di chuyển) |
| localization / pose / odometry | định vị / tư thế (pose) / odometry |
| costmap / path planning / obstacle | costmap / lập kế hoạch đường đi / vật cản |
| inflation radius | bán kính inflation (khoảng cách robot giữ với vật cản) |
| node / topic / service / message | node / topic / service / message |
| package (ROS 2) / launch file / parameter | package / file launch / tham số |
| simulated robot | robot mô phỏng |
| X server | X server |
| virtual machine (VM) | máy ảo (VM) |
| commit a container (docker container commit) | commit container (lưu container thành image) |
| command cheat sheet | bảng tra cứu lệnh |
| quick reference | tra cứu nhanh |
| AI assistant / AI coding assistant | trợ lý AI / trợ lý lập trình AI |
| program names "Face the closest object" / "Follow me" | “Quay về phía vật gần nhất” / “Đi theo tôi” |
| slicer / seam / Seam Position | slicer / đường nối (seam) / **Seam Position** stays English |
| filament, PLA, PETG, 3MF | unchanged (sợi nhựa where "filament" is a common noun) |
| 3D printer / print files | máy in 3D / file in |
| open source | mã nguồn mở |
| fork (a repo) | fork |
| workbench | bàn làm việc |
| tip / note / warning (in prose) | mẹo / lưu ý / cảnh báo |
