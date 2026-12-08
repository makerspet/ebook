# Bijlage B. Problemen oplossen en veelgestelde vragen

De meest voorkomende problemen, per symptoom. De nieuwste versie staat op
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Zoek op twee plekken naar aanwijzingen:

- **De ESP32.** Sluit hem aan via USB, open de Serial Monitor (seriële monitor) van Arduino op
  115200 baud en druk op EN (reset). De firmware toont zijn configuratie, de voortgang van de
  verbinding en telemetrie (zie B.9).
- **ROS2.** Lees de uitvoer in de shell waarin je het hebt gestart.

## B.1 Waar je hulp vindt

Staat je probleem niet in deze bijlage, stel je vraag dan:

- Op het supportforum: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions).
- Op de [Discord-server van Maker's Pet](https://discord.gg/3y2JKz5T25).

Voeg je Serial Monitor-uitvoer toe, de volledige ROS2-uitvoer, het exacte `docker run`-commando, je
systeem (Windows met WSL, Ubuntu, een virtuele machine) en foto's van de bedrading. Voeg bij
navigatieproblemen een schermopname van RViz en de terminal toe, plus een telefoonvideo van de
robot.

## B.2 Voeding en batterijen

### Batterij aangesloten, maar geen stroom

- Controleer de ON/OFF-schakelaar van het board.
- Controleer of de batterijdraden in de juiste schroefklemmen zitten en goed contact maken. Meet de
  spanning op de voedingsklemmen van het board.
- Controleer de polariteit. **Omgekeerde polariteit brandt het board door.**
- Wiebel de batterijen in de houder. Meet elke batterij en de spanning op de klemmen van de houder.
- Controleer of de voedings-LED van de ESP32 brandt als de schakelaar op ON staat.

### Kan ik 18650 Li-ion-accu's gebruiken in plaats van 6×AA?

Het BDC-30P-board is ontworpen voor alkalinebatterijen en heeft **geen ingebouwde beveiliging**
voor oplaadbare cellen. Gebruik je ze toch, dan past op de basis van 120 mm een 18650-houder voor
2 cellen:

- Gebruik **beveiligde** cellen in serie (tegen kortsluiting, overstroom, overladen, diepontladen
  enzovoort).
- Haal de cellen eruit om ze in je eigen lader op te laden.
- De robot trekt tot ongeveer 3 A continu en ongeveer 5 A piek; het gewone verbruik is veel lager
  (zie [Stroomverbruik](#power-consumption)).

Monteer de achterste afstandsbussen in de buitenste reservegaten van de basis, zet de aanslag van
de accuhouder achter de accu vast met twee verzonken M3-schroeven en gebruik de bredere LiDAR-ring
die past bij de posities van de achterste afstandsbussen.

!!! warning
    Oplaadbare accu's gebruik je op eigen risico.

!!! tip
    Raakt de 18650-houder de afstandsbussen van de LiDAR, vergelijk de montage dan met de foto van
    de 18650-ombouw in hoofdstuk 1: de achterste afstandsbussen horen in de buitenste reservegaten
    van de basis.

### Welke batterijspanning drijft de motoren aan? (Vbat, Vmot, JP2)

Het board zet de batterijspanning (Vbat) **omhoog** naar de motorspanning (Vmot), met ongeveer 2 V
marge:

- Voor 12 V Vmot (JP2 gesloten, de standaard) moet Vbat ongeveer 6–10 V zijn. Een 3S-LiPo
  (11.1 V) werkt niet betrouwbaar; gebruik een 2S-pack (ongeveer 7.4 V).
- Voor 24 V Vmot (JP2 open) mag Vbat ongeveer 6–21 V zijn.

JP2 kiest de Vmot-uitgang; het geeft geen ruwe batterijspanning door aan de motoren.

### Stroomverbruik {: #power-consumption }

Gemeten met een batterij van 9 V, de ESP32 via wifi verbonden met de ROS2-pc (USB losgekoppeld), een
draaiende LDROBOT LD14P-LiDAR en twee N20-motoren van 12 V, firmware 0.8.0-iron:

| Situatie | Batterijstroom |
|---|---|
| Beide motoren uit | ongeveer 240 mA |
| Beide motoren vol aan, vrij draaiend | ongeveer 430–450 mA |

## B.3 Motoren en encoders

### Een motor draait niet of gedraagt zich vreemd

Begin bij de mechaniek en de bedrading:

- Zorg dat het lipje van de afstandsbus van het board geen motor raakt (zie de afbeelding). Een
  geblokkeerde motor kan doorbranden.
- Controleer of de schakelaar op ON staat en de batterijen aangesloten en vers zijn.
- **Controleer de motoraansluitingen nog eens goed**, het meest voorkomende probleem:
    - De connectorbehuizing van de motor kan omhoog en van zijn pinnen schuiven. Druk hem weer
      helemaal omlaag.
    - Zorg dat de motordraden naar de juiste schroefklemmen gaan.
    - Een draad in een schroefklem kan afbreken of geen contact maken. Volg hoofdstuk 1 voor
      betrouwbare verbindingen.
- Controleer de groene LED op elke motor. Uit betekent dat de encoder geen stroom krijgt:
  controleer de batterij, de schakelaar en de kabelaansluitingen aan beide kanten.
- Houd vuil uit de tandwielkast; het kan de tandwielen laten vastlopen en de motor doen
  doorbranden.
- Draai de motorschroeven niet te vast. Verbogen plastic (ook de basis) kan de tandwielen of de
  encoderschijf raken en de motor doen doorbranden.
- Draai voorzichtig aan de magneet om de motoras te laten draaien. Die hoort vrij te draaien; doet hij dat niet, dan zit de motor of zijn tandwielkast mogelijk vast.
- Verbogen encodersensoren kunnen het encoderwiel raken. Buig ze terug en controleer of de magneet
  vrij draait.

![Het lipje van de afstandsbus mag de motor niet raken, zoals hier wel gebeurt.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

Test daarna: start teleop in ROS2 en druk op **W** om de motoren vooruit te laten draaien.

### Een motor beweegt helemaal niet

- Controleer of er kabels tegen de encodermagneet zitten.
- Controleer of geen van beide motoren mechanisch geblokkeerd is.
- Controleer of de draden van M1 en M2 stevig op het board aangesloten zijn.
- Controleer of de batterijen vers zijn.

### Eén motor werkt, de andere niet

Verwissel de twee motoren (zie hoofdstuk 1). Verhuist het probleem mee met de motor, dan ligt het
aan de motor of zijn kabel; blijft het aan dezelfde kant, controleer dan de aansluitingen op het
board aan die kant.

### Een motor draait op volle snelheid in één richting, wat je ook commandeert

Vooruit, achteruit en stoppen geven allemaal hetzelfde resultaat.

- Verwissel de encoderdraden ENCA en ENCB van de motor.
- Controleer of beide encoderdraden betrouwbaar aangesloten zijn.

### Een motor draait alleen op volle snelheid, maar verandert wel van richting

Een encoderdraad heeft waarschijnlijk een slechte verbinding, op het board of bij de motor.

### Beide motoren draaien op één vaste snelheid en herhaald op een toets drukken verandert niets

Meestal de motorbedrading. Probeer M+ en M− te verwisselen, en/of ENCA en ENCB
([forum #63](https://github.com/makerspet/support/discussions/63)).

### Een motor draait de verkeerde kant op, maar reageert verder goed

Verwissel de draden ENCA en ENCB van de motor, en daarna zijn draden M1 en M2.

### Een motor draait ongelijkmatig

- Controleer op wiebelige draadverbindingen.
- Met motoren van derden (niet van Maker's Pet) moet je misschien de PID-coëfficiënten van de motor
  in `config.yaml` afstellen.

### Motor verandert abrupt van snelheid

Controleer de soldeerverbindingen op het encoderboardje van de motor en soldeer losse componenten
opnieuw.

![Een slecht gesoldeerde Hall-sensor op het encoderboardje van de N20.](yt:jNF1pKFe9b8@0:02)

### Een motor draait op volle snelheid bij het inschakelen, voordat de wifi verbonden is

Sommige GPIO's van de ESP32 voor de motordriver zweven of worden HIGH tijdens het opstarten of een
reset, waardoor een motor op volle snelheid draait tot de firmware de controle overneemt. Het is
geen bedradingsfout. Maak die pinnen LOW met `digitalWrite(pin, LOW);` helemaal aan het begin van
`setup()`.

### Mijn motor wil niet draaien, van snelheid veranderen of stoppen (externe motordriver)

Met een apart motordriverboard stuurt de firmware PWM naar de ingangen IN1/IN2 van de driver.
TB6612FNG, DRV8871, DRV8833, DRV8835 en L298N werken allemaal. Twee dingen zijn nodig:

1. **Houd de enable-pinnen van de driver HIGH**, anders beweegt de motor niet. Verbind op een
   TB6612FNG PWMA, PWMB en STBY met hoog; op een L298N ENA en ENB (met de jumpers op het board of
   naar 5 V). Bedraad ze hoog, of voeg `digitalWrite(PWMA, HIGH);` (enzovoort) toe bovenaan
   `setup()`.
2. **Stel het drivertype in `config.yaml` in** (`IN1_IN2` voor deze drivers) en wijs de GPIO's van
   elke motor toe. Draait een wiel de verkeerde kant op of stopt het niet, verwissel dan `in1`/`in2`
   van die motor, of de encoderaansluitingen `a`/`b`.

Zie het [uitgewerkte voorbeeld met de TB6612FNG](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/),
het schema hieronder ([forum #24](https://github.com/makerspet/support/discussions/24)) en de
[referentie van het configuratiebestand](https://blog.kaia.ai/kaiaai-configuration-file). Kies
willekeurige GPIO's binnen de beperkingen van de ESP32
([ESP32](https://makerspet.com/blog/esp32-gpio-limitations/),
[ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/)).
Een L298N die zo bedraad is, werkt met de ongewijzigde firmware en `config.yaml`
([forum #77](https://github.com/makerspet/support/discussions/77)).

![Bedrading van de TB6612FNG naar een ESP32 met 30 pinnen; de GPIO-nummers zijn een voorbeeld. Uit forum #24.](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### Een BLDC-motor met ingebouwde controller gebruiken (ESC-type, FG-uitgang)

BLDC-motoren van het "ESC-type" met vijf draden hebben een ingebouwde driver, dus een externe ESC is
niet nodig. Stel in `config.yaml` `motor.driver.type: PWM_CW` en `motor.encoder.type: FG` in en wijs
daarna voor elke kant de GPIO's voor FG, PWM en CW toe.

- FG meldt alleen de snelheid, niet de richting; de richting volgt de CW/CCW-ingang.
- De PID heeft ruwweg 1000 PPR nodig. Een FG-signaal met weinig PPR maakt de regeling bij lage
  snelheid schokkerig.

!!! warning
    De PWM- en CW-ingangen van een BLDC-motor kunnen intern opgetrokken zijn naar 12 V of 24 V, en
    dat beschadigt de ESP32. Gebruik een niveauomzetter.

### Kan ik een IMU (BNO055, MPU6050) gebruiken in plaats van wielencoders?

Nee. Er is geen ingebouwde IMU-ondersteuning, en de motor-PID heeft encoders nodig om het toerental
te regelen. Je kunt in kaart brengen en navigeren zonder odometrie (een optie in
`navigation.yaml`), maar niet zonder encoders. IMU-data streamen kan, maar is niet eenvoudig: de
wifi/UDP-verbinding laat een deel van de IMU-pakketten met hoge frequentie vallen.

## B.4 Arduino IDE: compileren en uploaden

### Compileren mislukt met "This code runs on ESP32"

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

Kies je board onder **Tools → Board → ESP32 Arduino** (meestal ESP32 Dev Module). Staat ESP32
Arduino er niet bij, voeg dan het ESP32-boardpakket van Espressif toe (hoofdstuk 2 en 8).

### Welke versie van het ESP32-boardpakket moet ik gebruiken?

Gebruik **2.0.17**.

- Niet 2.0.15: daarin is HardwareSerial kapot, dus de LiDAR levert geen data. Gebruik 2.0.16 of
  nieuwer.
- Niet 3.x: daarin zijn `ledcAttachPin` en `ledcSetup` verwijderd, dus de firmware compileert niet.

### "use of deleted function MotorController()" of "ledcAttachPin was not declared"

De Library Manager van Arduino IDE 2.x kan de bibliotheken MotorController en PID van de firmware
ongemerkt vervangen door bibliotheken met dezelfde naam. Kopieer de bibliotheken van de firmware
terug naar je Arduino-map met bibliotheken en geef ze een andere naam (bijvoorbeeld
`MotorController_kaia`).

De `#include`-regels van de sketch hoeven niet te veranderen: Arduino vindt bibliotheken aan hun
headerbestanden, niet aan hun mapnamen. Je kunt ook de Arduino IDE helemaal opnieuw installeren en
geen bibliotheken van derden installeren; gebruik dan alleen die welke bij de firmware zitten.

### Uploaden mislukt met "Failed to connect to ESP32: No serial data received"

Het uploaden stopt bij `Connecting......`:

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

Probeer het opnieuw en houd, zodra `Connecting...` verschijnt, de **BOOT**-knop van de ESP32 3–5
seconden ingedrukt en laat hem dan los. Hetzelfde geldt voor het uploaden van sketchdata (SPIFFS).
Sommige boards hebben BOOT helemaal niet nodig.

### Uploaden mislukt op Ubuntu: "No module named 'serial'"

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

Installeer pyserial (hoofdstuk 8):

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### De Arduino IDE ziet de COM-poort van de ESP32 niet

- Zorg dat de ESP32 stroom heeft en dat zijn voedings-LED brandt.
- Probeer een andere USB-kabel. Sommige kabels zijn **alleen om op te laden**, zonder datadraden.
- De USB-naar-serieel-chip van de ESP32 kan defect zijn. Probeer de ESP32 op een andere pc, en een
  andere ESP32 op die van jou.

### SPIFFS-upload mislukt: "No port specified" of "Could not open COM3"

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

Start de Arduino IDE opnieuw en probeer het nog eens.

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- **Sluit de Serial Monitor**, de meest voorkomende oorzaak; die houdt de poort bezet.
- Zorg dat de ESP32 aangesloten is en dat zijn seriële USB-poort werkt.
- Probeer een andere pc, of een andere ESP32.

### SPIFFS-upload mislukt: "SPIFFS_write error(-10010)"

```
SPIFFS_write error(-10010): unknown
error adding file!
```

Een bestandsnaam in de map `data` van de sketch is te lang. Houd namen op 30 tekens of minder.

### SPIFFS-upload mislukt: "This chip is ESP32-S3 not ESP32"

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

Kies het juiste board in de Arduino IDE.

### Het SPIFFS-uploadcommando verschijnt niet in Arduino IDE 2.x

Arduino IDE 2.x heeft een aparte SPIFFS-uploadplug-in nodig (hoofdstuk 2): kopieer alles in de map
`.arduinoIDE` van de plug-in naar `C:\Users\<your user name>\.arduinoIDE\plugins\` en start de IDE
opnieuw. Verschijnt het commando nog steeds niet, installeer dan Arduino IDE 1.8.19 met zijn
SPIFFS-plug-in naast 2.x ([forum #87](https://github.com/makerspet/support/discussions/87)).

### SPIFFS-upload mislukt op Ubuntu zonder reden

De plug-in bouwt de image, lijkt het uploaden niet te proberen en mislukt:

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

Upload de sketchdata in plaats daarvan vanaf een Windows-pc. Een bouwer zag dit elke keer met
Arduino IDE 1.8.19 op Ubuntu 24.04; Arduino IDE 2.x op Windows werkte wel
([forum #70](https://github.com/makerspet/support/discussions/70)).

### De Serial Monitor toont onleesbare tekens

- Zet de Serial Monitor op 115200 baud.
- Druk op de EN-knop (reset) van de ESP32. Onleesbare tekens verschijnen vaak vlak na het uploaden
  van firmware.

### Welke ESP32-boards worden ondersteund?

ESP32, ESP32-S3 en ESP32-E. Voor elk staat een bijbehorend configuratiebestand in de
[map data](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data) van de firmware. Het
board van de kit gebruikt de standaard-[`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml).

!!! warning
    Een ESP32-S3-configuratie op een gewone ESP32 (of andersom) kan het board steeds laten opstarten
    in de modus voor wifi-instelling (AP-modus): de configuraties gebruiken een andere GPIO voor de
    resetknop, dus de knop lijkt voortdurend ingedrukt.

## B.5 Wifi en verbinding met de ROS2-pc

### Wat de activiteits-LED van de ESP32 je vertelt

| LED | Betekenis |
|---|---|
| Brandt continu | AP-modus: de ESP32 draait zijn eigen wifihotspot `KAIA.AI` voor de instelling |
| Knippert langzaam, eens per seconde | Verbindt met je wifi |
| Knippert heel langzaam, eens per 20 seconden | Verbonden met wifi, verbindt met de ROS2-pc |
| Knippert snel | Verbonden met de ROS2-pc |

### De wifi-configuratie resetten

Om je wifinaam en wachtwoord of het IP-adres van je pc opnieuw in te voeren:

1. Zet de ESP32 onder stroom (USB of batterij).
2. Druk op de resetknop (EN) van de ESP32.
3. Druk binnen één seconde op BOOT en houd hem ingedrukt. De LED knippert heel snel.
4. Houd BOOT ingedrukt tot de LED continu brandt.
5. Laat BOOT los. De ESP32 start opnieuw op in AP-modus (wifi-configuratie).
6. Verbind je telefoon of pc met de wifi `KAIA.AI`, open `http://192.168.4.1`, vul je instellingen
   in en klik op **Connect**. Connect slaat de instellingen op en start de ESP32 opnieuw; er is geen
   knop Save.

!!! tip
    Terwijl je met `KAIA.AI` verbonden bent, kun je zien wat de ESP32 heeft opgeslagen op
    `http://192.168.4.1/network.yaml` (wifi-instellingen) en `http://192.168.4.1/config.yaml`
    (boardconfiguratie) ([forum #93](https://github.com/makerspet/support/discussions/93)).

### De ESP32 maakt geen verbinding met wifi

- Controleer de wifinaam en het wachtwoord die je hebt ingevuld.
- Je wifi moet **2.4 GHz** zijn; de ESP32 ondersteunt geen 5 GHz.
- Druk op de resetknop (EN) van de ESP32. Dit helpt vaak als de wifi goed ingesteld is.
- Zorg dat je de juiste `config.yaml` voor je board hebt geüpload (zie het volgende punt).
- Reset de wifi-configuratie (hierboven) en vul je instellingen opnieuw in.

### De ESP32 start altijd de wifi-instelling: "BOOT button pressed"

De ESP32 maakt nooit verbinding met je wifi. In plaats daarvan toont de Serial Monitor bij elke
start de BOOT-knop als ingedrukt en start de ESP32 zijn instellingshotspot `KAIA.AI`, ook al raak je
de knop niet aan:

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

De BOOT-knop is vrijwel zeker in orde. De sketchdata bevat de verkeerde `config.yaml` voor je
board. De boards die de firmware ondersteunt, gebruiken verschillende GPIO-pinnen voor de BOOT-knop.
Een configuratie voor een ander board wijst naar een pin die jouw board niet gebruikt, en de
firmware leest die pin als een ingedrukte knop.

Upload om dit op te lossen de configuratie die bij je board hoort als sketchdata (hoofdstuk 3).
Voor het driverboard BDC-30P van Maker's Pet uit de kit, met de ESP32-E-module met 30 pinnen van
Maker's Pet, is dat de standaard-[`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml).

### De ESP32 maakt verbinding met wifi, maar niet met de ROS2-pc

De Serial Monitor blijft `Connecting to Micro-ROS agent ...` tonen zonder `success`.

- Zorg dat de container `kaiaai/kaiaai:iron` draait en dat je daarin
  `ros2 launch kaiaai_bringup physical.launch.py` hebt gestart.
- Zorg dat de robot en de pc op hetzelfde lokale wifinetwerk zitten.
- Wifi in cafés, restaurants en op universiteiten verhindert vaak dat apparaten met elkaar praten
  (clientisolatie, "client isolation"). Test met een telefoonhotspot
  ([forum #69](https://github.com/makerspet/support/discussions/69)).
- Zorg dat de firewall van je pc inkomende lokale verbindingen toelaat.
- Probeer je antivirusprogramma uit te schakelen. (Avast begon deze poorten in december 2025 te
  blokkeren.)
- Controleer of het IP-adres van je pc is veranderd. Zo ja, reset dan de wifi-configuratie en vul
  het nieuwe adres in.

- Als laatste redmiddel koppel je de gepubliceerde poorten in het `docker run`-commando aan het
  IPv4-adres van je pc. Dit loste het op voor een Windows-gebruiker die de robot wel kon pingen
  ([forum #93](https://github.com/makerspet/support/discussions/93)):

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### Vaak CRC-fouten of "message(s) lost"

Veel regels `RESULT_CRC_ERROR` en `N message(s) lost` in de ROS2-uitvoer (en haperingen met "queue
full" in RViz) betekenen bijna altijd verloren wifipakketten, geen LiDAR-defect.

- Houd de robot en de pc dicht bij de wifirouter.
- Gebruik een apart netwerk op 2.4 GHz en vermijd zwaar wifigebruik terwijl de robot rijdt:
  videostreaming, grote downloads, cloudsynchronisatie (bijvoorbeeld OneDrive).
- Controleer of de pc niet te weinig CPU of geheugen heeft en of de batterij niet bijna leeg is.
- Houd de printantenne van de ESP32 boven en onder een paar centimeter vrij van koper en andere
  boards, met het antenne-/USB-uiteinde naar buiten gericht. Klem de ESP32 niet in tussen de LiDAR
  en het hoofdboard. Kies liefst een module waarvan de antenne voorbij de rand van het board
  uitsteekt.
- Gebeurt het maar bij één robot, probeer dan een ESP32 waarvan je weet dat hij goed werkt.
  Sommige modules zenden slecht uit
  ([forum #47](https://github.com/makerspet/support/discussions/47)).

### Micro-ROS-fouten in de Serial Monitor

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

Druk op de resetknop (EN) van de ESP32.

## B.6 Docker en ROS2 op de pc

### `docker run` of `docker pull` mislukt: "error during connect"

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

De Docker-engine draait niet. Start Docker Desktop en probeer het opnieuw.

### `docker run` mislukt: "Ports are not available"

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

Start je Windows-pc opnieuw op.

### `docker run` mislukt: containernaam "/makerspet" is al in gebruik

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

Er draait nog een container `makerspet` van de vorige keer. Stop die en voer `docker run` opnieuw
uit:

```
docker container stop makerspet
```

Voorkom dit door na afloop alle shells van de container af te sluiten in plaats van alleen het
PowerShell-venster te sluiten.

### RViz of een andere GUI start niet: "could not connect to display"

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

Start op Windows de X-server voordat je een GUI start. Controleer op Ubuntu of je het
Ubuntu-commando `docker run` (hoofdstuk 8) hebt gebruikt en niet dat van Windows.

### X11 werkt niet: bekijk de GUI's dan via VNC

Gebruik VNC (bijvoorbeeld in plaats van XQuartz op een Mac); TigerVNC en Xfce zitten in de image.
Start de container en de VNC-server en richt daarna een VNC-viewer op `localhost:5901`:

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### Een ROS2-commando stopt niet, zelfs niet na Ctrl-C

Toon vanuit een ander Bash-venster in de container de processen met `ps -al` en beëindig de
vastgelopen processen `ros2` en `python3` met `kill` en hun PID (hier 334 en 272):

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### Installatie van WSL2 op Windows mislukt

Volg Microsofts [installatie-instructies voor WSL](https://learn.microsoft.com/en-us/windows/wsl/install)
en de [pagina over het oplossen van WSL-problemen](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting).
Draai als laatste redmiddel Ubuntu in een virtuele machine (bijlage A); ROS2 wordt dan traag.

### Hoe bewaar ik mijn wijzigingen als ik de container opnieuw start?

Een nieuwe container uit de image verliest de wijzigingen die je in de oude hebt gemaakt. Commit de
draaiende container naar de image; wil je een back-up buiten je pc, push hem dan naar je eigen
Docker Hub-repository:

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

Gebruik voor de Jazzy-image `kaiaai/kaiaai:jazzy`.

!!! warning
    Commit of publiceer geen image met geheimen erin, zoals je wifigegevens.


### Meer dan één robot vanaf één pc gebruiken

Het eenvoudigst: één Docker-container per robot, elk met een eigen `--name` en UDP-poort op de host.
Laat de wifi-configuratie van elke robot naar zijn eigen poort wijzen:

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

Voor echte namespaces voor topics pas je de YAML-bestanden in `/ros_ws/src/makerspet_mini/config`
aan (bijvoorbeeld
[`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml)), op de
manier van Turtlebot3. Met de Jazzy-image krijgt elke container een eigen netwerk, dus `--ipc=host`
is niet nodig.

### De ROS2-kant op een Raspberry Pi draaien (ARM64)

De Docker-image is alleen voor x86-64, dus op een ARM64-board zoals een Raspberry Pi installeer je
ROS2 rechtstreeks:

1. Installeer Ubuntu 22.04 op de Pi.
2. Installeer ROS2 Iron met
   [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh)
   (of de officiële instructies voor ROS2 Iron op Ubuntu).
3. Installeer de Kaia.ai-uitbreidingen met
   [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh).

Gebruik voor ROS2 Jazzy Ubuntu 24.04 met
[`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh)
en [`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh).

!!! note
    De robot uit de kit heeft geen Raspberry Pi aan boord; de Pi vervangt alleen de pc.

## B.7 LiDAR

Controleer in deze volgorde: de LiDAR draait, de ESP32 ontvangt zijn data, de data komt aan in ROS2.

### De LiDAR draait niet

De LiDAR hoort te gaan draaien zodra de robot verbinding maakt met de ROS2-pc. Doet hij dat niet:

- Controleer de bedrading van de LiDAR.
- Controleer of je model op de [lijst met ondersteunde LiDAR-modellen](https://github.com/kaiaai/kaiaai) staat.
- Zorg dat zowel de firmware als ROS2 voor jouw model zijn ingesteld (zie hieronder). Beide staan
  standaard op de LDROBOT LD14P.

### Controleren of de ESP32 LiDAR-data ontvangt

Kijk terwijl de LiDAR draait naar de telemetrie in de Serial Monitor. **LiDAR RPM mag niet nul
zijn:**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

`LiDAR RPM 0.00` betekent dat de ESP32 geen LiDAR-data krijgt. Controleer de bedrading en de
modelconfiguratie.

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    Modellen die erop lijken, zijn niet per se compatibel. Een bouwer met een LDROBOT LD14 (geen
    LD14P) zag `LiDAR RPM 0.00` en geen scan in RViz; een LD14P loste het op
    ([forum #62](https://github.com/makerspet/support/discussions/62)).

### Controleren of de LiDAR-data in ROS2 aankomt

Start RViz:

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

Je hoort live LiDAR-punten te zien. Zo niet, lees dan de uitvoer in de ROS2-terminal:

- Controleer het getoonde LiDAR-model (`LDS model ...`). Is het niet het jouwe, dan is de ROS2-kant
  verkeerd ingesteld (zie hieronder).
- Zoek naar CRC-fouten en regels met "message(s) lost". Een onbetrouwbare wifiverbinding
  veroorzaakt ze (B.5), maar ook een verkeerd LiDAR-model in de ROS2-configuratie.

![Het verwachte LiDAR-model wordt getoond; "message(s) lost" betekent verloren wifipakketten. Uit forum #25.](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### Een andere LiDAR dan de LD14P gebruiken

Verander het model op **twee** plekken:

1. **De firmware.** Zet in de sectie `lidar:` van `config.yaml` elke `model:`-regel behalve die van
   jouw model in commentaar en upload de sketchdata opnieuw. Bij het opstarten hoort de Serial
   Monitor `LIDAR model` en jouw model te tonen.
2. **ROS2.** Stel in de container `lidar_model` in `/ros_ws/src/makerspet_mini/config/telem.yaml`
   in (bijvoorbeeld `3IROBOTIX-DELTA-2G`). Commit de container om de wijziging te bewaren (B.6).

([forum #25](https://github.com/makerspet/support/discussions/25).) Bedradingshandleidingen (in het
Engels):

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![Delta-2G aangesloten op de LiDAR-poort van de BDC-30P. Uit forum #25.](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![Pinout van de LDS02RR-connector. Uit forum #45.](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    De TX van de Delta-2G geeft 5 V af, geen 3.3 V. Je kunt een weerstand (100 Ω tot 10 kΩ) in serie
    met TX zetten ([forum #25](https://github.com/makerspet/support/discussions/25)).

### Goedkopere zelfbouwadapter voor de LDS02RR

Is het verzenden van de officiële LDS02RR-adapter te duur, stuur de LiDAR-motor dan aan met een
TB6612FNG, bedraad volgens het [schema LDS02RR-ADPT-V030](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf).
Waar de connector zit, zie je op de productfoto's (en in de pinout hierboven, uit
[forum #45](https://github.com/makerspet/support/discussions/45)), dus je hoeft de behuizing niet
open te maken. De productiebestanden (CAM/CPL) van de adapter worden niet meer uitgebracht.

### Welke ESP32-pinnen voor de UART van de LiDAR? (ESP32-S3, WROVER)

- **ESP32-S3:** hardware-seriële poort 1 op GPIO17 (TX) en GPIO18 (RX).
- **ESP32-WROVER:** GPIO16 en GPIO17 zijn gereserveerd voor PSRAM. Verplaats TX/RX van de LiDAR
  naar GPIO32/33.

Schakelt de LiDAR uit voordat hij op snelheid is (een RPM-fout van de motor), verhoog dan
`scan_rpm_err_thresh` om hem tijd te geven op toeren te komen.

## B.8 In kaart brengen en navigatie

### Bereid je huis eerst voor

- Scherm (bijvoorbeeld met karton) objecten af die de LiDAR niet kan zien: zwarte (niet-reflecterende)
  en doorzichtige objecten, objecten onder het laservlak, heel dunne objecten zoals fijn, open
  gaas, spiegels en sterk reflecterende objecten, en objecten die beschenen worden door licht met
  veel nabij-infrarood (zonlicht, gloeilampen).
- De robot kan niet over dik tapijt of drempels hoger dan ongeveer 5 mm (1/5″) rijden.
- Houd de omgeving stil tijdens het in kaart brengen; open of sluit geen deuren.
- Ruim op en laat veel ruimte tussen obstakels.
- Sluit hellingen af. Een schuine vloer kantelt het laservlak van de LiDAR en verknoeit de kaart.

### Foutmeldingen "Goal Failed"

De robot vindt geen veilige route, meestal omdat obstakels te dicht bij elkaar staan. Hij weigert
een route die te dicht langs een obstakel loopt, ook als hij het niet raakt.

- Zorg voor een schone kaart.
- Haal obstakels weg en laat veel ruimte tussen de rest.

![Een schone kaart.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Ook een trage pc kan navigatie laten mislukken. Fouten zoals
`Transform data too old when converting from odom to map` betekenen dat het verwerken van de
odometrie te lang duurde. Sluit zware programma's of gebruik een snellere pc.

Snelheid, inflation radius (de afstand die de robot tot obstakels houdt) en andere instellingen
staan in `/ros_ws/src/makerspet_mini/config/navigation.yaml` in de container
([op GitHub](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml)). Zoek
voor het afstellen op "ROS2 Nav2 tuning"; vind je betere waarden, deel ze dan alsjeblieft op het
forum.

!!! note
    Heb je de afmetingen van de robot veranderd (je eigen ontwerp), pas die dan aan in de
    `config.yaml` van de firmware, de URDF en mogelijk `navigation.yaml`
    ([forum #60](https://github.com/makerspet/support/discussions/60)).

### De kaart is scheef of vervormd

Breng langzaam in kaart, zowel rechtdoor rijdend als draaiend; snelle bewegingen laten SLAM de kaart
flink scheeftrekken. Controleer eerst de sensoren met
`ros2 launch kaiaai_bringup monitor_robot.launch.py` en breng daarna in kaart door met teleop te
rijden. Begin met een eenvoudige kamer (één obstakel in het midden).

Vervormt de kaart juist terwijl de robot beweegt, controleer dan ook de encoderkalibratie (zie
hierna).

### De kaart vervormt, of de robot rijdt van de kaart af (encoderkalibratie)

De werkelijke wielsnelheid komt waarschijnlijk niet overeen met de gecommandeerde snelheid, meestal
omdat de encoder-PPR (pulsen per omwenteling) in `config.yaml` niet klopt.

1. Lees de live waarden uit:

        ros2 param get /pet motor.encoder.ppr

    Ook handig: `motor.left.encoder.now`, `motor.right.encoder.now`, `motor.left.rpm.now`,
    `motor.right.rpm.now`, `base.wheel.diameter` en `base.wheel.track`.

2. Tel de encodertikken over één volledige omwenteling van het wiel en deel door 4. De firmware
   vermenigvuldigt de ingestelde PPR met 4 voor de kwadratuurflanken, dus vul de waarde voor 1× in.
3. Stel de juiste PPR in en een Max RPM die de motor echt haalt, en upload de sketchdata opnieuw.


### De scan of kaart schuift opzij als de robot rechtdoor rijdt

Schuift de scan of kaart mee met de robot als hij rechtdoor rijdt, maar ziet draaien er goed uit
(en is de odometrie gekalibreerd), dan is de LiDAR gedraaid gemonteerd ten opzichte van zijn
URDF-frame. Tel de bijbehorende yaw-offset op bij de `rpy` van de laser-joint; voor een LiDAR die
180 graden gedraaid is gemonteerd, tel je er 3.14 rad bij op.

### De robot rijdt te langzaam tijdens navigatie

De Nav2-controller bepaalt de navigatiesnelheid, niet teleop. In `navigation.yaml`, sectie
`controller_server`, onder `FollowPath`:

- `max_vel_x`: hoogste voorwaartse snelheid in m/s (standaard 0.22), de belangrijkste. Verhoog hem
  geleidelijk, bijvoorbeeld naar 0.30, en zet `max_speed_xy` op dezelfde waarde.
- `max_vel_theta`: hoogste draaisnelheid in rad/s (standaard 1.0).
- `acc_lim_x` en `acc_lim_theta`: verhoog deze eventueel om sneller op doelsnelheid te komen.

[`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml)
noemt als limiet van de aandrijving `max_lin_vel: 0.4` m/s en `max_ang_vel: 7.72` rad/s (voor de
motor van 200 RPM, teruggeschaald naar 90%), dus houd `max_vel_x` ruim onder 0.4. Hoe hoger de
snelheid, hoe minder tijd de planner heeft om te reageren, dus verhoog waarden in kleine stappen
en test.

Start de navigatie na het aanpassen opnieuw. Om de wijziging te bewaren, commit je de container met
de tag van de image die je draait:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### De robot maakt een kloppend geluid

Heb je de onderdelen zelf geprint, zet dan in je slicer **Seam Position** op **Random** voor de
steunrol, anders kan de naad hem laten kloppen. Doe hetzelfde voor de wielen, anders kan de robot
een beetje wiebelen (bijlage D).

## B.9 Referentie-uitvoer van de Serial Monitor

### Gezonde start: verbonden met wifi en de ROS2-pc

Een werkende robot na een reset (de regels van de boot-ROM weggelaten):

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

Dit is opgenomen op USB-voeding met de batterij uit, vandaar ongeveer 1 V en een LiDAR-RPM van nul.
Met de batterij aan verwacht je je batterijspanning en een LiDAR-RPM die niet nul is (B.7).

Waar het stopt, vertelt je waar je moet zoeken:

- Stopt bij `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`: modus voor wifi-instelling.
  Verbind met `KAIA.AI` en stel hem in (B.5).
- Herhaalt `Connecting to WiFi ...`: zie "De ESP32 maakt geen verbinding met wifi" (B.5).
- Herhaalt `Connecting to Micro-ROS agent ...`: zie "De ESP32 maakt verbinding met wifi, maar niet
  met de ROS2-pc" (B.5).

### Firmware geüpload, maar geen sketchdata

De ESP32-E uit de kit toont:

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

Upload de sketchdata (hoofdstuk 3).
