# 7. תכנות הרובוט

בפרק הזה כותבים ומריצים שתי תוכניות Python קצרות:

- **פנייה לעצם הקרוב ביותר.** הרובוט מסתובב במקום לעבר כל דבר שנמצא במרחק של עד 25 cm. היא
  קטנה מספיק כדי לנסות אותה על השולחן.
- **מעקב אחריי.** הרובוט עוקב אחרי העצם הקרוב ביותר שמולו ושומר מרחק של 40 cm. בהליכה איטית הוא
  עוקב אחרי הרגליים.

כל תוכנית מנסים קודם בסימולציה (פרק 6), ואז על הרובוט האמיתי. לא צריך תיאוריה של רובוטיקה:
מעתיקים את הקוד, מריצים אותו וצופים ברובוט. אחרי כל תוכנית יש הסבר קצר.

## איך תוכנית מדברת עם הרובוט

תוכנת הרובוט בנויה על ROS 2, שבה תוכניות מחליפות הודעות על גבי *נושאים* (topics) בעלי שם.
התוכניות כאן משתמשות רק בשניים:

- `/scan`: קריאות המרחק של ה-LiDAR, סיבוב מלא אחד כחמש פעמים בשנייה.
- `/cmd_vel`: פקודות נסיעה, מהירות קדימה ומהירות פנייה. גם אפליקציית השליטה מרחוק מהמקלדת מפרק 3
  שולחת לכאן את הפקודות שלה.

כל תוכנית קוראת את `/scan`, מחליטה איך לנוע ושולחת פקודה ל-`/cmd_vel`. אותה תוכנית עובדת
בסימולציה ועל הרובוט האמיתי.

## הכנת תיקייה לקוד

תוכנת הרובוט רצה בקונטיינר Docker, וכל מה ששומרים בתוכו נמחק כשהקונטיינר נסגר. לכן כדאי לשמור
את התוכניות במחשב ולשתף את התיקייה עם הקונטיינר.

1. ליצור את התיקייה `C:\robot_code`.
2. להפעיל את הקונטיינר לסימולציה כמו בפרק 6, עם אפשרות `-v` נוספת לתיקיית הקוד:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    בתוך הקונטיינר, `C:\robot_code` מופיעה בתור `/root/code`.

<div class="page-break"></div>

3. להוריד אליה את שתי התוכניות:

    ```
    cd /root/code
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/he/face_closest.py
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/he/follow_me.py
    ```

    אפשר גם להקליד אותן מהפרק הזה: לשמור כל אחת ב-`C:\robot_code` בכל עורך טקסט, למשל Notepad,
    ולבחור **All files** בתור סוג הקובץ.

!!! note "מחשב Ubuntu"
    להשתמש בפקודת ה-`docker run` של Ubuntu מפרק 8 ולהוסיף לה `-v ~/robot_code:/root/code`,
    ולשמור את התוכניות ב-`~/robot_code`.

## תוכנית 1: פנייה לעצם הקרוב ביותר

### ניסיון בסימולציה

