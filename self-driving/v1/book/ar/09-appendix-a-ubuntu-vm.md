# الملحق A. شغّل Ubuntu في آلة افتراضية على Windows

فيديو (بالإنجليزية): [How to set up Ubuntu 22.04 on a Windows PC - using a virtual machine](https://youtu.be/q9uG86FcqVA)
{: .video-link }

!!! note "لا تلجأ إلى هذا إلا إذا تعذّر تثبيت WSL2"
    لا أنصح بهذه الطريقة: من تجربتي، تجعل الآلة الافتراضية ROS 2 بطيء الاستجابة. استخدم WSL2 إن
    استطعت.

ستنشئ هنا آلة افتراضية (VM) باستخدام VMware Workstation Player، المجاني للاستخدام الشخصي، وتثبّت
عليها Ubuntu 22.04. ثم تتابع مع الفصل 8، منفّذًا كل أمر داخل الآلة الافتراضية. يمكنك إبقاء
Arduino IDE على Windows (الفصل 2) بدلًا من تثبيته في الآلة الافتراضية.

تحتاج إلى نحو 50 GB من المساحة الحرة على القرص، وذاكرة RAM تكفي لمنح الآلة الافتراضية 4 GB على
الأقل؛ ووجود 16 GB في الحاسوب يجعل العمل مريحًا.

## ثبّت VMware Workstation Player

1. نزّل مثبّت VMware Workstation لنظام Windows. أصبح الآن مجانيًا للاستخدام الشخصي والتعليمي
   والتجاري، دون مفتاح ترخيص. يستخدم الفيديو VMware Player 17.6.3.

    !!! tip "من أين تنزّله"
        كانت تجربتي جيدة في تنزيله من TechSpot (ابحث عن "VMware Workstation TechSpot"). يمكنك
        أيضًا تنزيله مباشرةً من Broadcom، لكن ذلك يتطلب حسابًا لدى Broadcom، وهو من تجربتي أمر
        مزعج.

2. شغّل المثبّت، واقبل اتفاقية الترخيص، وانقر **Next**.
3. في صفحة **Custom Setup**، أبقِ المجلد الافتراضي
   (`C:\Program Files (x86)\VMware\VMware Player\`) وخانة الاختيار **Add VMware Workstation console tools
   into system PATH**. انقر **Next**.

    ![صفحة Custom Setup.](yt:q9uG86FcqVA@0:36#crop=0.33,0.26,0.34,0.47)

4. في صفحة **User Experience Settings**، اختر خيارات التحديث وCustomer Experience التي تريدها وانقر **Next**.

5. أبقِ الاختصارات، وانقر **Next**، ثم **Install**.

## نزّل Ubuntu 22.04

1. أثناء تثبيت VMware، ابحث عن "Ubuntu 22.04 download" للوصول إلى `releases.ubuntu.com/jammy/`
   (كان الإصدار 22.04.5 LTS وقت التسجيل).
2. تحت **Desktop image**، انقر **64-bit PC (AMD64) desktop image**. حجم ملف `.iso` عدة غيغابايتات.

![نزّل صورة سطح المكتب بمعمارية 64 بت.](yt:q9uG86FcqVA@0:59)

!!! tip
    نزّل الإصدار 22.04، لا أحدث إصدار. برمجيات ROS 2 الخاصة بالروبوت مُعدّة للإصدار 22.04.

## أنشئ الآلة الافتراضية

1. شغّل VMware Workstation Player وانقر **Create a New Virtual Machine**.

2. اختر **Installer disc image file (iso)**، وانقر **Browse...** واختر ملف `.iso` الخاص بـ Ubuntu.
   يكتشف VMware النظام "Ubuntu 64-bit 22.04.5" وسيستخدم Easy Install. انقر **Next**.

    ![اختر صورة Ubuntu التي نزّلتها.](yt:q9uG86FcqVA@1:16#crop=0.175,0.24,0.27,0.5)

3. أدخل اسمك الكامل واسم المستخدم في Ubuntu وكلمة المرور. انقر **Next**.

    ![Easy Install Information.](yt:q9uG86FcqVA@1:25#crop=0.175,0.24,0.27,0.5)

4. سمِّ الآلة الافتراضية، مثلًا `Ubuntu 22.04`، واجعل **Location** خارج OneDrive، مثلًا
   `C:\Users\<you>\VM\Ubuntu 22.04`. انقر **Next**.

    ![سمِّ الآلة الافتراضية واحفظها خارج OneDrive.](yt:q9uG86FcqVA@1:40#crop=0.175,0.24,0.27,0.5)

    !!! warning "أبقِ ملفات الآلة الافتراضية بعيدًا عن OneDrive"
        الموقع الافتراضي هو `...\OneDrive\Documents\Virtual Machines\`. سيواصل OneDrive نسخ ملفات
        الآلة الافتراضية الضخمة والمتغيرة باستمرار احتياطيًا، فيبطئ حاسوبك وشبكتك.

5. في صفحة **Specify Disk Capacity**، أضبط **Maximum disk size** على `50` GB بدلًا من 20 GB
   الموصى بها، وأختار **Store virtual disk as a single file**. يكبر الملف حسب الحاجة. انقر **Next**.

    ![قرص بسعة 50 GB في ملف واحد.](yt:q9uG86FcqVA@1:46#crop=0.175,0.24,0.27,0.5)

6. في صفحة **Ready to Create Virtual Machine**، انقر **Customize Hardware...**.
7. اضبط **Memory** و**Processors**. في حاسوبي 16 GB و8 أنوية، لذا أمنح الآلة الافتراضية 8 GB
   (8192 MB) و4 أنوية. استخدم 4 GB على الأقل. انقر **Close**.

    ![ذاكرة 8 GB و4 أنوية معالج.](yt:q9uG86FcqVA@1:58#crop=0.075,0.08,0.47,0.83)

8. اترك **Power on this virtual machine after creation** محددًا وانقر **Finish**.

    ![الملخص: قرص 50 GB، وذاكرة 8192 MB، و4 أنوية معالج.](yt:q9uG86FcqVA@2:01#crop=0.175,0.24,0.27,0.5)

## ثبّت Ubuntu في الآلة الافتراضية

تُقلع الآلة الافتراضية في مثبّت Ubuntu.

1. اختر تخطيط لوحة المفاتيح وانقر **Continue**.
2. اتبع تعليمات المثبّت. إعداداته الافتراضية تعمل جيدًا؛ والقرص الذي يمسحه هو القرص الافتراضي للآلة
   الافتراضية، لا قرص Windows.
3. عندما تظهر **Installation Complete**، انقر **Restart Now**، ثم سجّل الدخول.

!!! warning
    إذا عرض عليك Ubuntu الترقية إلى 24.04، فارفض. برمجيات الروبوت في هذا الكتاب تحتاج إلى 22.04.

## أزل العتاد غير اللازم واضبط الشبكة

1. أوقف تشغيل الآلة الافتراضية: قائمة النظام (أعلى اليمين) > **Power Off / Log Out** > **Power Off...**.
2. إذا عرض VMware تلميح **Removable Devices**، فانقر **OK**. يتصل كل جهاز USB إما بـ Windows وإما
   بالآلة الافتراضية، لا بكليهما.

3. في VMware Workstation Player، انقر بزر الفأرة الأيمن على الآلة الافتراضية `Ubuntu 22.04` واختر **Settings...**.

    ![افتح إعدادات الآلة الافتراضية.](yt:q9uG86FcqVA@4:30#crop=0.045,0.085,0.46,0.7)

4. حدّد بقايا Easy Install وأزلها بـ **Remove**: محرّكَي **CD/DVD (SATA)** كليهما (ملف `.iso` الخاص
   بـ Ubuntu و`autoinst.iso`) و**Floppy** (`autoinst.flp`).

    ![أزل محرّكَي CD/DVD والقرص المرن.](yt:q9uG86FcqVA@4:42#crop=0.04,0.01,0.48,0.85)

5. لجعل الآلة الافتراضية قابلة للوصول من شبكتك المحلية، حدّد **Network Adapter** وغيّر
   **Network connection** من **NAT** إلى **Bridged: Connected directly to the physical network**.
   أبقِ **Replicate physical network connection state** محددًا.

    ![اضبط اتصال الشبكة على Bridged.](yt:q9uG86FcqVA@4:52#crop=0.04,0.01,0.48,0.85)

    !!! tip "لماذا Bridged؟"
        مع NAT تختبئ الآلة الافتراضية خلف عنوان IP لحاسوبك. أما Bridged فيمنحها عنوانًا خاصًا بها
        على شبكتك، كأنها حاسوب منفصل.

6. انقر **Configure Adapters** وحدّد فقط المحوّل الفعلي الذي تستخدمه. حاسوبي متصل عبر Wi-Fi، لذا
   أبقي فقط **Realtek 8822CE Wireless LAN 802.11ac PCI-E NIC**. ستختلف الأسماء لديك. انقر **OK**.

    ![الربط بمحوّل Wi-Fi وحده.](yt:q9uG86FcqVA@5:02#crop=0.045,0.045,0.2,0.29)

7. انقر **OK** وشغّل الآلة الافتراضية.

## ثبّت برمجيات الروبوت ووصّل أجهزة USB

تابع مع الفصل 8 لتثبيت Arduino وDocker وROS 2، منفّذًا كل أمر داخل الآلة الافتراضية.

عندما توصّل جهاز USB، مثل لوحة ESP32 الخاصة بالروبوت، يسألك VMware هل تريد توصيله بـ Windows (المضيف)
أم بالآلة الافتراضية.

![وصّل جسر CP2102 (USB إلى UART) الخاص بـ ESP32 بالمضيف أو بالآلة الافتراضية.](yt:q9uG86FcqVA@5:26#crop=0.355,0.365,0.29,0.28)

- **Connect to the host** إذا كان Arduino IDE يعمل على Windows.
- **Connect to a virtual machine** (`Ubuntu 22.04`) إذا كان Arduino IDE يعمل في الآلة الافتراضية.

لا تحدّد **Remember my choice and do not ask again** حتى تتأكد.
