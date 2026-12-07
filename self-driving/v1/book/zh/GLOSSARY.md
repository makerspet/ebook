# 简体中文版术语表 (Simplified Chinese glossary)

Every translator of the `zh` edition reads this first, together with `book/i18n/TRANSLATION.md`.
Address the reader as 你. Concise, natural Chinese a maker in China would write.

## Style rules

- Full-width punctuation in Chinese prose: ，。：；？！（）“” 、. Keep ASCII inside commands, code,
  paths, URLs, inline `code`, and on-screen English labels.
- Put a half-width space between Chinese and Latin letters/numbers: 安装 Arduino IDE、2.4 GHz、
  第 3 章、ESP32 开发板. No space next to full-width punctuation.
- Units and numbers stay as in the English (0.25 m, 120 mm, 2.0.17). "6 AA batteries" → 6 节 5 号电池.
- Quoted English text (a web page section name, a menu) keeps the English inside Chinese quotes:
  “Download Files for 3D Printing”部分.
- On-screen labels stay in English and in bold: **Tools → Serial Monitor**, **Upload**. Add a
  short gloss in （） the first time it helps: **Boards Manager**（开发板管理器）.
- Bold lead-ins keep the Chinese full stop or colon inside and need no space after:
  **机器人零件。**没有…, **Windows 电脑：**第 1 章…; no spaces around bold Chinese words either.
- **Do not hard-wrap Chinese prose.** Write each paragraph, list item and callout body as ONE line
  (a callout body: one line indented 4 spaces). A line break between two Chinese characters renders
  as a stray space in the PDF. Code blocks, tables and markup lines stay exactly as in the English.
- Callouts without a title (`!!! tip`, `!!! note`, `!!! warning`) stay untitled, as in the English.

## Chapter and appendix titles

Use these exact titles in headings, the preface table and cross references.

| File | English | 中文 heading |
|---|---|---|
| 00-preface.md | About This Book | `# 关于本书` |
| 01-assembly.md | 1. Assemble the Robot | `# 1. 组装机器人` |
| 02-windows-software.md | 2. Set Up the Software on a Windows PC | `# 2. 在 Windows 电脑上安装软件` |
| 03-bring-up.md | 3. Upload the Firmware and Bring Up the Robot | `# 3. 上传固件，完成机器人上电调试` |
| 04-manual-mapping.md | 4. Map Your Place by Driving the Robot | `# 4. 遥控机器人，给你家建图` |
| 05-self-driving.md | 5. Let the Robot Explore and Self-Drive | `# 5. 让机器人自主探索和导航` |
| 06-simulation.md | 6. Practice in Simulation (No Robot Needed) | `# 6. 在仿真中练习（无需机器人）` |
| 07-programming.md | 7. Program Your Robot | `# 7. 给机器人编程` |
| 08-ubuntu.md | 8. Using an Ubuntu PC Instead | `# 8. 改用 Ubuntu 电脑` |
| 09-appendix-a-ubuntu-vm.md | Appendix A. Run Ubuntu in a Virtual Machine on Windows | `# 附录 A. 在 Windows 虚拟机中运行 Ubuntu` |
| 10-appendix-b-troubleshooting.md | Appendix B. Troubleshooting and FAQ | `# 附录 B. 故障排除与常见问题` |
| 11-appendix-c-reference.md | Appendix C. Quick Reference | `# 附录 C. 速查手册` |
| 12-appendix-d-3d-printing.md | Appendix D. 3D Print the Robot Parts | `# 附录 D. 3D 打印机器人零件` |

Cross references: "Chapter 3" → 第 3 章; "Chapters 6 and 7" → 第 6 章和第 7 章;
"Appendix B" → 附录 B.

## Terms (the Spanish glossary list)