1. בטרמינל הראשון של הקונטיינר, להפעיל את העולם המדומה:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. בטרמינל שני של הקונטיינר, להציב את הכדור האדום 30 cm מימין לרובוט:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -2.0 -y -0.8
    ```

    הרובוט מתחיל ב-`x = -2.0`, `y = -0.5`, ופונה לאורך ציר `x`. תמיד להציב עצמים כך שלא יחפפו
    לרובוט; כדור שנוצר מעליו מעיף את הרובוט הצידה.

3. להריץ את התוכנית:

    ```
    cd /root/code
    python3 face_closest.py
    ```

4. לצפות ברובוט מסתובב ימינה עד שהוא פונה אל הכדור. הטרמינל מראה מה הרובוט רואה, כש-`0` פירושו
   ישר קדימה:

    ```
    הכי קרוב: 0.17 m,   -1 מעלות
    ```

5. בחלון של Gazebo, ללחוץ על **T** (מצב הזזה, translate), לגרור את הכדור למקום אחר ליד הרובוט
   ולצפות בו מסתובב שוב. כל מה שרחוק יותר מ-25 cm לא נלקח בחשבון.
6. ללחוץ על **Ctrl+C** כדי לעצור את התוכנית. היא עוצרת את הגלגלים לפני שהיא יוצאת.

### התוכנית

```python
"""פנייה במקום אל העצם הקרוב ביותר, במרחק של עד 25 cm.

להרצה בתוך הקונטיינר של תוכנת הרובוט:  python3 face_closest.py
לעצירה: Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # מטרים: מתעלמים מכל מה שרחוק יותר
TURN_SPEED = 1.0     # רדיאנים לשנייה, לכל היותר
ON_TARGET = math.radians(5)  # קרוב מספיק: מפסיקים לפנות


def robot_angle(scan, i):
    """הזווית של נקודת הסריקה i כפי שהרובוט רואה אותה: 0 = ישר קדימה, + = שמאלה, - = ימינה.

    ה-LiDAR של הרובוט מורכב הפוך, ולכן הזוויות שלו רצות בכיוון ההפוך ומתחילות
    מאחור. 180 מעלות פחות זווית הסריקה מתקן את שני הדברים.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # החזרה לטווח -180 עד 180 מעלות


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # חיפוש הנקודה התקינה הקרובה ביותר בטווח MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'הכי קרוב: {closest:.2f} m, {math.degrees(angle):4.0f} מעלות')
            if abs(angle) > ON_TARGET:
                # פנייה אליו: שמאלה לזווית חיובית, ימינה לזווית שלילית.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # Twist ריק פירושו "עצירה"


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # מטפלים ב-Ctrl+C בעצמנו
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # עצירת הגלגלים לפני היציאה
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### איך זה עובד

- `on_scan` רצה בכל פעם שסריקת LiDAR חדשה מגיעה ב-`/scan`.
- הלולאה עוברת על כל קריאות המרחק ושומרת את הקרובה ביותר מתחת ל-25 cm.
- `robot_angle` הופכת את מיקום הקריאה בתוך הסריקה לזווית סביב הרובוט: `0` ישר קדימה, חיובית
  שמאלה, שלילית ימינה.
- אם העצם סוטה ביותר מ-5 מעלות, הרובוט מסתובב לעברו. מהירות הפנייה גדלה עם הזווית, כך שהרובוט
  מאט ככל שהוא מתיישר. `twist.angular.z` היא מהירות הפנייה.
- פרסום `Twist` ריק ב-`/cmd_vel` עוצר את הרובוט.

### ניסיון על הרובוט

1. להפעיל את הרובוט כמו בפרק 3, ולהפעיל את הקונטיינר עם תיקיית הקוד:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    אחר כך להריץ `ros2 launch kaiaai_bringup physical.launch.py` ולהדליק את הרובוט.

2. להניח את הרובוט על השולחן, הרחק מקירות ומעצמים אחרים.
3. בטרמינל שני של הקונטיינר, להריץ `python3 /root/code/face_closest.py`.
4. להחזיק יד או עצם קטן, כמו כוס, כ-15–20 cm מהרובוט ולהזיז אותו מסביב. הרובוט מסתובב אליו.
   עם כוס שמונחת מלפנים משמאל לרובוט, הפלט נראה כך:

    ```
    הכי קרוב: 0.14 m,   52 מעלות
    הכי קרוב: 0.14 m,   52 מעלות
    ...
    הכי קרוב: 0.14 m,   -2 מעלות
    ```

    בהתחלה הכוס נמצאת 52 מעלות שמאלה; כשהרובוט פונה אליה, הזווית יורדת לכ-0 והרובוט נעצר.

    ![הרובוט הסתובב אל הכוס. המחשב הנייד מציג את סריקת ה-LiDAR החיה ב-RViz.](frames/robot_faces_cup.jpg)



