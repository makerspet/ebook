# 6. תרגול בסימולציה (בלי רובוט)

וידאו (באנגלית): [Simulate Arduino/ROS2 LiDAR robot using ROS2 Gazebo](https://youtu.be/7RVY4gUWgz4)
{: .video-link }

מאמר נלווה (באנגלית): [Tutorial: Map, Navigate ROS2 Robot in Simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
{: .video-link }

את הפרק הזה אפשר לעשות בכל שלב אחרי התקנת התוכנה במחשב, עוד לפני שהערכה מגיעה. רובוט
Maker's Pet Mini מדומה נוסע בסלון מדומה ב-Gazebo, סימולטור רובוטים תלת-ממדי. הוא "רואה" בעזרת
LiDAR מדומה ומריץ את אותה תוכנת מיפוי (SLAM) וניווט (Nav2) של ROS2 כמו הרובוט האמיתי. השלבים:

1. הפעלת קונטיינר ה-Docker והסימולציה ב-Gazebo,
2. היגוי הרובוט מהמקלדת,
3. הפעלת SLAM ו-Nav2 וצפייה במפה שנבנית ב-RViz,
4. שליחת הרובוט ליעדים במפה עד שהחדר כולו נחקר,
5. שמירת המפה במחשב.

אחרי שהתוכנה מותקנת, זה לוקח כ-15 דקות. הסרטון צולם ב-Windows; גם פקודות ה-Ubuntu מהמאמר הנלווה
כלולות כאן.

!!! note "מה צריך קודם"
    - **מחשב Windows:** WSL2, Docker Desktop, שרת ה-X VcXsrv (XLaunch), Windows PowerShell
      והאימג' `kaiaai/kaiaai:iron` של Docker, מותקנים כמו בפרק 2.
    - **מחשב Ubuntu:** Docker Engine, Terminator והאימג' `kaiaai/kaiaai:iron`, כמו בפרק 8.
    - בשני המקרים, לדלג על השלבים של Arduino והקושחה.
    - אופציונלי: [XnView](https://www.xnview.com/) (או כל תוכנה שמציגה קובצי `.pgm`) לצפייה במפה
      השמורה.

## הפעלת Docker, שרת ה-X ו-PowerShell (Windows)

1. להפעיל את **Docker Desktop** ולחכות שיסיים את "Starting the Docker Engine…".
2. בלשונית **Images**, לוודא ש-`kaiaai/kaiaai` עם התג `iron` מופיע ברשימה. אם לא, להוריד אותו
   כמו בפרק 2.

![Docker Desktop פועל עם האימג' kaiaai/kaiaai:iron.](yt:7RVY4gUWgz4@0:32)

3. להפעיל את **XLaunch**. להשאיר את **Multiple windows**, לקבוע את **Display number** ל-`0` (לא
   ברירת המחדל `-1`) ולסיים את האשף כמו בפרק 2. החלונות של Gazebo ושל RViz מופיעים בשרת ה-X הזה.

![ב-XLaunch, לקבוע את מספר התצוגה ל-0.](yt:7RVY4gUWgz4@0:42#crop=0,0,0.36,0.45)

<div class="page-break"></div>

4. להפעיל את **Windows PowerShell**.

!!! tip
    פקודת ה-`docker run` שלמטה משתפת את `C:\maps` עם הקונטיינר בתור `/root/maps`, כך שמפות
    שנשמרות ב-Docker מגיעות למחשב.

## הפעלת קונטיינר ה-Docker

1. ב-PowerShell, להפעיל את הקונטיינר (כדאי להעתיק את הפקודה מהמאמר הנלווה כדי להימנע משגיאות
   הקלדה):

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   שורת הפקודה משתנה למשהו כמו `root@655461ab2cde:/ros_ws#`. בזכות `--name makerspet` אפשר
   לפתוח אחר כך עוד טרמינלים באותו קונטיינר.

![הקונטיינר רץ; שורת הפקודה מתחילה ב-root@.](yt:7RVY4gUWgz4@1:36#crop=0.5,0,0.5,0.3)

2. לפתוח עוד שני טרמינלים. אני מפצל את החלון לחלוניות (ב-Windows Terminal, בלחיצה על
   **Alt+Shift+-**); גם לשוניות או חלונות נפרדים יעבדו.
3. בכל טרמינל חדש, להיכנס לקונטיינר שרץ:

    ```
    docker exec -it makerspet bash
    ```

![חלונית שנייה שנפתחה באותו קונטיינר עם docker exec.](yt:7RVY4gUWgz4@1:58#crop=0.5,0,0.5,0.7)

!!! warning
    חלונית או לשונית חדשה נפתחת ב-PowerShell רגיל (`PS C:\Users\...>`), ושם פקודות ROS2 לא
    עובדות. קודם להריץ `docker exec -it makerspet bash` ולוודא ששורת הפקודה מתחילה ב-`root@`.
    בסרטון עשיתי בדיוק את הטעות הזו.

![אופס: פקודת ה-ros2 הזו הוקלדה ב-PowerShell. קודם להריץ docker exec.](yt:7RVY4gUWgz4@3:56#crop=0.5,0.25,0.5,0.25)

### במחשב Ubuntu

במקום זאת, להשתמש בפקודות האלה מהמאמר הנלווה (לפצל את Terminator לשלושה טרמינלים):

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

```
sudo docker exec -it makerspet bash
```

המפות נשמרות ב-`~/maps`.

## הפעלת הסימולציה ב-Gazebo

1. בטרמינל הראשון של הקונטיינר, להפעיל את העולם המדומה:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. לחכות לחלון של Gazebo; ההפעלה הראשונה לוקחת זמן. הטרמינל מדפיס
   `Successfully spawned entity [makerspet_mini]`.

<div class="pair" markdown="1">
![Gazebo עולה.](yt:7RVY4gUWgz4@2:08)
![הסלון המדומה; הרובוט הוא הדיסקה האדומה הקטנה ליד התחתית.](yt:7RVY4gUWgz4@2:24)
</div>

!!! note
    אפשר להתעלם משגיאות ALSA / `Could not open playback device`: אין כרטיס קול ב-Docker.

!!! tip "תנועה ב-Gazebo"
    גלגלת העכבר מקרבת ומרחיקה, גרירה מזיזה את התצוגה. הכדור האדום הגדול הוא סתם עצם; הרובוט הוא
    הדיסקה האדומה הקטנה עם ה-LiDAR השחור למעלה.

## היגוי ידני של הרובוט

1. בטרמינל השני של הקונטיינר, להפעיל שליטה מרחוק מהמקלדת:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

2. התוכנה מציגה את המקשים שלה:

   - `w` / `x`: הגברה / הורדה של המהירות הקווית (קדימה)
   - `a` / `d`: הגברה / הורדה של המהירות הזוויתית (פנייה)
   - `s`: נסיעה ישר (הפסקת הפנייה)
   - `Space`: עצירה מיידית
   - `CAPS`: צעדים גדולים
   - `Ctrl-C`: יציאה

![teleop_keyboard ליד Gazebo; עזרת המקשים בפינה הימנית התחתונה.](yt:7RVY4gUWgz4@2:38)

3. ללחוץ בתוך הטרמינל של ה-teleop ולנסוע. כל לחיצה על מקש משנה מעט את המהירות. הרובוט שומר על
   המהירות הזו עד שמשנים אותה; לעצירה, ללחוץ על **Space**.

![נסיעה עם הרובוט; כל לחיצה על מקש מדפיסה מהירות חדשה.](yt:7RVY4gUWgz4@3:02)

## הפעלת SLAM ו-Nav2

להשאיר את Gazebo ואת ה-teleop רצים.

1. בטרמינל השלישי של הקונטיינר, להריץ:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True
    ```

   `use_sim_time:=true` משתמש בשעון של הסימולטור; `slam:=True` בונה מפה חדשה במקום לטעון מפה
   שמורה.

![פקודת ההפעלה של הניווט.](yt:7RVY4gUWgz4@4:18#crop=0.5,0.35,0.5,0.15)

2. RViz נפתח. עם SLAM, ה-Localization מציג `inactive`; זה צפוי. במפה, לבן הוא רצפה פנויה, קווי
   מתאר כהים הם קירות ורהיטים, ואפור-ירוק הוא שטח שלא נחקר.

![RViz עם החלוניות Displays ו-Navigation 2.](yt:7RVY4gUWgz4@4:32)

!!! tip "סידור החלונות"
    אני מסתיר את החלוניות הצדדיות של RViz בעזרת החץ הקטן בקצה השמאלי של המפה, ושם את Gazebo
    משמאל, את RViz מימין ואת הטרמינלים למטה. אם RViz צר מדי, הכפתור **Nav2 Goal** מתחבא מאחורי
    `»` בסרגל הכלים; צריך להרחיב את החלון.

3. לנסוע קצת עם ה-teleop ולצפות במפה גדלה.

![נסיעה עם ה-teleop בזמן ש-SLAM בונה את המפה.](yt:7RVY4gUWgz4@5:34)

4. לפני שנותנים לרובוט לנסוע בעצמו, לעצור את ה-teleop עם **Ctrl-C**, אחרת ה-teleop ו-Nav2
   יתחרו על פקודות המהירות.

![ה-teleop נעצר עם Ctrl-C.](yt:7RVY4gUWgz4@5:50#crop=0.5,0.8,0.5,0.2)

## שליחת הרובוט ליעדים

1. ללחוץ על **Nav2 Goal** בסרגל הכלים של RViz.

![הכפתור Nav2 Goal.](yt:7RVY4gUWgz4@5:56#crop=0.43,0,0.57,0.25)

2. ללחוץ בלחצן השמאלי ולהחזיק במקום שאליו הרובוט צריך להגיע.
3. לגרור לכיוון שאליו הוא צריך לפנות כשיגיע. חץ ירוק מסמן את היעד.
4. לשחרר.

![לחיצה, החזקה וגרירה; החץ הירוק הוא היעד.](yt:7RVY4gUWgz4@6:12#crop=0.43,0,0.57,0.9)

5. Nav2 מתכנן מסלול (קו ורוד דק) והרובוט נוסע לאורכו. כשהוא מגיע, טרמינל הניווט מדפיס
   `Reached the goal!` / `Goal succeeded`.

![Nav2 מתכנן מסלול והרובוט נוסע לאורכו.](yt:7RVY4gUWgz4@6:46)

6. להמשיך לקבוע יעדים, רצוי בקצה האזור שכבר נחקר (הלבן), כדי שה-LiDAR יראה חלקים חדשים של
   החדר.

<div class="pair" markdown="1">
![יעד רחוק בפינה שלא נחקרה.](yt:7RVY4gUWgz4@7:28#crop=0.43,0,0.57,0.9)
![Nav2 מתכנן מסלול שעוקף את הרהיטים.](yt:7RVY4gUWgz4@7:32#crop=0.43,0,0.57,0.9)
</div>

!!! tip "כשהרובוט נתקע"
    אם המונה **Recoveries** בחלונית Navigation 2 עולה, להציג את החלונית הצדדית, ללחוץ על
    **Cancel** ולתת יעד קרוב יותר.

![ביטול יעד.](yt:7RVY4gUWgz4@7:58#crop=0.43,0,0.57,0.9)

7. לחזור על זה עד שהקירות יוצרים קו מתאר סגור ולא נשאר בתוכו אפור-ירוק.

![המפה המוגמרת.](yt:7RVY4gUWgz4@9:24)

!!! note
    אפשר גם למפות את כל החדר ידנית עם `teleop_keyboard`; SLAM עובד בשני המקרים.

## שמירת המפה

1. בטרמינל פנוי של הקונטיינר, להריץ:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

![פקודת שמירת המפה.](yt:7RVY4gUWgz4@9:46#crop=0.5,0.8,0.5,0.2)

2. לחכות להודעה `Map saved successfully`. `map.pgm` (תמונת המפה) ו-`map.yaml` (גודל, רזולוציה,
   נקודת ראשית) נשמרים ב-`/root/maps`, שהיא `C:\maps` ב-Windows או `~/maps` ב-Ubuntu.

![המפה נשמרה: /root/maps/map.pgm ו-map.yaml.](yt:7RVY4gUWgz4@9:50#crop=0.5,0.8,0.5,0.2)

3. לפתוח את `map.pgm` ב-XnView כדי לראות אותה.

![המפה השמורה ב-XnView.](frames/living_room_map_viewed_in_xnview.jpg)

## כיבוי הכול

1. לסגור את RViz. כשהוא שואל אם לשמור את `navigation.rviz`, ללחוץ על **Discard**, אלא אם
   הכוונה היא לשנות את הפריסה.

![סגירת RViz: ללחוץ על Discard.](yt:7RVY4gUWgz4@9:58#crop=0.43,0.3,0.4,0.2)

2. ללחוץ **Ctrl-C** בטרמינל הניווט ובטרמינל של Gazebo ולחכות שייצאו.
3. להקליד `exit` בכל טרמינל של הקונטיינר. היציאה מהטרמינל של `docker run` עוצרת את הקונטיינר,
   ו-`--rm` מוחק אותו. המפה בטוחה ב-`C:\maps` (או ב-`~/maps`) במחשב.

![יציאה מהקונטיינר עם exit.](yt:7RVY4gUWgz4@10:06#crop=0.5,0.55,0.5,0.45)
