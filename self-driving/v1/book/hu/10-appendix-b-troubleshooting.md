# B függelék. Hibaelhárítás és GYIK

A leggyakoribb problémák, tünetek szerint. A legfrissebb változat itt található:
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Két helyen keress nyomokat:

- **Az ESP32.** Csatlakoztasd USB-n, nyisd meg az Arduino Serial Monitort (soros monitor) 115200
  baudon, és nyomd meg az EN (reset) gombot. A firmware kiírja a konfigurációját, a kapcsolódás
  menetét és a telemetriát (lásd: B.9).
- **A ROS2.** Olvasd el a kimenetet abban a shellben, amelyben elindítottad.

## B.1 Hol kérhetsz segítséget

Ha ez a függelék nem tér ki a problémádra, kérdezz:

- A támogatási fórumon: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions).
- A [Maker's Pet Discord-szerverén](https://discord.gg/3y2JKz5T25).

Mellékeld a Serial Monitor kimenetét, a teljes ROS2-kimenetet, a pontos `docker run` parancsot, a
rendszeredet (Windows WSL-lel, Ubuntu, virtuális gép) és fotókat a bekötésről. Navigációs
problémáknál küldj az RViz-ről és a terminálról készült képernyőfelvételt is, valamint egy
telefonnal felvett videót a robotról.

## B.2 Tápellátás és elemek

### Az elemek csatlakoztatva vannak, de nincs áram

- Ellenőrizd a panel ON/OFF kapcsolóját.
- Ellenőrizd, hogy az elemek vezetékei a megfelelő csavaros sorkapcsokban vannak, és jól
  érintkeznek. Mérd meg a feszültséget a panel tápcsatlakozóinál.
- Ellenőrizd a polaritást. **Fordított polaritással a panel leég.**
- Mozgasd meg az elemeket a tartóban. Mérd meg egyenként az elemeket és a feszültséget az
  elemtartó kivezetésein.
- Ellenőrizd, hogy bekapcsolt (ON) kapcsolónál világít-e az ESP32 tápellátást jelző LED-je.

### Használhatok 18650-es Li-ion akkukat a 6×AA helyett?

A BDC-30P panel alkáli elemekhez készült, és **nincs rajta védelem** az akkumulátorcellákhoz. Ha
mégis ezeket használod, a 120 mm-es alapba belefér egy kétcellás 18650-es akkutartó:

- **Védett** cellákat használj sorba kötve (rövidzár, túláram, túltöltés, mélykisütés stb. ellen).
- Töltéshez vedd ki a cellákat, és a saját töltődben töltsd őket.
- A robot folyamatosan nagyjából 3 A-t, csúcsban nagyjából 5 A-t vesz fel; a tipikus fogyasztás
  ennél jóval kisebb (lásd: [Áramfelvétel](#power-consumption)).

Szereld a hátsó távtartókat az alap külső, tartalék furataiba, rögzítsd az akkutartó-ütközőt az
akku mögé két M3-as süllyesztett fejű csavarral, és használd a hátsó távtartók helyzetéhez illő
szélesebb LiDAR-gyűrűt.

!!! warning
    Akkumulátorokat csak a saját felelősségedre használj.

!!! tip
    Ha a 18650-es akkutartó beleütközik a LiDAR távtartóiba, vesd össze az összeszerelést az 1.
    fejezet 18650-es átalakításról készült fotójával: a hátsó távtartók az alap külső, tartalék
    furataiba kerülnek.

### Milyen elemfeszültség hajtja a motorokat? (Vbat, Vmot, JP2)

A panel az elemfeszültséget (Vbat) **felfelé** alakítja a motorfeszültségre (Vmot), nagyjából 2 V
tartalékkal:

- 12 V-os Vmot esetén (JP2 zárva, ez az alapértelmezés) a Vbat nagyjából 6–10 V legyen. Egy 3S
  LiPo (11.1 V) nem működik megbízhatóan; használj 2S-es csomagot (nagyjából 7.4 V).
- 24 V-os Vmot esetén (JP2 nyitva) a Vbat nagyjából 6–21 V lehet.

A JP2 a Vmot kimenetet választja ki; nem a nyers elemfeszültséget adja a motorokra.

### Áramfelvétel {: #power-consumption }

Mérés 9 V-os elemmel, WiFi-n a ROS2-t futtató PC-hez csatlakozó ESP32-vel (USB kihúzva), működő
LDROBOT LD14P LiDAR-ral és két 12 V-os N20-as motorral, 0.8.0-iron firmware-rel:

| Állapot | Elemáram |
|---|---|
| Mindkét motor ki | nagyjából 240 mA |
| Mindkét motor teljes sebességen, szabadon forogva | nagyjából 430–450 mA |

## B.3 Motorok és enkóderek

### Egy motor nem forog, vagy furcsán viselkedik

Kezdd a mechanikával és a bekötéssel:

- Győződj meg róla, hogy a panel távtartójának füle nem ér hozzá egyik motorhoz sem (lásd az ábrát).
  Egy megakadt motor leéghet.
- Ellenőrizd, hogy a kapcsoló ON állásban van, és az elemek csatlakoztatva vannak és frissek.
- **Ellenőrizd újra a motorok bekötését**, ez a leggyakoribb hiba:
    - A motor csatlakozóháza felcsúszhat, le a tüskékről. Nyomd vissza teljesen.
    - Győződj meg róla, hogy a motor vezetékei a megfelelő csavaros sorkapcsokba mennek.
    - A csavaros sorkapocsban lévő vezeték letörhet, vagy nem érintkezik. A megbízható
      csatlakozásért kövesd az 1. fejezetet.
- Nézd meg az egyes motorokon lévő zöld LED-et. Ha nem világít, az enkóder nem kap tápot:
  ellenőrizd az elemeket, a kapcsolót és a kábelek csatlakozását mindkét végen.
- Ne kerüljön szennyeződés a hajtóműbe; megakaszthatja a fogaskerekeket, és leégetheti a motort.
- Ne húzd túl a motorcsavarokat. A meghajlott műanyag (az alaplemezt is beleértve) beakadhat a
  fogaskerekekbe vagy az enkódertárcsába, és leégetheti a motort.
- Óvatosan forgasd meg a mágnest, hogy a motor tengelye forduljon. Szabadon kell forognia; ha nem, a motor vagy a hajtóműve beragadhatott.
- A meghajlott enkóderérzékelők hozzáérhetnek az enkóderkerékhez. Hajlítsd vissza őket, és
  ellenőrizd, hogy a mágnes szabadon forog.

![A távtartó füle nem érhet hozzá a motorhoz, ahogy itt.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

Ezután tesztelj: indítsd el a távirányítást a ROS2-ben, és nyomd meg a **W** billentyűt, hogy a
motorok előre forogjanak.

### Egy motor egyáltalán nem mozdul

- Nézd meg, nem akadályozzák-e kábelek az enkóder mágnesét.
- Ellenőrizd, hogy egyik motor sincs-e mechanikusan megakadva.
- Ellenőrizd, hogy az M1 és M2 vezetékek szilárdan csatlakoznak a panelhez.
- Ellenőrizd, hogy az elemek frissek.

### Az egyik motor működik, a másik nem

Cseréld meg a két motort (lásd az 1. fejezetet). Ha a hiba a motorral együtt vándorol, a motor vagy
a kábele a hibás; ha ugyanazon az oldalon marad, ellenőrizd azon az oldalon a panel csatlakozásait.

### Egy motor teljes sebességgel forog egy irányba, bármit parancsolsz

Előre, hátra és megállás: mind ugyanazt eredményezi.

- Cseréld meg a motor ENCA és ENCB enkódervezetékét.
- Ellenőrizd, hogy mindkét enkódervezeték megbízhatóan csatlakozik.

### Egy motor csak teljes sebességgel forog, de irányt vált

Valószínűleg az egyik enkódervezeték rosszul érintkezik, a panelnél vagy a motornál.

### Mindkét motor egy rögzített sebességgel forog, és a billentyű ismételt lenyomása nem változtat rajta

Általában a motorok bekötése a hiba. Próbáld megcserélni az M+ és M− vezetéket, és/vagy az ENCA és
ENCB vezetéket ([fórum #63](https://github.com/makerspet/support/discussions/63)).

### Egy motor rossz irányba forog, de egyébként helyesen reagál

Cseréld meg a motor ENCA és ENCB vezetékét, majd az M1 és M2 vezetékét is.

### Egy motor egyenetlenül forog

- Keress laza vezetékcsatlakozásokat.
- Más gyártó motorjainál (nem a Maker's Pettől) lehet, hogy a `config.yaml` fájlban hangolnod kell
  a motor PID-együtthatóit.

### A motor hirtelen sebességet vált

Ellenőrizd a forrasztásokat a motor enkóderpaneljén, és forraszd újra a laza alkatrészeket.

![Rosszul beforrasztott Hall-érzékelő az N20 enkóderpaneljén.](yt:jNF1pKFe9b8@0:02)

### Egy motor bekapcsoláskor teljes sebességgel forog, mielőtt a WiFi csatlakozna

Az ESP32 egyes motorvezérlő GPIO-i indításkor vagy resetkor lebegnek vagy HIGH szintre mennek, és
teljes sebességre pörgetik a motort, amíg a firmware át nem veszi az irányítást. Ez nem bekötési
hiba. Húzd ezeket a lábakat LOW szintre a `digitalWrite(pin, LOW);` sorral a `setup()` legelején.

### A motorom nem forog, nem vált sebességet vagy nem áll meg (külső motorvezérlő)

Külön motorvezérlő panel esetén a firmware PWM-jelet ad a vezérlő IN1/IN2 bemeneteire. A
TB6612FNG, a DRV8871, a DRV8833, a DRV8835 és az L298N is működik. Két dolog kell hozzá:

1. **Tartsd HIGH szinten a vezérlő engedélyező lábait**, különben a motor nem mozdul. TB6612FNG-nél
   a PWMA, PWMB és STBY lábat húzd magasra; L298N-nél az ENA és ENB lábat (a panel jumpereivel
   vagy 5 V-ra kötve). Vagy kösd őket magas szintre, vagy írd be a `digitalWrite(PWMA, HIGH);`
   sort (és a többit) a `setup()` elejére.
2. **Állítsd be a vezérlő típusát a `config.yaml` fájlban** (ezekhez a vezérlőkhöz `IN1_IN2`), és
   rendeld hozzá az egyes motorok GPIO-it. Ha egy kerék rossz irányba forog vagy nem áll meg,
   cseréld meg annak a motornak az `in1`/`in2`, illetve az enkóder `a`/`b` beállítását.

Lásd a [TB6612FNG-s kidolgozott példát](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/),
az alábbi kapcsolási rajzot ([fórum #24](https://github.com/makerspet/support/discussions/24)) és a
[konfigurációs fájl leírását](https://blog.kaia.ai/kaiaai-configuration-file). Bármelyik GPIO-t
választhatod az ESP32 korlátain belül
([ESP32](https://makerspet.com/blog/esp32-gpio-limitations/),
[ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/)).
Az így bekötött L298N a módosítatlan firmware-rel és `config.yaml` fájllal működik
([fórum #77](https://github.com/makerspet/support/discussions/77)).

![A TB6612FNG bekötése egy 30 tüskés ESP32-höz; a GPIO-számok csak példák. A fórum #24-es témájából.](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### Beépített vezérlős BLDC motor használata (ESC típusú, FG kimenettel)

Az ötvezetékes „ESC típusú” BLDC motorokban beépített vezérlő van, így nincs szükség külső ESC-re.
A `config.yaml` fájlban állítsd be a `motor.driver.type: PWM_CW` és a `motor.encoder.type: FG`
értéket, majd rendeld hozzá mindkét oldal FG, PWM és CW GPIO-ját.

- Az FG csak a sebességet jelzi, az irányt nem; az irány a CW/CCW bemenetet követi.
- A PID-nek nagyjából 1000 PPR kell. Kis PPR-ű FG-jelnél a kis sebességű szabályozás rángatózó.

!!! warning
    A BLDC motor PWM és CW bemenete belül 12 V-ra vagy 24 V-ra lehet felhúzva, ami tönkreteszi az
    ESP32-t. Használj logikaiszint-illesztőt.

### Használhatok IMU-t (BNO055, MPU6050) a kerékenkóderek helyett?

Nem. Nincs beépített IMU-támogatás, és a motor PID-szabályozójának enkóderek kellenek a fordulatszám
szabályozásához. Odometria nélkül is térképezhetsz és navigálhatsz (ez egy `navigation.yaml`-beli
beállítás), enkóderek nélkül viszont nem. IMU-adatok továbbítása lehetséges, de nem egyszerű: a
WiFi/UDP-kapcsolat elveszít néhányat a nagy gyakoriságú IMU-csomagokból.

## B.4 Arduino IDE: fordítás és feltöltés

### A fordítás „This code runs on ESP32” hibával leáll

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

Válaszd ki a paneledet a **Tools → Board → ESP32 Arduino** menüben (általában ESP32 Dev Module). Ha
az ESP32 Arduino nem szerepel a listában, add hozzá az Espressif ESP32 panelcsomagját (a 2. és a 8.
fejezet).

### Melyik ESP32 panelcsomag-verziót használjam?

A **2.0.17**-et.

- Ne a 2.0.15-öt: abban hibás a HardwareSerial, ezért a LiDAR nem ad adatot. A 2.0.16-os vagy
  újabb verzió jó.
- Ne a 3.x-et: abból kikerült a `ledcAttachPin` és a `ledcSetup`, ezért a firmware nem fordul le.

### „use of deleted function MotorController()” vagy „ledcAttachPin was not declared”

Az Arduino IDE 2.x Library Managere csendben lecserélheti a firmware MotorController és PID
könyvtárát az azonos nevű könyvtárakra. Másold vissza a firmware könyvtárait az Arduino
könyvtármappádba, és nevezd át őket (például `MotorController_kaia`).

A sketch `#include` sorain nem kell változtatnod: az Arduino a fejlécfájljaik alapján találja meg a
könyvtárakat, nem a mappanevük alapján. Másik megoldásként telepítsd újra az Arduino IDE-t a
nulláról, és ne telepíts külső könyvtárakat; csak a firmware-rel együtt szállítottakat használd.

### A feltöltés „Failed to connect to ESP32: No serial data received” hibával leáll

A feltöltés a `Connecting......` sornál megáll:

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

Próbáld újra, és amint megjelenik a `Connecting...`, tartsd lenyomva az ESP32 **BOOT** gombját 3–5
másodpercig, majd engedd fel. Ugyanez érvényes a sketch adatainak (SPIFFS) feltöltésére. Egyes
panelekhez egyáltalán nem kell a BOOT gomb.

### A feltöltés Ubuntun nem sikerül: „No module named 'serial'”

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

Telepítsd a pyserialt (8. fejezet):

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### Az Arduino IDE nem érzékeli az ESP32 COM-portját

- Győződj meg róla, hogy az ESP32 kap tápot, és világít a tápellátást jelző LED-je.
- Próbálj ki egy másik USB-kábelt. Egyes kábelek **csak töltésre** alkalmasak, nincs bennük
  adatvezeték.
- Az ESP32 USB–soros átalakító chipje tönkremehet. Próbáld ki az ESP32-t egy másik PC-n, és egy
  másik ESP32-t a sajátodon.

### A SPIFFS-feltöltés nem sikerül: „No port specified” vagy „Could not open COM3”

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

Indítsd újra az Arduino IDE-t, és próbáld újra.

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- **Zárd be a Serial Monitort**, ez a leggyakoribb ok: lefoglalja a portot.
- Győződj meg róla, hogy az ESP32 csatlakoztatva van, és működik az USB-s soros portja.
- Próbálj ki egy másik PC-t vagy egy másik ESP32-t.

### A SPIFFS-feltöltés nem sikerül: „SPIFFS_write error(-10010)”

```
SPIFFS_write error(-10010): unknown
error adding file!
```

A sketch `data` mappájában valamelyik fájl neve túl hosszú. Legfeljebb 30 karakteres neveket
használj.

### A SPIFFS-feltöltés nem sikerül: „This chip is ESP32-S3 not ESP32”

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

Válaszd ki a megfelelő panelt az Arduino IDE-ben.

### A SPIFFS-feltöltés parancsa nem jelenik meg az Arduino IDE 2.x-ben

Az Arduino IDE 2.x-hez külön SPIFFS-feltöltő bővítmény kell (2. fejezet): másold a bővítmény
`.arduinoIDE` mappájának teljes tartalmát a `C:\Users\<your user name>\.arduinoIDE\plugins\`
mappába, és indítsd újra az IDE-t. Ha a parancs még mindig nem jelenik meg, telepítsd a 2.x mellé
az Arduino IDE 1.8.19-et a hozzá tartozó SPIFFS-bővítménnyel
([fórum #87](https://github.com/makerspet/support/discussions/87)).

### A SPIFFS-feltöltés Ubuntun ok nélkül nem sikerül

A bővítmény elkészíti az image-et, de úgy tűnik, meg sem próbálja feltölteni, és hibával leáll:

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

Töltsd fel inkább a sketch adatait egy Windowsos PC-ről. Egy építőnél ez minden alkalommal
előfordult az Arduino IDE 1.8.19-cel Ubuntu 24.04-en; Windowson az Arduino IDE 2.x működött
([fórum #70](https://github.com/makerspet/support/discussions/70)).

### A Serial Monitor értelmetlen karaktereket ír ki

- Állítsd a Serial Monitort 115200 baudra.
- Nyomd meg az ESP32 EN (reset) gombját. Közvetlenül egy firmware-feltöltés után gyakran jelennek
  meg értelmetlen karakterek.

### Mely ESP32-panelek támogatottak?

Az ESP32, az ESP32-S3 és az ESP32-E. Mindegyikhez tartozik egy konfigurációs fájl a firmware
[data mappájában](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data). A készlet
panelje az alapértelmezett [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
fájlt használja.

!!! warning
    Ha egy sima ESP32-n ESP32-S3-as konfigurációt használsz (vagy fordítva), a panel újra és újra
    WiFi-beállító (AP) módban indulhat: a konfigurációk más GPIO-t használnak a reset gombhoz, így a
    gomb folyamatosan lenyomottnak látszik.

## B.5 WiFi és kapcsolódás a ROS2-t futtató PC-hez

### Mit árul el az ESP32 aktivitásjelző LED-je

| LED | Jelentés |
|---|---|
| Folyamatosan világít | AP mód: az ESP32 saját `KAIA.AI` WiFi-hotspotot futtat a beállításhoz |
| Lassan villog, másodpercenként egyszer | Csatlakozik a WiFi-hálózatodhoz |
| Nagyon lassan villog, 20 másodpercenként egyszer | Csatlakozott a WiFi-hez, a ROS2-t futtató PC-hez csatlakozik |
| Gyorsan villog | Csatlakozott a ROS2-t futtató PC-hez |

### A WiFi-beállítások visszaállítása

Ha újra meg akarod adni a WiFi-hálózat nevét és jelszavát vagy a PC-d IP-címét:

1. Kapcsold be az ESP32-t (USB-ről vagy elemről).
2. Nyomd meg az ESP32 reset (EN) gombját.
3. Egy másodpercen belül nyomd meg és tartsd lenyomva a BOOT gombot. A LED nagyon gyorsan villog.
4. Tartsd lenyomva a BOOT gombot, amíg a LED folyamatosan nem világít.
5. Engedd fel a BOOT gombot. Az ESP32 AP (WiFi-beállító) módban újraindul.
6. Csatlakoztasd a telefonodat vagy a PC-det a `KAIA.AI` WiFi-hálózathoz, nyisd meg a
   `http://192.168.4.1` címet, add meg a beállításokat, és kattints a **Connect** gombra. A
   Connect elmenti a beállításokat, és újraindítja az ESP32-t; külön mentés (Save) gomb nincs.

!!! tip
    Amíg a `KAIA.AI` hálózatra csatlakozol, megnézheted, mit tárolt az ESP32:
    `http://192.168.4.1/network.yaml` (WiFi-beállítások) és `http://192.168.4.1/config.yaml`
    (a panel konfigurációja) ([fórum #93](https://github.com/makerspet/support/discussions/93)).

### Az ESP32 nem csatlakozik a WiFi-hez

- Ellenőrizd a megadott WiFi-nevet és jelszót.
- A WiFi-hálózatodnak **2.4 GHz**-esnek kell lennie; az ESP32 nem támogatja az 5 GHz-et.
- Nyomd meg az ESP32 reset (EN) gombját. Ez gyakran segít, ha a WiFi helyesen van beállítva.
- Győződj meg róla, hogy a paneledhez illő `config.yaml` fájlt töltötted fel (lásd a következő
  pontot).
- Állítsd vissza a WiFi-beállításokat (lásd fent), és add meg újra az adataidat.

### Az ESP32 mindig WiFi-beállító módban indul: „BOOT button pressed”

Az ESP32 sosem csatlakozik a WiFi-hálózatodhoz. Ehelyett minden indításkor a Serial Monitor
lenyomottnak mutatja a BOOT gombot, és az ESP32 elindítja a `KAIA.AI` beállító hotspotját, pedig
hozzá sem érsz a gombhoz:

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

A BOOT gombbal szinte biztosan nincs baj. A sketch adataiban nem a paneledhez való `config.yaml`
van. A firmware által támogatott panelek különböző GPIO-lábat használnak a BOOT gombhoz. Egy másik
panelhez írt konfiguráció olyan lábra mutat, amelyet a te paneled nem használ, és a firmware ezt a
lábat lenyomva tartott gombnak érzékeli.

A javításhoz töltsd fel sketch-adatként a paneledhez illő konfigurációt (3. fejezet). A készlet
Maker's Pet BDC-30P meghajtópaneljéhez és a Maker's Pet ESP32-E 30 tüskés modulhoz ez az
alapértelmezett [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml).

### Az ESP32 csatlakozik a WiFi-hez, de a ROS2-t futtató PC-hez nem

A Serial Monitor folyamatosan a `Connecting to Micro-ROS agent ...` sort írja ki, `success` nélkül.

- Győződj meg róla, hogy fut a `kaiaai/kaiaai:iron` konténer, és benne elindítottad a
  `ros2 launch kaiaai_bringup physical.launch.py` parancsot.
- Győződj meg róla, hogy a robot és a PC ugyanazon a helyi WiFi-hálózaton van.
- A kávézók, éttermek és egyetemek WiFi-hálózata gyakran megakadályozza, hogy az eszközök
  egymással kommunikáljanak (kliensek elkülönítése, „client isolation”). Próbáld ki egy telefonos
  hotspottal ([fórum #69](https://github.com/makerspet/support/discussions/69)).
- Győződj meg róla, hogy a PC tűzfala engedi a bejövő helyi kapcsolatokat.
- Próbáld kikapcsolni a víruskeresődet. (Az Avast 2025 decemberében kezdte blokkolni ezeket a
  portokat.)
- Nézd meg, nem változott-e meg a PC-d IP-címe. Ha igen, állítsd vissza a WiFi-beállításokat, és
  add meg az új címet.

- Végső megoldásként a `docker run` parancsban kösd a közzétett portokat a PC-d IPv4-címéhez. Ez
  segített egy windowsos felhasználónak, aki pingelni tudta a robotot
  ([fórum #93](https://github.com/makerspet/support/discussions/93)):

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### Gyakori CRC-hibák vagy „message(s) lost” üzenetek

A ROS2-kimenetben gyakran megjelenő `RESULT_CRC_ERROR` és `N message(s) lost` sorok (és az RViz
„queue full” megakadásai) szinte mindig elveszett WiFi-csomagokat jelentenek, nem LiDAR-hibát.

- Tartsd a robotot és a PC-t a WiFi-routerhez közel.
- Használj külön 2.4 GHz-es hálózatot, és amíg a robot fut, kerüld a WiFi nagy terhelését:
  videóstreamelést, nagy letöltéseket, felhőszinkronizálást (például OneDrive).
- Ellenőrizd, hogy a PC-nek van-e elég processzorideje és memóriája, és hogy nincsenek-e lemerülőben
  az elemek.
- Az ESP32 NYÁK-antennája körül alul és felül is hagyj néhány centiméter szabad helyet a réztől és
  más panelektől, és az antennás/USB-s vége kifelé nézzen. Ne szorítsd az ESP32-t a LiDAR és a
  főpanel közé. Lehetőleg olyan modult válassz, amelynek az antennája kinyúlik a panel széléből.
- Ha csak az egyik robotnál fordul elő, próbálj ki egy bizonyítottan jó ESP32-t. Egyes modulok
  gyengén sugároznak ([fórum #47](https://github.com/makerspet/support/discussions/47)).

### Micro-ROS-hibák a Serial Monitorban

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

Nyomd meg az ESP32 reset (EN) gombját.

## B.6 Docker és ROS2 a PC-n

### A `docker run` vagy a `docker pull` nem sikerül: „error during connect”

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

Nem fut a Docker engine. Indítsd el a Docker Desktopot, és próbáld újra.

### A `docker run` nem sikerül: „Ports are not available”

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

Indítsd újra a windowsos PC-det.

### A `docker run` nem sikerül: a „/makerspet” konténernév már foglalt

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

Még fut egy `makerspet` konténer a legutóbbi alkalomról. Állítsd le, és futtasd újra a
`docker run` parancsot:

```
docker container stop makerspet
```

Hogy ez ne forduljon elő, a munka végén lépj ki a konténer összes shelljéből, ahelyett hogy csak
bezárnád a PowerShell-ablakot.

### Az RViz vagy más grafikus program nem indul: „could not connect to display”

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

Windowson indítsd el az X-szervert, mielőtt bármilyen grafikus programot elindítanál. Ubuntun
ellenőrizd, hogy az ubuntus `docker run` parancsot használtad (8. fejezet), nem a windowsost.

### Nem tudom működésre bírni az X11-et: nézd a grafikus felületet VNC-n keresztül

Használj VNC-t (például Macen az XQuartz helyett); a TigerVNC és az Xfce benne van az image-ben.
Indítsd el a konténert és a VNC-szervert, majd egy VNC-klienssel csatlakozz a `localhost:5901`
címhez:

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### Egy ROS2-parancs a Ctrl-C után sem lép ki

A konténer egy másik Bash-ablakából listázd ki a folyamatokat a `ps -al` paranccsal, és a `kill`
paranccsal állítsd le PID alapján a beragadt `ros2` és `python3` folyamatokat (itt a 334-est és a
272-est):

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### A Windows WSL2 telepítése nem sikerül

Kövesd a Microsoft [WSL telepítési útmutatóját](https://learn.microsoft.com/en-us/windows/wsl/install)
és [WSL-hibaelhárítási oldalát](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting).
Végső megoldásként futtasd az Ubuntut virtuális gépen (A függelék); a ROS2 akadozni fog.

### Hogyan őrizhetem meg a módosításaimat a konténer újraindításakor?

Az image-ből indított új konténer elveszíti a régiben végzett módosításokat. Commitold a futó
konténert az image-be; ha a PC-den kívül is szeretnél biztonsági mentést, töltsd fel a saját Docker
Hub-tárolódba:

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

A Jazzy image-nél a `kaiaai/kaiaai:jazzy` nevet használd.

!!! warning
    Ne commitolj és ne tegyél közzé olyan image-et, amely titkos adatokat, például a WiFi-hozzáférési
    adataidat tartalmazza.


### Több robot futtatása egy PC-ről

A legegyszerűbb: robotonként egy Docker-konténer, mindegyik saját `--name` névvel és saját UDP
porttal a gazdagépen. Minden robot WiFi-beállításában a saját portját add meg:

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

Valódi topic-névterekhez szerkeszd a `/ros_ws/src/makerspet_mini/config` mappa YAML-fájljait
(például a [`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml)
fájlt), a Turtlebot3 mintájára. A Jazzy image-nél minden konténer saját hálózatot kap, így nincs
szükség az `--ipc=host` kapcsolóra.

### A ROS2-oldal futtatása Raspberry Pi-n (ARM64)

A Docker-image csak x86-64-re készül, ezért ARM64-es panelen, például Raspberry Pi-n, natívan
telepítsd a ROS2-t:

1. Telepíts Ubuntu 22.04-et a Pi-re.
2. Telepítsd a ROS2 Iront az
   [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh)
   szkripttel (vagy a hivatalos ROS2 Iron Ubuntu útmutató szerint).
3. Telepítsd a Kaia.ai kiegészítőket az
   [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh)
   szkripttel.

ROS2 Jazzyhez Ubuntu 24.04-et használj az
[`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh)
és az [`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh) szkripttel.

!!! note
    A készlet robotján nincs Raspberry Pi; a Pi csak a PC-t helyettesíti.

## B.7 LiDAR

Ellenőrizd sorban: forog-e a LiDAR, rögzíti-e az ESP32 az adatait, eljutnak-e az adatok a ROS2-höz.

### A LiDAR nem forog

A LiDAR-nak forogni kell kezdenie, amint a robot csatlakozik a ROS2-t futtató PC-hez. Ha nem:

- Ellenőrizd a LiDAR bekötését.
- Ellenőrizd, hogy a típusod szerepel-e a [támogatott LiDAR-típusok listáján](https://github.com/kaiaai/kaiaai).
- Győződj meg róla, hogy a firmware és a ROS2 is a te típusodra van beállítva (lásd lent). Mindkettő
  alapértelmezése az LDROBOT LD14P.

### Ellenőrizd, hogy az ESP32 rögzíti-e a LiDAR adatait

Forgó LiDAR mellett figyeld a telemetriát a Serial Monitorban. **A LiDAR RPM értéke nem lehet
nulla:**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

A `LiDAR RPM 0.00` azt jelenti, hogy az ESP32 nem kap adatot a LiDAR-tól. Ellenőrizd a bekötést és a
típus beállítását.

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    A hasonló típusok nem feltétlenül kompatibilisek. Egy építő LDROBOT LD14-gyel (nem LD14P-vel)
    `LiDAR RPM 0.00` értéket és üres szkent látott az RViz-ben; egy LD14P megoldotta a problémát
    ([fórum #62](https://github.com/makerspet/support/discussions/62)).

### Ellenőrizd, hogy a LiDAR adatai eljutnak-e a ROS2-höz

Indítsd el az RViz-t:

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

Élő LiDAR-pontokat kell látnod. Ha nem, olvasd el a ROS2-terminál kimenetét:

- Nézd meg a kiírt LiDAR-típust (`LDS model ...`). Ha nem a tiéd, a ROS2-oldal rosszul van beállítva
  (lásd lent).
- Keress CRC-hibákat és „message(s) lost” sorokat. Ezeket megbízhatatlan WiFi okozza (B.5), de a
  ROS2-konfigurációban megadott rossz LiDAR-típus is okozhatja.

![Kiíródik a várt LiDAR-típus; a „message(s) lost” elveszett WiFi-csomagokat jelent. A fórum #25-ös témájából.](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### Az LD14P-től eltérő LiDAR használata

A típust **két** helyen kell módosítanod:

1. **A firmware-ben.** A `config.yaml` `lidar:` szakaszában tedd megjegyzésbe az összes `model:`
   sort a tiéd kivételével, majd töltsd fel újra a sketch adatait. Indításkor a Serial Monitornak ki
   kell írnia a `LIDAR model` sort a te típusoddal.
2. **A ROS2-ben.** A konténerben állítsd be a `lidar_model` értékét a
   `/ros_ws/src/makerspet_mini/config/telem.yaml` fájlban (például `3IROBOTIX-DELTA-2G`). A változás
   megőrzéséhez commitold a konténert (B.6).

([fórum #25](https://github.com/makerspet/support/discussions/25).) Bekötési útmutatók (angolul):

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![A BDC-30P LiDAR-portjára kötött Delta-2G. A fórum #25-ös témájából.](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![Az LDS02RR csatlakozójának lábkiosztása. A fórum #45-ös témájából.](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    A Delta-2G TX kimenete 5 V-os, nem 3.3 V-os. A TX-szel sorba köthetsz egy ellenállást (100 Ω és
    10 kΩ között) ([fórum #25](https://github.com/makerspet/support/discussions/25)).

### Olcsóbb, házilag épített adapter az LDS02RR-hez

Ha a hivatalos LDS02RR-adapter szállítása túl drága, hajtsd a LiDAR motorját egy TB6612FNG-vel, az
[LDS02RR-ADPT-V030 kapcsolási rajza](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf)
szerint bekötve. A csatlakozó helye látszik a termékfotókon (és a fenti lábkiosztáson,
amely a [fórum #45-ös témájából](https://github.com/makerspet/support/discussions/45) származik), így
nem kell kinyitnod a házat. Az adapter gyártási (CAM/CPL) fájljait már nem adjuk ki.

### Mely ESP32-lábakra kerüljön a LiDAR UART-ja? (ESP32-S3, WROVER)

- **ESP32-S3:** az 1-es hardveres soros port a GPIO17 (TX) és GPIO18 (RX) lábon.
- **ESP32-WROVER:** a GPIO16 és a GPIO17 a PSRAM számára foglalt. Tedd át a LiDAR TX/RX-ét a
  GPIO32/33-ra.

Ha a LiDAR kikapcsol, mielőtt felpörögne (motor-fordulatszám-hiba), növeld a `scan_rpm_err_thresh`
értékét, hogy legyen ideje felgyorsulni.

## B.8 Térképezés és navigáció

### Először készítsd elő a helyszínt

- Takard el (például kartonnal) azokat a tárgyakat, amelyeket a LiDAR nem érzékel: a fekete (nem
  fényvisszaverő) és átlátszó tárgyakat, a lézersík alatti tárgyakat, a nagyon vékony tárgyakat,
  például a ritka, finom hálót, a tükröket és az erősen fényvisszaverő tárgyakat, valamint a
  közeli infravörösben gazdag fénnyel (napfénnyel, izzólámpával) megvilágított tárgyakat.
- A robot nem tud átmenni vastag szőnyegen vagy nagyjából 5 mm-nél (1/5″) magasabb küszöbön.
- Térképezés közben ne változzon a környezet; ne nyiss és ne csukj ajtót.
- Rakj rendet, és hagyj bőven helyet az akadályok között.
- Zárd el a rámpákat. A lejtős padló megdönti a LiDAR lézersíkját, és összezavarja a térképet.

### „Goal Failed” hibák

A robot nem talál biztonságos útvonalat, általában azért, mert az akadályok túl közel vannak
egymáshoz. Nem fogad el olyan útvonalat, amely túl közel halad el egy akadály mellett, még akkor
sem, ha nem érne hozzá.

- Győződj meg róla, hogy tiszta a térképed.
- Távolítsd el az akadályokat, és a megmaradók között hagyj bőven helyet.

![Tiszta térkép.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Lassú PC-n is meghiúsulhat a navigáció. Az olyan hibák, mint a
`Transform data too old when converting from odom to map`, azt jelentik, hogy az odometria
feldolgozása túl sokáig tartott. Zárd be a nagy erőforrásigényű programokat, vagy használj
gyorsabb PC-t.

A sebesség, a biztonsági sáv sugara (inflation radius, vagyis milyen messze marad a robot az
akadályoktól) és a többi beállítás a konténerben, a `/ros_ws/src/makerspet_mini/config/navigation.yaml`
fájlban található ([a GitHubon](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml)).
A hangoláshoz keress rá a „ROS2 Nav2 tuning” kifejezésre; ha jobb értékeket találsz, kérlek, oszd
meg őket a fórumon.

!!! note
    Ha megváltoztattad a robot méretét (saját építésnél), frissítsd a firmware `config.yaml`
    fájljában, az URDF-ben és esetleg a `navigation.yaml` fájlban is
    ([fórum #60](https://github.com/makerspet/support/discussions/60)).

### A térkép ferde vagy torz

Térképezz lassan, egyenes haladásnál és fordulásnál is; a gyors mozgás miatt a SLAM erősen
eltorzítja a térképet. Először ellenőrizd az érzékelőket a
`ros2 launch kaiaai_bringup monitor_robot.launch.py` paranccsal, majd térképezz távirányítással
vezetve. Kezdd egy egyszerű szobával (egy középső akadállyal).

Ha a térkép kifejezetten a robot mozgása közben torzul, ellenőrizd az enkóderek kalibrációját is
(következő pont).

### A térkép torzul, vagy a robot lehajt a térképről (enkóderkalibráció)

A kerék valódi sebessége valószínűleg nem egyezik a parancsolt sebességgel, általában azért, mert
a `config.yaml` fájlban rossz az enkóder PPR-értéke (impulzus/fordulat).

1. Olvasd ki az élő értékeket:

        ros2 param get /pet motor.encoder.ppr

    Ezek is hasznosak: `motor.left.encoder.now`, `motor.right.encoder.now`, `motor.left.rpm.now`,
    `motor.right.rpm.now`, `base.wheel.diameter` és `base.wheel.track`.

2. Számold meg az enkóder impulzusait egy teljes kerékfordulat alatt, és oszd el 4-gyel. A firmware
   a kvadratúra-élek miatt 4-gyel szorozza a beállított PPR-t, ezért az 1× értéket add meg.
3. Állítsd be a helyes PPR-t és egy olyan Max RPM értéket, amelyet a motor ténylegesen el tud érni,
   majd töltsd fel újra a sketch adatait.


### A szken vagy a térkép oldalra csúszik, amikor a robot egyenesen halad

Ha egyenes haladáskor a szken vagy a térkép együtt csúszik a robottal, de a fordulás rendben
látszik (és az odometria kalibrálva van), a LiDAR elforgatva van felszerelve az URDF-beli
koordináta-rendszeréhez képest. Add hozzá a megfelelő yaw-eltolást a lézer csuklójának `rpy`
értékéhez; 180 fokkal elforgatott LiDAR esetén 3.14 rad-ot.

### A robot túl lassan halad navigáció közben

A navigáció sebességét a Nav2 kontrollere szabja meg, nem a távirányítás. A `navigation.yaml`
fájl `controller_server` szakaszában, a `FollowPath` alatt:

- `max_vel_x`: a legnagyobb előremeneti sebesség m/s-ban (alapértelmezés 0.22), ez a legfontosabb.
  Fokozatosan növeld, például 0.30-ra, és a `max_speed_xy` értékét is állítsd ugyanerre.
- `max_vel_theta`: a legnagyobb fordulási sebesség rad/s-ban (alapértelmezés 1.0).
- `acc_lim_x` és `acc_lim_theta`: ha szeretnéd, ezeket is növelheted, hogy a robot hamarabb elérje
  a célsebességet.

A [`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml)
a hajtáslánc határértékeit `max_lin_vel: 0.4` m/s és `max_ang_vel: 7.72` rad/s értékben adja meg (a
200 RPM-es motorra, 90%-ra csökkentve), ezért tartsd a `max_vel_x` értékét jócskán 0.4 alatt.
Nagyobb sebességnél a tervezőnek kevesebb ideje van reagálni, ezért kis lépésekben növeld az
értékeket, és tesztelj.

A szerkesztés után indítsd újra a navigációt. A változás megőrzéséhez commitold a konténert a
futtatott image címkéjével:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### A robot kopogó hangot ad

Ha 3D-nyomtatóval készítetted az alkatrészeket, a szeletelőprogramban állítsd a **Seam Position**
(varrat helye) beállítást **Random** értékre a támasztógörgőnél, különben a varrat kopogást
okozhat. A kerekeknél is tedd ugyanezt, különben a robot kissé imbolyoghat (D függelék).

## B.9 Referencia-kimenet a Serial Monitorban

### Egészséges indulás: csatlakozás a WiFi-hez és a ROS2-t futtató PC-hez

Egy működő robot reset után (a boot ROM sorai nélkül):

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

Ez USB-tápról, kikapcsolt elemekkel készült, ezért nagyjából 1 V a feszültség és nulla a LiDAR
RPM. Bekapcsolt elemekkel az elemeid feszültségét és nem nulla LiDAR RPM-et várhatsz (B.7).

Abból, hogy hol áll meg, tudod, hol keresd a hibát:

- Megáll a `Setting up WiFi KAIA.AI; browse to http://192.168.4.1` sornál: WiFi-beállító mód.
  Csatlakozz a `KAIA.AI` hálózathoz, és végezd el a beállítást (B.5).
- Ismétli a `Connecting to WiFi ...` sort: lásd „Az ESP32 nem csatlakozik a WiFi-hez” (B.5).
- Ismétli a `Connecting to Micro-ROS agent ...` sort: lásd „Az ESP32 csatlakozik a WiFi-hez, de a
  ROS2-t futtató PC-hez nem” (B.5).

### A firmware fel van töltve, de a sketch adatai nem

A készlet ESP32-E modulja ezt írja ki:

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

Töltsd fel a sketch adatait (3. fejezet).