!!! tip "איפה החזית?"
    לפני שסומכים על התנועות של הרובוט, כדאי לבדוק את הפלט: עצם שמוחזק מול הרובוט צריך לתת בערך
    `0 מעלות`; משמאלו, בערך `90`; מימינו, בערך `-90`.

## תוכנית 2: מעקב אחריי

### ניסיון בסימולציה

1. להפעיל סימולציה חדשה (`Ctrl+C` והפעלה מחדש של `world.launch.py`) כדי שהרובוט יחזור לנקודת
   ההתחלה שלו, כשהוא פונה לאורך ציר `x`.
2. להציב את הכדור 70 cm מול הרובוט:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -1.3 -y -0.5
    ```

3. להריץ את התוכנית:

    ```
    python3 /root/code/follow_me.py
    ```

4. הרובוט נוסע לעבר הכדור ונעצר כ-40 cm ממנו:

    ```
    במעקב: 0.40 m,    3 מעלות
    ```

5. ב-Gazebo, לגרור את הכדור (**T**) קצת יותר רחוק או הצידה. הרובוט עוקב אחריו. בגרירה קרוב
   יותר, הרובוט נוסע לאחור.
6. ללחוץ על **Ctrl+C** כדי לעצור.

### התוכנית

```python
"""מעקב אחרי העצם הקרוב ביותר מול הרובוט, במרחק קבוע של 40 cm.

להרצה בתוך הקונטיינר של תוכנת הרובוט:  python3 follow_me.py
לעצירה: Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # מטרים: כמה רחוק להישאר מאחור
SEE_DISTANCE = 1.00    # מטרים: מתעלמים מכל מה שרחוק יותר
SEE_ANGLE = math.radians(30)  # מסתכלים 30 מעלות לכל צד מהכיוון ישר קדימה
MAX_SPEED = 0.15       # מטרים לשנייה
MAX_TURN = 1.0         # רדיאנים לשנייה


def robot_angle(scan, i):
    """הזווית של נקודת הסריקה i כפי שהרובוט רואה אותה: 0 = ישר קדימה, + = שמאלה, - = ימינה.

    ה-LiDAR של הרובוט מורכב הפוך, ולכן הזוויות שלו רצות בכיוון ההפוך ומתחילות
    מאחור. 180 מעלות פחות זווית הסריקה מתקן את שני הדברים.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # החזרה לטווח -180 עד 180 מעלות


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # חיפוש הנקודה הקרובה ביותר בתוך החרוט שמול הרובוט.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'במעקב: {closest:.2f} m, {math.degrees(angle):4.0f} מעלות')
            # נסיעה לסגירת הפער (נסיעה לאחור אם קרוב מדי) והיגוי לכיוון המטרה.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # אין כלום בטווח הראייה: עצירה


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # מטפלים ב-Ctrl+C בעצמנו
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # עצירת הגלגלים לפני היציאה
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### איך זה עובד

- הרובוט מסתכל רק על חרוט של 60 מעלות ישר קדימה (`SEE_ANGLE`, 30 מעלות לכל צד) ועד מרחק של 1 m
  (`SEE_DISTANCE`). הדבר הקרוב ביותר בחרוט הזה הוא מה שהוא עוקב אחריו.
- המהירות קדימה תלויה בפער: רחוק מדי, נוסעים קדימה; קרוב מדי, נוסעים לאחור; ב-40 cm
  (`KEEP_DISTANCE`), עומדים במקום. `twist.linear.x` היא המהירות קדימה.
- מהירות הפנייה מכוונת את הרובוט לעבר העצם, כמו בתוכנית 1.
- אם אין כלום בחרוט, הרובוט עוצר.

### ניסיון על הרובוט

