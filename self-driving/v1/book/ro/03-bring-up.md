# 3. Încărcați firmware-ul și puneți robotul în funcțiune

Videoclip (în engleză): [Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

Încărcați în ESP32 firmware-ul și configurația lui („datele sketch-ului”), conectați robotul la
WiFi și porniți software-ul ROS2 pe PC. La final veți comanda roțile de la tastatură și veți vedea
datele LiDAR-ului în timp real.

Aveți nevoie de robotul asamblat (capitolul 1) și de software-ul de pe PC din capitolul 2.
Socotiți cam 30 de minute.

## Încărcați firmware-ul

Acești pași folosesc Arduino IDE 2.x. Cu IDE 1.8.19, vezi mai jos
[Dacă folosiți Arduino IDE 1.8.19](#ide1-upload); diferă doar meniurile.

1. Deschideți sketch-ul `kaiaai-esp32`. Dacă IDE-ul vă oferă actualizări de biblioteci sau de plăci, faceți clic pe **LATER**.

   ![Închideți ferestrele de actualizare. Nu actualizați.](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. Conectați ESP32-ul la PC prin USB, cu întrerupătorul de alimentare al plăcii pe **off**.

   ![Conectați cablul USB la ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. În selectorul de plăci, alegeți **DOIT ESP32 DEVKIT V1** și portul COM (`COM3` în videoclip).

   ![Selectați placa și portul COM.](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. Faceți clic pe **Upload** (săgeata spre dreapta). Prima compilare durează ceva timp.
5. Când în output apare `Connecting....`, țineți apăsat **BOOT** 3–5 secunde ca să treceți ESP32-ul
   în modul de descărcare.

   <div class="pair" markdown="1">
   ![Încărcarea începe conectarea…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…apăsați acum BOOT 3–5 secunde.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "De la înregistrarea videoclipului"
    Unele plăci ESP32 nu au nevoie de apăsarea BOOT; dacă încărcarea reușește fără ea, e în regulă.
    Dacă eșuează cu `Failed to connect to ESP32: No serial data received`, încercați din nou și
    apăsați BOOT imediat ce apare `Connecting...`.

6. Confirmați că încărcarea a reușit: output-ul se termină cu `Hash of data verified.` și
   `Hard resetting via RTS pin...`.

   ![Firmware-ul s-a încărcat cu succes.](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. Deschideți **Tools → Serial Monitor** la **115200 baud** și apăsați butonul **EN** (reset) al ESP32-ului.

   ![Apăsați butonul de reset (EN) al ESP32-ului.](frames/press_esp32_reset.jpg)

8. ESP32-ul pornește și cere datele sketch-ului, așa cum este de așteptat:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![ESP32-ul cere datele sketch-ului.](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## Încărcați datele sketch-ului

Datele sketch-ului sunt fișierul de configurare al robotului, `config.yaml`, plus pagina web de
configurare a WiFi-ului. Ele stau într-o zonă separată a memoriei flash (SPIFFS), așa că se încarcă
separat.

1. **Închideți Serial Monitor**; acesta ține ocupat portul COM și încărcarea va eșua.
2. Deschideți **Sketch → Show Sketch Folder** și intrați în folderul `data`. Acesta conține
   `config.yaml`, pe care firmware-ul îl încarcă la pornire, fișiere de configurare pentru alt
   hardware, `favicon.png` și `index.html`.

   ![Folderul data.](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. Ștergeți toate fișierele `.yaml` **în afară de** `config_mini_bdc_30p.yaml`, configurația pentru
   BLD-120MM-PACK cu placa BDC-30P. Păstrați `favicon.png` și `index.html`.
4. Redenumiți `config_mini_bdc_30p.yaml` în `config.yaml`. Acesta stabilește pinii ESP32-ului, motoarele și modelul LiDAR-ului.

   <div class="pair" markdown="1">
   ![Păstrați doar configurația BDC-30P…](yt:tKfVU1n5TjA@1:44)
   ![…și redenumiți-o în config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. Faceți clic în fereastra de cod, apăsați **Ctrl+Shift+P**, tastați `Upload` și faceți clic pe
   **Upload SPIFFS to Pico/ESP8266/ESP32**. La `Connecting....`, țineți apăsat **BOOT** 3–5 secunde.

   ![Alegeți Upload SPIFFS to Pico/ESP8266/ESP32.](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   Confirmați că încărcarea a reușit: IDE-ul afișează **SPIFFS upload completed!**

   ![Încărcarea datelor sketch-ului s-a încheiat.](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. Dacă eșuează imediat cu `ERROR: No port specified, check IDE menus.`, reporniți IDE-ul și
   încercați din nou. Se întâmplă des.

   ![O eroare frecventă la încărcarea SPIFFS.](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "Dacă încărcarea datelor sketch-ului tot eșuează"
    - `Could not open COM3, the port doesn't exist`: închideți Serial Monitor, verificați cablul
      USB, încercați din nou.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: un nume de fișier din `data` are
      peste 30 de caractere.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: în IDE este selectată o placă greșită.

    Mai multe în anexa B.

7. Închideți fila de output SPIFFS Upload, redeschideți Serial Monitor și apăsați **EN**. ESP32-ul
   încarcă `config.yaml` și intră în modul de configurare WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![Configurația s-a încărcat; gata pentru configurarea WiFi-ului.](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## Dacă folosiți Arduino IDE 1.8.19 {: #ide1-upload }

Săriți această secțiune dacă folosiți IDE 2.x. Cu IDE 1.8.19, urmați acești pași în locul celor
din cele două secțiuni de mai sus.

### Încărcați firmware-ul

1. Deschideți sketch-ul `kaiaai-esp32`. Dacă IDE-ul vă oferă actualizări de biblioteci sau de plăci, refuzați-le.
2. Conectați ESP32-ul la PC prin USB, cu întrerupătorul de alimentare al plăcii pe **off**.

   ![Conectați cablul USB la ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Selectați **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Alegeți ESP32 Dev Module.](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. Selectați portul COM din **Tools → Port**.
5. Faceți clic pe **Upload** (săgeata spre dreapta). Prima compilare durează ceva timp.
6. Când în output apare `Connecting....`, țineți apăsat **BOOT** 3–5 secunde.

   ![Apăsați acum BOOT 3–5 secunde.](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "De la înregistrarea videoclipului"
    Unele plăci ESP32 nu au nevoie de apăsarea BOOT; dacă încărcarea reușește fără ea, e în regulă.
    Dacă eșuează cu `Failed to connect to ESP32: No serial data received`, încercați din nou și
    apăsați BOOT imediat ce apare `Connecting...`.

7. Așteptați să se termine încărcarea și confirmați că a reușit: output-ul se termină cu
   `Hash of data verified.` și `Hard resetting via RTS pin...`.

   ![Încărcarea firmware-ului în IDE 1.8.19.](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. Deschideți **Tools → Serial Monitor** și setați baud rate-ul la **115200**.
9. Apăsați butonul **EN** (reset) al ESP32-ului.

   ![Apăsați butonul de reset (EN) al ESP32-ului.](frames/press_esp32_reset.jpg)

10. Confirmați că ESP32-ul pornește cu noul firmware și cere datele sketch-ului:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![ESP32-ul pornește cu noul firmware.](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### Încărcați datele sketch-ului

1. **Închideți Serial Monitor.** Cât timp este deschis, ține ocupat portul COM și încărcarea
   datelor sketch-ului eșuează.
2. Deschideți **Sketch → Show Sketch Folder** și intrați în folderul `data`.
3. Ștergeți toate fișierele `.yaml` **în afară de** `config_mini_bdc_30p.yaml`. Păstrați `favicon.png` și
   `index.html`.
4. Redenumiți `config_mini_bdc_30p.yaml` în `config.yaml`.

   ![Redenumiți-l în config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. Rulați **Tools → ESP32 Sketch Data Upload**.

   ![Tools → ESP32 Sketch Data Upload.](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. Când în output apare `Connecting....`, țineți apăsat **BOOT** 3–5 secunde.

   <div class="pair" markdown="1">
   ![În output apare Connecting….](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…apăsați acum BOOT 3–5 secunde.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. Confirmați că încărcarea a reușit: bara de stare afișează **SPIFFS Image Uploaded**, iar
   output-ul se termină cu `Hash of data verified.` și `Hard resetting via RTS pin...`.

   ![Încărcarea datelor sketch-ului a reușit.](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "Dacă încărcarea datelor sketch-ului eșuează"
    - `Could not open COM3, the port doesn't exist`: închideți Serial Monitor, verificați cablul
      USB, încercați din nou.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: un nume de fișier din `data` are
      peste 30 de caractere.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: în IDE este selectată o placă greșită.

    Mai multe în anexa B.

8. Redeschideți **Tools → Serial Monitor**.
9. Apăsați butonul **EN** (reset) al ESP32-ului.
10. Confirmați că ESP32-ul încarcă `config.yaml` și intră în modul de configurare WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![ESP32-ul pornește și încarcă config.yaml.](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## Configurați WiFi-ul robotului

În modul de configurare (mod AP), ESP32-ul își creează propriul hotspot, `KAIA.AI`. Conectați-vă
la el și folosiți o pagină web ca să-i dați robotului numele și parola rețelei WiFi și adresa IP a
PC-ului pe care rulează software-ul ROS2.

1. În mod AP, LED-ul albastru de activitate al ESP32-ului este **aprins continuu**.

   ![LED-ul de activitate aprins continuu: mod AP.](yt:tKfVU1n5TjA@4:04)

   | LED-ul de activitate | Ce face robotul |
   |---|---|
   | Aprins continuu | Mod AP, așteaptă configurarea WiFi-ului |
   | Clipește lent, o dată pe secundă | Se conectează la WiFi |
   | Clipește foarte lent, o dată la 20 de secunde | Conectat la WiFi, se conectează la PC-ul cu ROS2 |
   | Clipește rapid | Conectat la PC-ul cu ROS2 |

2. Pe PC, în PowerShell sau în `cmd.exe`, rulați:

    ```
    ipconfig
    ```

3. Notați **IPv4 Address** de la **Wireless LAN adapter Wi-Fi** (`192.168.1.113` în videoclip),
   nu pe cea a unui adaptor VMware sau a altui adaptor virtual.

   ![Notați IPv4 Address a adaptorului Wi-Fi.](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. Conectați PC-ul la rețeaua deschisă **KAIA.AI**.

   ![Conectați-vă la KAIA.AI.](yt:tKfVU1n5TjA@4:34)

5. Deschideți în browser `http://192.168.4.1` ca să ajungeți la **Kaia.ai Robot Configurator**.

   ![Kaia.ai Robot Configurator.](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. Introduceți numele rețelei WiFi în **SSID 2.4GHz** și parola ei în **WiFi Password**.
7. Introduceți adresa IPv4 a PC-ului de la pasul 3 în **Local PC IPv4** și faceți clic pe **Connect**.

   ![Completați WiFi-ul și IP-ul PC-ului, apoi faceți clic pe Connect.](yt:tKfVU1n5TjA@5:06)

!!! warning "Numai WiFi de 2.4 GHz"
    ESP32-ul nu poate folosi banda de 5 GHz. Dacă routerul are nume de rețea separate, introduceți-l
    pe cel de 2.4 GHz (`NETGEAR48`, nu `NETGEAR48_5G`, în videoclip).

8. Pagina afișează **Connecting to WiFi...** cu setările salvate (`dest_port 8888` este portul pe
   care robotul îl folosește ca să ajungă la PC). Robotul le salvează în `/network.yaml`, repornește
   și se conectează la WiFi:

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![Robotul a repornit și s-a conectat la WiFi.](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. Asigurați-vă că PC-ul s-a reconectat la rețeaua WiFi obișnuită înainte de a continua.

!!! note "Dacă se schimbă adresa IP a PC-ului"
    De exemplu după o repornire a routerului, robotul se conectează la WiFi, dar nu găsește PC-ul.
    Resetați setările WiFi ale robotului (la sfârșitul acestui capitol) și introduceți noua adresă.

## Porniți software-ul robotului pe PC

1. Asigurați-vă că Docker Desktop rulează.

   ![Docker Desktop trebuie să ruleze.](yt:tKfVU1n5TjA@5:30)

2. Asigurați-vă că serverul X rulează; el afișează ferestrele software-ului robotului (RViz) pe
   desktop. În videoclip este VcXsrv, pornit cu XLaunch: setați **Display number** la `0`, apoi
   faceți clic pe **Next** până la **Finish**.

   ![În XLaunch, setați Display number la 0.](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. Deschideți Windows PowerShell și porniți containerul cu software-ul robotului:

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![Porniți containerul kaiaai/kaiaai:iron.](yt:tKfVU1n5TjA@5:54)

   Promptul se schimbă în ceva de genul `root@6028bbee19de:/ros_ws#`: un shell Linux în interiorul
   containerului. Robotul comunică cu PC-ul pe portul 8888/udp, de aici `dest_port 8888`.

!!! tip "Dacă docker run eșuează"
    - `error during connect: ... dockerDesktopLinuxEngine ...`: porniți Docker Desktop.
    - `Conflict. The container name "/makerspet" is already in use`: containerul din sesiunea
      anterioară încă rulează. Rulați `docker container stop makerspet` și încercați din nou. Data
      viitoare, ieșiți din fiecare shell cu `exit` în loc să închideți fereastra.
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`: reporniți PC-ul.

## Puneți robotul în funcțiune și testați motoarele

1. Deschideți Serial Monitor din Arduino ca să urmăriți mesajele robotului.
2. Puneți robotul pe un suport, de exemplu o cutie mică, astfel încât roțile să se învârtă liber.

   ![Roțile în aer.](yt:tKfVU1n5TjA@6:10)

3. Puneți întrerupătorul de alimentare pe **on** și apăsați **EN**. Robotul se conectează la WiFi și
   încearcă să ajungă la PC (`Connecting to Micro-ROS agent 192.168.1.113 ...`). Dacă WiFi-ul nu se
   conectează, apăsați din nou **EN**.
4. În shell-ul containerului, rulați:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Rulați lansarea pentru robotul fizic.](yt:tKfVU1n5TjA@6:26)

5. Robotul se conectează, iar Serial Monitor afișează periodic starea:

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![Robotul își raportează starea în Serial Monitor.](frames/telem_robot_status.jpg)

6. LED-ul de activitate clipește acum rapid.

!!! tip "Citiți linia de stare"
    `Telem` arată viteza LiDAR-ului, vitezele roților, tensiunea bateriilor și semnalul WiFi (RSSI).
    **LiDAR RPM nu trebuie să fie zero.** Dacă rămâne `0.00`, verificați firele LiDAR-ului și că
    `config.yaml` corespunde LiDAR-ului dumneavoastră (implicit LD14P).

!!! update "De la înregistrarea videoclipului: antivirusul"
    Programele antivirus pot bloca conexiunea robotului la PC. Avast-ul meu a început să blocheze
    aceste porturi în decembrie 2025. Dacă robotul se conectează la WiFi, dar nu se conectează
    niciodată la PC, încercați să dezactivați antivirusul.

!!! tip "Conectat la WiFi, dar nu și la PC?"
    Dacă `Connecting to Micro-ROS agent ...` se repetă fără `success`:

    - Verificați că `physical.launch.py` rulează în container.
    - Verificați că robotul și PC-ul sunt în aceeași rețea și că aceasta nu împiedică dispozitivele
      să comunice între ele („izolarea clienților”), cum se întâmplă des în rețelele din cafenele,
      restaurante și universități.
    - Verificați că adresa IP a PC-ului nu s-a schimbat.
    - Asigurați-vă că PC-ul acceptă conexiunile locale de intrare și că antivirusul nu le
      blochează (vezi caseta de mai sus).

    Mai multe în anexa B.

7. În Windows Terminal, apăsați **Alt+Shift+-** ca să împărțiți fereastra pe orizontală, cu un al
   doilea panou PowerShell.
8. Faceți clic în el și deschideți încă un shell în containerul care rulează:

    ```
    docker exec -it makerspet bash
    ```

9. Rulați aplicația de teleoperare:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![Un al doilea shell în container rulează teleop_keyboard.](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "Avansat: istoricul comenzilor"
    Într-un shell al containerului, apăsați săgețile **sus** și **jos** ca să parcurgeți comenzile
    uzuale ale robotului. Ele au fost puse în istoricul bash la construirea imaginii Docker.

10. Cu panoul de teleoperare selectat, comandați roțile:
    - Apăsați **w** de mai multe ori ca să accelerați înainte până la viteza maximă. Urmăriți cum
      cresc turațiile roților (RPM) în Serial Monitor.
    - Apăsați **x** de câteva ori ca să încetiniți și să mergeți înapoi.
    - Apăsați **space** (bara de spațiu) ca să opriți, apoi **d** ca să vă rotiți spre dreapta.
    - Apăsați **space** ca să opriți, apoi **a** ca să vă rotiți spre stânga.
    - Apăsați **space** ca să opriți.

    ![Roțile la viteză maximă.](yt:tKfVU1n5TjA@7:12)

Dacă ambele roți se învârt în sensul corect, motoarele funcționează. Dacă o roată nu se învârte, se
învârte în sens greșit sau merge doar la viteză maximă, vezi anexa B.

## Verificați LiDAR-ul

1. Opriți alimentarea și deconectați cablul USB.
2. Prindeți din nou LiDAR-ul de distanțierele LiDAR-ului cu **șuruburi M3 cu cap semirotund și locaș hexagonal**.

   ![Prindeți din nou LiDAR-ul.](yt:tKfVU1n5TjA@7:48)

3. Faceți clic într-un panou PowerShell și apăsați **Alt+Shift+-** ca să-l împărțiți. Dacă un panou
   se deschide în locul greșit, tastați `exit` în el și încercați din nou.
4. Deschideți încă un shell al containerului și porniți vizualizarea LiDAR-ului:

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Un al treilea shell deschide RViz.](yt:tKfVU1n5TjA@8:14)

   Se deschide o fereastră RViz goală.

5. Porniți robotul. Punctele albe din RViz sunt ce vede LiDAR-ul; săgeata roșie arată încotro e
   orientat robotul.

   ![Scanarea LiDAR în timp real în RViz.](yt:tKfVU1n5TjA@8:41)

!!! warning "RViz nu se deschide?"
    `could not connect to display host.docker.internal:0.0` înseamnă că serverul X nu rulează.
    Porniți-l (display number 0) și rulați din nou comanda.

!!! note
    Liniile ocazionale `message(s) lost` și `RESULT_CRC_ERROR` sunt normale prin WiFi. Ca să fie
    rare, asigurați robotului un semnal WiFi puternic și păstrați rețeaua liniștită cât timp robotul
    rulează: de exemplu, nu transmiteți video pe alt PC sau telefon din aceeași rețea WiFi.

## Oprirea

1. Opriți robotul.
2. Apăsați **Ctrl+C** în fiecare shell.
3. Tastați `exit` în fiecare shell. Ieșirea din shell-ul `docker run` oprește containerul, iar `--rm`
   îl șterge, ca numele să fie liber data viitoare.

În continuare, vă veți cartografia locuința și veți face robotul să se deplaseze singur, ocolind
obstacolele.

## Resetați setările WiFi ale robotului

Pentru a schimba rețeaua WiFi sau adresa IP a PC-ului:

1. Alimentați ESP32-ul (prin USB sau de la baterii).
2. Apăsați **EN**, apoi, în cel mult o secundă, țineți apăsat **BOOT**. LED-ul clipește foarte rapid.
3. Țineți apăsat până când LED-ul rămâne aprins continuu.
4. Eliberați **BOOT**. ESP32-ul repornește în mod AP; configurați din nou WiFi-ul ca mai sus.

<div class="pair" markdown="1">
![Apăsați EN, apoi țineți apăsat BOOT.](yt:tKfVU1n5TjA@9:16)
![Eliberați BOOT: modul de configurare WiFi.](yt:tKfVU1n5TjA@9:24)
</div>

Documentația completă și depanarea:
[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/) și anexa B.
