# 6. تدرّب في المحاكاة (دون الحاجة إلى روبوت)

فيديو (بالإنجليزية): [Simulate Arduino/ROS2 LiDAR robot using ROS2 Gazebo](https://youtu.be/7RVY4gUWgz4)
{: .video-link }

مقال مرافق (بالإنجليزية): [Tutorial: Map, Navigate ROS2 Robot in Simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
{: .video-link }

يمكنك أن تعمل على هذا الفصل في أي وقت بعد تثبيت برمجيات الحاسوب، حتى قبل وصول طقمك. يتجول روبوت
Maker's Pet Mini مُحاكى في غرفة معيشة مُحاكاة داخل Gazebo، وهو محاكٍ ثلاثي الأبعاد للروبوتات. «يرى»
الروبوت بمستشعر LiDAR مُحاكى، ويشغّل برمجيات رسم الخرائط (SLAM) والملاحة (Nav2) نفسها في ROS2 التي
يشغّلها الروبوت الحقيقي. ستقوم بما يلي:

1. تشغيل حاوية Docker ومحاكاة Gazebo،
2. قيادة الروبوت من لوحة المفاتيح،
3. تشغيل SLAM وNav2 ومشاهدة الخريطة وهي تُبنى في RViz،
4. إرسال الروبوت إلى أهداف على الخريطة حتى تُستكشف الغرفة،
5. حفظ الخريطة على حاسوبك.

يستغرق ذلك نحو 15 دقيقة بعد تثبيت البرمجيات. سُجّل الفيديو على Windows؛ وأوامر Ubuntu من المقال
المرافق مذكورة هنا أيضًا.

!!! note "ما تحتاج إليه أولًا"
    - **حاسوب Windows:** WSL2 وDocker Desktop وخادم X من VcXsrv (XLaunch) وWindows PowerShell وصورة
      Docker ذات الاسم `kaiaai/kaiaai:iron`، مثبّتة كما في الفصل 2.
    - **حاسوب Ubuntu:** Docker Engine وTerminator والصورة `kaiaai/kaiaai:iron`، كما في الفصل 8.
    - في الحالتين، تخطَّ خطوات Arduino والبرنامج الثابت.
    - اختياري: [XnView](https://www.xnview.com/) (أو أي عارض لملفات `.pgm`) لعرض الخريطة المحفوظة.

## شغّل Docker وخادم X وPowerShell (على Windows)

1. شغّل **Docker Desktop** وانتظر حتى ينتهي من «Starting the Docker Engine…».
2. في تبويب **Images**، تحقق من وجود `kaiaai/kaiaai` بالوسم `iron` في القائمة. إن لم يكن موجودًا،
   فنزّله كما في الفصل 2.

![يعمل Docker Desktop وفيه الصورة kaiaai/kaiaai:iron.](yt:7RVY4gUWgz4@0:32)

3. شغّل **XLaunch**. أبقِ **Multiple windows**، واضبط **Display number** على `0` (لا القيمة
   الافتراضية `-1`)، وأكمل المعالج كما في الفصل 2. تظهر نوافذ Gazebo وRViz على خادم X هذا.

![في XLaunch، اضبط رقم العرض على 0.](yt:7RVY4gUWgz4@0:42#crop=0,0,0.36,0.45)

<div class="page-break"></div>

4. شغّل **Windows PowerShell**.

!!! tip
    يشارك الأمر `docker run` أدناه المجلد `C:\maps` مع الحاوية باسم `/root/maps`، فتصل الخرائط
    التي تحفظها في Docker إلى حاسوبك.

## شغّل حاوية Docker

1. في PowerShell، شغّل الحاوية (انسخ الأمر من المقال المرافق لتتجنب الأخطاء الطباعية):

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   يتغير المحث إلى شيء مثل `root@655461ab2cde:/ros_ws#`. يتيح لك الخيار `--name makerspet` فتح
   طرفيات أخرى في الحاوية نفسها لاحقًا.

![الحاوية تعمل؛ يبدأ المحث بـ root@.](yt:7RVY4gUWgz4@1:36#crop=0.5,0,0.5,0.3)

2. افتح طرفيتين إضافيتين. أنا أقسّم النافذة إلى أجزاء (في Windows Terminal، اضغط **Alt+Shift+-**)؛
   وتصلح التبويبات أو النوافذ أيضًا.
3. في كل طرفية جديدة، ادخل إلى الحاوية العاملة:

    ```
    docker exec -it makerspet bash
    ```

![جزء ثانٍ مفتوح في الحاوية نفسها باستخدام docker exec.](yt:7RVY4gUWgz4@1:58#crop=0.5,0,0.5,0.7)

!!! warning
    يبدأ كل جزء أو تبويب جديد في PowerShell العادي (`PS C:\Users\...>`)، حيث لا تعمل أوامر ROS2.
    نفّذ `docker exec -it makerspet bash` أولًا وتحقق من أن المحث يبدأ بـ `root@`.
    وقعتُ في هذا الخطأ في الفيديو.

![عفوًا: كُتب أمر ros2 هذا في PowerShell. نفّذ docker exec أولًا.](yt:7RVY4gUWgz4@3:56#crop=0.5,0.25,0.5,0.25)

### على حاسوب Ubuntu

استخدم بدلًا من ذلك هذه الأوامر من المقال المرافق (قسّم Terminator إلى ثلاث طرفيات):

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

```
sudo docker exec -it makerspet bash
```

تُحفظ الخرائط في `~/maps`.

## شغّل محاكاة Gazebo

1. في طرفية الحاوية الأولى، شغّل العالم المُحاكى:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. انتظر نافذة Gazebo؛ يستغرق التشغيل الأول بعض الوقت. تطبع الطرفية
   `Successfully spawned entity [makerspet_mini]`.

<div class="pair" markdown="1">
![Gazebo قيد التشغيل.](yt:7RVY4gUWgz4@2:08)
![غرفة المعيشة المُحاكاة؛ الروبوت هو القرص الأحمر الصغير قرب الأسفل.](yt:7RVY4gUWgz4@2:24)
</div>

!!! note
    تجاهل أخطاء ALSA و`Could not open playback device`: لا توجد بطاقة صوت في Docker.

!!! tip "التنقل في Gazebo"
    عجلة الفأرة للتكبير والتصغير، والسحب لتحريك المشهد. الكرة الحمراء الكبيرة مجرد جسم؛ أما
    الروبوت فهو القرص الأحمر الصغير الذي يعلوه LiDAR أسود.

## قُد الروبوت يدويًا

1. في طرفية الحاوية الثانية، شغّل التحكم عن بُعد بلوحة المفاتيح:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

2. يعرض البرنامج مفاتيحه:

   - `w` / `x`: زيادة / إنقاص السرعة الخطية (إلى الأمام)
   - `a` / `d`: زيادة / إنقاص السرعة الزاوية (الدوران)
   - `s`: السير بخط مستقيم (إيقاف الدوران)
   - `Space`: إيقاف فوري
   - `CAPS`: خطوات كبيرة
   - `Ctrl-C`: الخروج

![teleop_keyboard بجوار Gazebo؛ مساعدة المفاتيح أسفل اليمين.](yt:7RVY4gUWgz4@2:38)

3. انقر داخل طرفية التحكم عن بُعد وقُد الروبوت. كل ضغطة مفتاح تغيّر السرعة قليلًا. يحافظ الروبوت
   على تلك السرعة حتى تغيّرها؛ اضغط **Space** للتوقف.

![قيادة الروبوت؛ كل ضغطة مفتاح تطبع سرعة جديدة.](yt:7RVY4gUWgz4@3:02)

## شغّل SLAM وNav2

اترك Gazebo والتحكم عن بُعد قيد التشغيل.

1. في طرفية الحاوية الثالثة، نفّذ:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True
    ```

   يستخدم الخيار `use_sim_time:=true` ساعة المحاكي؛ ويبني الخيار `slam:=True` خريطة جديدة بدلًا من
   تحميل خريطة محفوظة.

![أمر تشغيل الملاحة.](yt:7RVY4gUWgz4@4:18#crop=0.5,0.35,0.5,0.15)

2. يُفتح RViz. مع SLAM تعرض خانة Localization القيمة `inactive`؛ وهذا متوقع. على الخريطة، الأبيض
   أرضية خالية، والحدود الداكنة جدران وأثاث، والرمادي المخضر منطقة لم تُستكشف.

![RViz مع لوحتي Displays وNavigation 2.](yt:7RVY4gUWgz4@4:32)

!!! tip "ترتيب النوافذ"
    أُخفي اللوحات الجانبية في RViz بالسهم الصغير على الحافة اليسرى للخريطة، وأضع Gazebo يسارًا،
    وRViz يمينًا، والطرفيات أسفلهما. إذا كان RViz ضيقًا جدًا، يختفي زر **Nav2 Goal** خلف `»`
    في شريط الأدوات؛ فوسّع النافذة.

3. تجوّل بالروبوت قليلًا بالتحكم عن بُعد وشاهد الخريطة وهي تنمو.

![القيادة بالتحكم عن بُعد بينما يبني SLAM الخريطة.](yt:7RVY4gUWgz4@5:34)

4. قبل أن تدع الروبوت يقود نفسه، أوقف التحكم عن بُعد بالضغط على **Ctrl-C**، وإلا تنازع التحكم عن
   بُعد وNav2 على أوامر السرعة.

![أُوقف التحكم عن بُعد بالضغط على Ctrl-C.](yt:7RVY4gUWgz4@5:50#crop=0.5,0.8,0.5,0.2)

## أرسل الروبوت إلى أهداف

1. انقر **Nav2 Goal** في شريط أدوات RViz.

![زر Nav2 Goal.](yt:7RVY4gUWgz4@5:56#crop=0.43,0,0.57,0.25)

2. انقر بالزر الأيسر مع الاستمرار حيث تريد أن يذهب الروبوت.
3. اسحب نحو الاتجاه الذي يجب أن يواجهه عند الوصول. يُظهر سهم أخضر الهدف.
4. أفلت الزر.

![انقر مع الاستمرار واسحب؛ السهم الأخضر هو الهدف.](yt:7RVY4gUWgz4@6:12#crop=0.43,0,0.57,0.9)

5. يخطط Nav2 مسارًا (خط وردي رفيع) ويتبعه الروبوت. عند الوصول تطبع طرفية الملاحة
   `Reached the goal!` / `Goal succeeded`.

![يخطط Nav2 مسارًا ويتبعه الروبوت.](yt:7RVY4gUWgz4@6:46)

6. واصل تحديد الأهداف، ويُفضّل أن تكون عند حافة المنطقة المستكشفة (البيضاء)، ليرى LiDAR أجزاء جديدة
   من الغرفة.

<div class="pair" markdown="1">
![هدف بعيد في زاوية لم تُستكشف.](yt:7RVY4gUWgz4@7:28#crop=0.43,0,0.57,0.9)
![يخطط Nav2 مسارًا يلتف حول الأثاث.](yt:7RVY4gUWgz4@7:32#crop=0.43,0,0.57,0.9)
</div>

!!! tip "إذا علق الروبوت"
    إذا ارتفع عدّاد **Recoveries** في لوحة Navigation 2، فأظهر اللوحة الجانبية، وانقر
    **Cancel** وحدّد هدفًا أقرب.

![إلغاء هدف.](yt:7RVY4gUWgz4@7:58#crop=0.43,0,0.57,0.9)

7. كرّر ذلك حتى تشكّل الجدران حدودًا مغلقة لا يبقى داخلها أي رمادي مخضر.

![الخريطة المكتملة.](yt:7RVY4gUWgz4@9:24)

!!! note
    يمكنك أيضًا رسم خريطة الغرفة كلها يدويًا باستخدام `teleop_keyboard`؛ يعمل SLAM في الحالتين.

## احفظ الخريطة

1. في طرفية حاوية غير مشغولة، نفّذ:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

![أمر حفظ الخريطة.](yt:7RVY4gUWgz4@9:46#crop=0.5,0.8,0.5,0.2)

2. انتظر ظهور `Map saved successfully`. يُحفظ `map.pgm` (صورة الخريطة) و`map.yaml` (الحجم والدقة
   ونقطة الأصل) في `/root/maps`، وهو `C:\maps` على Windows أو `~/maps` على Ubuntu.

![حُفظت الخريطة: /root/maps/map.pgm وmap.yaml.](yt:7RVY4gUWgz4@9:50#crop=0.5,0.8,0.5,0.2)

3. افتح `map.pgm` في XnView لعرضه.

![الخريطة المحفوظة في XnView.](frames/living_room_map_viewed_in_xnview.jpg)

## أوقف كل شيء

1. أغلق RViz. حين يُطلب منك حفظ `navigation.rviz`، انقر **Discard** ما لم تكن تقصد تغيير
   التخطيط.

![إغلاق RViz: انقر Discard.](yt:7RVY4gUWgz4@9:58#crop=0.43,0.3,0.4,0.2)

2. اضغط **Ctrl-C** في طرفيتي الملاحة وGazebo وانتظر خروجهما.
3. اكتب `exit` في كل طرفية حاوية. الخروج من طرفية `docker run` يوقف الحاوية، ويحذفها الخيار
   `--rm`. خريطتك آمنة في `C:\maps` (أو `~/maps`) على حاسوبك.

![مغادرة الحاوية بالأمر exit.](yt:7RVY4gUWgz4@10:06#crop=0.5,0.55,0.5,0.45)
