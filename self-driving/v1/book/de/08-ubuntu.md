# 8. Stattdessen einen Ubuntu-PC verwenden

Video (auf Englisch): [Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

Dieses Kapitel wiederholt Kapitel 2 und 3 auf einem PC mit **Ubuntu 22.04**. Die Unterschiede: Du
gibst deinem Benutzer Zugriff auf die seriellen Ports, installierst zwei Python-Bausteine, die das
Upload-Tool des ESP32 braucht, verwendest Docker Engine statt Docker Desktop und teilst dein
X11-Display mit dem Container, statt einen X-Server zu betreiben. Schritte, die wie unter Windows
ablaufen, sind kurz gehalten und verweisen auf Kapitel 3.

Plane etwa eine Stunde ein, plus die Downloadzeit für das Docker-Image. Du brauchst den
zusammengebauten Roboter, ein USB-Kabel für den ESP32 und ein WLAN mit 2.4 GHz.

![Software-Installation und Inbetriebnahme unter Ubuntu 22.04.](yt:fHPyjVdTNg4@0:21)

## Die Arduino IDE 1.8.19 installieren

1. Klicke auf arduino.cc auf **Software**, scrolle zu **Legacy IDE (1.8.X)** und lade die **Arduino
   IDE 1.8.19** für **Linux 64 bits** herunter. (**Just download** überspringt die Spende.)

   ![Die Legacy IDE 1.8.19 für 64-Bit-Linux herunterladen.](yt:fHPyjVdTNg4@0:38)

2. Öffne ein Terminal: Klicke auf das **Apps**-Raster, tippe `terminal`, klicke mit der rechten
   Maustaste auf das Terminal-Symbol und wähle **Add to Favorites**.
3. Entpacke das Archiv (mit **Tab** vervollständigst du Dateinamen):

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![Das Arduino-Archiv wird entpackt.](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. Führe das Installationsskript aus. Es fragt nach deinem Passwort, weil es systemweit installiert:

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![Das Installationsskript endet mit "done!".](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. Füge unter **Apps** die **Arduino IDE** zu den Favoriten hinzu und starte sie.

## Die ESP32-Toolchain hinzufügen

Wie in Kapitel 3.

1. Füge unter **File → Preferences** dies in **Additional Boards Manager URLs** ein:

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![Die Board-URL von Espressif hinzufügen.](yt:fHPyjVdTNg4@1:58)

2. Stelle unter **Tools → Board → Boards Manager** den **Type** auf **Contributed**, suche **esp32 by
   Espressif Systems**, wähle **2.0.17** und klicke auf **Install**.

   ![esp32 in Version 2.0.17 installieren.](yt:fHPyjVdTNg4@2:12)

3. Wähle **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![ESP32 Dev Module auswählen.](yt:fHPyjVdTNg4@2:25)

!!! update "Seit der Videoaufnahme"
    Bleib beim ESP32-Board-Paket **2.0.17**. In 2.0.15 ist HardwareSerial kaputt: Die Firmware
    kompiliert, aber der LiDAR liefert keine Daten. In 3.x fehlen `ledcAttachPin`/`ledcSetup`, die
    die Firmware braucht.

## Dir Zugriff auf die seriellen Ports geben und pyserial installieren

Unter Ubuntu dürfen nur Mitglieder der Gruppe `dialout` serielle Ports öffnen, und das Upload-Tool
des ESP32 (`esptool.py`) braucht zwei Python-Korrekturen.

1. Füge deinen Benutzer zu `dialout` hinzu (im Video ist `YOUR_USERNAME` `ilia`):

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. **Starte deinen PC neu**, damit die Gruppenmitgliedschaft wirksam wird.

3. Installiere pip und die Python-Bibliothek für die serielle Schnittstelle:

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![pyserial ist installiert.](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   Ignoriere die Warnung, dass `pyserial-miniterm` und `pyserial-ports` nicht in deinem PATH liegen;
   die Arduino IDE verwendet sie nicht.

!!! tip "Upload scheitert mit \"No module named 'serial'\""
    Ohne pyserial endet der Upload mit `ModuleNotFoundError: No module named 'serial'` und
    `Error compiling for board ESP32 Dev Module.` Führe die beiden Befehle oben aus und lade erneut
    hoch.

## Die Firmware herunterladen und ins Sketchbook kopieren

1. Klicke auf [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) auf **Releases**,
   klappe unter dem neuesten Release **Assets** auf und lade **Source code (tar.gz)** herunter.

   ![Das neueste Firmware-Release herunterladen.](yt:fHPyjVdTNg4@3:21)

2. Entpacke es und kopiere den Inhalt in dein Sketchbook, `~/Arduino`. Das Video verwendet Release
   0.8.4; nimm die Versionsnummer deiner Datei:

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   `ls` sollte `kaiaai-esp32` (den Sketch), `libraries`, `LICENSE`, `README.md` und `tools`
   auflisten. `tools` enthält das Plugin **ESP32FS** für **ESP32 Sketch Data Upload**, daher
   installierst du anders als unter Windows kein separates SPIFFS-Plugin.

3. Die ESP32-Upload-Tools rufen `python` auf, Ubuntu 22.04 hat aber nur `python3`. Verknüpfe die
   beiden:

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![Die Firmware ist kopiert und der python-Link angelegt.](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    `ln: failed to create symbolic link '/usr/bin/python': File exists` bedeutet, dass der Link
    schon existiert (zum Beispiel durch `python-is-python3`); überspringe diesen Schritt.

## Die Firmware hochladen

1. Starte die Arduino IDE neu, damit sie die neuen Bibliotheken und ESP32FS erkennt.
2. Öffne `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino` (**File → Open**).
3. Notiere dir die Ports unter **Tools → Port**, **bevor** du den Roboter anschließt. Auf meinem PC
   gibt es nur `/dev/ttyS0`, einen eingebauten seriellen Port.

   ![Vor dem Anschließen steht nur /dev/ttyS0 in der Liste.](yt:fHPyjVdTNg4@4:23)

4. Schließe den ESP32 an, während der Ein/Aus-Schalter des Roboters auf **OFF** steht.
5. Wähle unter **Tools → Port** den neuen Port, meist `/dev/ttyUSB0`.

   ![/dev/ttyUSB0 auswählen.](yt:fHPyjVdTNg4@4:39)

    !!! tip
        Oder führe `ls /dev/ttyUSB*` vor und nach dem Anschließen aus; der neue Eintrag ist dein
        Roboter.

6. Klicke auf **Upload**. Wenn die Ausgabe `Connecting....` zeigt, halte **BOOT** 3–5 Sekunden
   lang gedrückt.

   ![Halte BOOT 3–5 Sekunden gedrückt, während die IDE sich verbindet.](yt:fHPyjVdTNg4@4:50)

## Die Konfigurationsdaten hochladen

Der Ordner `data` des Sketches enthält YAML-Dateien, die die ESP32-Pins der Platine und die
Eigenschaften des Roboters beschreiben (Durchmesser von Grundplatte und Rädern, Radabstand,
Motortyp, Encoder-Impulse und mehr).

1. Drücke **Ctrl+K** (**Sketch → Show Sketch Folder**) und öffne den Ordner `data`.
2. Behalte die YAML-Datei für deine Platine und deinen Roboter und lösche die anderen
   `config*.yaml`-Dateien. Für das BLD-120MM-PACK (Mini-Gehäuse, Platine BDC-30P) behältst du
   `config_mini_bdc_30p.yaml`.

   ![config_mini_bdc_30p.yaml behalten.](yt:fHPyjVdTNg4@5:12)

3. Benenne sie in `config.yaml` um.

   ![In config.yaml umbenennen.](yt:fHPyjVdTNg4@5:22)

4. Zieh den ESP32 ab und schließe ihn wieder an.
5. Wähle **Tools → ESP32 Sketch Data Upload** und halte **BOOT** 3–5 Sekunden gedrückt, während
   er sich verbindet.

   ![Tools → ESP32 Sketch Data Upload.](yt:fHPyjVdTNg4@5:41)

6. Wenn er fertig ist, zieh den ESP32 ab und schließe ihn wieder an.

!!! update "SPIFFS-Upload scheitert unter Ubuntu"
    Das SPIFFS-Plugin unter Ubuntu baut manchmal das Image (`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`)
    und meldet dann `SPIFFS Upload failed!`, ohne den Upload überhaupt zu versuchen. Lade die Daten
    in diesem Fall einmal von einem Windows-PC hoch (Kapitel 3) und arbeite danach mit Ubuntu weiter.

## Das WLAN des Roboters konfigurieren

1. Öffne **Tools → Serial Monitor** (serieller Monitor) mit **115200** Baud. Du solltest die
   Firmware-Version, `SPIFFS mounted successfully`, `/config.yaml found; loaded OK` und
   `Setting up WiFi KAIA.AI; browse to http://192.168.4.1` sehen.
2. Kopiere die IP-Adresse deines PCs (achte auf das große `I`):

    ```bash
    hostname -I
    ```

   ![WLAN-Einrichtung bereit (oben); die IP-Adresse des PCs (unten).](yt:fHPyjVdTNg4@6:21)

    !!! note
        Wenn mehrere Adressen erscheinen (eine kann von Docker stammen), nimm die deines
        Heimnetzes, etwa `192.168.1.x`.

3. Verbinde deinen PC mit dem WLAN-Netz **KAIA.AI**.
4. Öffne im Browser `http://192.168.4.1`, gib die **SSID 2.4GHz** und das **WiFi Password** deines
   2.4-GHz-Netzes ein, füge die IP deines PCs in **Local PC IPv4** ein und klicke auf **Connect**.

   ![Die Seite Kaia.ai Robot Configurator.](yt:fHPyjVdTNg4@6:51)

5. Verbinde deinen PC wieder mit deinem lokalen WLAN.
6. Im Serial Monitor meldet der Roboter `Connecting to WiFi ...`; wenn er dort hängen bleibt,
   drücke **EN** (Reset). Sobald er verbunden ist, lädt er `/network.yaml`, gibt die Platine und
   das LiDAR-Modell aus und wiederholt `Connecting to Micro-ROS agent 192.168.1.139 ...` mit der IP
   deines PCs. Das ist zu erwarten: ROS2 läuft noch nicht.

   ![Der Roboter verbindet sich mit deinem WLAN.](yt:fHPyjVdTNg4@7:28)

## Docker Engine installieren

1. Öffne die Docker-Seite [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/).
2. Kopiere unter **Install using the apt repository** Schritt 1 (*Set up Docker's apt repository*)
   und führe ihn in deinem Terminal aus. Kopiere ihn von Dockers Seite, denn sie wird aktualisiert.

   ![Schritt 1 von Dockers Seite kopieren.](yt:fHPyjVdTNg4@7:51)

3. Führe Schritt 2 aus (*Install the Docker packages*). Zum Zeitpunkt des Videos lautete er:

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![Die Docker-Pakete werden installiert.](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. Teste es; du solltest **Hello from Docker!** sehen:

    ```bash
    sudo docker run hello-world
    ```

   ![Docker ist installiert.](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    Jeder `docker`-Befehl beginnt hier mit `sudo`. Wie du darauf verzichten kannst, steht in Dockers
    [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/).

## Das Image der Robotersoftware herunterladen

1. Halte [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) beim Abschnitt **Launch
   ROS2/Kaia.ai (Docker only)** offen; seine `# Ubuntu`-Zeilen sind die Befehle unten.
2. Lade das Image herunter (mehrere Gigabyte):

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![kaiaai/kaiaai:iron wird heruntergeladen.](yt:fHPyjVdTNg4@8:54)

## Terminator installieren

**Terminator** teilt ein Fenster in die drei oder vier Shells auf, die du brauchst.

1. Installiere es:

    ```bash
    sudo apt install terminator
    ```

   ![Terminator wird installiert.](yt:fHPyjVdTNg4@9:13)

2. Füge **Terminator** zu den Favoriten hinzu und starte es.
3. Drücke **Ctrl+Shift+O** (oder Rechtsklick, **Split Horizontally**), um es in zwei Teilfenster
   zu teilen.

   ![Ctrl+Shift+O teilt das Fenster.](yt:fHPyjVdTNg4@9:37)

## Die Robotersoftware starten

1. Starte im **oberen** Teilfenster den Container (die Ubuntu-Version des `docker run` aus
   Kapitel 3):

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   Im Vergleich zu Windows:

   - `-v ~/maps:/root/maps` speichert Karten in `~/maps` statt in `c:\maps`.
   - `-p 8888:8888/udp` ist der Port des micro-ROS-Agenten für den Roboter; `-p 4430:4430/tcp` ist
     derselbe zusätzliche Port wie unter Windows.
   - `-e DISPLAY`, `-e QT_X11_NO_MITSHM=1` und die Volumes `/tmp/.X11-unix` und `${XAUTHORITY}`
     lassen RViz auf deinem Desktop zeichnen, daher ist kein X-Server nötig.

2. Öffne im **unteren** Teilfenster eine zweite Shell im Container:

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![Beide Teilfenster am Prompt des Containers, root@...:/ros_ws#.](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## Den Roboter in Betrieb nehmen

Ab hier funktioniert alles wie in Kapitel 3.

1. Starte im oberen Teilfenster die Inbetriebnahme:

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Der micro-ROS-Agent startet auf Port 8888.](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. Zieh das USB-Kabel ab, montiere den LiDAR, falls du ihn abgenommen hast, und schalte den Roboter
   auf **ON**.

3. Der Roboter verbindet sich, das obere Teilfenster zeigt Telemetrie und der LiDAR dreht sich.

   ![Der LiDAR dreht sich, sobald der Roboter verbunden ist.](yt:fHPyjVdTNg4@10:41)

    !!! note
        Gelegentliche Zeilen `1 message(s) lost` und `RESULT_CRC_ERROR` sind verlorene WLAN-Pakete
        und harmlos. Wenn sie ständig durchlaufen oder RViz stockt, siehe "Häufige CRC-Fehler" in
        Anhang B.

4. Starte im unteren Teilfenster die Fernsteuerung per Tastatur:

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   **w** fährt vorwärts, **x** rückwärts, **a** und **d** drehen nach links und rechts, **space**
   (Leertaste) hält an.

   ![Die Fernsteuerung im unteren Teilfenster.](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## Den Roboter visualisieren

1. Klicke mit der rechten Maustaste in das obere Teilfenster, wähle **Split Horizontally** und
   öffne eine weitere Shell im Container:

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. Starte die Visualisierung:

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Drei Teilfenster: Inbetriebnahme, Monitor und Fernsteuerung.](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. RViz zeigt den LiDAR-Scan und einen roten Richtungspfeil. Fahre aus dem Teilfenster der
   Fernsteuerung und beobachte, wie sich der Scan bewegt.

   ![RViz beim Fahren mit d, a und space.](yt:fHPyjVdTNg4@11:44)

## Alles beenden

1. Schließe RViz.
2. Drücke in jedem Teilfenster **Ctrl+C**.
3. Tippe `exit` im oberen Teilfenster. `--rm` entfernt den Container und beendet die anderen
   Shells. Schließe Terminator.

   ![Ctrl+C in jedem Teilfenster, dann exit im oberen.](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

Beim nächsten Mal startest du einfach den Container, führst `physical.launch.py` aus und schaltest
den Roboter ein. Verwende in den folgenden Kapiteln das `sudo docker run` aus diesem Kapitel überall
dort, wo sie das für Windows zeigen.

!!! tip "Kartierung unter Ubuntu"
    Karten, die im Container unter `/root/maps` gespeichert werden, landen auf deinem PC in
    `~/maps`. Für die Simulation lässt du `-p 4430:4430/tcp` weg:

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## Alternativen

**ROS2 ohne Docker.** Unter Ubuntu 22.04 installierst du ROS2 Iron und die Kaia.ai-Pakete mit zwei
Skripten von [github.com/kaiaai/install](https://github.com/kaiaai/install). Führe sie als dein
normaler Benutzer aus; sie fragen nach deinem Passwort, wenn sie `sudo` brauchen:

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

Überall, wo dieses Kapitel `sudo docker exec -it makerspet bash` ausführt, öffnest du stattdessen
ein normales Terminal.

**ROS2 Jazzy.** Das Jazzy-Image, `kaiaai/kaiaai:jazzy`, startest du unter Linux mit `start_jazzy.sh`:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

Ohne Docker, unter Ubuntu 24.04:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "Jazzy-Image: --ipc=host immer zusammen mit --net=host"
    Das Jazzy-Image überträgt ROS2-Nachrichten über Shared Memory, und `start_jazzy.sh` verwendet
    `--net=host`. Wenn du in deinem eigenen `docker run` `--net=host` verwendest, füge `--ipc=host`
    hinzu. Ohne das sehen ROS2-Nodes außerhalb des Containers (auf deinem PC oder in einem anderen
    `--net=host`-Container) zwar seine Topics, empfangen aber keine Nachrichten. Nodes im Container
    und der Roboter funktionieren so oder so.

**Raspberry Pi und andere ARM64-Boards.** Das Docker-Image gibt es nur für x86-64. Installiere
Ubuntu 22.04 auf dem Pi und führe die beiden Iron-Skripte oben aus (oder folge der offiziellen
Anleitung für die .deb-Pakete von ROS2 Iron unter Ubuntu). Für Jazzy nimmst du Ubuntu 24.04 und die
beiden Jazzy-Skripte.

**Ubuntu in einer virtuellen Maschine unter Windows.** Wenn WSL2 nicht funktioniert, kannst du
diesem Kapitel in einer VM mit Ubuntu 22.04 folgen. Ich empfehle es nicht: Nach meiner Erfahrung
macht die VM ROS2 träge. Du kannst die Firmware auch unter Windows hochladen (Kapitel 3) und in der
VM nur ROS2 laufen lassen.
