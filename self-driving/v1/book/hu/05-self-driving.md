# 5. Hagyd, hogy a robot felfedezzen és önállóan közlekedjen

Videó (angolul): [Arduino/ROS2 robot self-drives - operation instructions](https://youtu.be/81-9q7QfkHs)
{: .video-link }

Most a robotod önállóan közlekedik. Először felfedezi az otthonodat, és térképet épít. Aztán
elmented a térképet, és rákattintasz bármelyik pontra az RViz-ben; a robot útvonalat tervez,
odamegy, és közben kikerüli az akadályokat.

A robotodnak összeszerelve, üzembe helyezve, a WiFi-hez és a PC-dhez csatlakoztatva kell lennie.
A 4. fejezet segít: ugyanazt a Docker-image-et, terminálokat és RViz-t használja. Számolj
körülbelül 30 perccel; ennek nagy részében azt nézed, ahogy a robot felfedez.

![A robot önállóan bemegy egy szék alá; az RViz a térképet és a tervezett útvonalat mutatja.](yt:RCPUQmvS37Q@0:14)

## Készítsd elő a terepet

A LiDAR az akadályokat csak egyetlen vízszintes síkban, az érzékelő magasságában látja; ami ennél
alacsonyabb, az láthatatlan számára. A robot ráadásul elakad a vastag szőnyegen és a magas
küszöbökön.

1. Távolítsd el az alacsony tárgyakat, vagy takard el őket kartonnal, hogy a LiDAR lássa őket.
2. Távolítsd el vagy zárd el a vastag szőnyegeket és a magas küszöböket.

![Takard el kartonnal az alacsony akadályokat, vagy távolítsd el őket.](yt:81-9q7QfkHs@0:44)

![Távolítsd el a vastag szőnyeget.](yt:81-9q7QfkHs@0:46)

!!! update "A videó felvétele óta"
    Ezekre is készülj fel:

    - Takard el (például kartonnal) azokat a tárgyakat, amelyeket a LiDAR nem érzékel: a fekete
      (nem fényvisszaverő), az átlátszó, a lézer síkjához túl alacsony, a túl kicsi (például finom,
      ritka háló) tárgyakat, a tükröket és az erősen fényvisszaverő tárgyakat, valamint az erős
      közeli infravörös fényben (napfény, izzólámpa) álló tárgyakat.
    - A robot nem tud áthajtani vastag szőnyegen, sem kb. 5 mm-nél (1/5″) magasabb küszöbön.
    - Térképezés közben ne változzon a környezet; például ne nyiss ki és ne csukj be ajtókat.
    - Rakj rendet, és hagyj bőven helyet az akadályok között.
    - Zárd el a lejtős rámpákat: megdöntik a LiDAR lézersíkját, és összezavarják a térképet.

## Indítsd el a robotszoftvert

Három parancsablakot fogsz használni: egyet a Docker-konténernek és a robottal való kapcsolatnak,
egyet a térképezésnek és a navigációnak, egyet pedig a felfedezésnek és a térkép mentésének.

1. Nyisd meg a Windows PowerShellt, kattints az ablakába, és az **Alt+Shift+-** billentyűkkel
   oszd fel vízszintesen. Ismételd, amíg három paneled nem lesz: felső, középső és alsó.

2. A felső ablakban indítsd el a Docker-image-et:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   A `-v c:\maps:/root/maps` megosztja a PC-d `c:\maps` mappáját a konténerrel, így az elmentett
   térképed megmarad, amikor a konténer leáll.

![Indítsd el a Docker-image-et a felső ablakban.](yt:81-9q7QfkHs@1:16)

!!! tip
    Előbb indítsd el az X-szervert: futtasd az asztalról az **XLaunch** programot `0`
    megjelenítőszámmal (2. fejezet). Enélkül az RViz nem tudja megnyitni az ablakát.

!!! update "A videó felvétele óta"
    A `kaiaai/kaiaai:iron` mellett elérhető egy ROS 2 Jazzy image is, a `kaiaai/kaiaai:jazzy`.
    Ha ezt szeretnéd használni, cseréld le a címkét a parancs végén.

3. Ctrl+kattintással nyisd meg a `https://github.com/kaiaai/kaiaai` súgólinket, amelyet a
   konténer kiír. A fejezet összes parancsa megtalálható ott a **Command cheat sheets** részben,
   másolásra készen.

![Ctrl+kattintással nyisd meg a súgólinket és vele a parancsösszefoglalót.](yt:81-9q7QfkHs@1:24)

4. A másik két ablak mindegyikében nyiss Bash shellt a konténerben:

    ```
    docker exec -it makerspet bash
    ```

![Nyiss Bash shellt a középső és az alsó ablakban.](yt:81-9q7QfkHs@1:30)

## Csatlakozz a robotodhoz

1. A felső ablakban indítsd el a kommunikációt a robotoddal:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

![Indítsd el a robotkommunikációt a felső ablakban.](yt:81-9q7QfkHs@1:48)

2. Kapcsold be a robotodat, és tedd le a padlóra. Amint csatlakozik a WiFi-hez és a PC-dhez, a
   felső ablak kiírja az üzeneteit.

![A robot csatlakozott: a felső ablak mutatja az üzeneteit.](yt:81-9q7QfkHs@2:02)

## Hagyd, hogy a robot felfedezzen, és térképet készítsen

1. A középső ablakban indítsd el a térképezést, a navigációt és a megjelenítést. A `slam:=True`
   navigálás közben új térképet épít (SLAM: szimultán lokalizáció és térképezés):

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

![Indítsd el a térképezést és a navigációt a középső ablakban.](yt:81-9q7QfkHs@2:14)

2. Megnyílik az RViz a térkép kezdetével és bal oldalon a **Navigation 2** panellel.

![Az RViz a térkép kezdetével és a Navigation 2 panellel.](yt:81-9q7QfkHs@2:24#crop=0.18,0,0.82,1)

3. Az alsó ablakban indítsd el a felfedezést:

    ```
    ros2 launch explore_lite explore.launch.py
    ```

![Indítsd el a felfedezést az alsó ablakban.](yt:81-9q7QfkHs@2:34)

4. Nézd, ahogy a robotod felfedez. A szoftver folyamatosan a *frontierekhez*, vagyis a
   feltérképezett és az ismeretlen területek határaihoz küldi, amíg nem marad felfedeznivaló.

![A térkép nő, ahogy a robot felfedez.](yt:81-9q7QfkHs@2:52)

5. Amikor már nem maradt frontier, a robot visszatér a kiindulási helyére, az alsó ablak pedig
   kiírja: `All frontiers traversed/tried out, stopping.`

![A felfedezés befejeződött: a térkép elkészült.](yt:81-9q7QfkHs@2:56)

## Mentsd el a térképet

1. Az alsó ablakban nyomd meg a Ctrl-C billentyűket a felfedezés leállításához.

2. Ugyanebben az ablakban mentsd el a térképet:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

3. Keresd a `Map saved successfully` üzenetet. A térkép két fájl: a `/root/maps/map.pgm` (a kép)
   és a `/root/maps/map.yaml` (a beállításai); ezek a PC-d `c:\maps` mappájában is megvannak.

![A térképmentő sikert jelez.](yt:81-9q7QfkHs@3:24#crop=0.615,0.52,0.385,0.48)

## Küldd el a robotot egy célpontba

A navigáció továbbra is fut az új térképeddel, így rögtön küldheted is a robotot ide-oda.

1. Kattints a **Nav2 Goal** gombra az RViz eszköztárán.

![Kattints a Nav2 Goal gombra.](yt:81-9q7QfkHs@3:24)

2. Kattints a térképen oda, ahová a robotot küldeni szeretnéd, és tartsd lenyomva az egérgombot.
3. Húzással állítsd be, merre nézzen, amikor odaér (a zöld nyíl).
4. Engedd fel, és nézd, ahogy a robotod önállóan odamegy.

<div class="pair" markdown="1">
![Kattints a célpontra, és tartsd lenyomva.](yt:81-9q7QfkHs@3:26)
![Húzással állítsd be az irányt, majd engedd fel.](yt:81-9q7QfkHs@3:28)
</div>

![A robot a tervezett útvonalon (a vékony vonal) halad a célpont felé.](yt:81-9q7QfkHs@3:30)

5. Próbálj ki még néhány célpontot.

## Önálló közlekedés a mentett térképpel

Legközelebb hagyd ki a felfedezést, és töltsd be a mentett térképet.

1. A középső ablakban nyomd meg a Ctrl-C billentyűket a térképezés és a navigáció leállításához.

2. A középső ablakban indítsd el a navigációt a mentett térképeddel:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml
    ```

![Indítsd el a navigációt a mentett térképpel.](yt:81-9q7QfkHs@4:06)

3. Az RViz megmutatja a mentett térképet. A robot még nem tudja, hol van, ezért a
   **Navigation 2** panel `unknown` állapotot mutat.

4. Kattints az eszköztáron a **2D Pose Estimate** gombra.

![Kattints a 2D Pose Estimate gombra.](yt:81-9q7QfkHs@4:20)

5. Kattints a térképen a robot *jelenlegi* helyére, tartsd lenyomva, húzd abba az irányba,
   amerre a robot néz, és engedd fel.

![Kattints a robot helyére, és húzással igazítsd az irányához.](yt:81-9q7QfkHs@4:28)

6. Zöld nyilak felhője jelenik meg: ezek a robot tippjei a saját helyzetére. A felhő
   összeszűkül, ahogy a robot halad, és a LiDAR méréseit a térképhez illeszti. A robot készen áll.

![A zöld részecskefelhő a becsült helyzetet mutatja.](yt:81-9q7QfkHs@4:32)

7. Adj meg egy célpontot a **Nav2 Goal** gombbal, mint korábban.

8. A **Navigation 2** panel mutatja, hogy a navigáció és a lokalizáció `active` állapotban van-e,
   valamint a becsült érkezési időt (ETA), a hátralévő távolságot, az eltelt időt és a
   helyreállítások (recoveries) számát.

![A Navigation 2 panel a navigáció állapotát mutatja.](yt:81-9q7QfkHs@4:50#crop=0,0.08,0.3,0.5)

<div class="page-break"></div>

## Leállítás

1. Nyomd meg a Ctrl-C billentyűket minden ablakban.

2. A Docker-konténer leállításához írd be a felső ablakba: `exit`. A konténer a `--rm`
   kapcsolóval indult, ezért törlődik; a térképed biztonságban van a `c:\maps` mappában.

3. Zárd be a PowerShellt.

## Ha a navigáció nem sikerül: „Goal Failed” hibák

A **Goal Failed** azt jelenti, hogy a robot nem talált biztonságos utat a célponthoz. Általában
túl közel vannak egymáshoz az akadályok. A robot bőséges helyet szeretne maga körül: ha az
útvonal túl közel halad el egy akadály mellett, akkor is megtagadja a mozgást, ha nem érne hozzá.

A megoldás:

- Készíts tiszta térképet. Ha ferde vagy kusza, térképezz újra, lassan vezetve.
- Távolítsd el az akadályokat.
- Hagyj bőven helyet a megmaradók között.

![Egy szép, tiszta térkép.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

!!! warning
    A navigáció akkor is kudarcot vall, ha túl lassú a PC-d. Figyeld az olyan hibákat, mint a
    `Transform data too old when converting from odom to map`: az odometria feldolgozása túl sokáig
    tartott. Zárd be a többi erőforrásigényes programot, vagy használj gyorsabb PC-t.

## A navigáció hangolása

A térképezés és a navigáció hangolásához szerkeszd a `navigation.yaml` fájlt. A konténeren belül
itt található:

```
/ros_ws/src/makerspet_mini/config/navigation.yaml
```

A hangoláshoz kísérletezni kell; oktatóanyagokért keress rá a „ROS2 Nav2 tuning” kifejezésre. A
legvalószínűbben ezeket a beállításokat fogod módosítani:

- **Sebesség.** Az önálló haladás sebességét a Nav2 vezérlője (controller) szabja meg, nem a
  távirányítás. A `controller_server` részben, a `FollowPath` alatt:
  - `max_vel_x`: a legnagyobb előremeneti sebesség m/s-ban (alapértelmezés: 0.22). Fokozatosan
    emeld, például 0.30-ra, és a `max_speed_xy` értékét is állítsd ugyanerre.
  - `max_vel_theta`: a legnagyobb fordulási sebesség rad/s-ban (alapértelmezés: 1.0).
  - `acc_lim_x` és `acc_lim_theta`: ezekkel opcionálisan gyorsabban éri el a célsebességet.
- **A biztonsági sáv sugara (inflation radius).** Milyen messze marad a robot az akadályoktól. A
  nagyobb érték biztonságosabb, de szűk helyeken több „Goal Failed” hibát okoz.

!!! warning
    A `max_vel_x` maradjon jóval 0.4 m/s alatt, ez a hajtáslánc mechanikai határa (200 RPM-es
    motor, 90%-ra leértékelve). A nagyobb sebesség a tervezőnek is kevesebb időt hagy a
    reagálásra, ezért kis lépésekben emeld az értékeket, és minden változtatást tesztelj.

A változtatások érvénybe léptetéséhez indítsd újra a navigációt (Ctrl-C, majd újraindítás). A
`--rm` kapcsolóval futó konténer leálláskor elveszíti a módosításaidat; ha meg akarod tartani
őket, kilépés előtt egy Windows-parancsablakból commitold a konténert az image-edbe:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

!!! tip
    Jobb értékeket találtál, mint a `navigation.yaml` alapértelmezései? Kérlek, oszd meg őket a
    Maker's Pet támogatási fórumán.

!!! note "Több robot futtatása"
    Minden robothoz indíts külön Docker-konténert, mindegyiket egyedi `--name` névvel és saját
    gazdagépes UDP-porttal, és minden robot WiFi-konfigurációjában a saját portját add meg.
    Például (a többi kapcsoló ugyanaz, mint fent):

    ```
    docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
    docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
    ```

    Ezután shellt a `docker exec -it makerspet1 bash` vagy a `docker exec -it makerspet2 bash`
    paranccsal nyithatsz.
