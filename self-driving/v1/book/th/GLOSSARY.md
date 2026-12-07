# Thai edition: glossary

Read `../i18n/TRANSLATION.md` first, then this file. It is the single source of Thai terms for the
book; use these terms and titles exactly. If you need a recurring term that isn't here, choose one
and report it to the lead.

## Voice and typography

- Neutral-polite written Thai, like a good Thai maker blog or a technical book. No ครับ/ค่ะ/นะ.
  Steps are short imperatives: "เสียบสาย USB", "เปิด Arduino IDE", "คลิก **Upload**". Use "คุณ"
  only where the sentence needs a subject; drop it when the meaning is clear.
- The author speaks in his first person: **ผม** (Ilia is male).
- Put a space between Thai text and Latin words, numbers and inline code: "บน PC ที่ใช้ Windows",
  "ใช้เวลาประมาณ 1 ชั่วโมง", "รันคำสั่ง `ros2 launch ...`". No space inside a run of Thai words;
  a space ends a sentence or separates clauses, as in normal Thai.
- **Don't hard-wrap Thai text.** A line break inside a paragraph renders as a space, and in Thai a
  space reads as a clause break. Write each paragraph, list item and callout body on one line
  (callout bodies: one line, indented 4 spaces). Code blocks, tables and markup keep the English
  line structure.
- Keep units, numbers and decimal points as in the English: 120 mm, 2.4 GHz, 0.25 m, 2.0.17,
  8–10 mm. Write "3 มิติ" for 3D in running text ("การจำลอง 3 มิติ", "เครื่องพิมพ์ 3 มิติ"),
  but keep "3D" in names (Fusion 360 model, file names).
- Latin script stays for product, software and protocol names: LiDAR, ESP32, ROS 2, SLAM, Nav2,
  RViz, Gazebo, Docker, WSL2, WiFi, PC, USB, LED, Arduino IDE, Python, C++, Ubuntu, Windows.
- On-screen labels stay in English, in bold: **Tools → Serial Monitor**, **Upload**. Add a short
  Thai gloss in parentheses the first time it helps: **Boards Manager** (ตัวจัดการบอร์ด).
- Thai uses the Gregorian year here, written "ค.ศ. 2026" where a date stands alone.

## Recurring lines and callout titles

| English | ไทย |
|---|---|
| Build, Program a Self-Driving Robot (book) | สร้างและเขียนโปรแกรมหุ่นยนต์อัตโนมัติ (cover/title; shortened to fit the cover) |
| `Video: [title](url)` | `วิดีโอ (ภาษาอังกฤษ): [title](url)` |
| `Companion article: [title](url)` | `บทความประกอบ (ภาษาอังกฤษ): [title](url)` |
| "Since the video was recorded" (callout title) | "หลังจากบันทึกวิดีโอ" |
| "Since the video was recorded: antivirus" | "หลังจากบันทึกวิดีโอ: โปรแกรมแอนติไวรัส" (same pattern for the other suffixed titles) |
| "Question for Ilia" (draft title) | "คำถามถึง Ilia" |
| Chapter 3 / Chapters 6 and 7 | บทที่ 3 / บทที่ 6 และ 7 |
| Appendix B | ภาคผนวก B |
| see Chapter 8 | ดูบทที่ 8 |
| Happy building! | ขอให้สนุกกับการสร้างหุ่นยนต์! |

## Chapter and appendix titles

Use these exactly as headings, in cross-references and in the preface table.

| File | Heading |
|---|---|
| 00-preface.md | `# เกี่ยวกับหนังสือเล่มนี้` |
| 01-assembly.md | `# 1. ประกอบหุ่นยนต์` |
| 02-windows-software.md | `# 2. ติดตั้งซอฟต์แวร์บน PC ที่ใช้ Windows` |
| 03-bring-up.md | `# 3. อัปโหลดเฟิร์มแวร์และเริ่มใช้งานหุ่นยนต์` |
| 04-manual-mapping.md | `# 4. ขับหุ่นยนต์เพื่อทำแผนที่พื้นที่ของคุณ` |
| 05-self-driving.md | `# 5. ให้หุ่นยนต์สำรวจและขับเคลื่อนเอง` |
| 06-simulation.md | `# 6. ฝึกกับระบบจำลอง (ไม่ต้องมีหุ่นยนต์)` (the preface table, like the English, drops the parenthesis: "6. ฝึกกับระบบจำลอง") |
| 07-programming.md | `# 7. เขียนโปรแกรมหุ่นยนต์ของคุณ` |
| 08-ubuntu.md | `# 8. ใช้ PC ที่ติดตั้ง Ubuntu แทน` |
| 09-appendix-a-ubuntu-vm.md | `# ภาคผนวก A. รัน Ubuntu ในเครื่องเสมือนบน Windows` |
| 10-appendix-b-troubleshooting.md | `# ภาคผนวก B. การแก้ปัญหาและคำถามที่พบบ่อย` |
| 11-appendix-c-reference.md | `# ภาคผนวก C. ข้อมูลอ้างอิงฉบับย่อ` |
| 12-appendix-d-3d-printing.md | `# ภาคผนวก D. พิมพ์ชิ้นส่วนหุ่นยนต์ด้วยเครื่องพิมพ์ 3 มิติ` |

## Terms from the Spanish glossary

