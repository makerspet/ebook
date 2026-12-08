# Hebrew edition: glossary

Read `../i18n/TRANSLATION.md` first. This file is the single source of terms for `he/`.

## Language and voice

- Natural modern Hebrew as used in technical education in Israel (מגמות הנדסה, מכללות,
  אוניברסיטאות). Concise, like the English; not word-for-word.
- Instructions to the reader use the **gender-neutral infinitive**: "לחבר את הכבל", "לפתוח את
  PowerShell", "ללחוץ על **Upload**". Avoid gendered imperatives (חבר/חברי) and second-person
  verbs where an infinitive or an impersonal phrase works ("אפשר", "צריך", "כדאי", "יש ל...").
  Where "you/your" is unavoidable, prefer impersonal forms ("המחשב", "הבית") over אתה/את.
- The author speaks in the first person, male: "אני ממליץ", "צילמתי", "אספתי".
- Headings use action nouns (שם פעולה), not imperatives: "הרכבת הרובוט", "הורדת הקבצים".
- No niqqud. Plain (male) spelling: "תוכנה", "קובץ", "מחשב".
- Western digits 0–9 everywhere. Units, numbers and decimal points as in the English
  (0.25 m, 120 mm, 2.4 GHz, 2.0.17). Keep the Latin unit symbols.
- Commands, code, file names, URLs, on-screen labels (**Upload**, **Tools → Serial Monitor**),
  product, program and package names stay in Latin script, left-to-right, exactly as in the source.
- A Hebrew prefix letter before a Latin word or a number takes a hyphen: "ב-ESP32", "ל-Docker",
  "ה-LiDAR", "ב-5 GHz", "מ-25 cm". No hyphen before Hebrew words: "בפרק 3".
- Quotes: plain double quotes "..." in prose; quoted English on-screen text keeps its English words:
  "Download Files for 3D Printing". Geresh as a plain apostrophe in loanwords: אימג', צ'יפ.
- Hyphenated compounds: "תלת-ממד", "דו-כיווני".

## Recurring lines

| English | עברית |
|---|---|
| `Video: [title](url)` | `וידאו (באנגלית): [title](url)` |
| `Companion article: [title](url)` | `מאמר נלווה (באנגלית): [title](url)` |
| `!!! update "Since the video was recorded"` | `!!! update "מאז צילום הסרטון"` |
| `!!! update "Since the video was recorded: X"` | `!!! update "מאז צילום הסרטון: X"` |
| `!!! draft "Question for Ilia"` | `!!! draft "שאלה לאיליה"` |
| Chapter 3 / Chapters 6 and 7 | פרק 3 / פרקים 6 ו-7 ("בפרק 3", "בפרקים 6 ו-7") |
| Appendix B | נספח B ("בנספח B"; "See Appendix D." → "פרטים בנספח D.") |
| Happy building! | בנייה מהנה! |
| tip / note / warning (callout words, `edition.txt`) | טיפ / הערה / אזהרה |

## Chapter and appendix titles

Use these exactly as the `# ` heading of each file and in every cross-reference.

| File | English | עברית |
|---|---|---|
| 00-preface.md | About This Book | `# על הספר` |
| 01-assembly.md | 1. Assemble the Robot | `# 1. הרכבת הרובוט` |
| 02-windows-software.md | 2. Set Up the Software on a Windows PC | `# 2. התקנת התוכנה במחשב Windows` |
| 03-bring-up.md | 3. Upload the Firmware and Bring Up the Robot | `# 3. העלאת הקושחה והפעלה ראשונה של הרובוט` |
| 04-manual-mapping.md | 4. Map Your Place by Driving the Robot | `# 4. מיפוי הבית בהיגוי ידני של הרובוט` |
| 05-self-driving.md | 5. Let the Robot Explore and Self-Drive | `# 5. חקירה ונסיעה אוטונומית` |
| 06-simulation.md | 6. Practice in Simulation (No Robot Needed) | `# 6. תרגול בסימולציה (בלי רובוט)` |
| 07-programming.md | 7. Program Your Robot | `# 7. תכנות הרובוט` |
| 08-ubuntu.md | 8. Using an Ubuntu PC Instead | `# 8. שימוש במחשב Ubuntu במקום Windows` |
| 09-appendix-a-ubuntu-vm.md | Appendix A. Run Ubuntu in a Virtual Machine on Windows | `# נספח A. הרצת Ubuntu במכונה וירטואלית ב-Windows` |
| 10-appendix-b-troubleshooting.md | Appendix B. Troubleshooting and FAQ | `# נספח B. פתרון תקלות ושאלות נפוצות` |
| 11-appendix-c-reference.md | Appendix C. Quick Reference | `# נספח C. דף עזר מהיר` |
| 12-appendix-d-3d-printing.md | Appendix D. 3D Print the Robot Parts | `# נספח D. הדפסת חלקי הרובוט בתלת-ממד` |

