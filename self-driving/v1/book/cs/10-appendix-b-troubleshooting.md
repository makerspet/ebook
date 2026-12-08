# Příloha B. Řešení problémů a časté dotazy

Nejčastější problémy, seřazené podle příznaků. Nejnovější verzi najdete na
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Stopy hledejte na dvou místech:

- **ESP32.** Připojte ho přes USB, otevřete Serial Monitor (sériový monitor) v Arduino IDE na 115200
  baudech a stiskněte EN (reset). Firmware vypíše svou konfiguraci, průběh připojování a telemetrii
  (viz B.9).
- **ROS2.** Čtěte výstup v shellu, kde jste ROS2 spustili.

## B.1 Kde hledat pomoc

Pokud tato příloha váš problém neřeší, zeptejte se:

- Na fóru podpory: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions).
- Na [serveru Maker's Pet na Discordu](https://discord.gg/3y2JKz5T25).

Přiložte výstup ze Serial Monitoru, celý výstup ROS2, přesný příkaz `docker run`, svůj systém
(Windows s WSL, Ubuntu, virtuální počítač) a fotky zapojení. U problémů s navigací přidejte záznam
obrazovky s RVizem a terminálem a video robota natočené telefonem.

## B.2 Napájení a baterie

### Baterie jsou připojené, ale robot nemá napájení

- Zkontrolujte vypínač ON/OFF na desce.
- Zkontrolujte, že vodiče od baterií vedou do správných šroubových svorkovnic a mají dobrý kontakt.
  Změřte napětí na napájecích svorkách desky.
- Zkontrolujte polaritu. **Přepólování desku spálí.**
- Pohněte bateriemi v pouzdře. Změřte každou baterii a napětí na svorkách pouzdra.
- Zkontrolujte, že při zapnutém vypínači svítí LED napájení na ESP32.

### Můžu místo 6×AA použít Li-Ion články 18650?

Deska BDC-30P je navržená pro alkalické baterie a pro nabíjecí články **nemá žádnou ochranu**.
Pokud je přesto použijete, na základnu 120 mm se vejde držák na 2 články 18650:

- Použijte **chráněné** články zapojené do série (ochrana proti zkratu, nadproudu, přebití,
  hlubokému vybití a podobně).
- Články nabíjejte vyjmuté ve vlastní nabíječce.
- Robot odebírá až asi 3 A trvale a asi 5 A ve špičce; běžná spotřeba je mnohem nižší (viz
  [Spotřeba](#power-consumption)).

Zadní sloupky namontujte do vnějších rezervních otvorů základny, za akumulátor připevněte zarážku
držáku článků dvěma šrouby M3 se zápustnou hlavou a použijte širší límec LiDARu, který odpovídá
poloze zadních sloupků.

!!! warning
    Nabíjecí články používáte na vlastní riziko.

!!! tip
    Pokud držák článků 18650 naráží do sloupků LiDARu, porovnejte sestavu s fotkou úpravy na články
    18650 v kapitole 1: zadní sloupky patří do vnějších rezervních otvorů základny.

### Jaké napětí baterie pohání motory? (Vbat, Vmot, JP2)

Deska napětí baterie (Vbat) **zvyšuje** na napětí motorů (Vmot), s rezervou asi 2 V:

- Pro Vmot 12 V (JP2 spojený, výchozí stav) musí být Vbat asi 6–10 V. Článek LiPo 3S (11.1 V)
  nebude fungovat spolehlivě; použijte sadu 2S (asi 7.4 V).
- Pro Vmot 24 V (JP2 rozpojený) smí být Vbat asi 6–21 V.

JP2 volí výstup Vmot; nepouští na motory přímo napětí baterie.

### Spotřeba {: #power-consumption }

Měřeno s baterií 9 V, ESP32 připojeným k PC s ROS2 přes WiFi (USB odpojené), běžícím LiDARem
LDROBOT LD14P a dvěma motory N20 na 12 V, firmware 0.8.0-iron:

| Stav | Proud z baterie |
|---|---|
| Oba motory vypnuté | asi 240 mA |
| Oba motory naplno, točí se volně | asi 430–450 mA |

## B.3 Motory a enkodéry

### Motor se netočí nebo se chová divně

Začněte mechanikou a zapojením:

- Ujistěte se, že se výstupek sloupku desky nedotýká motoru (viz obrázek). Zablokovaný motor může
  shořet.
- Zkontrolujte, že je vypínač zapnutý (ON) a baterie jsou připojené a čerstvé.
- **Znovu zkontrolujte připojení motorů**, nejčastější problém:
    - Pouzdro konektoru motoru se může vysunout nahoru z pinů. Zatlačte ho zpět úplně dolů.
    - Ujistěte se, že vodiče motoru vedou do správných šroubových svorkovnic.
    - Vodič ve šroubové svorkovnici se může ulomit nebo nemít kontakt. Pro spolehlivé spoje
      postupujte podle kapitoly 1.
- Zkontrolujte zelenou LED na každém motoru. Když nesvítí, enkodér nemá napájení: zkontrolujte
  baterii, vypínač a připojení kabelů na obou koncích.
- Chraňte převodovku před nečistotami; mohou zablokovat ozubená kola a motor spálit.
- Šrouby motoru nepřetahujte. Ohnutý plast (včetně základny) může zachytávat ozubená kola nebo
  disk enkodéru a motor spálit.
- Opatrně roztočte magnet, abyste otočili hřídelí motoru. Měla by se otáčet volně; pokud ne, motor nebo jeho převodovka může být zaseknutá.
- Ohnuté senzory enkodéru se mohou dotýkat kolečka enkodéru. Ohněte je zpět a zkontrolujte, že se
  magnet volně otáčí.

![Výstupek sloupku se nesmí dotýkat motoru, jako je tomu zde.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

Pak otestujte: spusťte v ROS2 dálkové ovládání a stiskem **W** roztočte motory vpřed.

### Motor se vůbec nepohne

- Zkontrolujte, zda magnet enkodéru neblokují kabely.
- Zkontrolujte, že žádný motor není mechanicky zablokovaný.
- Zkontrolujte, že vodiče M1 a M2 jsou pevně připojené k desce.
- Zkontrolujte, že baterie jsou čerstvé.

### Jeden motor funguje, druhý ne

Prohoďte oba motory (viz kapitolu 1). Pokud problém putuje s motorem, je vadný motor nebo jeho
kabel; pokud zůstane na stejné straně, zkontrolujte připojení k desce na této straně.

### Motor se točí plnou rychlostí jedním směrem, ať zadáte cokoli

Vpřed, vzad i stop dávají stejný výsledek.

- Prohoďte vodiče enkodéru ENCA a ENCB u tohoto motoru.
- Zkontrolujte, že oba vodiče enkodéru jsou spolehlivě připojené.

### Motor se točí jen plnou rychlostí, ale směr mění

Některý vodič enkodéru má pravděpodobně špatný kontakt, na desce nebo u motoru.

### Oba motory se točí jednou pevnou rychlostí a opakované stisknutí klávesy ji nezmění

Obvykle jde o zapojení motorů. Zkuste prohodit M+ a M− a/nebo ENCA a ENCB
([fórum #63](https://github.com/makerspet/support/discussions/63)).

### Motor se točí opačně, ale jinak reaguje správně

Prohoďte vodiče ENCA a ENCB motoru a pak prohoďte jeho vodiče M1 a M2.

### Motor se točí nerovnoměrně

- Zkontrolujte, zda nemáte uvolněné spoje vodičů.
- U motorů jiných výrobců (ne od Maker's Pet) možná budete muset v `config.yaml` doladit koeficienty
  PID motoru.

### Motor náhle mění rychlost

Zkontrolujte pájení na desce enkodéru motoru a uvolněné součástky přepájejte.

![Špatně zapájený Hallův senzor na desce enkodéru N20.](yt:jNF1pKFe9b8@0:02)

### Motor se po zapnutí točí plnou rychlostí, ještě než se připojí WiFi

Některé GPIO na ESP32 pro ovladač motorů jsou během startu nebo resetu nezapojené (plovoucí) nebo
v úrovni HIGH, a motor se točí plnou rychlostí, dokud řízení nepřevezme firmware. Nejde o chybu
zapojení. Nastavte tyto piny na LOW příkazem `digitalWrite(pin, LOW);` hned na začátku `setup()`.

### Motor se netočí, nemění rychlost nebo nezastaví (externí ovladač motorů)

Se samostatnou deskou ovladače motorů firmware řídí vstupy IN1/IN2 ovladače pomocí PWM. Fungují
TB6612FNG, DRV8871, DRV8833, DRV8835 i L298N. Nutné jsou dvě věci:

1. **Držte povolovací (enable) piny ovladače v HIGH**, jinak se motor nepohne. U TB6612FNG připojte
   PWMA, PWMB a STBY na HIGH; u L298N piny ENA a ENB (propojkami na desce nebo na 5 V). Buď je
   zapojte na HIGH, nebo přidejte `digitalWrite(PWMA, HIGH);` (a tak dále) na začátek `setup()`.
2. **Nastavte typ ovladače v `config.yaml`** (pro tyto ovladače `IN1_IN2`) a přiřaďte GPIO každého
   motoru. Pokud se kolo točí opačně nebo nezastaví, prohoďte u toho motoru `in1`/`in2` nebo
   `a`/`b` jeho enkodéru.

Viz [hotový příklad s TB6612FNG](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/),
schéma níže ([fórum #24](https://github.com/makerspet/support/discussions/24))
a [popis konfiguračního souboru](https://blog.kaia.ai/kaiaai-configuration-file). Zvolte libovolné
GPIO v rámci omezení ESP32
([ESP32](https://makerspet.com/blog/esp32-gpio-limitations/),
[ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/)).
L298N zapojený tímto způsobem funguje s neupraveným firmwarem i `config.yaml`
([fórum #77](https://github.com/makerspet/support/discussions/77)).

![Zapojení TB6612FNG k ESP32 se 30 piny; čísla GPIO jsou příklad. Z fóra #24.](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### Motor BLDC s vestavěným řadičem (typ ESC, výstup FG)

Pětivodičové motory BLDC „typu ESC“ mají vestavěný ovladač, takže externí ESC nepotřebujete.
V `config.yaml` nastavte `motor.driver.type: PWM_CW` a `motor.encoder.type: FG` a pak pro každou
stranu přiřaďte GPIO pro FG, PWM a CW.

- FG hlásí jen rychlost, ne směr; směr se řídí vstupem CW/CCW.
- PID potřebuje zhruba 1000 PPR. Signál FG s nízkým PPR dělá řízení v nízkých rychlostech trhavým.

!!! warning
    Vstupy PWM a CW motoru BLDC mohou být interně vytažené na 12 V nebo 24 V, což ESP32 poškodí.
    Použijte převodník logických úrovní.

### Můžu místo enkodérů kol použít IMU (BNO055, MPU6050)?

Ne. Vestavěná podpora IMU není a PID motorů potřebuje enkodéry k řízení otáček. Mapovat
a navigovat můžete bez odometrie (volba v `navigation.yaml`), ale ne bez enkodérů. Streamování
z IMU je možné, ale ne triviální: spojení WiFi/UDP část rychle posílaných paketů z IMU ztrácí.

## B.4 Arduino IDE: kompilace a nahrávání

### Kompilace selže s hlášením „This code runs on ESP32“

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

Vyberte svou desku v **Tools → Board → ESP32 Arduino** (obvykle ESP32 Dev Module). Pokud tam ESP32
Arduino chybí, přidejte balíček desek ESP32 od Espressifu (kapitoly 2 a 8).

### Jakou verzi balíčku desek ESP32 použít?

Použijte **2.0.17**.

- Ne 2.0.15: má rozbitý HardwareSerial, takže LiDAR nevrací žádná data. Použijte 2.0.16 nebo novější.
- Ne 3.x: odstranila `ledcAttachPin` a `ledcSetup`, takže se firmware nezkompiluje.

### „use of deleted function MotorController()“ nebo „ledcAttachPin was not declared“

Správce knihoven (Library Manager) v Arduino IDE 2.x může potichu nahradit knihovny MotorController
a PID z firmwaru stejnojmennými knihovnami. Zkopírujte knihovny z firmwaru zpět do složky knihoven
Arduina a přejmenujte je (například na `MotorController_kaia`).

Řádky `#include` ve sketchi měnit nemusíte: Arduino hledá knihovny podle hlavičkových souborů, ne
podle názvů složek. Případně Arduino IDE přeinstalujte načisto a žádné knihovny třetích stran
neinstalujte; používejte jen ty, které jsou přibalené k firmwaru.

### Nahrávání selže s hlášením „Failed to connect to ESP32: No serial data received“

Nahrávání se zastaví u `Connecting......`:

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

Zkuste to znovu a jakmile se objeví `Connecting...`, podržte tlačítko **BOOT** na ESP32 na 3–5
sekund a pak ho pusťte. Totéž platí pro nahrávání dat sketche (SPIFFS). Některé desky BOOT vůbec
nepotřebují.

### Nahrávání na Ubuntu selže: „No module named 'serial'“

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

Nainstalujte pyserial (kapitola 8):

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### Arduino IDE nenajde port COM pro ESP32

- Ujistěte se, že ESP32 má napájení a svítí jeho LED napájení.
- Zkuste jiný kabel USB. Některé jsou **jen nabíjecí**, bez datových vodičů.
- Převodník USB na sériovou linku na ESP32 může selhat. Zkuste ESP32 na jiném PC a jiné ESP32 na
  svém.

### Nahrávání SPIFFS selže: „No port specified“ nebo „Could not open COM3“

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

Restartujte Arduino IDE a zkuste to znovu.

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- **Zavřete Serial Monitor**, to je nejčastější příčina; drží port obsazený.
- Ujistěte se, že ESP32 je připojené a jeho sériový port USB funguje.
- Zkuste jiné PC nebo jiné ESP32.

### Nahrávání SPIFFS selže: „SPIFFS_write error(-10010)“

```
SPIFFS_write error(-10010): unknown
error adding file!
```

Některý název souboru ve složce `data` sketche je příliš dlouhý. Držte názvy do 30 znaků.

### Nahrávání SPIFFS selže: „This chip is ESP32-S3 not ESP32“

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

Vyberte v Arduino IDE správnou desku.

### V Arduino IDE 2.x chybí příkaz pro nahrání SPIFFS

Arduino IDE 2.x potřebuje samostatný plugin pro nahrávání SPIFFS (kapitola 2): zkopírujte celý
obsah složky `.arduinoIDE` pluginu do `C:\Users\<your user name>\.arduinoIDE\plugins\` a IDE
restartujte. Pokud se příkaz stále neobjeví, nainstalujte vedle verze 2.x i Arduino IDE 1.8.19
s jeho pluginem SPIFFS ([fórum #87](https://github.com/makerspet/support/discussions/87)).

### Nahrávání SPIFFS na Ubuntu selže bez udání důvodu

Plugin sestaví obraz, o nahrání se zřejmě vůbec nepokusí a selže:

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

Nahrajte data sketche z PC s Windows. Jednomu staviteli se to stávalo pokaždé s Arduino IDE 1.8.19
na Ubuntu 24.04; Arduino IDE 2.x ve Windows fungovalo
([fórum #70](https://github.com/makerspet/support/discussions/70)).

### Serial Monitor vypisuje nesmysly

- Nastavte Serial Monitor na 115200 baudů.
- Stiskněte tlačítko EN (reset) na ESP32. Nesmysly se často objeví hned po nahrání firmwaru.

### Které desky ESP32 jsou podporované?

ESP32, ESP32-S3 a ESP32-E. Každá má odpovídající konfigurační soubor ve
[složce data](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data) firmwaru. Deska ze
stavebnice používá výchozí [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml).

!!! warning
    Konfigurace pro ESP32-S3 na obyčejném ESP32 (nebo naopak) může způsobit, že deska bude stále
    startovat do režimu nastavení WiFi (AP): konfigurace používají pro tlačítko reset jiné GPIO,
    takže se tlačítko jeví jako trvale stisknuté.

## B.5 WiFi a připojení k PC s ROS2

### Co vám říká LED aktivity na ESP32

| LED | Význam |
|---|---|
| Svítí trvale | Režim AP: ESP32 provozuje vlastní hotspot WiFi `KAIA.AI` pro nastavení |
| Bliká pomalu, jednou za sekundu | Připojuje se k vaší WiFi |
| Bliká velmi pomalu, jednou za 20 sekund | Připojeno k WiFi, připojuje se k PC s ROS2 |
| Bliká rychle | Připojeno k PC s ROS2 |

### Jak resetovat nastavení WiFi

Když chcete znovu zadat název a heslo WiFi nebo IP adresu svého PC:

1. Zapněte napájení ESP32 (přes USB nebo z baterií).
2. Stiskněte tlačítko reset (EN) na ESP32.
3. Do jedné sekundy stiskněte a držte BOOT. LED bliká velmi rychle.
4. Držte BOOT, dokud LED nezačne svítit trvale.
5. Pusťte BOOT. ESP32 se restartuje v režimu AP (nastavení WiFi).
6. Připojte telefon nebo PC k WiFi `KAIA.AI`, otevřete `http://192.168.4.1`, zadejte nastavení
   a klikněte na **Connect**. Connect nastavení uloží a ESP32 restartuje; tlačítko pro uložení tam
   není.

!!! tip
    Při připojení ke `KAIA.AI` můžete zkontrolovat, co ESP32 uložilo, na adrese
    `http://192.168.4.1/network.yaml` (nastavení WiFi) a `http://192.168.4.1/config.yaml`
    (konfigurace desky) ([fórum #93](https://github.com/makerspet/support/discussions/93)).

### ESP32 se nepřipojí k WiFi

- Zkontrolujte zadaný název a heslo WiFi.
- Vaše WiFi musí být **2.4 GHz**; ESP32 nepodporuje 5 GHz.
- Stiskněte tlačítko reset (EN) na ESP32. Často to pomůže, pokud je WiFi nastavená správně.
- Ujistěte se, že jste nahráli správný `config.yaml` pro svou desku (viz další položku).
- Resetujte nastavení WiFi (viz výše) a zadejte nastavení znovu.

### ESP32 vždy spustí nastavení WiFi: „BOOT button pressed“

ESP32 se nikdy nepřipojí k vaší WiFi. Místo toho Serial Monitor při každém startu ukáže tlačítko
BOOT jako stisknuté a ESP32 spustí svůj hotspot `KAIA.AI` pro nastavení, i když se tlačítka
nedotýkáte:

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

Tlačítko BOOT je téměř jistě v pořádku. V datech sketche je špatný `config.yaml` pro vaši desku.
Desky, které firmware podporuje, mají tlačítko BOOT na různých pinech GPIO. Konfigurace pro jinou
desku ukazuje na pin, který vaše deska nepoužívá, a firmware tento pin čte jako stisknuté tlačítko.

Opravíte to tak, že jako data sketche nahrajete konfiguraci, která odpovídá vaší desce (kapitola 3).
Pro řídicí desku Maker's Pet BDC-30P ze stavebnice s modulem Maker's Pet ESP32-E se 30 piny je to
výchozí [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml).

### ESP32 se připojí k WiFi, ale ne k PC s ROS2

Serial Monitor stále vypisuje `Connecting to Micro-ROS agent ...` bez `success`.

- Ujistěte se, že běží kontejner `kaiaai/kaiaai:iron` a že jste v něm spustili
  `ros2 launch kaiaai_bringup physical.launch.py`.
- Ujistěte se, že robot i PC jsou ve stejné místní síti WiFi.
- WiFi v kavárnách, restauracích a na univerzitách často brání zařízením, aby spolu komunikovala
  („izolace klientů“). Vyzkoušejte hotspot z telefonu
  ([fórum #69](https://github.com/makerspet/support/discussions/69)).
- Ujistěte se, že firewall na vašem PC přijímá příchozí místní spojení.
- Zkuste vypnout antivirus. (Avast začal tyto porty blokovat v prosinci 2025.)
- Zkontrolujte, zda se nezměnila IP adresa vašeho PC. Pokud ano, resetujte nastavení WiFi a zadejte
  novou adresu.

- Jako poslední možnost navažte publikované porty v příkazu `docker run` na IPv4 adresu svého PC.
  To pomohlo uživateli Windows, který robota mohl pingnout
  ([fórum #93](https://github.com/makerspet/support/discussions/93)):

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### Časté chyby CRC nebo „message(s) lost“

Časté řádky `RESULT_CRC_ERROR` a `N message(s) lost` ve výstupu ROS2 (a zasekávání RVizu s hlášením
„queue full“) téměř vždy znamenají ztracené pakety WiFi, ne vadu LiDARu.

- Mějte robota i PC blízko routeru WiFi.
- Použijte vyhrazenou síť 2.4 GHz a během provozu robota se vyhněte velké zátěži WiFi: streamování
  videa, velkým stahováním, synchronizaci s cloudem (například OneDrive).
- Zkontrolujte, že PC nemá nedostatek výkonu CPU nebo paměti a že baterie nejsou vybité.
- Držte anténu na plošném spoji ESP32 pár centimetrů od mědi a jiných desek, nad ní i pod ní,
  s koncem s anténou a USB otočeným ven. Nevkládejte ESP32 mezi LiDAR a hlavní desku. Dejte přednost
  modulu, jehož anténa přečnívá přes okraj desky.
- Pokud se to děje jen u jednoho robota, zkuste ověřeně funkční ESP32. Některé moduly vysílají
  špatně ([fórum #47](https://github.com/makerspet/support/discussions/47)).

### Chyby micro-ROS v Serial Monitoru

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

Stiskněte tlačítko reset (EN) na ESP32.

## B.6 Docker a ROS2 na PC

### `docker run` nebo `docker pull` selže: „error during connect“

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

Docker engine neběží. Spusťte Docker Desktop a zkuste to znovu.

### `docker run` selže: „Ports are not available“

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

Restartujte PC s Windows.

### `docker run` selže: název kontejneru „/makerspet“ je už použitý

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

Kontejner `makerspet` z minula stále běží. Zastavte ho a spusťte `docker run` znovu:

```
docker container stop makerspet
```

Abyste tomu předešli, po skončení ukončete všechny shelly kontejneru, místo abyste jen zavřeli okno
PowerShellu.

### RViz nebo jiné grafické rozhraní se nespustí: „could not connect to display“

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

Ve Windows spusťte X server dřív, než spustíte jakékoli grafické rozhraní. Na Ubuntu zkontrolujte,
že jste použili příkaz `docker run` pro Ubuntu (kapitola 8), ne ten pro Windows.

### X11 se mi nedaří zprovoznit: zobrazte grafická rozhraní přes VNC

Použijte VNC (například místo XQuartz na Macu); TigerVNC a Xfce jsou v obrazu. Spusťte kontejner
a server VNC a pak připojte prohlížeč VNC na `localhost:5901`:

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### Příkaz ROS2 se neukončí ani po Ctrl-C

Z jiného okna Bash v kontejneru vypište procesy příkazem `ps -al` a zaseknuté procesy `ros2`
a `python3` ukončete příkazem `kill` podle PID (zde 334 a 272):

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### Instalace WSL2 ve Windows selže

Postupujte podle [návodu k instalaci WSL](https://learn.microsoft.com/en-us/windows/wsl/install)
a [stránky o řešení problémů s WSL](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting)
od Microsoftu. Jako poslední možnost spusťte Ubuntu ve virtuálním počítači (příloha A); ROS2 bude
pomalé.

### Jak si zachovat změny po restartu kontejneru?

Nový kontejner z obrazu přijde o změny provedené ve starém. Uložte běžící kontejner do obrazu; pro
zálohu mimo PC ho nahrajte do vlastního repozitáře na Docker Hubu:

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

Pro obraz s Jazzy použijte `kaiaai/kaiaai:jazzy`.

!!! warning
    Neukládejte ani nezveřejňujte obraz, který obsahuje tajné údaje, například přihlašovací údaje
    k WiFi.


### Ovládání více robotů z jednoho PC

Nejjednodušší je jeden kontejner Dockeru na robota, každý s vlastním `--name` a vlastním portem UDP
na hostiteli. V nastavení WiFi každého robota zadejte jeho port:

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

Pro skutečné jmenné prostory topiců upravte soubory YAML v `/ros_ws/src/makerspet_mini/config`
(například [`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml))
ve stylu Turtlebot3. S obrazem Jazzy dostane každý kontejner vlastní síť, takže `--ipc=host` není
potřeba.

### ROS2 na Raspberry Pi (ARM64)

Obraz Dockeru je jen pro x86-64, takže na desce ARM64, jako je Raspberry Pi, nainstalujte ROS2
přímo do systému:

1. Nainstalujte na Pi Ubuntu 22.04.
2. Nainstalujte ROS2 Iron skriptem
   [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh)
   (nebo podle oficiálního návodu k ROS2 Iron pro Ubuntu).
3. Nainstalujte doplňky Kaia.ai skriptem
   [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh).

Pro ROS2 Jazzy použijte Ubuntu 24.04 se skripty
[`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh)
a [`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh).

!!! note
    Robot ze stavebnice nemá na palubě Raspberry Pi; Pi jen nahrazuje PC.

## B.7 LiDAR

Kontrolujte v tomto pořadí: LiDAR se točí, ESP32 zachytává jeho data, data se dostanou do ROS2.

### LiDAR se netočí

LiDAR by se měl roztočit, jakmile se robot připojí k PC s ROS2. Pokud ne:

- Zkontrolujte zapojení LiDARu.
- Zkontrolujte, že váš model je na [seznamu podporovaných LiDARů](https://github.com/kaiaai/kaiaai).
- Ujistěte se, že firmware i ROS2 jsou nastavené pro váš model (viz níže). Obojí má výchozí model
  LDROBOT LD14P.

### Zkontrolujte, že ESP32 zachytává data z LiDARu

Když se LiDAR točí, sledujte telemetrii v Serial Monitoru. **LiDAR RPM nesmí být nula:**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

`LiDAR RPM 0.00` znamená, že ESP32 nedostává z LiDARu žádná data. Zkontrolujte zapojení a nastavení
modelu.

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    Podobně vypadající modely nemusí být kompatibilní. Stavitel s LDROBOT LD14 (ne LD14P) viděl
    `LiDAR RPM 0.00` a v RVizu žádný sken; LD14P problém vyřešil
    ([fórum #62](https://github.com/makerspet/support/discussions/62)).

### Zkontrolujte, že data z LiDARu docházejí do ROS2

Spusťte RViz:

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

Měli byste vidět živé body z LiDARu. Pokud ne, čtěte výstup ROS2 v terminálu:

- Zkontrolujte vypsaný model LiDARu (`LDS model ...`). Pokud není váš, je špatně nastavená strana
  ROS2 (viz níže).
- Hledejte chyby CRC a řádky „message(s) lost“. Způsobuje je nespolehlivá WiFi (B.5), ale také
  špatný model LiDARu v konfiguraci ROS2.

![Vypíše se očekávaný model LiDARu; „message(s) lost“ znamená ztracené pakety WiFi. Z fóra #25.](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### Jiný LiDAR než LD14P

Model změňte na **dvou** místech:

1. **Ve firmwaru.** V sekci `lidar:` souboru `config.yaml` zakomentujte všechny řádky `model:`
   kromě svého a pak znovu nahrajte data sketche. Při startu by měl Serial Monitor vypsat
   `LIDAR model` a váš model.
2. **V ROS2.** V kontejneru nastavte `lidar_model` v `/ros_ws/src/makerspet_mini/config/telem.yaml`
   (například `3IROBOTIX-DELTA-2G`). Aby změna zůstala, uložte kontejner do obrazu (B.6).

([fórum #25](https://github.com/makerspet/support/discussions/25).) Návody k zapojení (v angličtině):

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![Delta-2G připojený ke konektoru LiDARu na BDC-30P. Z fóra #25.](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![Zapojení pinů konektoru LDS02RR. Z fóra #45.](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    TX u Delta-2G má výstup 5 V, ne 3.3 V. Do série s TX můžete zapojit rezistor (100 Ω až 10 kΩ)
    ([fórum #25](https://github.com/makerspet/support/discussions/25)).

### Levnější domácí adaptér pro LDS02RR

Pokud je doprava oficiálního adaptéru LDS02RR příliš drahá, řiďte motor LiDARu pomocí TB6612FNG
zapojeného podle [schématu LDS02RR-ADPT-V030](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf).
Umístění konektoru je vidět na fotkách produktu (a v zapojení pinů výše,
z [fóra #45](https://github.com/makerspet/support/discussions/45)), takže pouzdro nemusíte otevírat.
Výrobní soubory adaptéru (CAM/CPL) se už nezveřejňují.

### Které piny ESP32 pro UART LiDARu? (ESP32-S3, WROVER)

- **ESP32-S3:** hardwarový sériový port 1 na GPIO17 (TX) a GPIO18 (RX).
- **ESP32-WROVER:** GPIO16 a GPIO17 jsou vyhrazené pro PSRAM. Přesuňte TX/RX LiDARu na GPIO32/33.

Pokud se LiDAR vypne dřív, než dosáhne rychlosti (chyba otáček motoru), zvyšte
`scan_rpm_err_thresh`, aby měl čas se roztočit.

## B.8 Mapování a navigace

### Nejdřív připravte prostor

- Zakryjte (například kartonem) předměty, které LiDAR nezachytí: černé (neodrážející) a průhledné
  předměty, předměty pod rovinou laseru, velmi tenké předměty, jako je jemná řídká síťka, zrcadla
  a silně odrazivé předměty a předměty osvětlené světlem s velkým podílem blízkého infračerveného
  záření (slunce, žárovky).
- Robot nepřejede tlustý koberec ani prahy vyšší než asi 5 mm (1/5″).
- Během mapování udržujte scénu v klidu; neotevírejte ani nezavírejte dveře.
- Ukliďte nepořádek a mezi překážkami nechte hodně místa.
- Rampy zablokujte. Šikmá podlaha naklání rovinu laseru LiDARu a mapu rozhází.

### Chyby „Goal Failed“

Robot nemůže najít bezpečnou cestu, obvykle proto, že jsou překážky příliš blízko u sebe. Odmítne
cestu, která vede příliš blízko překážky, i když se jí nedotkne.

- Ujistěte se, že máte čistou mapu.
- Odstraňte překážky a mezi zbývajícími nechte hodně místa.

![Čistá mapa.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Navigace může selhávat i kvůli pomalému PC. Chyby jako
`Transform data too old when converting from odom to map` znamenají, že zpracování odometrie trvalo
příliš dlouho. Zavřete náročné programy nebo použijte rychlejší PC.

Rychlost, poloměr nafouknutí překážek (inflation radius, jak daleko se robot drží od překážek)
a další nastavení najdete v kontejneru v `/ros_ws/src/makerspet_mini/config/navigation.yaml`
([na GitHubu](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml)).
K ladění hledejte „ROS2 Nav2 tuning“; pokud najdete lepší hodnoty, podělte se o ně prosím na fóru.

!!! note
    Pokud jste změnili velikost robota (vlastní stavba), upravte ji ve firmwaru v `config.yaml`,
    v URDF a případně v `navigation.yaml`
    ([fórum #60](https://github.com/makerspet/support/discussions/60)).

### Mapa je zkosená nebo zdeformovaná

Mapujte pomalu, při jízdě rovně i při otáčení; rychlý pohyb způsobí, že SLAM mapu silně zkosí.
Nejdřív zkontrolujte senzory příkazem `ros2 launch kaiaai_bringup monitor_robot.launch.py` a pak
mapujte ručním řízením přes dálkové ovládání. Začněte jednoduchou místností (s jednou překážkou
uprostřed).

Pokud se mapa deformuje právě při pohybu robota, zkontrolujte také kalibraci enkodérů (další
položka).

### Mapa se deformuje nebo robot ujíždí z mapy (kalibrace enkodérů)

Skutečná rychlost kol pravděpodobně neodpovídá zadané rychlosti, obvykle proto, že je v `config.yaml`
špatně PPR enkodéru (počet pulzů na otáčku).

1. Přečtěte aktuální hodnoty:

        ros2 param get /pet motor.encoder.ppr

    Hodí se také: `motor.left.encoder.now`, `motor.right.encoder.now`, `motor.left.rpm.now`,
    `motor.right.rpm.now`, `base.wheel.diameter` a `base.wheel.track`.

2. Spočítejte tiky enkodéru za jednu celou otáčku kola a vydělte je 4. Firmware nastavené PPR
   násobí 4 kvůli hranám kvadraturního signálu, takže zadejte hodnotu 1×.
3. Nastavte správné PPR a Max RPM, kterého motor skutečně dosáhne, a pak znovu nahrajte data
   sketche.


### Sken nebo mapa ujíždí do strany, když robot jede rovně

Pokud sken nebo mapa ujíždí spolu s robotem při jízdě rovně, ale otáčení vypadá správně (a odometrie
je zkalibrovaná), je LiDAR namontovaný pootočený vůči svému rámci v URDF. Přidejte odpovídající
posun kolem svislé osy (yaw) do `rpy` kloubu laseru; pro LiDAR otočený o 180 stupňů přidejte 3.14
rad.

### Robot jede při navigaci příliš pomalu

Rychlost při navigaci určuje kontrolér Nav2, ne dálkové ovládání. V `navigation.yaml`, v sekci
`controller_server`, pod `FollowPath`:

- `max_vel_x`: maximální rychlost vpřed v m/s (výchozí 0.22), ta hlavní. Zvyšujte ji postupně,
  například na 0.30, a stejnou hodnotu nastavte i pro `max_speed_xy`.
- `max_vel_theta`: maximální rychlost otáčení v rad/s (výchozí 1.0).
- `acc_lim_x` a `acc_lim_theta`: tyto hodnoty můžete zvýšit, aby robot dosáhl cílové rychlosti
  dřív.

[`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml)
uvádí limit pohonu `max_lin_vel: 0.4` m/s a `max_ang_vel: 7.72` rad/s (pro motor 200 RPM, sníženo
na 90 %), takže `max_vel_x` držte s rezervou pod 0.4. Vyšší rychlost nechává plánovači méně času na
reakci, proto hodnoty zvyšujte po malých krocích a testujte.

Po úpravě znovu spusťte navigační launch soubor. Aby změna zůstala, uložte kontejner do obrazu
s tagem obrazu, který používáte:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### Robot ťuká

Pokud jste díly tiskli na 3D tiskárně, nastavte ve sliceru pro opěrný váleček **Seam Position**
(poloha švu) na **Random**, jinak může šev způsobovat ťukání. Totéž udělejte u kol, jinak se robot
může mírně kývat (příloha D).

## B.9 Referenční výstup Serial Monitoru

### Správný start: připojeno k WiFi a k PC s ROS2

Funkční robot po resetu (řádky boot ROM jsou vynechané):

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

Výpis byl pořízen při napájení z USB s vypnutými bateriemi, proto asi 1 V a nulové otáčky LiDARu.
Se zapnutými bateriemi čekejte napětí svých baterií a nenulové LiDAR RPM (B.7).

Podle toho, kde se výpis zastaví, poznáte, kde hledat:

- Zastaví se u `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`: režim nastavení WiFi.
  Připojte se ke `KAIA.AI` a WiFi nastavte (B.5).
- Opakuje `Connecting to WiFi ...`: viz „ESP32 se nepřipojí k WiFi“ (B.5).
- Opakuje `Connecting to Micro-ROS agent ...`: viz „ESP32 se připojí k WiFi, ale ne k PC s ROS2“
  (B.5).

### Firmware je nahraný, ale data sketche chybí

ESP32-E ze stavebnice vypíše:

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

Nahrajte data sketche (kapitola 3).
