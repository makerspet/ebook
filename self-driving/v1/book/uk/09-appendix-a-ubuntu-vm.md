# Додаток A. Запустіть Ubuntu у віртуальній машині під Windows

Відео (англійською): [How to set up Ubuntu 22.04 on a Windows PC - using a virtual machine](https://youtu.be/q9uG86FcqVA)
{: .video-link }

!!! note "Використовуйте це, лише якщо WSL2 не встановлюється"
    Я не рекомендую цей спосіб: з мого досвіду, у віртуальній машині ROS2 працює з затримками.
    Якщо можете, використовуйте WSL2.

Тут ви створите віртуальну машину (VM) у VMware Workstation Player, безкоштовному для особистого
використання, і встановите в неї Ubuntu 22.04. Потім продовжуйте з розділом 8, виконуючи всі
команди всередині VM. Arduino IDE можна залишити в Windows (розділ 2) і не встановлювати її у VM.

Вам знадобиться близько 50 GB вільного місця на диску й достатньо оперативної пам’яті, щоб
виділити VM щонайменше 4 GB; з 16 GB у ПК працювати комфортно.

## Встановіть VMware Workstation Player

1. Завантажте інсталятор VMware Workstation для Windows. Тепер він безкоштовний для особистого,
   навчального й комерційного використання, без ліцензійного ключа. У відео використано VMware
   Player 17.6.3.

    !!! tip "Де завантажити"
        Мені вдалося без проблем завантажити його з TechSpot (шукайте «VMware Workstation
        TechSpot»). Можна завантажити й напряму з Broadcom, але для цього потрібен обліковий запис
        Broadcom, і, з мого досвіду, це морока.

2. Запустіть інсталятор, прийміть ліцензійну угоду й клацніть **Next**.
3. На сторінці **Custom Setup** залиште стандартну папку
   (`C:\Program Files (x86)\VMware\VMware Player\`) і прапорець **Add VMware Workstation console tools
   into system PATH**. Клацніть **Next**.

    ![Сторінка Custom Setup.](yt:q9uG86FcqVA@0:36#crop=0.33,0.26,0.34,0.47)

4. На сторінці **User Experience Settings** виберіть параметри оновлень і Customer Experience та клацніть **Next**.

5. Залиште ярлики, клацніть **Next**, потім **Install**.

## Завантажте Ubuntu 22.04

1. Поки встановлюється VMware, знайдіть «Ubuntu 22.04 download», щоб потрапити на
   `releases.ubuntu.com/jammy/` (на момент запису — 22.04.5 LTS).
2. У блоці **Desktop image** клацніть **64-bit PC (AMD64) desktop image**. Файл `.iso` має розмір кілька гігабайтів.

![Завантажте 64-бітний образ для робочого столу.](yt:q9uG86FcqVA@0:59)

!!! tip
    Завантажуйте 22.04, а не найновіший випуск. Програмне забезпечення ROS2 для робота налаштовано під 22.04.

## Створіть віртуальну машину

1. Запустіть VMware Workstation Player і клацніть **Create a New Virtual Machine**.

2. Виберіть **Installer disc image file (iso)**, клацніть **Browse...** і вкажіть файл `.iso` з Ubuntu.
   VMware розпізнає «Ubuntu 64-bit 22.04.5» і використає Easy Install. Клацніть **Next**.

    ![Виберіть завантажений образ Ubuntu.](yt:q9uG86FcqVA@1:16#crop=0.175,0.24,0.27,0.5)

3. Введіть своє повне ім’я, ім’я користувача Ubuntu і пароль. Клацніть **Next**.

    ![Easy Install Information.](yt:q9uG86FcqVA@1:25#crop=0.175,0.24,0.27,0.5)

4. Назвіть VM, наприклад `Ubuntu 22.04`, і вкажіть **Location** поза OneDrive, наприклад
   `C:\Users\<you>\VM\Ubuntu 22.04`. Клацніть **Next**.

    ![Назвіть VM і зберігайте її поза OneDrive.](yt:q9uG86FcqVA@1:40#crop=0.175,0.24,0.27,0.5)

    !!! warning "Не зберігайте файли VM в OneDrive"
        Стандартне розташування — `...\OneDrive\Documents\Virtual Machines\`. OneDrive постійно
        створював би резервні копії величезних файлів VM, що весь час змінюються, і сповільнював би
        ваш ПК і мережу.

5. На сторінці **Specify Disk Capacity** я встановлюю **Maximum disk size** на `50` GB замість
   рекомендованих 20 GB і вибираю **Store virtual disk as a single file**. Файл збільшується за
   потреби. Клацніть **Next**.

    ![Диск 50 GB, один файл.](yt:q9uG86FcqVA@1:46#crop=0.175,0.24,0.27,0.5)

6. На сторінці **Ready to Create Virtual Machine** клацніть **Customize Hardware...**.
7. Налаштуйте **Memory** і **Processors**. У моєму ПК 16 GB і 8 ядер, тож я даю VM 8 GB (8192 MB)
   і 4 ядра. Виділіть щонайменше 4 GB. Клацніть **Close**.

    ![8 GB пам’яті й 4 процесорні ядра.](yt:q9uG86FcqVA@1:58#crop=0.075,0.08,0.47,0.83)

8. Залиште позначеним **Power on this virtual machine after creation** і клацніть **Finish**.

    ![Підсумок: диск 50 GB, 8192 MB пам’яті, 4 ядра CPU.](yt:q9uG86FcqVA@2:01#crop=0.175,0.24,0.27,0.5)

## Встановіть Ubuntu у VM

VM завантажується в інсталятор Ubuntu.

1. Виберіть розкладку клавіатури й клацніть **Continue**.
2. Виконуйте вказівки інсталятора. Стандартні налаштування підходять; диск, який він очищає, — це
   віртуальний диск VM, а не ваш диск Windows.
3. Коли з’явиться **Installation Complete**, клацніть **Restart Now**, а потім увійдіть у систему.

!!! warning
    Якщо Ubuntu запропонує оновитися до 24.04, відмовтеся. Програмному забезпеченню робота з цієї
    книги потрібна 22.04.

## Вилучіть непотрібне обладнання й налаштуйте мережу

1. Вимкніть VM: системне меню (вгорі праворуч) > **Power Off / Log Out** > **Power Off...**.
2. Якщо VMware покаже підказку **Removable Devices**, клацніть **OK**. Кожен USB-пристрій
   під’єднується або до Windows, або до VM, але не до обох одночасно.

3. У VMware Workstation Player клацніть правою кнопкою свою VM `Ubuntu 22.04` і виберіть **Settings...**.

    ![Відкрийте налаштування VM.](yt:q9uG86FcqVA@4:30#crop=0.045,0.085,0.46,0.7)

4. Виділіть і вилучіть (**Remove**) те, що залишилося після Easy Install: обидва приводи
   **CD/DVD (SATA)** (`.iso` з Ubuntu і `autoinst.iso`) і **Floppy** (`autoinst.flp`).

    ![Вилучіть приводи CD/DVD і дисковод.](yt:q9uG86FcqVA@4:42#crop=0.04,0.01,0.48,0.85)

5. Щоб VM була доступна з вашої локальної мережі, виберіть **Network Adapter** і змініть
   **Network connection** з **NAT** на **Bridged: Connected directly to the physical network**.
   Залиште позначеним **Replicate physical network connection state**.

    ![Встановіть мережеве підключення в режим Bridged.](yt:q9uG86FcqVA@4:52#crop=0.04,0.01,0.48,0.85)

    !!! tip "Чому Bridged?"
        З NAT віртуальна машина ховається за IP-адресою вашого ПК. Режим Bridged дає їй власну
        адресу у вашій мережі, як окремому комп’ютеру.

6. Клацніть **Configure Adapters** і позначте лише той фізичний адаптер, яким користуєтеся. Мій ПК
   працює через Wi-Fi, тож я залишаю лише **Realtek 8822CE Wireless LAN 802.11ac PCI-E NIC**. У вас
   назви будуть інші. Клацніть **OK**.

    ![Міст лише до адаптера Wi-Fi.](yt:q9uG86FcqVA@5:02#crop=0.045,0.045,0.2,0.29)

7. Клацніть **OK** і запустіть VM.

## Встановіть програмне забезпечення робота й під’єднайте USB-пристрої

Продовжуйте з розділом 8, щоб встановити Arduino, Docker і ROS2, виконуючи всі команди всередині VM.

Коли ви під’єднуєте USB-пристрій, наприклад плату ESP32 робота, VMware запитує, під’єднати його до
Windows (хоста) чи до VM.

![Під’єднайте USB-UART міст CP2102 від ESP32 до хоста або до VM.](yt:q9uG86FcqVA@5:26#crop=0.355,0.365,0.29,0.28)

- **Connect to the host**, якщо Arduino IDE працює в Windows.
- **Connect to a virtual machine** (`Ubuntu 22.04`), якщо Arduino IDE працює у VM.

Не позначайте **Remember my choice and do not ask again**, доки не будете впевнені.
