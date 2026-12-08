# Arabic edition: glossary

Read `../i18n/TRANSLATION.md` first (including the right-to-left section). This file is the single
source of terms for `ar/`.

## Language and voice

- Modern Standard Arabic as used in technical education across the Arab world (teachers and
  professors plan classes and labs from this book). No dialect words.
- Address the reader in the masculine singular imperative, the norm in Arabic instructions:
  "وصّل"، "افتح"، "انقر"، "ثبّت". The author speaks in the first person ("جمعتُ"، "أنصح").
- Concise and natural, as an Arab maker or lecturer would write it. Not word-for-word. Short steps
  stay short.
- Use diacritics only where they prevent a misreading (شدّة in "ثبّت"، "جمّع"، "شغّل"؛ the
  accusative tanween "يدويًا"، "أولًا"). No tatweel (ـــ).

## Typography

- Western digits 0–9 everywhere (never ٠١٢٣). Units, numbers and decimal points stay as in the
  English: 120 mm، 2.4 GHz، 0.25 m، 2.0.17.
- Video durations in tables: "5 min" → `5 دقائق` (3–10 take the plural `دقائق`)، 11 and more take
  the singular: `13 دقيقة`.
- In Arabic prose use the Arabic comma `،`, semicolon `؛` and question mark `؟`. Colon `:`, period
  `.` and `!` are the usual ones. Never put Arabic punctuation inside code, commands, URLs,
  on-screen labels or Latin names.
- Quote prose with « … ». Quoted English on-screen text keeps its English words:
  «Download Files for 3D Printing».
- Latin stays Latin: commands, file names, on-screen labels (**Upload**, **Tools → Serial Monitor**),
  product and board names (ESP32, BDC-30P, LDROBOT LD14P), software names (ROS 2, Docker, RViz,
  Gazebo, Arduino IDE, Windows, Ubuntu, Python), and WiFi, LiDAR, LED, USB, SLAM, Nav2.
- The Arabic article never attaches directly to a Latin word. Prefer a head noun: "مستشعر LiDAR"،
  "وحدة ESP32" or bare "ESP32"، "حاسوب ROS 2"، "صورة Docker". Where a particle must attach, use
  `بـ`/`لـ` with a space: "تبدأ بـ `docker`"، "علامة تجارية مسجلة لـ REMAKE AI". The
  conjunction و attaches directly: "وDocker"، "و3.x"، "الفصلان 6 و7".
- Sequence arrows in prose run right to left: write `←`, not `→` (الفصول 1 ← 2 ← 3). Arrows inside
  bold English menu paths (**Tools → Serial Monitor**) stay `→`.
- No invisible direction marks (RLM/LRM); the build handles direction.
- Headings in plain Arabic sentence form; no title case issue.

## Recurring lines

| English | العربية |
|---|---|
| `Video: [title](url)` | `فيديو (بالإنجليزية): [title](url)` |
| `Companion article: [title](url)` | `مقال مرافق (بالإنجليزية): [title](url)` |
| `!!! update "Since the video was recorded"` | `!!! update "منذ تسجيل الفيديو"` |
| `!!! update "Since the video was recorded: X"` | `!!! update "منذ تسجيل الفيديو: X"` |
| `!!! draft "Question for Ilia"` | `!!! draft "سؤال لإيليا"` |
| Chapter 3 / Chapters 6 and 7 / Chapters 1 → 2 → 3 | الفصل 3 / الفصلان 6 و7 (genitive/accusative: الفصلين 6 و7) / الفصول 1 ← 2 ← 3 |
| in Chapter 3 / see Chapter 8 | في الفصل 3 / انظر الفصل 8 |
| Appendix B / see Appendix D | الملحق B / انظر الملحق D |
| section B.6 | القسم B.6 |
| Happy building! | استمتع بالتجميع! |
| Contents (template) | المحتويات |
| Edition 1.0, date (template) | الطبعة 1.0، ديسمبر 2026 |
| By Ilia O. | تأليف Ilia O. |
| "Ilia" in prose | إيليا |

Callout words (edition.txt): tip → نصيحة، note → ملاحظة، warning → تحذير. In prose: نصيحة / تحذير.

## Chapter and appendix titles

