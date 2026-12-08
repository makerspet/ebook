# 8. שימוש במחשב Ubuntu במקום Windows

וידאו (באנגלית): [Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

הפרק הזה חוזר על פרקים 2 ו-3 במחשב עם **Ubuntu 22.04**. ההבדלים: נותנים למשתמש הרשאת גישה
לפורטים טוריים, מתקינים שני רכיבי Python שמעלה הקושחה של ה-ESP32 צריך, משתמשים ב-Docker Engine
במקום ב-Docker Desktop, ומשתפים את תצוגת ה-X11 עם הקונטיינר במקום להריץ שרת X. שלבים שזהים
ל-Windows מקוצרים ומפנים לפרק 3.

כדאי להקצות כשעה, ועוד זמן להורדת האימג' של Docker. צריך את הרובוט המורכב, כבל USB ל-ESP32
ורשת WiFi של 2.4 GHz.

![התקנת התוכנה והפעלה ראשונה ב-Ubuntu 22.04.](yt:fHPyjVdTNg4@0:21)

## התקנת Arduino IDE 1.8.19

1. באתר arduino.cc, ללחוץ על **Software**, לגלול אל **Legacy IDE (1.8.X)** ולהוריד את **Arduino IDE
   1.8.19** עבור **Linux 64 bits**. (**Just download** מדלג על התרומה.)

   ![הורדת ה-Legacy IDE 1.8.19 עבור Linux ב-64 ביט.](yt:fHPyjVdTNg4@0:38)

2. לפתוח טרמינל: ללחוץ על רשת **Apps**, להקליד `terminal`, ללחוץ לחיצה ימנית על סמל ה-Terminal
   ולבחור **Add to Favorites**.
3. לפרוס את הארכיון (המקש **Tab** משלים שמות קבצים):

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![פריסת הארכיון של Arduino.](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. להריץ את סקריפט ההתקנה. הוא מבקש סיסמה כי הוא מתקין לכל המערכת:

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![סקריפט ההתקנה מסתיים ב-"done!".](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. ב-**Apps**, להוסיף את **Arduino IDE** למועדפים ולהפעיל אותו.

## הוספת כלי הפיתוח של ESP32

כמו בפרק 3.

1. ב-**File → Preferences**, להדביק את זה בשדה **Additional Boards Manager URLs**:

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![הוספת הכתובת של לוחות Espressif.](yt:fHPyjVdTNg4@1:58)

2. ב-**Tools → Board → Boards Manager**, לקבוע את **Type** ל-**Contributed**, למצוא את **esp32 by
   Espressif Systems**, לבחור **2.0.17** וללחוץ על **Install**.

   ![התקנת esp32 בגרסה 2.0.17.](yt:fHPyjVdTNg4@2:12)

3. לבחור **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![בחירת ESP32 Dev Module.](yt:fHPyjVdTNg4@2:25)

!!! update "מאז צילום הסרטון"
    כדאי להישאר עם חבילת הלוחות ESP32 בגרסה **2.0.17**. בגרסה 2.0.15 ה-HardwareSerial שבור:
    הקושחה מתקמפלת, אבל ה-LiDAR לא מחזיר נתונים. בגרסאות 3.x הוסרו `ledcAttachPin`/`ledcSetup`,
    שהקושחה צריכה.

## הרשאת גישה לפורטים טוריים והתקנת pyserial

ב-Ubuntu, רק חברי הקבוצה `dialout` יכולים לפתוח פורטים טוריים, ומעלה הקושחה של ה-ESP32
(`esptool.py`) צריך שני תיקוני Python.

1. להוסיף את המשתמש לקבוצה `dialout` (בסרטון, `YOUR_USERNAME` הוא `ilia`):

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. **להפעיל מחדש את המחשב** כדי שהחברות בקבוצה תיכנס לתוקף.

3. להתקין את pip ואת ספריית התקשורת הטורית של Python:

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![pyserial מותקן.](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   אפשר להתעלם מהאזהרה ש-`pyserial-miniterm` ו-`pyserial-ports` לא נמצאים ב-PATH; ה-Arduino IDE
   לא משתמש בהם.

!!! tip "ההעלאה נכשלת עם \"No module named 'serial'\""
    בלי pyserial, ההעלאה מסתיימת ב-`ModuleNotFoundError: No module named 'serial'` וב-`Error
    compiling for board ESP32 Dev Module.` יש להריץ את שתי הפקודות שלמעלה ולהעלות שוב.

## הורדת הקושחה והעתקתה לתיקיית הסקיצות

1. ב-[github.com/kaiaai/firmware](https://github.com/kaiaai/firmware), ללחוץ על **Releases**, לפתוח
   את **Assets** תחת הגרסה האחרונה ולהוריד את **Source code (tar.gz)**.

   ![הורדת הגרסה האחרונה של הקושחה.](yt:fHPyjVdTNg4@3:21)

2. לפרוס את הקובץ ולהעתיק את תוכנו לתיקיית הסקיצות, `~/Arduino`. בסרטון משמשת גרסה 0.8.4;
   יש להשתמש במספר הגרסה של הקובץ שהורד:

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   הפקודה `ls` אמורה להציג את `kaiaai-esp32` (הסקיצה), `libraries`, `LICENSE`, `README.md` ו-`tools`.
   התיקייה `tools` מכילה את התוסף **ESP32FS** עבור **ESP32 Sketch Data Upload**, כך שבשונה
   מ-Windows אין צורך להתקין תוסף SPIFFS נפרד.

3. כלי ההעלאה של ה-ESP32 קוראים ל-`python`, אבל ב-Ubuntu 22.04 יש רק `python3`. לקשר ביניהם:

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![הקושחה הועתקה וקישור ה-python נוצר.](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    ההודעה `ln: failed to create symbolic link '/usr/bin/python': File exists` אומרת שהקישור כבר
    קיים (למשל מהחבילה `python-is-python3`); אפשר לדלג על השלב הזה.

## העלאת הקושחה

1. להפעיל מחדש את ה-Arduino IDE כדי שיזהה את הספריות החדשות ואת ESP32FS.
2. לפתוח את `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino` (**File → Open**).
3. **לפני** חיבור הרובוט, לרשום אילו פורטים מופיעים ב-**Tools → Port**. במחשב שלי יש רק
   `/dev/ttyS0`, פורט טורי מובנה.

   ![לפני החיבור מופיע רק /dev/ttyS0.](yt:fHPyjVdTNg4@4:23)

4. לחבר את ה-ESP32 כשמתג ההפעלה של הרובוט במצב **OFF**.
5. ב-**Tools → Port**, לבחור את הפורט החדש, בדרך כלל `/dev/ttyUSB0`.

   ![בחירת /dev/ttyUSB0.](yt:fHPyjVdTNg4@4:39)

    !!! tip
        אפשר גם להריץ `ls /dev/ttyUSB*` לפני החיבור ואחריו; הרשומה החדשה היא הרובוט.

6. ללחוץ על **Upload**. כשבפלט מופיע `Connecting....`, להחזיק את **BOOT** לחוץ 3–5 שניות.

   ![החזקת BOOT למשך 3–5 שניות בזמן שה-IDE מתחבר.](yt:fHPyjVdTNg4@4:50)

## העלאת נתוני התצורה

התיקייה `data` של הסקיצה מכילה קובצי YAML שמתארים את פיני ה-ESP32 של הלוח ואת מאפייני הרובוט
(קוטר הבסיס והגלגלים, המרחק בין הגלגלים, סוג המנוע, פולסי האנקודר ועוד).

1. ללחוץ **Ctrl+K** (**Sketch → Show Sketch Folder**) ולפתוח את התיקייה `data`.
2. להשאיר את קובץ ה-YAML של הלוח והרובוט, ולמחוק את שאר קובצי `config*.yaml`. עבור
   BLD-120MM-PACK (גוף Mini, לוח BDC-30P), להשאיר את `config_mini_bdc_30p.yaml`.

   ![להשאיר את config_mini_bdc_30p.yaml.](yt:fHPyjVdTNg4@5:12)

3. לשנות את שמו ל-`config.yaml`.

   ![שינוי השם ל-config.yaml.](yt:fHPyjVdTNg4@5:22)

4. לנתק את ה-ESP32 ולחבר אותו שוב.
5. לבחור **Tools → ESP32 Sketch Data Upload** ולהחזיק את **BOOT** לחוץ 3–5 שניות בזמן ההתחברות.

   ![Tools → ESP32 Sketch Data Upload.](yt:fHPyjVdTNg4@5:41)

6. בסיום, לנתק את ה-ESP32 ולחבר אותו שוב.

!!! update "העלאת SPIFFS נכשלת ב-Ubuntu"
    תוסף ה-SPIFFS של Ubuntu בונה לפעמים את האימג' (`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`)
    ואז מדפיס `SPIFFS Upload failed!` בלי לנסות להעלות. במקרה כזה, להעלות את הנתונים פעם אחת
    ממחשב Windows (פרק 3), ולהמשיך לעבוד ב-Ubuntu.

## הגדרת ה-WiFi של הרובוט

1. לפתוח את **Tools → Serial Monitor** במהירות **115200** baud. אמורים להופיע גרסת הקושחה,
   `SPIFFS mounted successfully`, `/config.yaml found; loaded OK` ו-
   `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`.
2. להעתיק את כתובת ה-IP של המחשב (עם `I` גדולה):

    ```bash
    hostname -I
    ```

   ![הגדרת ה-WiFi מוכנה (למעלה); כתובת ה-IP של המחשב (למטה).](yt:fHPyjVdTNg4@6:21)

    !!! note
        אם מודפסות כמה כתובות (אחת מהן עשויה להיות של Docker), להשתמש בכתובת של הרשת הביתית, למשל
        `192.168.1.x`.

3. לחבר את המחשב לרשת ה-WiFi **KAIA.AI**.
4. לגלוש אל `http://192.168.4.1`, להזין את **SSID 2.4GHz** ואת **WiFi Password** של רשת ה-2.4 GHz,
   להדביק את כתובת ה-IP של המחשב בשדה **Local PC IPv4**, וללחוץ על **Connect**.

   ![הדף Kaia.ai Robot Configurator.](yt:fHPyjVdTNg4@6:51)

5. לחבר את המחשב בחזרה לרשת ה-WiFi המקומית.
6. ב-Serial Monitor, הרובוט מדפיס `Connecting to WiFi ...`; אם הוא נתקע, ללחוץ על **EN** (איפוס).
   אחרי ההתחברות הוא טוען את `/network.yaml`, מדפיס את דגם הלוח ואת דגם ה-LiDAR, וחוזר על
   `Connecting to Micro-ROS agent 192.168.1.139 ...` עם כתובת ה-IP של המחשב. זה צפוי: ROS 2 עוד
   לא רץ.

   ![הרובוט מצטרף לרשת ה-WiFi.](yt:fHPyjVdTNg4@7:28)

## התקנת Docker Engine

1. לפתוח את הדף [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/) של Docker.
2. תחת **Install using the apt repository**, להעתיק את שלב 1 (*Set up Docker's apt repository*)
   ולהריץ אותו בטרמינל. כדאי להעתיק מהדף של Docker, כי הם מעדכנים אותו.

   ![העתקת שלב 1 מהדף של Docker.](yt:fHPyjVdTNg4@7:51)

3. להריץ את שלב 2 (*Install the Docker packages*). בזמן צילום הסרטון הוא היה:

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![התקנת חבילות Docker.](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. לבדוק את ההתקנה; אמורה להופיע ההודעה **Hello from Docker!**:

    ```bash
    sudo docker run hello-world
    ```

   ![Docker מותקן.](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    כל פקודת `docker` כאן מתחילה ב-`sudo`. כדי לוותר עליו, אפשר לעיין ב-
    [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/) של Docker.

## הורדת האימג' של תוכנת הרובוט

1. להשאיר את [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) פתוח בסעיף **Launch ROS2/Kaia.ai
   (Docker only)**; שורות ה-`# Ubuntu` שלו הן הפקודות שבהמשך.
2. למשוך את האימג' (כמה ג'יגה-בייט):

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![משיכת kaiaai/kaiaai:iron.](yt:fHPyjVdTNg4@8:54)

## התקנת Terminator

**Terminator** מפצל חלון אחד לשלוש או ארבע המעטפות (shell) שיהיה בהן צורך.

1. להתקין אותו:

    ```bash
    sudo apt install terminator
    ```

   ![התקנת Terminator.](yt:fHPyjVdTNg4@9:13)

2. להוסיף את **Terminator** למועדפים ולהפעיל אותו.
3. ללחוץ **Ctrl+Shift+O** (או לחיצה ימנית, **Split Horizontally**) כדי לפצל אותו לשתי חלוניות.

   ![Ctrl+Shift+O מפצל את החלון.](yt:fHPyjVdTNg4@9:37)

## הפעלת תוכנת הרובוט

1. בחלונית ה**עליונה**, להפעיל את הקונטיינר (גרסת ה-Ubuntu של `docker run` מפרק 3):

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   בהשוואה ל-Windows:

   - `-v ~/maps:/root/maps` שומר מפות ב-`~/maps` במקום ב-`c:\maps`.
   - `-p 8888:8888/udp` הוא הפורט של סוכן ה-micro-ROS של הרובוט; `-p 4430:4430/tcp` הוא אותו פורט
     נוסף כמו ב-Windows.
   - `-e DISPLAY`, `-e QT_X11_NO_MITSHM=1` והווליומים `/tmp/.X11-unix` ו-`${XAUTHORITY}` מאפשרים
     ל-RViz לצייר על שולחן העבודה, כך שאין צורך בשרת X.

2. בחלונית ה**תחתונה**, לפתוח מעטפת שנייה בקונטיינר:

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![שתי החלוניות בשורת הפקודה של הקונטיינר, root@...:/ros_ws#.](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## הפעלה ראשונה של הרובוט

מכאן והלאה הכול עובד כמו בפרק 3.

1. בחלונית העליונה, להתחיל את ההפעלה:

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![סוכן ה-micro-ROS עולה בפורט 8888.](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. לנתק את כבל ה-USB, להרכיב את ה-LiDAR אם הוסר, ולהעביר את הרובוט למצב **ON**.

3. הרובוט מתחבר, החלונית העליונה מדפיסה טלמטריה וה-LiDAR מסתובב.

   ![ה-LiDAR מסתובב ברגע שהרובוט מתחבר.](yt:fHPyjVdTNg4@10:41)

    !!! note
        שורות `1 message(s) lost` ו-`RESULT_CRC_ERROR` מדי פעם הן חבילות WiFi שאבדו, והן לא מזיקות.
        אם הן גוללות כל הזמן או ש-RViz נתקע, לעיין בסעיף "שגיאות CRC תכופות" בנספח B.

4. בחלונית התחתונה, להפעיל שליטה מרחוק מהמקלדת (teleop):

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   **w** נוסע קדימה, **x** אחורה, **a** ו-**d** פונים שמאלה וימינה, **space** עוצר.

   ![teleop בחלונית התחתונה.](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## הצגת הרובוט

1. ללחוץ לחיצה ימנית על החלונית העליונה, לבחור **Split Horizontally**, ולפתוח מעטפת נוספת
   בקונטיינר:

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. להפעיל את התצוגה:

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![שלוש חלוניות: הפעלה, תצוגה ו-teleop.](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. RViz מציג את סריקת ה-LiDAR וחץ כיוון אדום. לנהוג מחלונית ה-teleop ולצפות בסריקה זזה.

   ![RViz בזמן נסיעה עם d, a ו-space.](yt:fHPyjVdTNg4@11:44)

## כיבוי

1. לסגור את RViz.
2. ללחוץ **Ctrl+C** בכל חלונית.
3. להקליד `exit` בחלונית העליונה. `--rm` מוחק את הקונטיינר וסוגר את שאר המעטפות. לסגור את
   Terminator.

   ![Ctrl+C בכל חלונית, ואז exit בחלונית העליונה.](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

בפעם הבאה, פשוט להפעיל את הקונטיינר, להריץ את `physical.launch.py` ולהדליק את הרובוט. בפרקים
הבאים, להשתמש ב-`sudo docker run` של הפרק הזה בכל מקום שמופיעה פקודת ה-Windows.

!!! tip "מיפוי ב-Ubuntu"
    מפות שנשמרות ב-`/root/maps` בקונטיינר מגיעות ל-`~/maps` במחשב. לסימולציה, להשמיט את
    `-p 4430:4430/tcp`:

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## חלופות

**ROS 2 בלי Docker.** ב-Ubuntu 22.04, אפשר להתקין את ROS 2 Iron ואת החבילות של Kaia.ai בעזרת שני
סקריפטים מ-[github.com/kaiaai/install](https://github.com/kaiaai/install). יש להריץ אותם כמשתמש
רגיל; הם מבקשים סיסמה כשהם צריכים `sudo`:

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

בכל מקום שהפרק הזה מריץ `sudo docker exec -it makerspet bash`, פשוט לפתוח טרמינל רגיל.

**ROS 2 Jazzy.** האימג' של Jazzy, `kaiaai/kaiaai:jazzy`, מופעל ב-Linux עם `start_jazzy.sh`:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

בלי Docker, ב-Ubuntu 24.04:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "אימג' Jazzy: עם --net=host תמיד להוסיף --ipc=host"
    האימג' של Jazzy מעביר הודעות ROS 2 דרך זיכרון משותף, ו-`start_jazzy.sh` משתמש ב-`--net=host`.
    בכל פקודת `docker run` אחרת עם `--net=host`, יש להוסיף `--ipc=host`. בלעדיו, צמתים (nodes) של
    ROS 2 מחוץ לקונטיינר (במחשב או בקונטיינר `--net=host` אחר) רואים את ה-topics שלו אבל לא מקבלים
    הודעות. צמתים בתוך הקונטיינר, והרובוט עצמו, עובדים בכל מקרה.

**Raspberry Pi ולוחות ARM64 אחרים.** האימג' של Docker מיועד ל-x86-64 בלבד. להתקין Ubuntu 22.04
על ה-Pi ולהריץ את שני הסקריפטים של Iron שלמעלה (או לפעול לפי ההוראות הרשמיות של ROS 2 Iron
להתקנת חבילות .deb ב-Ubuntu). ל-Jazzy, להשתמש ב-Ubuntu 24.04 ובשני הסקריפטים של Jazzy.

**Ubuntu במכונה וירטואלית ב-Windows.** אם WSL2 לא עובד, אפשר לבצע את הפרק הזה במכונה וירטואלית
(VM) עם Ubuntu 22.04. אני לא ממליץ על כך: מניסיוני, ה-VM גורם ל-ROS 2 לעבוד באיטיות. אפשר גם
להעלות את הקושחה מ-Windows (פרק 3) ולהריץ ב-VM רק את ROS 2.
