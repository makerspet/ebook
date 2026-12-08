# 3. העלאת הקושחה והפעלה ראשונה של הרובוט

וידאו (באנגלית): [Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

בפרק הזה מעלים ל-ESP32 את הקושחה ואת התצורה שלה ("נתוני הסקיצה"), מחברים את הרובוט לרשת ה-WiFi
ומפעילים את תוכנת ROS2 במחשב. בסוף מסובבים את הגלגלים מהמקלדת ורואים נתוני LiDAR חיים.

צריך את הרובוט המורכב (פרק 1) ואת התוכנה במחשב מפרק 2. כדאי להקצות כ-30 דקות.

## העלאת הקושחה

השלבים האלה מתייחסים ל-Arduino IDE 2.x. עם IDE 1.8.19, יש לפעול לפי
[עבודה עם Arduino IDE 1.8.19](#ide1-upload) בהמשך; רק התפריטים שונים.

1. לפתוח את הסקיצה `kaiaai-esp32`. אם ה-IDE מציע עדכונים לספריות או ללוחות, ללחוץ על **LATER**.

   ![לסגור את חלונות העדכון. לא לעדכן.](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. לחבר את ה-ESP32 למחשב בכבל USB, כשמתג ההפעלה של הלוח במצב **כבוי**.

   ![לחבר את כבל ה-USB ל-ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. בבורר הלוחות, לבחור **DOIT ESP32 DEVKIT V1** ואת פורט ה-COM (`COM3` בסרטון).

   ![בחירת הלוח ופורט ה-COM.](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. ללחוץ על **Upload** (החץ ימינה). הקימפול הראשון לוקח זמן.
5. כשבפלט מופיע `Connecting....`, ללחוץ על **BOOT** ולהחזיק 3 עד 5 שניות כדי להעביר את ה-ESP32
   למצב הורדה.

   <div class="pair" markdown="1">
   ![ההעלאה מתחילה להתחבר…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…עכשיו ללחוץ על BOOT למשך 3–5 שניות.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "מאז צילום הסרטון"
    בחלק מלוחות ה-ESP32 לא צריך ללחוץ על BOOT; אם ההעלאה מצליחה בלי זה, הכול בסדר. אם היא נכשלת
    עם `Failed to connect to ESP32: No serial data received`, לנסות שוב וללחוץ על BOOT מיד כשמופיע
    `Connecting...`.

6. לוודא שההעלאה הצליחה: הפלט מסתיים ב-`Hash of data verified.`
   וב-`Hard resetting via RTS pin...`.

   ![העלאת הקושחה הצליחה.](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. לפתוח את **Tools → Serial Monitor** במהירות **115200 baud** וללחוץ על לחצן האיפוס **EN** של ה-ESP32.

   ![ללחוץ על לחצן האיפוס (EN) של ה-ESP32.](frames/press_esp32_reset.jpg)

8. ה-ESP32 עולה ומבקש נתוני סקיצה, כצפוי:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![ה-ESP32 מבקש נתוני סקיצה.](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## העלאת נתוני הסקיצה

נתוני הסקיצה הם קובץ התצורה של הרובוט, `config.yaml`, ועוד דף האינטרנט להגדרת ה-WiFi. הם נשמרים
באזור נפרד בזיכרון הפלאש (SPIFFS), ולכן מעלים אותם בנפרד.

1. **לסגור את ה-Serial Monitor**; הוא תופס את פורט ה-COM, וההעלאה תיכשל.
2. לפתוח את **Sketch → Show Sketch Folder** ולהיכנס לתיקייה `data`. יש בה את `config.yaml`,
   שהקושחה טוענת בהדלקה, קובצי תצורה לחומרה אחרת, `favicon.png` ו-`index.html`.

   ![התיקייה data.](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. למחוק את כל קובצי ה-`.yaml` **חוץ** מ-`config_mini_bdc_30p.yaml`, התצורה של BLD-120MM-PACK
   עם הלוח BDC-30P. להשאיר את `favicon.png` ואת `index.html`.
4. לשנות את השם של `config_mini_bdc_30p.yaml` ל-`config.yaml`. הקובץ קובע את הפינים של ה-ESP32, את המנועים ואת דגם ה-LiDAR.

   <div class="pair" markdown="1">
   ![להשאיר רק את התצורה של BDC-30P…](yt:tKfVU1n5TjA@1:44)
   ![…ולשנות את שמה ל-config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. ללחוץ בתוך חלון הקוד, ללחוץ **Ctrl+Shift+P**, להקליד `Upload` וללחוץ על
   **Upload SPIFFS to Pico/ESP8266/ESP32**. כשמופיע `Connecting....`, להחזיק את **BOOT** למשך 3 עד 5 שניות.

   ![לבחור Upload SPIFFS to Pico/ESP8266/ESP32.](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   לוודא שההעלאה הצליחה: ה-IDE מציג **SPIFFS upload completed!**

   ![העלאת נתוני הסקיצה הושלמה.](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. אם ההעלאה נכשלת מיד עם `ERROR: No port specified, check IDE menus.`, להפעיל מחדש את ה-IDE
   ולנסות שוב. זה קורה לעיתים קרובות.

   ![שגיאה נפוצה בהעלאת SPIFFS.](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "אם העלאת נתוני הסקיצה עדיין נכשלת"
    - `Could not open COM3, the port doesn't exist`: לסגור את ה-Serial Monitor, לבדוק את כבל ה-USB
      ולנסות שוב.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: שם של קובץ בתיקייה `data` ארוך
      מ-30 תווים.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: נבחר לוח שגוי ב-IDE.

    פרטים נוספים בנספח B.

7. לסגור את לשונית הפלט SPIFFS Upload, לפתוח שוב את ה-Serial Monitor וללחוץ על **EN**. ה-ESP32 טוען
   את `config.yaml` ונכנס למצב הגדרת WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![התצורה נטענה; מוכן להגדרת WiFi.](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## עבודה עם Arduino IDE 1.8.19 {: #ide1-upload }

מי שעובד עם IDE 2.x יכול לדלג על הסעיף הזה. עם IDE 1.8.19, השלבים האלה באים במקום שני הסעיפים
הקודמים.

### העלאת הקושחה

1. לפתוח את הסקיצה `kaiaai-esp32`. אם ה-IDE מציע עדכונים לספריות או ללוחות, לסרב.
2. לחבר את ה-ESP32 למחשב בכבל USB, כשמתג ההפעלה של הלוח במצב **כבוי**.

   ![לחבר את כבל ה-USB ל-ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. לבחור **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![בחירה ב-ESP32 Dev Module.](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. לבחור את פורט ה-COM תחת **Tools → Port**.
5. ללחוץ על **Upload** (החץ ימינה). הקימפול הראשון לוקח זמן.
6. כשבפלט מופיע `Connecting....`, ללחוץ על **BOOT** ולהחזיק 3 עד 5 שניות.

   ![עכשיו ללחוץ על BOOT למשך 3–5 שניות.](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "מאז צילום הסרטון"
    בחלק מלוחות ה-ESP32 לא צריך ללחוץ על BOOT; אם ההעלאה מצליחה בלי זה, הכול בסדר. אם היא נכשלת
    עם `Failed to connect to ESP32: No serial data received`, לנסות שוב וללחוץ על BOOT מיד כשמופיע
    `Connecting...`.

7. לחכות לסיום ההעלאה ולוודא שהיא הצליחה: הפלט מסתיים
   ב-`Hash of data verified.` וב-`Hard resetting via RTS pin...`.

   ![העלאת הקושחה ב-IDE 1.8.19.](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. לפתוח את **Tools → Serial Monitor** ולקבוע את קצב התקשורת ל-**115200**.
9. ללחוץ על לחצן האיפוס **EN** של ה-ESP32.

   ![ללחוץ על לחצן האיפוס (EN) של ה-ESP32.](frames/press_esp32_reset.jpg)

10. לוודא שה-ESP32 עולה עם הקושחה החדשה ומבקש נתוני סקיצה:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![ה-ESP32 עולה עם הקושחה החדשה.](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### העלאת נתוני הסקיצה

1. **לסגור את ה-Serial Monitor.** כל עוד הוא פתוח, הוא תופס את פורט ה-COM והעלאת נתוני הסקיצה
   נכשלת.
2. לפתוח את **Sketch → Show Sketch Folder** ולהיכנס לתיקייה `data`.
3. למחוק את כל קובצי ה-`.yaml` **חוץ** מ-`config_mini_bdc_30p.yaml`. להשאיר את `favicon.png` ואת
   `index.html`.
4. לשנות את השם של `config_mini_bdc_30p.yaml` ל-`config.yaml`.

   ![לשנות את השם ל-config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. להריץ את **Tools → ESP32 Sketch Data Upload**.

   ![Tools → ESP32 Sketch Data Upload.](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. כשבפלט מופיע `Connecting....`, ללחוץ על **BOOT** ולהחזיק 3 עד 5 שניות.

   <div class="pair" markdown="1">
   ![בפלט מופיע Connecting….](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…עכשיו ללחוץ על BOOT למשך 3–5 שניות.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. לוודא שההעלאה הצליחה: בשורת המצב מופיע **SPIFFS Image Uploaded**, והפלט מסתיים
   ב-`Hash of data verified.` וב-`Hard resetting via RTS pin...`.

   ![העלאת נתוני הסקיצה הצליחה.](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "אם העלאת נתוני הסקיצה נכשלת"
    - `Could not open COM3, the port doesn't exist`: לסגור את ה-Serial Monitor, לבדוק את כבל ה-USB
      ולנסות שוב.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: שם של קובץ בתיקייה `data` ארוך
      מ-30 תווים.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: נבחר לוח שגוי ב-IDE.

    פרטים נוספים בנספח B.

8. לפתוח שוב את **Tools → Serial Monitor**.
9. ללחוץ על לחצן האיפוס **EN** של ה-ESP32.
10. לוודא שה-ESP32 טוען את `config.yaml` ונכנס למצב הגדרת WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![ה-ESP32 עולה וטוען את config.yaml.](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## הגדרת ה-WiFi של הרובוט

במצב הגדרה (מצב AP) ה-ESP32 יוצר נקודה חמה (hotspot) משלו, `KAIA.AI`. מתחברים אליה, ובדף אינטרנט
מוסרים לרובוט את שם רשת ה-WiFi והסיסמה שלה ואת כתובת ה-IP של המחשב שעליו רצה תוכנת ROS2.

1. נורית הפעילות הכחולה של ה-ESP32 **דולקת ברציפות** במצב AP.

   ![נורית הפעילות דולקת ברציפות: מצב AP.](yt:tKfVU1n5TjA@4:04)

   | נורית הפעילות | מה הרובוט עושה |
   |---|---|
   | דולקת ברציפות | מצב AP, ממתין להגדרת WiFi |
   | מהבהבת לאט, פעם בשנייה | מתחבר לרשת ה-WiFi |
   | מהבהבת לאט מאוד, פעם ב-20 שניות | מחובר ל-WiFi, מתחבר למחשב ה-ROS2 |
   | מהבהבת מהר | מחובר למחשב ה-ROS2 |

2. במחשב, ב-PowerShell או ב-`cmd.exe`, להריץ:

    ```
    ipconfig
    ```

3. לרשום את **IPv4 Address** שתחת **Wireless LAN adapter Wi-Fi** (`192.168.1.113` בסרטון),
   ולא של VMware או של מתאם וירטואלי אחר.

   ![לרשום את IPv4 Address של מתאם ה-Wi-Fi.](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. לחבר את המחשב לרשת הפתוחה **KAIA.AI**.

   ![התחברות ל-KAIA.AI.](yt:tKfVU1n5TjA@4:34)

5. לגלוש אל `http://192.168.4.1` כדי לפתוח את **Kaia.ai Robot Configurator**.

   ![Kaia.ai Robot Configurator.](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. להזין את שם רשת ה-WiFi בשדה **SSID 2.4GHz** ואת הסיסמה שלה בשדה **WiFi Password**.
7. להזין את כתובת ה-IPv4 של המחשב משלב 3 בשדה **Local PC IPv4** וללחוץ על **Connect**.

   ![למלא את פרטי ה-WiFi ואת ה-IP של המחשב, ואז ללחוץ על Connect.](yt:tKfVU1n5TjA@5:06)

!!! warning "רק WiFi של 2.4 GHz"
    ה-ESP32 לא יכול לעבוד ב-5 GHz. אם לנתב יש שמות רשת נפרדים, להזין את השם של רשת ה-2.4 GHz
    (`NETGEAR48`, לא `NETGEAR48_5G`, בסרטון).

8. הדף מציג **Connecting to WiFi...** עם ההגדרות שנשמרו (`dest_port 8888` הוא הפורט שבו הרובוט
   פונה למחשב). הרובוט שומר אותן ב-`/network.yaml`, מופעל מחדש ומצטרף לרשת ה-WiFi:

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![הרובוט הופעל מחדש והצטרף לרשת ה-WiFi.](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. לוודא שהמחשב התחבר שוב לרשת ה-WiFi הביתית לפני שממשיכים.

!!! note "אם כתובת ה-IP של המחשב משתנה"
    למשל אחרי הפעלה מחדש של הנתב, הרובוט מצטרף ל-WiFi אבל לא מוצא את המחשב. לאפס את הגדרות ה-WiFi
    של הרובוט (בסוף הפרק) ולהזין את הכתובת החדשה.

## הפעלת תוכנת הרובוט במחשב

1. לוודא ש-Docker Desktop רץ.

   ![Docker Desktop חייב לרוץ.](yt:tKfVU1n5TjA@5:30)

2. לוודא ששרת X רץ; הוא מציג את החלונות של תוכנת הרובוט (RViz) על שולחן העבודה. בסרטון זה
   VcXsrv, שמופעל עם XLaunch: לקבוע את **Display number** ל-`0`, ואז ללחוץ על **Next** עד
   **Finish**.

   ![ב-XLaunch, לקבוע את Display number ל-0.](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. לפתוח Windows PowerShell ולהפעיל את הקונטיינר של תוכנת הרובוט:

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![הפעלת הקונטיינר kaiaai/kaiaai:iron.](yt:tKfVU1n5TjA@5:54)

   שורת הפקודה משתנה למשהו כמו `root@6028bbee19de:/ros_ws#`: מעטפת Linux בתוך הקונטיינר. הרובוט
   מתקשר עם המחשב בפורט 8888/udp, ומכאן `dest_port 8888`.

!!! tip "אם docker run נכשל"
    - `error during connect: ... dockerDesktopLinuxEngine ...`: להפעיל את Docker Desktop.
    - `Conflict. The container name "/makerspet" is already in use`: הקונטיינר מהפעם הקודמת עדיין
      רץ. להריץ `docker container stop makerspet` ולנסות שוב. בפעם הבאה, לצאת מכל מעטפת עם `exit`
      במקום לסגור את החלון.
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`: להפעיל מחדש את המחשב.

## הפעלת הרובוט ובדיקת המנועים

1. לפתוח את ה-Serial Monitor של Arduino כדי לעקוב אחרי ההודעות של הרובוט.
2. להניח את הרובוט על מעמד, למשל קופסה קטנה, כך שהגלגלים יסתובבו בחופשיות.

   ![הגלגלים באוויר.](yt:tKfVU1n5TjA@6:10)

3. להעביר את מתג ההפעלה למצב **מופעל** וללחוץ על **EN**. הרובוט מצטרף לרשת ה-WiFi ומנסה להגיע
   למחשב (`Connecting to Micro-ROS agent 192.168.1.113 ...`). אם החיבור ל-WiFi נכשל, ללחוץ שוב על **EN**.
4. במעטפת של הקונטיינר, להריץ:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![הרצת ה-launch של הרובוט הפיזי.](yt:tKfVU1n5TjA@6:26)

5. הרובוט מתחבר, וה-Serial Monitor מדפיס סטטוס מדי פעם:

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![הרובוט מדווח על הסטטוס שלו ב-Serial Monitor.](frames/telem_robot_status.jpg)

6. נורית הפעילות מהבהבת עכשיו מהר.

!!! tip "קריאת שורת הסטטוס"
    `Telem` מציג את מהירות ה-LiDAR, את מהירויות הגלגלים, את מתח הסוללה ואת עוצמת אות ה-WiFi
    (RSSI). **ה-LiDAR RPM לא יכול להיות אפס.** אם הוא נשאר `0.00`, לבדוק את חוטי ה-LiDAR ולוודא
    ש-`config.yaml` מתאים ל-LiDAR (LD14P כברירת מחדל).

!!! update "מאז צילום הסרטון: אנטי-וירוס"
    תוכנת אנטי-וירוס יכולה לחסום את החיבור של הרובוט למחשב. ה-Avast שלי התחיל לחסום את הפורטים
    האלה בדצמבר 2025. אם הרובוט מצטרף ל-WiFi אבל אף פעם לא מתחבר למחשב, לנסות לנטרל את האנטי-וירוס.

!!! tip "מחובר ל-WiFi, אבל לא למחשב?"
    אם `Connecting to Micro-ROS agent ...` חוזר על עצמו בלי `success`:

    - לבדוק ש-`physical.launch.py` רץ בקונטיינר.
    - לבדוק שהרובוט והמחשב באותה רשת, ושהרשת לא חוסמת תקשורת בין מכשירים (בידוד לקוחות, client
      isolation), כמו שקורה לעיתים קרובות ברשתות של בתי קפה, מסעדות ואוניברסיטאות.
    - לבדוק שכתובת ה-IP של המחשב לא השתנתה.
    - לוודא שהמחשב מקבל חיבורים מקומיים נכנסים ושהאנטי-וירוס לא חוסם אותם (בתיבה
      שלמעלה).

    פרטים נוספים בנספח B.

7. ב-Windows Terminal, ללחוץ **Alt+Shift+-** כדי לפצל את החלון אופקית לחלונית PowerShell
   שנייה.
8. ללחוץ בתוכה ולפתוח מעטפת נוספת בקונטיינר שרץ:

    ```
    docker exec -it makerspet bash
    ```

9. להריץ את אפליקציית השליטה מרחוק (teleop):

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![מעטפת שנייה בקונטיינר מריצה את teleop_keyboard.](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "למתקדמים: היסטוריית פקודות"
    במעטפת של הקונטיינר, מקשי החצים **למעלה** ו**למטה** עוברים בין פקודות נפוצות של הרובוט. הן
    נטענו מראש להיסטוריה של bash כשנבנה האימג' של Docker.

10. כשחלונית ה-teleop נבחרת, לסובב את הגלגלים:
    - ללחוץ שוב ושוב על **w** כדי להאיץ קדימה עד המהירות המרבית. לעקוב אחרי עליית ה-RPM של
      הגלגלים ב-Serial Monitor.
    - ללחוץ כמה פעמים על **x** כדי להאט ולנסוע אחורה.
    - ללחוץ על **space** כדי לעצור, ואז על **d** כדי להסתובב ימינה.
    - ללחוץ על **space** כדי לעצור, ואז על **a** כדי להסתובב שמאלה.
    - ללחוץ על **space** כדי לעצור.

    ![הגלגלים במהירות מרבית.](yt:tKfVU1n5TjA@7:12)

אם שני הגלגלים מסתובבים בכיוון הנכון, המנועים עובדים. אם גלגל לא מסתובב, מסתובב בכיוון ההפוך
או פועל רק במהירות מלאה, פרטים בנספח B.

## בדיקת ה-LiDAR

1. לכבות את הרובוט ולנתק את כבל ה-USB.
2. לחבר שוב את ה-LiDAR לעמודי ה-LiDAR עם **ברגי M3 בעלי ראש כפתור**.

   ![חיבור ה-LiDAR בחזרה.](yt:tKfVU1n5TjA@7:48)

3. ללחוץ בתוך חלונית PowerShell וללחוץ **Alt+Shift+-** כדי לפצל אותה. אם חלונית נפתחת במקום
   הלא נכון, להקליד בה `exit` ולנסות שוב.
4. לפתוח מעטפת נוספת בקונטיינר ולהפעיל את התצוגה של ה-LiDAR:

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![מעטפת שלישית פותחת את RViz.](yt:tKfVU1n5TjA@8:14)

   נפתח חלון RViz ריק.

5. להדליק את הרובוט. הנקודות הלבנות ב-RViz הן מה שה-LiDAR רואה; החץ האדום מראה לאן הרובוט
   פונה.

   ![סריקת LiDAR חיה ב-RViz.](yt:tKfVU1n5TjA@8:41)

!!! warning "RViz לא נפתח?"
    `could not connect to display host.docker.internal:0.0` פירושו ששרת X לא רץ. להפעיל אותו
    (display number 0) ולהריץ שוב את הפקודה.

!!! note
    שורות `message(s) lost` ו-`RESULT_CRC_ERROR` מדי פעם הן תקינות ב-WiFi. כדי שיהיו נדירות,
    כדאי לתת לרובוט אות WiFi חזק ולשמור על רשת שקטה בזמן שהרובוט פועל: למשל, לא להזרים וידאו
    במחשב אחר או בטלפון באותה רשת WiFi.

## כיבוי

1. לכבות את הרובוט.
2. ללחוץ **Ctrl+C** בכל מעטפת.
3. להקליד `exit` בכל מעטפת. יציאה מהמעטפת של `docker run` עוצרת את הקונטיינר, ו-`--rm` מוחק
   אותו, כך שהשם פנוי בפעם הבאה.

בשלב הבא ממפים את הבית ומלמדים את הרובוט לנסוע בעצמו ולעקוף מכשולים.

## איפוס הגדרות ה-WiFi של הרובוט

כדי להחליף את רשת ה-WiFi או את כתובת ה-IP של המחשב:

1. לספק מתח ל-ESP32 (USB או סוללה).
2. ללחוץ על **EN**, ותוך שנייה אחת ללחוץ על **BOOT** ולהחזיק. הנורית מהבהבת מהר מאוד.
3. להמשיך להחזיק עד שהנורית דולקת ברציפות.
4. לשחרר את **BOOT**. ה-ESP32 מופעל מחדש במצב AP; להגדיר שוב את ה-WiFi כמו קודם.

<div class="pair" markdown="1">
![ללחוץ על EN, ואז להחזיק את BOOT.](yt:tKfVU1n5TjA@9:16)
![לשחרר את BOOT: מצב הגדרת WiFi.](yt:tKfVU1n5TjA@9:24)
</div>

תיעוד מלא ופתרון תקלות:
[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/) ונספח B.