Use these exactly as the `# ` heading of each file and in every cross-reference.

| File | English | العربية |
|---|---|---|
| 00-preface.md | About This Book | `# عن هذا الكتاب` |
| 01-assembly.md | 1. Assemble the Robot | `# 1. جمّع الروبوت` |
| 02-windows-software.md | 2. Set Up the Software on a Windows PC | `# 2. ثبّت البرمجيات على حاسوب Windows` |
| 03-bring-up.md | 3. Upload the Firmware and Bring Up the Robot | `# 3. ارفع البرنامج الثابت وشغّل الروبوت لأول مرة` |
| 04-manual-mapping.md | 4. Map Your Place by Driving the Robot | `# 4. ارسم خريطة لمكانك بقيادة الروبوت` |
| 05-self-driving.md | 5. Let the Robot Explore and Self-Drive | `# 5. دع الروبوت يستكشف ويقود نفسه` |
| 06-simulation.md | 6. Practice in Simulation (No Robot Needed) | `# 6. تدرّب في المحاكاة (دون الحاجة إلى روبوت)` |
| 07-programming.md | 7. Program Your Robot | `# 7. برمج روبوتك` |
| 08-ubuntu.md | 8. Using an Ubuntu PC Instead | `# 8. استخدم حاسوب Ubuntu بدلًا من Windows` |
| 09-appendix-a-ubuntu-vm.md | Appendix A. Run Ubuntu in a Virtual Machine on Windows | `# الملحق A. شغّل Ubuntu في آلة افتراضية على Windows` |
| 10-appendix-b-troubleshooting.md | Appendix B. Troubleshooting and FAQ | `# الملحق B. استكشاف الأعطال وإصلاحها والأسئلة الشائعة` |
| 11-appendix-c-reference.md | Appendix C. Quick Reference | `# الملحق C. مرجع سريع` |
| 12-appendix-d-3d-printing.md | Appendix D. 3D Print the Robot Parts | `# الملحق D. اطبع قطع الروبوت بطابعة ثلاثية الأبعاد` |

The preface table, like the English, shortens chapter 6 to "6. تدرّب في المحاكاة".

## Terms (use consistently)

