# 8. Folosiți un PC cu Ubuntu

Videoclip (în engleză): [Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

Acest capitol reia capitolele 2 și 3 pe un PC cu **Ubuntu 22.04**. Diferențele: îi dați
utilizatorului dumneavoastră acces la porturile seriale, instalați două componente Python de care
are nevoie programul de încărcare pentru ESP32, folosiți Docker Engine în loc de Docker Desktop și
partajați afișajul X11 cu containerul în loc să rulați un server X. Pașii identici cu cei din
Windows sunt prezentați pe scurt, cu trimitere la capitolul 3.

Socotiți cam o oră, plus timpul de descărcare a imaginii Docker. Aveți nevoie de robotul asamblat,
de un cablu USB pentru ESP32 și de o rețea WiFi de 2.4 GHz.

![Instalarea software-ului și punerea în funcțiune pe Ubuntu 22.04.](yt:fHPyjVdTNg4@0:21)

## Instalați Arduino IDE 1.8.19

1. Pe arduino.cc, faceți clic pe **Software**, derulați până la **Legacy IDE (1.8.X)** și descărcați
   **Arduino IDE 1.8.19** pentru **Linux 64 bits**. (**Just download** sare peste donație.)

   ![Descărcați Legacy IDE 1.8.19 pentru Linux pe 64 de biți.](yt:fHPyjVdTNg4@0:38)

2. Deschideți un terminal: faceți clic pe grila **Apps**, tastați `terminal`, faceți clic dreapta pe
   pictograma Terminal și alegeți **Add to Favorites**.
3. Dezarhivați arhiva (apăsați **Tab** pentru a completa numele fișierelor):

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![Dezarhivarea arhivei Arduino.](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. Rulați scriptul de instalare. Vă cere parola, deoarece instalează pentru tot sistemul:

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![Scriptul de instalare se încheie cu „done!”.](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. În **Apps**, adăugați **Arduino IDE** la Favorites și porniți-l.

## Adăugați toolchain-ul ESP32

La fel ca în capitolul 3.

1. În **File → Preferences**, lipiți acest URL în **Additional Boards Manager URLs**:

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![Adăugarea URL-ului de plăci Espressif.](yt:fHPyjVdTNg4@1:58)

2. În **Tools → Board → Boards Manager**, setați **Type** la **Contributed**, găsiți **esp32 by
   Espressif Systems**, selectați **2.0.17** și faceți clic pe **Install**.

   ![Instalați esp32, versiunea 2.0.17.](yt:fHPyjVdTNg4@2:12)

3. Selectați **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Alegeți ESP32 Dev Module.](yt:fHPyjVdTNg4@2:25)

!!! update "De la înregistrarea videoclipului"
    Rămâneți la pachetul de plăci ESP32 **2.0.17**. În 2.0.15, HardwareSerial nu funcționează:
    firmware-ul se compilează, dar LiDAR-ul nu returnează date. Versiunile 3.x au eliminat
    `ledcAttachPin`/`ledcSetup`, de care firmware-ul are nevoie.

## Obțineți acces la porturile seriale și instalați pyserial

Pe Ubuntu, doar membrii grupului `dialout` pot deschide porturile seriale, iar programul de
încărcare pentru ESP32 (`esptool.py`) are nevoie de două corecturi Python.

1. Adăugați-vă utilizatorul în `dialout` (în videoclip, `YOUR_USERNAME` este `ilia`):

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. **Reporniți PC-ul**, ca apartenența la grup să intre în vigoare.

3. Instalați pip și biblioteca serială pentru Python:

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![pyserial instalat.](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   Ignorați avertismentul că `pyserial-miniterm` și `pyserial-ports` nu sunt în PATH; Arduino IDE
   nu le folosește.

!!! tip "Încărcarea eșuează cu „No module named 'serial'”"
    Fără pyserial, încărcarea se termină cu `ModuleNotFoundError: No module named 'serial'` și
    `Error compiling for board ESP32 Dev Module.` Rulați cele două comenzi de mai sus și încărcați
    din nou.

## Descărcați firmware-ul și copiați-l în sketchbook

1. Pe [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware), faceți clic pe **Releases**,
   extindeți **Assets** sub ultima versiune și descărcați **Source code (tar.gz)**.

   ![Descărcați ultima versiune a firmware-ului.](yt:fHPyjVdTNg4@3:21)

2. Dezarhivați-o și copiați conținutul în sketchbook-ul dumneavoastră, `~/Arduino`. Videoclipul
   folosește versiunea 0.8.4; folosiți numărul de versiune al fișierului dumneavoastră:

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   `ls` ar trebui să afișeze `kaiaai-esp32` (sketch-ul), `libraries`, `LICENSE`, `README.md` și
   `tools`. `tools` conține pluginul **ESP32FS** pentru **ESP32 Sketch Data Upload**, așa că, spre
   deosebire de Windows, nu instalați un plugin SPIFFS separat.

3. Instrumentele de încărcare pentru ESP32 apelează `python`, dar Ubuntu 22.04 are doar `python3`.
   Creați o legătură:

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![Firmware-ul copiat și legătura python creată.](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    `ln: failed to create symbolic link '/usr/bin/python': File exists` înseamnă că legătura există
    deja (de exemplu, din `python-is-python3`); săriți acest pas.

## Încărcați firmware-ul

1. Reporniți Arduino IDE, ca să preia noile biblioteci și ESP32FS.
2. Deschideți `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino` (**File → Open**).
3. **Înainte** de a conecta robotul, notați porturile din **Tools → Port**. Pe PC-ul meu există doar
   `/dev/ttyS0`, un port serial integrat.

   ![Înainte de conectare, apare doar /dev/ttyS0.](yt:fHPyjVdTNg4@4:23)

4. Conectați ESP32-ul cu întrerupătorul de alimentare al robotului pe **OFF**.
5. În **Tools → Port**, selectați portul nou, de obicei `/dev/ttyUSB0`.

   ![Selectați /dev/ttyUSB0.](yt:fHPyjVdTNg4@4:39)

    !!! tip
        Sau rulați `ls /dev/ttyUSB*` înainte și după conectare; intrarea nouă este robotul.

6. Faceți clic pe **Upload**. Când în fereastra de ieșire apare `Connecting....`, țineți apăsat
   **BOOT** 3–5 secunde.

   ![Țineți apăsat BOOT 3–5 secunde cât timp IDE-ul se conectează.](yt:fHPyjVdTNg4@4:50)

## Încărcați datele de configurare

Folderul `data` al sketch-ului conține fișiere YAML care descriu pinii ESP32 ai plăcii și
proprietățile robotului (diametrul bazei și al roților, distanța dintre roți, tipul motorului,
impulsurile encoderului și altele).

1. Apăsați **Ctrl+K** (**Sketch → Show Sketch Folder**) și deschideți folderul `data`.
2. Păstrați fișierul YAML pentru placa și robotul dumneavoastră și ștergeți celelalte fișiere
   `config*.yaml`. Pentru BLD-120MM-PACK (corp Mini, placa BDC-30P), păstrați
   `config_mini_bdc_30p.yaml`.

   ![Păstrați config_mini_bdc_30p.yaml.](yt:fHPyjVdTNg4@5:12)

3. Redenumiți-l `config.yaml`.

   ![Redenumiți-l config.yaml.](yt:fHPyjVdTNg4@5:22)

4. Deconectați ESP32-ul și conectați-l din nou.
5. Alegeți **Tools → ESP32 Sketch Data Upload** și țineți apăsat **BOOT** 3–5 secunde în timp ce se
   conectează.

   ![Tools → ESP32 Sketch Data Upload.](yt:fHPyjVdTNg4@5:41)

6. La final, deconectați și reconectați ESP32-ul.

!!! update "Încărcarea SPIFFS eșuează pe Ubuntu"
    Pluginul SPIFFS pentru Ubuntu construiește uneori imaginea (`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`)
    și apoi afișează `SPIFFS Upload failed!` fără să încerce încărcarea. În acest caz, încărcați
    datele o dată de pe un PC cu Windows (capitolul 3), apoi continuați pe Ubuntu.

## Configurați WiFi-ul robotului

1. Deschideți **Tools → Serial Monitor** la **115200** baud. Ar trebui să vedeți versiunea
   firmware-ului, `SPIFFS mounted successfully`, `/config.yaml found; loaded OK` și
   `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`.
2. Copiați adresa IP a PC-ului (atenție la `I` mare):

    ```bash
    hostname -I
    ```

   ![Configurarea WiFi este pregătită (sus); adresa IP a PC-ului (jos).](yt:fHPyjVdTNg4@6:21)

    !!! note
        Dacă apar mai multe adrese (una poate fi a Docker), folosiți-o pe cea din rețeaua de acasă,
        de exemplu `192.168.1.x`.

3. Conectați PC-ul la rețeaua WiFi **KAIA.AI**.
4. Accesați `http://192.168.4.1`, introduceți **SSID 2.4GHz** și **WiFi Password** pentru rețeaua
   de 2.4 GHz, lipiți IP-ul PC-ului în **Local PC IPv4** și faceți clic pe **Connect**.

   ![Pagina Kaia.ai Robot Configurator.](yt:fHPyjVdTNg4@6:51)

5. Reconectați PC-ul la WiFi-ul local.
6. În Serial Monitor, robotul afișează `Connecting to WiFi ...`; dacă rămâne blocat, apăsați
   **EN** (reset). După conectare, încarcă `/network.yaml`, afișează modelul plăcii și al
   LiDAR-ului și repetă `Connecting to Micro-ROS agent 192.168.1.139 ...` cu IP-ul PC-ului
   dumneavoastră. Este normal: ROS2 nu rulează încă.

   ![Robotul se conectează la rețeaua WiFi.](yt:fHPyjVdTNg4@7:28)

## Instalați Docker Engine

1. Deschideți pagina Docker [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/).
2. La **Install using the apt repository**, copiați pasul 1 (*Set up Docker's apt repository*) și
   rulați-l în terminal. Copiați-l de pe pagina Docker, pentru că îl actualizează.

   ![Copiați pasul 1 de pe pagina Docker.](yt:fHPyjVdTNg4@7:51)

3. Rulați pasul 2 (*Install the Docker packages*). La momentul videoclipului era:

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![Instalarea pachetelor Docker.](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. Testați instalarea; ar trebui să vedeți **Hello from Docker!**:

    ```bash
    sudo docker run hello-world
    ```

   ![Docker instalat.](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    Aici, fiecare comandă `docker` începe cu `sudo`. Ca să renunțați la el, vedeți
    [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/) de la Docker.

## Descărcați imaginea cu software-ul robotului

1. Țineți deschisă pagina [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) la secțiunea
   **Launch ROS2/Kaia.ai (Docker only)**; liniile ei `# Ubuntu` sunt comenzile de mai jos.
2. Descărcați imaginea (câțiva gigaocteți):

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![Descărcarea kaiaai/kaiaai:iron.](yt:fHPyjVdTNg4@8:54)

## Instalați Terminator

**Terminator** împarte o singură fereastră în cele trei sau patru shell-uri de care veți avea nevoie.

1. Instalați-l:

    ```bash
    sudo apt install terminator
    ```

   ![Instalarea Terminator.](yt:fHPyjVdTNg4@9:13)

2. Adăugați **Terminator** la Favorites și porniți-l.
3. Apăsați **Ctrl+Shift+O** (sau clic dreapta, **Split Horizontally**) pentru a-l împărți în două
   panouri.

   ![Ctrl+Shift+O împarte fereastra.](yt:fHPyjVdTNg4@9:37)

## Porniți software-ul robotului

1. În panoul de **sus**, porniți containerul (varianta Ubuntu a comenzii `docker run` din
   capitolul 3):

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   Față de Windows:

   - `-v ~/maps:/root/maps` salvează hărțile în `~/maps` în loc de `c:\maps`.
   - `-p 8888:8888/udp` este portul agentului micro-ROS al robotului; `-p 4430:4430/tcp` este
     același port suplimentar ca pe Windows.
   - `-e DISPLAY`, `-e QT_X11_NO_MITSHM=1` și volumele `/tmp/.X11-unix` și `${XAUTHORITY}` îi
     permit lui RViz să deseneze pe desktop, așa că nu aveți nevoie de un server X.

2. În panoul de **jos**, deschideți un al doilea shell în container:

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![Ambele panouri la promptul containerului, root@...:/ros_ws#.](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## Puneți robotul în funcțiune

De aici înainte, totul funcționează ca în capitolul 3.

1. În panoul de sus, porniți punerea în funcțiune:

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Agentul micro-ROS pornește pe portul 8888.](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. Deconectați cablul USB, montați LiDAR-ul dacă l-ați scos și porniți robotul (**ON**).

3. Robotul se conectează, panoul de sus afișează telemetria, iar LiDAR-ul se rotește.

   ![LiDAR-ul se rotește după ce robotul se conectează.](yt:fHPyjVdTNg4@10:41)

    !!! note
        Liniile ocazionale `1 message(s) lost` și `RESULT_CRC_ERROR` sunt pachete WiFi pierdute și
        sunt inofensive. Dacă defilează continuu sau RViz se blochează, vedeți „Erori CRC frecvente”
        în anexa B.

4. În panoul de jos, porniți teleoperarea de la tastatură:

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   **w** merge înainte, **x** merge înapoi, **a** și **d** virează la stânga și la dreapta, **space**
   oprește.

   ![Teleoperarea în panoul de jos.](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## Vizualizați robotul

1. Faceți clic dreapta pe panoul de sus, alegeți **Split Horizontally** și deschideți încă un shell
   în container:

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. Porniți vizualizarea:

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Trei panouri: punerea în funcțiune, monitorizarea și teleoperarea.](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. RViz afișează scanarea LiDAR și o săgeată roșie de direcție. Conduceți din panoul de teleoperare
   și urmăriți cum se mișcă scanarea.

   ![RViz în timpul conducerii cu d, a și space.](yt:fHPyjVdTNg4@11:44)

## Opriți totul

1. Închideți RViz.
2. Apăsați **Ctrl+C** în fiecare panou.
3. Tastați `exit` în panoul de sus. `--rm` șterge containerul și închide celelalte shell-uri.
   Închideți Terminator.

   ![Ctrl+C în fiecare panou, apoi exit în panoul de sus.](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

Data viitoare, doar porniți containerul, rulați `physical.launch.py` și porniți robotul. În
capitolele următoare, folosiți comanda `sudo docker run` din acest capitol oriunde apare cea pentru
Windows.

!!! tip "Cartografierea pe Ubuntu"
    Hărțile salvate în `/root/maps` în container ajung în `~/maps` pe PC. Pentru simulare, eliminați
    `-p 4430:4430/tcp`:

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## Alternative

**ROS2 fără Docker.** Pe Ubuntu 22.04, instalați ROS2 Iron și pachetele Kaia.ai cu două scripturi
de pe [github.com/kaiaai/install](https://github.com/kaiaai/install). Rulați-le ca utilizator
obișnuit; vă cer parola când au nevoie de `sudo`:

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

Oriunde acest capitol rulează `sudo docker exec -it makerspet bash`, deschideți în schimb un
terminal obișnuit.

**ROS2 Jazzy.** Imaginea Jazzy, `kaiaai/kaiaai:jazzy`, pornește pe Linux cu `start_jazzy.sh`:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

Fără Docker, pe Ubuntu 24.04:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "Imaginea Jazzy: adăugați --ipc=host oricând folosiți --net=host"
    Imaginea Jazzy transmite mesajele ROS2 prin memorie partajată, iar `start_jazzy.sh` folosește
    `--net=host`. În propria comandă `docker run` cu `--net=host`, adăugați `--ipc=host`. Fără el,
    nodurile ROS2 din afara containerului (pe PC sau într-un alt container `--net=host`) îi văd
    topicurile, dar nu primesc niciun mesaj. Nodurile din container, precum și robotul, funcționează
    în ambele cazuri.

**Raspberry Pi și alte plăci ARM64.** Imaginea Docker există doar pentru x86-64. Instalați Ubuntu
22.04 pe Pi și rulați cele două scripturi Iron de mai sus (sau urmați instrucțiunile oficiale ROS2
Iron pentru Ubuntu, cu pachete .deb). Pentru Jazzy, folosiți Ubuntu 24.04 și cele două scripturi
Jazzy.

**Ubuntu într-o mașină virtuală pe Windows.** Dacă WSL2 nu funcționează, puteți urma acest capitol
într-o mașină virtuală (VM) cu Ubuntu 22.04. Nu o recomand: din experiența mea, VM-ul face ca ROS2
să meargă greoi. Puteți și să încărcați firmware-ul de pe Windows (capitolul 3) și să rulați în VM
doar ROS2.
