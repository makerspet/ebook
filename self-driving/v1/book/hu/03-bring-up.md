# 3. Töltsd fel a firmware-t, és helyezd üzembe a robotot

Videó (angolul): [Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

Feltöltöd az ESP32-re a firmware-t és a konfigurációját („a sketch adatai”), csatlakoztatod a
robotot a WiFi-hálózatodhoz, és elindítod a ROS2-szoftvert a PC-den. A fejezet végén a
billentyűzetről hajtod a kerekeket, és élőben látod a LiDAR adatait.

Szükséged lesz az összeszerelt robotra (1. fejezet) és a 2. fejezetben telepített PC-s
szoftverekre. Számolj körülbelül 30 perccel.

## Töltsd fel a firmware-t

Ezek a lépések az Arduino IDE 2.x-et használják. Az IDE 1.8.19-hez lásd lejjebb a
[Ha az Arduino IDE 1.8.19-et használod](#ide1-upload) részt; csak a menük különböznek.

1. Nyisd meg a `kaiaai-esp32` sketchet. Ha az IDE könyvtár- vagy panelfrissítést ajánl, kattints a **LATER** gombra.

   ![Zárd be a frissítési ablakokat. Ne frissíts.](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. Csatlakoztasd az ESP32-t USB-n a PC-hez úgy, hogy a panel főkapcsolója **ki** legyen kapcsolva.

   ![Dugd az USB-kábelt az ESP32-be.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. A panelválasztóban válaszd a **DOIT ESP32 DEVKIT V1** panelt és a COM-portodat (a videóban `COM3`).

   ![Válaszd ki a panelt és a COM-portot.](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. Kattints az **Upload** (jobbra mutató nyíl) gombra. Az első fordítás eltart egy darabig.
5. Amikor a kimenetben megjelenik a `Connecting....` sor, nyomd meg és tartsd lenyomva a **BOOT**
   gombot 3–5 másodpercig, hogy az ESP32 letöltési módba lépjen.

   <div class="pair" markdown="1">
   ![A feltöltés csatlakozni kezd…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…most nyomd a BOOT gombot 3–5 másodpercig.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "A videó felvétele óta"
    Egyes ESP32-paneleknél nem kell megnyomni a BOOT gombot; ha nélküle is sikerül a feltöltés,
    az rendben van. Ha `Failed to connect to ESP32: No serial data received` hibával leáll,
    próbáld újra, és nyomd meg a BOOT gombot, amint megjelenik a `Connecting...` sor.

6. Ellenőrizd, hogy sikerült-e a feltöltés: a kimenet a `Hash of data verified.` és a
   `Hard resetting via RTS pin...` sorral végződik.

   ![Sikeres firmware-feltöltés.](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. Nyisd meg a **Tools → Serial Monitor** (soros monitor) ablakot **115200 baud** sebességgel, és nyomd meg az ESP32 **EN** (reset) gombját.

   ![Nyomd meg az ESP32 reset (EN) gombját.](frames/press_esp32_reset.jpg)

8. Az ESP32 elindul, és – ahogy várható – kéri a sketch adatait:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![Az ESP32 kéri a sketch adatait.](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## Töltsd fel a sketch adatait

A sketch adatai a robot konfigurációs fájlja, a `config.yaml`, valamint a WiFi-beállító weboldal.
Ezek egy külön flash-területen (SPIFFS) vannak, ezért külön kell feltölteni őket.

1. **Zárd be a Serial Monitort**; lefoglalja a COM-portot, és a feltöltés nem sikerül.
2. Nyisd meg a **Sketch → Show Sketch Folder** menüt, és lépj be a `data` mappába. Ebben van a
   `config.yaml`, amelyet a firmware bekapcsoláskor betölt, más hardverek konfigurációs fájljai,
   a `favicon.png` és az `index.html`.

   ![A data mappa.](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. Törölj minden `.yaml` fájlt, **kivéve** a `config_mini_bdc_30p.yaml` fájlt, amely a BDC-30P panellel szerelt BLD-120MM-PACK
   konfigurációja. A `favicon.png` és az `index.html` maradjon.
4. Nevezd át a `config_mini_bdc_30p.yaml` fájlt `config.yaml`-ra. Ez állítja be az ESP32 lábait, a motorokat és a LiDAR típusát.

   <div class="pair" markdown="1">
   ![Csak a BDC-30P konfigurációját tartsd meg…](yt:tKfVU1n5TjA@1:44)
   ![…és nevezd át config.yaml-ra.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. Kattints a kódablakba, nyomd meg a **Ctrl+Shift+P** billentyűket, írd be: `Upload`, és kattints az
   **Upload SPIFFS to Pico/ESP8266/ESP32** parancsra. A `Connecting....` sornál tartsd lenyomva a **BOOT** gombot 3–5 másodpercig.

   ![Válaszd az Upload SPIFFS to Pico/ESP8266/ESP32 parancsot.](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   Ellenőrizd, hogy sikerült-e a feltöltés: az IDE a **SPIFFS upload completed!** üzenetet mutatja.

   ![A sketch adatainak feltöltése kész.](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. Ha azonnal `ERROR: No port specified, check IDE menus.` hibával leáll, indítsd újra az IDE-t, és
   próbáld újra. Ez gyakran előfordul.

   ![Gyakori hiba a SPIFFS-feltöltésnél.](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "Ha a sketch adatainak feltöltése továbbra sem sikerül"
    - `Could not open COM3, the port doesn't exist`: zárd be a Serial Monitort, ellenőrizd az
      USB-kábelt, és próbáld újra.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: a `data` mappában egy fájlnév
      30 karakternél hosszabb.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: rossz panel van kiválasztva az IDE-ben.

    Továbbiak a B függelékben.

7. Zárd be a SPIFFS Upload kimeneti fülét, nyisd meg újra a Serial Monitort, és nyomd meg az **EN**
   gombot. Az ESP32 betölti a `config.yaml` fájlt, és WiFi-konfigurációs módba lép:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![A konfiguráció betöltődött; jöhet a WiFi beállítása.](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## Ha az Arduino IDE 1.8.19-et használod {: #ide1-upload }

Ha az IDE 2.x-et használod, hagyd ki ezt a részt. Az IDE 1.8.19-cel a fenti két rész helyett
ezeket a lépéseket kövesd.

### Töltsd fel a firmware-t

1. Nyisd meg a `kaiaai-esp32` sketchet. Ha az IDE könyvtár- vagy panelfrissítést ajánl, utasítsd el.
2. Csatlakoztasd az ESP32-t USB-n a PC-hez úgy, hogy a panel főkapcsolója **ki** legyen kapcsolva.

   ![Dugd az USB-kábelt az ESP32-be.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Válaszd a **Tools → Board → ESP32 Arduino → ESP32 Dev Module** menüpontot.

   ![Válaszd az ESP32 Dev Module panelt.](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. A **Tools → Port** menüben válaszd ki a COM-portodat.
5. Kattints az **Upload** (jobbra mutató nyíl) gombra. Az első fordítás eltart egy darabig.
6. Amikor a kimenetben megjelenik a `Connecting....` sor, nyomd meg és tartsd lenyomva a **BOOT** gombot 3–5 másodpercig.

   ![Most nyomd a BOOT gombot 3–5 másodpercig.](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "A videó felvétele óta"
    Egyes ESP32-paneleknél nem kell megnyomni a BOOT gombot; ha nélküle is sikerül a feltöltés,
    az rendben van. Ha `Failed to connect to ESP32: No serial data received` hibával leáll,
    próbáld újra, és nyomd meg a BOOT gombot, amint megjelenik a `Connecting...` sor.

7. Várd meg, amíg a feltöltés befejeződik, és ellenőrizd, hogy sikerült-e: a kimenet a
   `Hash of data verified.` és a `Hard resetting via RTS pin...` sorral végződik.

   ![A firmware feltöltése az IDE 1.8.19-ben.](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. Nyisd meg a **Tools → Serial Monitor** ablakot, és állítsd a sebességet **115200** baudra.
9. Nyomd meg az ESP32 **EN** (reset) gombját.

   ![Nyomd meg az ESP32 reset (EN) gombját.](frames/press_esp32_reset.jpg)

10. Ellenőrizd, hogy az ESP32 az új firmware-rel indul, és kéri a sketch adatait:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![Az ESP32 az új firmware-rel indul.](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### Töltsd fel a sketch adatait

1. **Zárd be a Serial Monitort.** Amíg nyitva van, lefoglalja a COM-portot, és a sketch adatainak
   feltöltése nem sikerül.
2. Nyisd meg a **Sketch → Show Sketch Folder** menüt, és lépj be a `data` mappába.
3. Törölj minden `.yaml` fájlt, **kivéve** a `config_mini_bdc_30p.yaml` fájlt. A `favicon.png` és
   az `index.html` maradjon.
4. Nevezd át a `config_mini_bdc_30p.yaml` fájlt `config.yaml`-ra.

   ![Nevezd át config.yaml-ra.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. Futtasd a **Tools → ESP32 Sketch Data Upload** parancsot.

   ![Tools → ESP32 Sketch Data Upload.](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. Amikor a kimenetben megjelenik a `Connecting....` sor, nyomd meg és tartsd lenyomva a **BOOT** gombot 3–5 másodpercig.

   <div class="pair" markdown="1">
   ![A kimenetben megjelenik a Connecting… sor…](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…most nyomd a BOOT gombot 3–5 másodpercig.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. Ellenőrizd, hogy sikerült-e a feltöltés: az állapotsoron a **SPIFFS Image Uploaded** felirat
   látszik, a kimenet pedig a `Hash of data verified.` és a `Hard resetting via RTS pin...` sorral végződik.

   ![A sketch adatainak feltöltése sikerült.](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "Ha a sketch adatainak feltöltése nem sikerül"
    - `Could not open COM3, the port doesn't exist`: zárd be a Serial Monitort, ellenőrizd az
      USB-kábelt, és próbáld újra.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: a `data` mappában egy fájlnév
      30 karakternél hosszabb.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: rossz panel van kiválasztva az IDE-ben.

    Továbbiak a B függelékben.

8. Nyisd meg újra a **Tools → Serial Monitor** ablakot.
9. Nyomd meg az ESP32 **EN** (reset) gombját.
10. Ellenőrizd, hogy az ESP32 betölti a `config.yaml` fájlt, és WiFi-konfigurációs módba lép:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![Az ESP32 elindul, és betölti a config.yaml fájlt.](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## Állítsd be a robot WiFi-kapcsolatát

Konfigurációs (AP) módban az ESP32 saját hotspotot (hozzáférési pontot) hoz létre `KAIA.AI` néven.
Csatlakozz hozzá, és egy weboldalon add meg a robotnak a WiFi-hálózatod nevét és jelszavát,
valamint annak a PC-nek az IP-címét, amelyen a ROS2-szoftver fut.

1. AP módban az ESP32 kék aktivitásjelző LED-je **folyamatosan világít**.

   ![Az aktivitásjelző LED folyamatosan világít: AP mód.](yt:tKfVU1n5TjA@4:04)

   | Aktivitásjelző LED | Mit csinál a robot |
   |---|---|
   | Folyamatosan világít | AP mód, a WiFi beállítására vár |
   | Lassan villog, másodpercenként egyszer | Csatlakozik a WiFi-hálózatodhoz |
   | Nagyon lassan villog, 20 másodpercenként egyszer | Csatlakozott a WiFi-hez, a ROS2-t futtató PC-hez csatlakozik |
   | Gyorsan villog | Csatlakozott a ROS2-t futtató PC-hez |

2. A PC-den, PowerShellben vagy a `cmd.exe`-ben futtasd:

    ```
    ipconfig
    ```

3. Jegyezd fel a **Wireless LAN adapter Wi-Fi** alatti **IPv4 Address** értékét (a videóban
   `192.168.1.113`), ne egy VMware- vagy más virtuális adapterét.

   ![Jegyezd fel a Wi-Fi adapter IPv4 Address értékét.](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. Csatlakoztasd a PC-det a nyílt **KAIA.AI** hálózathoz.

   ![Csatlakozz a KAIA.AI hálózathoz.](yt:tKfVU1n5TjA@4:34)

5. Nyisd meg böngészőben a `http://192.168.4.1` címet; megjelenik a **Kaia.ai Robot Configurator**.

   ![A Kaia.ai Robot Configurator.](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. Írd be a WiFi-hálózatod nevét az **SSID 2.4GHz** mezőbe, a jelszavát pedig a **WiFi Password** mezőbe.
7. A 3. lépésben feljegyzett IPv4-címet írd a **Local PC IPv4** mezőbe, és kattints a **Connect** gombra.

   ![Töltsd ki a WiFi-adatokat és a PC IP-címét, majd kattints a Connect gombra.](yt:tKfVU1n5TjA@5:06)

!!! warning "Csak 2.4 GHz-es WiFi"
    Az ESP32 nem tudja használni az 5 GHz-es sávot. Ha a routered sávjainak külön hálózatnevük van,
    a 2.4 GHz-est add meg (a videóban a `NETGEAR48`-at, nem a `NETGEAR48_5G`-t).

8. Az oldalon a **Connecting to WiFi...** felirat és a mentett beállítások jelennek meg (a `dest_port 8888` az a port, amelyen a
   robot eléri a PC-det). A robot elmenti őket a `/network.yaml` fájlba, újraindul, és csatlakozik a
   WiFi-hálózatodhoz:

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![A robot újraindult, és csatlakozott a WiFi-hálózatodhoz.](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. Mielőtt továbblépsz, ellenőrizd, hogy a PC-d visszacsatlakozott-e a WiFi-hálózatodhoz.

!!! note "Ha megváltozik a PC-d IP-címe"
    Például egy router-újraindítás után a robot csatlakozik a WiFi-hez, de nem találja a PC-t.
    Állítsd vissza a robot WiFi-beállításait (a fejezet végén), és add meg az új címet.

## Indítsd el a robotszoftvert a PC-den

1. Ellenőrizd, hogy fut-e a Docker Desktop.

   ![A Docker Desktopnak futnia kell.](yt:tKfVU1n5TjA@5:30)

2. Ellenőrizd, hogy fut-e az X-szervered; ez jeleníti meg a robotszoftver ablakait (RViz) az
   asztalodon. A videóban ez a VcXsrv, amelyet az XLaunch indít: a **Display number** értékét állítsd `0`-ra, majd
   kattints a **Next** gombra egészen a **Finish** gombig.

   ![Az XLaunch-ban állítsd a Display number értékét 0-ra.](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. Nyisd meg a Windows PowerShellt, és indítsd el a robotszoftver konténerét:

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![Indítsd el a kaiaai/kaiaai:iron konténert.](yt:tKfVU1n5TjA@5:54)

   A prompt valami ilyesmire változik: `root@6028bbee19de:/ros_ws#`. Ez egy Linux-shell a
   konténeren belül. A robot a 8888/udp porton kommunikál a PC-vel, ezért `dest_port 8888`.

!!! tip "Ha a docker run nem sikerül"
    - `error during connect: ... dockerDesktopLinuxEngine ...`: indítsd el a Docker Desktopot.
    - `Conflict. The container name "/makerspet" is already in use`: az előző munkamenet konténere
      még fut. Futtasd a `docker container stop makerspet` parancsot, és próbáld újra. Legközelebb
      ne az ablak bezárásával, hanem `exit` paranccsal lépj ki minden shellből.
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`: indítsd újra a PC-t.

## Helyezd üzembe a robotot, és teszteld a motorokat

1. Nyisd meg az Arduino Serial Monitort, hogy lásd a robot üzeneteit.
2. Tedd a robotot egy alátétre, például egy kis dobozra, hogy a kerekei szabadon foroghassanak.

   ![Kerekek a levegőben.](yt:tKfVU1n5TjA@6:10)

3. Kapcsold **be** a főkapcsolót, és nyomd meg az **EN** gombot. A robot csatlakozik a WiFi-hálózatodhoz, és megpróbálja elérni a
   PC-det (`Connecting to Micro-ROS agent 192.168.1.113 ...`). Ha a WiFi-kapcsolat nem jön létre, nyomd meg újra az **EN** gombot.
4. A konténer shelljében futtasd:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Indítsd el a fizikai robot launch fájlját.](yt:tKfVU1n5TjA@6:26)

5. A robot csatlakozik, a Serial Monitor pedig rendszeresen kiírja az állapotát:

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![A robot a Serial Monitorban jelenti az állapotát.](frames/telem_robot_status.jpg)

6. Az aktivitásjelző LED most gyorsan villog.

!!! tip "Az állapotsor értelmezése"
    A `Telem` sor a LiDAR fordulatszámát, a kerekek fordulatszámát, az elemfeszültséget és a
    WiFi-jelerősséget (RSSI) mutatja. **A LiDAR RPM nem lehet nulla.** Ha `0.00` marad, ellenőrizd
    a LiDAR vezetékeit, és azt, hogy a `config.yaml` a LiDAR-odhoz illik-e (alapértelmezés szerint LD14P).

!!! update "A videó felvétele óta: vírusirtó"
    A vírusirtó blokkolhatja a robot kapcsolatát a PC-vel. Nálam az Avast 2025 decemberében kezdte
    blokkolni ezeket a portokat. Ha a robot csatlakozik a WiFi-hez, de a PC-hez soha, próbáld meg
    kikapcsolni a vírusirtót.

!!! tip "A WiFi-hez csatlakozott, a PC-hez nem?"
    Ha a `Connecting to Micro-ROS agent ...` sor `success` nélkül ismétlődik:

    - Ellenőrizd, hogy fut-e a `physical.launch.py` a konténerben.
    - Ellenőrizd, hogy a robot és a PC ugyanazon a hálózaton van-e, és hogy a hálózat nem tiltja-e
      az eszközök egymás közti kommunikációját (kliensek elkülönítése, client isolation), ahogy
      kávézók, éttermek és egyetemek hálózatai gyakran teszik.
    - Ellenőrizd, hogy nem változott-e meg a PC-d IP-címe.
    - Ellenőrizd, hogy a PC-d fogadja a bejövő helyi kapcsolatokat, és a vírusirtód nem blokkolja
      őket (lásd a fenti keretet).

    Továbbiak a B függelékben.

7. A Windows Terminalban nyomd meg az **Alt+Shift+-** billentyűket, hogy az ablakot vízszintesen
   kettéoszd egy második PowerShell-panellel.
8. Kattints bele, és nyiss egy újabb shellt a futó konténerben:

    ```
    docker exec -it makerspet bash
    ```

9. Futtasd a távirányító alkalmazást:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![A konténer második shelljében fut a teleop_keyboard.](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "Haladóknak: parancselőzmények"
    A konténer shelljében a **fel** és **le** nyílbillentyűkkel lépkedhetsz a gyakori
    robotparancsok között. Ezek a Docker-image készítésekor előre bekerültek a bash-előzményekbe.

10. A távirányító panelt kiválasztva hajtsd a kerekeket:
    - Nyomd meg többször a **w** billentyűt, hogy előre a maximális sebességig gyorsíts. Figyeld a
      Serial Monitorban, ahogy nő a kerekek fordulatszáma.
    - Nyomd meg többször az **x** billentyűt a lassításhoz és a hátramenethez.
    - Nyomd meg a **szóközt** a megálláshoz, majd a **d** billentyűt a jobbra forduláshoz.
    - Nyomd meg a **szóközt** a megálláshoz, majd az **a** billentyűt a balra forduláshoz.
    - Nyomd meg a **szóközt** a megálláshoz.

    ![A kerekek maximális sebességen.](yt:tKfVU1n5TjA@7:12)

Ha mindkét kerék a megfelelő irányba forog, a motorok működnek. Ha egy kerék nem forog, rossz irányba
forog, vagy csak teljes sebességgel megy, lásd a B függeléket.

## Ellenőrizd a LiDAR-t

1. Kapcsold ki a robotot, és húzd ki az USB-kábelt.
2. Rögzítsd újra a LiDAR-t a LiDAR távtartóihoz **lencsefejű M3-as imbuszcsavarokkal**.

   ![Rögzítsd újra a LiDAR-t.](yt:tKfVU1n5TjA@7:48)

3. Kattints egy PowerShell-panelbe, és nyomd meg az **Alt+Shift+-** billentyűket a kettéosztáshoz. Ha a panel rossz
   helyen nyílik meg, írd be benne: `exit`, és próbáld újra.
4. Nyiss egy újabb shellt a konténerben, és indítsd el a LiDAR megjelenítését:

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![A harmadik shell megnyitja az RViz-t.](yt:tKfVU1n5TjA@8:14)

   Megnyílik egy üres RViz-ablak.

5. Kapcsold be a robotot. Az RViz fehér pontjai azt mutatják, amit a LiDAR lát; a piros nyíl azt,
   hogy merre néz a robot.

   ![Élő LiDAR-szken az RViz-ben.](yt:tKfVU1n5TjA@8:41)

!!! warning "Nem nyílik meg az RViz?"
    A `could not connect to display host.docker.internal:0.0` üzenet azt jelenti, hogy nem fut az
    X-szervered. Indítsd el (0-s display number), és futtasd újra a parancsot.

!!! note
    Az alkalmankénti `message(s) lost` és `RESULT_CRC_ERROR` sorok WiFi-n át normálisak. Hogy ritkák
    maradjanak, biztosíts erős WiFi-jelet a robotnak, és amíg a robot fut, ne terheld a hálózatot:
    például ne streamelj videót egy másik PC-n vagy telefonon ugyanazon a WiFi-n.

## Leállítás

1. Kapcsold ki a robotot.
2. Minden shellben nyomd meg a **Ctrl+C** billentyűket.
3. Minden shellben írd be: `exit`. A `docker run` shellből kilépve leáll a konténer, a `--rm` pedig
   törli, így a név legközelebb szabad lesz.

Következik az otthonod feltérképezése, és az, hogy a robot az akadályokat kikerülve önállóan közlekedjen.

## A robot WiFi-beállításainak visszaállítása

A WiFi-hálózat vagy a PC IP-címének megváltoztatásához:

1. Helyezd áram alá az ESP32-t (USB-ről vagy elemről).
2. Nyomd meg az **EN** gombot, majd 1 másodpercen belül nyomd meg és tartsd lenyomva a **BOOT** gombot. A LED nagyon gyorsan villog.
3. Tartsd lenyomva, amíg a LED folyamatosan nem világít.
4. Engedd fel a **BOOT** gombot. Az ESP32 AP módban indul újra; állítsd be újra a WiFi-t a fentiek szerint.

<div class="pair" markdown="1">
![Nyomd meg az EN gombot, majd tartsd lenyomva a BOOT gombot.](yt:tKfVU1n5TjA@9:16)
![Engedd fel a BOOT gombot: WiFi-konfigurációs mód.](yt:tKfVU1n5TjA@9:24)
</div>

A teljes dokumentáció és a hibaelhárítás:
[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/) és a B függelék.
