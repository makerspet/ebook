# 7. برمج روبوتك

في هذا الفصل تكتب برنامجين قصيرين بلغة Python وتشغّلهما:

- **«واجِه أقرب جسم».** يدور الروبوت في مكانه نحو أي شيء يقع ضمن 25 cm. البرنامج صغير بما يكفي
  لتجربته على مكتبك.
- **«اتبعني».** يتبع الروبوت أقرب جسم أمامه، محافظًا على مسافة 40 cm. امشِ ببطء وسيتبع قدميك.

تجرّب كل برنامج في المحاكاة أولًا (الفصل 6)، ثم على الروبوت الحقيقي. لا تحتاج إلى أي معرفة نظرية
بالروبوتات: تنسخ الكود، وتشغّله، وتشاهد الروبوت. يلي كل برنامج شرح قصير.

## كيف يتخاطب برنامج الروبوت مع الروبوت

بُنيت برمجيات الروبوت على ROS 2، حيث تتبادل البرامج الرسائل عبر *مواضيع* (topics) لها أسماء.
لا تستخدم برامجك إلا اثنين منها:

- `/scan`: قراءات المسافة من LiDAR، دورة كاملة نحو خمس مرات في الثانية.
- `/cmd_vel`: أوامر القيادة، أي سرعة أمامية وسرعة دوران. يرسل تطبيق التحكم عن بُعد بلوحة المفاتيح
  من الفصل 3 أوامره إلى هنا أيضًا.

يقرأ كل برنامج `/scan`، ويقرر كيف يتحرك، ويرسل أمرًا إلى `/cmd_vel`. والبرنامج نفسه يعمل في
المحاكاة وعلى الروبوت الحقيقي.

## أعِدّ مجلدًا لكودك

تعمل برمجيات الروبوت في حاوية Docker، وكل ما تحفظه داخلها يضيع عند خروج الحاوية. لذا احتفظ
ببرامجك على حاسوبك وشارك المجلد مع الحاوية.

1. أنشئ المجلد `C:\robot_code`.
2. شغّل حاوية المحاكاة كما في الفصل 6، مع خيار `-v` إضافي لمجلد الكود:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    يظهر `C:\robot_code` داخل الحاوية باسم `/root/code`.

<div class="page-break"></div>

3. نزّل البرنامجين إليه:

    ```
    cd /root/code
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/ar/face_closest.py
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/ar/follow_me.py
    ```

    يمكنك أيضًا كتابتهما من هذا الفصل: احفظ كلًا منهما في `C:\robot_code` بأي محرر نصوص، مثل
    Notepad، مع اختيار **All files** نوعًا للملف.

!!! note "حاسوب Ubuntu"
    استخدم أمر `docker run` الخاص بـ Ubuntu من الفصل 8 مع إضافة `-v ~/robot_code:/root/code`،
    واحتفظ ببرامجك في `~/robot_code`.

## البرنامج 1: واجِه أقرب جسم

### جرّبه في المحاكاة