1. להפעיל את הרובוט כמו בתוכנית 1 ולהניח אותו על הרצפה בשטח פתוח.
2. לעמוד כ-60 cm מולו ולהריץ `python3 /root/code/follow_me.py`.
3. לצעוד לאט אחורה. הרובוט עוקב אחרי הרגליים. בצעד לעברו, הוא נוסע לאחור.
   זה הפלט כשכף הרגל שלי מול הרובוט ואני מזיז אותה:

    ```
    במעקב: 0.66 m,   25 מעלות
    במעקב: 0.55 m,   -2 מעלות
    במעקב: 0.57 m,   30 מעלות
    במעקב: 0.37 m,   -4 מעלות
    במעקב: 0.29 m,    0 מעלות
    ```

    ![הרובוט עוקב אחרי כף הרגל שלי.](frames/robot_follows_foot.jpg)

4. ללחוץ על **Ctrl+C** כדי לעצור.

!!! warning
    לפנות את האזור, להתחיל לאט ולהשאיר יד ליד **Ctrl+C**. הרובוט עוקב אחרי מה שהכי קרוב מולו,
    ואולי זו רגל של כיסא ולא אדם.

## התאמה אישית

כל הגדרה היא ערך עם שם בראש כל תוכנית. משנים ערך, שומרים את הקובץ ומריצים את התוכנית שוב:

- **פנייה לעצם הקרוב ביותר:** `MAX_DISTANCE = 0.5` כדי להגיב לעצמים במרחק של עד 50 cm.
- **מעקב אחריי:** `KEEP_DISTANCE = 0.6` כדי להישאר רחוק יותר, או `SEE_ANGLE = math.radians(15)`
  לשדה ראייה צר יותר, שפחות סביר שיתפוס רגל של כיסא.
- **מהירות:** להוריד את `TURN_SPEED`, `MAX_SPEED` או `MAX_TURN` לתנועות עדינות יותר.

להשאיר את `MAX_SPEED` הרבה מתחת למהירות המרבית של הרובוט, כ-0.4 m/s.

## עוזר AI נוהג ברובוט

עוזר תכנות מבוסס AI שיכול להריץ פקודות במחשב, כמו Claude Code, יכול לשלוט ברובוט דרך אותו
קונטיינר: להסתכל על סריקת ה-LiDAR, להריץ את התוכניות ולשלוח פקודות נסיעה, והכול מבקשות בשפה
פשוטה. כך נבדקו התוכניות בפרק הזה על רובוט אמיתי.

1. להתקין עוזר תכנות מבוסס AI שיכול להריץ פקודות טרמינל במחשב.
2. להפעיל את הרובוט כמו בפרק 3, כך שהקונטיינר `makerspet` רץ והרובוט מחובר.
3. בהודעה הראשונה, לתת לעוזר את העובדות שהוא צריך ואת כללי הבטיחות:

    ```
    תוכנת הרובוט שלי רצה בקונטיינר Docker בשם makerspet, והרובוט מחובר.
    אפשר להריץ בו פקודות עם: docker exec makerspet bash -lc "<command>"
    סריקת ה-LiDAR נמצאת ב-/scan; פקודות נסיעה נשלחות ל-/cmd_vel (geometry_msgs/Twist).
    זוויות הסריקה הפוכות: הזווית סביב הרובוט היא 180 מעלות פחות זווית הסריקה.
    כללים: להסתכל לפני כל תנועה, לשמור על מהירות מתחת ל-0.15 m/s, להגביל כל תנועה ל-15 שניות,
    ותמיד לסיים בפרסום Twist אפס ל-/cmd_vel.
    קודם כול, לספר לי מה הרובוט רואה בטווח של 50 cm.
    ```

4. אחר כך לבקש את מה שרוצים, למשל:
    - "הנחתי כוס ליד הרובוט. איפה היא?"
    - "להעתיק את face_closest.py לקונטיינר ולהריץ אותה במשך 15 שניות."
    - "שמתי את כף הרגל שלי מול הרובוט. לגרום לו לעקוב אחריה במשך 10 שניות."

!!! warning
    עוזרי AI טועים. לבדוק כל פקודה לפני שמאשרים אותה, להשאיר את הרובוט על הרצפה והרחק משוליים,
    ולהשאיר יד ליד מתג ההפעלה.
