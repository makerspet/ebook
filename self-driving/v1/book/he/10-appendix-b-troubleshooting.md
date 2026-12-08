# נספח B. פתרון תקלות ושאלות נפוצות

הבעיות הנפוצות ביותר, לפי תסמין. הגרסה העדכנית נמצאת בכתובת
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

רמזים מחפשים בשני מקומות:

- **ה-ESP32.** לחבר אותו ב-USB, לפתוח את ה-Serial Monitor של Arduino במהירות 115200 baud וללחוץ
  על EN (איפוס). הקושחה מדפיסה את התצורה שלה, את התקדמות ההתחברות ואת הטלמטריה (פירוט ב-B.9).
- **ROS 2.** לקרוא את הפלט במעטפת שבה הופעל.

## B.1 איפה לקבל עזרה

אם הנספח הזה לא מכסה את הבעיה, אפשר לשאול:

- בפורום התמיכה: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions).
- [בשרת ה-Discord של Maker's Pet](https://discord.gg/3y2JKz5T25).

כדאי לצרף את פלט ה-Serial Monitor, את הפלט המלא של ROS 2, את פקודת ה-`docker run` המדויקת, את
המערכת (Windows עם WSL, Ubuntu, מכונה וירטואלית) ותמונות של החיווט. בבעיות ניווט, להוסיף הקלטת
מסך של RViz ושל הטרמינל, וגם סרטון של הרובוט מהטלפון.

## B.2 חשמל וסוללות

### הסוללה מחוברת, אבל אין חשמל

- לבדוק את מתג ה-ON/OFF של הלוח.
- לבדוק שחוטי הסוללה נמצאים במחברי הבורג הנכונים ושיש להם מגע טוב. למדוד את המתח במחברי החשמל
  של הלוח.
- לבדוק את הקוטביות. **קוטביות הפוכה תשרוף את הלוח.**
- להזיז מעט את הסוללות בתושבת. למדוד כל סוללה, ואת המתח במחברי התושבת.
- לבדוק שנורית החשמל של ה-ESP32 נדלקת כשהמתג במצב ON.

### אפשר להשתמש בסוללות Li-Ion מסוג 18650 במקום 6×AA?

הלוח BDC-30P מתוכנן לסוללות אלקליין, ו**אין עליו הגנה** לתאים נטענים. מי שבכל זאת משתמש בהם:
הבסיס של 120 mm מתאים לתושבת 18650 לשני תאים:

- להשתמש בתאים **מוגנים** בטור (מפני קצר, זרם יתר, טעינת יתר, פריקת יתר וכן הלאה).
- להוציא את התאים לטעינה במטען נפרד.
- הרובוט צורך עד כ-3 A ברציפות ועד כ-5 A בשיא; הצריכה הרגילה נמוכה בהרבה
  (פירוט בסעיף [צריכת חשמל](#power-consumption)).

להרכיב את העמודים האחוריים בחורים הרזרביים החיצוניים של הבסיס, להתקין את המעצור של תושבת
הסוללות מאחורי הסוללה עם שני ברגי M3 בראש שקוע, ולהשתמש בטבעת ה-LiDAR הרחבה יותר שמתאימה
למיקום העמודים האחוריים.

!!! warning
    השימוש בסוללות נטענות הוא על אחריות המשתמש.

!!! tip
    אם תושבת ה-18650 נתקלת בעמודי ה-LiDAR, להשוות את ההרכבה לתמונה של שינוי ה-18650 בפרק 1:
    העמודים האחוריים נכנסים לחורים הרזרביים החיצוניים של הבסיס.

### איזה מתח סוללה מניע את המנועים? (Vbat, Vmot, JP2)

הלוח **מעלה** את מתח הסוללה (Vbat) למתח המנועים (Vmot), עם מרווח של כ-2 V:

- עבור Vmot של 12 V (JP2 סגור, ברירת המחדל), Vbat צריך להיות כ-6–10 V. סוללת LiPo מסוג 3S
  (11.1 V) לא תעבוד באמינות; להשתמש בסוללת 2S (כ-7.4 V).
- עבור Vmot של 24 V (JP2 פתוח), Vbat יכול להיות כ-6–21 V.

JP2 בוחר את יציאת ה-Vmot; הוא לא מעביר את מתח הסוללה הגולמי למנועים.

### צריכת חשמל {: #power-consumption }

נמדד עם סוללת 9 V, כשה-ESP32 מחובר למחשב ה-ROS 2 דרך WiFi (ה-USB מנותק), LiDAR מדגם LDROBOT
LD14P פועל ושני מנועי N20 של 12 V, קושחה 0.8.0-iron:

| מצב | זרם מהסוללה |
|---|---|
| שני המנועים כבויים | כ-240 mA |
| שני המנועים במלוא הכוח, מסתובבים בחופשיות | כ-430–450 mA |

## B.3 מנועים ואנקודרים

### מנוע לא מסתובב, או מתנהג בצורה מוזרה

להתחיל מהמכניקה ומהחיווט:

- לוודא שלשונית העמוד של הלוח לא נוגעת במנוע (כפי שמוצג באיור). מנוע חסום עלול להישרף.
- לבדוק שהמתג במצב ON ושהסוללות מחוברות וחדשות.
- **לבדוק שוב את חיבורי המנועים**, הבעיה הנפוצה ביותר:
    - בית המחבר של המנוע יכול להחליק למעלה ולצאת מהפינים. ללחוץ אותו בחזרה עד הסוף.
    - לוודא שחוטי המנוע מחוברים למחברי הבורג הנכונים.
    - חוט במחבר בורג יכול להישבר או לא לייצר מגע. לפעול לפי פרק 1 לחיבורים אמינים.
- לבדוק את הנורית הירוקה בכל מנוע. כבויה פירושה שלאנקודר אין חשמל: לבדוק את הסוללה, המתג
  וחיבורי הכבל בשני הקצוות.
- לשמור על תיבת ההילוכים נקייה מלכלוך; הוא יכול לתקוע את גלגלי השיניים ולשרוף את המנוע.
- לא להדק יותר מדי את ברגי המנוע. פלסטיק מעוקם (כולל הבסיס) יכול להיתפס בגלגלי השיניים או
  בדיסקת האנקודר ולשרוף את המנוע.
- לסובב בעדינות את המגנט כדי לסובב את הציר הפנימי של המנוע. הוא אמור להסתובב בחופשיות; אם לא, ייתכן שהמנוע או תיבת ההילוכים שלו תקועים.
- חיישני אנקודר מעוקמים יכולים לגעת בגלגל האנקודר. ליישר אותם בחזרה ולבדוק שהמגנט מסתובב
  בחופשיות.

![אסור שלשונית העמוד תיגע במנוע, כמו שקורה כאן.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

ואז לבדוק: להפעיל teleop ב-ROS 2 וללחוץ **W** כדי לסובב את המנועים קדימה.

### מנוע לא זז בכלל

- לבדוק שאין כבלים שחוסמים את מגנט האנקודר.
- לבדוק שאף מנוע לא תקוע מכנית.
- לבדוק שחוטי M1 ו-M2 מחוברים היטב ללוח.
- לבדוק שהסוללות חדשות.

### מנוע אחד עובד, השני לא

להחליף בין שני המנועים (פרק 1). אם הבעיה עוברת עם המנוע, האשם הוא המנוע או הכבל שלו; אם
היא נשארת באותו צד, לבדוק את חיבורי הלוח בצד הזה.

### מנוע מסתובב במהירות מלאה לכיוון אחד, לא משנה מה הפקודה

קדימה, אחורה ועצירה נותנים את אותה תוצאה.

- להחליף בין חוטי האנקודר ENCA ו-ENCB של המנוע.
- לבדוק ששני חוטי האנקודר מחוברים באמינות.

### מנוע מסתובב רק במהירות מלאה, אבל כן מחליף כיוון

כנראה לאחד מחוטי האנקודר יש חיבור גרוע, בלוח או במנוע.

### שני המנועים מסתובבים במהירות קבועה אחת, ולחיצות חוזרות על מקש לא משנות אותה

בדרך כלל זה חיווט המנועים. לנסות להחליף בין M+ ל-M−, ו/או בין ENCA ל-ENCB
([forum #63](https://github.com/makerspet/support/discussions/63)).

### מנוע מסתובב לכיוון הלא נכון, אבל חוץ מזה מגיב כמו שצריך

להחליף בין חוטי ה-ENCA וה-ENCB של המנוע, ואז להחליף בין חוטי ה-M1 וה-M2 שלו.

### מנוע מסתובב באופן לא אחיד

- לבדוק אם יש חיבורי חוטים רופפים.
- עם מנועים של צד שלישי (לא של Maker's Pet), ייתכן שיהיה צורך לכוונן את מקדמי ה-PID של המנוע
  ב-`config.yaml`.

### המנוע משנה מהירות בפתאומיות

לבדוק את ההלחמות בלוח האנקודר של המנוע ולהלחים מחדש רכיבים רופפים.

![חיישן Hall מולחם גרוע על לוח האנקודר של N20.](yt:jNF1pKFe9b8@0:02)

### מנוע מסתובב במהירות מלאה בהדלקה, לפני שה-WiFi מתחבר

חלק מפיני ה-GPIO של ה-ESP32 שמפעילים את דרייבר המנועים צפים או עולים ל-HIGH בזמן אתחול או
איפוס, ומסובבים מנוע במהירות מלאה עד שהקושחה לוקחת שליטה. זו לא תקלת חיווט. להוריד את הפינים
האלה ל-LOW עם `digitalWrite(pin, LOW);` ממש בתחילת `setup()`.

### המנוע לא מסתובב, לא משנה מהירות או לא עוצר (דרייבר מנועים חיצוני)

עם לוח דרייבר מנועים נפרד, הקושחה שולחת PWM לכניסות IN1/IN2 של הדרייבר. TB6612FNG, DRV8871,
DRV8833, DRV8835 ו-L298N עובדים כולם. נדרשים שני דברים:

1. **להחזיק את פיני ה-enable של הדרייבר ב-HIGH**, אחרת המנוע לא יזוז. ב-TB6612FNG, לחבר את
   PWMA, PWMB ו-STBY ל-HIGH; ב-L298N, את ENA ו-ENB (עם הג'אמפרים שעל הלוח או ל-5 V). אפשר לחווט
   אותם ל-HIGH, או להוסיף `digitalWrite(PWMA, HIGH);` (וכן הלאה) בתחילת `setup()`.
2. **לקבוע את סוג הדרייבר ב-`config.yaml`** (`IN1_IN2` עבור הדרייברים האלה) ולמפות את פיני ה-GPIO
   של כל מנוע. אם גלגל מסתובב לכיוון הלא נכון או לא עוצר, להחליף בין `in1`/`in2` של המנוע הזה,
   או בין `a`/`b` של האנקודר שלו.

פרטים ב-[TB6612FNG worked example](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/),
בשרטוט שלמטה ([forum #24](https://github.com/makerspet/support/discussions/24)) וב-
[configuration file reference](https://blog.kaia.ai/kaiaai-configuration-file). אפשר לבחור כל GPIO
במסגרת המגבלות של ה-ESP32
([ESP32](https://makerspet.com/blog/esp32-gpio-limitations/),
[ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/)).
L298N שמחווט כך עובד עם הקושחה ועם `config.yaml` בלי שינוי
([forum #77](https://github.com/makerspet/support/discussions/77)).

![חיווט TB6612FNG ל-ESP32 עם 30 פינים; מספרי ה-GPIO הם דוגמה. מתוך forum #24.](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### שימוש במנוע BLDC עם בקר מובנה (מסוג ESC, יציאת FG)

למנועי BLDC "מסוג ESC" עם חמישה חוטים יש דרייבר מובנה, כך שאין צורך ב-ESC חיצוני.
ב-`config.yaml`, לקבוע `motor.driver.type: PWM_CW` ו-`motor.encoder.type: FG`, ואז למפות את פיני
ה-GPIO של FG, PWM ו-CW בכל צד.

- FG מדווח רק על מהירות, לא על כיוון; הכיוון נקבע לפי הכניסה CW/CCW.
- ה-PID צריך בערך 1000 PPR. אות FG עם PPR נמוך גורם לבקרה קופצנית במהירויות נמוכות.

!!! warning
    כניסות ה-PWM וה-CW של מנוע BLDC עשויות להיות מחוברות פנימית בנגד pull-up ל-12 V או ל-24 V,
    וזה יזיק ל-ESP32. להשתמש בממיר רמות לוגיות.

### אפשר להשתמש ב-IMU (BNO055, MPU6050) במקום באנקודרים של הגלגלים?

לא. אין תמיכה מובנית ב-IMU, ובקר ה-PID של המנועים צריך אנקודרים כדי לשלוט ב-RPM. אפשר למפות
ולנווט בלי אודומטריה (אפשרות ב-`navigation.yaml`), אבל לא בלי אנקודרים. הזרמת נתוני IMU אפשרית
אבל לא פשוטה: קישור ה-WiFi/UDP מאבד חלק מחבילות ה-IMU בקצב גבוה.

## B.4 Arduino IDE: קימפול והעלאה

### הקימפול נכשל עם "This code runs on ESP32"

```
aiaai-esp32:16:4: error: #error This code runs on ESP32
   #error This code runs on ESP32
    ^~~~~
In file included from /home/ilia/Arduino/kaiaai-esp32/kaiaai-esp32.ino:19:0:
robot_config.h:16:10: fatal error: SPIFFS.h: No such file or directory
 #include <SPIFFS.h>
          ^~~~~~~~~~
compilation terminated.
exit status 1
#error This code runs on ESP32
```

לבחור את הלוח תחת **Tools → Board → ESP32 Arduino** (בדרך כלל ESP32 Dev Module). אם ESP32
Arduino לא מופיע, להוסיף את חבילת הלוחות ESP32 של Espressif (פרקים 2 ו-8).

### באיזו גרסה של חבילת הלוחות ESP32 להשתמש?

בגרסה **2.0.17**.

- לא 2.0.15: ה-HardwareSerial שלה שבור, ולכן ה-LiDAR לא מחזיר נתונים. להשתמש ב-2.0.16 ומעלה.
- לא 3.x: הוסרו בה `ledcAttachPin` ו-`ledcSetup`, ולכן הקושחה לא מתקמפלת.

### "use of deleted function MotorController()" או "ledcAttachPin was not declared"

מנהל הספריות (Library Manager) של Arduino IDE 2.x יכול להחליף בשקט את ספריות MotorController
ו-PID של הקושחה בספריות בעלות אותו שם. להעתיק את הספריות של הקושחה בחזרה לתיקיית הספריות של
Arduino ולשנות את שמן (למשל `MotorController_kaia`).

אין צורך לשנות את שורות ה-`#include` בסקיצה: Arduino מוצא ספריות לפי קובצי הכותרת שלהן, לא לפי
שמות התיקיות. לחלופין, להתקין מחדש את Arduino IDE מאפס בלי להתקין ספריות של צד שלישי, ולהשתמש
רק בספריות שמגיעות עם הקושחה.

### ההעלאה נכשלת עם "Failed to connect to ESP32: No serial data received"

ההעלאה נעצרת ב-`Connecting......`:

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

לנסות שוב, וברגע ש-`Connecting...` מופיע, להחזיק את לחצן **BOOT** של ה-ESP32 לחוץ 3–5 שניות,
ואז לשחרר. אותו דבר חל על העלאות של נתוני הסקיצה (SPIFFS). יש לוחות שלא צריכים את BOOT בכלל.

### ההעלאה נכשלת ב-Ubuntu: "No module named 'serial'"

```
Traceback (most recent call last):
  File "/home/ilia/.arduino15/packages/esp32/tools/esptool_py/4.5.1/esptool.py", line 31, in <module>
    import esptool
  ...
  File "/home/ilia/.arduino15/packages/esp32/tools/esptool_py/4.5.1/esptool/loader.py", line 30, in <module>
    import serial
ModuleNotFoundError: No module named 'serial'
exit status 1
Error compiling for board ESP32 Dev Module.
```

להתקין את pyserial (פרק 8):

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### Arduino IDE לא מזהה את פורט ה-COM של ה-ESP32

- לוודא שה-ESP32 מקבל חשמל ושנורית החשמל שלו דולקת.
- לנסות כבל USB אחר. יש כבלים **לטעינה בלבד**, בלי חוטי נתונים.
- שבב ה-USB-to-serial של ה-ESP32 יכול להתקלקל. לנסות את ה-ESP32 במחשב אחר, ו-ESP32 אחר במחשב
  הזה.

### העלאת SPIFFS נכשלת: "No port specified" או "Could not open COM3"

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

להפעיל מחדש את Arduino IDE ולנסות שוב.

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- **לסגור את ה-Serial Monitor**, הסיבה הנפוצה ביותר; הוא תופס את הפורט.
- לוודא שה-ESP32 מחובר ושפורט ה-USB הטורי שלו עובד.
- לנסות מחשב אחר, או ESP32 אחר.

### העלאת SPIFFS נכשלת: "SPIFFS_write error(-10010)"

```
SPIFFS_write error(-10010): unknown
error adding file!
```

שם של קובץ בתיקייה `data` של הסקיצה ארוך מדי. להגביל שמות ל-30 תווים לכל היותר.

### העלאת SPIFFS נכשלת: "This chip is ESP32-S3 not ESP32"

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

לבחור את הלוח הנכון ב-Arduino IDE.

### פקודת העלאת ה-SPIFFS לא מופיעה ב-Arduino IDE 2.x

Arduino IDE 2.x צריך תוסף נפרד להעלאת SPIFFS (פרק 2): להעתיק את כל התוכן של התיקייה
`.arduinoIDE` של התוסף אל `C:\Users\<your user name>\.arduinoIDE\plugins\` ולהפעיל מחדש את
ה-IDE. אם הפקודה עדיין לא מופיעה, להתקין את Arduino IDE 1.8.19 עם תוסף ה-SPIFFS שלו לצד 2.x
([forum #87](https://github.com/makerspet/support/discussions/87)).

### העלאת SPIFFS נכשלת ב-Ubuntu בלי סיבה

התוסף בונה את האימג', לא נראה שהוא מנסה להעלות, ונכשל:

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

במקום זאת, להעלות את נתוני הסקיצה ממחשב Windows. לאחד הבונים זה קרה בכל פעם עם Arduino IDE
1.8.19 ב-Ubuntu 24.04; Arduino IDE 2.x ב-Windows עבד
([forum #70](https://github.com/makerspet/support/discussions/70)).

### ה-Serial Monitor מדפיס זבל

- לקבוע את ה-Serial Monitor ל-115200 baud.
- ללחוץ על לחצן ה-EN (איפוס) של ה-ESP32. זבל מופיע לעתים קרובות מיד אחרי העלאת קושחה.

### אילו לוחות ESP32 נתמכים?

ESP32, ESP32-S3 ו-ESP32-E. לכל אחד יש קובץ תצורה מתאים בתיקיית
[data](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data) של הקושחה. הלוח שבערכה
משתמש ב-[`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml) של ברירת המחדל.

!!! warning
    תצורה של ESP32-S3 על ESP32 רגיל (או להפך) יכולה לגרום ללוח לעלות שוב ושוב למצב הגדרת WiFi
    (מצב AP): התצורות משתמשות ב-GPIO שונה ללחצן האיפוס, כך שהלחצן נראה לחוץ כל הזמן.

## B.5 WiFi וחיבור למחשב ה-ROS 2

### מה נורית הפעילות של ה-ESP32 מספרת

| נורית | משמעות |
|---|---|
| דולקת ברציפות | מצב AP: ה-ESP32 מפעיל נקודה חמה (hotspot) משלו בשם `KAIA.AI` לצורך ההגדרה |
| מהבהבת לאט, פעם בשנייה | מתחבר לרשת ה-WiFi |
| מהבהבת לאט מאוד, פעם ב-20 שניות | מחובר ל-WiFi, מתחבר למחשב ה-ROS 2 |
| מהבהבת מהר | מחובר למחשב ה-ROS 2 |

### איפוס הגדרות ה-WiFi

כדי להזין מחדש את שם רשת ה-WiFi והסיסמה, או את כתובת ה-IP של המחשב:

1. לספק חשמל ל-ESP32 (USB או סוללה).
2. ללחוץ על לחצן האיפוס (EN) של ה-ESP32.
3. תוך שנייה אחת, ללחוץ ולהחזיק את BOOT. הנורית מהבהבת מהר מאוד.
4. להמשיך להחזיק את BOOT עד שהנורית דולקת ברציפות.
5. לשחרר את BOOT. ה-ESP32 מופעל מחדש במצב AP (הגדרת WiFi).
6. לחבר את הטלפון או המחשב לרשת ה-WiFi `KAIA.AI`, לפתוח את `http://192.168.4.1`, להזין את
   ההגדרות וללחוץ על **Connect**. Connect שומר את ההגדרות ומפעיל מחדש את ה-ESP32; אין לחצן Save.

!!! tip
    כשמחוברים ל-`KAIA.AI`, אפשר לבדוק מה ה-ESP32 שמר בכתובות
    `http://192.168.4.1/network.yaml` (הגדרות ה-WiFi) ו-`http://192.168.4.1/config.yaml`
    (תצורת הלוח) ([forum #93](https://github.com/makerspet/support/discussions/93)).

### ה-ESP32 לא מתחבר ל-WiFi

- לבדוק את שם רשת ה-WiFi והסיסמה שהוזנו.
- רשת ה-WiFi חייבת להיות **2.4 GHz**; ה-ESP32 לא תומך ב-5 GHz.
- ללחוץ על לחצן האיפוס (EN) של ה-ESP32. זה עוזר לעתים קרובות אם ה-WiFi מוגדר נכון.
- לוודא שהועלה קובץ `config.yaml` הנכון ללוח (פירוט בסעיף הבא).
- לאפס את הגדרות ה-WiFi (למעלה) ולהזין את ההגדרות מחדש.

### ה-ESP32 תמיד נכנס להגדרת WiFi: "BOOT button pressed"

ה-ESP32 אף פעם לא מצטרף לרשת ה-WiFi. במקום זאת, בכל הפעלה ה-Serial Monitor מראה שלחצן BOOT לחוץ,
וה-ESP32 מפעיל את הנקודה החמה `KAIA.AI` להגדרה, למרות שאף אחד לא נוגע בלחצן:

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

לחצן BOOT כמעט בוודאות תקין. בנתוני הסקיצה נמצא `config.yaml` שגוי ללוח. הלוחות שהקושחה תומכת
בהם משתמשים בפיני GPIO שונים ללחצן BOOT. תצורה שנכתבה ללוח אחר מצביעה על פין שהלוח לא משתמש בו,
והקושחה קוראת את הפין הזה כלחצן לחוץ.

הפתרון: להעלות כנתוני הסקיצה את התצורה שמתאימה ללוח (פרק 3). עבור לוח הבקרה Maker's Pet BDC-30P
שבערכה, עם מודול Maker's Pet ESP32-E בעל 30 פינים, זה
[`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml) של ברירת המחדל.

### ה-ESP32 מתחבר ל-WiFi, אבל לא למחשב ה-ROS 2

ה-Serial Monitor ממשיך להדפיס `Connecting to Micro-ROS agent ...` בלי `success`.

- לוודא שהקונטיינר `kaiaai/kaiaai:iron` רץ ושבתוכו הופעלה הפקודה
  `ros2 launch kaiaai_bringup physical.launch.py`.
- לוודא שהרובוט והמחשב נמצאים באותה רשת WiFi מקומית.
- רשתות WiFi בבתי קפה, במסעדות ובאוניברסיטאות חוסמות לעתים קרובות תקשורת בין מכשירים (בידוד
  לקוחות, "client isolation"). לבדוק עם נקודה חמה של טלפון
  ([forum #69](https://github.com/makerspet/support/discussions/69)).
- לוודא שחומת האש של המחשב מקבלת חיבורים מקומיים נכנסים.
- לנסות לכבות את האנטי-וירוס. (Avast התחיל לחסום את הפורטים האלה בדצמבר 2025.)
- לבדוק אם כתובת ה-IP של המחשב השתנתה. אם כן, לאפס את הגדרות ה-WiFi ולהזין את הכתובת
  החדשה.

- כמוצא אחרון, לקשור את הפורטים המפורסמים לכתובת ה-IPv4 של המחשב בפקודת ה-`docker run`. זה
  פתר את הבעיה למשתמש Windows שהצליח לעשות ping לרובוט
  ([forum #93](https://github.com/makerspet/support/discussions/93)):

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### שגיאות CRC תכופות או "message(s) lost"

שורות `RESULT_CRC_ERROR` ו-`N message(s) lost` תכופות בפלט של ROS 2 (ותקיעות "queue full"
ב-RViz) כמעט תמיד מעידות על חבילות WiFi שאבדו, לא על תקלה ב-LiDAR.

- לשמור את הרובוט ואת המחשב קרוב לנתב ה-WiFi.
- להשתמש ברשת 2.4 GHz ייעודית, ולהימנע משימוש כבד ב-WiFi בזמן שהרובוט פועל: הזרמת וידאו, הורדות
  גדולות, סנכרון ענן (למשל OneDrive).
- לבדוק שלמחשב לא חסרים מעבד או זיכרון, ושהסוללה לא חלשה.
- להרחיק את אנטנת ה-PCB של ה-ESP32 כמה סנטימטרים מנחושת ומלוחות אחרים, מעליה ומתחתיה, כשקצה
  האנטנה/USB פונה החוצה. לא לדחוס את ה-ESP32 בין ה-LiDAR ללוח הראשי. עדיף מודול שהאנטנה שלו
  בולטת מעבר לקצה הלוח.
- אם זה קורה רק ברובוט אחד, לנסות ESP32 שידוע שהוא תקין. יש מודולים שמשדרים גרוע
  ([forum #47](https://github.com/makerspet/support/discussions/47)).

### שגיאות Micro-ROS ב-Serial Monitor

```
rmw_uros_sync_session() error 1
OK
UTC time Thu Jan  1 00:00:06 1970
rclc_node_init_default(pet) error 1
addROSParams() error 1
...
rclc_executor_spin_some() error 1
rcl_publish(telem_msg) error 300
rclc_executor_spin_some() error 1
...
```

ללחוץ על לחצן האיפוס (EN) של ה-ESP32.

## B.6 Docker ו-ROS 2 במחשב

### `docker run` או `docker pull` נכשלים: "error during connect"

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

מנוע Docker לא רץ. להפעיל את Docker Desktop ולנסות שוב.

### `docker run` נכשל: "Ports are not available"

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

להפעיל מחדש את מחשב ה-Windows.

### `docker run` נכשל: שם הקונטיינר "/makerspet" כבר בשימוש

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

קונטיינר `makerspet` עדיין רץ מהפעם הקודמת. לעצור אותו ולהריץ שוב את `docker run`:

```
docker container stop makerspet
```

כדי להימנע מזה, בסיום העבודה לצאת מכל המעטפות של הקונטיינר במקום פשוט לסגור את חלון
ה-PowerShell.

### RViz או ממשק גרפי אחר לא עולה: "could not connect to display"

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

ב-Windows, להפעיל את שרת ה-X לפני הפעלת ממשק גרפי כלשהו. ב-Ubuntu, לבדוק שהופעלה פקודת
ה-`docker run` של Ubuntu (פרק 8), ולא זו של Windows.

### X11 לא מצליח לעבוד: הצגת הממשקים הגרפיים דרך VNC

להשתמש ב-VNC (למשל במקום XQuartz ב-Mac); TigerVNC ו-Xfce נמצאים באימג'. להפעיל את הקונטיינר ואת
שרת ה-VNC, ואז לכוון תוכנת צפייה ב-VNC אל `localhost:5901`:

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### פקודת ROS 2 לא מסתיימת גם אחרי Ctrl-C

מחלון Bash אחר בקונטיינר, להציג את רשימת התהליכים עם `ps -al` ולעצור עם `kill` את תהליכי
ה-`ros2` וה-`python3` התקועים לפי ה-PID (כאן 334 ו-272):

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### ההתקנה של WSL2 ב-Windows נכשלת

לפעול לפי [הוראות ההתקנה של WSL](https://learn.microsoft.com/en-us/windows/wsl/install) של Microsoft
ו[דף פתרון התקלות של WSL](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting).
כמוצא אחרון, להריץ Ubuntu במכונה וירטואלית (נספח A); ROS 2 יעבוד באיטיות.

### איך לשמור את השינויים כשמפעילים מחדש את הקונטיינר?

קונטיינר חדש מהאימג' מאבד שינויים שנעשו בתוך הקונטיינר הקודם. לבצע commit לקונטיינר הרץ לתוך
האימג'; כדי לגבות אותו מחוץ למחשב, לדחוף (push) אותו למאגר Docker Hub פרטי:

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

עבור האימג' של Jazzy, להשתמש ב-`kaiaai/kaiaai:jazzy`.

!!! warning
    לא לבצע commit ולא לפרסם אימג' שמכיל סודות, כמו פרטי ההתחברות ל-WiFi.


### הפעלת יותר מרובוט אחד ממחשב אחד

הכי פשוט: קונטיינר Docker אחד לכל רובוט, כל אחד עם `--name` ופורט UDP משלו במארח. בהגדרות
ה-WiFi של כל רובוט, לכוון אותו לפורט שלו:

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

להפרדה אמיתית של topics ב-namespaces, לערוך את קובצי ה-YAML שב-`/ros_ws/src/makerspet_mini/config` (למשל
[`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml)), בסגנון
Turtlebot3. עם האימג' של Jazzy, כל קונטיינר מקבל רשת משלו, כך שאין צורך ב-`--ipc=host`.

### הרצת צד ה-ROS 2 על Raspberry Pi (ARM64)

האימג' של Docker מיועד ל-x86-64 בלבד, לכן על לוח ARM64 כמו Raspberry Pi, להתקין את ROS 2 ישירות:

1. להתקין Ubuntu 22.04 על ה-Pi.
2. להתקין את ROS 2 Iron עם
   [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh)
   (או לפי ההוראות הרשמיות של ROS 2 Iron ל-Ubuntu).
3. להתקין את התוספים של Kaia.ai עם
   [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh).

עבור ROS 2 Jazzy, להשתמש ב-Ubuntu 24.04 עם
[`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh)
ו-[`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh).

!!! note
    על הרובוט שבערכה אין Raspberry Pi; ה-Pi רק מחליף את המחשב.

## B.7 LiDAR

לבדוק לפי הסדר: ה-LiDAR מסתובב, ה-ESP32 קולט את הנתונים שלו, הנתונים מגיעים ל-ROS 2.

### ה-LiDAR לא מסתובב

ה-LiDAR אמור להתחיל להסתובב ברגע שהרובוט מתחבר למחשב ה-ROS 2. אם זה לא קורה:

- לבדוק את החיווט של ה-LiDAR.
- לבדוק שהדגם מופיע ב[רשימת דגמי ה-LiDAR הנתמכים](https://github.com/kaiaai/kaiaai).
- לוודא שגם הקושחה וגם ROS 2 מוגדרים לדגם הזה (פירוט בהמשך). בשניהם ברירת המחדל היא
  LDROBOT LD14P.

### בדיקה שה-ESP32 קולט את נתוני ה-LiDAR

כשה-LiDAR מסתובב, לעקוב אחרי הטלמטריה ב-Serial Monitor. **ה-LiDAR RPM חייב להיות שונה מאפס:**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

`LiDAR RPM 0.00` אומר שה-ESP32 לא מקבל נתונים מה-LiDAR. לבדוק את החיווט ואת הגדרת הדגם.

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    דגמים שנראים דומים לא בהכרח תואמים. בונה עם LDROBOT LD14 (לא LD14P) קיבל
    `LiDAR RPM 0.00` ולא ראה סריקה ב-RViz; LD14P פתר את הבעיה
    ([forum #62](https://github.com/makerspet/support/discussions/62)).

### בדיקה שנתוני ה-LiDAR מגיעים ל-ROS 2

להפעיל את RViz:

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

אמורות להופיע נקודות LiDAR חיות. אם לא, לקרוא את הפלט בטרמינל של ROS 2:

- לבדוק את דגם ה-LiDAR המודפס (`LDS model ...`). אם הוא לא הדגם שמותקן, צד ה-ROS 2 מוגדר לא נכון
  (פירוט בהמשך).
- לחפש שגיאות CRC ושורות "message(s) lost". WiFi לא אמין גורם להן (B.5), וגם דגם LiDAR שגוי
  בתצורת ה-ROS 2.

![דגם ה-LiDAR הצפוי מודפס; "message(s) lost" פירושו חבילות WiFi שאבדו. מתוך forum #25.](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### שימוש ב-LiDAR אחר מ-LD14P

לשנות את הדגם ב**שני** מקומות:

1. **בקושחה.** בסעיף `lidar:` של `config.yaml`, להפוך להערה כל שורת `model:` חוץ מזו של הדגם
   שמותקן, ואז להעלות שוב את נתוני הסקיצה. באתחול, ה-Serial Monitor אמור להדפיס `LIDAR model`
   ואת הדגם.
2. **ב-ROS 2.** בקונטיינר, לקבוע את `lidar_model` בקובץ `/ros_ws/src/makerspet_mini/config/telem.yaml`
   (למשל `3IROBOTIX-DELTA-2G`). לבצע commit לקונטיינר כדי לשמור את השינוי (B.6).

([forum #25](https://github.com/makerspet/support/discussions/25).) מדריכי חיווט (באנגלית):

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![Delta-2G מחובר לפורט ה-LiDAR של BDC-30P. מתוך forum #25.](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![פינאוט המחבר של LDS02RR. מתוך forum #45.](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    יציאת ה-TX של Delta-2G מוציאה 5 V, לא 3.3 V. אפשר לחבר נגד (100 Ω עד 10 kΩ) בטור ל-TX
    ([forum #25](https://github.com/makerspet/support/discussions/25)).

### מתאם DIY זול יותר ל-LDS02RR

אם המשלוח של המתאם הרשמי ל-LDS02RR יקר מדי, אפשר להניע את מנוע ה-LiDAR עם TB6612FNG שמחווט לפי
[השרטוט של LDS02RR-ADPT-V030](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf).
מיקום המחבר מופיע בתמונות המוצר (ובפינאוט שלמעלה, מתוך
[forum #45](https://github.com/makerspet/support/discussions/45)), כך שאין צורך לפתוח את המארז.
קובצי הייצור (CAM/CPL) של המתאם כבר לא מתפרסמים.

### אילו פינים של ה-ESP32 ל-UART של ה-LiDAR? (ESP32-S3, WROVER)

- **ESP32-S3:** פורט טורי חומרתי 1 על GPIO17 (TX) ו-GPIO18 (RX).
- **ESP32-WROVER:** GPIO16 ו-GPIO17 שמורים ל-PSRAM. להעביר את ה-TX/RX של ה-LiDAR ל-GPIO32/33.

אם ה-LiDAR נכבה לפני שהגיע למהירות (שגיאת RPM של המנוע), להגדיל את `scan_rpm_err_thresh` כדי
לתת לו זמן להאיץ.

## B.8 מיפוי וניווט

### קודם להכין את המקום

- לחסום (למשל בקרטון) עצמים שה-LiDAR לא מזהה: עצמים שחורים (לא מחזירי אור) ושקופים, עצמים מתחת
  למישור הלייזר, עצמים דקים מאוד כמו רשת דלילה ועדינה, מראות ועצמים מחזירי אור במיוחד, ועצמים
  שמוארים באור עשיר בתת-אדום קרוב (אור שמש, נורות ליבון).
- הרובוט לא יכול לנסוע על שטיח עבה או על ספים גבוהים מכ-5 mm (1/5″).
- לשמור על סביבה קבועה בזמן המיפוי; לא לפתוח ולא לסגור דלתות.
- לפנות עומס, ולהשאיר הרבה מקום בין מכשולים.
- לחסום רמפות. רצפה משופעת מטה את מישור הלייזר של ה-LiDAR ומשבשת את המפה.

### שגיאות "Goal Failed"

הרובוט לא מוצא מסלול בטוח, בדרך כלל כי המכשולים קרובים מדי זה לזה. הוא מסרב למסלול שעובר קרוב
מדי למכשול, גם בלי לגעת בו.

- לוודא שהמפה נקייה.
- להוציא מכשולים, ולהשאיר הרבה מקום בין אלה שנשארו.

![מפה נקייה.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

גם מחשב איטי יכול להכשיל את הניווט. שגיאות כמו
`Transform data too old when converting from odom to map` אומרות שעיבוד האודומטריה לקח יותר מדי
זמן. לסגור תוכניות כבדות, או להשתמש במחשב מהיר יותר.

המהירות, רדיוס הניפוח (inflation radius, המרחק שהרובוט שומר ממכשולים) והגדרות נוספות נמצאים
ב-`/ros_ws/src/makerspet_mini/config/navigation.yaml` בקונטיינר
([ב-GitHub](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml)).
לכוונון, לחפש "ROS2 Nav2 tuning"; מי שמוצא ערכים טובים יותר, אשמח אם ישתף אותם בפורום.

!!! note
    אם גודל הרובוט שונה (בנייה עצמית), לעדכן אותו ב-`config.yaml` של הקושחה, ב-URDF ואולי גם
    ב-`navigation.yaml`
    ([forum #60](https://github.com/makerspet/support/discussions/60)).

### המפה מעוותת או נטויה

למפות לאט, גם בנסיעה ישרה וגם בפניות; תנועה מהירה גורמת ל-SLAM לעוות את המפה מאוד. קודם לבדוק
את החיישנים עם `ros2 launch kaiaai_bringup monitor_robot.launch.py`, ואז למפות בנסיעה עם teleop.
להתחיל בחדר פשוט (מכשול מרכזי אחד).

אם המפה מתעוותת דווקא כשהרובוט נוסע, לבדוק גם את כיול האנקודרים (הסעיף הבא).

### המפה מתעוותת, או שהרובוט נוסע אל מחוץ למפה (כיול האנקודרים)

כנראה מהירות הגלגלים בפועל לא תואמת את המהירות שנשלחה בפקודה, בדרך כלל כי ה-PPR של האנקודר
(פולסים לסיבוב) ב-`config.yaml` שגוי.

1. לקרוא את הערכים החיים:

        ros2 param get /pet motor.encoder.ppr

    שימושיים גם: `motor.left.encoder.now`, `motor.right.encoder.now`, `motor.left.rpm.now`,
    `motor.right.rpm.now`, `base.wheel.diameter` ו-`base.wheel.track`.

2. לספור את פעימות האנקודר בסיבוב מלא אחד של הגלגל ולחלק ב-4. הקושחה מכפילה את ה-PPR שהוגדר
   ב-4 בגלל קצוות ה-quadrature, לכן יש להזין את הערך של 1×.
3. לקבוע את ה-PPR הנכון ו-Max RPM שהמנוע באמת מגיע אליו, ואז להעלות שוב את נתוני הסקיצה.


### הסריקה או המפה מחליקות הצידה כשהרובוט נוסע ישר

אם הסריקה או המפה מחליקות יחד עם הרובוט בנסיעה ישרה, אבל הפניות נראות תקינות (והאודומטריה
מכוילת), ה-LiDAR מורכב מסובב ביחס למסגרת ה-URDF שלו. להוסיף את היסט ה-yaw המתאים ל-`rpy` של
מפרק הלייזר; ל-LiDAR שמורכב הפוך ב-180 מעלות, להוסיף 3.14 rad.

### הרובוט נוסע לאט מדי בזמן ניווט

את מהירות הניווט קובע הבקר של Nav2, לא teleop. ב-`navigation.yaml`, בסעיף `controller_server`,
תחת `FollowPath`:

- `max_vel_x`: מהירות מרבית קדימה ב-m/s (ברירת מחדל 0.22), ההגדרה העיקרית. להעלות בהדרגה, למשל
  ל-0.30, ולקבוע את `max_speed_xy` לאותו ערך.
- `max_vel_theta`: מהירות סיבוב מרבית ב-rad/s (ברירת מחדל 1.0).
- `acc_lim_x` ו-`acc_lim_theta`: אפשר להעלות גם אותם כדי להגיע למהירות היעד מהר יותר.

[`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml)
מציין את מגבלת ההנעה כ-`max_lin_vel: 0.4` m/s ו-`max_ang_vel: 7.72` rad/s (למנוע של 200 RPM,
מופחת ל-90%), לכן כדאי להשאיר את `max_vel_x` הרבה מתחת ל-0.4. מהירות גבוהה יותר משאירה למתכנן
פחות זמן להגיב, לכן להעלות ערכים בצעדים קטנים ולבדוק.

אחרי העריכה, להפעיל מחדש את ה-launch של הניווט. כדי לשמור את השינוי, לבצע commit לקונטיינר עם
התג של האימג' שרץ:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### הרובוט משמיע קול דפיקות

אם החלקים הודפסו בתלת-ממד, לקבוע בסלייסר את **Seam Position** ל-**Random** עבור הגלגלת, אחרת
התפר יכול לגרום לה לדפוק. לעשות אותו דבר עבור הגלגלים, אחרת הרובוט עלול להתנדנד מעט
(נספח D).

## B.9 פלט Serial Monitor לדוגמה

### אתחול תקין: מחובר ל-WiFi ולמחשב ה-ROS 2

רובוט תקין אחרי איפוס (בלי שורות ה-boot ROM):

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
Board model BDC-30P, version v1.1.0, manufacturer makerspet.com
LIDAR model LDROBOT LD14P
LIDAR RX buffer size 1024, baud rate 230400
Battery ADC attenuation 7.00, voltage 0.99V
Motor driver type IN1_IN2; motor encoder type AB_QUAD
Motor Max RPM 180.00; encoder PPR 1035.00 TPR 4140.00

Connecting to WiFi NETGEAR48 ... connected, IP 192.168.1.5
Connecting to Micro-ROS agent 192.168.1.113 ... success
Syncing time ... OK
UTC time Tue Feb 11 23:02:53 2025
micro-ROS client key 0xDD9181CC; ROS2 node /pet
Micro-ROS initialized
LiDAR info Model: LDROBOT LD14P
startLIDAR() result: OK

Telem avg 106 max 5667ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

הפלט הזה צולם עם חשמל מ-USB והסוללה כבויה, ולכן המתח כ-1 V וה-LiDAR RPM אפס. כשהסוללה דולקת,
צפויים מתח הסוללה ו-LiDAR RPM שונה מאפס (B.7).

המקום שבו הפלט נעצר מראה איפה לחפש:

- נעצר ב-`Setting up WiFi KAIA.AI; browse to http://192.168.4.1`: מצב הגדרת WiFi. להתחבר
  ל-`KAIA.AI` ולהגדיר (B.5).
- חוזר על `Connecting to WiFi ...`: לעיין בסעיף "ה-ESP32 לא מתחבר ל-WiFi" (B.5).
- חוזר על `Connecting to Micro-ROS agent ...`: לעיין בסעיף "ה-ESP32 מתחבר ל-WiFi, אבל לא למחשב ה-ROS 2"
  (B.5).

### הקושחה הועלתה, אבל אין נתוני סקיצה

ה-ESP32-E שבערכה מדפיס:

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

להעלות את נתוני הסקיצה (פרק 3).