| English | 中文 |
|---|---|
| Build, Program a Self-Driving Robot (book) | 《亲手打造、编程自主导航机器人》 |
| self-driving robot | 自主导航机器人 |
| build pack / kit | 组装套件 / 套件 |
| board (PCB) / driver board | 电路板（板子）/ 驱动板 |
| dev kit module (ESP32) | 开发板（ESP32 开发板；"30-pin dev kit module" → 30 针开发板） |
| screw terminal | 螺丝接线端子 |
| base plate / base | 底板 |
| board posts / LiDAR posts | 电路板支柱 / 雷达支柱 |
| caster roller / caster mounts | 万向滚轮 / 滚轮支架 |
| motor clamp | 电机压板 |
| wheel / tire | 车轮 / 轮胎 |
| LiDAR skirt | 雷达围圈 |
| battery case / AA batteries | 电池盒 / 5 号电池（first mention: 5 号（AA）电池） |
| power switch | 电源开关 |
| countersunk / hex button screws | 沉头螺丝 / 内六角圆头螺丝 |
| wire stripper | 剥线钳 |
| firmware / sketch / sketch data | 固件 / sketch（Arduino 程序）/ sketch 数据 |
| upload (to the ESP32) | 上传; "flash" → 烧录 |
| Serial Monitor | Serial Monitor（串口监视器） |
| COM port | COM 口 |
| container (Docker) / image | 容器 / 镜像 |
| shell / terminal / pane | shell / 终端 / 窗格 |
| teleoperation / teleop | 遥控（键盘遥控） |
| map / mapping | 地图 / 建图 |
| SLAM, Nav2, ROS 2, RViz, Gazebo, WiFi | unchanged |
| LiDAR | 激光雷达 in prose; 雷达 in short part names (雷达支柱、雷达围圈); product names keep "LiDAR" (LDROBOT LD14P LiDAR → LDROBOT LD14P 激光雷达) |
| PC | 电脑 ("the ROS 2 PC" → 运行 ROS 2 的电脑; "Windows PC" → Windows 电脑) |
| goal (Nav2) | 目标点 |
| simulation | 仿真 |
| troubleshooting | 故障排除 |
| bring-up | 上电调试 |
| encoder | 编码器 |
| AP mode / hotspot | AP 模式 / 热点 |
| "Since the video was recorded" (callout title) | "视频录制后的更新" ("Since the video was recorded: X" → "视频录制后的更新：X") |
| "Question for Ilia" (draft title) | "给 Ilia 的问题" |

## Other recurring terms

| English | 中文 |
|---|---|
| Video: [title](url) | 视频（英文）：[title](url) |
| Companion article: | 配套文章（英文）： |
| video course | 视频课程 |
| build guide / build notes | 组装指南 / 组装说明 |
| builder (someone who built the kit) | 玩家 |
| support forum | 支持论坛 |
| tip / note / warning (callout bodies) | 提示 / 注意 / 警告 |
| gear motor (N20) | 减速电机（N20 减速电机） |
| motor cable / breakout cable | 电机线 / 转接线 |
| microcontroller | 单片机 |
| board package (Arduino, "esp32 by Espressif") | 开发板支持包 |
| Arduino IDE | Arduino IDE |
| reset (EN) button / BOOT button | 复位（EN）键 / BOOT 键 |
| LED solid on / blink | 常亮 / 闪烁 |
| frontier exploration | 前沿探索 |
| localization / pose / odometry | 定位 / 位姿 / 里程计 |
| costmap / path planning / obstacle | 代价地图 / 路径规划 / 障碍物 |
| node / topic / service / message | 节点 / 话题 / 服务 / 消息 |
| package (ROS 2) | 功能包 |
| launch file | launch 文件 |
| parameter | 参数 |
| X server | X 服务器 |
| virtual machine | 虚拟机 |
| command cheat sheet | 命令速查表 |
| AI assistant | AI 助手 |
| face the closest object / follow me | 转向最近的物体 / 跟随我 |
| slicer / seam / filament | 切片软件 / 接缝 / 耗材 |
| 18650 battery holder / backstop | 18650 电池盒 / 挡块 |
| rechargeable cells | 充电电池 |
| open source | 开源 |
| fork (verb, GitHub) | fork |
| workbench | 工作台 |
| Happy building! | 祝你制作愉快！ |
