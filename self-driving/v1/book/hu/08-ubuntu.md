# 8. Ha inkább Ubuntu PC-t használsz

Videó (angolul): [Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

Ez a fejezet a 2. és a 3. fejezetet ismétli meg egy **Ubuntu 22.04** rendszerű PC-n. A
különbségek: hozzáférést adsz a felhasználódnak a soros portokhoz, telepítesz két Python-összetevőt,
amelyekre az ESP32 feltöltőprogramjának szüksége van, Docker Desktop helyett Docker Engine-t
használsz, és X-szerver futtatása helyett megosztod az X11-es kijelződet a konténerrel. A Windowszal
egyező lépések rövidek maradnak, és a 3. fejezetre utalnak vissza.

Számolj nagyjából egy órával, plusz a Docker-image letöltési idejével. Szükséged lesz az
összeszerelt robotra, egy USB-kábelre az ESP32-höz és egy 2.4 GHz-es WiFi-hálózatra.

![Szoftvertelepítés és üzembe helyezés Ubuntu 22.04 alatt.](yt:fHPyjVdTNg4@0:21)

## Az Arduino IDE 1.8.19 telepítése

1. Az arduino.cc oldalon kattints a **Software** menüpontra, görgess le a **Legacy IDE (1.8.X)**
   részhez, és töltsd le az **Arduino IDE 1.8.19** verziót **Linux 64 bits** rendszerre. (A **Just
   download** gombbal kihagyhatod az adományozást.)

   ![Töltsd le a Legacy IDE 1.8.19-et 64 bites Linuxra.](yt:fHPyjVdTNg4@0:38)

2. Nyiss meg egy terminált: kattints az **Apps** rácsra, írd be, hogy `terminal`, kattints jobb
   gombbal a Terminal ikonra, és válaszd az **Add to Favorites** (hozzáadás a kedvencekhez) parancsot.
3. Csomagold ki az archívumot (a **Tab** billentyűvel kiegészítheted a fájlneveket):

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![Az Arduino-archívum kicsomagolása.](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. Futtasd a telepítőszkriptet. Elkéri a jelszavadat, mert az egész rendszerre telepít:

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![A telepítőszkript a „done!” üzenettel zárul.](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. Az **Apps** alatt add hozzá az **Arduino IDE**-t a kedvencekhez, és indítsd el.

## Az ESP32-eszközlánc hozzáadása

Ugyanúgy, mint a 3. fejezetben.

1. A **File → Preferences** ablakban illeszd be ezt az **Additional Boards Manager URLs** mezőbe:

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![Az Espressif paneljeinek URL-je.](yt:fHPyjVdTNg4@1:58)

2. A **Tools → Board → Boards Manager** ablakban állítsd a **Type** mezőt **Contributed**
   értékre, keresd meg az **esp32 by Espressif Systems** csomagot, válaszd a **2.0.17** verziót, és
   kattints az **Install** gombra.

   ![Telepítsd az esp32 2.0.17-es verzióját.](yt:fHPyjVdTNg4@2:12)

3. Válaszd a **Tools → Board → ESP32 Arduino → ESP32 Dev Module** panelt.

   ![Válaszd az ESP32 Dev Module-t.](yt:fHPyjVdTNg4@2:25)

!!! update "A videó felvétele óta"
    Maradj a **2.0.17**-es ESP32 panelcsomagnál. A 2.0.15-ben hibás a HardwareSerial: a firmware
    lefordul, de a LiDAR nem ad adatot. A 3.x-ből kikerült a `ledcAttachPin`/`ledcSetup`, amelyre a
    firmware-nek szüksége van.

## Hozzáférés a soros portokhoz és a pyserial telepítése

Ubuntun csak a `dialout` csoport tagjai nyithatják meg a soros portokat, az ESP32 feltöltőprogramja
(`esptool.py`) pedig két Python-javítást igényel.

1. Add hozzá a felhasználódat a `dialout` csoporthoz (a videóban a `YOUR_USERNAME` értéke `ilia`):

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. **Indítsd újra a PC-t**, hogy a csoporttagság érvénybe lépjen.

3. Telepítsd a pipet és a Python soros könyvtárát:

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![A pyserial telepítve.](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   Ne törődj a figyelmeztetéssel, hogy a `pyserial-miniterm` és a `pyserial-ports` nincs a PATH-on;
   az Arduino IDE nem használja őket.

!!! tip "A feltöltés „No module named 'serial'” hibával leáll"
    Pyserial nélkül a feltöltés `ModuleNotFoundError: No module named 'serial'` és
    `Error compiling for board ESP32 Dev Module.` üzenettel ér véget. Futtasd a fenti két parancsot,
    és töltsd fel újra.

## A firmware letöltése és bemásolása a sketchbookba

1. A [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) oldalon kattints a
   **Releases** linkre, a legfrissebb kiadás alatt nyisd le az **Assets** listát, és töltsd le a
   **Source code (tar.gz)** fájlt.

   ![Töltsd le a firmware legfrissebb kiadását.](yt:fHPyjVdTNg4@3:21)

2. Csomagold ki, és másold a tartalmát a sketchbookodba (`~/Arduino`). A videó a 0.8.4-es kiadást
   használja; te a saját fájlod verziószámát írd be:

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   Az `ls` kimenetében a `kaiaai-esp32` (a sketch), a `libraries`, a `LICENSE`, a `README.md` és a
   `tools` szerepel. A `tools` tartalmazza az **ESP32 Sketch Data Upload** parancshoz tartozó
   **ESP32FS** bővítményt, így a Windowszal ellentétben nem kell külön SPIFFS-bővítményt telepítened.

3. Az ESP32 feltöltőeszközei a `python` parancsot hívják, de az Ubuntu 22.04-en csak `python3`
   van. Kapcsold össze őket egy linkkel:

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![A firmware bemásolva, a python link létrehozva.](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    Az `ln: failed to create symbolic link '/usr/bin/python': File exists` üzenet azt jelenti, hogy
    a link már létezik (például a `python-is-python3` csomagból); hagyd ki ezt a lépést.

## A firmware feltöltése

1. Indítsd újra az Arduino IDE-t, hogy betöltse az új könyvtárakat és az ESP32FS-t.
2. Nyisd meg a `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino` fájlt (**File → Open**).
3. **Mielőtt** csatlakoztatnád a robotot, nézd meg, milyen portok vannak a **Tools → Port**
   menüben. Az én PC-men csak a `/dev/ttyS0` van, egy beépített soros port.

   ![Csatlakoztatás előtt csak a /dev/ttyS0 látszik.](yt:fHPyjVdTNg4@4:23)

4. Csatlakoztasd az ESP32-t úgy, hogy a robot főkapcsolója **OFF** állásban van.
5. A **Tools → Port** menüben válaszd az új portot, általában a `/dev/ttyUSB0`-t.

   ![Válaszd a /dev/ttyUSB0-t.](yt:fHPyjVdTNg4@4:39)

    !!! tip
        Vagy futtasd az `ls /dev/ttyUSB*` parancsot a csatlakoztatás előtt és után; az új bejegyzés a robotod.

6. Kattints az **Upload** gombra. Amikor a kimenetben megjelenik a `Connecting....`, tartsd
   lenyomva a **BOOT** gombot 3–5 másodpercig.

   ![Tartsd lenyomva a BOOT gombot 3–5 másodpercig, amíg az IDE csatlakozik.](yt:fHPyjVdTNg4@4:50)

## A konfigurációs adatok feltöltése

A sketch `data` mappájában YAML-fájlok vannak, amelyek leírják a panel ESP32-lábkiosztását és a
robot tulajdonságait (az alap és a kerék átmérőjét, a kerekek távolságát, a motor típusát, az
enkóder impulzusszámát és még sok mást).

1. Nyomd meg a **Ctrl+K** billentyűkombinációt (**Sketch → Show Sketch Folder**), és nyisd meg a
   `data` mappát.
2. Tartsd meg a paneledhez és robotodhoz tartozó YAML-fájlt, a többi `config*.yaml` fájlt töröld. A
   BLD-120MM-PACK készlethez (Mini test, BDC-30P panel) a `config_mini_bdc_30p.yaml` fájlt tartsd meg.

   ![Tartsd meg a config_mini_bdc_30p.yaml fájlt.](yt:fHPyjVdTNg4@5:12)

3. Nevezd át `config.yaml`-re.

   ![Nevezd át config.yaml-re.](yt:fHPyjVdTNg4@5:22)

4. Húzd ki az ESP32-t, majd dugd vissza.
5. Válaszd a **Tools → ESP32 Sketch Data Upload** parancsot, és csatlakozás közben tartsd lenyomva
   a **BOOT** gombot 3–5 másodpercig.

   ![Tools → ESP32 Sketch Data Upload.](yt:fHPyjVdTNg4@5:41)

6. Ha végzett, húzd ki és dugd vissza az ESP32-t.

!!! update "A SPIFFS-feltöltés Ubuntun nem sikerül"
    Az Ubuntus SPIFFS-bővítmény néha elkészíti az image-et (`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`),
    majd a feltöltés megkísérlése nélkül kiírja: `SPIFFS Upload failed!`. Ilyenkor töltsd fel az
    adatokat egyszer egy Windowsos PC-ről (3. fejezet), utána nyugodtan használd tovább az Ubuntut.

## A robot WiFi-beállítása

1. Nyisd meg a **Tools → Serial Monitor** (soros monitor) ablakot **115200** baudon. Látnod kell a
   firmware verzióját, valamint ezeket: `SPIFFS mounted successfully`, `/config.yaml found; loaded OK`
   és `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`.
2. Másold ki a PC-d IP-címét (figyelj a nagy `I` betűre):

    ```bash
    hostname -I
    ```

   ![A WiFi-beállítás kész (fent); a PC IP-címe (lent).](yt:fHPyjVdTNg4@6:21)

    !!! note
        Ha több címet ír ki (az egyik lehet a Dockeré), az otthoni hálózatodét használd, például
        `192.168.1.x`.

3. Csatlakoztasd a PC-t a **KAIA.AI** WiFi-hálózathoz.
4. Nyisd meg a `http://192.168.4.1` címet, add meg a 2.4 GHz-es hálózatod nevét (**SSID 2.4GHz**)
   és jelszavát (**WiFi Password**), illeszd be a PC-d IP-címét a **Local PC IPv4** mezőbe, és
   kattints a **Connect** gombra.

   ![A Kaia.ai Robot Configurator oldal.](yt:fHPyjVdTNg4@6:51)

5. Csatlakoztasd vissza a PC-t a helyi WiFi-hálózatodhoz.
6. A Serial Monitorban a robot kiírja: `Connecting to WiFi ...`; ha elakad, nyomd meg az **EN**
   (reset) gombot. Csatlakozás után betölti a `/network.yaml` fájlt, kiírja a panel és a LiDAR
   típusát, majd ismételten kiírja: `Connecting to Micro-ROS agent 192.168.1.139 ...`, a te PC-d
   IP-címével. Ez így rendben van: a ROS2 még nem fut.

   ![A robot csatlakozik a WiFi-hálózatodhoz.](yt:fHPyjVdTNg4@7:28)

## A Docker Engine telepítése

1. Nyisd meg a Docker [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/) oldalát.
2. Az **Install using the apt repository** részben másold ki az 1. lépést (*Set up Docker's apt
   repository*), és futtasd a terminálban. A Docker oldaláról másold, mert időnként frissítik.

   ![Másold ki az 1. lépést a Docker oldaláról.](yt:fHPyjVdTNg4@7:51)

3. Futtasd a 2. lépést (*Install the Docker packages*). A videó idején így szólt:

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![A Docker-csomagok telepítése.](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. Próbáld ki; a **Hello from Docker!** üzenetnek kell megjelennie:

    ```bash
    sudo docker run hello-world
    ```

   ![A Docker telepítve.](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    Itt minden `docker` parancs `sudo`-val kezdődik. Ha el szeretnéd hagyni, lásd a Docker
    [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/) oldalát.

## A robotszoftver image-ének letöltése

1. Tartsd nyitva a [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) oldalt a **Launch
   ROS2/Kaia.ai (Docker only)** résznél; az ott látható `# Ubuntu` sorok az alábbi parancsok.
2. Töltsd le az image-et (több gigabájt):

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![A kaiaai/kaiaai:iron letöltése.](yt:fHPyjVdTNg4@8:54)

## A Terminator telepítése

A **Terminator** egyetlen ablakot oszt fel arra a három-négy shellre, amelyekre szükséged lesz.

1. Telepítsd:

    ```bash
    sudo apt install terminator
    ```

   ![A Terminator telepítése.](yt:fHPyjVdTNg4@9:13)

2. Add hozzá a **Terminator**-t a kedvencekhez, és indítsd el.
3. Nyomd meg a **Ctrl+Shift+O** billentyűkombinációt (vagy kattints jobb gombbal, és válaszd a
   **Split Horizontally** parancsot), hogy két panelre oszd.

   ![A Ctrl+Shift+O kettéosztja az ablakot.](yt:fHPyjVdTNg4@9:37)

## A robotszoftver elindítása

1. A **felső** panelen indítsd el a konténert (ez a 3. fejezet `docker run` parancsának ubuntus
   változata):

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   A windowsos változathoz képest:

   - A `-v ~/maps:/root/maps` a `c:\maps` helyett a `~/maps` mappába menti a térképeket.
   - A `-p 8888:8888/udp` a robot micro-ROS agentjének portja; a `-p 4430:4430/tcp` ugyanaz a
     további port, mint Windowson.
   - A `-e DISPLAY`, a `-e QT_X11_NO_MITSHM=1`, valamint a `/tmp/.X11-unix` és a `${XAUTHORITY}`
     kötet lehetővé teszi, hogy az RViz a te asztalodra rajzoljon, így nincs szükség X-szerverre.

2. Az **alsó** panelen nyiss egy második shellt a konténerben:

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![Mindkét panelen a konténer promptja látszik: root@...:/ros_ws#.](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## A robot üzembe helyezése

Innentől minden ugyanúgy működik, mint a 3. fejezetben.

1. A felső panelen indítsd el az üzembe helyezést:

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![A micro-ROS agent elindul a 8888-as porton.](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. Húzd ki az USB-kábelt, szereld vissza a LiDAR-t, ha levetted, és kapcsold **ON** állásba a
   robotot.

3. A robot csatlakozik, a felső panel telemetriát ír ki, és a LiDAR forogni kezd.

   ![A LiDAR forogni kezd, amint a robot csatlakozik.](yt:fHPyjVdTNg4@10:41)

    !!! note
        Az alkalmankénti `1 message(s) lost` és `RESULT_CRC_ERROR` sorok elveszett WiFi-csomagokat
        jeleznek, és ártalmatlanok. Ha folyamatosan görgetnek, vagy az RViz megakad, lásd a B
        függelék „Gyakori CRC-hibák” részét.

4. Az alsó panelen indítsd el a billentyűzetes távirányítást:

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   A **w** előre visz, az **x** hátra, az **a** és a **d** balra, illetve jobbra fordít, a
   **szóköz** megállít.

   ![Távirányítás az alsó panelen.](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## A robot megjelenítése

1. Kattints jobb gombbal a felső panelre, válaszd a **Split Horizontally** parancsot, és nyiss egy
   újabb shellt a konténerben:

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. Indítsd el a megjelenítést:

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Három panel: üzembe helyezés, monitor és távirányítás.](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. Az RViz mutatja a LiDAR-szkent és egy piros irányjelző nyilat. Vezesd a robotot a
   távirányító panelről, és figyeld, hogyan mozog a szken.

   ![Az RViz vezetés közben (d, a és szóköz).](yt:fHPyjVdTNg4@11:44)

## Leállítás

1. Zárd be az RViz-t.
2. Nyomd meg a **Ctrl+C** billentyűkombinációt minden panelen.
3. Írd be a felső panelen, hogy `exit`. A `--rm` eltávolítja a konténert, és bezárja a többi
   shellt. Zárd be a Terminatort.

   ![Ctrl+C minden panelen, majd exit a felső panelen.](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

Legközelebb elég elindítani a konténert, futtatni a `physical.launch.py` fájlt és bekapcsolni a
robotot. A következő fejezetekben mindenhol, ahol a windowsos `docker run` szerepel, ennek a
fejezetnek a `sudo docker run` parancsát használd.

!!! tip "Térképezés Ubuntun"
    A konténerben a `/root/maps` mappába mentett térképek a PC-den a `~/maps` mappába kerülnek.
    Szimulációhoz hagyd el a `-p 4430:4430/tcp` kapcsolót:

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## Alternatívák

**ROS2 Docker nélkül.** Ubuntu 22.04-en a ROS2 Iront és a Kaia.ai csomagokat két szkripttel
telepítheted a [github.com/kaiaai/install](https://github.com/kaiaai/install) oldalról. A szokásos
felhasználóddal futtasd őket; ha `sudo` kell nekik, elkérik a jelszavadat:

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

Ahol ez a fejezet a `sudo docker exec -it makerspet bash` parancsot futtatja, ott egyszerűen nyiss
egy közönséges terminált.

**ROS2 Jazzy.** A Jazzy image (`kaiaai/kaiaai:jazzy`) Linuxon a `start_jazzy.sh` szkripttel indul:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

Docker nélkül, Ubuntu 24.04-en:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "Jazzy image: ha --net=host-ot használsz, mindig add hozzá az --ipc=host-ot is"
    A Jazzy image osztott memórián keresztül továbbítja a ROS2-üzeneteket, a `start_jazzy.sh` pedig
    a `--net=host` kapcsolót használja. Ha a saját `docker run` parancsodban `--net=host` szerepel,
    add hozzá az `--ipc=host` kapcsolót is. Nélküle a konténeren kívüli ROS2-node-ok (a PC-den vagy
    egy másik `--net=host` konténerben) látják ugyan a topicjait, de nem kapnak üzenetet. A
    konténeren belüli node-ok és a robot mindkét esetben működnek.

**Raspberry Pi és más ARM64-es panelek.** A Docker-image csak x86-64-re készül. Telepíts Ubuntu
22.04-et a Pi-re, és futtasd a fenti két Iron-szkriptet (vagy kövesd a hivatalos ROS2 Iron Ubuntu
.deb útmutatót). Jazzyhez Ubuntu 24.04-et és a két Jazzy-szkriptet használd.

**Ubuntu virtuális gépen Windows alatt.** Ha a WSL2 nem működik, ezt a fejezetet egy Ubuntu 22.04-es
virtuális gépen is követheted. Nem ajánlom: tapasztalatom szerint a virtuális gépen a ROS2 akadozik.
A firmware-t Windowsról is feltöltheted (3. fejezet), és a virtuális gépen csak a ROS2-t futtatod.
