# 繁體中文（台灣）版術語表 (Traditional Chinese, Taiwan glossary)

Every translator of the `zh-hant` edition reads this first, together with `book/i18n/TRANSLATION.md`.
Translate from the English, not from the Simplified `zh` edition: use Taiwan vocabulary and phrasing,
not a character conversion. Address the reader as 你. Concise, natural Chinese that a Taiwanese
teacher or maker would write.

## Voice

- Short, plain sentences, like the English. Imperative steps stay short: 「接上 USB 傳輸線。」
- Taiwan words, never Mainland ones: 程式（not 程序）、軟體、硬體、檔案、資料夾、網路、預設、介面、
  設定、執行（run）、指令（command）、視窗、螢幕、滑鼠、影片（not 視頻）、支援、品質、資訊、資料、
  記憶體、伺服器、驅動程式、連接埠、序列埠、訊號、列印、下載、帳號、除錯、函式、變數、物件、
  馬達（not 電機）、螺絲起子、傳輸線、外掛、重新啟動、按一下 / 點選（click）。
- The book speaks in Ilia's first person: 我.

## Typography

- Full-width punctuation in Chinese prose: ，。、：；？！（）. Quotes are 「」, nested 『』. Keep
  ASCII inside commands, code, paths, URLs, inline `code`, and on-screen English labels.
- Put a half-width space between Chinese and Latin letters/numbers: 安裝 Arduino IDE、2.4 GHz、
  第 3 章、ESP32 開發板. No space next to full-width punctuation.
- Units and numbers stay as in the English (0.25 m, 120 mm, 2.0.17). "6 AA batteries" →
  6 顆 3 號電池 (in Taiwan AA is 3 號).
- Quoted English text (a web page section name, a menu) keeps the English inside 「」:
  「Download Files for 3D Printing」區塊.
- On-screen labels stay in English and in bold: **Tools → Serial Monitor**, **Upload**. Add a short
  gloss in （） the first time it helps, using the Taiwan Arduino IDE wording:
  **Boards Manager**（開發板管理員）, **Serial Monitor**（序列埠監控視窗）.
- Bold lead-ins keep the Chinese full stop or colon inside and need no space after:
  **機器人零件。**套件裡…, **Windows 電腦：**第 1 章…; no spaces around bold Chinese words either.
- **Do not hard-wrap Chinese prose.** Write each paragraph, list item, table cell and callout body as
  ONE line (a callout body: one line indented 4 spaces). A line break between two Chinese characters
  prints as a stray space. Code blocks, tables and markup lines stay exactly as in the English.
- Callouts without a title (`!!! tip`, `!!! note`, `!!! warning`) stay untitled, as in the English;
  the build prints 提示 / 注意 / 警告 (see `edition.txt`).

## Book, chapter and appendix titles

Book title: 「動手打造、寫程式：自主導航機器人」 (cover: 動手打造、寫程式 / 自主導航機器人).

Use these exact titles in headings, the preface table and cross references.

| File | English | 繁中 heading |
|---|---|---|
| 00-preface.md | About This Book | `# 關於本書` |
| 01-assembly.md | 1. Assemble the Robot | `# 1. 組裝機器人` |
| 02-windows-software.md | 2. Set Up the Software on a Windows PC | `# 2. 在 Windows 電腦上安裝軟體` |
| 03-bring-up.md | 3. Upload the Firmware and Bring Up the Robot | `# 3. 上傳韌體，完成機器人上電測試` |
| 04-manual-mapping.md | 4. Map Your Place by Driving the Robot | `# 4. 遙控機器人，建立你家的地圖` |
| 05-self-driving.md | 5. Let the Robot Explore and Self-Drive | `# 5. 讓機器人自主探索與導航` |
| 06-simulation.md | 6. Practice in Simulation (No Robot Needed) | `# 6. 在模擬環境中練習（不需要機器人）` |
| 07-programming.md | 7. Program Your Robot | `# 7. 為機器人寫程式` |
| 08-ubuntu.md | 8. Using an Ubuntu PC Instead | `# 8. 改用 Ubuntu 電腦` |
| 09-appendix-a-ubuntu-vm.md | Appendix A. Run Ubuntu in a Virtual Machine on Windows | `# 附錄 A. 在 Windows 的虛擬機器中執行 Ubuntu` |
| 10-appendix-b-troubleshooting.md | Appendix B. Troubleshooting and FAQ | `# 附錄 B. 疑難排解與常見問題` |
| 11-appendix-c-reference.md | Appendix C. Quick Reference | `# 附錄 C. 快速參考` |
| 12-appendix-d-3d-printing.md | Appendix D. 3D Print the Robot Parts | `# 附錄 D. 3D 列印機器人零件` |

The preface table uses the short form "6. Practice in Simulation" → `6. 在模擬環境中練習`; all
other rows use the full titles above. Its appendix rows are just 附錄 A … 附錄 D.

Cross references: "Chapter 3" → 第 3 章; "Chapters 6 and 7" → 第 6 章和第 7 章;
"Chapters 1 → 2 → 3" → 第 1 → 2 → 3 章; "Appendix B" → 附錄 B; "this chapter" → 本章.

## Fixed lines and callout titles

| English | 繁中 |
|---|---|
| `Video: [title](url)` | `影片（英文）：[title](url)` (YouTube title stays in English) |
| `Companion article: [title](url)` | `搭配文章（英文）：[title](url)` |
| `!!! update "Since the video was recorded"` | `!!! update "影片錄製後的更新"` |
| `!!! update "Since the video was recorded: X"` | `!!! update "影片錄製後的更新：X"` |
| `!!! draft "Question for Ilia"` | `!!! draft "給 Ilia 的問題"` |
| tip / note / warning (untitled callouts) | 提示 / 注意 / 警告 |

