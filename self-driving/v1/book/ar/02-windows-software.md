# 2. ثبّت البرمجيات على حاسوب Windows

فيديو (بالإنجليزية): [Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

لهذا الفصل شطران. أولًا، ثبّت Arduino IDE مع أدوات ESP32 والبرنامج الثابت (firmware) للروبوت،
وتحقق من أن البرنامج الثابت يُترجَم (compile) بنجاح. ثانيًا، ثبّت جانب الحاسوب الذي يتحكم في
الروبوت: يعمل ROS2 على Linux، لذا ستضيف WSL2 وDocker Desktop وخادم X (لترى برامج Linux ذات
الواجهة الرسومية) وPowerShell، ثم تنزّل صورة برمجيات الروبوت.

تحتاج إلى حاسوب يعمل بنظام Windows 10 (أو أحدث) فيه 8 GB من الذاكرة RAM على الأقل واتصال
بالإنترنت، لكنك لا تحتاج إلى الروبوت. توقّع تنزيلات كبيرة وإعادة تشغيل الحاسوب مرة أو مرتين.

!!! note
    على Ubuntu Linux، انتقل مباشرةً إلى الفصل 8. وللمحاكاة فقط (الفصل 6)، تخطَّ جزء Arduino:
    ثبّت WSL2 وDocker Desktop وخادم X وPowerShell، ونزّل صورة Docker.

!!! tip "أي إصدار من Arduino IDE؟"
    يعمل كلا الإصدارين Arduino IDE 2.x و1.8.19. أنصح بالإصدار **1.8.19**: فهو مجرَّب وموثوق، ومجمَّد
    فلن يتغير من تحتك، بينما سبّب لي الإصدار 2.x بعض المتاعب. يشرح هذا الفصل الإصدار 2.x أولًا، ثم
    [1.8.19](#if-you-prefer-arduino-ide-1-8-19).

## ثبّت Arduino IDE 2

1. على arduino.cc، افتح **Software**، وتحت **Arduino IDE 2.x** نزّل أول خيار **Windows**
   (Win 10 and newer, 64 bits). استخدم الفيديو Arduino IDE 2.3.4.
   ![خيارات تنزيل Arduino IDE 2.](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. شغّل برنامج التثبيت، واقبل الإعدادات الافتراضية، ثم شغّل IDE. إذا سألك جدار حماية Windows، فانقر
   **Allow**.

## أضف أدوات Espressif ESP32

دماغ الروبوت هو ESP32، لذا يحتاج IDE إلى المترجم (compiler) وحزمة SDK الخاصين بـ ESP32 من Espressif.

1. اذهب إلى **File → Preferences**. في **Additional boards manager URLs**، الصق هذا الرابط وانقر
   **OK**:

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences: الصق رابط Espressif وانقر OK.](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. اذهب إلى **Tools → Board → Boards Manager**.
3. ابحث عن `Espressif`. في **esp32 by Espressif Systems**، اختر الإصدار **2.0.17**، لا الأحدث، وانقر
   **INSTALL**. ثم أغلق IDE.
   ![اختر الإصدار 2.0.17.](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "منذ تسجيل الفيديو"
    التزم بحزمة لوحات ESP32 بالإصدار **2.0.17**:

    - ليس **2.0.15**: فيه خلل في HardwareSerial، فيُترجَم البرنامج الثابت لكن مستشعر LiDAR لا يُرجع
      أي بيانات. يعمل الإصدار 2.0.16 أو أحدث؛ ويُنصح بالإصدار 2.0.17.
    - ليس **3.x**: فقد أُزيلت منه الدالتان `ledcAttachPin`/`ledcSetup` اللتان يستخدمهما البرنامج الثابت.

## نزّل مشروع البرنامج الثابت للروبوت {: #download-the-robot-firmware-project }

1. افتح [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) وانقر
   **Releases**.
   ![مستودع kaiaai/firmware؛ يقع Releases على اليمين.](yt:IOQBNl0O_tI@1:34)
2. في أحدث إصدار، وسّع **Assets** ونزّل **Source code (zip)**.
   ![نزّل Source code (zip).](yt:IOQBNl0O_tI@1:38)
3. افتح ملف ZIP (`firmware-0.8.6.zip` وقت كتابة هذا الكتاب) وادخل إلى المجلد `firmware-*` بداخله.
   يحتوي على `.arduinoIDE` و`kaiaai-esp32` و`libraries` و`tools` وبضعة ملفات.
   ![داخل المجلد firmware-*.](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. انسخ **كل** ما في ذلك المجلد إلى مجلد الـ sketch الخاص بـ Arduino، وهو عادةً
   `Documents\Arduino`. بذلك تثبّت مشروع البرنامج الثابت والإصدارات المختبرة من المكتبات التي
   يحتاج إليها.
   ![انسخ كل شيء إلى مجلد الـ sketch.](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    يظهر مجلد الـ sketch في **Sketchbook location** ضمن **File → Preferences**. مع OneDrive، قد
    يكون داخل OneDrive، كما في الفيديو.

## ثبّت إضافة Arduino IDE

تتولى الإضافة `arduino-spiffs-upload` لاحقًا رفع ملفات إعداد الروبوت إلى ESP32.

1. في ملف ZIP، ادخل إلى `.arduinoIDE`، ثم `plugins`.
2. انسخ كل ما فيه إلى مجلد إضافات Arduino IDE، وأنشئه إن لزم:

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    استبدل `YourUserName` باسم المستخدم الخاص بك في Windows.

    ![انسخ arduino-spiffs-upload-1.1.5.vsix إلى المجلد .arduinoIDE\plugins.](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## ترجم البرنامج الثابت

1. شغّل Arduino IDE. إذا عرض تحديثات للمكتبات أو اللوحات، فانقر **LATER**. فالإصدارات الأحدث
   قد تُفشل الترجمة.
   ![انقر LATER عند عروض التحديث.](yt:IOQBNl0O_tI@2:20)
2. اذهب إلى **File → Open** وافتح الـ sketch المسمى `kaiaai-esp32` من مجلد الـ sketch.
3. انقر محدد اللوحة، واختر **Select other board and port**، وابحث عن `doit`، واختر
   **DOIT ESP32 DEVKIT V1** وانقر **OK**. لا حاجة إلى منفذ للترجمة.
   ![اختر DOIT ESP32 DEVKIT V1.](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. انقر **Verify** (علامة الصح). قد تستغرق الترجمة بضع دقائق، ويجب أن تنتهي دون أخطاء مع ملخص
   لاستخدام الذاكرة.
   ![تُرجم البرنامج الثابت.](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "منذ تسجيل الفيديو"
    قد يستبدل Library Manager في Arduino IDE 2.x بصمت المكتبتين المرفقتين `MotorController` و`PID`
    بمكتبات تحمل الاسم نفسه من مؤلفين آخرين، فتظهر أخطاء مثل
    `use of deleted function MotorController()` أو `ledcAttachPin was not declared`. امنع ذلك بإعادة
    تسمية مكتبات kaiaai في `Documents\Arduino\libraries` (مثلًا إلى
    `MotorController_kaia`).

!!! tip "خطأ في الترجمة: `#error This code runs on ESP32`"
    لم تُختر أي لوحة ESP32. اخترها كما في الخطوة 3. إذا لم تظهر أي لوحات ESP32 في القائمة، فأضف
    أدوات Espressif أولًا.

## إن كنت تفضّل Arduino IDE 1.8.19 {: #if-you-prefer-arduino-ide-1-8-19 }

استخدم هذا بدلًا من IDE 2؛ وإلا فانتقل إلى [ثبّت WSL2 على Windows](#install-windows-wsl2).

1. في صفحة **Software** على arduino.cc، تحت **Legacy IDE (1.8.X)**، نزّل **Arduino IDE 1.8.19** لنظام
   Windows (Win 7 and newer). ثبّته وشغّله.
   ![Arduino IDE 1.8.19 في قسم Legacy IDE.](yt:IOQBNl0O_tI@2:56)
2. في **File → Preferences**، الصق رابط Espressif نفسه في **Additional Boards Manager URLs**.
   في **Tools → Board → Boards Manager**، ابحث عن `esp32`، واختر الإصدار **2.0.17** من
   **esp32 by Espressif Systems** وانقر **Install**.

<div class="pair" markdown="1">
![File → Preferences في IDE 1.8.19.](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager: esp32 2.0.17.](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. انسخ مشروع البرنامج الثابت إلى `Documents\Arduino` كما في
   [نزّل مشروع البرنامج الثابت للروبوت](#download-the-robot-firmware-project). مع IDE 1.8.19،
   يضيف المجلد `tools` المنسوخ الأمر **Tools → ESP32 Sketch Data Upload**؛ فتخطَّ خطوة الإضافة.
4. اذهب إلى **File → Open** وافتح `Documents\Arduino\kaiaai-esp32`.
5. اذهب إلى **Tools → Board → ESP32 Arduino** واختر **ESP32 Dev Module**.
   ![اختر ESP32 Dev Module.](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. انقر **Verify**. قد يستغرق ذلك بضع دقائق، ويجب أن ينتهي دون أخطاء.
   ![الترجمة في Arduino IDE 1.8.19.](yt:IOQBNl0O_tI@4:16)

## ثبّت WSL2 على Windows {: #install-windows-wsl2 }

يعمل ROS2، البرنامج الذي يتحكم في الروبوت، على Linux. ويشغّل WSL2 (Windows Subsystem for Linux)
نظام Linux على حاسوب Windows الخاص بك.

1. انقر **Start**، واكتب `cmd`، ثم اختر **Run as administrator** على **Command Prompt**.
   ![شغّل Command Prompt بصلاحيات المسؤول.](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. نفّذ هذا الأمر وانتظر حتى يُبلغ بالنجاح:

    ```
    wsl --install --no-distribution
    ```

    ![ثُبّت WSL2؛ أعد التشغيل لإكمال التثبيت.](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. أعد تشغيل حاسوبك.

!!! update "منذ تسجيل الفيديو"
    إذا فشل تثبيت WSL2، فاتبع تعليمات Microsoft لتثبيت WSL واستكشاف أعطاله وإصلاحها على
    learn.microsoft.com. وكحلٍّ أخير، شغّل Ubuntu في آلة افتراضية (الملحق A)، مع أن ذلك، بحسب
    تجربتي، يجعل ROS2 بطيء الاستجابة.

## ثبّت Docker Desktop

يثبّت Docker مجموعة كبيرة من برمجيات الروبوتات ويشغّلها دفعة واحدة.

1. اذهب إلى docs.docker.com/desktop/install/windows-install/ ونزّل
   **Docker Desktop for Windows - x86_64** (لحاسوب Intel أو AMD المعتاد).
   ![نزّل برنامج التثبيت x86_64.](yt:IOQBNl0O_tI@4:54)
2. شغّل `Docker Desktop Installer.exe`، وأبقِ **Add shortcut to desktop** محددًا وانقر **OK**.
3. عند ظهور **Installation succeeded**، انقر **Close and restart**.
   ![انقر Close and restart.](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    Docker Desktop مجاني للاستخدام الشخصي؛ أما الاستخدام التجاري في المؤسسات الكبيرة فيتطلب
    اشتراكًا مدفوعًا.

## ثبّت خادم X

يعرض خادم X الواجهة الرسومية لبرمجيات الروبوت العاملة على Linux، مثل عرض الخريطة، على سطح مكتب
Windows. يستخدم الفيديو VcXsrv.

1. افتح [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/) وانقر
   **Download**.
   ![نزّل VcXsrv من SourceForge.](yt:IOQBNl0O_tI@5:34)
2. شغّل برنامج تثبيت `vcxsrv` بالمكونات والمجلد الافتراضية.

## شغّل Docker Desktop وخادم X

1. شغّل **Docker Desktop** من أيقونته على سطح المكتب. لا حاجة إلى حساب: انقر **Skip** في شاشة
   تسجيل الدخول وفي الاستبيان. بعد أن يبدأ Docker Engine، أغلق النافذة؛ إذ يظل المحرك
   يعمل.

![بدء تشغيل Docker Engine.](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. شغّل **XLaunch** من سطح المكتب. في **Display settings**، اضبط **Display number** على `0`
   (صفر)، وأبقِ **Multiple windows** وانقر **Next**. اقبل بقية الإعدادات الافتراضية وانقر
   **Finish**.
   ![اضبط Display number على 0.](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    شغّل خادم X بعد كل إعادة تشغيل للحاسوب، قبل تشغيل أي واجهة رسومية للروبوت. إذا أبلغ RViz أو أي
    واجهة رسومية أخرى من ROS2 بالخطأ `could not connect to display`، فخادم X لا يعمل.

## ثبّت PowerShell

ستكتب أوامر Docker الخاصة بالروبوت في PowerShell.

1. افتح [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell) وانقر
   **Releases**.
   ![افتح إصدارات PowerShell.](yt:IOQBNl0O_tI@6:22)
2. في **Assets** الخاصة بأحدث إصدار، نزّل `PowerShell-<version>-win-x64.exe` (في الفيديو:
   `PowerShell-7.5.0-win-x64.exe`).
   ![نزّل الملف win-x64.exe.](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. شغّل برنامج التثبيت.
4. انقر **Start**، واكتب `powershell` وشغّل **PowerShell 7 (x64)**. ثبّته على شريط المهام.
   ![PowerShell 7 (x64)، لا Windows PowerShell الأقدم.](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## نزّل صورة برمجيات الروبوت

1. تأكد أن Docker Desktop يعمل.
2. في PowerShell، اكتب:

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![الأمر docker pull في PowerShell.](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. الصورة كبيرة. عند الانتهاء، يعرض PowerShell
   `Status: Downloaded newer image for kaiaai/kaiaai:iron`.
   ![اكتمل تنزيل الصورة.](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "فشل `docker pull` مع الخطأ `error during connect`"
    خطأ مثل هذا:

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    يعني أن محرك Docker لا يعمل. شغّل Docker Desktop، وانتظر حتى يبدأ المحرك، ثم أعد المحاولة.

!!! update "منذ تسجيل الفيديو"
    تتوفر أيضًا صورة ROS2 Jazzy، وهي `kaiaai/kaiaai:jazzy`. يستخدم هذا الكتاب صورة Iron،
    `kaiaai/kaiaai:iron`.

اكتمل تثبيت البرمجيات. بعد ذلك، سترفع البرنامج الثابت وتشغّل الروبوت لأول مرة.
