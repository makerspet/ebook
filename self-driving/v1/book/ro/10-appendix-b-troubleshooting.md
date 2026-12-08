# Anexa B. Depanare și întrebări frecvente

Cele mai frecvente probleme, ordonate după simptom. Cea mai recentă versiune se găsește la
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Căutați indicii în două locuri:

- **ESP32-ul.** Conectați-l prin USB, deschideți Serial Monitor din Arduino la 115200 baud și
  apăsați EN (reset). Firmware-ul afișează configurația, progresul conectării și telemetria (vezi
  B.9).
- **ROS2.** Citiți ieșirea din shell-ul în care l-ați pornit.

## B.1 Unde găsiți ajutor

Dacă problema dumneavoastră nu este acoperită în această anexă, întrebați:

- Pe forumul de suport: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions).
- Pe [serverul Discord Maker's Pet](https://discord.gg/3y2JKz5T25).

Includeți ieșirea din Serial Monitor, ieșirea completă ROS2, comanda `docker run` exactă, sistemul
(Windows cu WSL, Ubuntu, o mașină virtuală) și fotografii ale cablajului. Pentru problemele de
navigare, adăugați o înregistrare a ecranului cu RViz și terminalul, plus un videoclip al robotului
filmat cu telefonul.

## B.2 Alimentare și baterii

### Bateria e conectată, dar nu există alimentare

- Verificați întrerupătorul ON/OFF al plăcii.
- Verificați că firele bateriei sunt în clemele cu șurub corecte și fac contact bun. Măsurați
  tensiunea la clemele de alimentare ale plăcii.
- Verificați polaritatea. **Polaritatea inversată arde placa.**
- Mișcați puțin bateriile în suport. Măsurați fiecare baterie, precum și tensiunea la clemele
  suportului.
- Verificați că LED-ul de alimentare al ESP32-ului se aprinde când întrerupătorul este pe ON.

### Pot folosi acumulatori Li-Ion 18650 în loc de 6×AA?

Placa BDC-30P este proiectată pentru baterii alcaline și **nu are protecție** pentru acumulatori.
Dacă îi folosiți totuși, pe baza de 120 mm încape un suport de acumulatori 18650 cu 2 celule:

- Folosiți acumulatori **protejați**, în serie (la scurtcircuit, supracurent, supraîncărcare,
  descărcare excesivă și așa mai departe).
- Scoateți acumulatorii pentru a-i încărca în propriul încărcător.
- Robotul consumă până la aproximativ 3 A continuu și aproximativ 5 A în vârf; consumul obișnuit
  este mult mai mic (vezi [Consumul de energie](#power-consumption)).

Montați distanțierele din spate în găurile libere exterioare ale bazei, fixați opritorul suportului
de acumulatori în spatele acumulatorului cu două șuruburi M3 cu cap înecat și folosiți inelul
LiDAR-ului mai lat, potrivit pozițiilor distanțierelor din spate.

!!! warning
    Folosiți acumulatori reîncărcabili pe propriul risc.

!!! tip
    Dacă suportul de acumulatori 18650 atinge distanțierele LiDAR-ului, comparați asamblarea cu
    fotografia modificării 18650 din capitolul 1: distanțierele din spate intră în găurile libere
    exterioare ale bazei.

### Ce tensiune a bateriei alimentează motoarele? (Vbat, Vmot, JP2)

Placa **ridică** tensiunea bateriei (Vbat) la tensiunea motoarelor (Vmot), cu o rezervă de
aproximativ 2 V:

- Pentru Vmot de 12 V (JP2 închis, implicit), Vbat trebuie să fie de aproximativ 6–10 V. Un LiPo 3S
  (11.1 V) nu va funcționa fiabil; folosiți un pachet 2S (aproximativ 7.4 V).
- Pentru Vmot de 24 V (JP2 deschis), Vbat poate fi de aproximativ 6–21 V.

JP2 selectează ieșirea Vmot; nu trimite tensiunea brută a bateriei la motoare.

### Consumul de energie {: #power-consumption }

Măsurat cu o baterie de 9 V, ESP32-ul conectat prin WiFi la PC-ul cu ROS2 (USB deconectat), un
LiDAR LDROBOT LD14P în funcțiune și două motoare N20 de 12 V, firmware 0.8.0-iron:

| Situație | Curentul din baterie |
|---|---|
| Ambele motoare oprite | aproximativ 240 mA |
| Ambele motoare la turație maximă, rotindu-se liber | aproximativ 430–450 mA |

## B.3 Motoare și encodere

### Un motor nu se rotește sau se comportă ciudat

Începeți cu partea mecanică și cablajul:

- Asigurați-vă că urechea distanțierului plăcii nu atinge un motor (vezi figura). Un motor blocat se
  poate arde.
- Verificați că întrerupătorul este pe ON și că bateriile sunt conectate și noi.
- **Verificați încă o dată conexiunile motoarelor**, cea mai frecventă problemă:
    - Carcasa conectorului motorului poate aluneca în sus, de pe pini. Apăsați-o la loc până la
      capăt.
    - Asigurați-vă că firele motorului merg la clemele cu șurub corecte.
    - Un fir dintr-o clemă cu șurub se poate rupe sau poate să nu facă contact. Urmați capitolul 1
      pentru conexiuni fiabile.
- Verificați LED-ul verde de pe fiecare motor. Dacă e stins, encoderul nu este alimentat: verificați
  bateria, întrerupătorul și conexiunile cablurilor la ambele capete.
- Feriți reductorul de impurități; ele pot bloca roțile dințate și pot arde motorul.
- Nu strângeți prea tare șuruburile motorului. Plasticul îndoit (inclusiv baza) poate prinde roțile dințate sau discul encoderului și poate arde motorul.
- Rotiți ușor magnetul pentru a învârti axul motorului. Ar trebui să se rotească liber; dacă nu, motorul sau reductorul poate fi blocat.
- Senzorii encoderului îndoiți pot atinge roata encoderului. Îndoiți-i la loc și verificați că
  magnetul se rotește liber.

![Urechea distanțierului nu trebuie să atingă motorul, cum se întâmplă aici.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

Apoi testați: porniți teleoperarea în ROS2 și apăsați **W** pentru a roti motoarele înainte.

### Un motor nu se mișcă deloc

- Verificați dacă vreun cablu blochează magnetul encoderului.
- Verificați că niciun motor nu este blocat mecanic.
- Verificați că firele M1 și M2 sunt bine conectate la placă.
- Verificați că bateriile sunt noi.

### Un motor funcționează, celălalt nu

Inversați cele două motoare între ele (vezi capitolul 1). Dacă problema urmează motorul, de vină
sunt motorul sau cablul lui; dacă rămâne pe aceeași parte, verificați conexiunile plăcii de pe acea
parte.

### Un motor se rotește la turație maximă într-o direcție, indiferent de comandă

Înainte, înapoi și oprire dau toate același rezultat.

- Inversați firele de encoder ENCA și ENCB ale motorului.
- Verificați că ambele fire ale encoderului sunt conectate fiabil.

### Un motor se rotește doar la turație maximă, dar își schimbă direcția

Probabil un fir al encoderului face contact prost, la placă sau la motor.

### Ambele motoare se rotesc cu o singură viteză fixă, iar apăsarea repetată a unei taste nu o schimbă

De obicei e vorba de cablajul motoarelor. Încercați să inversați M+ și M−, și/sau ENCA și ENCB
([forum #63](https://github.com/makerspet/support/discussions/63)).

### Un motor se rotește în sens greșit, dar în rest răspunde corect

Inversați firele ENCA și ENCB ale motorului, apoi inversați firele M1 și M2.

### Un motor se rotește neuniform

- Verificați dacă există conexiuni instabile.
- Cu motoare de la terți (nu de la Maker's Pet), poate fi nevoie să reglați coeficienții PID ai
  motorului în `config.yaml`.

### Motorul își schimbă brusc viteza

Verificați lipiturile de pe placa encoderului motorului și relipiți orice componentă slăbită.

![Un senzor Hall prost lipit pe placa encoderului N20.](yt:jNF1pKFe9b8@0:02)

### Un motor merge la turație maximă la pornire, înainte de conectarea la WiFi

Unele GPIO-uri ale ESP32-ului folosite pentru driverul de motor sunt flotante sau trec în HIGH în
timpul pornirii sau al resetării, rotind un motor la turație maximă până când firmware-ul preia
controlul. Nu e o greșeală de cablaj. Treceți acei pini în LOW cu `digitalWrite(pin, LOW);` chiar la
începutul funcției `setup()`.

### Motorul nu pornește, nu-și schimbă viteza sau nu se oprește (driver de motor extern)

Cu o placă separată de driver de motor, firmware-ul comandă prin PWM intrările IN1/IN2 ale
driverului. TB6612FNG, DRV8871, DRV8833, DRV8835 și L298N funcționează toate. Sunt necesare două
lucruri:

1. **Țineți pinii de activare (enable) ai driverului în HIGH**, altfel motorul nu se mișcă. La un
   TB6612FNG, legați PWMA, PWMB și STBY la nivel HIGH; la un L298N, ENA și ENB (cu jumperii de pe
   placă sau la 5 V). Fie îi conectați la HIGH prin fire, fie adăugați `digitalWrite(PWMA, HIGH);`
   (și așa mai departe) la începutul funcției `setup()`.
2. **Setați tipul driverului în `config.yaml`** (`IN1_IN2` pentru aceste drivere) și asociați
   GPIO-urile fiecărui motor. Dacă o roată se rotește în sens greșit sau nu se oprește, inversați
   `in1`/`in2` ale acelui motor sau `a`/`b` ale encoderului său.

Vedeți [exemplul complet cu TB6612FNG](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/),
schema de mai jos ([forum #24](https://github.com/makerspet/support/discussions/24)) și
[referința fișierului de configurare](https://blog.kaia.ai/kaiaai-configuration-file). Alegeți orice
GPIO-uri, ținând cont de limitările ESP32-ului
([ESP32](https://makerspet.com/blog/esp32-gpio-limitations/),
[ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/)).
Un L298N conectat astfel funcționează cu firmware-ul și `config.yaml` nemodificate
([forum #77](https://github.com/makerspet/support/discussions/77)).

![Conectarea unui TB6612FNG la un ESP32 cu 30 de pini; numerele GPIO sunt un exemplu. Din forum #24.](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### Folosirea unui motor BLDC cu controler integrat (tip ESC, ieșire FG)

Motoarele BLDC cu cinci fire „de tip ESC” au driverul integrat, deci nu e nevoie de un ESC extern.
În `config.yaml`, setați `motor.driver.type: PWM_CW` și `motor.encoder.type: FG`, apoi asociați
GPIO-urile FG, PWM și CW pentru fiecare parte.

- FG raportează doar viteza, nu și direcția; direcția urmează intrarea CW/CCW.
- PID-ul are nevoie de aproximativ 1000 PPR. Un semnal FG cu PPR mic face controlul la viteză mică
  instabil.

!!! warning
    Intrările PWM și CW ale unui motor BLDC pot avea rezistențe pull-up interne la 12 V sau 24 V,
    care vor distruge ESP32-ul. Folosiți un convertor de nivel logic.

### Pot folosi un IMU (BNO055, MPU6050) în locul encoderelor roților?

Nu. Nu există suport integrat pentru IMU, iar PID-ul motoarelor are nevoie de encodere pentru a
controla turația. Puteți cartografia și naviga fără odometrie (o opțiune din `navigation.yaml`), dar
nu fără encodere. Transmiterea datelor IMU este posibilă, dar nu trivială: legătura WiFi/UDP pierde
o parte din pachetele IMU trimise la frecvență mare.

## B.4 Arduino IDE: compilare și încărcare

### Compilarea eșuează cu „This code runs on ESP32”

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

Selectați placa în **Tools → Board → ESP32 Arduino** (de obicei ESP32 Dev Module). Dacă ESP32
Arduino nu apare în listă, adăugați pachetul de plăci Espressif ESP32 (capitolele 2 și 8).

### Ce versiune a pachetului de plăci ESP32 să folosesc?

Folosiți **2.0.17**.

- Nu 2.0.15: HardwareSerial nu funcționează în ea, așa că LiDAR-ul nu returnează date. Folosiți
  2.0.16 sau mai nouă.
- Nu 3.x: a eliminat `ledcAttachPin` și `ledcSetup`, așa că firmware-ul nu se compilează.

### „use of deleted function MotorController()” sau „ledcAttachPin was not declared”

Library Manager din Arduino IDE 2.x poate înlocui pe tăcute bibliotecile MotorController și PID ale
firmware-ului cu altele cu același nume. Copiați din nou bibliotecile firmware-ului în folderul de
biblioteci Arduino și redenumiți-le (de exemplu `MotorController_kaia`).

Liniile `#include` din sketch nu trebuie modificate: Arduino găsește bibliotecile după fișierele
header, nu după numele folderelor. Alternativ, reinstalați Arduino IDE de la zero și nu instalați
nicio bibliotecă de la terți; folosiți doar pe cele incluse în firmware.

### Încărcarea eșuează cu „Failed to connect to ESP32: No serial data received”

Încărcarea se oprește la `Connecting......`:

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

Încercați din nou și, imediat ce apare `Connecting...`, țineți apăsat butonul **BOOT** al
ESP32-ului 3–5 secunde, apoi eliberați-l. Același lucru este valabil la încărcarea datelor
sketch-ului (SPIFFS). Unele plăci nu au deloc nevoie de BOOT.

### Încărcarea eșuează pe Ubuntu: „No module named 'serial'”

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

Instalați pyserial (capitolul 8):

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### Arduino IDE nu detectează portul COM al ESP32-ului

- Asigurați-vă că ESP32-ul este alimentat și că LED-ul lui de alimentare este aprins.
- Încercați alt cablu USB. Unele sunt **doar de încărcare**, fără fire de date.
- Cipul USB-serial al ESP32-ului se poate defecta. Încercați ESP32-ul pe alt PC și un alt ESP32 pe
  PC-ul dumneavoastră.

### Încărcarea SPIFFS eșuează: „No port specified” sau „Could not open COM3”

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

Reporniți Arduino IDE și încercați din nou.

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- **Închideți Serial Monitor**, cauza cea mai frecventă; acesta ține portul ocupat.
- Asigurați-vă că ESP32-ul este conectat și că portul său serial USB funcționează.
- Încercați alt PC sau alt ESP32.

### Încărcarea SPIFFS eșuează: „SPIFFS_write error(-10010)”

```
SPIFFS_write error(-10010): unknown
error adding file!
```

Un nume de fișier din folderul `data` al sketch-ului este prea lung. Păstrați numele la cel mult 30
de caractere.

### Încărcarea SPIFFS eșuează: „This chip is ESP32-S3 not ESP32”

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

Selectați placa corectă în Arduino IDE.

### Comanda de încărcare SPIFFS nu apare în Arduino IDE 2.x

Arduino IDE 2.x are nevoie de un plugin separat pentru încărcarea SPIFFS (capitolul 2): copiați tot
conținutul folderului `.arduinoIDE` al pluginului în `C:\Users\<your user name>\.arduinoIDE\plugins\`
și reporniți IDE-ul. Dacă tot nu apare comanda, instalați Arduino IDE 1.8.19 cu pluginul lui SPIFFS
alături de 2.x ([forum #87](https://github.com/makerspet/support/discussions/87)).

### Încărcarea SPIFFS eșuează pe Ubuntu fără niciun motiv

Pluginul construiește imaginea, nu pare să încerce încărcarea și eșuează:

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

Încărcați în schimb datele sketch-ului de pe un PC cu Windows. Cineva care a construit robotul a
întâlnit asta de fiecare dată cu Arduino IDE 1.8.19 pe Ubuntu 24.04; Arduino IDE 2.x pe Windows a
funcționat ([forum #70](https://github.com/makerspet/support/discussions/70)).

### Serial Monitor afișează caractere fără sens

- Setați Serial Monitor la 115200 baud.
- Apăsați butonul EN (reset) al ESP32-ului. Caracterele fără sens apar adesea imediat după
  încărcarea firmware-ului.

### Ce plăci ESP32 sunt suportate?

ESP32, ESP32-S3 și ESP32-E. Fiecare are un fișier de configurare corespunzător în
[folderul data](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data) al firmware-ului.
Placa din kit folosește fișierul implicit
[`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml).

!!! warning
    O configurație pentru ESP32-S3 pe un ESP32 simplu (sau invers) poate face placa să pornească
    mereu în modul de configurare WiFi (AP): configurațiile folosesc alt GPIO pentru buton, așa că
    butonul pare apăsat permanent.

## B.5 WiFi și conectarea la PC-ul cu ROS2

### Ce vă spune LED-ul de activitate al ESP32-ului

| LED | Semnificație |
|---|---|
| Aprins continuu | Mod AP: ESP32-ul rulează propriul hotspot WiFi `KAIA.AI` pentru configurare |
| Clipire lentă, o dată pe secundă | Se conectează la WiFi-ul dumneavoastră |
| Clipire foarte lentă, o dată la 20 de secunde | Conectat la WiFi, se conectează la PC-ul cu ROS2 |
| Clipire rapidă | Conectat la PC-ul cu ROS2 |

### Cum resetați configurația WiFi

Pentru a reintroduce numele și parola WiFi sau adresa IP a PC-ului:

1. Alimentați ESP32-ul (prin USB sau de la baterie).
2. Apăsați butonul de reset (EN) al ESP32-ului.
3. În decurs de o secundă, apăsați și țineți apăsat BOOT. LED-ul clipește foarte rapid.
4. Țineți BOOT apăsat până când LED-ul rămâne aprins continuu.
5. Eliberați BOOT. ESP32-ul repornește în mod AP (configurare WiFi).
6. Conectați telefonul sau PC-ul la WiFi-ul `KAIA.AI`, deschideți `http://192.168.4.1`, introduceți
   setările și faceți clic pe **Connect**. Connect salvează setările și repornește ESP32-ul; nu
   există un buton Save.

!!! tip
    Cât timp sunteți conectați la `KAIA.AI`, puteți verifica ce a salvat ESP32-ul la
    `http://192.168.4.1/network.yaml` (setările WiFi) și `http://192.168.4.1/config.yaml`
    (configurația plăcii) ([forum #93](https://github.com/makerspet/support/discussions/93)).

### ESP32-ul nu se conectează la WiFi

- Verificați numele și parola WiFi introduse.
- WiFi-ul trebuie să fie de **2.4 GHz**; ESP32-ul nu suportă 5 GHz.
- Apăsați butonul de reset (EN) al ESP32-ului. Ajută adesea, dacă WiFi-ul este configurat corect.
- Asigurați-vă că ați încărcat fișierul `config.yaml` corect pentru placa dumneavoastră (vezi
  intrarea următoare).
- Resetați configurația WiFi (mai sus) și introduceți din nou setările.

### ESP32-ul pornește mereu configurarea WiFi: „BOOT button pressed”

ESP32-ul nu se conectează niciodată la WiFi. În schimb, la fiecare pornire, Serial Monitor arată
butonul BOOT ca apăsat, iar ESP32-ul pornește hotspotul de configurare `KAIA.AI`, deși nu atingeți
butonul:

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

Butonul BOOT este aproape sigur în regulă. Datele sketch-ului conțin un `config.yaml` greșit pentru
placa dumneavoastră. Plăcile suportate de firmware folosesc pini GPIO diferiți pentru butonul BOOT.
O configurație scrisă pentru altă placă indică un pin pe care placa dumneavoastră nu îl folosește,
iar firmware-ul citește acel pin ca pe un buton ținut apăsat.

Pentru a remedia problema, încărcați ca date ale sketch-ului configurația care se potrivește plăcii
(capitolul 3). Pentru placa de comandă Maker's Pet BDC-30P din kit, cu modulul Maker's Pet ESP32-E
cu 30 de pini, aceasta este fișierul implicit
[`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml).

### ESP32-ul se conectează la WiFi, dar nu la PC-ul cu ROS2

Serial Monitor afișează continuu `Connecting to Micro-ROS agent ...` fără `success`.

- Asigurați-vă că rulează containerul `kaiaai/kaiaai:iron` și că în el ați pornit
  `ros2 launch kaiaai_bringup physical.launch.py`.
- Asigurați-vă că robotul și PC-ul sunt în aceeași rețea WiFi locală.
- Rețelele WiFi din cafenele, restaurante și universități împiedică adesea comunicarea între
  dispozitive („izolarea clienților”). Testați cu un hotspot de pe telefon
  ([forum #69](https://github.com/makerspet/support/discussions/69)).
- Asigurați-vă că firewall-ul PC-ului acceptă conexiunile locale de intrare.
- Încercați să dezactivați antivirusul. (Avast a început să blocheze aceste porturi în decembrie
  2025.)
- Verificați dacă adresa IP a PC-ului s-a schimbat. Dacă da, resetați configurația WiFi și
  introduceți noua adresă.

- În ultimă instanță, legați porturile publicate de adresa IPv4 a PC-ului în comanda `docker run`.
  Asta a rezolvat problema pentru un utilizator de Windows care putea face ping la robot
  ([forum #93](https://github.com/makerspet/support/discussions/93)):

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### Erori CRC frecvente sau „message(s) lost”

Liniile frecvente `RESULT_CRC_ERROR` și `N message(s) lost` din ieșirea ROS2 (și blocările cu
„queue full” din RViz) înseamnă aproape întotdeauna pachete WiFi pierdute, nu o defecțiune a
LiDAR-ului.

- Țineți robotul și PC-ul aproape de routerul WiFi.
- Folosiți o rețea dedicată de 2.4 GHz și evitați traficul WiFi intens cât timp robotul
  funcționează: streaming video, descărcări mari, sincronizare în cloud (de exemplu, OneDrive).
- Verificați că PC-ul nu duce lipsă de procesor sau memorie și că bateria nu este descărcată.
- Lăsați câțiva centimetri liberi în jurul antenei PCB a ESP32-ului față de cupru și alte plăci,
  deasupra și dedesubt, cu capătul cu antena/USB orientat spre exterior. Nu prindeți ESP32-ul între
  LiDAR și placa principală. Preferați un modul a cărui antenă iese în afara marginii plăcii.
- Dacă se întâmplă doar la un robot, încercați un ESP32 despre care știți că funcționează. Unele
  module transmit slab ([forum #47](https://github.com/makerspet/support/discussions/47)).

### Erori Micro-ROS în Serial Monitor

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

Apăsați butonul de reset (EN) al ESP32-ului.

## B.6 Docker și ROS2 pe PC

### `docker run` sau `docker pull` eșuează: „error during connect”

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

Motorul Docker nu rulează. Porniți Docker Desktop și încercați din nou.

### `docker run` eșuează: „Ports are not available”

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

Reporniți PC-ul cu Windows.

### `docker run` eșuează: numele de container „/makerspet” este deja folosit

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

Un container `makerspet` rulează încă de data trecută. Opriți-l și rulați din nou `docker run`:

```
docker container stop makerspet
```

Ca să evitați asta, la final ieșiți din toate shell-urile containerului în loc să închideți doar
fereastra PowerShell.

### RViz sau altă interfață grafică nu pornește: „could not connect to display”

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

Pe Windows, porniți serverul X înainte de a lansa orice interfață grafică. Pe Ubuntu, verificați că
ați folosit comanda `docker run` pentru Ubuntu (capitolul 8), nu pe cea pentru Windows.

### Nu reușesc să fac X11 să funcționeze: vedeți interfețele grafice prin VNC

Folosiți VNC (de exemplu, în loc de XQuartz pe Mac); TigerVNC și Xfce sunt incluse în imagine.
Porniți containerul și serverul VNC, apoi conectați un client VNC la `localhost:5901`:

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### O comandă ROS2 nu se termină nici după Ctrl-C

Dintr-o altă fereastră Bash din container, listați procesele cu `ps -al` și opriți cu `kill`
procesele `ros2` și `python3` blocate, după PID (aici 334 și 272):

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### Instalarea WSL2 pe Windows eșuează

Urmați [instrucțiunile de instalare WSL](https://learn.microsoft.com/en-us/windows/wsl/install) și
[pagina de depanare WSL](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting) de la
Microsoft. În ultimă instanță, rulați Ubuntu într-o mașină virtuală (anexa A); ROS2 va merge greoi.

### Cum îmi păstrez modificările când repornesc containerul?

Un container nou, pornit din imagine, pierde modificările făcute în cel vechi. Faceți commit
containerului care rulează în imagine; pentru o copie de rezervă în afara PC-ului, publicați-o
(push) în propriul depozit Docker Hub:

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

Pentru imaginea Jazzy, folosiți `kaiaai/kaiaai:jazzy`.

!!! warning
    Nu faceți commit și nu publicați o imagine care conține date secrete, cum ar fi datele de acces
    la WiFi.


### Mai mulți roboți de pe un singur PC

Cel mai simplu: câte un container Docker pentru fiecare robot, fiecare cu propriul `--name` și
propriul port UDP pe gazdă. Îndreptați configurația WiFi a fiecărui robot spre portul lui:

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

Pentru spații de nume (namespaces) reale ale topicurilor, editați fișierele YAML din
`/ros_ws/src/makerspet_mini/config` (de exemplu
[`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml)), în stilul
Turtlebot3. Cu imaginea Jazzy, fiecare container primește propria rețea, deci nu este nevoie de
`--ipc=host`.

### Rularea părții ROS2 pe un Raspberry Pi (ARM64)

Imaginea Docker există doar pentru x86-64, așa că pe o placă ARM64, cum ar fi un Raspberry Pi,
instalați ROS2 nativ:

1. Instalați Ubuntu 22.04 pe Pi.
2. Instalați ROS2 Iron cu
   [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh)
   (sau cu instrucțiunile oficiale ROS2 Iron pentru Ubuntu).
3. Instalați suplimentele Kaia.ai cu
   [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh).

Pentru ROS2 Jazzy, folosiți Ubuntu 24.04 cu
[`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh)
și [`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh).

!!! note
    Robotul din kit nu are un Raspberry Pi la bord; Pi-ul înlocuiește doar PC-ul.

## B.7 LiDAR

Verificați în ordine: LiDAR-ul se rotește, ESP32-ul îi preia datele, datele ajung în ROS2.

### LiDAR-ul nu se rotește

LiDAR-ul ar trebui să înceapă să se rotească imediat ce robotul se conectează la PC-ul cu ROS2.
Dacă nu se rotește:

- Verificați cablajul LiDAR-ului.
- Verificați că modelul dumneavoastră se află pe [lista modelelor LiDAR suportate](https://github.com/kaiaai/kaiaai).
- Asigurați-vă că atât firmware-ul, cât și ROS2 sunt configurate pentru modelul dumneavoastră (vezi
  mai jos). Ambele folosesc implicit LDROBOT LD14P.

### Verificați că ESP32-ul preia datele LiDAR-ului

Cu LiDAR-ul în rotație, urmăriți telemetria în Serial Monitor. **LiDAR RPM nu trebuie să fie
zero:**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

`LiDAR RPM 0.00` înseamnă că ESP32-ul nu primește date de la LiDAR. Verificați cablajul și
configurarea modelului.

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    Modelele asemănătoare nu sunt neapărat compatibile. Cineva care a construit robotul cu un
    LDROBOT LD14 (nu LD14P) a văzut `LiDAR RPM 0.00` și nicio scanare în RViz; un LD14P a rezolvat
    problema ([forum #62](https://github.com/makerspet/support/discussions/62)).

### Verificați că datele LiDAR-ului ajung în ROS2

Porniți RViz:

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

Ar trebui să vedeți punctele LiDAR-ului în timp real. Dacă nu, citiți ieșirea din terminalul ROS2:

- Verificați modelul LiDAR afișat (`LDS model ...`). Dacă nu este al dumneavoastră, partea ROS2 este
  configurată greșit (vezi mai jos).
- Căutați erori CRC și linii „message(s) lost”. Le provoacă un WiFi nefiabil (B.5), dar și un model
  de LiDAR greșit în configurația ROS2.

![Se afișează modelul LiDAR așteptat; „message(s) lost” înseamnă pachete WiFi pierdute. Din forum #25.](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### Folosirea altui LiDAR decât LD14P

Schimbați modelul în **două** locuri:

1. **În firmware.** În secțiunea `lidar:` din `config.yaml`, comentați toate liniile `model:` în
   afară de a dumneavoastră, apoi încărcați din nou datele sketch-ului. La pornire, Serial Monitor
   ar trebui să afișeze `LIDAR model` și modelul dumneavoastră.
2. **În ROS2.** În container, setați `lidar_model` în `/ros_ws/src/makerspet_mini/config/telem.yaml`
   (de exemplu `3IROBOTIX-DELTA-2G`). Faceți commit containerului ca să păstrați modificarea (B.6).

([forum #25](https://github.com/makerspet/support/discussions/25).) Ghiduri de conectare (în
engleză):

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![Delta-2G conectat la portul LiDAR al plăcii BDC-30P. Din forum #25.](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![Pinii conectorului LDS02RR. Din forum #45.](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    Pinul TX al Delta-2G are ieșire de 5 V, nu 3.3 V. Puteți pune un rezistor (100 Ω până la 10 kΩ)
    în serie cu TX ([forum #25](https://github.com/makerspet/support/discussions/25)).

### Adaptor DIY mai ieftin pentru LDS02RR

Dacă livrarea adaptorului oficial LDS02RR este prea scumpă, comandați motorul LiDAR-ului cu un
TB6612FNG conectat după [schema LDS02RR-ADPT-V030](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf).
Poziția conectorului se vede în fotografiile produsului (și în pinii de mai sus, din
[forum #45](https://github.com/makerspet/support/discussions/45)), așa că nu trebuie să deschideți
carcasa. Fișierele de fabricație ale adaptorului (CAM/CPL) nu mai sunt publicate.

### Ce pini ESP32 pentru UART-ul LiDAR-ului? (ESP32-S3, WROVER)

- **ESP32-S3:** portul serial hardware 1 pe GPIO17 (TX) și GPIO18 (RX).
- **ESP32-WROVER:** GPIO16 și GPIO17 sunt rezervați pentru PSRAM. Mutați TX/RX ale LiDAR-ului pe
  GPIO32/33.

Dacă LiDAR-ul se oprește înainte de a atinge turația (o eroare de RPM a motorului), măriți
`scan_rpm_err_thresh` ca să-i lăsați timp să accelereze.

## B.8 Cartografiere și navigare

### Pregătiți mai întâi spațiul

- Acoperiți (de exemplu, cu carton) obiectele pe care LiDAR-ul nu le poate detecta: obiectele negre
  (nereflectorizante) și transparente, obiectele aflate sub planul laserului, obiectele foarte
  subțiri, cum ar fi o plasă fină și rară, oglinzile și obiectele foarte reflectorizante, precum și
  obiectele luminate de lumină bogată în infraroșu apropiat (lumina soarelui, becurile
  incandescente).
- Robotul nu poate trece peste covoare groase sau praguri mai înalte de aproximativ 5 mm (1/5″).
- Păstrați scena nemișcată în timpul cartografierii; nu deschideți și nu închideți uși.
- Faceți ordine și lăsați mult spațiu între obstacole.
- Blocați accesul la rampe. Pardoseala înclinată înclină planul laserului LiDAR-ului și strică
  harta.

### Erori „Goal Failed”

Robotul nu găsește un traseu sigur, de obicei pentru că obstacolele sunt prea apropiate între ele.
Refuză un traseu care trece prea aproape de un obstacol, chiar dacă nu îl atinge.

- Asigurați-vă că aveți o hartă curată.
- Îndepărtați obstacolele și lăsați mult loc între cele rămase.

![O hartă curată.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Și un PC lent poate face navigarea să eșueze. Erori ca
`Transform data too old when converting from odom to map` înseamnă că prelucrarea odometriei a durat
prea mult. Închideți programele care consumă multe resurse sau folosiți un PC mai rapid.

Viteza, raza de inflare (inflation radius, cât de departe de obstacole se ține robotul) și alte
setări se află în `/ros_ws/src/makerspet_mini/config/navigation.yaml` în container
([pe GitHub](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml)). Pentru
reglaj, căutați „ROS2 Nav2 tuning”; dacă găsiți valori mai bune, vă rog să le împărtășiți pe forum.

!!! note
    Dacă ați schimbat dimensiunea robotului (o construcție proprie), actualizați-o în `config.yaml`
    al firmware-ului, în URDF și, eventual, în `navigation.yaml`
    ([forum #60](https://github.com/makerspet/support/discussions/60)).

### Harta este înclinată sau deformată

Cartografiați încet, atât în linie dreaptă, cât și la viraje; mișcările rapide fac ca SLAM să
deformeze puternic harta. Verificați mai întâi senzorii cu
`ros2 launch kaiaai_bringup monitor_robot.launch.py`, apoi cartografiați conducând robotul prin
teleoperare. Începeți cu o cameră simplă (un singur obstacol în centru).

Dacă harta se deformează tocmai când robotul se mișcă, verificați și calibrarea encoderelor (mai
jos).

### Harta se deformează sau robotul iese de pe hartă (calibrarea encoderelor)

Viteza reală a roților probabil nu corespunde vitezei comandate, de obicei pentru că PPR-ul
encoderului (impulsuri pe rotație) din `config.yaml` este greșit.

1. Citiți valorile în timp real:

        ros2 param get /pet motor.encoder.ppr

    Utile mai sunt: `motor.left.encoder.now`, `motor.right.encoder.now`, `motor.left.rpm.now`,
    `motor.right.rpm.now`, `base.wheel.diameter` și `base.wheel.track`.

2. Numărați impulsurile encoderului la o rotație completă a roții și împărțiți la 4. Firmware-ul
   înmulțește cu 4 PPR-ul configurat, pentru fronturile în cuadratură, așa că introduceți valoarea
   1×.
3. Setați PPR-ul corect și un Max RPM pe care motorul îl poate atinge efectiv, apoi încărcați din nou
   datele sketch-ului.


### Scanarea sau harta alunecă lateral când robotul merge drept

Dacă scanarea sau harta alunecă odată cu robotul când acesta merge drept, dar virajele arată corect
(iar odometria este calibrată), LiDAR-ul este montat rotit față de cadrul său din URDF. Adăugați
decalajul de yaw corespunzător la `rpy` al articulației laserului; pentru un LiDAR montat întors cu
180 de grade, adăugați 3.14 rad.

### Robotul se mișcă prea încet în timpul navigării

Viteza de navigare o stabilește controlerul Nav2, nu teleoperarea. În `navigation.yaml`, secțiunea
`controller_server`, la `FollowPath`:

- `max_vel_x`: viteza maximă înainte, în m/s (implicit 0.22), cea mai importantă. Măriți-o treptat,
  de exemplu la 0.30, și setați `max_speed_xy` la aceeași valoare.
- `max_vel_theta`: viteza maximă de rotație, în rad/s (implicit 1.0).
- `acc_lim_x` și `acc_lim_theta`: opțional, măriți-le pentru a atinge mai repede viteza țintă.

[`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml)
indică limita sistemului de propulsie ca `max_lin_vel: 0.4` m/s și `max_ang_vel: 7.72` rad/s
(pentru motorul de 200 RPM, redusă la 90%), așa că țineți `max_vel_x` cu o marjă confortabilă sub
0.4. O viteză mai mare îi lasă planificatorului mai puțin timp să reacționeze, așa că măriți
valorile în pași mici și testați.

După editare, reporniți lansarea navigării. Ca să păstrați modificarea, faceți commit containerului
cu eticheta imaginii pe care o rulați:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### Robotul face un zgomot de ciocănit

Dacă ați imprimat 3D piesele, setați în slicer **Seam Position** la **Random** pentru rola
robotului, altfel cusătura (seam) o poate face să țăcăne. Faceți la fel pentru roți, altfel robotul
se poate clătina ușor (anexa D).

## B.9 Ieșiri de referință în Serial Monitor

### Pornire normală: conectat la WiFi și la PC-ul cu ROS2

Un robot funcțional după o resetare (fără liniile din boot ROM):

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

Ieșirea a fost capturată cu alimentare prin USB și bateria oprită, de aceea apar aproximativ 1 V și
LiDAR RPM zero. Cu bateria pornită, așteptați-vă să vedeți tensiunea bateriei și un LiDAR RPM
diferit de zero (B.7).

Locul în care se oprește vă arată unde să căutați:

- Se oprește la `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`: modul de configurare WiFi.
  Conectați-vă la `KAIA.AI` și configurați-l (B.5).
- Repetă `Connecting to WiFi ...`: vedeți „ESP32-ul nu se conectează la WiFi” (B.5).
- Repetă `Connecting to Micro-ROS agent ...`: vedeți „ESP32-ul se conectează la WiFi, dar nu la
  PC-ul cu ROS2” (B.5).

### Firmware-ul este încărcat, dar datele sketch-ului lipsesc

ESP32-E din kit afișează:

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

Încărcați datele sketch-ului (capitolul 3).
