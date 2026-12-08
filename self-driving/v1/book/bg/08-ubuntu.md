# 8. Използвайте компютър с Ubuntu

Видео (на английски): [Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

Тази глава повтаря глави 2 и 3 на компютър с **Ubuntu 22.04**. Разликите: давате на потребителя
си достъп до серийните портове, инсталирате две части за Python, които са нужни на програмата за
качване на ESP32, използвате Docker Engine вместо Docker Desktop и споделяте своя дисплей X11 с
контейнера, вместо да стартирате X сървър. Стъпките, които съвпадат с тези за Windows, са кратки и
препращат към глава 3.

Предвидете около час плюс времето за изтегляне на образа на Docker. Трябват ви сглобеният робот,
USB кабел за ESP32 и WiFi мрежа на 2.4 GHz.

![Инсталиране на софтуера и пускане в действие под Ubuntu 22.04.](yt:fHPyjVdTNg4@0:21)

## Инсталирайте Arduino IDE 1.8.19

1. На arduino.cc щракнете върху **Software**, превъртете до **Legacy IDE (1.8.X)** и изтеглете
   **Arduino IDE 1.8.19** за **Linux 64 bits**. (**Just download** пропуска дарението.)

   ![Изтеглете Legacy IDE 1.8.19 за 64-битов Linux.](yt:fHPyjVdTNg4@0:38)

2. Отворете терминал: щракнете върху мрежата **Apps**, въведете `terminal`, щракнете с десния
   бутон върху иконата Terminal и изберете **Add to Favorites**.
3. Разархивирайте архива (натиснете **Tab**, за да довършите имената на файловете):

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![Разархивиране на архива на Arduino.](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. Стартирайте инсталационния скрипт. Той ще поиска паролата ви, защото инсталира за цялата
   система:

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![Инсталационният скрипт завършва с „done!“.](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. В **Apps** добавете **Arduino IDE** към Favorites и го стартирайте.

## Добавете инструментите за ESP32

Също като в глава 3.

1. Във **File → Preferences** поставете това в **Additional Boards Manager URLs**:

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![Добавяне на адреса за платките на Espressif.](yt:fHPyjVdTNg4@1:58)

2. В **Tools → Board → Boards Manager** задайте **Type** на **Contributed**, намерете **esp32 by
   Espressif Systems**, изберете **2.0.17** и щракнете върху **Install**.

   ![Инсталирайте esp32 версия 2.0.17.](yt:fHPyjVdTNg4@2:12)

3. Изберете **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Изберете ESP32 Dev Module.](yt:fHPyjVdTNg4@2:25)

!!! update "След записа на видеото"
    Останете на пакета за платки ESP32 **2.0.17**. Във 2.0.15 HardwareSerial не работи: фърмуерът
    се компилира, но LiDAR-ът не връща данни. Във 3.x са премахнати `ledcAttachPin`/`ledcSetup`,
    които са нужни на фърмуера.

## Дайте си достъп до серийните портове и инсталирайте pyserial

В Ubuntu само членовете на групата `dialout` могат да отварят серийни портове, а програмата за
качване на ESP32 (`esptool.py`) се нуждае от две поправки в Python.

1. Добавете потребителя си към `dialout` (във видеото `YOUR_USERNAME` е `ilia`):

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. **Рестартирайте компютъра**, за да влезе в сила членството в групата.

3. Инсталирайте pip и библиотеката на Python за сериен порт:

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![pyserial е инсталиран.](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   Не обръщайте внимание на предупреждението, че `pyserial-miniterm` и `pyserial-ports` не са в
   PATH; Arduino IDE не ги използва.

!!! tip "Качването спира с „No module named 'serial'“"
    Без pyserial качването завършва с `ModuleNotFoundError: No module named 'serial'` и
    `Error compiling for board ESP32 Dev Module.` Изпълнете двете команди по-горе и качете отново.

## Изтеглете фърмуера и го копирайте в папката със скечове

1. В [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) щракнете върху **Releases**,
   разгънете **Assets** под последната версия и изтеглете **Source code (tar.gz)**.

   ![Изтеглете последната версия на фърмуера.](yt:fHPyjVdTNg4@3:21)

2. Разархивирайте го и копирайте съдържанието му в папката със скечове, `~/Arduino`. Във видеото
   е версия 0.8.4; използвайте номера на версията на своя файл:

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   `ls` трябва да покаже `kaiaai-esp32` (скечът), `libraries`, `LICENSE`, `README.md` и `tools`.
   В `tools` е добавката **ESP32FS** за **ESP32 Sketch Data Upload**, така че за разлика от Windows
   не инсталирате отделна добавка за SPIFFS.

3. Инструментите за качване на ESP32 извикват `python`, но в Ubuntu 22.04 има само `python3`.
   Свържете ги с връзка:

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![Фърмуерът е копиран, а връзката към python е създадена.](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    `ln: failed to create symbolic link '/usr/bin/python': File exists` означава, че връзката вече
    съществува (например от `python-is-python3`); пропуснете тази стъпка.

## Качете фърмуера

1. Рестартирайте Arduino IDE, за да зареди новите библиотеки и ESP32FS.
2. Отворете `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino` (**File → Open**).
3. **Преди** да включите робота, запишете си портовете в **Tools → Port**. На моя компютър има
   само `/dev/ttyS0`, вграден сериен порт.

   ![Преди включването в списъка е само /dev/ttyS0.](yt:fHPyjVdTNg4@4:23)

4. Включете ESP32, като ключът за захранването на робота е на **OFF**.
5. В **Tools → Port** изберете новия порт, обикновено `/dev/ttyUSB0`.

   ![Изберете /dev/ttyUSB0.](yt:fHPyjVdTNg4@4:39)

    !!! tip
        Или изпълнете `ls /dev/ttyUSB*` преди и след включването; новият запис е вашият робот.

6. Щракнете върху **Upload**. Когато в изхода се появи `Connecting....`, задръжте **BOOT** за 3–5
   секунди.

   ![Задръжте BOOT за 3–5 секунди, докато IDE се свързва.](yt:fHPyjVdTNg4@4:50)

## Качете конфигурационните данни

Папката `data` на скеча съдържа YAML файлове, които описват пиновете на ESP32 на платката и
свойствата на робота (основа и диаметър на колелата, разстояние между колелата, тип мотор, импулси
на енкодера и др.).

1. Натиснете **Ctrl+K** (**Sketch → Show Sketch Folder**) и отворете папката `data`.
2. Запазете YAML файла за своята платка и робот и изтрийте останалите файлове `config*.yaml`. За
   BLD-120MM-PACK (корпус Mini, платка BDC-30P) запазете `config_mini_bdc_30p.yaml`.

   ![Запазете config_mini_bdc_30p.yaml.](yt:fHPyjVdTNg4@5:12)

3. Преименувайте го на `config.yaml`.

   ![Преименувайте го на config.yaml.](yt:fHPyjVdTNg4@5:22)

4. Изключете ESP32 и го включете отново.
5. Изберете **Tools → ESP32 Sketch Data Upload** и задръжте **BOOT** за 3–5 секунди, докато се
   свързва.

   ![Tools → ESP32 Sketch Data Upload.](yt:fHPyjVdTNg4@5:41)

6. Когато приключи, изключете ESP32 и го включете отново.

!!! update "Качването на SPIFFS под Ubuntu не успява"
    Добавката за SPIFFS под Ubuntu понякога създава образа (`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`)
    и после извежда `SPIFFS Upload failed!`, без да опита качването. В такъв случай качете данните
    веднъж от компютър с Windows (глава 3) и после продължете с Ubuntu.

## Настройте WiFi на робота

1. Отворете **Tools → Serial Monitor** (сериен монитор) на **115200** бода. Трябва да видите
   версията на фърмуера, `SPIFFS mounted successfully`, `/config.yaml found; loaded OK` и
   `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`.
2. Копирайте IP адреса на компютъра си (обърнете внимание на главното `I`):

    ```bash
    hostname -I
    ```

   ![Настройката на WiFi е готова (горе); IP адресът на компютъра (долу).](yt:fHPyjVdTNg4@6:21)

    !!! note
        Ако се изведат няколко адреса (единият може да е на Docker), използвайте адреса в домашната
        си мрежа, например `192.168.1.x`.

3. Свържете компютъра си към WiFi мрежата **KAIA.AI**.
4. Отворете в браузъра `http://192.168.4.1`, въведете своята мрежа на 2.4 GHz в **SSID 2.4GHz** и
   паролата в **WiFi Password**, поставете IP адреса на компютъра в **Local PC IPv4** и щракнете
   върху **Connect**.

   ![Страницата Kaia.ai Robot Configurator.](yt:fHPyjVdTNg4@6:51)

5. Свържете отново компютъра си към локалната WiFi мрежа.
6. В Serial Monitor роботът извежда `Connecting to WiFi ...`; ако остане блокиран, натиснете
   **EN** (рестарт). След като се свърже, той зарежда `/network.yaml`, извежда модела на платката
   и на LiDAR-а и повтаря `Connecting to Micro-ROS agent 192.168.1.139 ...` с IP адреса на вашия
   компютър. Това е очаквано: ROS 2 още не работи.

   ![Роботът се присъединява към вашата WiFi мрежа.](yt:fHPyjVdTNg4@7:28)

## Инсталирайте Docker Engine

1. Отворете страницата на Docker [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/).
2. Под **Install using the apt repository** копирайте стъпка 1 (*Set up Docker's apt repository*)
   и я изпълнете в терминала. Копирайте я от страницата на Docker, защото там я обновяват.

   ![Копирайте стъпка 1 от страницата на Docker.](yt:fHPyjVdTNg4@7:51)

3. Изпълнете стъпка 2 (*Install the Docker packages*). По време на записа на видеото тя беше:

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![Инсталиране на пакетите на Docker.](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. Тествайте; трябва да видите **Hello from Docker!**:

    ```bash
    sudo docker run hello-world
    ```

   ![Docker е инсталиран.](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    Тук всяка команда `docker` започва със `sudo`. За да се отървете от него, вижте
    [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/) на Docker.

## Изтеглете образа със софтуера на робота

1. Оставете [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) отворен на **Launch ROS2/Kaia.ai
   (Docker only)**; редовете му `# Ubuntu` са командите по-долу.
2. Изтеглете образа (няколко гигабайта):

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![Изтегляне на kaiaai/kaiaai:iron.](yt:fHPyjVdTNg4@8:54)

## Инсталирайте Terminator

**Terminator** разделя един прозорец на трите или четирите командни реда, които ще ви трябват.

1. Инсталирайте го:

    ```bash
    sudo apt install terminator
    ```

   ![Инсталиране на Terminator.](yt:fHPyjVdTNg4@9:13)

2. Добавете **Terminator** към Favorites и го стартирайте.
3. Натиснете **Ctrl+Shift+O** (или щракнете с десния бутон, **Split Horizontally**), за да го
   разделите на два панела.

   ![Ctrl+Shift+O разделя прозореца.](yt:fHPyjVdTNg4@9:37)

## Стартирайте софтуера на робота

1. В **горния** панел стартирайте контейнера (версията за Ubuntu на командата `docker run` от
   глава 3):

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   В сравнение с Windows:

   - `-v ~/maps:/root/maps` записва картите в `~/maps` вместо в `c:\maps`.
   - `-p 8888:8888/udp` е портът на агента micro-ROS на робота; `-p 4430:4430/tcp` е същият
     допълнителен порт като в Windows.
   - `-e DISPLAY`, `-e QT_X11_NO_MITSHM=1` и томовете `/tmp/.X11-unix` и `${XAUTHORITY}` позволяват
     на RViz да рисува на вашия работен плот, така че не е нужен X сървър.

2. В **долния** панел отворете втори команден ред в контейнера:

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![И двата панела са на промпта на контейнера, root@...:/ros_ws#.](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## Пуснете робота в действие

Оттук нататък всичко работи като в глава 3.

1. В горния панел стартирайте пускането в действие:

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Агентът micro-ROS стартира на порт 8888.](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. Извадете USB кабела, монтирайте LiDAR-а, ако сте го свалили, и включете робота (**ON**).

3. Роботът се свързва, горният панел извежда телеметрия и LiDAR-ът се завърта.

   ![LiDAR-ът се върти, щом роботът се свърже.](yt:fHPyjVdTNg4@10:41)

    !!! note
        Отделните редове `1 message(s) lost` и `RESULT_CRC_ERROR` са изгубени WiFi пакети и са
        безобидни. Ако текат постоянно или RViz блокира, вижте „Чести грешки CRC“ в приложение B.

4. В долния панел стартирайте дистанционното управление с клавиатурата:

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   **w** движи напред, **x** назад, **a** и **d** завиват наляво и надясно, **space** спира.

   ![Дистанционното управление в долния панел.](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## Визуализирайте робота

1. Щракнете с десния бутон върху горния панел, изберете **Split Horizontally** и отворете още един
   команден ред в контейнера:

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. Стартирайте визуализацията:

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Три панела: пускане в действие, наблюдение и управление.](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. RViz показва сканирането на LiDAR-а и червена стрелка за посоката. Управлявайте от панела за
   управление и гледайте как сканирането се движи.

   ![RViz по време на управление с d, a и space.](yt:fHPyjVdTNg4@11:44)

## Спрете всичко

1. Затворете RViz.
2. Натиснете **Ctrl+C** във всеки панел.
3. Въведете `exit` в горния панел. `--rm` премахва контейнера и затваря останалите командни
   редове. Затворете Terminator.

   ![Ctrl+C във всеки панел, после exit в горния панел.](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

Следващия път просто стартирайте контейнера, изпълнете `physical.launch.py` и включете робота. В
следващите глави използвайте командата `sudo docker run` от тази глава навсякъде, където е
показана тази за Windows.

!!! tip "Картографиране под Ubuntu"
    Картите, записани в `/root/maps` в контейнера, се озовават в `~/maps` на компютъра ви. За
    симулация махнете `-p 4430:4430/tcp`:

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## Алтернативи

**ROS 2 без Docker.** Под Ubuntu 22.04 инсталирайте ROS 2 Iron и пакетите на Kaia.ai с два
скрипта от [github.com/kaiaai/install](https://github.com/kaiaai/install). Изпълнете ги като
обикновения си потребител; те ще поискат паролата ви, когато им трябва `sudo`:

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

Навсякъде, където в тази глава се изпълнява `sudo docker exec -it makerspet bash`, отворете
вместо това обикновен терминал.

**ROS 2 Jazzy.** Образът с Jazzy, `kaiaai/kaiaai:jazzy`, се стартира под Linux със `start_jazzy.sh`:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

Без Docker, под Ubuntu 24.04:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "Образът с Jazzy: добавяйте --ipc=host винаги когато използвате --net=host"
    Образът с Jazzy предава съобщенията на ROS 2 през споделена памет, а `start_jazzy.sh` използва
    `--net=host`. Във вашата собствена команда `docker run` с `--net=host` добавете `--ipc=host`.
    Без него възлите на ROS 2 извън контейнера (на компютъра ви или в друг контейнер с `--net=host`)
    виждат темите му, но не получават съобщения. Възлите в контейнера и роботът работят и в двата
    случая.

**Raspberry Pi и други платки ARM64.** Образът на Docker е само за x86-64. Инсталирайте Ubuntu
22.04 на Pi и изпълнете двата скрипта за Iron по-горе (или следвайте официалните инструкции за
ROS 2 Iron с пакети .deb за Ubuntu). За Jazzy използвайте Ubuntu 24.04 и двата скрипта за Jazzy.

**Ubuntu във виртуална машина под Windows.** Ако WSL2 не работи, можете да следвате тази глава във
виртуална машина с Ubuntu 22.04. Не го препоръчвам: според моя опит във виртуалната машина ROS 2
работи със забавяне. Можете също да качите фърмуера от Windows (глава 3) и да стартирате във виртуалната машина
само ROS 2.
