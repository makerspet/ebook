# A könyvről

Ez a lépésről lépésre haladó útmutató egy zacskó alkatrésztől a saját LiDAR-os robotodig vezet,
amely feltérképezi az otthonodat, és magától eljut bármelyik pontra, amelyre a térképen
rákattintasz. Összeszereled, feltérképezed vele a lakást, programozod, végül egy MI-asszisztensre
bízod a vezetését. A könyv a Maker's Pet videókurzusomat követi, kiegészíti a javításokkal és
tippekkel, amelyeket a videók felvétele után az építőktől összegyűjtöttem, és mindezt egy helyen
adja a kezedbe, hogy a munkapad mellett olvashasd.


## Mit fogsz megépíteni

A robot átmérője körülbelül 120 mm. Egy ESP32 mikrovezérlő, amelyet az Arduino IDE-vel
programozol, két enkóderes N20-as hajtóműves motort hajt, és egy forgó LiDAR-távolságérzékelőt
olvas. Az ESP32 WiFi-n keresztül kommunikál a PC-den futó ROS 2-vel (Robot Operating System). A
nehéz munkát a ROS 2 végzi: térképet épít, kiszámolja, hol van a robot, és az akadályokat
kikerülő útvonalat tervez.

Ha elkészült, a robotod:

- **Teljesen önállóan feltérképezi az otthonodat** SLAM és frontier-alapú felfedezés segítségével
- **Magától eljut** bármelyik helyre, amelyet a térképen kiválasztasz, és közben kikerüli az akadályokat
- **Kézzel is vezethető** a PC billentyűzetéről
- **Élőben mutatja a LiDAR méréseit** a képernyődön
- **3D-s szimulációban is fut**, ahol egy virtuális világot térképez fel és navigál benne
- **Újraprogramozható** Pythonban vagy C++-ban, hogy megváltoztasd a viselkedését, vagy feldolgozd az érzékelői adatait

![A kész robot önállóan navigál, mellette az élőben épülő térkép.](frames/finished_robot_navigating_on_its_own.jpg)

## Amire szükséged lesz

- **A robot alkatrészei.** A Maker's Pet *Arduino/ROS2 Self-Driving Robot 120mm Build Pack*
  építőkészlet (BLD-120MM-PACK) mindent tartalmaz, többek között a BDC-30P meghajtópanelt, egy
  Maker's Pet ESP32-E fejlesztőmodult és egy LDROBOT LD14P LiDAR-t. Ha van 3D-nyomtatód, a
  műanyag alkatrészeket magad is kinyomtathatod; a nyomtatási fájlok listája a D függelékben
  található.
- **Hat AA alkáli elem.**
- **Egy PC** Windows 10/11 vagy Ubuntu 22.04 rendszerrel. A PC futtatja a robot „agyát”, így minél
  gyorsabb, annál gördülékenyebb a térképezés és a navigáció.
- **Egy 2.4 GHz-es WiFi-hálózat**, amelyhez a robot és a PC is csatlakozni tud. Az ESP32 nem
  tudja használni az 5 GHz-es sávot.
- **Egy USB-adatkábel** az ESP32-höz. Egyes kábelek csak tápellátásra alkalmasak, ezekkel nem fog
  működni.
- **Egy kis csavarhúzó és egy blankolófogó.**

Robotikai tapasztalatra nincs szükség.

**A hardver opcionális.** Fizikai robot nélkül is tanulhatsz. A 6. fejezetben egy szimulált robot
fut egy 3D-s világban a PC-den: vezeted, feltérképezel vele egy szobát, és célpontokhoz küldöd. A 7.
fejezet programjai a szimulált roboton is futnak. Csak egy PC kell hozzá.

**Mennyi ideig tart.** Ha építettél már hasonló készletet, számolj nagyjából egy-egy órával a
szoftvertelepítésre, az összeszerelésre és az üzembe helyezésre. Az első építéshez szánj rá egy
napot.

## A könyv felépítése

