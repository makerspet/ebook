# 3. Die Firmware hochladen und den Roboter in Betrieb nehmen

Video (auf Englisch): [Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

Du lädst die Firmware und ihre Konfiguration ("Sketch-Daten") auf den ESP32, verbindest den Roboter
mit deinem WLAN und startest die ROS2-Software auf deinem PC. Am Ende steuerst du die Räder über die
Tastatur und siehst live die LiDAR-Daten.

Du brauchst den zusammengebauten Roboter (Kapitel 1) und die PC-Software aus Kapitel 2. Plane etwa
30 Minuten ein.

## Die Firmware hochladen

Diese Schritte verwenden Arduino IDE 2.x. Mit IDE 1.8.19 siehe
[Wenn du Arduino IDE 1.8.19 verwendest](#ide1-upload) weiter unten; nur die Menüs unterscheiden sich.

1. Öffne den Sketch `kaiaai-esp32`. Wenn die IDE Updates für Bibliotheken oder Boards anbietet,
   klicke auf **LATER**.

   ![Die Update-Pop-ups schließen. Nicht aktualisieren.](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. Verbinde den ESP32 per USB mit deinem PC; der Ein/Aus-Schalter der Platine steht auf **off**.

   ![Das USB-Kabel in den ESP32 stecken.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Wähle in der Board-Auswahl **DOIT ESP32 DEVKIT V1** und deinen COM-Port (im Video `COM3`).

   ![Board und COM-Port auswählen.](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. Klicke auf **Upload** (den Pfeil nach rechts). Das erste Kompilieren dauert eine Weile.
5. Wenn die Ausgabe `Connecting....` zeigt, halte **BOOT** 3 bis 5 Sekunden gedrückt, um den ESP32
   in den Download-Modus zu versetzen.

   <div class="pair" markdown="1">
   ![Der Upload beginnt mit dem Verbinden…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…jetzt BOOT 3–5 Sekunden drücken.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "Seit der Videoaufnahme"
    Bei manchen ESP32-Boards muss BOOT nicht gedrückt werden; wenn der Upload ohne klappt, ist das in
    Ordnung. Wenn er mit `Failed to connect to ESP32: No serial data received` fehlschlägt, versuche
    es erneut und drücke BOOT, sobald `Connecting...` erscheint.

6. Prüfe, ob der Upload erfolgreich war: Die Ausgabe endet mit `Hash of data verified.` und
   `Hard resetting via RTS pin...`.

   ![Firmware erfolgreich hochgeladen.](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. Öffne **Tools → Serial Monitor** (serieller Monitor) mit **115200 Baud** und drücke die
   **EN**-Taste (Reset) des ESP32.

   ![Die Reset-Taste (EN) des ESP32 drücken.](frames/press_esp32_reset.jpg)

8. Der ESP32 startet und fragt wie erwartet nach den Sketch-Daten:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![Der ESP32 fragt nach den Sketch-Daten.](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## Die Sketch-Daten hochladen

Die Sketch-Daten sind die Konfigurationsdatei des Roboters, `config.yaml`, plus die Webseite für die
WLAN-Einrichtung. Sie liegen in einem eigenen Flash-Bereich (SPIFFS) und werden deshalb separat
hochgeladen.

1. **Schließe den Serial Monitor**; er belegt den COM-Port, und der Upload schlägt sonst fehl.
2. Öffne **Sketch → Show Sketch Folder** und gehe in den Ordner `data`. Er enthält `config.yaml`,
   die die Firmware beim Einschalten lädt, Konfigurationsdateien für andere Hardware, `favicon.png`
   und `index.html`.

   ![Der Ordner data.](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. Lösche alle `.yaml`-Dateien **außer** `config_mini_bdc_30p.yaml`, der Konfiguration für das
   BLD-120MM-PACK mit der Platine BDC-30P. Behalte `favicon.png` und `index.html`.
4. Benenne `config_mini_bdc_30p.yaml` in `config.yaml` um. Sie legt die ESP32-Pins, die Motoren und
   das LiDAR-Modell fest.

   <div class="pair" markdown="1">
   ![Nur die BDC-30P-Konfiguration behalten…](yt:tKfVU1n5TjA@1:44)
   ![…und in config.yaml umbenennen.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. Klicke ins Codefenster, drücke **Ctrl+Shift+P**, tippe `Upload` und klicke auf
   **Upload SPIFFS to Pico/ESP8266/ESP32**. Bei `Connecting....` halte **BOOT** 3 bis 5 Sekunden
   gedrückt.

   ![Upload SPIFFS to Pico/ESP8266/ESP32 auswählen.](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   Prüfe, ob der Upload erfolgreich war: Die IDE zeigt **SPIFFS upload completed!**

   ![Upload der Sketch-Daten abgeschlossen.](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. Wenn er sofort mit `ERROR: No port specified, check IDE menus.` fehlschlägt, starte die IDE neu
   und versuche es erneut. Das passiert oft.

   ![Ein häufiger Fehler beim SPIFFS-Upload.](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "Wenn der Upload der Sketch-Daten weiterhin fehlschlägt"
    - `Could not open COM3, the port doesn't exist`: Schließe den Serial Monitor, prüfe das
      USB-Kabel, versuche es erneut.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: Ein Dateiname in `data` ist
      länger als 30 Zeichen.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: In der IDE ist das falsche Board
      ausgewählt.

    Mehr dazu in Anhang B.

7. Schließe den Ausgabe-Tab SPIFFS Upload, öffne den Serial Monitor wieder und drücke **EN**. Der
   ESP32 lädt `config.yaml` und wechselt in den WLAN-Konfigurationsmodus:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![Konfiguration geladen; bereit für die WLAN-Konfiguration.](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## Wenn du Arduino IDE 1.8.19 verwendest {: #ide1-upload }

Überspringe diesen Abschnitt, wenn du IDE 2.x verwendest. Mit IDE 1.8.19 folgst du diesen Schritten
statt der beiden Abschnitte oben.

### Die Firmware hochladen

1. Öffne den Sketch `kaiaai-esp32`. Wenn die IDE Updates für Bibliotheken oder Boards anbietet,
   lehne sie ab.
2. Verbinde den ESP32 per USB mit deinem PC; der Ein/Aus-Schalter der Platine steht auf **off**.

   ![Das USB-Kabel in den ESP32 stecken.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Wähle **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![ESP32 Dev Module wählen.](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. Wähle deinen COM-Port unter **Tools → Port**.
5. Klicke auf **Upload** (den Pfeil nach rechts). Das erste Kompilieren dauert eine Weile.
6. Wenn die Ausgabe `Connecting....` zeigt, halte **BOOT** 3 bis 5 Sekunden gedrückt.

   ![Jetzt BOOT 3–5 Sekunden drücken.](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "Seit der Videoaufnahme"
    Bei manchen ESP32-Boards muss BOOT nicht gedrückt werden; wenn der Upload ohne klappt, ist das in
    Ordnung. Wenn er mit `Failed to connect to ESP32: No serial data received` fehlschlägt, versuche
    es erneut und drücke BOOT, sobald `Connecting...` erscheint.

7. Warte, bis der Upload fertig ist, und prüfe, ob er erfolgreich war: Die Ausgabe endet mit
   `Hash of data verified.` und `Hard resetting via RTS pin...`.

   ![Die Firmware in IDE 1.8.19 hochladen.](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. Öffne **Tools → Serial Monitor** und stelle die Baudrate auf **115200**.
9. Drücke die **EN**-Taste (Reset) des ESP32.

   ![Die Reset-Taste (EN) des ESP32 drücken.](frames/press_esp32_reset.jpg)

10. Prüfe, ob der ESP32 die neue Firmware startet und nach den Sketch-Daten fragt:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![Der ESP32 startet die neue Firmware.](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### Die Sketch-Daten hochladen

1. **Schließe den Serial Monitor.** Solange er offen ist, belegt er den COM-Port, und der Upload der
   Sketch-Daten schlägt fehl.
2. Öffne **Sketch → Show Sketch Folder** und gehe in den Ordner `data`.
3. Lösche alle `.yaml`-Dateien **außer** `config_mini_bdc_30p.yaml`. Behalte `favicon.png` und
   `index.html`.
4. Benenne `config_mini_bdc_30p.yaml` in `config.yaml` um.

   ![In config.yaml umbenennen.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. Führe **Tools → ESP32 Sketch Data Upload** aus.

   ![Tools → ESP32 Sketch Data Upload.](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. Wenn die Ausgabe `Connecting....` zeigt, halte **BOOT** 3 bis 5 Sekunden gedrückt.

   <div class="pair" markdown="1">
   ![Die Ausgabe zeigt Connecting….](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…jetzt BOOT 3–5 Sekunden drücken.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. Prüfe, ob der Upload erfolgreich war: Die Statusleiste zeigt **SPIFFS Image Uploaded**, und die
   Ausgabe endet mit `Hash of data verified.` und `Hard resetting via RTS pin...`.

   ![Upload der Sketch-Daten erfolgreich.](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "Wenn der Upload der Sketch-Daten fehlschlägt"
    - `Could not open COM3, the port doesn't exist`: Schließe den Serial Monitor, prüfe das
      USB-Kabel, versuche es erneut.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: Ein Dateiname in `data` ist
      länger als 30 Zeichen.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: In der IDE ist das falsche Board
      ausgewählt.

    Mehr dazu in Anhang B.

8. Öffne **Tools → Serial Monitor** wieder.
9. Drücke die **EN**-Taste (Reset) des ESP32.
10. Prüfe, ob der ESP32 `config.yaml` lädt und in den WLAN-Konfigurationsmodus wechselt:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![Der ESP32 startet und lädt config.yaml.](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## Das WLAN des Roboters konfigurieren

Im Konfigurationsmodus (AP-Modus) erstellt der ESP32 einen eigenen Hotspot, `KAIA.AI`. Verbinde
dich damit und gib dem Roboter über eine Webseite den Namen und das Passwort deines WLANs sowie die
IP-Adresse deines PCs, auf dem die ROS2-Software läuft.

1. Die blaue Aktivitäts-LED des ESP32 **leuchtet dauerhaft** im AP-Modus.

   ![Aktivitäts-LED leuchtet dauerhaft: AP-Modus.](yt:tKfVU1n5TjA@4:04)

   | Aktivitäts-LED | Was der Roboter tut |
   |---|---|
   | Leuchtet dauerhaft | AP-Modus, wartet auf die WLAN-Konfiguration |
   | Blinkt langsam, einmal pro Sekunde | Verbindet sich mit deinem WLAN |
   | Blinkt sehr langsam, einmal alle 20 Sekunden | Mit dem WLAN verbunden, verbindet sich mit dem ROS-2-PC |
   | Blinkt schnell | Mit dem ROS-2-PC verbunden |

2. Führe auf deinem PC in PowerShell oder `cmd.exe` aus:

    ```
    ipconfig
    ```

3. Notiere die **IPv4 Address** unter **Wireless LAN adapter Wi-Fi** (im Video `192.168.1.113`),
   nicht die eines VMware- oder anderen virtuellen Adapters.

   ![Die IPv4 Address des WLAN-Adapters notieren.](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. Verbinde deinen PC mit dem offenen Netz **KAIA.AI**.

   ![Mit KAIA.AI verbinden.](yt:tKfVU1n5TjA@4:34)

5. Öffne `http://192.168.4.1` im Browser, um den **Kaia.ai Robot Configurator** aufzurufen.

   ![Der Kaia.ai Robot Configurator.](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. Gib den Namen deines WLANs in **SSID 2.4GHz** und sein Passwort in **WiFi Password** ein.
7. Gib die IPv4-Adresse deines PCs aus Schritt 3 in **Local PC IPv4** ein und klicke auf **Connect**.

   ![WLAN und PC-IP eintragen, dann auf Connect klicken.](yt:tKfVU1n5TjA@5:06)

!!! warning "Nur WLAN mit 2.4 GHz"
    Der ESP32 kann kein 5 GHz. Wenn dein Router getrennte Netznamen hat, gib den für 2.4 GHz ein
    (im Video `NETGEAR48`, nicht `NETGEAR48_5G`).

8. Die Seite zeigt **Connecting to WiFi...** mit den gespeicherten Einstellungen (`dest_port 8888` ist
   der Port, über den der Roboter deinen PC erreicht). Der Roboter speichert sie in `/network.yaml`,
   startet neu und verbindet sich mit deinem WLAN:

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![Der Roboter hat neu gestartet und ist mit deinem WLAN verbunden.](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. Achte darauf, dass dein PC wieder mit deinem WLAN verbunden ist, bevor du weitermachst.

!!! note "Wenn sich die IP-Adresse deines PCs ändert"
    Zum Beispiel nach einem Router-Neustart verbindet sich der Roboter mit dem WLAN, findet aber den
    PC nicht. Setze die WLAN-Einstellungen des Roboters zurück (am Ende dieses Kapitels) und gib die
    neue Adresse ein.

## Die Robotersoftware auf deinem PC starten

1. Achte darauf, dass Docker Desktop läuft.

   ![Docker Desktop muss laufen.](yt:tKfVU1n5TjA@5:30)

2. Achte darauf, dass dein X-Server läuft; er zeigt die Fenster der Robotersoftware (RViz) auf
   deinem Desktop. Im Video ist das VcXsrv, gestartet mit XLaunch: Setze **Display number** auf `0`
   und klicke dann mit **Next** durch bis **Finish**.

   ![In XLaunch Display number auf 0 setzen.](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. Öffne Windows PowerShell und starte den Container der Robotersoftware:

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![Den Container kaiaai/kaiaai:iron starten.](yt:tKfVU1n5TjA@5:54)

   Die Eingabeaufforderung ändert sich zu etwas wie `root@6028bbee19de:/ros_ws#`: einer Linux-Shell
   im Container. Der Roboter spricht mit dem PC über Port 8888/udp, daher `dest_port 8888`.

!!! tip "Wenn docker run fehlschlägt"
    - `error during connect: ... dockerDesktopLinuxEngine ...`: Starte Docker Desktop.
    - `Conflict. The container name "/makerspet" is already in use`: Der Container deiner letzten
      Sitzung läuft noch. Führe `docker container stop makerspet` aus und versuche es erneut.
      Verlasse nächstes Mal jede Shell mit `exit`, statt das Fenster zu schließen.
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`: Starte deinen PC neu.

## Den Roboter in Betrieb nehmen und die Motoren testen

1. Öffne den Serial Monitor der Arduino IDE, um die Meldungen des Roboters zu verfolgen.
2. Stelle den Roboter auf einen Sockel, etwa eine kleine Schachtel, damit sich die Räder frei drehen.

   ![Räder in der Luft.](yt:tKfVU1n5TjA@6:10)

3. Schalte den Ein/Aus-Schalter auf **on** und drücke **EN**. Der Roboter verbindet sich mit deinem
   WLAN und versucht, deinen PC zu erreichen (`Connecting to Micro-ROS agent 192.168.1.113 ...`).
   Wenn die WLAN-Verbindung fehlschlägt, drücke **EN** erneut.
4. Führe in der Container-Shell aus:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Den Launch für den echten Roboter starten.](yt:tKfVU1n5TjA@6:26)

5. Der Roboter verbindet sich, und der Serial Monitor gibt regelmäßig den Status aus:

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![Der Roboter meldet seinen Status im Serial Monitor.](frames/telem_robot_status.jpg)

6. Die Aktivitäts-LED blinkt jetzt schnell.

!!! tip "Die Statuszeile lesen"
    `Telem` zeigt die LiDAR-Drehzahl, die Raddrehzahlen, die Batteriespannung und die WLAN-Signalstärke
    (RSSI). **LiDAR RPM darf nicht null sein.** Wenn der Wert bei `0.00` bleibt, prüfe die
    LiDAR-Litzen und ob `config.yaml` zu deinem LiDAR passt (standardmäßig LD14P).

!!! update "Seit der Videoaufnahme: Virenschutz"
    Virenschutzsoftware kann die Verbindung des Roboters zu deinem PC blockieren. Mein Avast hat im
    Dezember 2025 angefangen, diese Ports zu blockieren. Wenn der Roboter sich mit dem WLAN
    verbindet, aber nie mit dem PC, deaktiviere testweise deinen Virenschutz.

!!! tip "Mit dem WLAN verbunden, aber nicht mit dem PC?"
    Wenn sich `Connecting to Micro-ROS agent ...` ohne `success` wiederholt:

    - Prüfe, ob `physical.launch.py` im Container läuft.
    - Prüfe, ob Roboter und PC im selben Netz sind und dieses Netz Geräte nicht voneinander
      abschottet ("Client-Isolation"), wie es Netze in Cafés, Restaurants und Universitäten oft tun.
    - Prüfe, ob sich die IP-Adresse deines PCs geändert hat.
    - Achte darauf, dass dein PC eingehende lokale Verbindungen annimmt und dein Virenschutz sie
      nicht blockiert (siehe Kasten oben).

    Mehr dazu in Anhang B.

7. Drücke in Windows Terminal **Alt+Shift+-**, um das Fenster horizontal in ein zweites
   PowerShell-Teilfenster zu teilen.
8. Klicke hinein und öffne eine weitere Shell im laufenden Container:

    ```
    docker exec -it makerspet bash
    ```

9. Starte die App zur Fernsteuerung:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![Eine zweite Shell im Container führt teleop_keyboard aus.](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "Für Fortgeschrittene: Befehlsverlauf"
    Drücke in einer Container-Shell die Pfeiltasten **nach oben** und **nach unten**, um durch
    häufige Roboterbefehle zu blättern. Sie wurden beim Bauen des Docker-Image in den Bash-Verlauf
    geladen.

10. Steuere die Räder, während das Teleop-Teilfenster ausgewählt ist:
    - Drücke mehrmals **w**, um vorwärts bis zur Höchstgeschwindigkeit zu beschleunigen. Beobachte,
      wie die Rad-RPM im Serial Monitor steigen.
    - Drücke mehrmals **x**, um abzubremsen und rückwärts zu fahren.
    - Drücke **space** (Leertaste) zum Anhalten, dann **d**, um nach rechts zu drehen.
    - Drücke **space** zum Anhalten, dann **a**, um nach links zu drehen.
    - Drücke **space** zum Anhalten.

    ![Die Räder mit Höchstgeschwindigkeit.](yt:tKfVU1n5TjA@7:12)

Wenn sich beide Räder in die richtige Richtung drehen, funktionieren die Motoren. Wenn sich ein Rad
nicht dreht, falsch herum dreht oder nur mit voller Geschwindigkeit läuft, siehe Anhang B.

## Den LiDAR prüfen

1. Schalte den Strom aus und zieh das USB-Kabel ab.
2. Befestige den LiDAR wieder mit **M3-Linsenkopfschrauben** an den LiDAR-Abstandshaltern.

   ![Den LiDAR wieder befestigen.](yt:tKfVU1n5TjA@7:48)

3. Klicke in ein PowerShell-Teilfenster und drücke **Alt+Shift+-**, um es zu teilen. Wenn ein
   Teilfenster an der falschen Stelle aufgeht, tippe darin `exit` und versuche es erneut.
4. Öffne eine weitere Container-Shell und starte die LiDAR-Visualisierung:

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Eine dritte Shell öffnet RViz.](yt:tKfVU1n5TjA@8:14)

   Ein leeres RViz-Fenster öffnet sich.

5. Schalte den Roboter ein. Die weißen Punkte in RViz sind das, was der LiDAR sieht; der rote Pfeil
   zeigt, in welche Richtung der Roboter schaut.

   ![Live-LiDAR-Scan in RViz.](yt:tKfVU1n5TjA@8:41)

!!! warning "RViz öffnet sich nicht?"
    `could not connect to display host.docker.internal:0.0` bedeutet, dass dein X-Server nicht
    läuft. Starte ihn (Display number 0) und führe den Befehl erneut aus.

!!! note
    Gelegentliche Zeilen mit `message(s) lost` und `RESULT_CRC_ERROR` sind über WLAN normal. Damit
    sie selten bleiben, sorge für ein starkes WLAN-Signal am Roboter und halte das Netz ruhig,
    solange der Roboter läuft: Streame zum Beispiel kein Video auf einem anderen PC oder Handy im
    selben WLAN.

## Herunterfahren

1. Schalte den Roboter aus.
2. Drücke in jeder Shell **Ctrl+C**.
3. Tippe in jeder Shell `exit`. Das Verlassen der `docker run`-Shell stoppt den Container, und
   `--rm` entfernt ihn, damit der Name beim nächsten Mal frei ist.

Als Nächstes kartierst du deine Umgebung und lässt den Roboter selbst um Hindernisse herumfahren.

## Die WLAN-Einstellungen des Roboters zurücksetzen

So änderst du das WLAN-Netz oder die IP-Adresse deines PCs:

1. Versorge den ESP32 mit Strom (USB oder Batterie).
2. Drücke **EN** und halte dann innerhalb von 1 Sekunde **BOOT** gedrückt. Die LED blinkt sehr
   schnell.
3. Halte weiter gedrückt, bis die LED dauerhaft leuchtet.
4. Lass **BOOT** los. Der ESP32 startet im AP-Modus neu; konfiguriere das WLAN wie oben beschrieben
   neu.

<div class="pair" markdown="1">
![EN drücken, dann BOOT gedrückt halten.](yt:tKfVU1n5TjA@9:16)
![BOOT loslassen: WLAN-Konfigurationsmodus.](yt:tKfVU1n5TjA@9:24)
</div>

Vollständige Dokumentation und Fehlerbehebung:
[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/) und Anhang B.
