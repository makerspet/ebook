# 2. התקנת התוכנה במחשב Windows

וידאו (באנגלית): [Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

לפרק הזה שני חלקים. בחלק הראשון מתקינים את Arduino IDE עם כלי הפיתוח של ESP32 ואת קושחת הרובוט,
ובודקים שהקושחה מתקמפלת. בחלק השני מתקינים את הצד של המחשב, שמפעיל את הרובוט: ROS2 רץ על
Linux, ולכן מוסיפים WSL2, Docker Desktop, שרת X (כדי לראות תוכנות גרפיות של Linux) ו-PowerShell,
ואז מורידים את האימג' של תוכנת הרובוט.

צריך מחשב עם Windows 10 (או חדש יותר), לפחות 8 GB של RAM וחיבור לאינטרנט, אבל לא את הרובוט.
צפויות הורדות גדולות וכמה הפעלות מחדש.

!!! note
    ב-Ubuntu Linux, לדלג במקום זאת לפרק 8. לסימולציה בלבד (פרק 6), לדלג על החלק של Arduino:
    להתקין WSL2, Docker Desktop, שרת X ו-PowerShell, ולהוריד את האימג' של Docker.

!!! tip "איזו גרסה של Arduino IDE?"
    גם Arduino IDE 2.x וגם 1.8.19 עובדות. אני ממליץ על **1.8.19**: היא בדוקה ומוכחת, וגם קפואה,
    כך שהיא לא תשתנה פתאום, ואילו 2.x עשתה לי כמה כאבי ראש. הפרק מתאר קודם את 2.x, ואחר כך את
    [1.8.19](#if-you-prefer-arduino-ide-1-8-19).

## התקנת Arduino IDE 2

1. באתר arduino.cc, לפתוח את **Software**, ותחת **Arduino IDE 2.x** להוריד את האפשרות הראשונה של
   **Windows** (Win 10 and newer, 64 bits). בסרטון השתמשתי ב-Arduino IDE 2.3.4.
   ![אפשרויות ההורדה של Arduino IDE 2.](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. להריץ את תוכנית ההתקנה, לאשר את ברירות המחדל ולהפעיל את ה-IDE. אם חומת האש של Windows שואלת,
   ללחוץ על **Allow**.

## הוספת כלי הפיתוח של Espressif ל-ESP32

המוח של הרובוט הוא ESP32, ולכן ה-IDE צריך את המהדר ואת ה-SDK של Espressif ל-ESP32.

1. לעבור אל **File → Preferences**. בשדה **Additional boards manager URLs**, להדביק את הכתובת הזו
   וללחוץ על **OK**:

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences: להדביק את הכתובת של Espressif וללחוץ על OK.](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. לעבור אל **Tools → Board → Boards Manager**.
3. לחפש `Espressif`. עבור **esp32 by Espressif Systems**, לבחור בגרסה **2.0.17**, לא בחדשה ביותר,
   וללחוץ על **INSTALL**. אחר כך לסגור את ה-IDE.
   ![בחירה בגרסה 2.0.17.](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "מאז צילום הסרטון"
    להישאר עם חבילת הלוחות ESP32 בגרסה **2.0.17**:

    - לא **2.0.15**: ה-HardwareSerial בה שבור, כך שהקושחה מתקמפלת אבל ה-LiDAR לא מחזיר נתונים.
      2.0.16 ומעלה עובדות; מומלץ 2.0.17.
    - לא **3.x**: היא הסירה את `ledcAttachPin`/`ledcSetup`, שהקושחה משתמשת בהן.

## הורדת פרויקט הקושחה של הרובוט {: #download-the-robot-firmware-project }

1. לגלוש אל [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) וללחוץ על
   **Releases**.
   ![המאגר kaiaai/firmware; Releases נמצא מימין.](yt:IOQBNl0O_tI@1:34)
2. בגרסה האחרונה, לפתוח את **Assets** ולהוריד את **Source code (zip)**.
   ![הורדת Source code (zip).](yt:IOQBNl0O_tI@1:38)
3. לפתוח את קובץ ה-ZIP (`firmware-0.8.6.zip` בזמן כתיבת הספר) ולהיכנס לתיקיית ה-`firmware-*` שבו. יש
   בה `.arduinoIDE`, `kaiaai-esp32`, `libraries`, `tools` ועוד כמה קבצים.
   ![בתוך התיקייה firmware-*.](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. להעתיק את **כל** התוכן של התיקייה הזו לתיקיית הסקיצות של Arduino, בדרך כלל
   `Documents\Arduino`. כך מותקנים פרויקט הקושחה והגרסאות הבדוקות של הספריות שהוא צריך.
   ![להעתיק הכול לתיקיית הסקיצות.](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    תיקיית הסקיצות מופיעה בשדה **Sketchbook location** תחת **File → Preferences**. עם OneDrive,
    היא עשויה להיות בתוך OneDrive, כמו בסרטון.

## התקנת התוסף ל-Arduino IDE

התוסף `arduino-spiffs-upload` מעלה בהמשך את קובצי התצורה של הרובוט ל-ESP32.

1. בקובץ ה-ZIP, להיכנס ל-`.arduinoIDE` ואז ל-`plugins`.
2. להעתיק את כל התוכן שלה לתיקיית התוספים של Arduino IDE, וליצור אותה אם היא לא קיימת:

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    להחליף את `YourUserName` בשם המשתמש ב-Windows.

    ![להעתיק את arduino-spiffs-upload-1.1.5.vsix לתיקייה .arduinoIDE\plugins.](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## קימפול הקושחה

1. להפעיל את Arduino IDE. אם הוא מציע עדכונים לספריות או ללוחות, ללחוץ על **LATER**. גרסאות חדשות
   יותר עלולות לשבור את הקימפול.
   ![ללחוץ על LATER בהצעות העדכון.](yt:IOQBNl0O_tI@2:20)
2. לעבור אל **File → Open** ולפתוח את הסקיצה `kaiaai-esp32` מתיקיית הסקיצות.
3. ללחוץ על בורר הלוחות, לבחור **Select other board and port**, לחפש `doit`, לבחור
   **DOIT ESP32 DEVKIT V1** וללחוץ על **OK**. לקימפול לא צריך פורט.
   ![בחירה ב-DOIT ESP32 DEVKIT V1.](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. ללחוץ על **Verify** (סימן ה-V). הקימפול יכול לקחת כמה דקות, והוא אמור להסתיים בלי שגיאות ועם
   סיכום של צריכת הזיכרון.
   ![הקושחה התקמפלה.](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "מאז צילום הסרטון"
    ה-Library Manager של Arduino IDE 2.x עלול להחליף בשקט את הספריות המצורפות `MotorController`
    ו-`PID` בספריות באותו שם של מחברים אחרים, ולגרום לשגיאות כמו
    `use of deleted function MotorController()` או `ledcAttachPin was not declared`. כדי למנוע את
    זה, לשנות את השמות של ספריות kaiaai בתיקייה `Documents\Arduino\libraries` (למשל
    ל-`MotorController_kaia`).

!!! tip "שגיאת קימפול: `#error This code runs on ESP32`"
    לא נבחר לוח ESP32. לבחור אותו כמו בשלב 3. אם לא מופיעים לוחות ESP32 ברשימה, קודם להוסיף את
    כלי הפיתוח של Espressif.

## למי שמעדיף את Arduino IDE 1.8.19 {: #if-you-prefer-arduino-ide-1-8-19 }

הסעיף הזה בא במקום IDE 2; אחרת, לדלג אל [התקנת WSL2 ב-Windows](#install-windows-wsl2).

1. בדף **Software** באתר arduino.cc, תחת **Legacy IDE (1.8.X)**, להוריד את **Arduino IDE 1.8.19**
   ל-Windows (Win 7 and newer). להתקין ולהפעיל.
   ![Arduino IDE 1.8.19 בחלק Legacy IDE.](yt:IOQBNl0O_tI@2:56)
2. ב-**File → Preferences**, להדביק את אותה כתובת של Espressif בשדה **Additional Boards Manager URLs**.
   ב-**Tools → Board → Boards Manager**, לחפש `esp32`, לבחור בגרסה **2.0.17** של
   **esp32 by Espressif Systems** וללחוץ על **Install**.

<div class="pair" markdown="1">
![File → Preferences ב-IDE 1.8.19.](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager: esp32 2.0.17.](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. להעתיק את פרויקט הקושחה אל `Documents\Arduino` כמו בסעיף
   [הורדת פרויקט הקושחה של הרובוט](#download-the-robot-firmware-project). ב-IDE 1.8.19,
   התיקייה `tools` שהועתקה מוסיפה את **Tools → ESP32 Sketch Data Upload**; לדלג על שלב התוסף.
4. לעבור אל **File → Open** ולפתוח את `Documents\Arduino\kaiaai-esp32`.
5. לעבור אל **Tools → Board → ESP32 Arduino** ולבחור **ESP32 Dev Module**.
   ![בחירה ב-ESP32 Dev Module.](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. ללחוץ על **Verify**. זה יכול לקחת כמה דקות, ואמור להסתיים בלי שגיאות.
   ![קימפול ב-Arduino IDE 1.8.19.](yt:IOQBNl0O_tI@4:16)

## התקנת WSL2 ב-Windows {: #install-windows-wsl2 }

ROS2, התוכנה שמפעילה את הרובוט, רצה על Linux. WSL2 (Windows Subsystem for Linux) מריץ Linux על
מחשב ה-Windows.

1. ללחוץ על **Start**, להקליד `cmd`, ובפריט **Command Prompt** לבחור **Run as administrator**.
   ![הפעלת Command Prompt כמנהל מערכת.](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. להריץ את הפקודה הזו ולחכות עד שהיא מדווחת על הצלחה:

    ```
    wsl --install --no-distribution
    ```

    ![WSL2 הותקן; צריך להפעיל מחדש כדי לסיים.](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. להפעיל מחדש את המחשב.

!!! update "מאז צילום הסרטון"
    אם ההתקנה של WSL2 נכשלת, לפעול לפי הוראות ההתקנה ופתרון התקלות של WSL מבית Microsoft באתר
    learn.microsoft.com. כמוצא אחרון, אפשר להריץ Ubuntu במכונה וירטואלית (נספח A), אם כי מניסיוני
    זה גורם ל-ROS2 לפעול באיטיות.

## התקנת Docker Desktop

Docker מתקין ומריץ אוסף גדול של תוכנות רובוטיקה בבת אחת.

1. לגלוש אל docs.docker.com/desktop/install/windows-install/ ולהוריד את
   **Docker Desktop for Windows - x86_64** (למחשב Intel או AMD רגיל).
   ![הורדת תוכנית ההתקנה x86_64.](yt:IOQBNl0O_tI@4:54)
2. להריץ את `Docker Desktop Installer.exe`, להשאיר את **Add shortcut to desktop** מסומן וללחוץ על **OK**.
3. במסך **Installation succeeded**, ללחוץ על **Close and restart**.
   ![ללחוץ על Close and restart.](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    Docker Desktop חינמי לשימוש אישי; שימוש מסחרי בארגונים גדולים דורש מינוי בתשלום.

## התקנת שרת X

שרת X מציג את הממשק הגרפי של תוכנת הרובוט מ-Linux, למשל את תצוגת המפה, על שולחן העבודה של
Windows. בסרטון משתמשים ב-VcXsrv.

1. לגלוש אל [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/) וללחוץ על
   **Download**.
   ![הורדת VcXsrv מ-SourceForge.](yt:IOQBNl0O_tI@5:34)
2. להריץ את תוכנית ההתקנה של `vcxsrv` עם הרכיבים והתיקייה שבברירת המחדל.

## הפעלת Docker Desktop ושרת X

1. להפעיל את **Docker Desktop** מהסמל שלו בשולחן העבודה. לא צריך חשבון: ללחוץ על **Skip** במסך
   ההתחברות ובסקר. אחרי ש-Docker Engine עלה, לסגור את החלון; המנוע ממשיך לרוץ.

![הפעלת Docker Engine.](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. להפעיל את **XLaunch** משולחן העבודה. במסך **Display settings**, לקבוע את **Display number**
   ל-`0` (אפס), להשאיר את **Multiple windows** וללחוץ על **Next**. לאשר את שאר ברירות המחדל וללחוץ
   על **Finish**.
   ![לקבוע את Display number ל-0.](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    להפעיל את שרת X אחרי כל הפעלה מחדש של המחשב, לפני שמפעילים ממשק גרפי כלשהו של הרובוט. אם RViz
    או ממשק גרפי אחר של ROS2 מדווח `could not connect to display`, שרת X לא רץ.

## התקנת PowerShell

את פקודות ה-Docker של הרובוט מקלידים ב-PowerShell.

1. לגלוש אל [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell) וללחוץ על
   **Releases**.
   ![פתיחת הגרסאות של PowerShell.](yt:IOQBNl0O_tI@6:22)
2. ב-**Assets** של הגרסה האחרונה, להוריד את `PowerShell-<version>-win-x64.exe` (בסרטון,
   `PowerShell-7.5.0-win-x64.exe`).
   ![הורדת הקובץ win-x64.exe.](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. להריץ את תוכנית ההתקנה.
4. ללחוץ על **Start**, להקליד `powershell` ולהפעיל את **PowerShell 7 (x64)**. להצמיד אותו לשורת המשימות.
   ![PowerShell 7 (x64), לא Windows PowerShell הישן.](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## הורדת האימג' של תוכנת הרובוט

1. לוודא ש-Docker Desktop רץ.
2. ב-PowerShell, להקליד:

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![docker pull ב-PowerShell.](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. האימג' גדול. בסיום, PowerShell מציג
   `Status: Downloaded newer image for kaiaai/kaiaai:iron`.
   ![האימג' הורד.](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "`docker pull` נכשל עם `error during connect`"
    שגיאה כזו:

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    פירושה שמנוע ה-Docker לא רץ. להפעיל את Docker Desktop, לחכות שהמנוע יעלה ולנסות שוב.

!!! update "מאז צילום הסרטון"
    יש גם אימג' של ROS2 Jazzy, `kaiaai/kaiaai:jazzy`. הספר הזה משתמש באימג' של Iron,
    `kaiaai/kaiaai:iron`.

התוכנה מותקנת. בשלב הבא מעלים את הקושחה ומפעילים את הרובוט בפעם הראשונה.