1. في طرفية الحاوية الأولى، شغّل العالم المُحاكى:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. في طرفية حاوية ثانية، ضع الكرة الحمراء على بعد 30 cm يمين الروبوت:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -2.0 -y -0.8
    ```

    يبدأ الروبوت عند `x = -2.0` و`y = -0.5`، متجهًا على امتداد المحور `x`. ضع الأجسام دائمًا بحيث
    لا تتداخل مع الروبوت؛ فالكرة التي تظهر فوقه تدفعه بعيدًا.

3. شغّل البرنامج:

    ```
    cd /root/code
    python3 face_closest.py
    ```

4. شاهد الروبوت يدور يمينًا حتى يواجه الكرة. تعرض الطرفية ما يراه الروبوت، حيث `0` تعني إلى الأمام
   مباشرةً:

    ```
    الأقرب: 0.17 m عند   -1 درجة
    ```

5. في نافذة Gazebo، اضغط **T** (وضع الإزاحة)، واسحب الكرة إلى موضع آخر قرب الروبوت، وشاهده يدور
   من جديد. يتجاهل البرنامج كل ما يبعد أكثر من 25 cm.
6. اضغط **Ctrl+C** لإيقاف البرنامج. يوقف البرنامج العجلات قبل خروجه.

### البرنامج

```python
"""يدور الروبوت في مكانه ليواجه أقرب جسم ضمن 25 cm.

شغّله داخل حاوية برمجيات الروبوت:  python3 face_closest.py
أوقفه بالضغط على Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # بالمتر: تجاهل كل ما هو أبعد
TURN_SPEED = 1.0     # بالراديان في الثانية، كحد أقصى
ON_TARGET = math.radians(5)  # قريب بما يكفي: توقف عن الدوران


def robot_angle(scan, i):
    """زاوية النقطة i من المسح كما يراها الروبوت: 0 = إلى الأمام مباشرةً، + = يسار، - = يمين.

    مستشعر LiDAR في الروبوت مركّب مقلوبًا، لذا تسير زواياه في الاتجاه المعاكس
    وتبدأ من الخلف. طرح زاوية المسح من 180 درجة يصحّح الأمرين معًا.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # أعِدها إلى المدى من -180 إلى 180 درجة


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # ابحث عن أقرب نقطة صالحة ضمن MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'الأقرب: {closest:.2f} m عند {math.degrees(angle):4.0f} درجة')
            if abs(angle) > ON_TARGET:
                # استدر نحوه: يسارًا للزوايا الموجبة، ويمينًا للسالبة.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # رسالة Twist فارغة تعني «توقف»


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # نعالج Ctrl+C بأنفسنا
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # أوقف العجلات قبل الخروج
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### كيف يعمل

- تعمل `on_scan` في كل مرة يصل فيها مسح LiDAR جديد على `/scan`.
- تمرّ الحلقة على جميع قراءات المسافة وتحتفظ بأقربها ضمن 25 cm.
- تحوّل `robot_angle` موضع القراءة في المسح إلى زاوية حول الروبوت:
  `0` إلى الأمام مباشرةً، والموجبة إلى اليسار، والسالبة إلى اليمين.
- إذا انحرف الجسم أكثر من 5 درجات، يدور الروبوت نحوه. تزداد سرعة الدوران مع الزاوية، فيتباطأ
  الروبوت كلما اقترب من الاصطفاف. `twist.angular.z` هي سرعة الدوران.
- نشر رسالة `Twist` فارغة على `/cmd_vel` يوقف الروبوت.

### جرّبه على الروبوت

1. شغّل الروبوت كما في الفصل 3، مع تشغيل الحاوية بعد إضافة مجلد الكود:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    ثم نفّذ `ros2 launch kaiaai_bringup physical.launch.py` وشغّل الروبوت.

2. ضع الروبوت على مكتبك، بعيدًا عن الجدران والأجسام الأخرى.
3. في طرفية حاوية ثانية، نفّذ `python3 /root/code/face_closest.py`.
4. أمسك يدك أو جسمًا صغيرًا، مثل كوب، على بعد نحو 15–20 cm من الروبوت وحرّكه حوله. يدور الروبوت
   ليواجهه. عند وضع كوب أمام الروبوت إلى يساره، يبدو الخرج هكذا:

    ```
    الأقرب: 0.14 m عند   52 درجة
    الأقرب: 0.14 m عند   52 درجة
    ...
    الأقرب: 0.14 m عند   -2 درجة
    ```

    يكون الكوب في البداية على بعد 52 درجة إلى اليسار؛ وحين يواجهه الروبوت تنخفض الزاوية إلى نحو 0
    ويتوقف الروبوت.

    ![استدار الروبوت ليواجه الكوب. يعرض الحاسوب المحمول مسح LiDAR مباشرةً في RViz.](frames/robot_faces_cup.jpg)