The preface table, like the English, shortens chapter 6 to "6. תרגול בסימולציה".

## Terms (use consistently)

| English | עברית |
|---|---|
| Build, Program a Self-Driving Robot (book) | לבנות ולתכנת רובוט אוטונומי |
| self-driving robot | רובוט אוטונומי |
| build pack / kit | ערכת בנייה / ערכה |
| board (PCB) / driver board | לוח / לוח בקרה (BDC-30P) |
| dev kit module (ESP32) | מודול פיתוח |
| screw terminal | מחבר בורג (טרמינל) |
| base plate / base | בסיס |
| board posts / LiDAR posts | עמודי הלוח / עמודי ה-LiDAR |
| caster roller / caster mounts | גלגלת / תושבות הגלגלת |
| motor clamp | תפס מנוע |
| wheel / tire | גלגל / צמיג |
| LiDAR skirt | טבעת ה-LiDAR |
| battery case / AA batteries | מארז סוללות / סוללות AA |
| 18650 cells / battery holder / backstop | תאי 18650 / תושבת סוללות / מעצור |
| power switch | מתג הפעלה |
| countersunk / hex button screws | ברגי ראש שקוע / ברגי ראש כפתור (אלן) |
| hex key / hex bit | מפתח אלן / ביט אלן |
| wire stripper | מקלף חוטים |
| firmware / sketch / sketch data | קושחה / סקיצה (sketch) / נתוני הסקיצה |
| upload (to the ESP32) | להעלות (העלאה) |
| flash (the ESP32) | לצרוב (צריבה) |
| compile | לקמפל (קימפול) |
| Serial Monitor | Serial Monitor (המוניטור הטורי) |
| COM port / serial port | פורט COM / פורט טורי |
| container (Docker) / image | קונטיינר / אימג' |
| commit a container | לבצע commit לקונטיינר (לשמור את השינויים באימג') |
| shell / terminal / pane | מעטפת (shell) / טרמינל / חלונית |
| teleoperation / teleop | שליטה מרחוק (teleop) |
| map / mapping / to map | מפה / מיפוי / למפות |
| frontier exploration | חקירת גבולות (frontier exploration) |
| SLAM, Nav2, ROS 2, RViz, Gazebo, LiDAR, WiFi, Docker, WSL2 | unchanged (ה-LiDAR, רשת ה-WiFi) |
| PC | מחשב (Windows PC → מחשב Windows; the ROS 2 PC → מחשב ה-ROS 2) |
| goal (Nav2) | יעד |
| navigation / navigate | ניווט / לנווט |
| simulation / simulated robot | סימולציה / רובוט מדומה |
| troubleshooting | פתרון תקלות |
| bring-up / bring up | הפעלה ראשונה / להפעיל לראשונה |
| encoder | אנקודר |
| gear motor / gearbox | מנוע גיר / תיבת הילוכים |
| connector / plug / connector housing | מחבר / תקע / בית המחבר |
| header (pin header) / header pin | מחבר פינים (header) / פין |
| AP mode / hotspot | מצב AP / נקודה חמה (hotspot) |
| client isolation | בידוד לקוחות (client isolation) |
| activity LED / solid on / blink | נורית הפעילות (LED) / דולקת ברציפות / מהבהבת (הבהוב) |
| reset (EN) button / BOOT button | לחצן האיפוס (EN) / לחצן BOOT |
| X server | שרת X |
| inflation radius (Nav2) | רדיוס הניפוח (inflation radius) |
| AI assistant | עוזר AI |
| AI coding assistant | עוזר תכנות מבוסס AI |
| program "Face the closest object" | התוכנית "פנייה לעצם הקרוב ביותר" |
| program "Follow me" | התוכנית "מעקב אחריי" |
| breakout cable | כבל מתאם |
| cheat sheet | דף עזר |
| build guide / build notes | מדריך הבנייה / הערות בנייה |
| support forum | פורום התמיכה |
| slicer / seam | סלייסר / תפר |
| filament | פילמנט |
| PLA, PETG, 3MF | unchanged |
| 3D printing / 3D printer | הדפסה בתלת-ממד / מדפסת תלת-ממד |
| open source | קוד פתוח |
| fork (a repo) | לעשות fork |
| workbench | שולחן העבודה |
| tip / warning (in prose) | טיפ / אזהרה |
| virtual machine (VM) | מכונה וירטואלית (VM) |
