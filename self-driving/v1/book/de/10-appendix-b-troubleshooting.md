# Anhang B. Fehlerbehebung und FAQ

Die häufigsten Probleme, nach Symptom geordnet. Die aktuelle Fassung findest du unter
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Suche an zwei Stellen nach Hinweisen:

- **Am ESP32.** Schließe ihn per USB an, öffne den Serial Monitor (serieller Monitor) der Arduino
  IDE mit 115200 Baud und drücke EN (Reset). Die Firmware gibt ihre Konfiguration, den
  Verbindungsfortschritt und Telemetrie aus (siehe B.9).
- **In ROS2.** Lies die Ausgabe in der Shell, in der du es gestartet hast.

## B.1 Wo du Hilfe bekommst

Wenn dein Problem in diesem Anhang nicht behandelt wird, frag:

- Im Support-Forum: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions).
- Auf dem [Discord-Server von Maker's Pet](https://discord.gg/3y2JKz5T25).

Gib dabei deine Serial-Monitor-Ausgabe, die vollständige ROS2-Ausgabe, den genauen
`docker run`-Befehl, dein System (Windows mit WSL, Ubuntu, eine virtuelle Maschine) und Fotos der
Verkabelung an. Bei Navigationsproblemen füge eine Bildschirmaufnahme von RViz und dem Terminal
sowie ein Handyvideo vom Roboter hinzu.

## B.2 Stromversorgung und Batterien

### Batterie angeschlossen, aber kein Strom

- Prüfe den Ein/Aus-Schalter der Platine.
- Prüfe, ob die Batteriekabel in den richtigen Schraubklemmen stecken und guten Kontakt haben. Miss
  die Spannung an den Stromanschlüssen der Platine.
- Prüfe die Polarität. **Verpolung zerstört die Platine.**
- Bewege die Batterien im Halter etwas hin und her. Miss jede Batterie und die Spannung an den
  Anschlüssen des Batteriehalters.
- Prüfe, ob die Power-LED des ESP32 bei eingeschaltetem Schalter leuchtet.

### Kann ich 18650-Li-Ion-Akkus statt 6×AA verwenden?

Die Platine BDC-30P ist für Alkalibatterien ausgelegt und hat **keine Schutzschaltung** für Akkus.
Wenn du sie trotzdem verwendest: Auf die 120-mm-Grundplatte passt ein Halter für zwei
18650-Zellen:

- Verwende **geschützte** Zellen in Reihe (Schutz vor Kurzschluss, Überstrom, Überladung,
  Tiefentladung usw.).
- Nimm die Zellen zum Laden heraus und lade sie in deinem eigenen Ladegerät.
- Der Roboter zieht dauerhaft bis zu etwa 3 A und in Spitzen etwa 5 A; der typische Verbrauch ist
  viel niedriger (siehe [Stromverbrauch](#power-consumption)).

Setze die hinteren Abstandshalter in die äußeren Reservelöcher der Grundplatte, befestige den
Batteriehalter-Anschlag hinter dem Akku mit zwei M3-Senkkopfschrauben und verwende den breiteren
LiDAR-Ring, der zu den Positionen der hinteren Abstandshalter passt.

!!! warning
    Die Verwendung von Akkus erfolgt auf eigene Gefahr.

!!! tip
    Wenn der 18650-Halter an die LiDAR-Abstandshalter stößt, vergleiche deinen Aufbau mit dem Foto
    des 18650-Umbaus in Kapitel 1: Die hinteren Abstandshalter kommen in die äußeren Reservelöcher
    der Grundplatte.

### Welche Batteriespannung treibt die Motoren an? (Vbat, Vmot, JP2)

Die Platine setzt die Batteriespannung (Vbat) auf die Motorspannung (Vmot) **hoch**, mit etwa 2 V
Reserve:

- Für 12 V Vmot (JP2 geschlossen, die Voreinstellung) muss Vbat etwa 6–10 V betragen. Ein 3S-LiPo
  (11.1 V) funktioniert nicht zuverlässig; nimm einen 2S-Akkupack (etwa 7.4 V).
- Für 24 V Vmot (JP2 offen) darf Vbat etwa 6–21 V betragen.

JP2 wählt die Vmot-Ausgangsspannung; es leitet nicht die rohe Batteriespannung an die Motoren
weiter.

### Stromverbrauch {: #power-consumption }

Gemessen mit einer 9-V-Batterie, der ESP32 per WLAN mit dem ROS2-PC verbunden (USB abgezogen), ein
LiDAR LDROBOT LD14P in Betrieb und zwei N20-Motoren mit 12 V, Firmware 0.8.0-iron:

| Zustand | Batteriestrom |
|---|---|
| Beide Motoren aus | etwa 240 mA |
| Beide Motoren voll an, frei drehend | etwa 430–450 mA |

## B.3 Motoren und Encoder

### Ein Motor dreht sich nicht oder verhält sich seltsam

Fang mit Mechanik und Verkabelung an:

- Achte darauf, dass die Lasche des Platinen-Abstandshalters keinen Motor berührt (siehe Abbildung).
  Ein blockierter Motor kann durchbrennen.
- Prüfe, ob der Schalter auf ON steht und die Batterien angeschlossen und frisch sind.
- **Prüfe die Motoranschlüsse doppelt**, das häufigste Problem:
    - Das Steckergehäuse des Motors kann nach oben von seinen Pins rutschen. Drück es wieder ganz
      nach unten.
    - Achte darauf, dass die Motorkabel in den richtigen Schraubklemmen stecken.
    - Ein Kabel in einer Schraubklemme kann abbrechen oder keinen Kontakt haben. Folge Kapitel 1 für
      zuverlässige Verbindungen.
- Prüfe die grüne LED an jedem Motor. Ist sie aus, hat der Encoder keinen Strom: Prüfe Batterie,
  Schalter und die Kabelverbindungen an beiden Enden.
- Halte Schmutz aus dem Getriebe fern; er kann die Zahnräder blockieren und den Motor durchbrennen
  lassen.
- Zieh die Motorschrauben nicht zu fest an. Verbogener Kunststoff (auch die Grundplatte) kann an den
  Zahnrädern oder der Encoderscheibe schleifen und den Motor durchbrennen lassen.
- Dreh vorsichtig am Magneten, um die Motorwelle zu drehen. Sie sollte sich frei drehen; wenn nicht, klemmt vielleicht der Motor oder sein Getriebe.
- Verbogene Encoder-Sensoren können das Encoderrad berühren. Biege sie zurück und prüfe, ob sich der
  Magnet frei dreht.

![Die Lasche des Abstandshalters darf den Motor nicht berühren, wie sie es hier tut.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

Dann teste: Starte die Fernsteuerung in ROS2 und drücke **W**, um die Motoren vorwärts drehen zu
lassen.

### Ein Motor bewegt sich überhaupt nicht

- Prüfe, ob Kabel den Encoder-Magneten blockieren.
- Prüfe, ob keiner der Motoren mechanisch blockiert ist.
- Prüfe, ob die Kabel M1 und M2 fest mit der Platine verbunden sind.
- Prüfe, ob die Batterien frisch sind.

### Ein Motor funktioniert, der andere nicht

Vertausche die beiden Motoren (siehe Kapitel 1). Wandert das Problem mit dem Motor, liegt es am
Motor oder seinem Kabel; bleibt es auf derselben Seite, prüfe die Platinenanschlüsse dieser Seite.

### Ein Motor dreht in eine Richtung mit voller Geschwindigkeit, egal was du befiehlst

Vorwärts, rückwärts und Stopp ergeben alle dasselbe.

- Vertausche die Encoder-Kabel ENCA und ENCB des Motors.
- Prüfe, ob beide Encoder-Kabel zuverlässig angeschlossen sind.

### Ein Motor dreht nur mit voller Geschwindigkeit, wechselt aber die Richtung

Wahrscheinlich hat ein Encoder-Kabel einen schlechten Kontakt, an der Platine oder am Motor.

### Beide Motoren drehen mit einer festen Geschwindigkeit, und wiederholtes Drücken einer Taste ändert nichts

Meist liegt es an der Motorverkabelung. Vertausche M+ und M− und/oder ENCA und ENCB
([Forum #63](https://github.com/makerspet/support/discussions/63)).

### Ein Motor dreht falsch herum, reagiert aber sonst richtig

Vertausche die Kabel ENCA und ENCB des Motors und dann seine Kabel M1 und M2.

### Ein Motor dreht ungleichmäßig

- Prüfe auf Wackelkontakte.
- Bei Motoren anderer Hersteller (nicht von Maker's Pet) musst du eventuell die PID-Koeffizienten
  des Motors in `config.yaml` anpassen.

### Motor ändert abrupt die Geschwindigkeit

Prüfe die Lötstellen auf der Encoderplatine des Motors und löte lose Bauteile nach.

![Ein schlecht gelöteter Hall-Sensor auf der N20-Encoderplatine.](yt:jNF1pKFe9b8@0:02)

### Ein Motor läuft beim Einschalten mit voller Geschwindigkeit, bevor das WLAN verbunden ist

Manche GPIOs des ESP32 für den Motortreiber sind beim Booten oder Reset undefiniert oder gehen auf
HIGH und lassen einen Motor mit voller Geschwindigkeit laufen, bis die Firmware übernimmt. Das ist
kein Verkabelungsfehler. Setze diese Pins ganz am Anfang von `setup()` mit
`digitalWrite(pin, LOW);` auf LOW.

### Mein Motor dreht nicht, ändert nicht die Geschwindigkeit oder hält nicht an (externer Motortreiber)

Mit einer separaten Motortreiberplatine steuert die Firmware die Eingänge IN1/IN2 des Treibers per
PWM an. TB6612FNG, DRV8871, DRV8833, DRV8835 und L298N funktionieren alle. Zwei Dinge sind nötig:

1. **Halte die Enable-Pins des Treibers auf HIGH**, sonst bewegt sich der Motor nicht. Bei einem
   TB6612FNG legst du PWMA, PWMB und STBY auf HIGH, bei einem L298N ENA und ENB (mit den Jumpern auf
   der Platine oder an 5 V). Verdrahte sie entweder fest auf HIGH oder füge `digitalWrite(PWMA, HIGH);`
   (und so weiter) am Anfang von `setup()` ein.
2. **Stelle den Treibertyp in `config.yaml` ein** (`IN1_IN2` für diese Treiber) und ordne die GPIOs
   jedes Motors zu. Wenn ein Rad falsch herum dreht oder nicht anhält, vertausche `in1`/`in2` dieses
   Motors oder seine Encoder-Pins `a`/`b`.

Siehe das [ausgearbeitete Beispiel für den TB6612FNG](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/),
den Schaltplan unten ([Forum #24](https://github.com/makerspet/support/discussions/24)) und die
[Referenz zur Konfigurationsdatei](https://blog.kaia.ai/kaiaai-configuration-file) (alle auf
Englisch). Wähle beliebige GPIOs im Rahmen der Einschränkungen des ESP32
([ESP32](https://makerspet.com/blog/esp32-gpio-limitations/),
[ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/)).
Ein so verdrahteter L298N funktioniert mit der unveränderten Firmware und `config.yaml`
([Forum #77](https://github.com/makerspet/support/discussions/77)).

![Verkabelung eines TB6612FNG mit einem 30-Pin-ESP32; die GPIO-Nummern sind ein Beispiel. Aus Forum #24.](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### Einen BLDC-Motor mit eingebautem Controller verwenden (ESC-Typ, FG-Ausgang)

Fünfadrige BLDC-Motoren vom "ESC-Typ" haben einen eingebauten Treiber, ein externer ESC ist also
nicht nötig. Setze in `config.yaml` `motor.driver.type: PWM_CW` und `motor.encoder.type: FG` und
ordne dann für jede Seite die GPIOs für FG, PWM und CW zu.

- FG meldet nur die Geschwindigkeit, nicht die Richtung; die Richtung folgt dem Eingang CW/CCW.
- Der PID-Regler braucht ungefähr 1000 PPR. Ein FG-Signal mit wenig PPR macht die Regelung bei
  niedriger Geschwindigkeit zappelig.

!!! warning
    Die Eingänge PWM und CW eines BLDC-Motors können intern auf 12 V oder 24 V hochgezogen sein, was
    den ESP32 beschädigt. Verwende einen Pegelwandler.

### Kann ich eine IMU (BNO055, MPU6050) statt der Rad-Encoder verwenden?

Nein. Es gibt keine eingebaute IMU-Unterstützung, und der PID-Regler der Motoren braucht Encoder, um
die Drehzahl zu regeln. Du kannst ohne Odometrie kartieren und navigieren (eine Option in
`navigation.yaml`), aber nicht ohne Encoder. IMU-Daten zu streamen ist möglich, aber nicht trivial:
Die WLAN/UDP-Verbindung verliert einige der hochfrequenten IMU-Pakete.

## B.4 Arduino IDE: kompilieren und hochladen

### Kompilieren scheitert mit "This code runs on ESP32"

```
aiaai-esp32:16:4: error: #error This code runs on ESP32
   #error This code runs on ESP32
    ^~~~~
In file included from /home/ilia/Arduino/kaiaai-esp32/kaiaai-esp32.ino:19:0:
robot_config.h:16:10: fatal error: SPIFFS.h: No such file or directory
 #include <SPIFFS.h>
          ^~~~~~~~~~
compilation terminated.
exit status 1
#error This code runs on ESP32
```

Wähle dein Board unter **Tools → Board → ESP32 Arduino** (meist ESP32 Dev Module). Wenn ESP32
Arduino nicht aufgeführt ist, füge das ESP32-Board-Paket von Espressif hinzu (Kapitel 2 und 8).

### Welche Version des ESP32-Board-Pakets soll ich verwenden?

Nimm **2.0.17**.

- Nicht 2.0.15: Dort ist HardwareSerial kaputt, sodass der LiDAR keine Daten liefert. Nimm 2.0.16
  oder neuer.
- Nicht 3.x: Dort fehlen `ledcAttachPin` und `ledcSetup`, sodass die Firmware nicht kompiliert.

### "use of deleted function MotorController()" oder "ledcAttachPin was not declared"

Der Library Manager der Arduino IDE 2.x kann die Bibliotheken MotorController und PID der Firmware
stillschweigend durch gleichnamige ersetzen. Kopiere die Bibliotheken der Firmware zurück in deinen
Arduino-Bibliotheksordner und benenne sie um (zum Beispiel `MotorController_kaia`).

Die `#include`-Zeilen des Sketches musst du nicht ändern: Arduino findet Bibliotheken anhand ihrer
Header-Dateien, nicht anhand der Ordnernamen. Alternativ installierst du die Arduino IDE komplett
neu und installierst keine Bibliotheken von Drittanbietern; verwende nur die, die der Firmware
beiliegen.

### Upload scheitert mit "Failed to connect to ESP32: No serial data received"

Der Upload bleibt bei `Connecting......` stehen:

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

Versuche es erneut und halte, sobald `Connecting...` erscheint, die **BOOT**-Taste des ESP32 3–5
Sekunden lang gedrückt und lass sie dann los. Dasselbe gilt für den Upload der Sketch-Daten
(SPIFFS). Manche Boards brauchen BOOT überhaupt nicht.

### Upload scheitert unter Ubuntu: "No module named 'serial'"

```
Traceback (most recent call last):
  File "/home/ilia/.arduino15/packages/esp32/tools/esptool_py/4.5.1/esptool.py", line 31, in <module>
    import esptool
  ...
  File "/home/ilia/.arduino15/packages/esp32/tools/esptool_py/4.5.1/esptool/loader.py", line 30, in <module>
    import serial
ModuleNotFoundError: No module named 'serial'
exit status 1
Error compiling for board ESP32 Dev Module.
```

Installiere pyserial (Kapitel 8):

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### Die Arduino IDE erkennt den COM-Port des ESP32 nicht

- Achte darauf, dass der ESP32 Strom hat und seine Power-LED leuchtet.
- Probiere ein anderes USB-Kabel. Manche sind **reine Ladekabel** ohne Datenleitungen.
- Der USB-Seriell-Chip des ESP32 kann defekt sein. Probiere den ESP32 an einem anderen PC und einen
  anderen ESP32 an deinem.

### SPIFFS-Upload scheitert: "No port specified" oder "Could not open COM3"

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

Starte die Arduino IDE neu und versuche es erneut.

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- **Schließe den Serial Monitor**, die häufigste Ursache; er belegt den Port.
- Achte darauf, dass der ESP32 angeschlossen ist und sein serieller USB-Port funktioniert.
- Probiere einen anderen PC oder einen anderen ESP32.

### SPIFFS-Upload scheitert: "SPIFFS_write error(-10010)"

```
SPIFFS_write error(-10010): unknown
error adding file!
```

Ein Dateiname im Ordner `data` des Sketches ist zu lang. Halte Namen bei höchstens 30 Zeichen.

### SPIFFS-Upload scheitert: "This chip is ESP32-S3 not ESP32"

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

Wähle in der Arduino IDE das richtige Board.

### Der Befehl für den SPIFFS-Upload erscheint nicht in der Arduino IDE 2.x

Die Arduino IDE 2.x braucht ein separates Plugin für den SPIFFS-Upload (Kapitel 2): Kopiere alles
aus dem Ordner `.arduinoIDE` des Plugins nach `C:\Users\<your user name>\.arduinoIDE\plugins\` und
starte die IDE neu. Wenn der Befehl dann immer noch nicht erscheint, installiere die Arduino IDE
1.8.19 mit ihrem SPIFFS-Plugin parallel zu 2.x
([Forum #87](https://github.com/makerspet/support/discussions/87)).

### SPIFFS-Upload scheitert unter Ubuntu ohne Grund

Das Plugin baut das Image, scheint den Upload gar nicht zu versuchen und scheitert:

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

Lade die Sketch-Daten stattdessen von einem Windows-PC hoch. Ein Bastler hatte das jedes Mal mit der
Arduino IDE 1.8.19 unter Ubuntu 24.04; die Arduino IDE 2.x unter Windows funktionierte
([Forum #70](https://github.com/makerspet/support/discussions/70)).

### Der Serial Monitor zeigt Zeichensalat

- Stelle den Serial Monitor auf 115200 Baud.
- Drücke die Taste EN (Reset) des ESP32. Zeichensalat erscheint oft direkt nach einem
  Firmware-Upload.

### Welche ESP32-Boards werden unterstützt?

ESP32, ESP32-S3 und ESP32-E. Für jedes gibt es eine passende Konfigurationsdatei im
[Ordner data](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data) der Firmware. Die
Platine des Kits verwendet die Standarddatei
[`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml).

!!! warning
    Eine ESP32-S3-Konfiguration auf einem normalen ESP32 (oder umgekehrt) kann dazu führen, dass
    das Board immer wieder im WLAN-Einrichtungsmodus (AP) startet: Die Konfigurationen verwenden
    einen anderen GPIO für die Reset-Taste, sodass die Taste dauerhaft gedrückt erscheint.

## B.5 WLAN und die Verbindung zum ROS2-PC

### Was dir die Aktivitäts-LED des ESP32 sagt

| LED | Bedeutung |
|---|---|
| Leuchtet dauerhaft | AP-Modus: Der ESP32 betreibt für die Einrichtung seinen eigenen WLAN-Hotspot `KAIA.AI` |
| Blinkt langsam, einmal pro Sekunde | Verbindet sich mit deinem WLAN |
| Blinkt sehr langsam, alle 20 Sekunden einmal | Mit dem WLAN verbunden, verbindet sich mit dem ROS2-PC |
| Blinkt schnell | Mit dem ROS2-PC verbunden |

### Die WLAN-Konfiguration zurücksetzen

So gibst du WLAN-Name und Passwort oder die IP-Adresse deines PCs neu ein:

1. Versorge den ESP32 mit Strom (USB oder Batterie).
2. Drücke die Reset-Taste (EN) des ESP32.
3. Halte innerhalb einer Sekunde BOOT gedrückt. Die LED blinkt sehr schnell.
4. Halte BOOT weiter gedrückt, bis die LED dauerhaft leuchtet.
5. Lass BOOT los. Der ESP32 startet im AP-Modus (WLAN-Konfiguration) neu.
6. Verbinde dein Handy oder deinen PC mit dem WLAN `KAIA.AI`, öffne `http://192.168.4.1`, gib
   deine Einstellungen ein und klicke auf **Connect**. Connect speichert die Einstellungen und
   startet den ESP32 neu; eine Schaltfläche zum Speichern gibt es nicht.

!!! tip
    Solange du mit `KAIA.AI` verbunden bist, kannst du unter `http://192.168.4.1/network.yaml`
    (WLAN-Einstellungen) und `http://192.168.4.1/config.yaml` (Platinenkonfiguration) nachsehen, was
    der ESP32 gespeichert hat ([Forum #93](https://github.com/makerspet/support/discussions/93)).

### Der ESP32 verbindet sich nicht mit dem WLAN

- Prüfe den WLAN-Namen und das Passwort, die du eingegeben hast.
- Dein WLAN muss **2.4 GHz** haben; der ESP32 unterstützt kein 5 GHz.
- Drücke die Reset-Taste (EN) des ESP32. Das hilft oft, wenn das WLAN richtig konfiguriert ist.
- Achte darauf, dass du die richtige `config.yaml` für deine Platine hochgeladen hast (siehe den
  nächsten Eintrag).
- Setze die WLAN-Konfiguration zurück (siehe oben) und gib deine Einstellungen erneut ein.

### Der ESP32 startet immer die WLAN-Einrichtung: "BOOT button pressed"

Der ESP32 verbindet sich nie mit deinem WLAN. Stattdessen zeigt der Serial Monitor bei jedem Start
die BOOT-Taste als gedrückt an, und der ESP32 startet seinen Einrichtungs-Hotspot `KAIA.AI`, obwohl
du die Taste gar nicht berührst:

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

Die BOOT-Taste ist so gut wie sicher in Ordnung. In den Sketch-Daten steckt die falsche
`config.yaml` für deine Platine. Die von der Firmware unterstützten Platinen verwenden
unterschiedliche GPIO-Pins für die BOOT-Taste. Eine Konfiguration für eine andere Platine verweist
auf einen Pin, den deine Platine nicht nutzt, und die Firmware liest diesen Pin als gedrückte Taste.

Lade zur Behebung die Konfiguration, die zu deiner Platine passt, als Sketch-Daten hoch
(Kapitel 3). Für die Treiberplatine Maker's Pet BDC-30P des Kits mit dem 30-Pin-Modul Maker's Pet
ESP32-E ist das die Standarddatei
[`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml).

### Der ESP32 verbindet sich mit dem WLAN, aber nicht mit dem ROS2-PC

Der Serial Monitor zeigt immer wieder `Connecting to Micro-ROS agent ...` ohne `success`.

- Achte darauf, dass der Container `kaiaai/kaiaai:iron` läuft und du darin
  `ros2 launch kaiaai_bringup physical.launch.py` gestartet hast.
- Achte darauf, dass Roboter und PC im selben lokalen WLAN-Netz sind.
- WLANs in Cafés, Restaurants und Universitäten verhindern oft, dass Geräte miteinander sprechen
  ("Client Isolation"). Teste mit einem Handy-Hotspot
  ([Forum #69](https://github.com/makerspet/support/discussions/69)).
- Achte darauf, dass die Firewall deines PCs eingehende lokale Verbindungen zulässt.
- Versuche, deinen Virenscanner zu deaktivieren. (Avast blockiert diese Ports seit Dezember 2025.)
- Prüfe, ob sich die IP-Adresse deines PCs geändert hat. Wenn ja, setze die WLAN-Konfiguration
  zurück und gib die neue Adresse ein.

- Als letzten Ausweg bindest du die veröffentlichten Ports im Befehl `docker run` an die
  IPv4-Adresse deines PCs. Das hat einem Windows-Nutzer geholfen, der den Roboter anpingen konnte
  ([Forum #93](https://github.com/makerspet/support/discussions/93)):

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### Häufige CRC-Fehler oder "message(s) lost"

Häufige Zeilen `RESULT_CRC_ERROR` und `N message(s) lost` in der ROS2-Ausgabe (und Hänger mit
"queue full" in RViz) bedeuten fast immer verlorene WLAN-Pakete, keinen Fehler des LiDAR.

- Halte Roboter und PC nah am WLAN-Router.
- Verwende ein eigenes 2.4-GHz-Netz und vermeide starke WLAN-Nutzung, solange der Roboter läuft:
  Videostreaming, große Downloads, Cloud-Synchronisierung (zum Beispiel OneDrive).
- Prüfe, ob dem PC CPU oder Arbeitsspeicher ausgehen und ob die Batterie schwach ist.
- Halte die Leiterplattenantenne des ESP32 oben und unten ein paar Zentimeter frei von Kupfer und
  anderen Platinen, mit dem Antennen-/USB-Ende nach außen. Klemme den ESP32 nicht zwischen LiDAR und
  Hauptplatine ein. Nimm lieber ein Modul, dessen Antenne über den Platinenrand hinausragt.
- Wenn es nur bei einem Roboter auftritt, probiere einen ESP32, von dem du weißt, dass er
  funktioniert. Manche Module senden schlecht
  ([Forum #47](https://github.com/makerspet/support/discussions/47)).

### Micro-ROS-Fehler im Serial Monitor

```
rmw_uros_sync_session() error 1
OK
UTC time Thu Jan  1 00:00:06 1970
rclc_node_init_default(pet) error 1
addROSParams() error 1
...
rclc_executor_spin_some() error 1
rcl_publish(telem_msg) error 300
rclc_executor_spin_some() error 1
...
```

Drücke die Reset-Taste (EN) des ESP32.

## B.6 Docker und ROS2 auf dem PC

### `docker run` oder `docker pull` scheitert: "error during connect"

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

Die Docker-Engine läuft nicht. Starte Docker Desktop und versuche es erneut.

### `docker run` scheitert: "Ports are not available"

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

Starte deinen Windows-PC neu.

### `docker run` scheitert: container name "/makerspet" is already in use

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

Vom letzten Mal läuft noch ein Container `makerspet`. Stoppe ihn und führe `docker run` erneut aus:

```
docker container stop makerspet
```

Um das zu vermeiden, beende am Ende alle Shells des Containers, statt nur das PowerShell-Fenster zu
schließen.

### RViz oder eine andere GUI startet nicht: "could not connect to display"

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

Unter Windows startest du den X-Server, bevor du eine GUI startest. Unter Ubuntu prüfst du, ob du
den `docker run`-Befehl für Ubuntu (Kapitel 8) verwendet hast und nicht den für Windows.

### X11 will nicht funktionieren: die GUIs stattdessen per VNC ansehen

Verwende VNC (zum Beispiel statt XQuartz auf einem Mac); TigerVNC und Xfce sind im Image enthalten.
Starte den Container und den VNC-Server und verbinde dann einen VNC-Viewer mit `localhost:5901`:

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### Ein ROS2-Befehl beendet sich auch nach Ctrl-C nicht

Liste aus einem anderen Bash-Fenster im Container die Prozesse mit `ps -al` auf und beende die
hängenden Prozesse `ros2` und `python3` mit `kill` über ihre PID (hier 334 und 272):

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### Die Installation von WSL2 unter Windows scheitert

Folge Microsofts [Anleitung zur Installation von WSL](https://learn.microsoft.com/en-us/windows/wsl/install)
und der [Seite zur Fehlerbehebung bei WSL](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting).
Als letzten Ausweg führst du Ubuntu in einer virtuellen Maschine aus (Anhang A); ROS2 wird dann
träge.

### Wie behalte ich meine Änderungen, wenn ich den Container neu starte?

Ein frischer Container aus dem Image verliert die Änderungen, die du im alten gemacht hast.
Committe den laufenden Container in das Image; um es außerhalb deines PCs zu sichern, pushe es in
dein eigenes Docker-Hub-Repository:

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

Für das Jazzy-Image verwendest du `kaiaai/kaiaai:jazzy`.

!!! warning
    Committe oder veröffentliche kein Image, das Geheimnisse enthält, etwa deine WLAN-Zugangsdaten.


### Mehrere Roboter von einem PC aus betreiben

Am einfachsten: ein Docker-Container pro Roboter, jeder mit eigenem `--name` und eigenem UDP-Port
auf dem Host. Richte die WLAN-Konfiguration jedes Roboters auf seinen Port aus:

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

Für echte Namespaces der Topics bearbeitest du die YAML-Dateien in
`/ros_ws/src/makerspet_mini/config` (zum Beispiel
[`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml)) im Stil
von Turtlebot3. Mit dem Jazzy-Image bekommt jeder Container sein eigenes Netzwerk, daher ist kein
`--ipc=host` nötig.

### Die ROS2-Seite auf einem Raspberry Pi (ARM64) betreiben

Das Docker-Image gibt es nur für x86-64. Auf einem ARM64-Board wie einem Raspberry Pi installierst
du ROS2 daher nativ:

1. Installiere Ubuntu 22.04 auf dem Pi.
2. Installiere ROS2 Iron mit
   [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh)
   (oder nach der offiziellen Anleitung für ROS2 Iron unter Ubuntu).
3. Installiere die Kaia.ai-Erweiterungen mit
   [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh).

Für ROS2 Jazzy nimmst du Ubuntu 24.04 mit
[`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh)
und [`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh).

!!! note
    Der Roboter aus dem Kit hat keinen Raspberry Pi an Bord; der Pi ersetzt nur den PC.

## B.7 LiDAR

Prüfe der Reihe nach: Der LiDAR dreht sich, der ESP32 empfängt seine Daten, die Daten kommen in
ROS2 an.

### Der LiDAR dreht sich nicht

Der LiDAR sollte sich zu drehen beginnen, sobald der Roboter mit dem ROS2-PC verbunden ist. Wenn
nicht:

- Prüfe die Verkabelung des LiDAR.
- Prüfe, ob dein Modell in der [Liste der unterstützten LiDAR-Modelle](https://github.com/kaiaai/kaiaai)
  steht.
- Achte darauf, dass Firmware und ROS2 beide für dein Modell konfiguriert sind (siehe unten). Beide
  sind standardmäßig auf den LDROBOT LD14P eingestellt.

### Prüfen, ob der ESP32 LiDAR-Daten empfängt

Beobachte bei drehendem LiDAR die Telemetrie im Serial Monitor. **LiDAR RPM darf nicht null sein:**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

`LiDAR RPM 0.00` bedeutet, dass der ESP32 keine LiDAR-Daten bekommt. Prüfe die Verkabelung und die
Modellkonfiguration.

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    Ähnlich aussehende Modelle sind nicht unbedingt kompatibel. Ein Bastler mit einem LDROBOT LD14
    (nicht LD14P) sah `LiDAR RPM 0.00` und keinen Scan in RViz; ein LD14P löste das Problem
    ([Forum #62](https://github.com/makerspet/support/discussions/62)).

### Prüfen, ob die LiDAR-Daten in ROS2 ankommen

Starte RViz:

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

Du solltest live LiDAR-Punkte sehen. Wenn nicht, lies die Ausgabe im ROS2-Terminal:

- Prüfe das ausgegebene LiDAR-Modell (`LDS model ...`). Wenn es nicht deins ist, ist die ROS2-Seite
  falsch konfiguriert (siehe unten).
- Achte auf CRC-Fehler und Zeilen mit "message(s) lost". Ein unzuverlässiges WLAN verursacht sie
  (B.5), aber auch ein falsches LiDAR-Modell in der ROS2-Konfiguration.

![Das erwartete LiDAR-Modell wird ausgegeben; "message(s) lost" bedeutet verlorene WLAN-Pakete. Aus Forum #25.](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### Einen anderen LiDAR als den LD14P verwenden

Ändere das Modell an **zwei** Stellen:

1. **In der Firmware.** Kommentiere im Abschnitt `lidar:` von `config.yaml` alle `model:`-Zeilen
   außer deiner aus und lade dann die Sketch-Daten erneut hoch. Beim Booten sollte der Serial
   Monitor `LIDAR model` und dein Modell ausgeben.
2. **In ROS2.** Setze im Container `lidar_model` in `/ros_ws/src/makerspet_mini/config/telem.yaml`
   (zum Beispiel `3IROBOTIX-DELTA-2G`). Committe den Container, um die Änderung zu behalten (B.6).

([Forum #25](https://github.com/makerspet/support/discussions/25).) Anleitungen zur Verkabelung (auf
Englisch):

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![Delta-2G am LiDAR-Anschluss der BDC-30P. Aus Forum #25.](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![Pinbelegung des LDS02RR-Steckers. Aus Forum #45.](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    Der TX-Ausgang des Delta-2G liefert 5 V, nicht 3.3 V. Du kannst einen Widerstand (100 Ω bis
    10 kΩ) in Reihe mit TX schalten ([Forum #25](https://github.com/makerspet/support/discussions/25)).

### Günstigerer Eigenbau-Adapter für den LDS02RR

Wenn der Versand des offiziellen LDS02RR-Adapters zu teuer ist, treibe den LiDAR-Motor mit einem
TB6612FNG an, verdrahtet nach dem
[Schaltplan LDS02RR-ADPT-V030](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf).
Wo der Stecker sitzt, siehst du auf den Produktfotos (und in der Pinbelegung oben, aus
[Forum #45](https://github.com/makerspet/support/discussions/45)), du musst das Gehäuse also nicht
öffnen. Die Fertigungsdateien (CAM/CPL) des Adapters werden nicht mehr veröffentlicht.

### Welche ESP32-Pins für den LiDAR-UART? (ESP32-S3, WROVER)

- **ESP32-S3:** Hardware-Serial-Port 1 an GPIO17 (TX) und GPIO18 (RX).
- **ESP32-WROVER:** GPIO16 und GPIO17 sind für PSRAM reserviert. Lege TX/RX des LiDAR auf
  GPIO32/33.

Wenn der LiDAR abschaltet, bevor er seine Drehzahl erreicht (ein RPM-Fehler des Motors), erhöhe
`scan_rpm_err_thresh`, damit er Zeit zum Hochlaufen hat.

## B.8 Kartierung und Navigation

### Bereite zuerst deine Umgebung vor

- Decke Objekte ab (zum Beispiel mit Karton), die der LiDAR nicht erkennen kann: schwarze (nicht
  reflektierende) und durchsichtige Objekte, Objekte unterhalb der Laserebene, sehr dünne Objekte
  wie feines, weitmaschiges Gitter, Spiegel und stark reflektierende Objekte sowie Objekte, die von
  Licht mit viel Nahinfrarot beleuchtet werden (Sonnenlicht, Glühbirnen).
- Der Roboter kann nicht über dicken Teppich oder Schwellen fahren, die höher als etwa 5 mm (1/5″)
  sind.
- Halte die Szene beim Kartieren unverändert; öffne oder schließe keine Türen.
- Räum auf und lass viel Platz zwischen Hindernissen.
- Sperre Rampen ab. Geneigter Boden kippt die Laserebene des LiDAR und bringt die Karte
  durcheinander.

### Fehler "Goal Failed"

Der Roboter findet keinen sicheren Weg, meist weil Hindernisse zu dicht beieinander stehen. Er lehnt
einen Weg ab, der zu nah an einem Hindernis vorbeiführt, auch wenn er es nicht berührt.

- Sorge für eine saubere Karte.
- Entferne Hindernisse und lass zwischen den übrigen viel Platz.

![Eine saubere Karte.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Auch ein langsamer PC kann die Navigation scheitern lassen. Fehler wie
`Transform data too old when converting from odom to map` bedeuten, dass die Verarbeitung der
Odometrie zu lange gedauert hat. Schließe rechenintensive Programme oder verwende einen schnelleren
PC.

Geschwindigkeit, Inflation Radius (wie viel Abstand der Roboter zu Hindernissen hält) und weitere
Einstellungen stehen im Container in `/ros_ws/src/makerspet_mini/config/navigation.yaml`
([auf GitHub](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml)). Zum
Feinabstimmen suche nach "ROS2 Nav2 tuning"; wenn du bessere Werte findest, teile sie bitte im
Forum.

!!! note
    Wenn du die Größe des Roboters geändert hast (dein eigener Aufbau), passe sie in der
    `config.yaml` der Firmware, in der URDF und eventuell in `navigation.yaml` an
    ([Forum #60](https://github.com/makerspet/support/discussions/60)).

### Die Karte ist schief oder verzerrt

Kartiere langsam, sowohl beim Geradeausfahren als auch beim Drehen; schnelle Bewegungen lassen SLAM
die Karte stark verzerren. Prüfe zuerst die Sensoren mit
`ros2 launch kaiaai_bringup monitor_robot.launch.py` und kartiere dann, indem du per
Fernsteuerung fährst. Beginne mit einem einfachen Raum (ein Hindernis in der Mitte).

Wenn sich die Karte gerade dann verzerrt, wenn sich der Roboter bewegt, prüfe auch die
Encoder-Kalibrierung (nächster Abschnitt).

### Die Karte verzerrt sich, oder der Roboter fährt aus der Karte heraus (Encoder-Kalibrierung)

Die tatsächliche Radgeschwindigkeit stimmt wahrscheinlich nicht mit der befohlenen überein, meist
weil der Encoder-PPR-Wert (Impulse pro Umdrehung) in `config.yaml` falsch ist.

1. Lies die aktuellen Werte aus:

        ros2 param get /pet motor.encoder.ppr

    Ebenfalls nützlich: `motor.left.encoder.now`, `motor.right.encoder.now`, `motor.left.rpm.now`,
    `motor.right.rpm.now`, `base.wheel.diameter` und `base.wheel.track`.

2. Zähle die Encoder-Ticks über eine volle Radumdrehung und teile durch 4. Die Firmware
   multipliziert den konfigurierten PPR-Wert für die Quadratur-Flanken mit 4, gib also den
   einfachen Wert ein.
3. Stelle den richtigen PPR-Wert und eine Max RPM ein, die der Motor tatsächlich erreichen kann, und
   lade dann die Sketch-Daten erneut hoch.


### Scan oder Karte rutschen seitlich weg, wenn der Roboter geradeaus fährt

Wenn Scan oder Karte beim Geradeausfahren mit dem Roboter mitrutschen, Drehungen aber richtig
aussehen (und die Odometrie kalibriert ist), ist der LiDAR gegenüber seinem URDF-Frame verdreht
montiert. Füge den passenden Yaw-Versatz zum `rpy` des Laser-Joints hinzu; für einen um 180 Grad
verdreht montierten LiDAR addierst du 3.14 rad.

### Der Roboter fährt bei der Navigation zu langsam

Die Geschwindigkeit bei der Navigation bestimmt der Nav2-Controller, nicht die Fernsteuerung. In
`navigation.yaml`, Abschnitt `controller_server`, unter `FollowPath`:

- `max_vel_x`: Höchstgeschwindigkeit vorwärts in m/s (Voreinstellung 0.22), der wichtigste Wert.
  Erhöhe ihn schrittweise, zum Beispiel auf 0.30, und setze `max_speed_xy` auf denselben Wert.
- `max_vel_theta`: höchste Drehgeschwindigkeit in rad/s (Voreinstellung 1.0).
- `acc_lim_x` und `acc_lim_theta`: Erhöhe diese optional, um die Zielgeschwindigkeit schneller zu
  erreichen.

[`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml)
gibt als Grenze des Antriebs `max_lin_vel: 0.4` m/s und `max_ang_vel: 7.72` rad/s an (für den
200-RPM-Motor, auf 90% reduziert), halte `max_vel_x` also deutlich unter 0.4. Höhere
Geschwindigkeit lässt dem Planer weniger Zeit zu reagieren, also erhöhe die Werte in kleinen
Schritten und teste.

Starte die Navigation nach dem Bearbeiten neu. Um die Änderung zu behalten, committe den Container
mit dem Tag des Images, das du verwendest:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### Der Roboter macht ein klopfendes Geräusch

Wenn du die Teile im 3D-Druck hergestellt hast, stelle in deinem Slicer für die Stützrolle
**Seam Position** auf **Random**, sonst kann die Naht sie klopfen lassen. Mach dasselbe für die
Räder, sonst kann der Roboter leicht wackeln (Anhang D).

## B.9 Referenzausgaben im Serial Monitor

### Normaler Start: mit dem WLAN und dem ROS2-PC verbunden

Ein funktionierender Roboter nach einem Reset (Zeilen des Boot-ROM weggelassen):

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
Board model BDC-30P, version v1.1.0, manufacturer makerspet.com
LIDAR model LDROBOT LD14P
LIDAR RX buffer size 1024, baud rate 230400
Battery ADC attenuation 7.00, voltage 0.99V
Motor driver type IN1_IN2; motor encoder type AB_QUAD
Motor Max RPM 180.00; encoder PPR 1035.00 TPR 4140.00

Connecting to WiFi NETGEAR48 ... connected, IP 192.168.1.5
Connecting to Micro-ROS agent 192.168.1.113 ... success
Syncing time ... OK
UTC time Tue Feb 11 23:02:53 2025
micro-ROS client key 0xDD9181CC; ROS2 node /pet
Micro-ROS initialized
LiDAR info Model: LDROBOT LD14P
startLIDAR() result: OK

Telem avg 106 max 5667ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

Diese Ausgabe entstand mit USB-Stromversorgung bei ausgeschalteter Batterie, daher etwa 1 V und
LiDAR RPM null. Mit eingeschalteter Batterie erwarte deine Batteriespannung und eine LiDAR RPM
ungleich null (B.7).

Wo die Ausgabe stehen bleibt, zeigt dir, wo du suchen musst:

- Bleibt bei `Setting up WiFi KAIA.AI; browse to http://192.168.4.1` stehen: WLAN-Einrichtungsmodus.
  Verbinde dich mit `KAIA.AI` und konfiguriere ihn (B.5).
- Wiederholt `Connecting to WiFi ...`: siehe "Der ESP32 verbindet sich nicht mit dem WLAN" (B.5).
- Wiederholt `Connecting to Micro-ROS agent ...`: siehe "Der ESP32 verbindet sich mit dem WLAN,
  aber nicht mit dem ROS2-PC" (B.5).

### Firmware hochgeladen, aber keine Sketch-Daten

Der ESP32-E des Kits gibt aus:

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

Lade die Sketch-Daten hoch (Kapitel 3).
