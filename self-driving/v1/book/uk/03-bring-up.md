# 3. Завантажте прошивку й запустіть робота

Відео (англійською): [Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

Ви завантажите на ESP32 прошивку і її конфігурацію («дані скетчу»), під’єднаєте робота до своєї
мережі WiFi та запустите програмне забезпечення ROS2 на ПК. Наприкінці ви керуватимете колесами з
клавіатури й побачите дані LiDAR наживо.

Вам потрібні зібраний робот (розділ 1) і програмне забезпечення на ПК з розділу 2. Закладіть
близько 30 хвилин.

## Завантажте прошивку

Ці кроки описано для Arduino IDE 2.x. Для IDE 1.8.19 див.
[Якщо ви користуєтеся Arduino IDE 1.8.19](#ide1-upload) нижче; відрізняються лише меню.

1. Відкрийте скетч `kaiaai-esp32`. Якщо IDE пропонує оновити бібліотеки чи плати, клацніть **LATER**.

   ![Закрийте вікна з пропозиціями оновлень. Не оновлюйте.](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. Під’єднайте ESP32 до ПК через USB; вимикач живлення на платі має бути **вимкнений**.

   ![Вставте USB-кабель в ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. У селекторі плати виберіть **DOIT ESP32 DEVKIT V1** і свій COM-порт (`COM3` у відео).

   ![Виберіть плату й COM-порт.](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. Клацніть **Upload** (стрілка праворуч). Перша компіляція триває довго.
5. Коли у виводі з’явиться `Connecting....`, натисніть і утримуйте **BOOT** 3–5 секунд, щоб
   перевести ESP32 в режим завантаження.

   <div class="pair" markdown="1">
   ![Завантаження починає з’єднання…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…тепер натисніть BOOT на 3–5 секунд.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "Після запису відео"
    Деяким платам ESP32 натискати BOOT не потрібно; якщо завантаження вдається без цього, усе
    гаразд. Якщо воно завершується помилкою `Failed to connect to ESP32: No serial data received`,
    спробуйте ще раз і натисніть BOOT, щойно з’явиться `Connecting...`.

6. Переконайтеся, що завантаження вдалося: вивід закінчується рядками `Hash of data verified.` і
   `Hard resetting via RTS pin...`.

   ![Прошивку успішно завантажено.](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. Відкрийте **Tools → Serial Monitor** (монітор послідовного порту) зі швидкістю **115200 baud** і натисніть на ESP32 кнопку **EN** (скидання).

   ![Натисніть на ESP32 кнопку скидання (EN).](frames/press_esp32_reset.jpg)

8. ESP32 завантажується й, як і очікувалося, просить дані скетчу:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![ESP32 просить дані скетчу.](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## Завантажте дані скетчу

Дані скетчу — це конфігураційний файл робота `config.yaml` і вебсторінка для налаштування WiFi.
Вони зберігаються в окремій ділянці флеш-пам’яті (SPIFFS), тому завантажуються окремо.

1. **Закрийте Serial Monitor**: він тримає COM-порт, і завантаження не вдасться.
2. Відкрийте **Sketch → Show Sketch Folder** і зайдіть у папку `data`. У ній є `config.yaml`, який
   прошивка зчитує під час увімкнення, конфігураційні файли для іншого обладнання, `favicon.png` і
   `index.html`.

   ![Папка data.](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. Видаліть усі файли `.yaml`, **крім** `config_mini_bdc_30p.yaml` — конфігурації для BLD-120MM-PACK
   з платою BDC-30P. Залиште `favicon.png` і `index.html`.
4. Перейменуйте `config_mini_bdc_30p.yaml` на `config.yaml`. Він задає виводи ESP32, двигуни й модель LiDAR.

   <div class="pair" markdown="1">
   ![Залиште лише конфігурацію BDC-30P…](yt:tKfVU1n5TjA@1:44)
   ![…і перейменуйте її на config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. Клацніть у вікні коду, натисніть **Ctrl+Shift+P**, введіть `Upload` і клацніть
   **Upload SPIFFS to Pico/ESP8266/ESP32**. Коли з’явиться `Connecting....`, утримуйте **BOOT** 3–5 секунд.

   ![Виберіть Upload SPIFFS to Pico/ESP8266/ESP32.](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   Переконайтеся, що завантаження вдалося: IDE показує **SPIFFS upload completed!**

   ![Дані скетчу завантажено.](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. Якщо завантаження одразу завершується помилкою `ERROR: No port specified, check IDE menus.`,
   перезапустіть IDE і спробуйте ще раз. Таке трапляється часто.

   ![Поширена помилка завантаження SPIFFS.](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "Якщо дані скетчу все одно не завантажуються"
    - `Could not open COM3, the port doesn't exist`: закрийте Serial Monitor, перевірте USB-кабель,
      спробуйте ще раз.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: назва якогось файлу в `data`
      довша за 30 символів.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: в IDE вибрано не ту плату.

    Більше — у додатку B.

7. Закрийте вкладку виводу SPIFFS Upload, знову відкрийте Serial Monitor і натисніть **EN**. ESP32
   зчитує `config.yaml` і переходить у режим налаштування WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![Конфігурацію зчитано; можна налаштовувати WiFi.](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## Якщо ви користуєтеся Arduino IDE 1.8.19 {: #ide1-upload }

Пропустіть цей блок, якщо користуєтеся IDE 2.x. В IDE 1.8.19 виконайте ці кроки замість двох
попередніх блоків.

### Завантажте прошивку

1. Відкрийте скетч `kaiaai-esp32`. Якщо IDE пропонує оновити бібліотеки чи плати, відмовтеся.
2. Під’єднайте ESP32 до ПК через USB; вимикач живлення на платі має бути **вимкнений**.

   ![Вставте USB-кабель в ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Виберіть **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Виберіть ESP32 Dev Module.](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. Виберіть свій COM-порт у **Tools → Port**.
5. Клацніть **Upload** (стрілка праворуч). Перша компіляція триває довго.
6. Коли у виводі з’явиться `Connecting....`, натисніть і утримуйте **BOOT** 3–5 секунд.

   ![Тепер натисніть BOOT на 3–5 секунд.](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "Після запису відео"
    Деяким платам ESP32 натискати BOOT не потрібно; якщо завантаження вдається без цього, усе
    гаразд. Якщо воно завершується помилкою `Failed to connect to ESP32: No serial data received`,
    спробуйте ще раз і натисніть BOOT, щойно з’явиться `Connecting...`.

7. Дочекайтеся кінця завантаження й переконайтеся, що воно вдалося: вивід закінчується рядками
   `Hash of data verified.` і `Hard resetting via RTS pin...`.

   ![Завантаження прошивки в IDE 1.8.19.](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. Відкрийте **Tools → Serial Monitor** (монітор послідовного порту) і встановіть швидкість **115200**.
9. Натисніть на ESP32 кнопку **EN** (скидання).

   ![Натисніть на ESP32 кнопку скидання (EN).](frames/press_esp32_reset.jpg)

10. Переконайтеся, що ESP32 завантажує нову прошивку й просить дані скетчу:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![ESP32 завантажує нову прошивку.](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### Завантажте дані скетчу

1. **Закрийте Serial Monitor.** Поки він відкритий, він тримає COM-порт, і завантаження даних
   скетчу не вдається.
2. Відкрийте **Sketch → Show Sketch Folder** і зайдіть у папку `data`.
3. Видаліть усі файли `.yaml`, **крім** `config_mini_bdc_30p.yaml`. Залиште `favicon.png` і
   `index.html`.
4. Перейменуйте `config_mini_bdc_30p.yaml` на `config.yaml`.

   ![Перейменуйте його на config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. Виконайте **Tools → ESP32 Sketch Data Upload**.

   ![Tools → ESP32 Sketch Data Upload.](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. Коли у виводі з’явиться `Connecting....`, натисніть і утримуйте **BOOT** 3–5 секунд.

   <div class="pair" markdown="1">
   ![У виводі з’являється Connecting….](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…тепер натисніть BOOT на 3–5 секунд.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. Переконайтеся, що завантаження вдалося: у рядку стану з’являється **SPIFFS Image Uploaded**, а
   вивід закінчується рядками `Hash of data verified.` і `Hard resetting via RTS pin...`.

   ![Дані скетчу успішно завантажено.](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "Якщо дані скетчу не завантажуються"
    - `Could not open COM3, the port doesn't exist`: закрийте Serial Monitor, перевірте USB-кабель,
      спробуйте ще раз.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: назва якогось файлу в `data`
      довша за 30 символів.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: в IDE вибрано не ту плату.

    Більше — у додатку B.

8. Знову відкрийте **Tools → Serial Monitor**.
9. Натисніть на ESP32 кнопку **EN** (скидання).
10. Переконайтеся, що ESP32 зчитує `config.yaml` і переходить у режим налаштування WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![ESP32 завантажується й зчитує config.yaml.](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## Налаштуйте WiFi робота

У режимі налаштування (режимі AP, точки доступу) ESP32 створює власну точку доступу `KAIA.AI`.
Під’єднайтеся до неї й через вебсторінку вкажіть роботу назву й пароль своєї мережі WiFi та
IP-адресу ПК, на якому працює ROS2.

1. У режимі AP синій світлодіод активності ESP32 **світиться постійно**.

   ![Світлодіод активності світиться постійно: режим AP.](yt:tKfVU1n5TjA@4:04)

   | Світлодіод активності | Що робить робот |
   |---|---|
   | Світиться постійно | Режим AP, чекає на налаштування WiFi |
   | Повільно блимає, раз на секунду | Під’єднується до вашої мережі WiFi |
   | Дуже повільно блимає, раз на 20 секунд | Під’єднаний до WiFi, під’єднується до ПК з ROS2 |
   | Швидко блимає | Під’єднаний до ПК з ROS2 |

2. На ПК у PowerShell або `cmd.exe` виконайте:

    ```
    ipconfig
    ```

3. Запишіть **IPv4 Address** у блоці **Wireless LAN adapter Wi-Fi** (`192.168.1.113` у відео),
   а не адресу VMware чи іншого віртуального адаптера.

   ![Запишіть IPv4 Address адаптера Wi-Fi.](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. Під’єднайте ПК до відкритої мережі **KAIA.AI**.

   ![Під’єднайтеся до KAIA.AI.](yt:tKfVU1n5TjA@4:34)

5. Відкрийте в браузері `http://192.168.4.1`, щоб потрапити в **Kaia.ai Robot Configurator**.

   ![Kaia.ai Robot Configurator.](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. Введіть назву своєї мережі WiFi в **SSID 2.4GHz**, а її пароль — у **WiFi Password**.
7. Введіть IPv4-адресу ПК з кроку 3 у **Local PC IPv4** і клацніть **Connect**.

   ![Заповніть WiFi та IP-адресу ПК, потім клацніть Connect.](yt:tKfVU1n5TjA@5:06)

!!! warning "Лише WiFi 2.4 GHz"
    ESP32 не працює з 5 GHz. Якщо роутер має окремі назви мереж, введіть назву мережі 2.4 GHz
    (`NETGEAR48`, а не `NETGEAR48_5G`, у відео).

8. Сторінка показує **Connecting to WiFi...** зі збереженими налаштуваннями (`dest_port 8888` — це порт,
   через який робот звертається до вашого ПК). Робот зберігає їх у `/network.yaml`, перезапускається
   й під’єднується до вашої мережі WiFi:

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![Робот перезапустився й під’єднався до вашої мережі WiFi.](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. Перш ніж продовжити, переконайтеся, що ПК знову під’єднався до вашої мережі WiFi.

!!! note "Якщо IP-адреса ПК змінилася"
    Наприклад, після перезапуску роутера робот під’єднується до WiFi, але не може знайти ПК.
    Скиньте налаштування WiFi робота (наприкінці цього розділу) і введіть нову адресу.

## Запустіть програмне забезпечення робота на ПК

1. Переконайтеся, що Docker Desktop запущено.

   ![Docker Desktop має бути запущено.](yt:tKfVU1n5TjA@5:30)

2. Переконайтеся, що X-сервер запущено: він показує вікна програмного забезпечення робота (RViz) на
   робочому столі. У відео це VcXsrv, запущений через XLaunch: встановіть **Display number** на `0`,
   потім клацайте **Next** аж до **Finish**.

   ![У XLaunch встановіть Display number на 0.](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. Відкрийте Windows PowerShell і запустіть контейнер із програмним забезпеченням робота:

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![Запустіть контейнер kaiaai/kaiaai:iron.](yt:tKfVU1n5TjA@5:54)

   Запрошення командного рядка зміниться на щось на кшталт `root@6028bbee19de:/ros_ws#` — це
   оболонка Linux усередині контейнера. Робот зв’язується з ПК через порт 8888/udp, звідси й
   `dest_port 8888`.

!!! tip "Якщо docker run не спрацьовує"
    - `error during connect: ... dockerDesktopLinuxEngine ...`: запустіть Docker Desktop.
    - `Conflict. The container name "/makerspet" is already in use`: контейнер із минулого сеансу
      досі працює. Виконайте `docker container stop makerspet` і спробуйте ще раз. Наступного разу
      виходьте з кожної оболонки командою `exit`, а не закриваючи вікно.
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`: перезавантажте ПК.

## Запустіть робота й перевірте двигуни

1. Відкрийте Serial Monitor в Arduino, щоб стежити за повідомленнями робота.
2. Поставте робота на підставку, наприклад невелику коробку, щоб колеса крутилися вільно.

   ![Колеса в повітрі.](yt:tKfVU1n5TjA@6:10)

3. Увімкніть вимикач живлення (**on**) і натисніть **EN**. Робот під’єднується до вашої мережі WiFi
   і намагається зв’язатися з ПК (`Connecting to Micro-ROS agent 192.168.1.113 ...`). Якщо
   під’єднатися до WiFi не вдається, натисніть **EN** ще раз.
4. В оболонці контейнера виконайте:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Запустіть launch-файл фізичного робота.](yt:tKfVU1n5TjA@6:26)

5. Робот під’єднується, і Serial Monitor періодично виводить його стан:

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![Робот повідомляє свій стан у Serial Monitor.](frames/telem_robot_status.jpg)

6. Тепер світлодіод активності швидко блимає.

!!! tip "Як читати рядок стану"
    `Telem` показує швидкість LiDAR, швидкості коліс, напругу батарейок і рівень сигналу WiFi (RSSI).
    **LiDAR RPM не має бути нулем.** Якщо там лишається `0.00`, перевірте дроти LiDAR і те, що
    `config.yaml` відповідає вашому LiDAR (за замовчуванням LD14P).

!!! update "Після запису відео: антивірус"
    Антивірус може блокувати з’єднання робота з ПК. Мій Avast почав блокувати ці порти в грудні
    2025 року. Якщо робот під’єднується до WiFi, але так і не з’єднується з ПК, спробуйте вимкнути
    антивірус.

!!! tip "Під’єднано до WiFi, але не до ПК?"
    Якщо `Connecting to Micro-ROS agent ...` повторюється без `success`:

    - Перевірте, що в контейнері працює `physical.launch.py`.
    - Перевірте, що робот і ПК в одній мережі і що вона не забороняє пристроям обмінюватися даними
      між собою (ізоляція клієнтів, client isolation), як це часто буває в мережах кафе, ресторанів
      і університетів.
    - Перевірте, що IP-адреса ПК не змінилася.
    - Переконайтеся, що ПК приймає вхідні локальні з’єднання і що антивірус їх не блокує (див. блок
      вище).

    Більше — у додатку B.

7. У Windows Terminal натисніть **Alt+Shift+-**, щоб поділити вікно по горизонталі й відкрити
   другу панель PowerShell.
8. Клацніть у ній і відкрийте ще одну оболонку в запущеному контейнері:

    ```
    docker exec -it makerspet bash
    ```

9. Запустіть програму дистанційного керування:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![Друга оболонка в контейнері запускає teleop_keyboard.](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "Для досвідчених: історія команд"
    В оболонці контейнера натискайте клавіші зі стрілками **вгору** й **вниз**, щоб гортати типові
    команди для робота. Їх заздалегідь додано в історію bash під час збирання образу Docker.

10. Вибравши панель teleop, покеруйте колесами:
    - Натискайте **w** кілька разів, щоб розігнатися вперед до максимуму. Стежте, як у Serial Monitor
      зростає RPM коліс.
    - Натисніть **x** кілька разів, щоб сповільнитися й поїхати назад.
    - Натисніть **space** (пробіл), щоб зупинитися, потім **d**, щоб розвернутися праворуч.
    - Натисніть **space**, щоб зупинитися, потім **a**, щоб розвернутися ліворуч.
    - Натисніть **space**, щоб зупинитися.

    ![Колеса на максимальній швидкості.](yt:tKfVU1n5TjA@7:12)

Якщо обидва колеса обертаються в правильний бік, двигуни працюють. Якщо колесо не обертається,
обертається не в той бік або крутиться лише на повній швидкості, див. додаток B.

## Перевірте LiDAR

1. Вимкніть живлення й від’єднайте USB-кабель.
2. Знову прикріпіть LiDAR до стійок LiDAR **гвинтами M3 з напівкруглою головкою**.

   ![Знову прикріпіть LiDAR.](yt:tKfVU1n5TjA@7:48)

3. Клацніть у панелі PowerShell і натисніть **Alt+Shift+-**, щоб поділити її. Якщо панель
   відкрилася не там, введіть у ній `exit` і спробуйте ще раз.
4. Відкрийте ще одну оболонку контейнера й запустіть візуалізацію LiDAR:

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Третя оболонка відкриває RViz.](yt:tKfVU1n5TjA@8:14)

   Відкривається порожнє вікно RViz.

5. Увімкніть робота. Білі точки в RViz — це те, що бачить LiDAR; червона стрілка показує, куди
   спрямований робот.

   ![Сканування LiDAR наживо в RViz.](yt:tKfVU1n5TjA@8:41)

!!! warning "RViz не відкривається?"
    `could not connect to display host.docker.internal:0.0` означає, що X-сервер не запущено.
    Запустіть його (display number 0) і виконайте команду ще раз.

!!! note
    Поодинокі рядки `message(s) lost` і `RESULT_CRC_ERROR` під час роботи через WiFi — це нормально.
    Щоб вони траплялися рідко, забезпечте роботові сильний сигнал WiFi і не навантажуйте мережу,
    поки робот працює: наприклад, не дивіться потокове відео на іншому ПК чи телефоні в тій самій
    мережі WiFi.

## Завершіть роботу

1. Вимкніть робота.
2. Натисніть **Ctrl+C** у кожній оболонці.
3. Введіть `exit` у кожній оболонці. Вихід з оболонки `docker run` зупиняє контейнер, а `--rm`
   видаляє його, тож наступного разу ім’я буде вільне.

Далі ви побудуєте карту свого приміщення й навчите робота самостійно їздити, оминаючи перешкоди.

## Скиньте налаштування WiFi робота

Щоб змінити мережу WiFi або IP-адресу ПК:

1. Увімкніть живлення ESP32 (через USB або від батарейок).
2. Натисніть **EN**, а потім протягом 1 секунди натисніть і утримуйте **BOOT**. Світлодіод блимає дуже швидко.
3. Утримуйте, доки світлодіод не засвітиться постійно.
4. Відпустіть **BOOT**. ESP32 перезавантажується в режим AP; налаштуйте WiFi знову, як описано вище.

<div class="pair" markdown="1">
![Натисніть EN, потім утримуйте BOOT.](yt:tKfVU1n5TjA@9:16)
![Відпустіть BOOT: режим налаштування WiFi.](yt:tKfVU1n5TjA@9:24)
</div>

Повна документація й усунення несправностей:
[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/) і додаток B.
