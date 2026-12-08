# 3. De firmware uploaden en de robot in gebruik nemen

Video (in het Engels): [Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

Je uploadt de firmware en de configuratie ervan ("sketchdata") naar de ESP32, verbindt de robot met
je wifi en start de ROS2-software op je pc. Aan het eind laat je de wielen draaien vanaf je
toetsenbord en zie je live LiDAR-data.

Je hebt de in elkaar gezette robot (hoofdstuk 1) en de pc-software uit hoofdstuk 2 nodig. Reken op
ongeveer 30 minuten.

## De firmware uploaden

Deze stappen gebruiken Arduino IDE 2.x. Gebruik je IDE 1.8.19, zie dan
[Als je Arduino IDE 1.8.19 gebruikt](#ide1-upload) hieronder; alleen de menu's verschillen.

1. Open de sketch `kaiaai-esp32`. Biedt de IDE updates van bibliotheken of boards aan, klik dan op **LATER**.

   ![Sluit de update-pop-ups. Niet updaten.](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. Verbind de ESP32 via USB met je pc, met de aan/uit-schakelaar van het board **uit**.

   ![Steek de USB-kabel in de ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Kies in de boardkiezer **DOIT ESP32 DEVKIT V1** en je COM-poort (`COM3` in de video).

   ![Selecteer het board en de COM-poort.](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. Klik op **Upload** (de pijl naar rechts). De eerste keer compileren duurt even.
5. Zodra de uitvoer `Connecting....` toont, houd je **BOOT** 3 tot 5 seconden ingedrukt om de
   ESP32 in downloadmodus te zetten.

   <div class="pair" markdown="1">
   ![De upload begint te verbinden…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…druk nu 3–5 seconden op BOOT.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "Sinds de video-opname"
    Bij sommige ESP32-boards hoef je niet op BOOT te drukken; lukt de upload zonder, dan is dat
    prima. Mislukt hij met `Failed to connect to ESP32: No serial data received`, probeer het dan
    opnieuw en druk op BOOT zodra `Connecting...` verschijnt.

6. Controleer dat de upload gelukt is: de uitvoer eindigt met `Hash of data verified.` en
   `Hard resetting via RTS pin...`.

   ![De firmware is geüpload.](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. Open **Tools → Serial Monitor** (seriële monitor) op **115200 baud** en druk op de **EN**-knop
   (reset) van de ESP32.

   ![Druk op de resetknop (EN) van de ESP32.](frames/press_esp32_reset.jpg)

8. De ESP32 start op en vraagt, zoals verwacht, om sketchdata:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![De ESP32 vraagt om sketchdata.](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## De sketchdata uploaden

De sketchdata is het configuratiebestand van de robot, `config.yaml`, plus de webpagina om de wifi
in te stellen. Ze staat in een apart deel van het flashgeheugen (SPIFFS) en wordt dus apart
geüpload.

1. **Sluit de Serial Monitor**; die houdt de COM-poort bezet en dan mislukt de upload.
2. Open **Sketch → Show Sketch Folder** en ga naar de map `data`. Die bevat `config.yaml`, dat de
   firmware bij het opstarten laadt, configuratiebestanden voor andere hardware, `favicon.png` en
   `index.html`.

   ![De map data.](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. Verwijder elk `.yaml`-bestand **behalve** `config_mini_bdc_30p.yaml`, de configuratie voor de
   BLD-120MM-PACK met het board BDC-30P. Laat `favicon.png` en `index.html` staan.
4. Hernoem `config_mini_bdc_30p.yaml` naar `config.yaml`. Het legt de pinnen van de ESP32, de motoren en het LiDAR-model vast.

   <div class="pair" markdown="1">
   ![Houd alleen de configuratie van de BDC-30P over…](yt:tKfVU1n5TjA@1:44)
   ![…en hernoem die naar config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. Klik in het codevenster, druk op **Ctrl+Shift+P**, typ `Upload` en klik op
   **Upload SPIFFS to Pico/ESP8266/ESP32**. Houd bij `Connecting....` **BOOT** 3 tot 5 seconden ingedrukt.

   ![Kies Upload SPIFFS to Pico/ESP8266/ESP32.](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   Controleer dat de upload gelukt is: de IDE toont **SPIFFS upload completed!**

   ![De sketchdata is geüpload.](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. Mislukt het meteen met `ERROR: No port specified, check IDE menus.`, start de IDE dan opnieuw
   en probeer het nog eens. Dit gebeurt vaak.

   ![Een veelvoorkomende fout bij de SPIFFS-upload.](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "Als het uploaden van de sketchdata nog steeds mislukt"
    - `Could not open COM3, the port doesn't exist`: sluit de Serial Monitor, controleer de
      USB-kabel en probeer het opnieuw.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: een bestandsnaam in `data` is
      langer dan 30 tekens.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: verkeerd board geselecteerd in de IDE.

    Zie bijlage B voor meer.

7. Sluit het uitvoertabblad SPIFFS Upload, open de Serial Monitor opnieuw en druk op **EN**. De
   ESP32 laadt `config.yaml` en gaat naar de wifi-configuratiemodus:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![Configuratie geladen; klaar voor de wifi-configuratie.](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## Als je Arduino IDE 1.8.19 gebruikt {: #ide1-upload }

Sla deze paragraaf over als je IDE 2.x gebruikt. Volg met IDE 1.8.19 deze stappen in plaats van de
twee paragrafen hierboven.

### De firmware uploaden

1. Open de sketch `kaiaai-esp32`. Biedt de IDE updates van bibliotheken of boards aan, weiger die dan.
2. Verbind de ESP32 via USB met je pc, met de aan/uit-schakelaar van het board **uit**.

   ![Steek de USB-kabel in de ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Selecteer **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Kies ESP32 Dev Module.](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. Selecteer je COM-poort onder **Tools → Port**.
5. Klik op **Upload** (de pijl naar rechts). De eerste keer compileren duurt even.
6. Zodra de uitvoer `Connecting....` toont, houd je **BOOT** 3 tot 5 seconden ingedrukt.

   ![Druk nu 3–5 seconden op BOOT.](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "Sinds de video-opname"
    Bij sommige ESP32-boards hoef je niet op BOOT te drukken; lukt de upload zonder, dan is dat
    prima. Mislukt hij met `Failed to connect to ESP32: No serial data received`, probeer het dan
    opnieuw en druk op BOOT zodra `Connecting...` verschijnt.

7. Wacht tot de upload klaar is en controleer dat hij gelukt is: de uitvoer eindigt met
   `Hash of data verified.` en `Hard resetting via RTS pin...`.

   ![De firmware uploaden in IDE 1.8.19.](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. Open **Tools → Serial Monitor** (seriële monitor) en zet de baudrate op **115200**.
9. Druk op de **EN**-knop (reset) van de ESP32.

   ![Druk op de resetknop (EN) van de ESP32.](frames/press_esp32_reset.jpg)

10. Controleer dat de ESP32 de nieuwe firmware opstart en om sketchdata vraagt:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![De ESP32 start de nieuwe firmware op.](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### De sketchdata uploaden

1. **Sluit de Serial Monitor.** Zolang die open is, houdt hij de COM-poort bezet en mislukt het
   uploaden van de sketchdata.
2. Open **Sketch → Show Sketch Folder** en ga naar de map `data`.
3. Verwijder elk `.yaml`-bestand **behalve** `config_mini_bdc_30p.yaml`. Laat `favicon.png` en
   `index.html` staan.
4. Hernoem `config_mini_bdc_30p.yaml` naar `config.yaml`.

   ![Hernoem het naar config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. Kies **Tools → ESP32 Sketch Data Upload**.

   ![Tools → ESP32 Sketch Data Upload.](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. Zodra de uitvoer `Connecting....` toont, houd je **BOOT** 3 tot 5 seconden ingedrukt.

   <div class="pair" markdown="1">
   ![De uitvoer toont Connecting….](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…druk nu 3–5 seconden op BOOT.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. Controleer dat de upload gelukt is: de statusbalk toont **SPIFFS Image Uploaded** en de uitvoer
   eindigt met `Hash of data verified.` en `Hard resetting via RTS pin...`.

   ![De sketchdata is geüpload.](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "Als het uploaden van de sketchdata mislukt"
    - `Could not open COM3, the port doesn't exist`: sluit de Serial Monitor, controleer de
      USB-kabel en probeer het opnieuw.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: een bestandsnaam in `data` is
      langer dan 30 tekens.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: verkeerd board geselecteerd in de IDE.

    Zie bijlage B voor meer.

8. Open **Tools → Serial Monitor** opnieuw.
9. Druk op de **EN**-knop (reset) van de ESP32.
10. Controleer dat de ESP32 `config.yaml` laadt en naar de wifi-configuratiemodus gaat:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![De ESP32 start op en laadt config.yaml.](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## De wifi van de robot instellen

In de configuratiemodus (AP-modus) maakt de ESP32 zijn eigen hotspot, `KAIA.AI`. Maak er verbinding
mee en geef via een webpagina de robot de naam en het wachtwoord van je wifinetwerk en het IP-adres
van je pc, waarop de ROS2-software draait.

1. De blauwe activiteits-LED van de ESP32 **brandt continu** in AP-modus.

   ![Activiteits-LED brandt continu: AP-modus.](yt:tKfVU1n5TjA@4:04)

   | Activiteits-LED | Wat de robot doet |
   |---|---|
   | Brandt continu | AP-modus, wacht op de wifi-configuratie |
   | Knippert langzaam, eens per seconde | Maakt verbinding met je wifi |
   | Knippert heel langzaam, eens per 20 seconden | Verbonden met de wifi, maakt verbinding met de ROS2-pc |
   | Knippert snel | Verbonden met de ROS2-pc |

2. Voer op je pc, in PowerShell of `cmd.exe`, uit:

    ```
    ipconfig
    ```

3. Noteer het **IPv4 Address** onder **Wireless LAN adapter Wi-Fi** (`192.168.1.113` in de video),
   niet dat van een VMware- of andere virtuele adapter.

   ![Noteer het IPv4 Address van de Wi-Fi-adapter.](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. Verbind je pc met het open netwerk **KAIA.AI**.

   ![Maak verbinding met KAIA.AI.](yt:tKfVU1n5TjA@4:34)

5. Ga naar `http://192.168.4.1` om de **Kaia.ai Robot Configurator** te openen.

   ![De Kaia.ai Robot Configurator.](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. Vul de naam van je wifinetwerk in bij **SSID 2.4GHz** en het wachtwoord bij **WiFi Password**.
7. Vul het IPv4-adres van je pc uit stap 3 in bij **Local PC IPv4** en klik op **Connect**.

   ![Vul wifi en het IP-adres van de pc in en klik op Connect.](yt:tKfVU1n5TjA@5:06)

!!! warning "Alleen wifi op 2.4 GHz"
    De ESP32 kan geen 5 GHz gebruiken. Heeft je router aparte netwerknamen, vul dan die voor 2.4 GHz
    in (`NETGEAR48`, niet `NETGEAR48_5G`, in de video).

8. De pagina toont **Connecting to WiFi...** met de opgeslagen instellingen (`dest_port 8888` is de
   poort waarmee de robot je pc bereikt). De robot slaat ze op in `/network.yaml`, start opnieuw op
   en maakt verbinding met je wifi:

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![De robot is opnieuw opgestart en verbonden met je wifi.](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. Zorg dat je pc weer met je wifi verbonden is voordat je verdergaat.

!!! note "Als het IP-adres van je pc verandert"
    Bijvoorbeeld na een herstart van de router: de robot maakt dan verbinding met de wifi, maar
    vindt de pc niet. Zet de wifi-instellingen van de robot terug (aan het eind van dit hoofdstuk) en
    vul het nieuwe adres in.

## De robotsoftware op je pc starten

1. Zorg dat Docker Desktop draait.

   ![Docker Desktop moet draaien.](yt:tKfVU1n5TjA@5:30)

2. Zorg dat je X-server draait; die toont de vensters van de robotsoftware (RViz) op je
   bureaublad. In de video is dat VcXsrv, gestart met XLaunch: zet **Display number** op `0` en
   klik dan via **Next** door tot **Finish**.

   ![Zet in XLaunch Display number op 0.](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. Open Windows PowerShell en start de container met de robotsoftware:

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![Start de container kaiaai/kaiaai:iron.](yt:tKfVU1n5TjA@5:54)

   De prompt verandert in iets als `root@6028bbee19de:/ros_ws#`: een Linux-shell in de
   container. De robot praat met de pc via poort 8888/udp, vandaar `dest_port 8888`.

!!! tip "Als docker run mislukt"
    - `error during connect: ... dockerDesktopLinuxEngine ...`: start Docker Desktop.
    - `Conflict. The container name "/makerspet" is already in use`: de container van je vorige
      sessie draait nog. Voer `docker container stop makerspet` uit en probeer het opnieuw. Verlaat
      de volgende keer elke shell met `exit` in plaats van het venster te sluiten.
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`: start je pc opnieuw op.

## De robot in gebruik nemen en de motoren testen

1. Open de Serial Monitor van Arduino om de berichten van de robot te volgen.
2. Zet de robot op een verhoging, zoals een doosje, zodat de wielen vrij kunnen draaien.

   ![Wielen in de lucht.](yt:tKfVU1n5TjA@6:10)

3. Zet de aan/uit-schakelaar **aan** en druk op **EN**. De robot maakt verbinding met je wifi en
   probeert je pc te bereiken (`Connecting to Micro-ROS agent 192.168.1.113 ...`). Mislukt de
   wifiverbinding, druk dan nog eens op **EN**.
4. Voer in de shell van de container uit:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Start het launchbestand voor de fysieke robot.](yt:tKfVU1n5TjA@6:26)

5. De robot maakt verbinding en de Serial Monitor toont regelmatig de status:

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![De robot meldt zijn status in de Serial Monitor.](frames/telem_robot_status.jpg)

6. De activiteits-LED knippert nu snel.

!!! tip "Lees de statusregel"
    `Telem` toont de snelheid van de LiDAR, de wielsnelheden, de batterijspanning en het
    wifisignaal (RSSI). **LiDAR RPM mag niet nul zijn.** Blijft het `0.00`, controleer dan de
    LiDAR-draden en of `config.yaml` bij je LiDAR past (standaard de LD14P).

!!! update "Sinds de video-opname: antivirus"
    Antivirussoftware kan de verbinding van de robot met je pc blokkeren. Mijn Avast begon in
    december 2025 deze poorten te blokkeren. Maakt de robot wel verbinding met de wifi maar nooit
    met de pc, probeer dan je antivirus uit te schakelen.

!!! tip "Verbonden met de wifi, maar niet met de pc?"
    Als `Connecting to Micro-ROS agent ...` zich herhaalt zonder `success`:

    - Controleer dat `physical.launch.py` in de container draait.
    - Controleer dat de robot en de pc op hetzelfde netwerk zitten en dat dat netwerk apparaten niet
      verhindert met elkaar te praten (clientisolatie, "client isolation"), zoals netwerken van
      cafés, restaurants en universiteiten vaak doen.
    - Controleer dat het IP-adres van je pc niet veranderd is.
    - Zorg dat je pc inkomende lokale verbindingen accepteert en dat je antivirus ze niet blokkeert
      (zie het kader hierboven).

    Zie bijlage B voor meer.

7. Druk in Windows Terminal op **Alt+Shift+-** om het venster horizontaal te splitsen in een tweede
   PowerShell-deelvenster.
8. Klik erin en open nog een shell in de draaiende container:

    ```
    docker exec -it makerspet bash
    ```

9. Start de app om op afstand te besturen:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![Een tweede shell in de container draait teleop_keyboard.](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "Gevorderd: commandogeschiedenis"
    Druk in een containershell op de pijltoetsen **omhoog** en **omlaag** om door veelgebruikte
    robotcommando's te bladeren. Die zijn bij het bouwen van de Docker-image in de bash-geschiedenis
    gezet.

10. Laat de wielen draaien terwijl het teleop-deelvenster geselecteerd is:
    - Druk herhaaldelijk op **w** om vooruit op te trekken tot de maximale snelheid. Zie het
      toerental van de wielen (wheels RPM) stijgen in de Serial Monitor.
    - Druk een paar keer op **x** om af te remmen en achteruit te rijden.
    - Druk op **spatie** om te stoppen en dan op **d** om naar rechts te draaien.
    - Druk op **spatie** om te stoppen en dan op **a** om naar links te draaien.
    - Druk op **spatie** om te stoppen.

    ![De wielen op maximale snelheid.](yt:tKfVU1n5TjA@7:12)

Draaien beide wielen de goede kant op, dan werken de motoren. Draait een wiel niet, de verkeerde
kant op of alleen op volle snelheid, zie dan bijlage B.

## De LiDAR controleren

1. Zet de robot uit en trek de USB-kabel eruit.
2. Zet de LiDAR weer vast op de afstandsbussen van de LiDAR met **M3-bolkopschroeven met binnenzeskant**.

   ![Zet de LiDAR weer vast.](yt:tKfVU1n5TjA@7:48)

3. Klik in een PowerShell-deelvenster en druk op **Alt+Shift+-** om het te splitsen. Opent een
   deelvenster op de verkeerde plek, typ er dan `exit` in en probeer het opnieuw.
4. Open nog een containershell en start de LiDAR-visualisatie:

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Een derde shell opent RViz.](yt:tKfVU1n5TjA@8:14)

   Er opent een leeg RViz-venster.

5. Zet de robot aan. De witte stippen in RViz zijn wat de LiDAR ziet; de rode pijl laat zien welke
   kant de robot op kijkt.

   ![Live LiDAR-scan in RViz.](yt:tKfVU1n5TjA@8:41)

!!! warning "Opent RViz niet?"
    `could not connect to display host.docker.internal:0.0` betekent dat je X-server niet draait.
    Start hem (display number 0) en voer het commando opnieuw uit.

!!! note
    Af en toe een regel `message(s) lost` of `RESULT_CRC_ERROR` is normaal via wifi. Houd ze
    zeldzaam met een sterk wifisignaal voor de robot en een rustig netwerk zolang de robot draait:
    stream bijvoorbeeld geen video op een andere pc of telefoon op dezelfde wifi.

## Alles stoppen

1. Zet de robot uit.
2. Druk in elke shell op **Ctrl+C**.
3. Typ `exit` in elke shell. Als je de shell van `docker run` verlaat, stopt de container, en
   `--rm` verwijdert hem, zodat de naam de volgende keer vrij is.

Hierna breng je je huis in kaart en laat je de robot zelf om obstakels heen rijden.

## De wifi-instellingen van de robot terugzetten

Om het wifinetwerk of het IP-adres van je pc te wijzigen:

1. Geef de ESP32 stroom (via USB of de batterij).
2. Druk op **EN** en houd binnen 1 seconde **BOOT** ingedrukt. De LED knippert heel snel.
3. Blijf vasthouden tot de LED continu brandt.
4. Laat **BOOT** los. De ESP32 start opnieuw op in AP-modus; stel de wifi opnieuw in zoals hierboven.

<div class="pair" markdown="1">
![Druk op EN en houd dan BOOT ingedrukt.](yt:tKfVU1n5TjA@9:16)
![Laat BOOT los: wifi-configuratiemodus.](yt:tKfVU1n5TjA@9:24)
</div>

Volledige documentatie en probleemoplossing:
[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/) en bijlage B.
