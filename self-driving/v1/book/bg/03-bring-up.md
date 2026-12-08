# 3. Качете фърмуера и пуснете робота в действие

Видео (на английски): [Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

Качвате в ESP32 фърмуера и неговата конфигурация („данни на скеча“), свързвате робота към
своята WiFi мрежа и стартирате софтуера на ROS2 на компютъра. Накрая управлявате колелата от
клавиатурата и виждате данните от LiDAR-а на живо.

Трябват ви сглобеният робот (глава 1) и софтуерът на компютъра от глава 2. Предвидете около
30 минути.

## Качете фърмуера

Тези стъпки са за Arduino IDE 2.x. За IDE 1.8.19 вижте
[Ако използвате Arduino IDE 1.8.19](#ide1-upload) по-долу; различават се само менютата.

1. Отворете скеча `kaiaai-esp32`. Ако IDE предложи актуализации на библиотеки или платки, щракнете върху **LATER**.

   ![Затворете изскачащите прозорци за актуализация. Не актуализирайте.](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. Свържете ESP32 към компютъра през USB, като ключът за захранването на платката е **изключен**.

   ![Включете USB кабела в ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. В избора на платка изберете **DOIT ESP32 DEVKIT V1** и своя COM порт (`COM3` във видеото).

   ![Изберете платката и COM порта.](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. Щракнете върху **Upload** (стрелката надясно). Първото компилиране отнема известно време.
5. Когато в изхода се появи `Connecting....`, натиснете и задръжте **BOOT** за 3 до 5 секунди, за да
   превключите ESP32 в режим на изтегляне.

   <div class="pair" markdown="1">
   ![Качването започва да се свързва…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…натиснете BOOT за 3–5 секунди сега.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "След записа на видеото"
    При някои платки ESP32 не е нужно да натискате BOOT; ако качването успее и без това, всичко е
    наред. Ако завърши с `Failed to connect to ESP32: No serial data received`, опитайте отново и
    натиснете BOOT веднага щом се появи `Connecting...`.

6. Проверете дали качването е успешно: изходът завършва с `Hash of data verified.` и
   `Hard resetting via RTS pin...`.

   ![Фърмуерът е качен успешно.](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. Отворете **Tools → Serial Monitor** (сериен монитор) на **115200 baud** и натиснете бутона за рестарт (**EN**) на ESP32.

   ![Натиснете бутона за рестарт (EN) на ESP32.](frames/press_esp32_reset.jpg)

8. ESP32 стартира и, както се очаква, иска данни на скеча:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![ESP32 иска данни на скеча.](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## Качете данните на скеча

Данните на скеча са конфигурационният файл на робота, `config.yaml`, плюс уеб страницата за
настройка на WiFi. Те се намират в отделна област на флаш паметта (SPIFFS), затова се качват
отделно.

1. **Затворете Serial Monitor**; той държи COM порта и качването няма да успее.
2. Отворете **Sketch → Show Sketch Folder** и влезте в папката `data`. Тя съдържа `config.yaml`,
   който фърмуерът зарежда при включване, конфигурационни файлове за друг хардуер, `favicon.png` и
   `index.html`.

   ![Папката data.](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. Изтрийте всички файлове `.yaml` **освен** `config_mini_bdc_30p.yaml` – конфигурацията за
   BLD-120MM-PACK с платката BDC-30P. Запазете `favicon.png` и `index.html`.
4. Преименувайте `config_mini_bdc_30p.yaml` на `config.yaml`. Той задава пиновете на ESP32, моторите и модела на LiDAR-а.

   <div class="pair" markdown="1">
   ![Оставете само конфигурацията за BDC-30P…](yt:tKfVU1n5TjA@1:44)
   ![…и я преименувайте на config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. Щракнете в прозореца с кода, натиснете **Ctrl+Shift+P**, въведете `Upload` и щракнете върху
   **Upload SPIFFS to Pico/ESP8266/ESP32**. При `Connecting....` задръжте **BOOT** за 3 до 5 секунди.

   ![Изберете Upload SPIFFS to Pico/ESP8266/ESP32.](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   Проверете дали качването е успешно: IDE показва **SPIFFS upload completed!**

   ![Качването на данните на скеча завърши.](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. Ако веднага завърши с `ERROR: No port specified, check IDE menus.`, рестартирайте IDE и
   опитайте отново. Това се случва често.

   ![Честа грешка при качване на SPIFFS.](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "Ако качването на данните на скеча пак не успява"
    - `Could not open COM3, the port doesn't exist`: затворете Serial Monitor, проверете USB кабела,
      опитайте отново.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: име на файл в `data` е по-дълго
      от 30 знака.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: в IDE е избрана грешна платка.

    Повече вижте в приложение B.

7. Затворете раздела с изхода SPIFFS Upload, отворете отново Serial Monitor и натиснете **EN**.
   ESP32 зарежда `config.yaml` и влиза в режим на конфигуриране на WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![Конфигурацията е заредена; готово за конфигуриране на WiFi.](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## Ако използвате Arduino IDE 1.8.19 {: #ide1-upload }

Пропуснете този раздел, ако използвате IDE 2.x. При IDE 1.8.19 следвайте тези стъпки вместо
двата раздела по-горе.

### Качете фърмуера

1. Отворете скеча `kaiaai-esp32`. Ако IDE предложи актуализации на библиотеки или платки, откажете ги.
2. Свържете ESP32 към компютъра през USB, като ключът за захранването на платката е **изключен**.

   ![Включете USB кабела в ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Изберете **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Изберете ESP32 Dev Module.](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. Изберете своя COM порт в **Tools → Port**.
5. Щракнете върху **Upload** (стрелката надясно). Първото компилиране отнема известно време.
6. Когато в изхода се появи `Connecting....`, натиснете и задръжте **BOOT** за 3 до 5 секунди.

   ![Натиснете BOOT за 3–5 секунди сега.](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "След записа на видеото"
    При някои платки ESP32 не е нужно да натискате BOOT; ако качването успее и без това, всичко е
    наред. Ако завърши с `Failed to connect to ESP32: No serial data received`, опитайте отново и
    натиснете BOOT веднага щом се появи `Connecting...`.

7. Изчакайте качването да завърши и проверете дали е успешно: изходът завършва с
   `Hash of data verified.` и `Hard resetting via RTS pin...`.

   ![Качване на фърмуера в IDE 1.8.19.](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. Отворете **Tools → Serial Monitor** и задайте скорост **115200** baud.
9. Натиснете бутона за рестарт (**EN**) на ESP32.

   ![Натиснете бутона за рестарт (EN) на ESP32.](frames/press_esp32_reset.jpg)

10. Проверете дали ESP32 стартира новия фърмуер и иска данни на скеча:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![ESP32 стартира новия фърмуер.](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### Качете данните на скеча

1. **Затворете Serial Monitor.** Докато е отворен, той държи COM порта и качването на данните на
   скеча не успява.
2. Отворете **Sketch → Show Sketch Folder** и влезте в папката `data`.
3. Изтрийте всички файлове `.yaml` **освен** `config_mini_bdc_30p.yaml`. Запазете `favicon.png` и
   `index.html`.
4. Преименувайте `config_mini_bdc_30p.yaml` на `config.yaml`.

   ![Преименувайте го на config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. Изпълнете **Tools → ESP32 Sketch Data Upload**.

   ![Tools → ESP32 Sketch Data Upload.](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. Когато в изхода се появи `Connecting....`, натиснете и задръжте **BOOT** за 3 до 5 секунди.

   <div class="pair" markdown="1">
   ![В изхода се появява Connecting….](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…натиснете BOOT за 3–5 секунди сега.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. Проверете дали качването е успешно: лентата на състоянието показва **SPIFFS Image Uploaded**, а
   изходът завършва с `Hash of data verified.` и `Hard resetting via RTS pin...`.

   ![Данните на скеча са качени успешно.](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "Ако качването на данните на скеча не успява"
    - `Could not open COM3, the port doesn't exist`: затворете Serial Monitor, проверете USB кабела,
      опитайте отново.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: име на файл в `data` е по-дълго
      от 30 знака.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: в IDE е избрана грешна платка.

    Повече вижте в приложение B.

8. Отворете отново **Tools → Serial Monitor**.
9. Натиснете бутона за рестарт (**EN**) на ESP32.
10. Проверете дали ESP32 зарежда `config.yaml` и влиза в режим на конфигуриране на WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![ESP32 стартира и зарежда config.yaml.](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## Настройте WiFi на робота

В режим на конфигуриране (AP) ESP32 създава собствена точка за достъп, `KAIA.AI`. Свържете се с
нея и чрез уеб страница въведете името и паролата на своята WiFi мрежа и IP адреса на компютъра,
на който работи софтуерът на ROS2.

1. В режим AP синият светодиод за активност на ESP32 **свети постоянно**.

   ![Светодиодът за активност свети постоянно: режим AP.](yt:tKfVU1n5TjA@4:04)

   | Светодиод за активност | Какво прави роботът |
   |---|---|
   | Свети постоянно | Режим AP, чака конфигуриране на WiFi |
   | Мига бавно, веднъж в секунда | Свързва се към вашата WiFi мрежа |
   | Мига много бавно, веднъж на 20 секунди | Свързан е към WiFi, свързва се към компютъра с ROS2 |
   | Мига бързо | Свързан е към компютъра с ROS2 |

2. На компютъра, в PowerShell или `cmd.exe`, изпълнете:

    ```
    ipconfig
    ```

3. Запишете **IPv4 Address** под **Wireless LAN adapter Wi-Fi** (`192.168.1.113` във видеото), а не
   този на VMware или друг виртуален адаптер.

   ![Запишете IPv4 Address на адаптера Wi-Fi.](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. Свържете компютъра към отворената мрежа **KAIA.AI**.

   ![Свържете се към KAIA.AI.](yt:tKfVU1n5TjA@4:34)

5. Отворете в браузъра `http://192.168.4.1`, за да заредите **Kaia.ai Robot Configurator**.

   ![Kaia.ai Robot Configurator.](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. Въведете името на своята WiFi мрежа в **SSID 2.4GHz** и паролата ѝ в **WiFi Password**.
7. Въведете IPv4 адреса на компютъра от стъпка 3 в **Local PC IPv4** и щракнете върху **Connect**.

   ![Попълнете WiFi и IP адреса на компютъра, после щракнете върху Connect.](yt:tKfVU1n5TjA@5:06)

!!! warning "Само WiFi на 2.4 GHz"
    ESP32 не може да използва 5 GHz. Ако рутерът ви има отделни имена на мрежите, въведете това за
    2.4 GHz (във видеото `NETGEAR48`, а не `NETGEAR48_5G`).

8. Страницата показва **Connecting to WiFi...** със запазените настройки (`dest_port 8888` е портът,
   през който роботът се свързва с компютъра ви). Роботът ги записва в `/network.yaml`,
   рестартира и се свързва към вашата WiFi мрежа:

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![Роботът рестартира и се свърза към вашата WiFi мрежа.](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. Преди да продължите, се уверете, че компютърът отново е свързан към вашата WiFi мрежа.

!!! note "Ако IP адресът на компютъра се промени"
    Например след рестартиране на рутера роботът се свързва към WiFi, но не намира компютъра.
    Нулирайте настройките на WiFi на робота (в края на тази глава) и въведете новия адрес.

## Стартирайте софтуера на робота на компютъра

1. Уверете се, че Docker Desktop работи.

   ![Docker Desktop трябва да работи.](yt:tKfVU1n5TjA@5:30)

2. Уверете се, че X сървърът работи; той показва прозорците на софтуера на робота (RViz) на
   работния плот. Във видеото това е VcXsrv, стартиран с XLaunch: задайте **Display number** на `0`,
   после щракайте върху **Next** до **Finish**.

   ![В XLaunch задайте Display number на 0.](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. Отворете Windows PowerShell и стартирайте контейнера със софтуера на робота:

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![Стартирайте контейнера kaiaai/kaiaai:iron.](yt:tKfVU1n5TjA@5:54)

   Подканата се променя на нещо като `root@6028bbee19de:/ros_ws#`: команден ред на Linux вътре в
   контейнера. Роботът комуникира с компютъра през порт 8888/udp, оттам и `dest_port 8888`.

!!! tip "Ако docker run не успява"
    - `error during connect: ... dockerDesktopLinuxEngine ...`: стартирайте Docker Desktop.
    - `Conflict. The container name "/makerspet" is already in use`: контейнерът от предишната ви
      сесия още работи. Изпълнете `docker container stop makerspet` и опитайте отново. Следващия път
      излизайте от всеки команден ред с `exit`, вместо да затваряте прозореца.
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`: рестартирайте компютъра.

## Пуснете робота в действие и тествайте моторите

1. Отворете Serial Monitor на Arduino, за да следите съобщенията на робота.
2. Поставете робота на подставка, например малка кутия, така че колелата да се въртят свободно.

   ![Колелата във въздуха.](yt:tKfVU1n5TjA@6:10)

3. **Включете** ключа за захранването и натиснете **EN**. Роботът се свързва към вашата WiFi мрежа
   и се опитва да достигне компютъра (`Connecting to Micro-ROS agent 192.168.1.113 ...`). Ако
   свързването към WiFi не успее, натиснете **EN** отново.
4. В командния ред на контейнера изпълнете:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Стартирайте launch файла за физическия робот.](yt:tKfVU1n5TjA@6:26)

5. Роботът се свързва и Serial Monitor периодично извежда състоянието му:

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![Роботът съобщава състоянието си в Serial Monitor.](frames/telem_robot_status.jpg)

6. Сега светодиодът за активност мига бързо.

!!! tip "Как да четете реда със състоянието"
    `Telem` показва скоростта на LiDAR-а, скоростите на колелата, напрежението на батерията и
    силата на WiFi сигнала (RSSI). **LiDAR RPM не трябва да е нула.** Ако остава `0.00`, проверете
    проводниците на LiDAR-а и дали `config.yaml` отговаря на вашия LiDAR (по подразбиране LD14P).

!!! update "След записа на видеото: антивирусна програма"
    Антивирусната програма може да блокира връзката на робота с компютъра. Моят Avast започна да
    блокира тези портове през декември 2025 г. Ако роботът се свързва към WiFi, но никога не се
    свързва с компютъра, опитайте да изключите антивирусната програма.

!!! tip "Свързан към WiFi, но не и към компютъра?"
    Ако `Connecting to Micro-ROS agent ...` се повтаря без `success`:

    - Проверете дали `physical.launch.py` работи в контейнера.
    - Проверете дали роботът и компютърът са в една и съща мрежа и дали тя не пречи на устройствата
      да комуникират помежду си (изолация на клиентите, client isolation), както често правят
      мрежите в кафенета, ресторанти и университети.
    - Проверете дали IP адресът на компютъра не се е променил.
    - Уверете се, че компютърът приема входящи локални връзки и антивирусната програма не ги
      блокира (вижте карето по-горе).

    Повече вижте в приложение B.

7. В Windows Terminal натиснете **Alt+Shift+-**, за да разделите прозореца хоризонтално и да
   отворите втори панел с PowerShell.
8. Щракнете в него и отворете още един команден ред в работещия контейнер:

    ```
    docker exec -it makerspet bash
    ```

9. Стартирайте приложението за дистанционно управление:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![Втори команден ред в контейнера изпълнява teleop_keyboard.](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "За напреднали: история на командите"
    В командния ред на контейнера натискайте стрелките **нагоре** и **надолу**, за да преминавате
    през често използвани команди за робота. Те са заредени предварително в историята на bash при
    създаването на образа на Docker.

10. С избран панел за дистанционно управление управлявайте колелата:
    - Натискайте **w** многократно, за да ускорите напред до максимум. Следете как RPM на колелата
      се покачват в Serial Monitor.
    - Натиснете **x** няколко пъти, за да забавите и да тръгнете назад.
    - Натиснете **space**, за да спрете, после **d**, за да се завъртите надясно.
    - Натиснете **space**, за да спрете, после **a**, за да се завъртите наляво.
    - Натиснете **space**, за да спрете.

    ![Колелата на максимална скорост.](yt:tKfVU1n5TjA@7:12)

Ако и двете колела се въртят в правилната посока, моторите работят. Ако колело не се върти, върти
се в грешната посока или работи само на пълна скорост, вижте приложение B.

## Проверете LiDAR-а

1. Изключете захранването и извадете USB кабела.
2. Закрепете отново LiDAR-а към дистанционните за LiDAR-а с **винтове M3 с полуобла глава и шестостен**.

   ![Закрепете отново LiDAR-а.](yt:tKfVU1n5TjA@7:48)

3. Щракнете в панел с PowerShell и натиснете **Alt+Shift+-**, за да го разделите. Ако панелът се
   отвори на грешно място, въведете `exit` в него и опитайте отново.
4. Отворете още един команден ред в контейнера и стартирайте визуализацията на LiDAR-а:

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Трети команден ред отваря RViz.](yt:tKfVU1n5TjA@8:14)

   Отваря се празен прозорец на RViz.

5. Включете робота. Белите точки в RViz са това, което вижда LiDAR-ът; червената стрелка показва
   накъде е обърнат роботът.

   ![Сканиране от LiDAR-а на живо в RViz.](yt:tKfVU1n5TjA@8:41)

!!! warning "RViz не се отваря?"
    `could not connect to display host.docker.internal:0.0` означава, че X сървърът не работи.
    Стартирайте го (display number 0) и изпълнете командата отново.

!!! note
    Отделни редове `message(s) lost` и `RESULT_CRC_ERROR` са нормални при WiFi. За да са редки,
    осигурете на робота силен WiFi сигнал и не натоварвайте мрежата, докато роботът работи: например
    не гледайте видео на друг компютър или телефон в същата WiFi мрежа.

## Изключване

1. Изключете робота.
2. Натиснете **Ctrl+C** във всеки команден ред.
3. Въведете `exit` във всеки команден ред. Излизането от командния ред на `docker run` спира
   контейнера, а `--rm` го премахва, така че името е свободно следващия път.

След това ще картографирате дома си и ще накарате робота да се движи сам, като заобикаля препятствията.

## Нулирайте настройките на WiFi на робота

За да смените WiFi мрежата или IP адреса на компютъра:

1. Включете захранването на ESP32 (през USB или от батерията).
2. Натиснете **EN**, след което до 1 секунда натиснете и задръжте **BOOT**. Светодиодът мига много бързо.
3. Задръжте, докато светодиодът започне да свети постоянно.
4. Отпуснете **BOOT**. ESP32 се рестартира в режим AP; конфигурирайте WiFi отново, както по-горе.

<div class="pair" markdown="1">
![Натиснете EN, после задръжте BOOT.](yt:tKfVU1n5TjA@9:16)
![Отпуснете BOOT: режим на конфигуриране на WiFi.](yt:tKfVU1n5TjA@9:24)
</div>

Пълна документация и отстраняване на проблеми:
[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/) и приложение B.
