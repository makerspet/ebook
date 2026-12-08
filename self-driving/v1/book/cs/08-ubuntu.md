# 8. Použijte místo toho PC s Ubuntu

Video (v angličtině): [Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

Tato kapitola opakuje kapitoly 2 a 3 na PC s **Ubuntu 22.04**. Rozdíly: svému uživateli dáte
přístup k sériovým portům, doinstalujete dvě věci pro Python, které potřebuje nástroj pro nahrávání
do ESP32, místo Docker Desktop použijete Docker Engine a místo X serveru zpřístupníte kontejneru
svůj displej X11. Kroky shodné s Windows jsou zkrácené a odkazují zpět na kapitolu 3.

Počítejte zhruba s hodinou plus časem na stažení obrazu Dockeru. Potřebujete sestaveného robota,
kabel USB pro ESP32 a síť WiFi 2.4 GHz.

![Instalace softwaru a oživení na Ubuntu 22.04.](yt:fHPyjVdTNg4@0:21)

## Nainstalujte Arduino IDE 1.8.19

1. Na arduino.cc klikněte na **Software**, sjeďte k **Legacy IDE (1.8.X)** a stáhněte **Arduino IDE
   1.8.19** pro **Linux 64 bits**. (**Just download** přeskočí dar.)

   ![Stáhněte Legacy IDE 1.8.19 pro 64bitový Linux.](yt:fHPyjVdTNg4@0:38)

2. Otevřete terminál: klikněte na mřížku **Apps**, napište `terminal`, klikněte pravým tlačítkem na
   ikonu Terminal a zvolte **Add to Favorites**.
3. Rozbalte archiv (klávesou **Tab** doplníte názvy souborů):

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![Rozbalení archivu Arduina.](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. Spusťte instalační skript. Zeptá se na heslo, protože instaluje pro celý systém:

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![Instalační skript skončí hlášením „done!“.](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. V **Apps** přidejte **Arduino IDE** do oblíbených a spusťte ho.

## Přidejte nástroje pro ESP32

Stejně jako v kapitole 3.

1. V **File → Preferences** vložte do **Additional Boards Manager URLs** tuto adresu:

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![Přidání URL desek Espressif.](yt:fHPyjVdTNg4@1:58)

2. V **Tools → Board → Boards Manager** nastavte **Type** na **Contributed**, najděte **esp32 by
   Espressif Systems**, vyberte **2.0.17** a klikněte na **Install**.

   ![Nainstalujte esp32 ve verzi 2.0.17.](yt:fHPyjVdTNg4@2:12)

3. Zvolte **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Zvolte ESP32 Dev Module.](yt:fHPyjVdTNg4@2:25)

!!! update "Od natočení videa"
    Zůstaňte u balíčku desek ESP32 ve verzi **2.0.17**. Ve verzi 2.0.15 je rozbitý HardwareSerial:
    firmware se zkompiluje, ale LiDAR nevrací žádná data. Verze 3.x odstranila `ledcAttachPin`/`ledcSetup`,
    které firmware potřebuje.

## Zpřístupněte si sériové porty a nainstalujte pyserial

Na Ubuntu mohou sériové porty otevírat jen členové skupiny `dialout` a nástroj pro nahrávání do
ESP32 (`esptool.py`) potřebuje dvě úpravy Pythonu.

1. Přidejte svého uživatele do skupiny `dialout` (ve videu je `YOUR_USERNAME` `ilia`):

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. **Restartujte PC**, aby se členství ve skupině projevilo.

3. Nainstalujte pip a knihovnu Pythonu pro sériový port:

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![pyserial je nainstalovaný.](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   Varování, že `pyserial-miniterm` a `pyserial-ports` nejsou v PATH, ignorujte; Arduino IDE je
   nepoužívá.

!!! tip "Nahrávání selže s hlášením „No module named 'serial'“"
    Bez pyserial skončí nahrávání chybou `ModuleNotFoundError: No module named 'serial'`
    a `Error compiling for board ESP32 Dev Module.` Spusťte oba příkazy výše a nahrajte znovu.

## Stáhněte firmware a zkopírujte ho do složky sketchů

1. Na [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) klikněte na **Releases**,
   u nejnovějšího vydání rozbalte **Assets** a stáhněte **Source code (tar.gz)**.

   ![Stáhněte nejnovější vydání firmwaru.](yt:fHPyjVdTNg4@3:21)

2. Rozbalte ho a jeho obsah zkopírujte do složky sketchů `~/Arduino`. Video používá vydání 0.8.4;
   použijte číslo verze svého souboru:

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   `ls` by měl vypsat `kaiaai-esp32` (sketch), `libraries`, `LICENSE`, `README.md` a `tools`.
   Složka `tools` obsahuje plugin **ESP32FS** pro **ESP32 Sketch Data Upload**, takže na rozdíl od
   Windows nemusíte instalovat samostatný plugin SPIFFS.

3. Nástroje pro nahrávání do ESP32 volají `python`, ale Ubuntu 22.04 má jen `python3`. Propojte je
   odkazem:

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![Firmware je zkopírovaný a odkaz na python vytvořený.](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    `ln: failed to create symbolic link '/usr/bin/python': File exists` znamená, že odkaz už
    existuje (například z balíčku `python-is-python3`); tento krok přeskočte.

## Nahrajte firmware

1. Restartujte Arduino IDE, aby načetlo nové knihovny a ESP32FS.
2. Otevřete `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino` (**File → Open**).
3. **Než** robota připojíte, poznamenejte si porty v **Tools → Port**. Na mém PC je tam jen
   `/dev/ttyS0`, vestavěný sériový port.

   ![Před připojením je v seznamu jen /dev/ttyS0.](yt:fHPyjVdTNg4@4:23)

4. Připojte ESP32, vypínač robota přitom nechte **vypnutý (OFF)**.
5. V **Tools → Port** vyberte nový port, obvykle `/dev/ttyUSB0`.

   ![Vyberte /dev/ttyUSB0.](yt:fHPyjVdTNg4@4:39)

    !!! tip
        Nebo spusťte `ls /dev/ttyUSB*` před připojením a po něm; nová položka je váš robot.

6. Klikněte na **Upload**. Jakmile se ve výstupu objeví `Connecting....`, podržte **BOOT** na 3–5
   sekund.

   ![Během připojování IDE držte BOOT 3–5 sekund.](yt:fHPyjVdTNg4@4:50)

## Nahrajte konfigurační data

Složka `data` sketche obsahuje soubory YAML, které popisují piny ESP32 na desce a vlastnosti robota
(průměr základny a kol, rozchod kol, typ motoru, počet pulzů enkodéru a další).

1. Stiskněte **Ctrl+K** (**Sketch → Show Sketch Folder**) a otevřete složku `data`.
2. Ponechte soubor YAML pro svou desku a robota a ostatní soubory `config*.yaml` smažte. Pro
   BLD-120MM-PACK (tělo Mini, deska BDC-30P) ponechte `config_mini_bdc_30p.yaml`.

   ![Ponechte config_mini_bdc_30p.yaml.](yt:fHPyjVdTNg4@5:12)

3. Přejmenujte ho na `config.yaml`.

   ![Přejmenujte ho na config.yaml.](yt:fHPyjVdTNg4@5:22)

4. Odpojte ESP32 a znovu ho připojte.
5. Zvolte **Tools → ESP32 Sketch Data Upload** a během připojování držte **BOOT** 3–5 sekund.

   ![Tools → ESP32 Sketch Data Upload.](yt:fHPyjVdTNg4@5:41)

6. Po dokončení ESP32 odpojte a znovu připojte.

!!! update "Nahrávání SPIFFS na Ubuntu selhává"
    Plugin SPIFFS na Ubuntu někdy sestaví obraz (`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`)
    a pak vypíše `SPIFFS Upload failed!`, aniž by se o nahrání vůbec pokusil. V takovém případě
    nahrajte data jednou z PC s Windows (kapitola 3) a dál pokračujte na Ubuntu.

## Nastavte WiFi robota

1. Otevřete **Tools → Serial Monitor** (sériový monitor) na **115200** baudech. Měli byste vidět
   verzi firmwaru, `SPIFFS mounted successfully`, `/config.yaml found; loaded OK`
   a `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`.
2. Zkopírujte IP adresu svého PC (všimněte si velkého `I`):

    ```bash
    hostname -I
    ```

   ![Nastavení WiFi je připravené (nahoře); IP adresa PC (dole).](yt:fHPyjVdTNg4@6:21)

    !!! note
        Pokud vypíše několik adres (jedna může patřit Dockeru), použijte adresu z vaší domácí sítě,
        například `192.168.1.x`.

3. Připojte PC k síti WiFi **KAIA.AI**.
4. Otevřete v prohlížeči `http://192.168.4.1`, zadejte svou síť 2.4 GHz do **SSID 2.4GHz** a heslo do
   **WiFi Password**, vložte IP adresu PC do **Local PC IPv4** a klikněte na **Connect**.

   ![Stránka Kaia.ai Robot Configurator.](yt:fHPyjVdTNg4@6:51)

5. Připojte PC zpět k místní WiFi.
6. V Serial Monitoru robot vypisuje `Connecting to WiFi ...`; pokud se zasekne, stiskněte **EN**
   (reset). Po připojení načte `/network.yaml`, vypíše model desky a LiDARu a opakuje
   `Connecting to Micro-ROS agent 192.168.1.139 ...` s IP adresou vašeho PC. To je v pořádku:
   ROS2 zatím neběží.

   ![Robot se připojí k vaší síti WiFi.](yt:fHPyjVdTNg4@7:28)

## Nainstalujte Docker Engine

1. Otevřete stránku Dockeru [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/).
2. V části **Install using the apt repository** zkopírujte krok 1 (*Set up Docker's apt repository*)
   a spusťte ho v terminálu. Kopírujte ho ze stránky Dockeru, protože ho aktualizují.

   ![Zkopírujte krok 1 ze stránky Dockeru.](yt:fHPyjVdTNg4@7:51)

3. Spusťte krok 2 (*Install the Docker packages*). V době natáčení videa vypadal takto:

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![Instalace balíčků Dockeru.](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. Vyzkoušejte ho; měli byste vidět **Hello from Docker!**:

    ```bash
    sudo docker run hello-world
    ```

   ![Docker je nainstalovaný.](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    Každý příkaz `docker` zde začíná `sudo`. Jak se ho zbavit, popisuje stránka Dockeru
    [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/).

## Stáhněte obraz se softwarem robota

1. Mějte otevřenou stránku [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) v části
   **Launch ROS2/Kaia.ai (Docker only)**; její řádky `# Ubuntu` jsou příkazy uvedené níže.
2. Stáhněte obraz (několik gigabajtů):

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![Stahování kaiaai/kaiaai:iron.](yt:fHPyjVdTNg4@8:54)

## Nainstalujte Terminator

**Terminator** rozdělí jedno okno na tři nebo čtyři shelly, které budete potřebovat.

1. Nainstalujte ho:

    ```bash
    sudo apt install terminator
    ```

   ![Instalace Terminatoru.](yt:fHPyjVdTNg4@9:13)

2. Přidejte **Terminator** do oblíbených a spusťte ho.
3. Stiskněte **Ctrl+Shift+O** (nebo pravé tlačítko, **Split Horizontally**) a rozdělte okno na dva
   panely.

   ![Ctrl+Shift+O rozdělí okno.](yt:fHPyjVdTNg4@9:37)

## Spusťte software robota

1. V **horním** panelu spusťte kontejner (verze příkazu `docker run` z kapitoly 3 pro Ubuntu):

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   Oproti Windows:

   - `-v ~/maps:/root/maps` ukládá mapy do `~/maps` místo `c:\maps`.
   - `-p 8888:8888/udp` je port agenta micro-ROS pro robota; `-p 4430:4430/tcp` je stejný přídavný
     port jako ve Windows.
   - `-e DISPLAY`, `-e QT_X11_NO_MITSHM=1` a svazky `/tmp/.X11-unix` a `${XAUTHORITY}` umožní RVizu
     kreslit na vaši plochu, takže X server není potřeba.

2. V **dolním** panelu otevřete v kontejneru druhý shell:

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![Oba panely s výzvou kontejneru root@...:/ros_ws#.](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## Oživte robota

Odtud vše funguje jako v kapitole 3.

1. V horním panelu spusťte oživení:

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Agent micro-ROS se spustí na portu 8888.](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. Odpojte kabel USB, namontujte LiDAR, pokud jste ho sundali, a zapněte robota (**ON**).

3. Robot se připojí, horní panel vypisuje telemetrii a LiDAR se točí.

   ![Jakmile se robot připojí, LiDAR se roztočí.](yt:fHPyjVdTNg4@10:41)

    !!! note
        Občasné řádky `1 message(s) lost` a `RESULT_CRC_ERROR` jsou ztracené pakety WiFi a nevadí.
        Pokud se objevují neustále nebo se RViz zasekává, viz „Časté chyby CRC“ v příloze B.

4. V dolním panelu spusťte dálkové ovládání z klávesnice:

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   **w** jede vpřed, **x** couvá, **a** a **d** otáčejí vlevo a vpravo, **mezerník** zastaví.

   ![Dálkové ovládání v dolním panelu.](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## Zobrazte robota

1. Klikněte pravým tlačítkem na horní panel, zvolte **Split Horizontally** a otevřete další shell
   kontejneru:

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. Spusťte vizualizaci:

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Tři panely: oživení, monitor a dálkové ovládání.](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. RViz zobrazuje sken LiDARu a červenou šipku směru. Jezděte z panelu dálkového ovládání a sledujte,
   jak se sken pohybuje.

   ![RViz při jízdě klávesami d, a a mezerníkem.](yt:fHPyjVdTNg4@11:44)

## Vypněte vše

1. Zavřete RViz.
2. V každém panelu stiskněte **Ctrl+C**.
3. V horním panelu napište `exit`. `--rm` kontejner odstraní a ukončí ostatní shelly. Zavřete
   Terminator.

   ![Ctrl+C v každém panelu, pak exit v horním panelu.](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

Příště stačí spustit kontejner, spustit `physical.launch.py` a zapnout robota. V dalších
kapitolách použijte příkaz `sudo docker run` z této kapitoly všude, kde je uveden ten pro Windows.

!!! tip "Mapování na Ubuntu"
    Mapy uložené v kontejneru do `/root/maps` skončí na vašem PC v `~/maps`. Pro simulaci vynechte
    `-p 4430:4430/tcp`:

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## Alternativy

**ROS2 bez Dockeru.** Na Ubuntu 22.04 nainstalujete ROS2 Iron a balíčky Kaia.ai dvěma skripty
z [github.com/kaiaai/install](https://github.com/kaiaai/install). Spouštějte je jako běžný
uživatel; o heslo si řeknou, až budou potřebovat `sudo`:

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

Všude, kde tato kapitola spouští `sudo docker exec -it makerspet bash`, otevřete místo toho obyčejný
terminál.

**ROS2 Jazzy.** Obraz s Jazzy, `kaiaai/kaiaai:jazzy`, se na Linuxu spouští skriptem `start_jazzy.sh`:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

Bez Dockeru, na Ubuntu 24.04:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "Obraz s Jazzy: kdykoli použijete --net=host, přidejte --ipc=host"
    Obraz s Jazzy předává zprávy ROS2 přes sdílenou paměť a `start_jazzy.sh` používá `--net=host`.
    Ve vlastním `docker run` s `--net=host` přidejte `--ipc=host`. Bez něj uzly ROS2 mimo kontejner
    (na vašem PC nebo v jiném kontejneru s `--net=host`) vidí jeho topicy, ale nedostávají žádné
    zprávy. Uzly uvnitř kontejneru a robot fungují v obou případech.

**Raspberry Pi a další desky ARM64.** Obraz Dockeru je jen pro x86-64. Nainstalujte na Pi Ubuntu
22.04 a spusťte dva skripty pro Iron uvedené výše (nebo postupujte podle oficiálního návodu
k instalaci ROS2 Iron z balíčků .deb pro Ubuntu). Pro Jazzy použijte Ubuntu 24.04 a dva skripty
pro Jazzy.

**Ubuntu ve virtuálním počítači ve Windows.** Pokud WSL2 nefunguje, můžete tuto kapitolu projít
ve virtuálním počítači s Ubuntu 22.04. Nedoporučuji to: podle mých zkušeností virtuální počítač
ROS2 zpomaluje. Můžete také nahrát firmware z Windows (kapitola 3) a ve virtuálním počítači
spouštět jen ROS2.
