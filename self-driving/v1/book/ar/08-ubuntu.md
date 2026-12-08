# 8. استخدم حاسوب Ubuntu بدلًا من Windows

فيديو (بالإنجليزية): [Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

يكرر هذا الفصل الفصلين 2 و3 على حاسوب يعمل بنظام **Ubuntu 22.04**. الفروق هي: تمنح مستخدمك صلاحية
الوصول إلى المنافذ التسلسلية، وتثبّت مكوّنين من Python يحتاج إليهما برنامج الرفع الخاص بـ ESP32،
وتستخدم Docker Engine بدلًا من Docker Desktop، وتشارك شاشة X11 مع الحاوية بدلًا من تشغيل خادم X.
الخطوات المطابقة لما في Windows مختصرة هنا وتحيلك إلى الفصل 3.

خصّص نحو ساعة، إضافةً إلى وقت تنزيل صورة Docker. تحتاج إلى الروبوت مجمَّعًا، وكابل USB من أجل
ESP32، وشبكة WiFi بتردد 2.4 GHz.

![تثبيت البرمجيات والتشغيل الأولي على Ubuntu 22.04.](yt:fHPyjVdTNg4@0:21)

## ثبّت Arduino IDE 1.8.19

1. على موقع arduino.cc، انقر **Software**، ثم مرّر إلى **Legacy IDE (1.8.X)** ونزّل **Arduino IDE
   1.8.19** لنظام **Linux 64 bits**. (يتخطى **Just download** طلب التبرع.)

   ![نزّل Legacy IDE 1.8.19 لنظام Linux بمعمارية 64 بت.](yt:fHPyjVdTNg4@0:38)

2. افتح طرفية: انقر شبكة **Apps**، واكتب `terminal`، ثم انقر بزر الفأرة الأيمن على أيقونة Terminal
   واختر **Add to Favorites**.
3. فك ضغط الأرشيف (اضغط **Tab** لإكمال أسماء الملفات):

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![فك ضغط أرشيف Arduino.](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. شغّل سكربت التثبيت. يطلب كلمة مرورك لأنه يثبّت البرنامج على مستوى النظام:

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![ينتهي سكربت التثبيت بعبارة "done!".](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. في **Apps**، أضف **Arduino IDE** إلى المفضلة وشغّله.

## أضف أدوات ESP32

كما في الفصل 3.

1. في **File → Preferences**، الصق هذا في **Additional Boards Manager URLs**:

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![إضافة رابط لوحات Espressif.](yt:fHPyjVdTNg4@1:58)

2. في **Tools → Board → Boards Manager**، اضبط **Type** على **Contributed**، وابحث عن **esp32 by
   Espressif Systems**، واختر **2.0.17** ثم انقر **Install**.

   ![ثبّت esp32 بالإصدار 2.0.17.](yt:fHPyjVdTNg4@2:12)

3. اختر **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![اختر ESP32 Dev Module.](yt:fHPyjVdTNg4@2:25)

!!! update "منذ تسجيل الفيديو"
    ابقَ على حزمة لوحات ESP32 بالإصدار **2.0.17**. في الإصدار 2.0.15 يكون HardwareSerial معطوبًا:
    يُترجَم البرنامج الثابت لكن LiDAR لا يُرجع أي بيانات. وقد أزال الإصدار 3.x الدالتين
    `ledcAttachPin`/`ledcSetup` اللتين يحتاج إليهما البرنامج الثابت.

## امنح نفسك صلاحية الوصول إلى المنافذ التسلسلية وثبّت pyserial

على Ubuntu، لا يستطيع فتح المنافذ التسلسلية إلا أعضاء المجموعة `dialout`، كما يحتاج برنامج الرفع
الخاص بـ ESP32 (`esptool.py`) إلى إصلاحين في Python.

1. أضف مستخدمك إلى `dialout` (في الفيديو، `YOUR_USERNAME` هو `ilia`):

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. **أعِد تشغيل حاسوبك** لتسري عضوية المجموعة.

3. ثبّت pip ومكتبة Python للاتصال التسلسلي:

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![تم تثبيت pyserial.](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   تجاهل التحذير من أن `pyserial-miniterm` و`pyserial-ports` ليسا ضمن PATH؛ فلا يستخدمهما
   Arduino IDE.

!!! tip "فشل الرفع مع \"No module named 'serial'\""
    دون pyserial، ينتهي الرفع بالرسالتين `ModuleNotFoundError: No module named 'serial'`
    و`Error compiling for board ESP32 Dev Module.` نفّذ الأمرين أعلاه وارفع مرة أخرى.

## نزّل البرنامج الثابت وانسخه إلى مجلد الـ sketches

1. على [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)، انقر **Releases**، ثم وسّع
   **Assets** تحت أحدث إصدار ونزّل **Source code (tar.gz)**.

   ![نزّل أحدث إصدار من البرنامج الثابت.](yt:fHPyjVdTNg4@3:21)

2. فك ضغطه وانسخ محتوياته إلى مجلد الـ sketches، أي `~/Arduino`. يستخدم الفيديو الإصدار 0.8.4؛
   استخدم رقم الإصدار الموجود في ملفك:

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   يجب أن يعرض `ls` كلًّا من `kaiaai-esp32` (الـ sketch) و`libraries` و`LICENSE` و`README.md`
   و`tools`. يحتوي `tools` على الإضافة **ESP32FS** الخاصة بـ **ESP32 Sketch Data Upload**، فلا
   تحتاج، بخلاف Windows، إلى تثبيت إضافة SPIFFS منفصلة.

3. تستدعي أدوات الرفع الخاصة بـ ESP32 الأمر `python`، لكن Ubuntu 22.04 لا يحتوي إلا على `python3`.
   اربط بينهما:

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![نُسخ البرنامج الثابت وأُنشئ رابط python.](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    تعني الرسالة `ln: failed to create symbolic link '/usr/bin/python': File exists` أن الرابط موجود
    مسبقًا (من الحزمة `python-is-python3` مثلًا)؛ تخطَّ هذه الخطوة.

## ارفع البرنامج الثابت

1. أعِد تشغيل Arduino IDE ليتعرّف على المكتبات الجديدة وESP32FS.
2. افتح `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino` (**File → Open**).
3. **قبل** توصيل الروبوت، دوّن المنافذ الظاهرة في **Tools → Port**. على حاسوبي لا يوجد إلا
   `/dev/ttyS0`، وهو منفذ تسلسلي مدمج.

   ![قبل التوصيل، لا يظهر إلا /dev/ttyS0.](yt:fHPyjVdTNg4@4:23)

4. وصّل ESP32 ومفتاح تشغيل الروبوت على **OFF**.
5. في **Tools → Port**، اختر المنفذ الجديد، وهو عادةً `/dev/ttyUSB0`.

   ![اختر /dev/ttyUSB0.](yt:fHPyjVdTNg4@4:39)

    !!! tip
        أو نفّذ `ls /dev/ttyUSB*` قبل التوصيل وبعده؛ المدخل الجديد هو روبوتك.

6. انقر **Upload**. عندما تظهر في المخرجات `Connecting....`، اضغط مطوّلًا على **BOOT** لمدة 3–5 ثوانٍ.

   ![اضغط مطوّلًا على BOOT لمدة 3–5 ثوانٍ أثناء اتصال IDE.](yt:fHPyjVdTNg4@4:50)

## ارفع بيانات الإعداد

يحتوي المجلد `data` الخاص بالـ sketch على ملفات YAML تصف دبابيس ESP32 في اللوحة وخصائص الروبوت
(القاعدة وقطر العجلات، والمسافة بين العجلتين، ونوع المحرك، ونبضات المُشفِّر، وغير ذلك).

1. اضغط **Ctrl+K** (**Sketch → Show Sketch Folder**) وافتح المجلد `data`.
2. احتفظ بملف YAML الخاص بلوحتك وروبوتك واحذف ملفات `config*.yaml` الأخرى. بالنسبة إلى
   BLD-120MM-PACK (هيكل Mini، لوحة BDC-30P)، احتفظ بالملف `config_mini_bdc_30p.yaml`.

   ![احتفظ بالملف config_mini_bdc_30p.yaml.](yt:fHPyjVdTNg4@5:12)

3. أعِد تسميته إلى `config.yaml`.

   ![أعِد تسميته إلى config.yaml.](yt:fHPyjVdTNg4@5:22)

4. افصل ESP32 ثم أعِد توصيله.
5. اختر **Tools → ESP32 Sketch Data Upload** واضغط مطوّلًا على **BOOT** لمدة 3–5 ثوانٍ أثناء الاتصال.

   ![Tools → ESP32 Sketch Data Upload.](yt:fHPyjVdTNg4@5:41)

6. عند الانتهاء، افصل ESP32 وأعِد توصيله.

!!! update "فشل رفع SPIFFS على Ubuntu"
    أحيانًا تبني إضافة SPIFFS على Ubuntu الصورة (`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`)
    ثم تطبع `SPIFFS Upload failed!` دون أن تحاول الرفع. في هذه الحالة، ارفع البيانات مرة واحدة من
    حاسوب Windows (الفصل 3)، ثم تابع العمل على Ubuntu.

## اضبط WiFi الروبوت

1. افتح **Tools → Serial Monitor** بسرعة **115200** baud. يجب أن ترى إصدار البرنامج الثابت،
   و`SPIFFS mounted successfully`، و`/config.yaml found; loaded OK`،
   و`Setting up WiFi KAIA.AI; browse to http://192.168.4.1`.
2. انسخ عنوان IP لحاسوبك (لاحظ الحرف الكبير `I`):

    ```bash
    hostname -I
    ```

   ![إعداد WiFi جاهز (في الأعلى)؛ عنوان IP للحاسوب (في الأسفل).](yt:fHPyjVdTNg4@6:21)

    !!! note
        إذا طبع عدة عناوين (قد يكون أحدها خاصًا بـ Docker)، فاستخدم عنوان شبكتك المنزلية، مثل
        `192.168.1.x`.

3. وصّل حاسوبك بشبكة WiFi المسماة **KAIA.AI**.
4. افتح `http://192.168.4.1` في المتصفح، وأدخل اسم شبكتك ذات التردد 2.4 GHz في **SSID 2.4GHz**
   وكلمة مرورها في **WiFi Password**، والصق عنوان IP لحاسوبك في **Local PC IPv4**، ثم انقر
   **Connect**.

   ![صفحة Kaia.ai Robot Configurator.](yt:fHPyjVdTNg4@6:51)

5. أعِد توصيل حاسوبك بشبكة WiFi المحلية.
6. في Serial Monitor، يطبع الروبوت `Connecting to WiFi ...`؛ إذا بقي عالقًا، فاضغط **EN** (إعادة
   الضبط). بعد الاتصال، يحمّل `/network.yaml`، ويطبع طراز اللوحة وطراز LiDAR، ثم يكرر
   `Connecting to Micro-ROS agent 192.168.1.139 ...` مع عنوان IP لحاسوبك. هذا متوقع: فـ ROS 2 لا
   يعمل بعد.

   ![ينضم الروبوت إلى شبكة WiFi الخاصة بك.](yt:fHPyjVdTNg4@7:28)

## ثبّت Docker Engine

1. افتح صفحة Docker بعنوان [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/).
2. تحت **Install using the apt repository**، انسخ الخطوة 1 (*Set up Docker's apt repository*)
   ونفّذها في الطرفية. انسخها من صفحة Docker نفسها، لأنهم يحدّثونها.

   ![انسخ الخطوة 1 من صفحة Docker.](yt:fHPyjVdTNg4@7:51)

3. نفّذ الخطوة 2 (*Install the Docker packages*). وقت تسجيل الفيديو كانت:

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![تثبيت حزم Docker.](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. اختبره؛ يجب أن ترى **Hello from Docker!**:

    ```bash
    sudo docker run hello-world
    ```

   ![تم تثبيت Docker.](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    يبدأ كل أمر `docker` هنا بـ `sudo`. للاستغناء عنه، انظر صفحة Docker
    [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/).

## نزّل صورة برمجيات الروبوت

1. أبقِ [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) مفتوحًا عند **Launch ROS2/Kaia.ai
   (Docker only)**؛ أسطر `# Ubuntu` فيه هي الأوامر التالية.
2. اسحب الصورة (حجمها عدة غيغابايتات):

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![سحب kaiaai/kaiaai:iron.](yt:fHPyjVdTNg4@8:54)

## ثبّت Terminator

يقسم **Terminator** نافذة واحدة إلى ثلاثة أو أربعة أسطر أوامر ستحتاج إليها.

1. ثبّته:

    ```bash
    sudo apt install terminator
    ```

   ![تثبيت Terminator.](yt:fHPyjVdTNg4@9:13)

2. أضف **Terminator** إلى المفضلة وشغّله.
3. اضغط **Ctrl+Shift+O** (أو انقر بزر الفأرة الأيمن ثم **Split Horizontally**) لتقسيمه إلى جزأين.

   ![يقسم Ctrl+Shift+O النافذة.](yt:fHPyjVdTNg4@9:37)

## شغّل برمجيات الروبوت

1. في الجزء **العلوي**، شغّل الحاوية (نسخة Ubuntu من أمر `docker run` في الفصل 3):

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   مقارنةً بـ Windows:

   - يحفظ `-v ~/maps:/root/maps` الخرائط في `~/maps` بدلًا من `c:\maps`.
   - `-p 8888:8888/udp` هو منفذ وكيل micro-ROS الخاص بالروبوت؛ و`-p 4430:4430/tcp` هو المنفذ الإضافي
     نفسه كما في Windows.
   - تتيح `-e DISPLAY` و`-e QT_X11_NO_MITSHM=1` ووحدتا التخزين `/tmp/.X11-unix` و`${XAUTHORITY}`
     لـ RViz الرسم على سطح مكتبك، فلا حاجة إلى خادم X.

2. في الجزء **السفلي**، افتح سطر أوامر ثانيًا في الحاوية:

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![الجزءان كلاهما عند موجّه الحاوية root@...:/ros_ws#.](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## شغّل الروبوت لأول مرة

من هنا فصاعدًا، يسير كل شيء كما في الفصل 3.

1. في الجزء العلوي، ابدأ التشغيل الأولي:

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![يبدأ وكيل micro-ROS على المنفذ 8888.](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. افصل كابل USB، وركّب LiDAR إن كنت قد أزلته، وشغّل الروبوت (**ON**).

3. يتصل الروبوت، ويطبع الجزء العلوي بيانات القياس عن بُعد (telemetry)، ويبدأ LiDAR بالدوران.

   ![يدور LiDAR بمجرد اتصال الروبوت.](yt:fHPyjVdTNg4@10:41)

    !!! note
        الأسطر العرضية `1 message(s) lost` و`RESULT_CRC_ERROR` هي حزم WiFi مفقودة ولا ضرر منها.
        إذا تتابعت باستمرار أو توقف RViz، فانظر «أخطاء CRC متكررة» في الملحق B.

4. في الجزء السفلي، ابدأ التحكم عن بُعد بلوحة المفاتيح:

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   **w** للتقدم إلى الأمام، و**x** للرجوع إلى الخلف، و**a** و**d** للدوران يسارًا ويمينًا، و**space**
   للتوقف.

   ![التحكم عن بُعد في الجزء السفلي.](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## اعرض الروبوت مرئيًا

1. انقر بزر الفأرة الأيمن على الجزء العلوي، واختر **Split Horizontally**، وافتح سطر أوامر آخر في
   الحاوية:

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. شغّل العرض المرئي:

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![ثلاثة أجزاء: التشغيل الأولي، والمراقبة، والتحكم عن بُعد.](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. يعرض RViz مسح LiDAR وسهمًا أحمر يشير إلى اتجاه الروبوت. قُد الروبوت من جزء التحكم عن بُعد وراقب
   المسح وهو يتحرك.

   ![RViz أثناء القيادة بالمفاتيح d وa وspace.](yt:fHPyjVdTNg4@11:44)

## أوقف التشغيل

1. أغلق RViz.
2. اضغط **Ctrl+C** في كل جزء.
3. اكتب `exit` في الجزء العلوي. يزيل `--rm` الحاوية وينهي أسطر الأوامر الأخرى. أغلق
   Terminator.

   ![Ctrl+C في كل جزء، ثم exit في الجزء العلوي.](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

في المرة القادمة، يكفي أن تشغّل الحاوية، وتنفّذ `physical.launch.py`، وتشغّل الروبوت. وفي الفصول
التالية، استخدم أمر `sudo docker run` الوارد في هذا الفصل أينما عرضت تلك الفصول أمر Windows.

!!! tip "رسم الخرائط على Ubuntu"
    الخرائط المحفوظة في `/root/maps` داخل الحاوية تظهر في `~/maps` على حاسوبك. للمحاكاة، احذف
    `-p 4430:4430/tcp`:

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## بدائل

**ROS 2 دون Docker.** على Ubuntu 22.04، ثبّت ROS 2 Iron وحزم Kaia.ai بسكربتين من
[github.com/kaiaai/install](https://github.com/kaiaai/install). نفّذهما بمستخدمك العادي؛ فهما
يطلبان كلمة مرورك عندما يحتاجان إلى `sudo`:

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

أينما ينفّذ هذا الفصل `sudo docker exec -it makerspet bash`، افتح طرفية عادية بدلًا من ذلك.

**ROS 2 Jazzy.** صورة Jazzy، وهي `kaiaai/kaiaai:jazzy`، تبدأ على Linux بالسكربت `start_jazzy.sh`:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

ودون Docker، على Ubuntu 24.04:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "صورة Jazzy: أضف --ipc=host كلما استخدمت --net=host"
    تمرّر صورة Jazzy رسائل ROS 2 عبر الذاكرة المشتركة، ويستخدم `start_jazzy.sh` الخيار
    `--net=host`. في أمر `docker run` الخاص بك الذي يتضمن `--net=host`، أضف `--ipc=host`. دونه، ترى
    عقد ROS 2 الموجودة خارج الحاوية (على حاسوبك أو في حاوية `--net=host` أخرى) مواضيعها لكنها لا
    تستقبل أي رسائل. أما العقد داخل الحاوية، والروبوت، فتعمل في الحالتين.

**Raspberry Pi ولوحات ARM64 الأخرى.** صورة Docker مخصصة لمعمارية x86-64 فقط. ثبّت Ubuntu 22.04 على
Pi ونفّذ سكربتَي Iron أعلاه (أو اتبع تعليمات .deb الرسمية لتثبيت ROS 2 Iron على Ubuntu). أما لـ
Jazzy، فاستخدم Ubuntu 24.04 وسكربتَي Jazzy.

**Ubuntu في آلة افتراضية على Windows.** إذا لم يعمل WSL2، يمكنك اتباع هذا الفصل في آلة افتراضية
بنظام Ubuntu 22.04. لا أنصح بذلك: من تجربتي، تجعل الآلة الافتراضية ROS 2 بطيء الاستجابة. يمكنك أيضًا
رفع البرنامج الثابت من Windows (الفصل 3) وتشغيل ROS 2 وحده في الآلة الافتراضية.
