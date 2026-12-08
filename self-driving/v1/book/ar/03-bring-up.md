# 3. ارفع البرنامج الثابت وشغّل الروبوت لأول مرة

فيديو (بالإنجليزية): [Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

سترفع البرنامج الثابت (firmware) وإعداداته («بيانات الـ sketch») إلى ESP32، وتوصّل الروبوت بشبكة
WiFi الخاصة بك، وتشغّل برمجيات ROS2 على حاسوبك. في النهاية ستحرّك العجلات من لوحة المفاتيح وترى
بيانات LiDAR مباشرةً.

تحتاج إلى الروبوت المجمَّع (الفصل 1) وبرمجيات الحاسوب من الفصل 2. خصّص لذلك نحو
30 دقيقة.

## ارفع البرنامج الثابت

تستخدم هذه الخطوات Arduino IDE 2.x. مع IDE 1.8.19، انظر
[إن كنت تستخدم Arduino IDE 1.8.19](#ide1-upload) أدناه؛ لا تختلف إلا القوائم.

1. افتح الـ sketch المسمى `kaiaai-esp32`. إذا عرض IDE تحديثات للمكتبات أو اللوحات، فانقر **LATER**.

   ![أغلق النوافذ المنبثقة للتحديث. لا تحدّث.](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. وصّل ESP32 بحاسوبك عبر USB، ومفتاح التشغيل في اللوحة على وضع **off**.

   ![وصّل كابل USB بوحدة ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. في محدد اللوحة، اختر **DOIT ESP32 DEVKIT V1** ومنفذ COM الخاص بك (`COM3` في الفيديو).

   ![اختر اللوحة ومنفذ COM.](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. انقر **Upload** (السهم المتجه إلى اليمين). تستغرق الترجمة الأولى بعض الوقت.
5. عندما يظهر في المخرجات `Connecting....`، اضغط مع الاستمرار على **BOOT** لمدة 3 إلى 5 ثوانٍ
   لإدخال ESP32 في وضع التنزيل.

   <div class="pair" markdown="1">
   ![يبدأ الرفع بالاتصال…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…اضغط BOOT الآن لمدة 3–5 ثوانٍ.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "منذ تسجيل الفيديو"
    لا تحتاج بعض لوحات ESP32 إلى الضغط على BOOT؛ فإذا نجح الرفع دونه، فلا بأس. وإذا فشل مع
    `Failed to connect to ESP32: No serial data received`، فأعد المحاولة واضغط BOOT فور ظهور
    `Connecting...`.

6. تأكد من نجاح الرفع: تنتهي المخرجات بـ `Hash of data verified.`
   و`Hard resetting via RTS pin...`.

   ![نجح رفع البرنامج الثابت.](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. افتح **Tools → Serial Monitor** (المراقب التسلسلي) بسرعة **115200 baud** واضغط زر **EN** (إعادة
   الضبط) في ESP32.

   ![اضغط زر إعادة الضبط (EN) في ESP32.](frames/press_esp32_reset.jpg)

8. يقلع ESP32 ويطلب بيانات الـ sketch، كما هو متوقع:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![يطلب ESP32 بيانات الـ sketch.](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## ارفع بيانات الـ sketch

بيانات الـ sketch هي ملف إعداد الروبوت، `config.yaml`، إضافةً إلى صفحة الويب الخاصة بإعداد WiFi.
وهي تُخزَّن في منطقة منفصلة من ذاكرة الفلاش (SPIFFS)، لذا تُرفع على حدة.

1. **أغلق Serial Monitor**؛ فهو يحجز منفذ COM وسيفشل الرفع.
2. افتح **Sketch → Show Sketch Folder** وادخل إلى المجلد `data`. يحتوي على `config.yaml`،
   الذي يحمّله البرنامج الثابت عند التشغيل، وملفات إعداد لعتاد آخر، و`favicon.png`
   و`index.html`.

   ![المجلد data.](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. احذف كل ملفات `.yaml` **باستثناء** `config_mini_bdc_30p.yaml`، وهو ملف الإعداد الخاص بـ BLD-120MM-PACK
   مع اللوحة BDC-30P. أبقِ `favicon.png` و`index.html`.
4. أعد تسمية `config_mini_bdc_30p.yaml` إلى `config.yaml`. يحدد هذا الملف دبابيس ESP32 والمحركات وطراز LiDAR.

   <div class="pair" markdown="1">
   ![أبقِ ملف إعداد BDC-30P وحده…](yt:tKfVU1n5TjA@1:44)
   ![…وأعد تسميته إلى config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. انقر داخل نافذة الشيفرة، واضغط **Ctrl+Shift+P**، واكتب `Upload` وانقر
   **Upload SPIFFS to Pico/ESP8266/ESP32**. عند ظهور `Connecting....`، اضغط مع الاستمرار على **BOOT** لمدة 3 إلى 5 ثوانٍ.

   ![اختر Upload SPIFFS to Pico/ESP8266/ESP32.](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   تأكد من نجاح الرفع: يعرض IDE الرسالة **SPIFFS upload completed!**

   ![اكتمل رفع بيانات الـ sketch.](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. إذا فشل الرفع فورًا مع `ERROR: No port specified, check IDE menus.`، فأعد تشغيل IDE وأعد
   المحاولة. يحدث هذا كثيرًا.

   ![خطأ شائع في رفع SPIFFS.](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "إذا ظل رفع بيانات الـ sketch يفشل"
    - `Could not open COM3, the port doesn't exist`: أغلق Serial Monitor، وافحص كابل USB، وأعد
      المحاولة.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: أحد أسماء الملفات في `data` يتجاوز
      30 حرفًا.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: اخترت لوحة خاطئة في IDE.

    انظر الملحق B لمزيد من التفاصيل.

7. أغلق تبويب مخرجات SPIFFS Upload، وأعد فتح Serial Monitor واضغط **EN**. يحمّل ESP32 الملف
   `config.yaml` ويدخل وضع إعداد WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![حُمّل ملف الإعداد؛ الروبوت جاهز لإعداد WiFi.](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## إن كنت تستخدم Arduino IDE 1.8.19 {: #ide1-upload }

تخطَّ هذا القسم إن كنت تستخدم IDE 2.x. مع IDE 1.8.19، اتبع هذه الخطوات بدلًا من القسمين
السابقين.

### ارفع البرنامج الثابت

1. افتح الـ sketch المسمى `kaiaai-esp32`. إذا عرض IDE تحديثات للمكتبات أو اللوحات، فارفضها.
2. وصّل ESP32 بحاسوبك عبر USB، ومفتاح التشغيل في اللوحة على وضع **off**.

   ![وصّل كابل USB بوحدة ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. اختر **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![اختر ESP32 Dev Module.](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. اختر منفذ COM الخاص بك من **Tools → Port**.
5. انقر **Upload** (السهم المتجه إلى اليمين). تستغرق الترجمة الأولى بعض الوقت.
6. عندما يظهر في المخرجات `Connecting....`، اضغط مع الاستمرار على **BOOT** لمدة 3 إلى 5 ثوانٍ.

   ![اضغط BOOT الآن لمدة 3–5 ثوانٍ.](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "منذ تسجيل الفيديو"
    لا تحتاج بعض لوحات ESP32 إلى الضغط على BOOT؛ فإذا نجح الرفع دونه، فلا بأس. وإذا فشل مع
    `Failed to connect to ESP32: No serial data received`، فأعد المحاولة واضغط BOOT فور ظهور
    `Connecting...`.

7. انتظر حتى ينتهي الرفع وتأكد من نجاحه: تنتهي المخرجات بـ
   `Hash of data verified.` و`Hard resetting via RTS pin...`.

   ![رفع البرنامج الثابت في IDE 1.8.19.](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. افتح **Tools → Serial Monitor** واضبط سرعة الاتصال على **115200**.
9. اضغط زر **EN** (إعادة الضبط) في ESP32.

   ![اضغط زر إعادة الضبط (EN) في ESP32.](frames/press_esp32_reset.jpg)

10. تأكد من أن ESP32 يقلع بالبرنامج الثابت الجديد ويطلب بيانات الـ sketch:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![يقلع ESP32 بالبرنامج الثابت الجديد.](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### ارفع بيانات الـ sketch

1. **أغلق Serial Monitor.** فما دام مفتوحًا، يحجز منفذ COM ويفشل رفع بيانات
   الـ sketch.
2. افتح **Sketch → Show Sketch Folder** وادخل إلى المجلد `data`.
3. احذف كل ملفات `.yaml` **باستثناء** `config_mini_bdc_30p.yaml`. أبقِ `favicon.png`
   و`index.html`.
4. أعد تسمية `config_mini_bdc_30p.yaml` إلى `config.yaml`.

   ![أعد تسميته إلى config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. نفّذ **Tools → ESP32 Sketch Data Upload**.

   ![Tools → ESP32 Sketch Data Upload.](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. عندما يظهر في المخرجات `Connecting....`، اضغط مع الاستمرار على **BOOT** لمدة 3 إلى 5 ثوانٍ.

   <div class="pair" markdown="1">
   ![يظهر في المخرجات Connecting….](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…اضغط BOOT الآن لمدة 3–5 ثوانٍ.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. تأكد من نجاح الرفع: يعرض شريط الحالة **SPIFFS Image Uploaded** وتنتهي المخرجات
   بـ `Hash of data verified.` و`Hard resetting via RTS pin...`.

   ![نجح رفع بيانات الـ sketch.](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "إذا فشل رفع بيانات الـ sketch"
    - `Could not open COM3, the port doesn't exist`: أغلق Serial Monitor، وافحص كابل USB، وأعد
      المحاولة.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: أحد أسماء الملفات في `data` يتجاوز
      30 حرفًا.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: اخترت لوحة خاطئة في IDE.

    انظر الملحق B لمزيد من التفاصيل.

8. أعد فتح **Tools → Serial Monitor**.
9. اضغط زر **EN** (إعادة الضبط) في ESP32.
10. تأكد من أن ESP32 يحمّل `config.yaml` ويدخل وضع إعداد WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![يقلع ESP32 ويحمّل config.yaml.](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## اضبط إعدادات WiFi للروبوت

في وضع الإعداد (وضع AP) ينشئ ESP32 نقطة الاتصال الخاصة به، `KAIA.AI`. اتصل بها واستخدم صفحة ويب
لتعطي الروبوت اسم شبكة WiFi وكلمة مرورها وعنوان IP لحاسوبك، الذي تعمل عليه برمجيات
ROS2.

1. يكون مصباح النشاط (LED) الأزرق في ESP32 **مضاءً باستمرار** في وضع AP.

   ![مصباح النشاط مضاء باستمرار: وضع AP.](yt:tKfVU1n5TjA@4:04)

   | مصباح النشاط | ما يفعله الروبوت |
   |---|---|
   | مضاء باستمرار | وضع AP، ينتظر إعداد WiFi |
   | وميض بطيء، مرة كل ثانية | يتصل بشبكة WiFi الخاصة بك |
   | وميض بطيء جدًا، مرة كل 20 ثانية | متصل بشبكة WiFi، ويتصل بحاسوب ROS2 |
   | وميض سريع | متصل بحاسوب ROS2 |

2. على حاسوبك، في PowerShell أو `cmd.exe`، نفّذ:

    ```
    ipconfig
    ```

3. دوّن **IPv4 Address** تحت **Wireless LAN adapter Wi-Fi** (`192.168.1.113` في الفيديو)،
   لا عنوان محوّل VMware أو أي محوّل افتراضي آخر.

   ![دوّن IPv4 Address لمحوّل Wi-Fi.](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. وصّل حاسوبك بالشبكة المفتوحة **KAIA.AI**.

   ![اتصل بالشبكة KAIA.AI.](yt:tKfVU1n5TjA@4:34)

5. افتح `http://192.168.4.1` في المتصفح لتظهر صفحة **Kaia.ai Robot Configurator**.

   ![صفحة Kaia.ai Robot Configurator.](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. أدخل اسم شبكة WiFi في **SSID 2.4GHz** وكلمة مرورها في **WiFi Password**.
7. أدخل عنوان IPv4 لحاسوبك من الخطوة 3 في **Local PC IPv4** وانقر **Connect**.

   ![املأ بيانات WiFi وعنوان IP للحاسوب، ثم انقر Connect.](yt:tKfVU1n5TjA@5:06)

!!! warning "شبكة WiFi بتردد 2.4 GHz فقط"
    لا يستطيع ESP32 استخدام نطاق 5 GHz. إذا كان لموجّهك (router) اسما شبكتين منفصلين، فأدخل اسم
    شبكة 2.4 GHz (`NETGEAR48`، لا `NETGEAR48_5G`، في الفيديو).

8. تعرض الصفحة **Connecting to WiFi...** مع الإعدادات المحفوظة (`dest_port 8888` هو المنفذ الذي
   يستخدمه الروبوت للوصول إلى حاسوبك). يحفظها الروبوت في `/network.yaml`، ويعيد التشغيل وينضم إلى
   شبكة WiFi الخاصة بك:

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![أعاد الروبوت التشغيل وانضم إلى شبكة WiFi الخاصة بك.](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. تأكد من أن حاسوبك عاد للاتصال بشبكة WiFi الخاصة بك قبل المتابعة.

!!! note "إذا تغيّر عنوان IP لحاسوبك"
    مثلًا بعد إعادة تشغيل الموجّه، ينضم الروبوت إلى شبكة WiFi لكنه لا يجد الحاسوب. أعد ضبط إعدادات
    WiFi للروبوت (في نهاية هذا الفصل) وأدخل العنوان الجديد.

## شغّل برمجيات الروبوت على حاسوبك

1. تأكد أن Docker Desktop يعمل.

   ![يجب أن يكون Docker Desktop قيد التشغيل.](yt:tKfVU1n5TjA@5:30)

2. تأكد أن خادم X يعمل؛ فهو يعرض نوافذ برمجيات الروبوت (RViz) على سطح المكتب. في الفيديو
   هو VcXsrv، ويُشغَّل عبر XLaunch: اضبط **Display number** على `0`، ثم
   انقر **Next** حتى **Finish**.

   ![في XLaunch، اضبط Display number على 0.](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. افتح Windows PowerShell وشغّل حاوية برمجيات الروبوت:

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![شغّل الحاوية kaiaai/kaiaai:iron.](yt:tKfVU1n5TjA@5:54)

   يتغير المحث إلى شيء مثل `root@6028bbee19de:/ros_ws#`: سطر أوامر (shell) Linux داخل
   الحاوية. يتواصل الروبوت مع الحاسوب عبر المنفذ 8888/udp، ومن هنا `dest_port 8888`.

!!! tip "إذا فشل docker run"
    - `error during connect: ... dockerDesktopLinuxEngine ...`: شغّل Docker Desktop.
    - `Conflict. The container name "/makerspet" is already in use`: لا تزال حاوية جلستك السابقة
      تعمل. نفّذ `docker container stop makerspet` وأعد المحاولة. في المرة القادمة، اخرج من كل سطر
      أوامر بالأمر `exit` بدلًا من إغلاق النافذة.
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`: أعد تشغيل حاسوبك.

## شغّل الروبوت لأول مرة واختبر المحركات

1. افتح Serial Monitor في Arduino لمتابعة رسائل الروبوت.
2. ضع الروبوت على قاعدة مرتفعة، مثل صندوق صغير، لتدور العجلات بحرية.

   ![العجلات في الهواء.](yt:tKfVU1n5TjA@6:10)

3. اضبط مفتاح التشغيل على **on** واضغط **EN**. ينضم الروبوت إلى شبكة WiFi ويحاول الوصول إلى
   حاسوبك (`Connecting to Micro-ROS agent 192.168.1.113 ...`). إذا فشل الاتصال بشبكة WiFi، فاضغط **EN** مرة أخرى.
4. في سطر أوامر الحاوية، نفّذ:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![شغّل ملف التشغيل الخاص بالروبوت الحقيقي.](yt:tKfVU1n5TjA@6:26)

5. يتصل الروبوت، ويطبع Serial Monitor حالته دوريًا:

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![يُبلغ الروبوت عن حالته في Serial Monitor.](frames/telem_robot_status.jpg)

6. يومض مصباح النشاط الآن بسرعة.

!!! tip "اقرأ سطر الحالة"
    يعرض `Telem` سرعة دوران LiDAR، وسرعات العجلات، وجهد البطارية، وقوة إشارة WiFi (RSSI). **يجب ألا
    تكون قيمة LiDAR RPM صفرًا.** إذا بقيت `0.00`، فافحص أسلاك LiDAR وتحقق من أن `config.yaml` يطابق
    مستشعر LiDAR لديك (LD14P افتراضيًا).

!!! update "منذ تسجيل الفيديو: برامج مكافحة الفيروسات"
    قد تحجب برامج مكافحة الفيروسات اتصال الروبوت بحاسوبك. بدأ برنامج Avast لديّ يحجب هذه المنافذ في
    ديسمبر 2025. إذا انضم الروبوت إلى شبكة WiFi لكنه لم يتصل بالحاسوب أبدًا، فجرّب تعطيل
    برنامج مكافحة الفيروسات.

!!! tip "متصل بشبكة WiFi، لكن ليس بالحاسوب؟"
    إذا تكرر `Connecting to Micro-ROS agent ...` دون `success`:

    - تحقق من أن `physical.launch.py` يعمل داخل الحاوية.
    - تحقق من أن الروبوت والحاسوب على الشبكة نفسها، وأنها لا تمنع الأجهزة من التواصل فيما
      بينها («عزل العملاء» أو client isolation)، كما تفعل غالبًا شبكات المقاهي والمطاعم والجامعات.
    - تحقق من أن عنوان IP لحاسوبك لم يتغير.
    - تأكد أن حاسوبك يقبل الاتصالات المحلية الواردة وأن برنامج مكافحة الفيروسات لا
      يحجبها (انظر المربع أعلاه).

    انظر الملحق B لمزيد من التفاصيل.

7. في Windows Terminal، اضغط **Alt+Shift+-** لتقسيم النافذة أفقيًا وفتح جزء نافذة ثانٍ
   لـ PowerShell.
8. انقر داخله وافتح سطر أوامر آخر في الحاوية العاملة:

    ```
    docker exec -it makerspet bash
    ```

9. شغّل تطبيق التحكم عن بُعد:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![سطر أوامر ثانٍ في الحاوية يشغّل teleop_keyboard.](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "للمتقدمين: سجل الأوامر"
    في سطر أوامر الحاوية، اضغط مفتاحَي السهم **لأعلى** و**لأسفل** للتنقل بين أوامر الروبوت الشائعة.
    فقد حُمّلت مسبقًا في سجل bash عند بناء صورة Docker.

10. وجزء نافذة التحكم عن بُعد محدد، حرّك العجلات:
    - اضغط **w** مرارًا لزيادة السرعة إلى الأمام حتى الحد الأقصى. راقب ارتفاع قيمة RPM للعجلات في
      Serial Monitor.
    - اضغط **x** عدة مرات لإبطاء الحركة ثم الرجوع إلى الخلف.
    - اضغط **space** للتوقف، ثم **d** للدوران إلى اليمين.
    - اضغط **space** للتوقف، ثم **a** للدوران إلى اليسار.
    - اضغط **space** للتوقف.

    ![العجلات بالسرعة القصوى.](yt:tKfVU1n5TjA@7:12)

إذا دارت العجلتان في الاتجاه الصحيح، فالمحركات تعمل. وإذا لم تدر إحدى العجلتين، أو دارت في الاتجاه
الخاطئ، أو لم تدر إلا بالسرعة القصوى، فانظر الملحق B.

## افحص مستشعر LiDAR

1. أطفئ الروبوت وافصل كابل USB.
2. أعد تثبيت مستشعر LiDAR على أعمدة تثبيت LiDAR باستخدام **براغٍ M3 ذات رأس مستدير بتجويف سداسي**.

   ![أعد تثبيت مستشعر LiDAR.](yt:tKfVU1n5TjA@7:48)

3. انقر داخل أحد أجزاء نافذة PowerShell واضغط **Alt+Shift+-** لتقسيمه. إذا فُتح جزء في
   المكان الخطأ، فاكتب فيه `exit` وأعد المحاولة.
4. افتح سطر أوامر آخر في الحاوية وشغّل عرض بيانات LiDAR:

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![سطر أوامر ثالث يفتح RViz.](yt:tKfVU1n5TjA@8:14)

   تُفتح نافذة RViz فارغة.

5. شغّل الروبوت. النقاط البيضاء في RViz هي ما يراه مستشعر LiDAR؛ والسهم الأحمر يبيّن الاتجاه الذي
   يواجهه الروبوت.

   ![مسح LiDAR مباشر في RViz.](yt:tKfVU1n5TjA@8:41)

!!! warning "لا يُفتح RViz؟"
    تعني الرسالة `could not connect to display host.docker.internal:0.0` أن خادم X لا يعمل.
    شغّله (رقم العرض 0) وأعد تنفيذ الأمر.

!!! note
    ظهور أسطر `message(s) lost` و`RESULT_CRC_ERROR` من حين لآخر أمر طبيعي عبر WiFi. لتبقى نادرة،
    وفّر للروبوت إشارة WiFi قوية وأبقِ الشبكة هادئة أثناء عمل الروبوت: لا تبث فيديو مثلًا على حاسوب
    آخر أو هاتف متصل بشبكة WiFi نفسها.

## الإيقاف

1. أطفئ الروبوت.
2. اضغط **Ctrl+C** في كل سطر أوامر.
3. اكتب `exit` في كل سطر أوامر. الخروج من سطر أوامر `docker run` يوقف الحاوية، ويحذفها الخيار `--rm`
   ليبقى الاسم متاحًا في المرة القادمة.

بعد ذلك، سترسم خريطة لمكانك وتجعل الروبوت يقود نفسه متجنبًا العوائق.

## أعد ضبط إعدادات WiFi للروبوت

لتغيير شبكة WiFi أو عنوان IP لحاسوبك:

1. شغّل ESP32 (عبر USB أو البطارية).
2. اضغط **EN**، ثم اضغط مع الاستمرار على **BOOT** خلال ثانية واحدة. يومض المصباح بسرعة كبيرة جدًا.
3. استمر في الضغط حتى يصبح المصباح مضاءً باستمرار.
4. حرّر **BOOT**. يعيد ESP32 التشغيل في وضع AP؛ اضبط إعدادات WiFi مرة أخرى كما سبق.

<div class="pair" markdown="1">
![اضغط EN، ثم اضغط مع الاستمرار على BOOT.](yt:tKfVU1n5TjA@9:16)
![حرّر BOOT: وضع إعداد WiFi.](yt:tKfVU1n5TjA@9:24)
</div>

التوثيق الكامل واستكشاف الأعطال وإصلاحها:
[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/) والملحق B.