| English | ไทย |
|---|---|
| self-driving robot | หุ่นยนต์ขับเคลื่อนอัตโนมัติ (short: หุ่นยนต์) |
| build pack / kit | ชุดคิท / คิท (the product name *Arduino/ROS2 Self-Driving Robot 120mm Build Pack* stays in English) |
| board (PCB) / driver board | บอร์ด / บอร์ดไดรเวอร์ (BDC-30P driver board = บอร์ดไดรเวอร์ BDC-30P) |
| dev kit module (ESP32) | โมดูลบอร์ดพัฒนา (dev kit) |
| screw terminal | เทอร์มินอลขันสกรู |
| base plate / base | แผ่นฐาน / ฐาน |
| board posts / LiDAR posts | เสารองบอร์ด / เสารอง LiDAR |
| caster roller / caster mounts | ลูกกลิ้งประคอง / ตัวยึดลูกกลิ้งประคอง |
| roller's metal shaft | แกนโลหะของลูกกลิ้ง |
| motor clamp | แคลมป์ยึดมอเตอร์ |
| wheel / tire | ล้อ / ยางล้อ |
| LiDAR skirt / wider LiDAR skirt | วงแหวนรอง LiDAR / วงแหวนรอง LiDAR แบบกว้าง |
| battery case / AA batteries | รางถ่าน / ถ่าน AA (AA alkaline = ถ่านอัลคาไลน์ AA) |
| battery holder (18650) / backstop | รางถ่าน 18650 / แผ่นกั้นท้ายรางถ่าน |
| power switch | สวิตช์เปิดปิด |
| countersunk / hex button screws | สกรูหัวเตเปอร์ / สกรูหัวกระดุมหกเหลี่ยม |
| wire stripper | คีมปอกสายไฟ |
| firmware / sketch / sketch data | เฟิร์มแวร์ / sketch / ข้อมูล sketch (sketch data) |
| upload (to the ESP32) | อัปโหลด |
| flash (the ESP32) | แฟลช |
| Serial Monitor | Serial Monitor |
| COM port | พอร์ต COM |
| container (Docker) / image | คอนเทนเนอร์ / อิมเมจ (Docker image = อิมเมจ Docker) |
| shell / terminal / pane | เชลล์ / เทอร์มินัล / หน้าต่างย่อย (pane) |
| teleoperation / teleop | การบังคับระยะไกล (teleop) |
| map / mapping | แผนที่ / การทำแผนที่ (verb: ทำแผนที่) |
| SLAM, Nav2, ROS 2, RViz, Gazebo, LiDAR, WiFi, PC | unchanged |
| goal (Nav2) | เป้าหมาย |
| simulation / simulator / simulated robot | การจำลอง / ระบบจำลอง / หุ่นยนต์จำลอง |
| troubleshooting | การแก้ปัญหา |
| bring-up | การเริ่มใช้งาน (bring-up) |
| encoder | เอนโค้ดเดอร์ |
| AP mode / hotspot | โหมด AP / ฮอตสปอต |

## Other recurring terms

| English | ไทย |
|---|---|
| robot | หุ่นยนต์ |
| N20 gear motor (with encoders) | มอเตอร์เกียร์ N20 (พร้อมเอนโค้ดเดอร์) |
| motor cable / breakout cable | สายมอเตอร์ / สายแยกขา (breakout) |
| microcontroller | ไมโครคอนโทรลเลอร์ |
| ESP32 board package | แพ็กเกจบอร์ด ESP32 |
| reset (EN) button / BOOT button | ปุ่มรีเซ็ต (EN) / ปุ่ม BOOT |
| activity LED / solid on / blink | LED แสดงสถานะ / ติดค้าง / กะพริบ |
| navigation / navigate | การนำทาง / นำทาง |
| exploration / frontier exploration | การสำรวจ / การสำรวจแบบ frontier |
| obstacle | สิ่งกีดขวาง |
| LiDAR scan | ข้อมูลสแกนของ LiDAR |
| save the map / saved map | บันทึกแผนที่ / แผนที่ที่บันทึกไว้ |
| launch (ROS 2 launch file) | เปิด / รัน |
| node / topic / parameter | โหนด / topic / พารามิเตอร์ |
| virtual machine | เครื่องเสมือน (VM) |
| X server | X server |
| AI assistant | ผู้ช่วย AI |
| open source | โอเพนซอร์ส |
| support forum | ฟอรัมช่วยเหลือ |
| build guide / build notes | คู่มือการประกอบ / บันทึกการประกอบ |
| FAQ | คำถามที่พบบ่อย |
| print files / 3D printer | ไฟล์สำหรับพิมพ์ / เครื่องพิมพ์ 3 มิติ |
| filament / slicer / seam | ฟิลาเมนต์ / slicer / รอยต่อ (seam) |
| rechargeable cells | เซลล์แบตเตอรี่แบบชาร์จได้ |
| battery voltage | แรงดันแบตเตอรี่ |
| USB data cable | สาย USB ที่รับส่งข้อมูลได้ |
| download / install / compile | ดาวน์โหลด / ติดตั้ง / คอมไพล์ |
| shut down | ปิดระบบ |
| tip / note / warning (titled callouts) | translate the quoted title only; untitled `!!! tip` etc. stay as they are |
| Contents | สารบัญ |
| Edition | ฉบับ |
