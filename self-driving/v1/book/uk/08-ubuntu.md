# 8. Використовуйте ПК з Ubuntu замість Windows

Відео (англійською): [Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

У цьому розділі ми повторимо розділи 2 і 3 на ПК з **Ubuntu 22.04**. Відмінності такі: ви надаєте
своєму користувачеві доступ до послідовних портів, встановлюєте два компоненти Python, потрібні
завантажувачу ESP32, використовуєте Docker Engine замість Docker Desktop і надаєте контейнеру
доступ до свого дисплея X11 замість запуску X-сервера. Кроки, що збігаються з Windows, описано
коротко з посиланням на розділ 3.

Закладіть близько години плюс час на завантаження образу Docker. Вам знадобляться зібраний робот,
USB-кабель для ESP32 і мережа WiFi 2.4 GHz.

![Встановлення програмного забезпечення й первинний запуск в Ubuntu 22.04.](yt:fHPyjVdTNg4@0:21)

## Встановіть Arduino IDE 1.8.19

1. На arduino.cc клацніть **Software**, прокрутіть до **Legacy IDE (1.8.X)** і завантажте **Arduino IDE
   1.8.19** для **Linux 64 bits**. (**Just download** дає змогу пропустити пожертву.)

   ![Завантажте Legacy IDE 1.8.19 для 64-бітного Linux.](yt:fHPyjVdTNg4@0:38)

2. Відкрийте термінал: клацніть сітку **Apps**, введіть `terminal`, клацніть правою кнопкою значок
   Terminal і виберіть **Add to Favorites**.
3. Розпакуйте архів (натискайте **Tab**, щоб доповнювати імена файлів):

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![Розпакування архіву Arduino.](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. Запустіть скрипт встановлення. Він запитає ваш пароль, бо встановлює програму для всієї системи:

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![Скрипт встановлення завершується словом «done!».](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. В **Apps** додайте **Arduino IDE** до вибраного (Favorites) і запустіть її.

## Додайте інструменти для ESP32

Так само, як у розділі 3.

1. У **File → Preferences** вставте це в **Additional Boards Manager URLs**:

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![Додавання URL плат Espressif.](yt:fHPyjVdTNg4@1:58)

2. У **Tools → Board → Boards Manager** встановіть **Type** на **Contributed**, знайдіть **esp32 by
   Espressif Systems**, виберіть **2.0.17** і клацніть **Install**.

   ![Встановіть esp32 версії 2.0.17.](yt:fHPyjVdTNg4@2:12)

3. Виберіть **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Виберіть ESP32 Dev Module.](yt:fHPyjVdTNg4@2:25)

!!! update "Після запису відео"
    Залишайтеся на пакеті плат ESP32 версії **2.0.17**. У 2.0.15 зламано HardwareSerial: прошивка
    компілюється, але LiDAR не повертає даних. У 3.x прибрали `ledcAttachPin`/`ledcSetup`, які
    потрібні прошивці.

## Надайте собі доступ до послідовних портів і встановіть pyserial

В Ubuntu відкривати послідовні порти можуть лише члени групи `dialout`, а завантажувачу ESP32
(`esptool.py`) потрібні два виправлення для Python.

1. Додайте свого користувача до `dialout` (у відео `YOUR_USERNAME` — це `ilia`):

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. **Перезавантажте ПК**, щоб членство в групі набуло чинності.

3. Встановіть pip і бібліотеку Python для послідовного порту:

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![pyserial встановлено.](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   Не зважайте на попередження, що `pyserial-miniterm` і `pyserial-ports` немає у вашому PATH:
   Arduino IDE їх не використовує.

!!! tip "Завантаження не вдається з помилкою «No module named 'serial'»"
    Без pyserial завантаження завершується повідомленнями `ModuleNotFoundError: No module named 'serial'` і
    `Error compiling for board ESP32 Dev Module.` Виконайте дві команди вище й завантажте ще раз.

## Завантажте прошивку й скопіюйте її в sketchbook

1. На [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) клацніть **Releases**, розгорніть
   **Assets** під останнім релізом і завантажте **Source code (tar.gz)**.

   ![Завантажте останній реліз прошивки.](yt:fHPyjVdTNg4@3:21)

2. Розпакуйте його і скопіюйте вміст у свою папку скетчів (sketchbook), `~/Arduino`. У відео
   використано реліз 0.8.4; підставте номер версії свого файлу:

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   `ls` має показати `kaiaai-esp32` (скетч), `libraries`, `LICENSE`, `README.md` і `tools`.
   У `tools` є плагін **ESP32FS** для **ESP32 Sketch Data Upload**, тож, на відміну від Windows,
   окремий плагін SPIFFS встановлювати не потрібно.

3. Інструменти завантаження ESP32 викликають `python`, а в Ubuntu 22.04 є лише `python3`. Створіть
   посилання:

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![Прошивку скопійовано, посилання на python створено.](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    `ln: failed to create symbolic link '/usr/bin/python': File exists` означає, що посилання вже
    існує (наприклад, від `python-is-python3`); пропустіть цей крок.

## Завантажте прошивку на ESP32

1. Перезапустіть Arduino IDE, щоб вона підхопила нові бібліотеки й ESP32FS.
2. Відкрийте `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino` (**File → Open**).
3. **Перш ніж** під’єднувати робота, запам’ятайте порти в **Tools → Port**. На моєму ПК є лише
   `/dev/ttyS0`, вбудований послідовний порт.

   ![До під’єднання в списку лише /dev/ttyS0.](yt:fHPyjVdTNg4@4:23)

4. Під’єднайте ESP32, коли вимикач живлення робота в положенні **OFF**.
5. У **Tools → Port** виберіть новий порт, зазвичай `/dev/ttyUSB0`.

   ![Виберіть /dev/ttyUSB0.](yt:fHPyjVdTNg4@4:39)

    !!! tip
        Або виконайте `ls /dev/ttyUSB*` до і після під’єднання; новий запис — це ваш робот.

6. Клацніть **Upload**. Коли у виводі з’явиться `Connecting....`, утримуйте **BOOT** 3–5 секунд.

   ![Утримуйте BOOT 3–5 секунд, поки IDE під’єднується.](yt:fHPyjVdTNg4@4:50)

## Завантажте дані конфігурації

Папка `data` скетчу містить YAML-файли, що описують контакти ESP32 на платі та характеристики робота
(діаметр основи й коліс, відстань між колесами, тип двигуна, кількість імпульсів енкодера тощо).

1. Натисніть **Ctrl+K** (**Sketch → Show Sketch Folder**) і відкрийте папку `data`.
2. Залиште YAML-файл для своєї плати й робота, а інші файли `config*.yaml` видаліть. Для
   BLD-120MM-PACK (корпус Mini, плата BDC-30P) залиште `config_mini_bdc_30p.yaml`.

   ![Залиште config_mini_bdc_30p.yaml.](yt:fHPyjVdTNg4@5:12)

3. Перейменуйте його на `config.yaml`.

   ![Перейменуйте його на config.yaml.](yt:fHPyjVdTNg4@5:22)

4. Від’єднайте ESP32 і під’єднайте знову.
5. Виберіть **Tools → ESP32 Sketch Data Upload** і під час під’єднання утримуйте **BOOT** 3–5 секунд.

   ![Tools → ESP32 Sketch Data Upload.](yt:fHPyjVdTNg4@5:41)

6. Коли завантаження завершиться, від’єднайте й знову під’єднайте ESP32.

!!! update "Завантаження SPIFFS не вдається в Ubuntu"
    Плагін SPIFFS для Ubuntu іноді збирає образ (`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`),
    а потім виводить `SPIFFS Upload failed!`, навіть не спробувавши завантажити. У такому разі
    один раз завантажте дані з ПК з Windows (розділ 3), а далі працюйте в Ubuntu.

## Налаштуйте WiFi робота

1. Відкрийте **Tools → Serial Monitor** (монітор послідовного порту) на швидкості **115200** бод.
   Ви маєте побачити версію прошивки, `SPIFFS mounted successfully`, `/config.yaml found; loaded OK` і
   `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`.
2. Скопіюйте IP-адресу свого ПК (зверніть увагу на велику `I`):

    ```bash
    hostname -I
    ```

   ![Налаштування WiFi готове (вгорі); IP-адреса ПК (внизу).](yt:fHPyjVdTNg4@6:21)

    !!! note
        Якщо команда виводить кілька адрес (одна з них може належати Docker), візьміть адресу своєї
        домашньої мережі, наприклад `192.168.1.x`.

3. Під’єднайте ПК до мережі WiFi **KAIA.AI**.
4. Відкрийте в браузері `http://192.168.4.1`, введіть свою мережу 2.4 GHz у **SSID 2.4GHz** і
   пароль у **WiFi Password**, вставте IP вашого ПК у **Local PC IPv4** і клацніть **Connect**.

   ![Сторінка Kaia.ai Robot Configurator.](yt:fHPyjVdTNg4@6:51)

5. Знову під’єднайте ПК до своєї локальної мережі WiFi.
6. У Serial Monitor робот виводить `Connecting to WiFi ...`; якщо він на цьому зависає, натисніть
   **EN** (скидання). Після під’єднання він завантажує `/network.yaml`, виводить модель плати й
   LiDAR і повторює `Connecting to Micro-ROS agent 192.168.1.139 ...` з IP вашого ПК. Так і має бути:
   ROS2 ще не запущено.

   ![Робот під’єднується до вашої мережі WiFi.](yt:fHPyjVdTNg4@7:28)

## Встановіть Docker Engine

1. Відкрийте сторінку Docker [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/).
2. У блоці **Install using the apt repository** скопіюйте крок 1 (*Set up Docker's apt repository*) і
   виконайте його в терміналі. Копіюйте зі сторінки Docker, бо там його оновлюють.

   ![Скопіюйте крок 1 зі сторінки Docker.](yt:fHPyjVdTNg4@7:51)

3. Виконайте крок 2 (*Install the Docker packages*). На момент запису відео він виглядав так:

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![Встановлення пакетів Docker.](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. Перевірте встановлення; ви маєте побачити **Hello from Docker!**:

    ```bash
    sudo docker run hello-world
    ```

   ![Docker встановлено.](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    Кожна команда `docker` тут починається з `sudo`. Щоб обійтися без нього, див.
    [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/) від Docker.

## Завантажте образ програмного забезпечення робота

1. Тримайте відкритою сторінку [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) на
   розділі **Launch ROS2/Kaia.ai (Docker only)**; рядки з позначкою `# Ubuntu` там — це команди нижче.
2. Завантажте образ (кілька гігабайтів):

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![Завантаження kaiaai/kaiaai:iron.](yt:fHPyjVdTNg4@8:54)

## Встановіть Terminator

**Terminator** ділить одне вікно на три чи чотири оболонки, які вам знадобляться.

1. Встановіть його:

    ```bash
    sudo apt install terminator
    ```

   ![Встановлення Terminator.](yt:fHPyjVdTNg4@9:13)

2. Додайте **Terminator** до вибраного (Favorites) і запустіть його.
3. Натисніть **Ctrl+Shift+O** (або клацніть правою кнопкою, **Split Horizontally**), щоб поділити
   вікно на дві панелі.

   ![Ctrl+Shift+O ділить вікно.](yt:fHPyjVdTNg4@9:37)

## Запустіть програмне забезпечення робота

1. У **верхній** панелі запустіть контейнер (це Ubuntu-версія команди `docker run` з розділу 3):

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   Порівняно з Windows:

   - `-v ~/maps:/root/maps` зберігає карти в `~/maps` замість `c:\maps`.
   - `-p 8888:8888/udp` — порт агента micro-ROS для робота; `-p 4430:4430/tcp` — той самий
     додатковий порт, що й у Windows.
   - `-e DISPLAY`, `-e QT_X11_NO_MITSHM=1` і томи `/tmp/.X11-unix` та `${XAUTHORITY}` дають RViz
     змогу малювати на вашому робочому столі, тож X-сервер не потрібен.

2. У **нижній** панелі відкрийте другу оболонку в контейнері:

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![Обидві панелі із запрошенням контейнера root@...:/ros_ws#.](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## Запустіть і перевірте робота

Далі все працює так само, як у розділі 3.

1. У верхній панелі запустіть первинний запуск (bring-up):

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Агент micro-ROS запускається на порту 8888.](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. Від’єднайте USB-кабель, встановіть LiDAR, якщо ви його знімали, і увімкніть робота (**ON**).

3. Робот під’єднується, у верхній панелі з’являється телеметрія, і LiDAR обертається.

   ![LiDAR обертається, щойно робот під’єднався.](yt:fHPyjVdTNg4@10:41)

    !!! note
        Поодинокі рядки `1 message(s) lost` і `RESULT_CRC_ERROR` — це втрачені пакети WiFi, вони
        нешкідливі. Якщо вони сиплються постійно або RViz зависає, див. «Часті помилки CRC» у
        додатку B.

4. У нижній панелі запустіть дистанційне керування з клавіатури:

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   **w** — рух уперед, **x** — назад, **a** і **d** — поворот ліворуч і праворуч, **space** — стоп.

   ![Teleop у нижній панелі.](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## Візуалізуйте робота

1. Клацніть правою кнопкою верхню панель, виберіть **Split Horizontally** і відкрийте ще одну
   оболонку контейнера:

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. Запустіть візуалізацію:

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Три панелі: первинний запуск, монітор і teleop.](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. RViz показує скан LiDAR і червону стрілку напрямку. Керуйте з панелі teleop і дивіться, як рухається скан.

   ![RViz під час руху з клавішами d, a і space.](yt:fHPyjVdTNg4@11:44)

## Завершіть роботу

1. Закрийте RViz.
2. Натисніть **Ctrl+C** у кожній панелі.
3. Введіть `exit` у верхній панелі. `--rm` видаляє контейнер і закриває інші оболонки. Закрийте
   Terminator.

   ![Ctrl+C у кожній панелі, потім exit у верхній.](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

Наступного разу просто запустіть контейнер, виконайте `physical.launch.py` і увімкніть робота. У
наступних розділах використовуйте команду `sudo docker run` з цього розділу всюди, де показано
варіант для Windows.

!!! tip "Картографування в Ubuntu"
    Карти, збережені в `/root/maps` у контейнері, потрапляють у `~/maps` на вашому ПК. Для симуляції
    приберіть `-p 4430:4430/tcp`:

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## Альтернативи

**ROS2 без Docker.** В Ubuntu 22.04 встановіть ROS2 Iron і пакети Kaia.ai двома скриптами з
[github.com/kaiaai/install](https://github.com/kaiaai/install). Запускайте їх від імені звичайного
користувача; коли їм потрібен `sudo`, вони запитають пароль:

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

Усюди, де в цьому розділі виконується `sudo docker exec -it makerspet bash`, натомість відкрийте
звичайний термінал.

**ROS2 Jazzy.** Образ Jazzy, `kaiaai/kaiaai:jazzy`, у Linux запускається скриптом `start_jazzy.sh`:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

Без Docker, в Ubuntu 24.04:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "Образ Jazzy: додавайте --ipc=host щоразу, коли використовуєте --net=host"
    Образ Jazzy передає повідомлення ROS2 через спільну пам’ять, а `start_jazzy.sh` використовує
    `--net=host`. У власній команді `docker run` з `--net=host` додайте `--ipc=host`. Без нього
    вузли ROS2 поза контейнером (на вашому ПК або в іншому контейнері з `--net=host`) бачать його
    топіки, але не отримують повідомлень. Вузли всередині контейнера, а також робот, працюють в
    обох випадках.

**Raspberry Pi та інші плати ARM64.** Образ Docker існує лише для x86-64. Встановіть Ubuntu 22.04
на Pi і запустіть два скрипти для Iron, наведені вище (або скористайтеся офіційними інструкціями
ROS2 Iron для Ubuntu з пакетами .deb). Для Jazzy використовуйте Ubuntu 24.04 і два скрипти для Jazzy.

**Ubuntu у віртуальній машині під Windows.** Якщо WSL2 не працює, цей розділ можна виконати у
віртуальній машині з Ubuntu 22.04. Я цього не рекомендую: з мого досвіду, у віртуальній машині ROS2
працює з затримками. Можна також завантажити прошивку з Windows (розділ 3), а у віртуальній машині
запускати лише ROS2.
