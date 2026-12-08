# 3. Nahrajte firmware a oživte robota

Video (v angličtině): [Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

Nahrajete do ESP32 firmware a jeho konfiguraci („data sketche“), připojíte robota k vaší WiFi
a spustíte na PC software ROS2. Nakonec budete z klávesnice ovládat kola a uvidíte živá data
z LiDARu.

Potřebujete sestaveného robota (kapitola 1) a software na PC z kapitoly 2. Počítejte zhruba
s 30 minutami.

## Nahrajte firmware

Tento postup používá Arduino IDE 2.x. Pro IDE 1.8.19 viz níže
[Pokud používáte Arduino IDE 1.8.19](#ide1-upload); liší se jen nabídky.

1. Otevřete sketch `kaiaai-esp32`. Pokud IDE nabídne aktualizace knihoven nebo desek, klikněte na **LATER**.

   ![Zavřete okna s aktualizacemi. Neaktualizujte.](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. Připojte ESP32 přes USB k PC, s **vypnutým** vypínačem na desce.

   ![Zapojte kabel USB do ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Ve výběru desky zvolte **DOIT ESP32 DEVKIT V1** a svůj port COM (ve videu `COM3`).

   ![Vyberte desku a port COM.](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. Klikněte na **Upload** (šipka doprava). První kompilace chvíli trvá.
5. Když výstup ukáže `Connecting....`, stiskněte a 3 až 5 sekund držte **BOOT**, aby ESP32
   přešlo do režimu stahování.

   <div class="pair" markdown="1">
   ![Nahrávání se začíná připojovat…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…teď držte BOOT 3–5 sekund.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "Od natočení videa"
    Některé desky ESP32 stisk BOOT nepotřebují; pokud nahrávání bez něj projde, je to v pořádku.
    Pokud selže s `Failed to connect to ESP32: No serial data received`, zkuste to znovu a stiskněte
    BOOT, jakmile se objeví `Connecting...`.

6. Ověřte, že nahrávání proběhlo: výstup končí `Hash of data verified.`
   a `Hard resetting via RTS pin...`.

   ![Firmware je úspěšně nahraný.](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. Otevřete **Tools → Serial Monitor** (sériový monitor) s rychlostí **115200 baud** a stiskněte
   na ESP32 tlačítko **EN** (reset).

   ![Stiskněte tlačítko reset (EN) na ESP32.](frames/press_esp32_reset.jpg)

8. ESP32 nastartuje a podle očekávání si řekne o data sketche:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![ESP32 žádá o data sketche.](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## Nahrajte data sketche

Data sketche jsou konfigurační soubor robota, `config.yaml`, a webová stránka pro nastavení WiFi.
Leží v samostatné oblasti flash paměti (SPIFFS), proto se nahrávají zvlášť.

1. **Zavřete Serial Monitor**; drží port COM a nahrávání by selhalo.
2. Otevřete **Sketch → Show Sketch Folder** a přejděte do složky `data`. Obsahuje `config.yaml`,
   který firmware načítá po zapnutí, konfigurační soubory pro jiný hardware, `favicon.png`
   a `index.html`.

   ![Složka data.](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. Smažte všechny soubory `.yaml` **kromě** `config_mini_bdc_30p.yaml`, konfigurace pro
   BLD-120MM-PACK s deskou BDC-30P. Soubory `favicon.png` a `index.html` ponechte.
4. Přejmenujte `config_mini_bdc_30p.yaml` na `config.yaml`. Nastavuje piny ESP32, motory a model LiDARu.

   <div class="pair" markdown="1">
   ![Ponechte jen konfiguraci pro BDC-30P…](yt:tKfVU1n5TjA@1:44)
   ![…a přejmenujte ji na config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. Klikněte do okna s kódem, stiskněte **Ctrl+Shift+P**, napište `Upload` a klikněte na
   **Upload SPIFFS to Pico/ESP8266/ESP32**. Při `Connecting....` držte **BOOT** 3 až 5 sekund.

   ![Vyberte Upload SPIFFS to Pico/ESP8266/ESP32.](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   Ověřte, že nahrávání proběhlo: IDE ukáže **SPIFFS upload completed!**

   ![Data sketche jsou nahraná.](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. Pokud nahrávání hned selže s `ERROR: No port specified, check IDE menus.`, restartujte IDE
   a zkuste to znovu. Stává se to často.

   ![Častá chyba při nahrávání SPIFFS.](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "Pokud nahrávání dat sketche stále selhává"
    - `Could not open COM3, the port doesn't exist`: zavřete Serial Monitor, zkontrolujte kabel USB
      a zkuste to znovu.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: název některého souboru v `data`
      je delší než 30 znaků.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: v IDE je vybraná špatná deska.

    Více v příloze B.

7. Zavřete kartu s výstupem SPIFFS Upload, znovu otevřete Serial Monitor a stiskněte **EN**. ESP32
   načte `config.yaml` a přejde do režimu konfigurace WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![Konfigurace je načtená; připraveno k nastavení WiFi.](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## Pokud používáte Arduino IDE 1.8.19 {: #ide1-upload }

Pokud používáte IDE 2.x, tuto část přeskočte. S IDE 1.8.19 postupujte podle těchto kroků místo dvou
předchozích částí.

### Nahrajte firmware

1. Otevřete sketch `kaiaai-esp32`. Pokud IDE nabídne aktualizace knihoven nebo desek, odmítněte je.
2. Připojte ESP32 přes USB k PC, s **vypnutým** vypínačem na desce.

   ![Zapojte kabel USB do ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Vyberte **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Zvolte ESP32 Dev Module.](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. V **Tools → Port** vyberte svůj port COM.
5. Klikněte na **Upload** (šipka doprava). První kompilace chvíli trvá.
6. Když výstup ukáže `Connecting....`, stiskněte a 3 až 5 sekund držte **BOOT**.

   ![Teď držte BOOT 3–5 sekund.](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "Od natočení videa"
    Některé desky ESP32 stisk BOOT nepotřebují; pokud nahrávání bez něj projde, je to v pořádku.
    Pokud selže s `Failed to connect to ESP32: No serial data received`, zkuste to znovu a stiskněte
    BOOT, jakmile se objeví `Connecting...`.

7. Počkejte, až nahrávání skončí, a ověřte, že proběhlo: výstup končí
   `Hash of data verified.` a `Hard resetting via RTS pin...`.

   ![Nahrávání firmwaru v IDE 1.8.19.](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. Otevřete **Tools → Serial Monitor** (sériový monitor) a nastavte rychlost na **115200** baud.
9. Stiskněte na ESP32 tlačítko **EN** (reset).

   ![Stiskněte tlačítko reset (EN) na ESP32.](frames/press_esp32_reset.jpg)

10. Ověřte, že ESP32 nastartuje nový firmware a žádá o data sketche:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![ESP32 startuje nový firmware.](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### Nahrajte data sketche

1. **Zavřete Serial Monitor.** Dokud je otevřený, drží port COM a nahrávání dat sketche
   selže.
2. Otevřete **Sketch → Show Sketch Folder** a přejděte do složky `data`.
3. Smažte všechny soubory `.yaml` **kromě** `config_mini_bdc_30p.yaml`. Soubory `favicon.png`
   a `index.html` ponechte.
4. Přejmenujte `config_mini_bdc_30p.yaml` na `config.yaml`.

   ![Přejmenujte ho na config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. Spusťte **Tools → ESP32 Sketch Data Upload**.

   ![Tools → ESP32 Sketch Data Upload.](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. Když výstup ukáže `Connecting....`, stiskněte a 3 až 5 sekund držte **BOOT**.

   <div class="pair" markdown="1">
   ![Výstup ukazuje Connecting….](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…teď držte BOOT 3–5 sekund.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. Ověřte, že nahrávání proběhlo: stavový řádek ukazuje **SPIFFS Image Uploaded** a výstup končí
   `Hash of data verified.` a `Hard resetting via RTS pin...`.

   ![Data sketche jsou úspěšně nahraná.](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "Pokud nahrávání dat sketche selže"
    - `Could not open COM3, the port doesn't exist`: zavřete Serial Monitor, zkontrolujte kabel USB
      a zkuste to znovu.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: název některého souboru v `data`
      je delší než 30 znaků.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: v IDE je vybraná špatná deska.

    Více v příloze B.

8. Znovu otevřete **Tools → Serial Monitor**.
9. Stiskněte na ESP32 tlačítko **EN** (reset).
10. Ověřte, že ESP32 načte `config.yaml` a přejde do režimu konfigurace WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![ESP32 nastartuje a načte config.yaml.](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## Nastavte WiFi robota

V konfiguračním režimu (režim AP) vytvoří ESP32 vlastní hotspot `KAIA.AI`. Připojte se k němu a na
webové stránce zadejte robotovi název a heslo své WiFi a IP adresu svého PC, na kterém běží software
ROS2.

1. V režimu AP modrá LED aktivity na ESP32 **svítí trvale**.

   ![LED aktivity svítí trvale: režim AP.](yt:tKfVU1n5TjA@4:04)

   | LED aktivity | Co robot dělá |
   |---|---|
   | Svítí trvale | Režim AP, čeká na nastavení WiFi |
   | Bliká pomalu, jednou za sekundu | Připojuje se k vaší WiFi |
   | Bliká velmi pomalu, jednou za 20 sekund | Je připojený k WiFi, připojuje se k PC s ROS2 |
   | Bliká rychle | Je připojený k PC s ROS2 |

2. Na PC v PowerShellu nebo v `cmd.exe` spusťte:

    ```
    ipconfig
    ```

3. Poznamenejte si **IPv4 Address** v části **Wireless LAN adapter Wi-Fi** (ve videu `192.168.1.113`),
   ne u adaptéru VMware ani jiného virtuálního adaptéru.

   ![Poznamenejte si IPv4 Address adaptéru Wi-Fi.](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. Připojte PC k otevřené síti **KAIA.AI**.

   ![Připojte se ke KAIA.AI.](yt:tKfVU1n5TjA@4:34)

5. Otevřete v prohlížeči `http://192.168.4.1`, kde najdete **Kaia.ai Robot Configurator**.

   ![Kaia.ai Robot Configurator.](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. Zadejte název své WiFi do pole **SSID 2.4GHz** a její heslo do pole **WiFi Password**.
7. Zadejte IPv4 adresu svého PC z kroku 3 do pole **Local PC IPv4** a klikněte na **Connect**.

   ![Vyplňte WiFi a IP adresu PC, pak klikněte na Connect.](yt:tKfVU1n5TjA@5:06)

!!! warning "Jen WiFi 2.4 GHz"
    ESP32 neumí pracovat v pásmu 5 GHz. Pokud má váš router oddělené názvy sítí, zadejte tu pro
    2.4 GHz (ve videu `NETGEAR48`, ne `NETGEAR48_5G`).

8. Stránka ukáže **Connecting to WiFi...** s uloženým nastavením (`dest_port 8888` je port, přes který
   se robot spojuje s vaším PC). Robot nastavení uloží do `/network.yaml`, restartuje se a připojí
   se k vaší WiFi:

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![Robot se restartoval a připojil se k vaší WiFi.](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. Než budete pokračovat, zkontrolujte, že se PC znovu připojilo k vaší WiFi.

!!! note "Pokud se IP adresa vašeho PC změní"
    Například po restartu routeru se robot připojí k WiFi, ale PC nenajde. Resetujte nastavení WiFi
    robota (na konci této kapitoly) a zadejte novou adresu.

## Spusťte software robota na PC

1. Zkontrolujte, že Docker Desktop běží.

   ![Docker Desktop musí běžet.](yt:tKfVU1n5TjA@5:30)

2. Zkontrolujte, že běží X server; zobrazuje okna softwaru robota (RViz) na vaší ploše. Ve videu
   je to VcXsrv spuštěný přes XLaunch: nastavte **Display number** na `0` a pak klikejte na
   **Next** až k **Finish**.

   ![V XLaunch nastavte Display number na 0.](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. Otevřete Windows PowerShell a spusťte kontejner se softwarem robota:

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![Spusťte kontejner kaiaai/kaiaai:iron.](yt:tKfVU1n5TjA@5:54)

   Výzva se změní na něco jako `root@6028bbee19de:/ros_ws#`: linuxový shell uvnitř kontejneru.
   Robot komunikuje s PC přes port 8888/udp, proto `dest_port 8888`.

!!! tip "Pokud docker run selže"
    - `error during connect: ... dockerDesktopLinuxEngine ...`: spusťte Docker Desktop.
    - `Conflict. The container name "/makerspet" is already in use`: kontejner z minulé relace
      stále běží. Spusťte `docker container stop makerspet` a zkuste to znovu. Příště každý shell
      ukončete příkazem `exit`, místo abyste zavřeli okno.
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`: restartujte PC.

## Oživte robota a otestujte motory

1. Otevřete Serial Monitor v Arduinu, abyste viděli zprávy robota.
2. Postavte robota na podstavec, například malou krabičku, aby se kola volně točila.

   ![Kola ve vzduchu.](yt:tKfVU1n5TjA@6:10)

3. **Zapněte** vypínač a stiskněte **EN**. Robot se připojí k vaší WiFi a pokusí se spojit s vaším
   PC (`Connecting to Micro-ROS agent 192.168.1.113 ...`). Pokud se k WiFi nepřipojí, stiskněte
   **EN** znovu.
4. V shellu kontejneru spusťte:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Spusťte launch soubor fyzického robota.](yt:tKfVU1n5TjA@6:26)

5. Robot se připojí a Serial Monitor pravidelně vypisuje stav:

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![Robot hlásí svůj stav v Serial Monitoru.](frames/telem_robot_status.jpg)

6. LED aktivity teď bliká rychle.

!!! tip "Čtěte stavový řádek"
    `Telem` ukazuje rychlost LiDARu, rychlosti kol, napětí baterie a sílu signálu WiFi (RSSI).
    **LiDAR RPM nesmí být nula.** Pokud zůstává `0.00`, zkontrolujte vodiče LiDARu a to, zda
    `config.yaml` odpovídá vašemu LiDARu (ve výchozím stavu LD14P).

!!! update "Od natočení videa: antivirus"
    Antivirový software může blokovat spojení robota s vaším PC. Můj Avast začal tyto porty
    blokovat v prosinci 2025. Pokud se robot připojí k WiFi, ale nikdy se nespojí s PC, zkuste
    antivirus vypnout.

!!! tip "Připojeno k WiFi, ale ne k PC?"
    Pokud se `Connecting to Micro-ROS agent ...` opakuje bez `success`:

    - Zkontrolujte, že v kontejneru běží `physical.launch.py`.
    - Zkontrolujte, že robot a PC jsou ve stejné síti a že síť nebrání zařízením v komunikaci mezi
      sebou („izolace klientů“), jak to často dělají sítě v kavárnách, restauracích a na univerzitách.
    - Zkontrolujte, že se IP adresa vašeho PC nezměnila.
    - Ujistěte se, že PC přijímá příchozí místní spojení a že je neblokuje antivirus (viz rámeček
      výše).

    Více v příloze B.

7. Ve Windows Terminal stiskněte **Alt+Shift+-**, čímž okno vodorovně rozdělíte a získáte druhý
   panel PowerShellu.
8. Klikněte do něj a otevřete další shell v běžícím kontejneru:

    ```
    docker exec -it makerspet bash
    ```

9. Spusťte aplikaci pro dálkové ovládání:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![Druhý shell v kontejneru spouští teleop_keyboard.](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "Pro pokročilé: historie příkazů"
    V shellu kontejneru procházejte šipkami **nahoru** a **dolů** běžné příkazy pro robota. Byly
    předem vloženy do historie bashe při sestavení obrazu Dockeru.

10. S vybraným panelem dálkového ovládání ovládejte kola:
    - Opakovaně tiskněte **w**, až kola zrychlí dopředu na maximum. Sledujte, jak v Serial Monitoru
      rostou otáčky kol.
    - Několikrát stiskněte **x**, abyste zpomalili a couvli.
    - Stiskněte **mezerník** pro zastavení, pak **d** pro otáčení doprava.
    - Stiskněte **mezerník** pro zastavení, pak **a** pro otáčení doleva.
    - Stiskněte **mezerník** pro zastavení.

    ![Kola při maximální rychlosti.](yt:tKfVU1n5TjA@7:12)

Pokud se obě kola točí správným směrem, motory fungují. Pokud se kolo netočí, točí se opačně nebo
jede jen plnou rychlostí, viz přílohu B.

## Zkontrolujte LiDAR

1. Vypněte napájení a odpojte kabel USB.
2. Připevněte LiDAR zpět na sloupky LiDARu **šrouby M3 s půlkulatou hlavou**.

   ![Připevněte LiDAR zpět.](yt:tKfVU1n5TjA@7:48)

3. Klikněte do panelu PowerShellu a stisknutím **Alt+Shift+-** ho rozdělte. Pokud se panel otevře na
   špatném místě, napište do něj `exit` a zkuste to znovu.
4. Otevřete další shell v kontejneru a spusťte vizualizaci LiDARu:

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Třetí shell otevírá RViz.](yt:tKfVU1n5TjA@8:14)

   Otevře se prázdné okno RViz.

5. Zapněte robota. Bílé tečky v RViz jsou to, co LiDAR vidí; červená šipka ukazuje, kam je robot
   natočený.

   ![Živý sken z LiDARu v RViz.](yt:tKfVU1n5TjA@8:41)

!!! warning "RViz se neotevře?"
    `could not connect to display host.docker.internal:0.0` znamená, že neběží X server.
    Spusťte ho (display number 0) a příkaz spusťte znovu.

!!! note
    Občasné řádky `message(s) lost` a `RESULT_CRC_ERROR` jsou přes WiFi normální. Aby byly vzácné,
    zajistěte robotovi silný signál WiFi a nezatěžujte síť, dokud robot běží: například na jiném PC
    nebo telefonu ve stejné WiFi nestreamujte video.

## Ukončete vše

1. Vypněte robota.
2. V každém shellu stiskněte **Ctrl+C**.
3. V každém shellu napište `exit`. Ukončením shellu `docker run` se kontejner zastaví a díky `--rm`
   se odstraní, takže jeho název bude příště volný.

Dále zmapujete své okolí a necháte robota samostatně jezdit kolem překážek.

## Resetujte nastavení WiFi robota

Chcete-li změnit síť WiFi nebo IP adresu svého PC:

1. Zapněte napájení ESP32 (přes USB nebo z baterie).
2. Stiskněte **EN** a do 1 sekundy stiskněte a držte **BOOT**. LED bliká velmi rychle.
3. Držte, dokud LED nezačne svítit trvale.
4. Pusťte **BOOT**. ESP32 se restartuje do režimu AP; nastavte WiFi znovu podle postupu výše.

<div class="pair" markdown="1">
![Stiskněte EN, pak držte BOOT.](yt:tKfVU1n5TjA@9:16)
![Pusťte BOOT: režim konfigurace WiFi.](yt:tKfVU1n5TjA@9:24)
</div>

Úplná dokumentace a řešení problémů:
[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/) a příloha B.