!!! tip "أين الأمام؟"
    قبل أن تعتمد على حركات الروبوت، افحص ما يطبعه: أمسك جسمًا أمام الروبوت فيجب أن تقرأ نحو
    `0 درجة`؛ وإلى يساره نحو `90`؛ وإلى يمينه نحو `-90`.

## البرنامج 2: اتبعني

### جرّبه في المحاكاة

1. ابدأ محاكاة جديدة (`Ctrl+C` ثم أعد تشغيل `world.launch.py`) ليعود الروبوت إلى نقطة بدايته،
   متجهًا على امتداد المحور `x`.
2. ضع الكرة على بعد 70 cm أمام الروبوت:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -1.3 -y -0.5
    ```

3. شغّل البرنامج:

    ```
    python3 /root/code/follow_me.py
    ```

4. يتقدم الروبوت نحو الكرة ويتوقف على بعد نحو 40 cm منها:

    ```
    التتبع: 0.40 m عند    3 درجة
    ```

5. في Gazebo، اسحب الكرة (**T**) أبعد قليلًا أو إلى الجانب. يتبعها الروبوت. اسحبها أقرب فيتراجع
   الروبوت.
6. اضغط **Ctrl+C** للإيقاف.

### البرنامج

```python
"""يتبع الروبوت أقرب جسم أمامه، محافظًا على مسافة 40 cm.

شغّله داخل حاوية برمجيات الروبوت:  python3 follow_me.py
أوقفه بالضغط على Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # بالمتر: المسافة التي يبقى عليها خلف الهدف
SEE_DISTANCE = 1.00    # بالمتر: تجاهل كل ما هو أبعد
SEE_ANGLE = math.radians(30)  # انظر 30 درجة إلى كل جانب من الاتجاه الأمامي
MAX_SPEED = 0.15       # بالمتر في الثانية
MAX_TURN = 1.0         # بالراديان في الثانية


def robot_angle(scan, i):
    """زاوية النقطة i من المسح كما يراها الروبوت: 0 = إلى الأمام مباشرةً، + = يسار، - = يمين.

    مستشعر LiDAR في الروبوت مركّب مقلوبًا، لذا تسير زواياه في الاتجاه المعاكس
    وتبدأ من الخلف. طرح زاوية المسح من 180 درجة يصحّح الأمرين معًا.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # أعِدها إلى المدى من -180 إلى 180 درجة


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # ابحث عن أقرب نقطة داخل المخروط أمام الروبوت.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'التتبع: {closest:.2f} m عند {math.degrees(angle):4.0f} درجة')
            # تقدّم لتقليص المسافة (وتراجع إن كنت قريبًا جدًا) ووجّه نحو الهدف.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # لا شيء في مجال الرؤية: توقف


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # نعالج Ctrl+C بأنفسنا
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # أوقف العجلات قبل الخروج
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### كيف يعمل

- لا ينظر الروبوت إلا إلى مخروط بزاوية 60 درجة إلى الأمام مباشرةً (`SEE_ANGLE`، أي 30 درجة إلى كل
  جانب) وحتى مسافة 1 m (`SEE_DISTANCE`). وأقرب شيء في هذا المخروط هو ما يتبعه.
- تعتمد السرعة الأمامية على المسافة: إن كان الجسم بعيدًا جدًا تقدّم، وإن كان قريبًا جدًا تراجع،
  وعند 40 cm (`KEEP_DISTANCE`) يقف ساكنًا. `twist.linear.x` هي السرعة الأمامية.
- توجّه سرعة الدوران الروبوت نحو الجسم، كما في البرنامج 1.
- إذا لم يكن في المخروط شيء، يتوقف الروبوت.

### جرّبه على الروبوت

1. شغّل الروبوت كما في البرنامج 1 وضعه على الأرض في مساحة مفتوحة.
2. قف على بعد نحو 60 cm أمامه ونفّذ `python3 /root/code/follow_me.py`.
3. تراجع ببطء. يتبع الروبوت قدميك. تقدّم نحوه فيتراجع.
   هذا هو الخرج وقدمي أمام الروبوت وأنا أحرّكها:

    ```
    التتبع: 0.66 m عند   25 درجة
    التتبع: 0.55 m عند   -2 درجة
    التتبع: 0.57 m عند   30 درجة
    التتبع: 0.37 m عند   -4 درجة
    التتبع: 0.29 m عند    0 درجة
    ```

    ![الروبوت يتبع قدمي.](frames/robot_follows_foot.jpg)

