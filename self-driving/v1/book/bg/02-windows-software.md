# 2. Инсталирайте софтуера на компютър с Windows

Видео (на английски): [Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

Тази глава има две части. Първо инсталирате Arduino IDE с инструментите за ESP32 и фърмуера на
робота и проверявате дали фърмуерът се компилира. После инсталирате софтуера на компютъра, който
управлява робота: ROS2 работи под Linux, затова добавяте WSL2, Docker Desktop, X сървър (за да
виждате графичните програми на Linux) и PowerShell, след което изтегляте образа със софтуера на
робота.

Трябва ви компютър с Windows 10 (или по-нов) с поне 8 GB RAM и интернет връзка, но не и роботът.
Очаквайте големи изтегляния и няколко рестартирания.

!!! note
    Под Ubuntu Linux преминете направо към глава 8. Ако ще използвате само симулация (глава 6),
    пропуснете частта за Arduino: инсталирайте WSL2, Docker Desktop, X сървъра и PowerShell и
    изтеглете образа на Docker.

!!! tip "Коя Arduino IDE?"
    Работят и Arduino IDE 2.x, и 1.8.19. Препоръчвам **1.8.19**: тя е изпитана и замразена, така
    че няма да се промени изневиделица, докато 2.x ми създаде някои главоболия. Тази глава описва
    първо 2.x, а после [1.8.19](#if-you-prefer-arduino-ide-1-8-19).

## Инсталирайте Arduino IDE 2

1. На arduino.cc отворете **Software** и под **Arduino IDE 2.x** изтеглете първия вариант за
   **Windows** (Win 10 and newer, 64 bits). Във видеото е използвана Arduino IDE 2.3.4.
   ![Вариантите за изтегляне на Arduino IDE 2.](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. Стартирайте инсталатора, приемете настройките по подразбиране и стартирайте IDE. Ако Windows
   Firewall попита, щракнете върху **Allow**.

## Добавете инструментите на Espressif за ESP32

Мозъкът на робота е ESP32, затова IDE се нуждае от компилатора и SDK на Espressif за ESP32.

1. Отворете **File → Preferences**. В **Additional boards manager URLs** поставете този URL адрес и
   щракнете върху **OK**:

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences: поставете URL адреса на Espressif и щракнете върху OK.](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. Отворете **Tools → Board → Boards Manager** (мениджър на платките).
3. Потърсете `Espressif`. За **esp32 by Espressif Systems** изберете версия **2.0.17**, а не
   най-новата, и щракнете върху **INSTALL**. След това затворете IDE.
   ![Изберете версия 2.0.17.](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "След записа на видеото"
    Останете на пакета за платки ESP32 версия **2.0.17**:

    - Не **2.0.15**: HardwareSerial в нея е повреден, така че фърмуерът се компилира, но LiDAR-ът
      не връща данни. 2.0.16 и по-новите работят; препоръчва се 2.0.17.
    - Не **3.x**: в нея са премахнати `ledcAttachPin`/`ledcSetup`, които фърмуерът използва.

## Изтеглете проекта с фърмуера на робота {: #download-the-robot-firmware-project }

1. Отворете [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) и щракнете върху
   **Releases**.
   ![Хранилището kaiaai/firmware; Releases е вдясно.](yt:IOQBNl0O_tI@1:34)
2. В последното издание разгънете **Assets** и изтеглете **Source code (zip)**.
   ![Изтеглете Source code (zip).](yt:IOQBNl0O_tI@1:38)
3. Отворете ZIP файла (към момента на писане `firmware-0.8.6.zip`) и влезте в папката `firmware-*`
   в него. Тя съдържа `.arduinoIDE`, `kaiaai-esp32`, `libraries`, `tools` и няколко файла.
   ![Съдържанието на папката firmware-*.](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. Копирайте **всичко** от тази папка в папката си за скечове на Arduino, обикновено
   `Documents\Arduino`. Така инсталирате проекта с фърмуера и тестваните версии на библиотеките,
   от които той се нуждае.
   ![Копирайте всичко в папката си за скечове.](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    Папката за скечове е показана като **Sketchbook location** във **File → Preferences**. Ако
    използвате OneDrive, тя може да е в OneDrive, както във видеото.

## Инсталирайте приставката за Arduino IDE

Приставката `arduino-spiffs-upload` по-късно качва конфигурационните файлове на робота в ESP32.

1. В ZIP файла влезте в `.arduinoIDE`, после в `plugins`.
2. Копирайте всичко от нея в папката за приставки на Arduino IDE, като я създадете, ако е нужно:

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    Заменете `YourUserName` с потребителското си име в Windows.

    ![Копирайте arduino-spiffs-upload-1.1.5.vsix в папката .arduinoIDE\plugins.](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## Компилирайте фърмуера

1. Стартирайте Arduino IDE. Ако предложи актуализации на библиотеки или платки, щракнете върху
   **LATER**. По-новите версии може да развалят компилирането.
   ![Щракнете върху LATER при предложенията за актуализация.](yt:IOQBNl0O_tI@2:20)
2. Отворете **File → Open** и отворете скеча `kaiaai-esp32` от папката си за скечове.
3. Щракнете върху избора на платка, изберете **Select other board and port**, потърсете `doit`,
   изберете **DOIT ESP32 DEVKIT V1** и щракнете върху **OK**. За компилиране не е нужен порт.
   ![Изберете DOIT ESP32 DEVKIT V1.](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. Щракнете върху **Verify** (отметката). Компилирането може да отнеме няколко минути и трябва да
   завърши без грешки и с обобщение на паметта.
   ![Фърмуерът е компилиран.](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "След записа на видеото"
    Library Manager на Arduino IDE 2.x може без предупреждение да замени включените библиотеки
    `MotorController` и `PID` с едноименни библиотеки от други автори, което води до грешки като
    `use of deleted function MotorController()` или `ledcAttachPin was not declared`. Предотвратете
    това, като преименувате библиотеките на kaiaai в `Documents\Arduino\libraries` (например на
    `MotorController_kaia`).

!!! tip "Грешка при компилиране: `#error This code runs on ESP32`"
    Не е избрана платка ESP32. Изберете я като в стъпка 3. Ако в списъка няма платки ESP32, първо
    добавете инструментите на Espressif.

## Ако предпочитате Arduino IDE 1.8.19 {: #if-you-prefer-arduino-ide-1-8-19 }

Използвайте това вместо IDE 2; иначе преминете към [Инсталирайте WSL2 за Windows](#install-windows-wsl2).

1. На arduino.cc, в **Software**, под **Legacy IDE (1.8.X)** изтеглете **Arduino IDE 1.8.19** за
   Windows (Win 7 and newer). Инсталирайте я и я стартирайте.
   ![Arduino IDE 1.8.19 в раздела Legacy IDE.](yt:IOQBNl0O_tI@2:56)
2. Във **File → Preferences** поставете същия URL адрес на Espressif в **Additional Boards Manager URLs**.
   В **Tools → Board → Boards Manager** потърсете `esp32`, изберете версия **2.0.17** на
   **esp32 by Espressif Systems** и щракнете върху **Install**.

<div class="pair" markdown="1">
![File → Preferences в IDE 1.8.19.](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager: esp32 2.0.17.](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. Копирайте проекта с фърмуера в `Documents\Arduino`, както в
   [Изтеглете проекта с фърмуера на робота](#download-the-robot-firmware-project). При IDE 1.8.19
   копираната папка `tools` добавя **Tools → ESP32 Sketch Data Upload**; пропуснете стъпката с приставката.
4. Отворете **File → Open** и отворете `Documents\Arduino\kaiaai-esp32`.
5. Отворете **Tools → Board → ESP32 Arduino** и изберете **ESP32 Dev Module**.
   ![Изберете ESP32 Dev Module.](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. Щракнете върху **Verify**. Може да отнеме няколко минути и трябва да завърши без грешки.
   ![Компилиране в Arduino IDE 1.8.19.](yt:IOQBNl0O_tI@4:16)

## Инсталирайте WSL2 за Windows {: #install-windows-wsl2 }

ROS2, софтуерът, който управлява робота, работи под Linux. WSL2 (Windows Subsystem for Linux)
изпълнява Linux на компютъра ви с Windows.

1. Щракнете върху **Start**, въведете `cmd` и при **Command Prompt** изберете **Run as administrator**.
   ![Стартирайте Command Prompt като администратор.](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. Изпълнете тази команда и изчакайте, докато съобщи за успех:

    ```
    wsl --install --no-distribution
    ```

    ![WSL2 е инсталирана; рестартирайте, за да завършите.](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. Рестартирайте компютъра.

!!! update "След записа на видеото"
    Ако WSL2 не се инсталира, следвайте инструкциите на Microsoft за инсталиране и отстраняване на
    проблеми с WSL на learn.microsoft.com. В краен случай стартирайте Ubuntu във виртуална машина
    (приложение A), макар че според моя опит така ROS2 работи накъсано.

## Инсталирайте Docker Desktop

Docker инсталира и изпълнява наведнъж голям набор от софтуер за роботика.

1. Отидете на docs.docker.com/desktop/install/windows-install/ и изтеглете
   **Docker Desktop for Windows - x86_64** (за типичен компютър с Intel или AMD).
   ![Изтеглете инсталатора за x86_64.](yt:IOQBNl0O_tI@4:54)
2. Стартирайте `Docker Desktop Installer.exe`, оставете отметнато **Add shortcut to desktop** и
   щракнете върху **OK**.
3. При **Installation succeeded** щракнете върху **Close and restart**.
   ![Щракнете върху Close and restart.](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    Docker Desktop е безплатен за лична употреба; за търговска употреба в по-големи предприятия е
    нужен платен абонамент.

## Инсталирайте X сървъра

X сървърът показва графичния интерфейс на софтуера на робота под Linux, например изгледа на
картата, на работния плот на Windows. Във видеото се използва VcXsrv.

1. Отворете [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/) и щракнете
   върху **Download**.
   ![Изтеглете VcXsrv от SourceForge.](yt:IOQBNl0O_tI@5:34)
2. Стартирайте инсталатора `vcxsrv` с компонентите и папката по подразбиране.

## Стартирайте Docker Desktop и X сървъра

1. Стартирайте **Docker Desktop** от иконата му на работния плот. Не е нужен акаунт: щракнете
   върху **Skip** на екрана за вход и на анкетата. След като Docker Engine стартира, затворете
   прозореца; Docker Engine продължава да работи.

![Docker Engine стартира.](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. Стартирайте **XLaunch** от работния плот. На **Display settings** задайте **Display number** на `0`
   (нула), оставете **Multiple windows** и щракнете върху **Next**. Приемете останалите настройки
   по подразбиране и щракнете върху **Finish**.
   ![Задайте Display number на 0.](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    Стартирайте X сървъра след всяко рестартиране на компютъра, преди да пуснете графичен
    интерфейс на робота. Ако RViz или друг графичен интерфейс на ROS2 съобщи
    `could not connect to display`, X сървърът не работи.

## Инсталирайте PowerShell

Командите на Docker за робота ще въвеждате в PowerShell.

1. Отворете [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell) и щракнете
   върху **Releases**.
   ![Отворете изданията на PowerShell.](yt:IOQBNl0O_tI@6:22)
2. В **Assets** на последното издание изтеглете `PowerShell-<version>-win-x64.exe` (във видеото
   `PowerShell-7.5.0-win-x64.exe`).
   ![Изтеглете файла win-x64.exe от Assets.](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. Стартирайте инсталатора.
4. Щракнете върху **Start**, въведете `powershell` и стартирайте **PowerShell 7 (x64)**. Закачете
   го в лентата на задачите.
   ![PowerShell 7 (x64), а не по-старият Windows PowerShell.](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## Изтеглете образа със софтуера на робота

1. Уверете се, че Docker Desktop работи.
2. В PowerShell въведете:

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![docker pull в PowerShell.](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. Образът е голям. Когато изтеглянето приключи, PowerShell показва
   `Status: Downloaded newer image for kaiaai/kaiaai:iron`.
   ![Образът е изтеглен.](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "`docker pull` завършва с `error during connect`"
    Грешка като тази:

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    означава, че Docker Engine не работи. Стартирайте Docker Desktop, изчакайте Docker Engine и
    опитайте отново.

!!! update "След записа на видеото"
    Наличен е и образ с ROS2 Jazzy, `kaiaai/kaiaai:jazzy`. Тази книга използва образа с Iron,
    `kaiaai/kaiaai:iron`.

Софтуерът е инсталиран. След това ще качите фърмуера и ще пуснете робота в действие.