| Fejezet | Mit csinálsz | Videó |
|---|---|---|
| 1. Szereld össze a robotot | Összeállítod a mechanikus és elektromos részeket | 5 perc |
| 2. Telepítsd a szoftvereket Windows PC-re | Telepíted az Arduino IDE-t, a firmware-t, a WSL2-t, a Dockert és egy X-szervert | 7 perc |
| 3. Töltsd fel a firmware-t, és helyezd üzembe a robotot | Flasheled az ESP32-t, csatlakoztatod a WiFi-hez, és teszteled a motorokat és a LiDAR-t | 9 perc |
| 4. Térképezd fel az otthonod a robot kézi vezetésével | Billentyűzettel vezeted a robotot, és elkészíted az első térképedet | 6 perc |
| 5. Hagyd, hogy a robot felfedezzen és önállóan közlekedjen | Önálló felfedezés és navigáció célpontokhoz | 6 perc |
| 6. Gyakorolj szimulációban | Ugyanaz a térképezés és navigáció 3D-s szimulátorban, hardver nélkül | 10 perc |
| 7. Programozd a robotodat | Két Python-program („Fordulj a legközelebbi tárgy felé”, „Kövess engem”), aztán egy MI-asszisztens vezet | |
| 8. Ha inkább Ubuntu PC-t használsz | A 2. és a 3. fejezet Linuxon | 13 perc |
| A függelék | Ubuntu futtatása virtuális gépen Windows alatt | 6 perc |
| B függelék | Hibaelhárítás és GYIK | |
| C függelék | Gyorsreferencia: parancsok, LED-jelzések és linkek | |
| D függelék | A robot műanyag alkatrészeinek 3D-nyomtatása | |

<div class="keep" markdown="1">
Válaszd ki az utadat:

- **Windows PC:** 1. → 2. → 3. → 4. → 5. fejezet.
- **Ubuntu PC:** 1. → 8. → 4. → 5. fejezet.
- **Még nincs robotod?** Telepítsd a PC-s szoftvereket (2. vagy 8. fejezet, az Arduinós részek
  kihagyásával), aztán ugorj egyenesen a 6. és a 7. fejezetre.
</div>

Minden fejezet a videójára mutató linkkel kezdődik. Az illusztrációk a videó képkockái, így ha
egy lépés nem világos a képről, megnézheted a videó megfelelő részét.

<div class="page-break"></div>

## Jelölések

A begépelendő parancsok így jelennek meg:

```
docker container stop makerspet
```

A `docker` kezdetű parancsok Windows PowerShell- (vagy Ubuntu-terminál-) ablakban futnak; a `ros2`
kezdetűek a robotszoftver Linux-shelljében, amelynek megnyitását a 3. fejezet mutatja be.

!!! update "A videó felvétele óta"
    Az ilyen keretek a videók közzététele után készült javításokat és kiegészítéseket jelölik.
    Ha a könyv és egy videó eltér egymástól, a könyvet kövesd.

!!! tip
    A tippek megkönnyítenek egy lépést, vagy megóvnak egy gyakori hibától.

!!! warning
    A figyelmeztetések a robotodat, az elemeidet vagy a PC-det védik. Kérlek, ne ugord át őket.

## Szoftververziók

Ez a kiadás a Kaia.ai 0.8.0 firmware-hez (ROS 2 Iron), az ESP32 Arduino panelcsomag 2.0.17-es
verziójához és a `kaiaai/kaiaai:iron` Docker-image-hez készült. Elérhető egy ROS 2 Jazzy image is,
a `kaiaai/kaiaai:jazzy`; lásd a 8. fejezetet.

<div class="page-break"></div>

## Nyílt forráskód, és hol kaphatsz segítséget

A projekt minden része nyílt forráskódú. A robotszoftver Apache 2.0 licenc alatt érhető el, így
nyugodtan forkold és módosítsd; kérlek, tüntesd fel az eredeti forrást.

Ha elakadsz, először nézd meg a B függeléket. Ha nem találod benne a problémádat, kérdezz a
támogatási fórumon:
[github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions), vagy a
[Maker's Pet Discord-szerverén](https://discord.gg/3y2JKz5T25). A naprakész összeszerelési
jegyzetek mindig itt találhatók:
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Jó építést!
