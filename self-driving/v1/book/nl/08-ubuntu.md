# 8. In plaats daarvan een Ubuntu-pc gebruiken

Video (in het Engels): [Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

Dit hoofdstuk herhaalt hoofdstuk 2 en 3 op een pc met **Ubuntu 22.04**. De verschillen: je geeft je
gebruiker toegang tot seriële poorten, installeert twee Python-onderdelen die de ESP32-uploader
nodig heeft, gebruikt Docker Engine in plaats van Docker Desktop en deelt je X11-scherm met de
container in plaats van een X-server te draaien. Stappen die gelijk zijn aan Windows houd ik kort,
met een verwijzing naar hoofdstuk 3.

Reken op ongeveer een uur, plus de downloadtijd van de Docker-image. Je hebt de in elkaar gezette
robot nodig, een USB-kabel voor de ESP32 en een wifinetwerk op 2.4 GHz.

![Software installeren en ingebruikname op Ubuntu 22.04.](yt:fHPyjVdTNg4@0:21)

## De Arduino IDE 1.8.19 installeren

1. Klik op arduino.cc op **Software**, scrol naar **Legacy IDE (1.8.X)** en download **Arduino IDE
   1.8.19** voor **Linux 64 bits**. (Met **Just download** sla je de donatie over.)

   ![Download de Legacy IDE 1.8.19 voor 64-bits Linux.](yt:fHPyjVdTNg4@0:38)

2. Open een terminal: klik op het raster **Apps**, typ `terminal`, klik met de rechtermuisknop op
   het Terminal-pictogram en kies **Add to Favorites**.
3. Pak het archief uit (druk op **Tab** om bestandsnamen aan te vullen):

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![Het Arduino-archief uitpakken.](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. Voer het installatiescript uit. Het vraagt om je wachtwoord, omdat het systeembreed installeert:

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![Het installatiescript eindigt met "done!".](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. Voeg in **Apps** de **Arduino IDE** toe aan je favorieten en start hem.

## De ESP32-toolchain toevoegen

Hetzelfde als in hoofdstuk 3.

1. Plak dit in **File → Preferences** in **Additional Boards Manager URLs**:

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![De boards-URL van Espressif toevoegen.](yt:fHPyjVdTNg4@1:58)

2. Zet in **Tools → Board → Boards Manager** **Type** op **Contributed**, zoek **esp32 by
   Espressif Systems**, kies **2.0.17** en klik op **Install**.

   ![Installeer esp32 versie 2.0.17.](yt:fHPyjVdTNg4@2:12)

3. Kies **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Kies ESP32 Dev Module.](yt:fHPyjVdTNg4@2:25)

!!! update "Sinds de video-opname"
    Blijf bij ESP32-boardpakket **2.0.17**. In 2.0.15 is HardwareSerial kapot: de firmware
    compileert, maar de LiDAR levert geen data. In 3.x zijn `ledcAttachPin`/`ledcSetup` verwijderd,
    en die heeft de firmware nodig.

## Jezelf toegang geven tot seriële poorten en pyserial installeren

Op Ubuntu kunnen alleen leden van de groep `dialout` seriële poorten openen, en de ESP32-uploader
(`esptool.py`) heeft twee Python-aanpassingen nodig.

1. Voeg je gebruiker toe aan `dialout` (in de video is `YOUR_USERNAME` `ilia`):

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. **Start je pc opnieuw op**, zodat het groepslidmaatschap actief wordt.

3. Installeer pip en de Python-bibliotheek voor seriële communicatie:

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![pyserial geïnstalleerd.](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   Negeer de waarschuwing dat `pyserial-miniterm` en `pyserial-ports` niet in je PATH staan; de
   Arduino IDE gebruikt ze niet.

!!! tip "Uploaden mislukt met \"No module named 'serial'\""
    Zonder pyserial eindigt het uploaden met `ModuleNotFoundError: No module named 'serial'` en
    `Error compiling for board ESP32 Dev Module.` Voer de twee commando's hierboven uit en upload
    opnieuw.

## De firmware downloaden en naar het sketchbook kopiëren

1. Klik op [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) op **Releases**, klap
   **Assets** onder de nieuwste release open en download **Source code (tar.gz)**.

   ![Download de nieuwste firmwarerelease.](yt:fHPyjVdTNg4@3:21)

2. Pak het uit en kopieer de inhoud naar je sketchbook, `~/Arduino`. De video gebruikt release
   0.8.4; gebruik het versienummer van jouw bestand:

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   `ls` hoort `kaiaai-esp32` (de sketch), `libraries`, `LICENSE`, `README.md` en `tools` te tonen.
   `tools` bevat de **ESP32FS**-plug-in voor **ESP32 Sketch Data Upload**, dus anders dan op
   Windows installeer je geen aparte SPIFFS-plug-in.

3. De uploadtools van de ESP32 roepen `python` aan, maar Ubuntu 22.04 heeft alleen `python3`. Maak
   een koppeling:

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![Firmware gekopieerd en de python-koppeling gemaakt.](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    `ln: failed to create symbolic link '/usr/bin/python': File exists` betekent dat de koppeling er
    al is (bijvoorbeeld door `python-is-python3`); sla deze stap dan over.

## De firmware uploaden

1. Start de Arduino IDE opnieuw, zodat hij de nieuwe bibliotheken en ESP32FS laadt.
2. Open `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino` (**File → Open**).
3. Noteer **voordat** je de robot aansluit welke poorten in **Tools → Port** staan. Op mijn pc is
   dat alleen `/dev/ttyS0`, een ingebouwde seriële poort.

   ![Voor het aansluiten staat alleen /dev/ttyS0 in de lijst.](yt:fHPyjVdTNg4@4:23)

4. Sluit de ESP32 aan terwijl de aan/uit-schakelaar van de robot op **OFF** staat.
5. Kies in **Tools → Port** de nieuwe poort, meestal `/dev/ttyUSB0`.

   ![Kies /dev/ttyUSB0.](yt:fHPyjVdTNg4@4:39)

    !!! tip
        Of voer `ls /dev/ttyUSB*` uit voor en na het aansluiten; de nieuwe regel is je robot.

6. Klik op **Upload**. Zodra de uitvoer `Connecting....` toont, houd je **BOOT** 3–5 seconden
   ingedrukt.

   ![Houd BOOT 3–5 seconden ingedrukt terwijl de IDE verbinding maakt.](yt:fHPyjVdTNg4@4:50)

## De configuratiedata uploaden

De map `data` van de sketch bevat YAML-bestanden die de ESP32-pinnen van het board en de
eigenschappen van de robot beschrijven (basis- en wieldiameter, wielafstand, motortype,
encoderpulsen en meer).

1. Druk op **Ctrl+K** (**Sketch → Show Sketch Folder**) en open de map `data`.
2. Houd het YAML-bestand voor jouw board en robot en verwijder de andere `config*.yaml`-bestanden.
   Voor de BLD-120MM-PACK (Mini-body, BDC-30P-board) houd je `config_mini_bdc_30p.yaml`.

   ![Houd config_mini_bdc_30p.yaml.](yt:fHPyjVdTNg4@5:12)

3. Hernoem het naar `config.yaml`.

   ![Hernoem het naar config.yaml.](yt:fHPyjVdTNg4@5:22)

4. Koppel de ESP32 los en sluit hem weer aan.
5. Kies **Tools → ESP32 Sketch Data Upload** en houd **BOOT** 3–5 seconden ingedrukt terwijl hij
   verbinding maakt.

   ![Tools → ESP32 Sketch Data Upload.](yt:fHPyjVdTNg4@5:41)

6. Koppel de ESP32 na afloop los en sluit hem weer aan.

!!! update "SPIFFS-upload mislukt op Ubuntu"
    De SPIFFS-plug-in voor Ubuntu bouwt soms de image (`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`)
    en meldt daarna `SPIFFS Upload failed!` zonder het uploaden te proberen. Upload de data in dat
    geval één keer vanaf een Windows-pc (hoofdstuk 3) en werk daarna verder met Ubuntu.

## De wifi van de robot instellen

1. Open **Tools → Serial Monitor** (seriële monitor) op **115200** baud. Je hoort de
   firmwareversie te zien, `SPIFFS mounted successfully`, `/config.yaml found; loaded OK` en
   `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`.
2. Kopieer het IP-adres van je pc (let op de hoofdletter `I`):

    ```bash
    hostname -I
    ```

   ![Wifi-instelling klaar (boven); het IP-adres van de pc (onder).](yt:fHPyjVdTNg4@6:21)

    !!! note
        Toont het meerdere adressen (een ervan kan van Docker zijn), gebruik dan dat van je
        thuisnetwerk, zoals `192.168.1.x`.

3. Verbind je pc met het wifinetwerk **KAIA.AI**.
4. Ga naar `http://192.168.4.1`, vul je 2.4 GHz-netwerk in bij **SSID 2.4GHz** en het wachtwoord
   bij **WiFi Password**, plak het IP-adres van je pc in **Local PC IPv4** en klik op **Connect**.

   ![De pagina Kaia.ai Robot Configurator.](yt:fHPyjVdTNg4@6:51)

5. Verbind je pc weer met je eigen wifinetwerk.
6. In de Serial Monitor meldt de robot `Connecting to WiFi ...`; blijft hij hangen, druk dan op
   **EN** (reset). Eenmaal verbonden laadt hij `/network.yaml`, toont het model van het board en
   de LiDAR en herhaalt hij `Connecting to Micro-ROS agent 192.168.1.139 ...` met het IP-adres van
   je pc. Dat is normaal: ROS2 draait nog niet.

   ![De robot maakt verbinding met je wifinetwerk.](yt:fHPyjVdTNg4@7:28)

## Docker Engine installeren

1. Open de pagina [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/) van Docker.
2. Kopieer onder **Install using the apt repository** stap 1 (*Set up Docker's apt repository*) en
   voer die uit in je terminal. Kopieer hem van de pagina van Docker, want die werken ze bij.

   ![Kopieer stap 1 van de pagina van Docker.](yt:fHPyjVdTNg4@7:51)

3. Voer stap 2 uit (*Install the Docker packages*). Ten tijde van de video was dat:

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![De Docker-pakketten installeren.](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. Test het; je hoort **Hello from Docker!** te zien:

    ```bash
    sudo docker run hello-world
    ```

   ![Docker geïnstalleerd.](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    Elk `docker`-commando hier begint met `sudo`. Wil je dat weglaten, zie dan de pagina
    [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/) van Docker.

## De image met de robotsoftware downloaden

1. Houd [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) open bij **Launch ROS2/Kaia.ai
   (Docker only)**; de regels met `# Ubuntu` daar zijn de commando's hieronder.
2. Download de image (enkele gigabytes):

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![kaiaai/kaiaai:iron downloaden.](yt:fHPyjVdTNg4@8:54)

## Terminator installeren

**Terminator** deelt één venster op in de drie of vier shells die je nodig hebt.

1. Installeer het:

    ```bash
    sudo apt install terminator
    ```

   ![Terminator installeren.](yt:fHPyjVdTNg4@9:13)

2. Voeg **Terminator** toe aan je favorieten en start het.
3. Druk op **Ctrl+Shift+O** (of klik met de rechtermuisknop, **Split Horizontally**) om het in twee
   deelvensters te splitsen.

   ![Ctrl+Shift+O splitst het venster.](yt:fHPyjVdTNg4@9:37)

## De robotsoftware starten

1. Start in het **bovenste** deelvenster de container (de Ubuntu-versie van de `docker run` uit
   hoofdstuk 3):

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   Vergeleken met Windows:

   - `-v ~/maps:/root/maps` slaat kaarten op in `~/maps` in plaats van `c:\maps`.
   - `-p 8888:8888/udp` is de poort van de micro-ROS-agent van de robot; `-p 4430:4430/tcp` is
     dezelfde extra poort als op Windows.
   - `-e DISPLAY`, `-e QT_X11_NO_MITSHM=1` en de volumes `/tmp/.X11-unix` en `${XAUTHORITY}` laten
     RViz op je bureaublad tekenen, dus er is geen X-server nodig.

2. Open in het **onderste** deelvenster een tweede shell in de container:

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![Beide deelvensters bij de prompt van de container, root@...:/ros_ws#.](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## De robot in gebruik nemen

Vanaf hier werkt alles zoals in hoofdstuk 3.

1. Start in het bovenste deelvenster de ingebruikname:

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![De micro-ROS-agent start op poort 8888.](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. Koppel de USB-kabel los, monteer de LiDAR als je hem had verwijderd en zet de robot aan (**ON**).

3. De robot maakt verbinding, het bovenste deelvenster toont telemetrie en de LiDAR draait.

   ![De LiDAR draait zodra de robot verbonden is.](yt:fHPyjVdTNg4@10:41)

    !!! note
        Af en toe een regel `1 message(s) lost` of `RESULT_CRC_ERROR` zijn verloren wifipakketten
        en onschuldig. Rollen ze constant voorbij of loopt RViz vast, zie dan "Vaak CRC-fouten" in
        bijlage B.

4. Start in het onderste deelvenster het besturen met het toetsenbord:

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   **w** rijdt vooruit, **x** achteruit, **a** en **d** draaien naar links en rechts, **spatie**
   stopt.

   ![Teleop in het onderste deelvenster.](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## De robot visualiseren

1. Klik met de rechtermuisknop op het bovenste deelvenster, kies **Split Horizontally** en open nog
   een shell in de container:

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. Start de visualisatie:

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Drie deelvensters: ingebruikname, monitor en teleop.](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. RViz toont de LiDAR-scan en een rode pijl voor de rijrichting. Rijd vanuit het teleop-deelvenster
   en kijk hoe de scan meebeweegt.

   ![RViz tijdens het rijden met d, a en spatie.](yt:fHPyjVdTNg4@11:44)

## Afsluiten

1. Sluit RViz.
2. Druk in elk deelvenster op **Ctrl+C**.
3. Typ `exit` in het bovenste deelvenster. `--rm` verwijdert de container en beëindigt de andere
   shells. Sluit Terminator.

   ![Ctrl+C in elk deelvenster, daarna exit in het bovenste.](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

De volgende keer start je gewoon de container, voer je `physical.launch.py` uit en zet je de robot
aan. Gebruik in de volgende hoofdstukken de `sudo docker run` van dit hoofdstuk overal waar ze die
van Windows tonen.

!!! tip "Kaarten maken op Ubuntu"
    Kaarten die je in de container opslaat in `/root/maps` komen op je pc in `~/maps` terecht. Laat
    voor simulatie `-p 4430:4430/tcp` weg:

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## Alternatieven

**ROS2 zonder Docker.** Installeer op Ubuntu 22.04 ROS2 Iron en de Kaia.ai-pakketten met twee
scripts van [github.com/kaiaai/install](https://github.com/kaiaai/install). Voer ze uit als je
gewone gebruiker; ze vragen om je wachtwoord wanneer ze `sudo` nodig hebben:

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

Open overal waar dit hoofdstuk `sudo docker exec -it makerspet bash` uitvoert, gewoon een terminal.

**ROS2 Jazzy.** De Jazzy-image, `kaiaai/kaiaai:jazzy`, start je op Linux met `start_jazzy.sh`:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

Zonder Docker, op Ubuntu 24.04:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "Jazzy-image: voeg --ipc=host toe zodra je --net=host gebruikt"
    De Jazzy-image geeft ROS2-berichten door via gedeeld geheugen, en `start_jazzy.sh` gebruikt
    `--net=host`. Voeg in je eigen `docker run` met `--net=host` ook `--ipc=host` toe. Zonder dat
    zien ROS2-nodes buiten de container (op je pc of in een andere `--net=host`-container) de topics
    wel, maar ontvangen ze geen berichten. Nodes in de container, en de robot, werken in beide
    gevallen.

**Raspberry Pi en andere ARM64-boards.** De Docker-image is alleen voor x86-64. Installeer Ubuntu
22.04 op de Pi en voer de twee Iron-scripts hierboven uit (of volg de officiële .deb-instructies
voor ROS2 Iron op Ubuntu). Gebruik voor Jazzy Ubuntu 24.04 en de twee Jazzy-scripts.

**Ubuntu in een virtuele machine op Windows.** Werkt WSL2 niet, dan kun je dit hoofdstuk in een
virtuele machine met Ubuntu 22.04 volgen. Ik raad het niet aan: in mijn ervaring maakt de VM ROS2
traag. Je kunt de firmware ook vanaf Windows uploaden (hoofdstuk 3) en alleen ROS2 in de VM draaien.
