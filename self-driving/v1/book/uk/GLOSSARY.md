# Ukrainian edition: glossary

Read `../i18n/TRANSLATION.md` first. This file is the single source of terms for `uk/`.

## Language and voice

- Standard modern Ukrainian, addressing the reader as **ви** (lowercase in running text). Steps use
  the imperative: "Під’єднайте", "Відкрийте", "Натисніть", "Клацніть **Upload**". The author speaks
  in the first person ("я"): "я зібрав", "я рекомендую".
- Concise and natural, as a Ukrainian maker or teacher would write it. Not word-for-word. Use the
  words Ukrainian makers actually use (прошивка, скетч, плата, слайсер), not calques.
- "Робот" is treated as animate in the accusative: "зберіть робота", "запустіть робота".
- Headings in sentence case (only the first word and proper nouns capitalized).

## Typography

- Apostrophe: the typographic ’ (U+2019) in Ukrainian words: під’єднайте, об’єкт, пам’ять. Never
  touch apostrophes inside code, commands, URLs, file names or English titles (Maker's Pet stays
  with its ASCII ').
- Quotes in prose: «…»; nested „…“. Quoted English on-screen text keeps its English words:
  «Download Files for 3D Printing».
- Dash: an em dash with spaces ( — ) in prose. Ranges: en dash without spaces (10–15).
- Numbers: keep decimal points, versions and units exactly as in the English (0.25 m, 2.4 GHz,
  8.14V, 2.0.17, 120 mm, 25 cm), because the same numbers appear in program and terminal output.
  Exception: durations written as words or in the preface table use Ukrainian abbreviations:
  "5 хв", "близько години", "1 год".
- Product and software names keep their Latin spelling and don't decline: "в Arduino IDE",
  "у Docker Desktop", "у RViz". Add a Ukrainian noun when you need case: "образ Docker",
  "пакет `kaiaai_bringup`".

## Recurring lines

| English | Українська |
|---|---|
| `Video: [title](url)` | `Відео (англійською): [title](url)` |
| `Companion article: [title](url)` | `Супровідна стаття (англійською): [title](url)` |
| `!!! update "Since the video was recorded"` | `!!! update "Після запису відео"` |
| `!!! update "Since the video was recorded: X"` | `!!! update "Після запису відео: X"` |
| `!!! draft "Question for Ilia"` | `!!! draft "Питання до Іллі"` |
| Chapter 3 / Chapters 6 and 7 | розділ 3 / розділи 6 і 7, declined as needed: "у розділі 3", "див. розділ 8", "з розділів 6 і 7" (capital Р at the start of a sentence) |
| Appendix B | додаток B, declined: "у додатку B", "див. додаток D" (Latin letter; capital Д at the start of a sentence). Section numbers stay: "B.6" |
| Happy building! | Вдалого збирання! |
| tip / note / warning callout labels | Порада / Примітка / Увага (set in `edition.txt`) |

## Book, chapter and appendix titles

Book title: **Зберіть і запрограмуйте автономного робота**

Use these exactly as the `# ` heading of each file and in every cross-reference that quotes a title.

| File | English | Українська |
|---|---|---|
| 00-preface.md | About This Book | `# Про цю книгу` |
| 01-assembly.md | 1. Assemble the Robot | `# 1. Зберіть робота` |
| 02-windows-software.md | 2. Set Up the Software on a Windows PC | `# 2. Встановіть програмне забезпечення на ПК з Windows` |
| 03-bring-up.md | 3. Upload the Firmware and Bring Up the Robot | `# 3. Завантажте прошивку й запустіть робота` |
| 04-manual-mapping.md | 4. Map Your Place by Driving the Robot | `# 4. Побудуйте карту приміщення, керуючи роботом` |
| 05-self-driving.md | 5. Let the Robot Explore and Self-Drive | `# 5. Дозвольте роботу досліджувати й їздити самостійно` |
| 06-simulation.md | 6. Practice in Simulation (No Robot Needed) | `# 6. Практикуйтеся в симуляції (робот не потрібен)` |
| 07-programming.md | 7. Program Your Robot | `# 7. Запрограмуйте свого робота` |
| 08-ubuntu.md | 8. Using an Ubuntu PC Instead | `# 8. Використовуйте ПК з Ubuntu замість Windows` |
| 09-appendix-a-ubuntu-vm.md | Appendix A. Run Ubuntu in a Virtual Machine on Windows | `# Додаток A. Запустіть Ubuntu у віртуальній машині під Windows` |
| 10-appendix-b-troubleshooting.md | Appendix B. Troubleshooting and FAQ | `# Додаток B. Усунення несправностей і часті запитання` |
| 11-appendix-c-reference.md | Appendix C. Quick Reference | `# Додаток C. Короткий довідник` |
| 12-appendix-d-3d-printing.md | Appendix D. 3D Print the Robot Parts | `# Додаток D. Надрукуйте деталі робота на 3D-принтері` |

The preface table, like the English, shortens chapter 6 to "6. Практикуйтеся в симуляції".

Chapter 7 program names: **Face the closest object** → «Поворот до найближчого об’єкта»;
**Follow me** → «Іди за мною». Headings: `## Програма 1: поворот до найближчого об’єкта`,
`## Програма 2: «Іди за мною»`.

## Terms (use consistently)

| English | Українська |
|---|---|
| Build, Program a Self-Driving Robot (book) | Зберіть і запрограмуйте автономного робота |
| self-driving robot | автономний робот |
| self-drive / drive itself | їздити самостійно |
| build pack / kit | набір для збирання / набір |
| board (PCB) / driver board | плата / плата драйвера |
| dev kit module (ESP32) | налагоджувальна плата (dev kit); "30-pin dev kit module" → 30-контактна налагоджувальна плата |
| screw terminal | гвинтова клема (клеми) |
| base plate / base | основа |
| board posts / LiDAR posts | стійки плати / стійки LiDAR |
| caster roller / caster mounts (caster wheel mounts) | ролик / кріплення ролика |
| roller's metal shaft | металева вісь ролика |
| motor clamp | затискач двигуна |
| wheel / tire | колесо / шина |
| LiDAR skirt / wider LiDAR skirt | кільце LiDAR / ширше кільце LiDAR |
| battery case / AA batteries / alkaline | батарейний відсік / батарейки AA / лужні батарейки |
| 18650 cells / battery holder / backstop | акумулятори 18650 / тримач акумуляторів / упор |
| rechargeable battery / 18650 battery holder mod | акумулятор / доробка з тримачем акумуляторів 18650 |
| power switch | вимикач живлення |
| countersunk / hex button screws | гвинти з потайною головкою / гвинти з напівкруглою головкою під шестигранник |
| hex key / hex bit | шестигранний ключ / шестигранна біта |
| screwdriver / Phillips screwdriver | викрутка / хрестова викрутка |
| wire stripper | знімач ізоляції (стриппер) |
| gear motor / gearbox / gears | мотор-редуктор / редуктор / шестерні |
| motor / shaft / magnet | двигун / вал / магніт |
| encoder | енкодер |
| connector / connector housing | роз’єм / корпус роз’єму |
| header (board pins) / header pin | штирьовий роз’єм / контакт роз’єму; the label stays: роз’єм `LIDAR` |
| plug / cable / wires | штекер / кабель / дроти |
| breakout cable (LiDAR) | перехідний кабель |
| USB data cable | USB-кабель для передавання даних |
| firmware / sketch / sketch data | прошивка / скетч / дані скетчу |
| upload (to the ESP32) | завантажити (на ESP32), завантаження |
| flash (the ESP32) | прошити, прошивання |
| compile | скомпілювати |
| board package (Arduino) | пакет плат |
| library | бібліотека |
| Serial Monitor | Serial Monitor (монітор послідовного порту) on first use, then Serial Monitor |
| COM port / serial port | COM-порт / послідовний порт |
| container (Docker) / image | контейнер / образ |
| commit a container (`docker container commit`) | зберегти контейнер в образ (commit) |
| shell / terminal / pane | оболонка / термінал / панель |
| window (PowerShell) | вікно PowerShell |
| teleoperation / teleop | дистанційне керування; package and command names stay `teleop`; "Teleop keys" → клавіші teleop |
| map / mapping / to map | карта / картографування / побудувати карту |
| frontier exploration | дослідження меж (frontier exploration) |
| SLAM, Nav2, ROS 2, RViz, Gazebo, LiDAR, WiFi, Docker, Docker Desktop, WSL2 | unchanged (цей LiDAR, мережа WiFi) |
| PC | ПК ("ПК з Windows", "ПК з ROS 2") |
| WiFi network / WiFi settings | мережа WiFi / налаштування WiFi |
| X server | X-сервер |
| goal (Nav2) | ціль |
| navigation / navigate | навігація / рухатися до цілі (навігувати) |
| obstacle | перешкода |
| inflation radius | радіус розширення перешкод (inflation radius) |
| costmap | карта вартості (costmap) |
| localization / odometry | локалізація / одометрія |
| node / topic / parameter / launch file / package | вузол (node) / топік / параметр / launch-файл / пакет |
| launch (ROS 2 software, a container) | запустити |
| simulation / simulated robot / simulator | симуляція / симульований робот / симулятор |
| troubleshooting | усунення несправностей |
| FAQ | часті запитання (FAQ) |
| bring-up / bring up the robot | первинний запуск / запустити й перевірити робота |
| AP mode / hotspot | режим AP (точки доступу) / точка доступу |
| client isolation | ізоляція клієнтів (client isolation) |
| activity LED / solid on / blink | світлодіод активності / світиться постійно / блимає (блимання) |
| LED codes | сигнали світлодіода |
| reset (EN) button / BOOT button | кнопка скидання (EN) / кнопка BOOT |
| shut down | вимкнути / завершити все |
| AI assistant / AI coding assistant | ШІ-асистент / ШІ-асистент для програмування |
| cheat sheet | шпаргалка |
| quick reference | короткий довідник |
| build guide / build notes (website) | посібник зі збирання / нотатки щодо збирання |
| support forum | форум підтримки |
| video course / playlist | відеокурс / плейлист |
| slicer / seam / Seam Position | слайсер / шов / **Seam Position** stays (on-screen) |
| 3D printing / 3D printer / print files | 3D-друк / 3D-принтер / файли для друку |
| filament, PLA, PETG, 3MF | філамент; PLA, PETG, 3MF unchanged |
| open source | відкритий код, "з відкритим кодом" |
| fork (a repo) | форкнути, зробити форк |
| workbench | робочий стіл |
| tip / warning (in prose) | порада / попередження |
| virtual machine (VM) | віртуальна машина (VM) |
| antivirus / firewall | антивірус / брандмауер |
| section (of a web page, e.g. "Download Files for 3D Printing") | блок; keep "розділ" for book chapters only |