4. اضغط **Ctrl+C** للإيقاف.

!!! warning
    أخلِ المكان، وابدأ ببطء، وأبقِ يدك قرب **Ctrl+C**. يتبع الروبوت أقرب ما يكون أمامه، وقد يكون
    ذلك رجل كرسي لا أنت.

## اجعله برنامجك

كل إعداد قيمة مسمّاة في أعلى كل برنامج. غيّر إحداها، واحفظ الملف، وشغّل البرنامج من جديد:

- **«واجِه أقرب جسم»:** اضبط `MAX_DISTANCE = 0.5` ليستجيب للأجسام حتى مسافة 50 cm.
- **«اتبعني»:** اضبط `KEEP_DISTANCE = 0.6` ليبقى أبعد، أو `SEE_ANGLE = math.radians(15)`
  لمجال رؤية أضيق يقل فيه احتمال التقاط رجل كرسي.
- **السرعة:** خفّض `TURN_SPEED` أو `MAX_SPEED` أو `MAX_TURN` لحركات ألطف.

أبقِ `MAX_SPEED` أدنى بكثير من السرعة القصوى للروبوت، وهي نحو 0.4 m/s.

## دع مساعد ذكاء اصطناعي يقود روبوتك

يستطيع مساعد برمجة بالذكاء الاصطناعي قادر على تنفيذ الأوامر على حاسوبك، مثل Claude Code، أن يتحكم
في الروبوت عبر الحاوية نفسها: أن ينظر إلى مسح LiDAR، ويشغّل برامجك، ويرسل أوامر القيادة، وكل ذلك
انطلاقًا من طلبات بلغة عادية. وبهذه الطريقة اختُبرت برامج هذا الفصل على روبوت حقيقي.

1. ثبّت مساعد برمجة بالذكاء الاصطناعي يستطيع تنفيذ أوامر الطرفية على حاسوبك.
2. شغّل الروبوت كما في الفصل 3، لتكون الحاوية `makerspet` قيد التشغيل والروبوت متصلًا.
3. أعطِ المساعد في رسالتك الأولى المعلومات التي يحتاج إليها وقواعد السلامة الخاصة بك:

    ```
    تعمل برمجيات روبوتي في حاوية Docker اسمها makerspet، والروبوت متصل.
    نفّذ الأوامر فيها بهذا الشكل: docker exec makerspet bash -lc "<command>"
    مسح LiDAR على /scan؛ وأوامر القيادة تُرسل إلى /cmd_vel (geometry_msgs/Twist).
    زوايا المسح معكوسة: الزاوية حول الروبوت تساوي 180 درجة مطروحًا منها زاوية المسح.
    القواعد: انظر قبل أن تتحرك، وأبقِ السرعة دون 0.15 m/s، وحدّد كل حركة بـ 15 ثانية كحد أقصى،
    وانتهِ دائمًا بنشر رسالة Twist صفرية على /cmd_vel.
    أولًا، أخبرني بما يراه الروبوت ضمن 50 cm.
    ```

4. ثم اطلب ما تريد، مثلًا:
    - «وضعتُ كوبًا بجوار الروبوت. أين هو؟»
    - «انسخ face_closest.py إلى الحاوية وشغّله لمدة 15 ثانية.»
    - «وضعتُ قدمي أمام الروبوت. اجعله يتبع قدمي لمدة 10 ثوانٍ.»

!!! warning
    يخطئ مساعدو الذكاء الاصطناعي. راجع كل أمر قبل أن توافق عليه، وأبقِ الروبوت على الأرض بعيدًا عن
    الحواف، وأبقِ يدك قرب مفتاح التشغيل.