## Terms (every row of the Spanish glossary)

| English | 繁中 |
|---|---|
| Build, Program a Self-Driving Robot (book) | 《動手打造、寫程式：自主導航機器人》 |
| self-driving robot | 自主導航機器人 |
| build pack / kit | 組裝套件 / 套件 |
| board (PCB) / driver board | 電路板（板子）/ 驅動板 |
| dev kit module (ESP32) | 開發板（ESP32 開發板；"30-pin dev kit module" → 30 針開發板） |
| screw terminal | 螺絲端子台 |
| base plate / base | 底板 |
| board posts / LiDAR posts | 電路板支柱 / 光達支柱 |
| caster roller / caster mounts | 萬向滾輪（later: 滾輪）/ 滾輪支架 |
| motor clamp | 馬達壓板 |
| wheel / tire | 車輪 / 輪胎 |
| LiDAR skirt | 光達圍圈 |
| battery case / AA batteries | 電池盒 / 3 號電池（first mention: 3 號（AA）電池） |
| power switch | 電源開關 |
| countersunk / hex button screws | 平頭螺絲 / 內六角圓頭螺絲 |
| wire stripper | 剝線鉗 |
| firmware / sketch / sketch data | 韌體 / sketch（Arduino 程式）/ sketch 資料 |
| upload (to the ESP32) | 上傳; "flash" → 燒錄 |
| Serial Monitor | Serial Monitor（序列埠監控視窗） |
| COM port | COM 埠 |
| container (Docker) / image | 容器 / 映像檔 |
| shell / terminal / pane | shell / 終端機 / 窗格 |
| teleoperation / teleop | 遙控（鍵盤遙控） |
| map / mapping | 地圖 / 建圖 |
| SLAM, Nav2, ROS 2, RViz, Gazebo, WiFi | unchanged |
| LiDAR | 光達 in prose and part names (光達支柱、光達圍圈); product names keep "LiDAR" only as part of the name, add 光達 (LDROBOT LD14P LiDAR → LDROBOT LD14P 光達); first mention in a chapter may be 光達（LiDAR） |
| PC | 電腦 ("the ROS 2 PC" → 執行 ROS 2 的電腦; "Windows PC" → Windows 電腦) |
| goal (Nav2) | 目標點 |
| simulation | 模擬 (simulated robot → 模擬機器人; simulator → 模擬器) |
| troubleshooting | 疑難排解 |
| bring-up | 上電測試 |
| encoder | 編碼器 |
| AP mode / hotspot | AP 模式 / 熱點（手機的行動熱點） |
| "Since the video was recorded" (callout title) | 「影片錄製後的更新」 |
| "Question for Ilia" (draft title) | 「給 Ilia 的問題」 |

## Other recurring terms

| English | 繁中 |
|---|---|
| video course | 影片課程 |
| build guide / build notes | 組裝指南 / 組裝說明 |
| builder (someone who built the kit) | 玩家 |
| support forum | 支援論壇 |
| gear motor (N20) | 減速馬達（N20 減速馬達） |
| gearbox | 齒輪箱 |
| motor cable / breakout cable | 馬達線 / 轉接線 |
| connector / plug | 接頭 / 插頭 |
| header (pin header on a board) | 排針（the `LIDAR` header → `LIDAR` 排針） |
| header (C/C++ header file) | 標頭檔 |
| jumper | 跳線帽 |
| solder / soldering | 焊接 / 焊點 |
| hex key / hex bit | 六角扳手 / 六角起子頭 |
| screwdriver | 螺絲起子 |
| USB data cable | USB 傳輸線（"charge-only cable" → 只能充電的線） |
| microcontroller | 微控制器 |
| board package (Arduino, "esp32 by Espressif") | 開發板套件 |
| Boards Manager / Library Manager | **Boards Manager**（開發板管理員）/ **Library Manager**（程式庫管理員） |
| library (Arduino) | 程式庫 |
| baud rate | 鮑率 |
| reset (EN) button / BOOT button | 重置（EN）鍵 / BOOT 鍵 |
| LED solid on / blink | 恆亮 / 閃爍 |
| frontier exploration | 邊界探索 |
| localization / pose / odometry | 定位 / 位姿 / 里程計 |
| costmap / path planning / obstacle | 代價地圖 / 路徑規劃 / 障礙物 |
| inflation radius | 膨脹半徑（parameter name `inflation_radius` unchanged） |
| node / topic / service / message | 節點 / 主題（topic）/ 服務 / 訊息 |
| package (ROS 2) | 套件 |
| launch file | launch 檔 |
| parameter | 參數 |
| command | 指令 |
| run (a program, a command) | 執行 |
| install / installer | 安裝 / 安裝程式 |
| default | 預設 |
| folder / file | 資料夾 / 檔案 |
| X server | X 伺服器 |
| virtual machine | 虛擬機器 |
| commit a container (`docker container commit`) | 把容器的變更存成映像檔（commit 容器） |
| client isolation (WiFi) | 用戶端隔離 |
| router | 路由器 |
| firewall / antivirus | 防火牆 / 防毒軟體 |
| command cheat sheet | 指令速查表 |
| AI assistant | AI 助理 |
| AI coding assistant | AI 程式設計助理 |
| "Face the closest object" (program) | 「面向最近的物體」 |
| "Follow me" (program) | 「跟著我走」 |
| slicer / seam / filament | 切片軟體 / 接縫 / 線材 |
| 18650 battery holder / backstop | 18650 電池座 / 擋塊 |
| rechargeable cells | 充電電池 |
| open source | 開源 |
| fork (verb, GitHub) | fork |
| workbench | 工作桌 |
| Happy building! | 祝你製作愉快！ |