| English | العربية |
|---|---|
| Build, Program a Self-Driving Robot (book) | اصنع وبرمج روبوتًا ذاتي القيادة |
| self-driving robot / self-driving | روبوت ذاتي القيادة / القيادة الذاتية |
| robot | الروبوت (pl. الروبوتات) |
| build pack / kit | طقم التجميع / الطقم |
| assemble / assembly / build (a kit) | جمّع / التجميع / تجميع |
| part(s) | قطعة / قطع |
| hardware (physical robot, in general) / hardware (fasteners) | العتاد / البراغي وملحقات التثبيت |
| board (PCB) / driver board | اللوحة / لوحة التحكم |
| dev kit module (ESP32) | وحدة التطوير |
| microcontroller | متحكم دقيق |
| screw terminal | طرف التوصيل اللولبي (pl. أطراف التوصيل اللولبية) |
| base plate / base | القاعدة |
| board posts / LiDAR posts | أعمدة تثبيت اللوحة / أعمدة تثبيت LiDAR |
| caster roller / caster mounts | البكرة الحرة / حوامل البكرة |
| motor clamp | مشبك المحرك |
| wheel / tire | العجلة / الإطار |
| LiDAR skirt | حلقة LiDAR |
| battery case / AA batteries | حاضنة البطاريات / بطاريات AA |
| 18650 cells / battery holder / backstop | خلايا 18650 / حامل الخلايا / المصدّ الخلفي |
| rechargeable cells | خلايا قابلة لإعادة الشحن |
| power switch | مفتاح التشغيل |
| countersunk / hex button screws | براغٍ غاطسة الرأس / براغٍ ذات رأس مستدير بتجويف سداسي |
| hex key / hex bit | مفتاح سداسي (ألن) / لقمة سداسية |
| screwdriver | مفك براغٍ |
| wire stripper | قشّارة الأسلاك |
| gear motor / gearbox / gears | محرك بعلبة تروس / علبة التروس / التروس |
| encoder | المُشفِّر (encoder) at first use, then المُشفِّر |
| connector / connector housing / plug | الموصّل / غلاف الموصّل / القابس |
| header (pin header on the board) / header pin | رأس الدبابيس (header) / دبوس |
| header (C/C++ header file) | ملف الترويسة (header) |
| pin (ESP32, 30-pin) | دبوس (ذات 30 دبوسًا) |
| motor cable / breakout cable | كابل المحرك / كابل التفريع (breakout) |
| USB data cable | كابل USB لنقل البيانات |
| firmware / sketch / sketch data | البرنامج الثابت (firmware) at first use, then البرنامج الثابت / الـ sketch / بيانات الـ sketch |
| upload (to the ESP32) | رفع / ارفع |
| flash (the ESP32) | برمجة / برمج (ESP32 بالبرنامج الثابت) |
| compile | ترجمة (compile) / ترجم |
| ESP32 board package | حزمة لوحات ESP32 |
| Serial Monitor | Serial Monitor (المراقب التسلسلي) |
| COM port / serial port | منفذ COM / المنفذ التسلسلي |
| container (Docker) / image | الحاوية / الصورة (صورة Docker) |
| commit a container (`docker container commit`) | احفظ الحاوية في الصورة (commit) / حفظ الحاوية |
| shell / terminal / pane | سطر الأوامر (shell) / الطرفية / جزء النافذة |
| launch (ROS 2) | شغّل |
| node / topic / parameter | العقدة / الموضوع (topic) / المعامل |
| teleoperation / teleop | التحكم عن بُعد |
| map / mapping / to map | الخريطة / رسم الخرائط / ارسم خريطة |
| save the map / saved map | احفظ الخريطة / خريطة محفوظة |
| frontier exploration | استكشاف الحدود (frontier exploration) |
| SLAM, Nav2, ROS 2, RViz, Gazebo, LiDAR, WiFi, Docker, WSL2 | unchanged (Latin) |
| PC | الحاسوب (Windows PC → حاسوب Windows؛ the ROS 2 PC → حاسوب ROS 2) |
| goal (Nav2) | الهدف |
| navigation / navigate | الملاحة / يتنقل، ينتقل |
| obstacle | عائق (pl. عوائق) |
| inflation radius | نصف قطر التوسعة (inflation radius) |
| LiDAR scan / LiDAR readings | مسح LiDAR / قراءات LiDAR |
| simulation / simulator / simulated robot | المحاكاة / المحاكي / الروبوت المُحاكى |
| physical robot / real robot | الروبوت الحقيقي |
| troubleshooting | استكشاف الأعطال وإصلاحها |
| FAQ | الأسئلة الشائعة |
| bring-up / bring up | التشغيل الأولي / شغّل لأول مرة |
| AP mode / hotspot | وضع AP / نقطة الاتصال |
| client isolation | عزل العملاء (client isolation) |
| activity LED / solid on / blink | مصباح النشاط (LED) / مضاء باستمرار / وميض |
| reset (EN) button / BOOT button | زر إعادة الضبط (EN) / زر BOOT |
| X server | خادم X |
| virtual machine (VM) | آلة افتراضية (VM) |
| AI assistant / AI coding assistant | مساعد ذكاء اصطناعي / مساعد برمجة بالذكاء الاصطناعي |
| "Face the closest object" (program) | «واجِه أقرب جسم» |
| "Follow me" (program) | «اتبعني» |
| cheat sheet | ورقة مرجعية |
| build guide / build notes | دليل التجميع / ملاحظات التجميع |
| support forum | منتدى الدعم |
| video course | الدورة المصوّرة / سلسلة الدروس المصوّرة |
| 3D printer / 3D printing / print files | طابعة ثلاثية الأبعاد / الطباعة ثلاثية الأبعاد / ملفات الطباعة |
| slicer / seam | برنامج التقطيع (slicer) / خط الدرز (seam) |
| filament | الخيط (filament) |
| PLA, PETG, 3MF, Fusion 360 | unchanged |
| open source | مفتوح المصدر |
| fork (a repo) | اشتقاق (fork) / اشتقّ |
| workbench | طاولة العمل |
| download / install / set up | نزّل / ثبّت / أعِدّ (الإعداد) |
| tip / warning (in prose) | نصيحة / تحذير |
