# الملحق B. استكشاف الأعطال وإصلاحها والأسئلة الشائعة

أكثر المشكلات شيوعًا، مرتبة حسب العَرَض. أحدث نسخة موجودة على
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

ابحث عن الأدلة في مكانين:

- **وحدة ESP32.** وصّلها عبر USB، وافتح Serial Monitor في Arduino بسرعة 115200 baud، واضغط EN
  (إعادة الضبط). يطبع البرنامج الثابت إعداداته وتقدّم الاتصال وبيانات القياس عن بُعد (انظر B.9).
- **ROS 2.** اقرأ المخرجات في سطر الأوامر الذي شغّلته منه.

## B.1 أين تجد المساعدة

إذا لم يغطِّ هذا الملحق مشكلتك، فاسأل:

- في منتدى الدعم: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions).
- على [خادم Discord الخاص بـ Maker's Pet](https://discord.gg/3y2JKz5T25).

أرفق مخرجات Serial Monitor، ومخرجات ROS 2 كاملة، وأمر `docker run` الذي استخدمته بالضبط، ونظامك
(Windows مع WSL، أو Ubuntu، أو آلة افتراضية)، وصورًا للتوصيلات. لمشكلات الملاحة، أضف تسجيلًا للشاشة
يُظهر RViz والطرفية، وفيديو للروبوت مصوّرًا بالهاتف.

## B.2 الطاقة والبطاريات

### البطارية موصولة، لكن لا توجد طاقة

- تحقق من مفتاح ON/OFF في اللوحة.
- تحقق من أن أسلاك البطارية في أطراف التوصيل اللولبية الصحيحة وأن تلامسها جيد. قِس الجهد عند أطراف
  الطاقة في اللوحة.
- تحقق من القطبية. **عكس القطبية سيحرق اللوحة.**
- حرّك البطاريات قليلًا في الحاضنة. قِس جهد كل بطارية، والجهد عند أطراف الحاضنة.
- تحقق من أن مصباح الطاقة في ESP32 يضيء عندما يكون المفتاح على ON.

### هل يمكنني استخدام خلايا 18650 من نوع Li-Ion بدلًا من 6×AA؟

صُممت لوحة BDC-30P للبطاريات القلوية، و**لا تحتوي على أي حماية مدمجة** للخلايا القابلة لإعادة
الشحن. إذا أردت استخدامها مع ذلك، فإن القاعدة ذات القطر 120 mm تتسع لحامل خلايا 18650 ثنائي:

- استخدم خلايا **محمية** موصولة على التوالي (من قصر الدارة، وفرط التيار، وفرط الشحن، وفرط التفريغ،
  وغير ذلك).
- أخرج الخلايا لشحنها في شاحنك الخاص.
- يسحب الروبوت ما يصل إلى نحو 3 A باستمرار ونحو 5 A في الذروة؛ والاستهلاك المعتاد أقل بكثير
  (انظر [استهلاك الطاقة](#power-consumption)).

ركّب الأعمدة الخلفية في الثقوب الاحتياطية الخارجية للقاعدة، وثبّت المصدّ الخلفي لحامل الخلايا خلف
البطارية ببرغيين غاطسَي الرأس M3، واستخدم حلقة LiDAR الأعرض المطابقة لمواضع الأعمدة الخلفية.

!!! warning
    استخدام البطاريات القابلة لإعادة الشحن على مسؤوليتك الخاصة.

!!! tip
    إذا اصطدم حامل خلايا 18650 بأعمدة تثبيت LiDAR، فقارن تجميعك بصورة تعديل 18650 في الفصل 1:
    توضع الأعمدة الخلفية في الثقوب الاحتياطية الخارجية للقاعدة.

### ما جهد البطارية الذي يشغّل المحركات؟ (Vbat وVmot وJP2)

ترفع اللوحة جهد البطارية (Vbat) **إلى** جهد المحركات (Vmot)، مع هامش يقارب 2 V:

- لجهد Vmot بقيمة 12 V (JP2 مغلق، وهو الافتراضي)، يجب أن يكون Vbat بين 6 و10 V تقريبًا. لن تعمل
  بطارية LiPo من نوع 3S (11.1 V) بشكل موثوق؛ استخدم حزمة 2S (نحو 7.4 V).
- لجهد Vmot بقيمة 24 V (JP2 مفتوح)، يمكن أن يكون Vbat بين 6 و21 V تقريبًا.

يختار JP2 خرج Vmot؛ ولا يمرّر جهد البطارية الخام إلى المحركات.

### استهلاك الطاقة {: #power-consumption }

قِيس ببطارية 9 V، ووحدة ESP32 متصلة بحاسوب ROS 2 عبر WiFi (كابل USB مفصول)، ومستشعر LiDAR من طراز
LDROBOT LD14P يعمل، ومحركين N20 بجهد 12 V، والبرنامج الثابت 0.8.0-iron:

| الحالة | تيار البطارية |
|---|---|
| المحركان متوقفان | نحو 240 mA |
| المحركان بأقصى قدرة، يدوران بحرية | نحو 430–450 mA |

## B.3 المحركات والمُشفِّرات

### المحرك لا يدور، أو يتصرف بشكل غريب

ابدأ بالأجزاء الميكانيكية والتوصيلات:

- تأكد من أن لسان عمود تثبيت اللوحة لا يلامس أي محرك (انظر الشكل). المحرك المعاق قد يحترق.
- تحقق من أن المفتاح على ON وأن البطاريات موصولة وجديدة.
- **تحقق جيدًا من توصيلات المحركات**، فهي المشكلة الأكثر شيوعًا:
    - قد ينزلق غلاف موصّل المحرك إلى الأعلى خارج دبابيسه. اضغطه إلى الأسفل حتى آخره.
    - تأكد من أن أسلاك المحرك في أطراف التوصيل اللولبية الصحيحة.
    - قد ينقطع سلك في طرف توصيل لولبي أو لا يلامس جيدًا. اتبع الفصل 1 للحصول على توصيلات موثوقة.
- تحقق من المصباح الأخضر في كل محرك. إذا كان مطفأً فالمُشفِّر بلا طاقة: تحقق من البطارية والمفتاح
  وتوصيلات الكابل من الطرفين.
- أبقِ الشوائب بعيدًا عن علبة التروس؛ فقد تعطّل التروس وتحرق المحرك.
- لا تُفرط في شد براغي المحرك. البلاستيك المنحني (بما في ذلك القاعدة) قد يعلق بالتروس أو بقرص
  المُشفِّر ويحرق المحرك.
- أدِر المغناطيس برفق لتدوير المحور الداخلي للمحرك. يجب أن يدور بحرية؛ وإن لم يدر، فقد يكون المحرك أو علبة تروسه عالقًا.
- قد تلامس حساسات المُشفِّر المنحنية عجلة المُشفِّر. أعِدها إلى وضعها وتحقق من أن المغناطيس يدور
  بحرية.

![يجب ألا يلامس لسان العمود المحرك، كما يحدث هنا.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

ثم اختبر: ابدأ التحكم عن بُعد في ROS 2 واضغط **W** لتدوير المحركين إلى الأمام.

### المحرك لا يتحرك إطلاقًا

- تحقق من عدم وجود كابلات تعيق مغناطيس المُشفِّر.
- تحقق من أن أيًّا من المحركين ليس عالقًا ميكانيكيًا.
- تحقق من أن سلكَي M1 وM2 موصولان بإحكام باللوحة.
- تحقق من أن البطاريات جديدة.

### محرك يعمل والآخر لا يعمل

بدّل المحركين (انظر الفصل 1). إذا انتقلت المشكلة مع المحرك، فالعطل في المحرك أو كابله؛ وإذا بقيت في
الجهة نفسها، فتحقق من توصيلات تلك الجهة في اللوحة.

### المحرك يدور بأقصى سرعة في اتجاه واحد مهما كان الأمر

الأمام والخلف والتوقف كلها تعطي النتيجة نفسها.

- بدّل سلكَي المُشفِّر ENCA وENCB الخاصين بالمحرك.
- تحقق من أن سلكَي المُشفِّر كليهما موصولان بشكل موثوق.

### المحرك يدور بأقصى سرعة فقط، لكنه يغيّر اتجاهه

على الأرجح أن أحد أسلاك المُشفِّر سيئ التوصيل، عند اللوحة أو عند المحرك.

### المحركان يدوران بسرعة ثابتة واحدة ولا يغيّرها تكرار الضغط على المفتاح

السبب عادةً توصيلات المحرك. جرّب تبديل M+ وM−، و/أو ENCA وENCB
([المنتدى #63](https://github.com/makerspet/support/discussions/63)).

### المحرك يدور في الاتجاه الخاطئ لكنه يستجيب بشكل صحيح فيما عدا ذلك

بدّل سلكَي ENCA وENCB الخاصين بالمحرك، ثم بدّل سلكَي M1 وM2.

### المحرك يدور بشكل غير منتظم

- تحقق من وجود توصيلات أسلاك متقطعة.
- مع محركات من أطراف أخرى (ليست من Maker's Pet)، قد تحتاج إلى ضبط معاملات PID للمحرك في
  `config.yaml`.

### سرعة المحرك تتغير فجأة

تحقق من اللحام في لوحة مُشفِّر المحرك وأعِد لحام أي مكوّنات غير مثبتة جيدًا.

![حساس Hall سيئ اللحام على لوحة مُشفِّر N20.](yt:jNF1pKFe9b8@0:02)

### المحرك يدور بأقصى سرعة عند التشغيل، قبل الاتصال بشبكة WiFi

بعض دبابيس GPIO في ESP32 المخصصة لمشغّل المحركات تكون عائمة أو ترتفع إلى HIGH أثناء الإقلاع أو إعادة
الضبط، فيدور المحرك بأقصى سرعة حتى يتولى البرنامج الثابت التحكم. هذا ليس عطلًا في التوصيلات. اجعل
تلك الدبابيس LOW باستخدام `digitalWrite(pin, LOW);` في بداية `setup()` تمامًا.

### المحرك لا يدور أو لا يغيّر سرعته أو لا يتوقف (مشغّل محركات خارجي)

مع لوحة مشغّل محركات منفصلة، يرسل البرنامج الثابت إشارات PWM إلى مدخلَي IN1/IN2 في المشغّل. تعمل
كلها: TB6612FNG وDRV8871 وDRV8833 وDRV8835 وL298N. يلزم أمران:

1. **أبقِ دبابيس التفعيل في المشغّل على HIGH**، وإلا فلن يتحرك المحرك. في TB6612FNG، اربط PWMA وPWMB
   وSTBY بالمستوى العالي؛ وفي L298N، اربط ENA وENB (بالوصلات المدمجة أو بـ 5 V). إما أن توصلها
   بالمستوى العالي، وإما أن تضيف `digitalWrite(PWMA, HIGH);` (وهكذا) في أعلى `setup()`.
2. **اضبط نوع المشغّل في `config.yaml`** (`IN1_IN2` لهذه المشغّلات) وحدّد دبابيس GPIO لكل محرك.
   إذا دارت عجلة في الاتجاه الخاطئ أو لم تتوقف، فبدّل `in1`/`in2` لذلك المحرك، أو `a`/`b` الخاصين
   بمُشفِّره.

انظر [المثال العملي لـ TB6612FNG](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/)،
والمخطط أدناه ([المنتدى #24](https://github.com/makerspet/support/discussions/24))،
و[مرجع ملف الإعداد](https://blog.kaia.ai/kaiaai-configuration-file). اختر أي دبابيس GPIO ضمن قيود
ESP32
([ESP32](https://makerspet.com/blog/esp32-gpio-limitations/)،
[ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/)).
يعمل L298N الموصول بهذه الطريقة مع البرنامج الثابت و`config.yaml` دون تعديل
([المنتدى #77](https://github.com/makerspet/support/discussions/77)).

![توصيل TB6612FNG بوحدة ESP32 ذات 30 دبوسًا؛ أرقام GPIO مجرد مثال. من المنتدى #24.](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### استخدام محرك BLDC بمتحكم مدمج (من نوع ESC، بخرج FG)

محركات BLDC «من نوع ESC» ذات الأسلاك الخمسة تحتوي على مشغّل مدمج، فلا حاجة إلى ESC خارجي. في
`config.yaml`، اضبط `motor.driver.type: PWM_CW` و`motor.encoder.type: FG`، ثم حدّد دبابيس GPIO
الخاصة بـ FG وPWM وCW لكل جهة.

- يُبلغ FG عن السرعة فقط، لا عن الاتجاه؛ فالاتجاه يتبع مدخل CW/CCW.
- يحتاج PID إلى نحو 1000 PPR. إشارة FG ذات PPR منخفض تجعل التحكم في السرعات المنخفضة متذبذبًا.

!!! warning
    قد تكون مدخلات PWM وCW في محرك BLDC مسحوبة داخليًا إلى 12 V أو 24 V، مما سيُتلف ESP32. استخدم
    محوّل مستويات منطقية.

### هل يمكنني استخدام IMU (BNO055 أو MPU6050) بدلًا من مُشفِّرات العجلات؟

لا. لا يوجد دعم مدمج لـ IMU، ويحتاج PID الخاص بالمحرك إلى المُشفِّرات للتحكم في RPM. يمكنك رسم
الخرائط والملاحة دون قياس المسافة (odometry) (خيار في `navigation.yaml`)، لكن ليس دون مُشفِّرات. بث
بيانات IMU ممكن لكنه ليس سهلًا: يُسقط اتصال WiFi/UDP بعض حزم IMU عالية التردد.

## B.4 Arduino IDE: الترجمة والرفع

### فشل الترجمة مع الرسالة «This code runs on ESP32»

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

اختر لوحتك تحت **Tools → Board → ESP32 Arduino** (عادةً ESP32 Dev Module). إذا لم تظهر ESP32
Arduino، فأضف حزمة لوحات ESP32 من Espressif (الفصلان 2 و8).

### أي إصدار من حزمة لوحات ESP32 يجب أن أستخدم؟

استخدم **2.0.17**.

- ليس 2.0.15: فيه HardwareSerial معطوب، فلا يُرجع LiDAR أي بيانات. استخدم 2.0.16 أو أحدث.
- ليس 3.x: أُزيلت فيه `ledcAttachPin` و`ledcSetup`، فلن يُترجَم البرنامج الثابت.

### «use of deleted function MotorController()» أو «ledcAttachPin was not declared»

قد يستبدل Library Manager في Arduino IDE 2.x بصمت مكتبتَي MotorController وPID الخاصتين بالبرنامج
الثابت بمكتبات تحمل الاسم نفسه. انسخ مكتبات البرنامج الثابت مرة أخرى إلى مجلد مكتبات Arduino
وأعِد تسميتها (مثلًا `MotorController_kaia`).

لا حاجة إلى تغيير أسطر `#include` في الـ sketch: يعثر Arduino على المكتبات من ملفات الترويسة
(header) الخاصة بها، لا من أسماء مجلداتها. أو بدلًا من ذلك، أعِد تثبيت Arduino IDE من البداية ولا
تثبّت أي مكتبات من أطراف أخرى؛ واستخدم فقط المكتبات المرفقة مع البرنامج الثابت.

### فشل الرفع مع الرسالة «Failed to connect to ESP32: No serial data received»

يتوقف الرفع عند `Connecting......`:

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

أعِد المحاولة، وبمجرد ظهور `Connecting...`، اضغط مطوّلًا على زر **BOOT** في ESP32 لمدة 3–5 ثوانٍ،
ثم حرّره. ينطبق الأمر نفسه على رفع بيانات الـ sketch (SPIFFS). بعض اللوحات لا تحتاج إلى BOOT
إطلاقًا.

### فشل الرفع على Ubuntu: «No module named 'serial'»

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

ثبّت pyserial (الفصل 8):

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### Arduino IDE لا يكتشف منفذ COM الخاص بـ ESP32

- تأكد من أن ESP32 يتلقى الطاقة وأن مصباح الطاقة فيه مضاء.
- جرّب كابل USB آخر. بعض الكابلات **للشحن فقط**، دون أسلاك بيانات.
- قد تتعطل شريحة تحويل USB إلى تسلسلي في ESP32. جرّب ESP32 على حاسوب آخر، وجرّب وحدة ESP32 أخرى
  على حاسوبك.

### فشل رفع SPIFFS: «No port specified» أو «Could not open COM3»

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

أعِد تشغيل Arduino IDE وحاول مجددًا.

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- **أغلق Serial Monitor**، فهو السبب الأكثر شيوعًا؛ إذ يحجز المنفذ.
- تأكد من أن ESP32 موصول وأن منفذه التسلسلي عبر USB يعمل.
- جرّب حاسوبًا آخر، أو وحدة ESP32 أخرى.

### فشل رفع SPIFFS: «SPIFFS_write error(-10010)»

```
SPIFFS_write error(-10010): unknown
error adding file!
```

أحد أسماء الملفات في المجلد `data` الخاص بالـ sketch طويل جدًا. اجعل الأسماء 30 حرفًا أو أقل.

### فشل رفع SPIFFS: «This chip is ESP32-S3 not ESP32»

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

اختر اللوحة الصحيحة في Arduino IDE.

### أمر رفع SPIFFS لا يظهر في Arduino IDE 2.x

يحتاج Arduino IDE 2.x إلى إضافة منفصلة لرفع SPIFFS (الفصل 2): انسخ كل ما في المجلد `.arduinoIDE`
الخاص بالإضافة إلى `C:\Users\<your user name>\.arduinoIDE\plugins\` وأعِد تشغيل IDE. إذا لم يظهر
الأمر بعد ذلك، فثبّت Arduino IDE 1.8.19 مع إضافة SPIFFS الخاصة به إلى جانب 2.x
([المنتدى #87](https://github.com/makerspet/support/discussions/87)).

### فشل رفع SPIFFS على Ubuntu دون سبب واضح

تبني الإضافة الصورة، ولا يبدو أنها تحاول الرفع، ثم تفشل:

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

ارفع بيانات الـ sketch من حاسوب Windows بدلًا من ذلك. أحد المجمِّعين واجه هذا في كل مرة مع
Arduino IDE 1.8.19 على Ubuntu 24.04؛ بينما نجح Arduino IDE 2.x على Windows
([المنتدى #70](https://github.com/makerspet/support/discussions/70)).

### Serial Monitor يطبع رموزًا غير مفهومة

- اضبط Serial Monitor على 115200 baud.
- اضغط زر EN (إعادة الضبط) في ESP32. كثيرًا ما تظهر الرموز غير المفهومة بعد رفع البرنامج الثابت
  مباشرةً.

### ما لوحات ESP32 المدعومة؟

ESP32 وESP32-S3 وESP32-E. لكل منها ملف إعداد مطابق في
[المجلد data](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data) الخاص بالبرنامج الثابت.
تستخدم لوحة الطقم الملف الافتراضي [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml).

!!! warning
    إعداد ESP32-S3 على ESP32 عادي (أو العكس) قد يجعل اللوحة تُقلع باستمرار في وضع إعداد WiFi
    (وضع AP): تستخدم الإعدادات دبوس GPIO مختلفًا لزر إعادة الضبط، فيبدو الزر مضغوطًا دائمًا.

## B.5 شبكة WiFi والاتصال بحاسوب ROS 2

### ما الذي يخبرك به مصباح النشاط في ESP32

| مصباح LED | المعنى |
|---|---|
| مضاء باستمرار | وضع AP: يشغّل ESP32 نقطة الاتصال `KAIA.AI` الخاصة به للإعداد |
| وميض بطيء، مرة كل ثانية | جارٍ الاتصال بشبكة WiFi الخاصة بك |
| وميض بطيء جدًا، مرة كل 20 ثانية | متصل بشبكة WiFi، وجارٍ الاتصال بحاسوب ROS 2 |
| وميض سريع | متصل بحاسوب ROS 2 |

### كيف تعيد ضبط إعدادات WiFi

لإعادة إدخال اسم شبكة WiFi وكلمة مرورها أو عنوان IP لحاسوبك:

1. شغّل ESP32 (عبر USB أو البطارية).
2. اضغط زر إعادة الضبط (EN) في ESP32.
3. خلال ثانية واحدة، اضغط مطوّلًا على BOOT. يومض المصباح بسرعة كبيرة.
4. واصل الضغط على BOOT حتى يضيء المصباح باستمرار.
5. حرّر BOOT. يُعيد ESP32 التشغيل في وضع AP (إعداد WiFi).
6. وصّل هاتفك أو حاسوبك بشبكة WiFi المسماة `KAIA.AI`، وافتح `http://192.168.4.1`، وأدخل إعداداتك
   وانقر **Connect**. يحفظ Connect الإعدادات ويعيد تشغيل ESP32؛ ولا يوجد زر Save.

!!! tip
    أثناء الاتصال بـ `KAIA.AI`، يمكنك التحقق مما خزّنه ESP32 على
    `http://192.168.4.1/network.yaml` (إعدادات WiFi) و`http://192.168.4.1/config.yaml`
    (إعداد اللوحة) ([المنتدى #93](https://github.com/makerspet/support/discussions/93)).

### ESP32 لا يتصل بشبكة WiFi

- تحقق من اسم شبكة WiFi وكلمة المرور اللذين أدخلتهما.
- يجب أن تكون شبكتك بتردد **2.4 GHz**؛ فـ ESP32 لا يدعم 5 GHz.
- اضغط زر إعادة الضبط (EN) في ESP32. كثيرًا ما يفيد هذا إذا كانت شبكة WiFi مضبوطة بشكل صحيح.
- تأكد من أنك رفعت ملف `config.yaml` الصحيح للوحتك (انظر البند التالي).
- أعِد ضبط إعدادات WiFi (أعلاه) وأدخل إعداداتك مرة أخرى.

### ESP32 يبدأ دائمًا إعداد WiFi: «BOOT button pressed»

لا ينضم ESP32 أبدًا إلى شبكة WiFi الخاصة بك. بدلًا من ذلك، في كل مرة يبدأ فيها، يُظهر Serial Monitor
أن زر BOOT مضغوط، ويشغّل ESP32 نقطة الاتصال `KAIA.AI` الخاصة بالإعداد، مع أنك لا تلمس الزر:

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

زر BOOT سليم على الأرجح. المشكلة أن بيانات الـ sketch تحتوي على ملف `config.yaml` خاطئ للوحتك.
تستخدم اللوحات التي يدعمها البرنامج الثابت دبابيس GPIO مختلفة لزر BOOT. والإعداد المكتوب للوحة أخرى
يشير إلى دبوس لا تستخدمه لوحتك، فيقرأ البرنامج الثابت ذلك الدبوس على أنه زر مضغوط باستمرار.

لإصلاح ذلك، ارفع الإعداد المطابق للوحتك بوصفه بيانات الـ sketch (الفصل 3). بالنسبة إلى لوحة التحكم
Maker's Pet BDC-30P الموجودة في الطقم مع وحدة Maker's Pet ESP32-E ذات 30 دبوسًا، فهو الملف الافتراضي
[`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml).

### ESP32 يتصل بشبكة WiFi، لكن ليس بحاسوب ROS 2

يواصل Serial Monitor طباعة `Connecting to Micro-ROS agent ...` دون `success`.

- تأكد من أن الحاوية `kaiaai/kaiaai:iron` تعمل وأنك شغّلت داخلها
  `ros2 launch kaiaai_bringup physical.launch.py`.
- تأكد من أن الروبوت والحاسوب على شبكة WiFi المحلية نفسها.
- كثيرًا ما تمنع شبكات WiFi في المقاهي والمطاعم والجامعات الأجهزة من التواصل فيما بينها (عزل العملاء،
  «client isolation»). اختبر باستخدام نقطة اتصال من الهاتف
  ([المنتدى #69](https://github.com/makerspet/support/discussions/69)).
- تأكد من أن جدار الحماية في حاسوبك يقبل الاتصالات المحلية الواردة.
- جرّب تعطيل برنامج مكافحة الفيروسات. (بدأ Avast بحظر هذه المنافذ في ديسمبر 2025.)
- تحقق مما إذا كان عنوان IP لحاسوبك قد تغيّر. إن كان كذلك، فأعِد ضبط إعدادات WiFi وأدخل العنوان
  الجديد.

- كحل أخير، اربط المنافذ المنشورة بعنوان IPv4 لحاسوبك في أمر `docker run`. أصلح هذا المشكلة لمستخدم
  Windows كان يستطيع تنفيذ ping على الروبوت
  ([المنتدى #93](https://github.com/makerspet/support/discussions/93)):

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### أخطاء CRC متكررة أو «message(s) lost»

الأسطر المتكررة `RESULT_CRC_ERROR` و`N message(s) lost` في مخرجات ROS 2 (وحالات التوقف بسبب
«queue full» في RViz) تعني دائمًا تقريبًا فقدان حزم WiFi، لا عطلًا في LiDAR.

- أبقِ الروبوت والحاسوب قريبين من موجّه WiFi.
- استخدم شبكة مخصصة بتردد 2.4 GHz، وتجنّب الاستخدام الكثيف لشبكة WiFi أثناء عمل الروبوت: بث الفيديو،
  والتنزيلات الكبيرة، والمزامنة السحابية (OneDrive مثلًا).
- تحقق من أن الحاسوب لا يعاني نقصًا في المعالج أو الذاكرة، وأن البطارية ليست ضعيفة.
- أبعِد هوائي PCB في ESP32 بضعة سنتيمترات عن النحاس واللوحات الأخرى، من الأعلى والأسفل، مع توجيه
  طرف الهوائي/USB إلى الخارج. لا تحشر ESP32 بين LiDAR واللوحة الرئيسية. فضّل وحدة يبرز هوائيها خارج
  حافة اللوحة.
- إذا حدث ذلك في روبوت واحد فقط، فجرّب وحدة ESP32 معروفة بأنها سليمة. بعض الوحدات ضعيفة الإرسال
  ([المنتدى #47](https://github.com/makerspet/support/discussions/47)).

### أخطاء Micro-ROS في Serial Monitor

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

اضغط زر إعادة الضبط (EN) في ESP32.

## B.6 Docker وROS 2 على الحاسوب

### فشل `docker run` أو `docker pull`: «error during connect»

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

محرك Docker لا يعمل. شغّل Docker Desktop وحاول مجددًا.

### فشل `docker run`: «Ports are not available»

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

أعِد تشغيل حاسوب Windows.

### فشل `docker run`: اسم الحاوية «/makerspet» مستخدم بالفعل

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

لا تزال حاوية `makerspet` من المرة السابقة تعمل. أوقفها ثم نفّذ `docker run` مرة أخرى:

```
docker container stop makerspet
```

لتجنّب ذلك، اخرج من جميع أسطر أوامر الحاوية عند الانتهاء بدلًا من مجرد إغلاق نافذة PowerShell.

### RViz أو واجهة رسومية أخرى لا تبدأ: «could not connect to display»

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

على Windows، شغّل خادم X قبل تشغيل أي واجهة رسومية. على Ubuntu، تحقق من أنك استخدمت أمر `docker run`
الخاص بـ Ubuntu (الفصل 8)، لا أمر Windows.

### لا أستطيع تشغيل X11: اعرض الواجهات الرسومية عبر VNC بدلًا من ذلك

استخدم VNC (مثلًا بدلًا من XQuartz على Mac)؛ فـ TigerVNC وXfce موجودان في الصورة. شغّل الحاوية وخادم
VNC، ثم وجّه عارض VNC إلى `localhost:5901`:

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### أمر ROS 2 لا ينتهي حتى بعد Ctrl-C

من نافذة Bash أخرى في الحاوية، اعرض العمليات باستخدام `ps -al` وأنهِ عمليتَي `ros2` و`python3`
العالقتين بالأمر `kill` مع رقم العملية PID (هنا 334 و272):

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### فشل تثبيت WSL2 على Windows

اتبع [تعليمات تثبيت WSL](https://learn.microsoft.com/en-us/windows/wsl/install) من Microsoft
و[صفحة استكشاف أعطال WSL](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting).
كحل أخير، شغّل Ubuntu في آلة افتراضية (الملحق A)؛ وسيكون ROS 2 بطيء الاستجابة.

### كيف أحتفظ بتغييراتي عند إعادة تشغيل الحاوية؟

الحاوية الجديدة المنشأة من الصورة تفقد التغييرات التي أُجريت داخل الحاوية القديمة. احفظ الحاوية
العاملة في الصورة (commit)؛ ولنسخها احتياطيًا خارج حاسوبك، ادفعها إلى مستودعك الخاص على Docker Hub:

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

لصورة Jazzy، استخدم `kaiaai/kaiaai:jazzy`.

!!! warning
    لا تحفظ أو تنشر صورة تحتوي على أسرار، مثل بيانات اعتماد شبكة WiFi الخاصة بك.


### تشغيل أكثر من روبوت من حاسوب واحد

الأبسط: حاوية Docker واحدة لكل روبوت، لكل منها `--name` ومنفذ UDP خاص على المضيف. وجّه إعدادات WiFi
في كل روبوت إلى منفذه:

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

للحصول على فصل حقيقي لمساحات أسماء المواضيع (namespacing)، عدّل ملفات YAML في
`/ros_ws/src/makerspet_mini/config` (مثلًا
[`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml))، على طريقة
Turtlebot3. مع صورة Jazzy، تحصل كل حاوية على شبكتها الخاصة، فلا حاجة إلى `--ipc=host`.

### تشغيل جانب ROS 2 على Raspberry Pi (ARM64)

صورة Docker مخصصة لمعمارية x86-64 فقط، لذا على لوحة ARM64 مثل Raspberry Pi، ثبّت ROS 2 مباشرةً على
النظام:

1. ثبّت Ubuntu 22.04 على Pi.
2. ثبّت ROS 2 Iron باستخدام
   [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh)
   (أو تعليمات ROS 2 Iron الرسمية لـ Ubuntu).
3. ثبّت إضافات Kaia.ai باستخدام
   [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh).

لـ ROS 2 Jazzy، استخدم Ubuntu 24.04 مع
[`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh)
و[`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh).

!!! note
    لا يحمل روبوت الطقم أي Raspberry Pi؛ فـ Pi يحل محل الحاسوب فقط.

## B.7 مستشعر LiDAR

تحقق بالترتيب: LiDAR يدور، ثم ESP32 يلتقط بياناته، ثم البيانات تصل إلى ROS 2.

### مستشعر LiDAR لا يدور

يجب أن يبدأ LiDAR بالدوران بمجرد اتصال الروبوت بحاسوب ROS 2. إن لم يحدث ذلك:

- تحقق من توصيلات LiDAR.
- تحقق من أن طرازك موجود في [قائمة طرازات LiDAR المدعومة](https://github.com/kaiaai/kaiaai).
- تأكد من أن البرنامج الثابت وROS 2 كليهما مضبوطان على طرازك (انظر أدناه). كلاهما مضبوط افتراضيًا
  على LDROBOT LD14P.

### تحقق من أن ESP32 يلتقط بيانات LiDAR

بينما يدور LiDAR، راقب بيانات القياس عن بُعد في Serial Monitor. **يجب ألا تكون قيمة LiDAR RPM صفرًا:**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

تعني `LiDAR RPM 0.00` أن ESP32 لا يتلقى أي بيانات من LiDAR. تحقق من التوصيلات ومن إعداد الطراز.

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    الطرازات المتشابهة في الشكل ليست بالضرورة متوافقة. أحد المجمِّعين كان لديه LDROBOT LD14 (لا
    LD14P) فرأى `LiDAR RPM 0.00` ولم يظهر أي مسح في RViz؛ وحلّ LD14P المشكلة
    ([المنتدى #62](https://github.com/makerspet/support/discussions/62)).

### تحقق من أن بيانات LiDAR تصل إلى ROS 2

شغّل RViz:

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

يجب أن ترى نقاط LiDAR مباشرة. إن لم ترها، فاقرأ مخرجات طرفية ROS 2:

- تحقق من طراز LiDAR المطبوع (`LDS model ...`). إذا لم يكن طرازك، فإعداد جانب ROS 2 خاطئ (انظر
  أدناه).
- ابحث عن أخطاء CRC وأسطر «message(s) lost». تسببها شبكة WiFi غير الموثوقة (B.5)، وقد يسببها أيضًا
  طراز LiDAR خاطئ في إعداد ROS 2.

![طراز LiDAR المتوقع مطبوع؛ و«message(s) lost» تعني فقدان حزم WiFi. من المنتدى #25.](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### استخدام مستشعر LiDAR غير LD14P

غيّر الطراز في **موضعين**:

1. **البرنامج الثابت.** في القسم `lidar:` من `config.yaml`، علّق كل أسطر `model:` ما عدا سطر طرازك،
   ثم ارفع بيانات الـ sketch مرة أخرى. عند الإقلاع، يجب أن يطبع Serial Monitor العبارة `LIDAR model`
   متبوعة بطرازك.
2. **ROS 2.** في الحاوية، اضبط `lidar_model` في `/ros_ws/src/makerspet_mini/config/telem.yaml`
   (مثلًا `3IROBOTIX-DELTA-2G`). احفظ الحاوية (commit) للاحتفاظ بالتغيير (B.6).

([المنتدى #25](https://github.com/makerspet/support/discussions/25).) أدلة التوصيل:

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![Delta-2G موصول بمنفذ LiDAR في BDC-30P. من المنتدى #25.](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![توزيع دبابيس موصّل LDS02RR. من المنتدى #45.](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    يُخرج TX في Delta-2G جهد 5 V، لا 3.3 V. يمكنك وضع مقاومة (من 100 Ω إلى 10 kΩ) على التوالي مع
    TX ([المنتدى #25](https://github.com/makerspet/support/discussions/25)).

### محوّل أرخص تصنعه بنفسك لـ LDS02RR

إذا كانت تكلفة شحن المحوّل الرسمي لـ LDS02RR مرتفعة جدًا، فشغّل محرك LiDAR بمشغّل TB6612FNG موصول
وفق [مخطط LDS02RR-ADPT-V030](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf).
موضع الموصّل ظاهر في صور المنتج (وفي توزيع الدبابيس أعلاه، من
[المنتدى #45](https://github.com/makerspet/support/discussions/45))، فلا حاجة إلى فتح الغلاف. لم تعد
ملفات تصنيع المحوّل (CAM/CPL) تُنشر.

### أي دبابيس ESP32 تُستخدم لمنفذ UART الخاص بـ LiDAR؟ (ESP32-S3 وWROVER)

- **ESP32-S3:** المنفذ التسلسلي العتادي 1 على GPIO17 (TX) وGPIO18 (RX).
- **ESP32-WROVER:** الدبوسان GPIO16 وGPIO17 محجوزان لذاكرة PSRAM. انقل TX/RX الخاصين بـ LiDAR إلى
  GPIO32/33.

إذا توقف LiDAR قبل أن يبلغ سرعته (خطأ في RPM المحرك)، فارفع قيمة `scan_rpm_err_thresh` لتمنحه وقتًا
كي تتسارع دورته.

## B.8 رسم الخرائط والملاحة

### جهّز مكانك أولًا

- احجب (بالكرتون مثلًا) الأجسام التي لا يستطيع LiDAR اكتشافها: الأجسام السوداء (غير العاكسة)
  والشفافة، والأجسام الأدنى من مستوى الليزر، والأجسام الرفيعة جدًا مثل الشبك الدقيق المتباعد،
  والمرايا والأجسام شديدة الانعكاس، والأجسام المضاءة بضوء غني بالأشعة تحت الحمراء القريبة (ضوء
  الشمس، والمصابيح المتوهجة).
- لا يستطيع الروبوت القيادة فوق السجاد السميك أو العتبات التي يزيد ارتفاعها على نحو 5 mm (1/5″).
- أبقِ المشهد ثابتًا أثناء رسم الخريطة؛ لا تفتح الأبواب ولا تغلقها.
- أزل الفوضى، واترك مساحة واسعة بين العوائق.
- احجب المنحدرات. الأرضيات المائلة تُميل مستوى ليزر LiDAR وتُفسد الخريطة.

### أخطاء «Goal Failed»

لا يجد الروبوت مسارًا آمنًا، عادةً لأن العوائق متقاربة جدًا. فهو يرفض مسارًا يمر قريبًا جدًا من
عائق، حتى دون أن يلمسه.

- تأكد من أن لديك خريطة نظيفة.
- أزل العوائق، واترك مساحة واسعة بين ما تبقى منها.

![خريطة نظيفة.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

قد يُفشل الحاسوب البطيء الملاحة أيضًا. أخطاء مثل
`Transform data too old when converting from odom to map` تعني أن معالجة قياس المسافة (odometry)
استغرقت وقتًا طويلًا. أغلق البرامج الثقيلة، أو استخدم حاسوبًا أسرع.

السرعة، ونصف قطر التوسعة (inflation radius) (المسافة التي يحافظ عليها الروبوت عن العوائق)، وإعدادات
أخرى موجودة في `/ros_ws/src/makerspet_mini/config/navigation.yaml` داخل الحاوية
([على GitHub](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml)). للضبط
الدقيق، ابحث عن "ROS2 Nav2 tuning"؛ وإذا وجدت قيمًا أفضل، فأرجو أن تشاركها في المنتدى.

!!! note
    إذا غيّرت حجم الروبوت (في تصميمك الخاص)، فحدّثه في ملف `config.yaml` الخاص بالبرنامج الثابت،
    وفي URDF، وربما في `navigation.yaml`
    ([المنتدى #60](https://github.com/makerspet/support/discussions/60)).

### الخريطة مائلة أو مشوّهة

ارسم الخريطة ببطء، سواء أثناء القيادة المستقيمة أو الدوران؛ فالحركة السريعة تجعل SLAM يُميل الخريطة
بشدة. تحقق من المستشعرات أولًا باستخدام `ros2 launch kaiaai_bringup monitor_robot.launch.py`، ثم ارسم
الخريطة بالقيادة عبر التحكم عن بُعد. ابدأ بغرفة بسيطة (فيها عائق واحد في المنتصف).

إذا تشوّهت الخريطة تحديدًا أثناء حركة الروبوت، فتحقق أيضًا من معايرة المُشفِّرات (البند التالي).

### الخريطة تتشوه، أو الروبوت يخرج عن الخريطة (معايرة المُشفِّرات)

على الأرجح لا تطابق السرعة الفعلية للعجلات السرعة المطلوبة، وعادةً لأن قيمة PPR للمُشفِّر (النبضات
في الدورة) في `config.yaml` خاطئة.

1. اقرأ القيم الحية:

        ros2 param get /pet motor.encoder.ppr

    مفيدة أيضًا: `motor.left.encoder.now` و`motor.right.encoder.now` و`motor.left.rpm.now`
    و`motor.right.rpm.now` و`base.wheel.diameter` و`base.wheel.track`.

2. عُدّ نبضات المُشفِّر خلال دورة كاملة واحدة للعجلة واقسمها على 4. يضرب البرنامج الثابت قيمة PPR
   المضبوطة في 4 لحواف الإشارة التربيعية (quadrature)، لذا أدخل القيمة 1×.
3. اضبط قيمة PPR الصحيحة وقيمة Max RPM يستطيع المحرك بلوغها فعلًا، ثم ارفع بيانات الـ sketch مرة أخرى.


### المسح أو الخريطة ينزلقان جانبيًا عندما يقود الروبوت في خط مستقيم

إذا انزلق المسح أو الخريطة مع الروبوت أثناء القيادة المستقيمة، بينما يبدو الدوران صحيحًا (وقياس
المسافة معايَر)، فإن LiDAR مركّب بزاوية دوران مختلفة عن إطاره في URDF. أضف إزاحة yaw المطابقة إلى
`rpy` في مفصل الليزر؛ فإذا كان LiDAR مركّبًا مقلوبًا بزاوية 180 درجة، فأضف 3.14 rad.

### الروبوت يتحرك ببطء شديد أثناء الملاحة

وحدة التحكم في Nav2، لا التحكم عن بُعد، هي التي تحدد سرعة الملاحة. في `navigation.yaml`، في القسم
`controller_server`، تحت `FollowPath`:

- `max_vel_x`: أقصى سرعة أمامية بوحدة m/s (الافتراضي 0.22)، وهو المعامل الأهم. ارفعه تدريجيًا، مثلًا
  إلى 0.30، واضبط `max_speed_xy` على القيمة نفسها.
- `max_vel_theta`: أقصى سرعة دوران بوحدة rad/s (الافتراضي 1.0).
- `acc_lim_x` و`acc_lim_theta`: يمكنك رفعهما اختياريًا لبلوغ السرعة المطلوبة أسرع.

يذكر [`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml)
حد نظام الحركة بأنه `max_lin_vel: 0.4` m/s و`max_ang_vel: 7.72` rad/s (لمحرك 200 RPM، مخفّضًا إلى
90%)، لذا أبقِ `max_vel_x` أقل من 0.4 بهامش مريح. السرعة الأعلى تترك للمخطِّط وقتًا أقل للاستجابة،
لذا ارفع القيم بخطوات صغيرة واختبر.

أعِد تشغيل الملاحة بعد التعديل. للاحتفاظ بالتغيير، احفظ الحاوية (commit) بوسم الصورة التي تشغّلها:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### الروبوت يُصدر صوت طرق

إذا طبعت القطع بطابعة ثلاثية الأبعاد، فاضبط **Seam Position** على **Random** في برنامج التقطيع
(slicer) عند طباعة البكرة الحرة، وإلا فقد يجعلها خط الدرز (seam) تطرق. افعل الشيء نفسه للعجلات، وإلا
فقد يهتز الروبوت قليلًا (الملحق D).

## B.9 مخرجات Serial Monitor المرجعية

### إقلاع سليم: متصل بشبكة WiFi وبحاسوب ROS 2

روبوت يعمل بعد إعادة الضبط (مع حذف أسطر boot ROM):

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

التُقطت هذه المخرجات والروبوت يعمل بطاقة USB والبطارية مطفأة، ولهذا يظهر جهد يقارب 1 V وقيمة صفرية
لـ LiDAR RPM. مع تشغيل البطارية، توقّع جهد بطاريتك وقيمة غير صفرية لـ LiDAR RPM (B.7).

الموضع الذي تتوقف عنده المخرجات يدلك على مكان البحث:

- تتوقف عند `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`: وضع إعداد WiFi. اتصل بـ
  `KAIA.AI` واضبط الإعدادات (B.5).
- تكرر `Connecting to WiFi ...`: انظر «ESP32 لا يتصل بشبكة WiFi» (B.5).
- تكرر `Connecting to Micro-ROS agent ...`: انظر «ESP32 يتصل بشبكة WiFi، لكن ليس بحاسوب ROS 2» (B.5).

### رُفع البرنامج الثابت، لكن دون بيانات الـ sketch

تطبع وحدة ESP32-E الموجودة في الطقم:

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

ارفع بيانات الـ sketch (الفصل 3).
