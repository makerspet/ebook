# 2. Встановіть програмне забезпечення на ПК з Windows

Відео (англійською): [Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

Цей розділ складається з двох частин. Спершу встановіть Arduino IDE з інструментами для ESP32 і
прошивку робота та перевірте, що прошивка компілюється. Потім встановіть на ПК частину, яка керує
роботом: ROS2 працює під Linux, тож ви додасте WSL2, Docker Desktop, X-сервер (щоб бачити
графічні програми Linux) і PowerShell, а потім завантажите образ програмного забезпечення робота.

Вам потрібен ПК з Windows 10 (або новішою) щонайменше з 8 GB оперативної пам’яті й доступом до
інтернету, а робот — ні. Будьте готові до великих завантажень і кількох перезавантажень.

!!! note
    Якщо у вас Ubuntu Linux, переходьте натомість до розділу 8. Якщо вам потрібна лише симуляція
    (розділ 6), пропустіть частину про Arduino: встановіть WSL2, Docker Desktop, X-сервер і
    PowerShell та завантажте образ Docker.

!!! tip "Яку Arduino IDE вибрати?"
    Працюють і Arduino IDE 2.x, і 1.8.19. Я рекомендую **1.8.19**: вона перевірена часом і більше
    не змінюється, тож нічого не зламається несподівано, а з 2.x у мене були певні клопоти. Цей
    розділ спершу описує 2.x, потім [1.8.19](#if-you-prefer-arduino-ide-1-8-19).

## Встановіть Arduino IDE 2

1. На arduino.cc відкрийте **Software** і в блоці **Arduino IDE 2.x** завантажте перший варіант
   для **Windows** (Win 10 and newer, 64 bits). У відео використано Arduino IDE 2.3.4.
   ![Варіанти завантаження Arduino IDE 2.](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. Запустіть інсталятор, прийміть налаштування за замовчуванням і запустіть IDE. Якщо брандмауер
   Windows запитає дозвіл, клацніть **Allow**.

## Додайте інструменти Espressif для ESP32

«Мозок» робота — це ESP32, тож IDE потрібні компілятор і SDK для ESP32 від Espressif.

1. Відкрийте **File → Preferences**. У поле **Additional boards manager URLs** вставте цю URL-адресу
   й клацніть **OK**:

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences: вставте URL-адресу Espressif і клацніть OK.](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. Відкрийте **Tools → Board → Boards Manager**.
3. Знайдіть `Espressif`. Для **esp32 by Espressif Systems** виберіть версію **2.0.17**, а не
   найновішу, і клацніть **INSTALL**. Потім закрийте IDE.
   ![Виберіть версію 2.0.17.](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "Після запису відео"
    Залишайтеся на пакеті плат ESP32 версії **2.0.17**:

    - Не **2.0.15**: у ній зламано HardwareSerial, тож прошивка компілюється, але LiDAR не
      повертає даних. 2.0.16 і новіші працюють; рекомендовано 2.0.17.
    - Не **3.x**: у ній вилучено `ledcAttachPin`/`ledcSetup`, які використовує прошивка.

## Завантажте проєкт прошивки робота {: #download-the-robot-firmware-project }

1. Перейдіть на [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) і клацніть
   **Releases**.
   ![Репозиторій kaiaai/firmware; Releases праворуч.](yt:IOQBNl0O_tI@1:34)
2. В останньому релізі розгорніть **Assets** і завантажте **Source code (zip)**.
   ![Завантажте Source code (zip).](yt:IOQBNl0O_tI@1:38)
3. Відкрийте ZIP-архів (на момент написання — `firmware-0.8.6.zip`) і зайдіть у його папку `firmware-*`. У ній
   є `.arduinoIDE`, `kaiaai-esp32`, `libraries`, `tools` і кілька файлів.
   ![Уміст папки firmware-*.](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. Скопіюйте **все** з цієї папки до своєї папки скетчів Arduino, зазвичай
   `Documents\Arduino`. Так встановлюються проєкт прошивки й перевірені версії потрібних йому
   бібліотек.
   ![Скопіюйте все до своєї папки скетчів.](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    Шлях до папки скетчів показано як **Sketchbook location** у **File → Preferences**. Якщо ви
    користуєтеся OneDrive, вона може бути в OneDrive, як у відео.

## Встановіть плагін Arduino IDE

Плагін `arduino-spiffs-upload` згодом завантажуватиме на ESP32 конфігураційні файли робота.

1. У ZIP-архіві зайдіть у `.arduinoIDE`, потім у `plugins`.
2. Скопіюйте все звідти до папки плагінів Arduino IDE, створивши її за потреби:

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    Замініть `YourUserName` своїм ім’ям користувача Windows.

    ![Скопіюйте arduino-spiffs-upload-1.1.5.vsix до своєї папки .arduinoIDE\plugins.](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## Скомпілюйте прошивку

1. Запустіть Arduino IDE. Якщо вона пропонує оновити бібліотеки чи плати, клацніть **LATER**. Новіші
   версії можуть зламати компіляцію.
   ![Клацніть LATER у пропозиціях оновлення.](yt:IOQBNl0O_tI@2:20)
2. Відкрийте **File → Open** і відкрийте скетч `kaiaai-esp32` зі своєї папки скетчів.
3. Клацніть селектор плати, виберіть **Select other board and port**, знайдіть `doit`, виберіть
   **DOIT ESP32 DEVKIT V1** і клацніть **OK**. Для компіляції порт не потрібен.
   ![Виберіть DOIT ESP32 DEVKIT V1.](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. Клацніть **Verify** (галочка). Компіляція може тривати кілька хвилин і має завершитися без
   помилок, з підсумком використання пам’яті.
   ![Прошивку скомпільовано.](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "Після запису відео"
    Library Manager в Arduino IDE 2.x може непомітно замінити вбудовані бібліотеки `MotorController` і
    `PID` однойменними бібліотеками інших авторів, що спричиняє помилки на кшталт
    `use of deleted function MotorController()` або `ledcAttachPin was not declared`. Щоб цьому
    запобігти, перейменуйте бібліотеки kaiaai в `Documents\Arduino\libraries` (наприклад, на
    `MotorController_kaia`).

!!! tip "Помилка компіляції: `#error This code runs on ESP32`"
    Не вибрано плату ESP32. Виберіть її, як у кроці 3. Якщо в списку немає жодної плати ESP32,
    спершу додайте інструменти Espressif.

## Якщо ви віддаєте перевагу Arduino IDE 1.8.19 {: #if-you-prefer-arduino-ide-1-8-19 }

Використовуйте цей варіант замість IDE 2; інакше переходьте до розділу
[Встановіть WSL2 у Windows](#install-windows-wsl2).

1. На сторінці **Software** сайту arduino.cc у блоці **Legacy IDE (1.8.X)** завантажте
   **Arduino IDE 1.8.19** для Windows (Win 7 and newer). Встановіть і запустіть її.
   ![Arduino IDE 1.8.19 у блоці Legacy IDE.](yt:IOQBNl0O_tI@2:56)
2. У **File → Preferences** вставте ту саму URL-адресу Espressif у **Additional Boards Manager URLs**.
   У **Tools → Board → Boards Manager** знайдіть `esp32`, виберіть версію **2.0.17** пакета
   **esp32 by Espressif Systems** і клацніть **Install**.

<div class="pair" markdown="1">
![File → Preferences в IDE 1.8.19.](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager: esp32 2.0.17.](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. Скопіюйте проєкт прошивки до `Documents\Arduino`, як описано в
   [Завантажте проєкт прошивки робота](#download-the-robot-firmware-project). В IDE 1.8.19
   скопійована папка `tools` додає пункт **Tools → ESP32 Sketch Data Upload**; крок із плагіном пропустіть.
4. Відкрийте **File → Open** і відкрийте `Documents\Arduino\kaiaai-esp32`.
5. Відкрийте **Tools → Board → ESP32 Arduino** і виберіть **ESP32 Dev Module**.
   ![Виберіть ESP32 Dev Module.](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. Клацніть **Verify**. Це може тривати кілька хвилин і має завершитися без помилок.
   ![Компіляція в Arduino IDE 1.8.19.](yt:IOQBNl0O_tI@4:16)

## Встановіть WSL2 у Windows {: #install-windows-wsl2 }

ROS2, програмне забезпечення, яке керує роботом, працює під Linux. WSL2 (Windows Subsystem for Linux)
запускає Linux на вашому ПК з Windows.

1. Клацніть **Start**, введіть `cmd` і для **Command Prompt** виберіть **Run as administrator**.
   ![Запустіть Command Prompt від імені адміністратора.](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. Виконайте цю команду й зачекайте, доки вона не повідомить про успіх:

    ```
    wsl --install --no-distribution
    ```

    ![WSL2 встановлено; перезавантажте ПК, щоб завершити.](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. Перезавантажте ПК.

!!! update "Після запису відео"
    Якщо WSL2 не встановлюється, скористайтеся інструкціями Microsoft зі встановлення WSL і
    усунення несправностей на learn.microsoft.com. У крайньому разі запустіть Ubuntu у віртуальній
    машині (додаток A), хоча, з мого досвіду, тоді ROS2 працює з затримками.

## Встановіть Docker Desktop

Docker одним махом встановлює й запускає великий набір програм для робототехніки.

1. Перейдіть на docs.docker.com/desktop/install/windows-install/ і завантажте
   **Docker Desktop for Windows - x86_64** (для звичайного ПК з Intel або AMD).
   ![Завантажте інсталятор x86_64.](yt:IOQBNl0O_tI@4:54)
2. Запустіть `Docker Desktop Installer.exe`, залиште позначку **Add shortcut to desktop** і клацніть **OK**.
3. Коли з’явиться **Installation succeeded**, клацніть **Close and restart**.
   ![Клацніть Close and restart.](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    Docker Desktop безкоштовний для особистого використання; комерційне використання у великих
    компаніях потребує платної підписки.

## Встановіть X-сервер

X-сервер показує графічний інтерфейс програмного забезпечення робота під Linux, наприклад вікно з
картою, на робочому столі Windows. У відео використано VcXsrv.

1. Перейдіть на [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/) і клацніть
   **Download**.
   ![Завантажте VcXsrv із SourceForge.](yt:IOQBNl0O_tI@5:34)
2. Запустіть інсталятор `vcxsrv` зі стандартними компонентами й папкою.

## Запустіть Docker Desktop і X-сервер

1. Запустіть **Docker Desktop** через його значок на робочому столі. Обліковий запис не потрібен:
   клацніть **Skip** на екрані входу й в опитуванні. Коли Docker Engine запуститься, закрийте вікно;
   рушій продовжить працювати.

![Запуск Docker Engine.](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. Запустіть **XLaunch** з робочого столу. На екрані **Display settings** встановіть
   **Display number** на `0` (нуль), залиште **Multiple windows** і клацніть **Next**. Прийміть решту
   налаштувань за замовчуванням і клацніть **Finish**.
   ![Встановіть Display number на 0.](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    Запускайте X-сервер після кожного перезавантаження ПК, перш ніж відкривати будь-який графічний
    інтерфейс робота. Якщо RViz або інша графічна програма ROS2 повідомляє
    `could not connect to display`, X-сервер не запущено.

## Встановіть PowerShell

Команди Docker для робота ви вводитимете в PowerShell.

1. Перейдіть на [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell) і клацніть
   **Releases**.
   ![Відкрийте релізи PowerShell.](yt:IOQBNl0O_tI@6:22)
2. В **Assets** останнього релізу завантажте `PowerShell-<version>-win-x64.exe` (у відео —
   `PowerShell-7.5.0-win-x64.exe`).
   ![Завантажте файл win-x64.exe.](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. Запустіть інсталятор.
4. Клацніть **Start**, введіть `powershell` і запустіть **PowerShell 7 (x64)**. Закріпіть його на панелі завдань.
   ![PowerShell 7 (x64), а не старіший Windows PowerShell.](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## Завантажте образ програмного забезпечення робота

1. Переконайтеся, що Docker Desktop запущено.
2. У PowerShell введіть:

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![docker pull у PowerShell.](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. Образ великий. Коли завантаження завершиться, PowerShell покаже
   `Status: Downloaded newer image for kaiaai/kaiaai:iron`.
   ![Образ завантажено.](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "`docker pull` завершується помилкою `error during connect`"
    Помилка на кшталт цієї:

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    означає, що рушій Docker не запущено. Запустіть Docker Desktop, зачекайте, доки запуститься рушій,
    і спробуйте ще раз.

!!! update "Після запису відео"
    Також доступний образ ROS2 Jazzy, `kaiaai/kaiaai:jazzy`. У цій книзі використано образ Iron,
    `kaiaai/kaiaai:iron`.

Програмне забезпечення встановлено. Далі ви завантажите прошивку й запустите робота.
