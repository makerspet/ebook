# 6. Gyakorolj szimulációban (robot nélkül)

Videó (angolul): [Simulate Arduino/ROS2 LiDAR robot using ROS2 Gazebo](https://youtu.be/7RVY4gUWgz4)
{: .video-link }

Kapcsolódó cikk (angolul): [Tutorial: Map, Navigate ROS2 Robot in Simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
{: .video-link }

Ezt a fejezetet a PC-s szoftverek telepítése után bármikor elvégezheted, akár mielőtt megérkezne
a készleted. Egy szimulált Maker's Pet Mini robot közlekedik egy szimulált nappaliban a
Gazebóban, egy 3D-s robotszimulátorban. Szimulált LiDAR-ral „lát”, és ugyanazt a ROS2-es
térképező (SLAM) és navigációs (Nav2) szoftvert futtatja, mint a valódi robot. A következőket
csinálod:

1. elindítod a Docker-konténert és a Gazebo-szimulációt,
2. billentyűzetről vezeted a robotot,
3. elindítod a SLAM-et és a Nav2-t, és nézed, ahogy az RViz-ben épül a térkép,
4. célpontokhoz küldöd a robotot a térképen, amíg a szoba fel nem térképeződik,
5. elmented a térképet a PC-dre.

A szoftverek telepítése után körülbelül 15 percig tart. A videó Windowson készült; a kapcsolódó
cikk Ubuntus parancsai is benne vannak.

!!! note "Amire előbb szükséged van"
    - **Windows PC:** WSL2, Docker Desktop, a VcXsrv X-szerver (XLaunch), Windows PowerShell és a
      `kaiaai/kaiaai:iron` Docker-image, a 2. fejezet szerint telepítve.
    - **Ubuntu PC:** Docker Engine, Terminator és a `kaiaai/kaiaai:iron` image, a 8. fejezet
      szerint.
    - Mindkét esetben hagyd ki az Arduinós és a firmware-rel kapcsolatos lépéseket.
    - Opcionálisan: [XnView](https://www.xnview.com/) (vagy bármilyen `.pgm`-nézegető) a mentett
      térkép megtekintéséhez.

## Indítsd el a Dockert, az X-szervert és a PowerShellt (Windows)

1. Indítsd el a **Docker Desktopot**, és várd meg, amíg befejezi a „Starting the Docker Engine…”
   lépést.
2. Az **Images** lapon ellenőrizd, hogy szerepel-e a `kaiaai/kaiaai` image `iron` címkével. Ha
   nem, töltsd le a 2. fejezetben leírtak szerint.

![A Docker Desktop fut, és ott van a kaiaai/kaiaai:iron image.](yt:7RVY4gUWgz4@0:32)

3. Indítsd el az **XLaunch** programot. Hagyd meg a **Multiple windows** beállítást, a
   **Display number** értéke legyen `0` (ne az alapértelmezett `-1`), és fejezd be a varázslót
   a 2. fejezetben leírtak szerint. A Gazebo és az RViz ablakai ezen az X-szerveren jelennek meg.

![Az XLaunch-ban állítsd a megjelenítőszámot 0-ra.](yt:7RVY4gUWgz4@0:42#crop=0,0,0.36,0.45)

<div class="page-break"></div>

4. Indítsd el a **Windows PowerShellt**.

!!! tip
    Az alábbi `docker run` parancs a `C:\maps` mappát `/root/maps` néven megosztja a konténerrel,
    így a Dockerben mentett térképek a PC-dre kerülnek.

## Indítsd el a Docker-konténert

1. A PowerShellben indítsd el a konténert (a gépelési hibák elkerülése érdekében másold ki a
   parancsot a kapcsolódó cikkből):

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   A prompt ehhez hasonlóra változik: `root@655461ab2cde:/ros_ws#`. A `--name makerspet` révén
   később további terminálokat nyithatsz ugyanabban a konténerben.

![A konténer fut; a prompt root@-tal kezdődik.](yt:7RVY4gUWgz4@1:36#crop=0.5,0,0.5,0.3)

2. Nyiss még két terminált. Én panelekre osztom az ablakot (a Windows Terminalban az
   **Alt+Shift+-** billentyűkkel); lapok vagy külön ablakok is megfelelnek.
3. Mindegyik újban lépj be a futó konténerbe:

    ```
    docker exec -it makerspet bash
    ```

![Egy második panel ugyanabban a konténerben, docker exec paranccsal megnyitva.](yt:7RVY4gUWgz4@1:58#crop=0.5,0,0.5,0.7)

!!! warning
    Az új panel vagy lap sima PowerShellben indul (`PS C:\Users\...>`), ahol a ROS2-parancsok nem
    működnek. Előbb futtasd a `docker exec -it makerspet bash` parancsot, és ellenőrizd, hogy a
    prompt `root@`-tal kezdődik-e. A videóban én is elkövettem ezt a hibát.

![Hoppá: ez a ros2 parancs a PowerShellbe került. Előbb futtasd a docker exec parancsot.](yt:7RVY4gUWgz4@3:56#crop=0.5,0.25,0.5,0.25)

### Ubuntu PC-n

Helyettük a kapcsolódó cikk alábbi parancsait használd (oszd fel a Terminatort három terminálra):

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

```
sudo docker exec -it makerspet bash
```

A térképek a `~/maps` mappába kerülnek.

## Indítsd el a Gazebo-szimulációt

1. Az első konténerterminálban indítsd el a szimulált világot:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Várd meg a Gazebo ablakát; az első indítás eltart egy darabig. A terminál kiírja:
   `Successfully spawned entity [makerspet_mini]`.

<div class="pair" markdown="1">
![A Gazebo indul.](yt:7RVY4gUWgz4@2:08)
![A szimulált nappali; a robot a kis piros korong alul.](yt:7RVY4gUWgz4@2:24)
</div>

!!! note
    Az ALSA / `Could not open playback device` hibákat hagyd figyelmen kívül: a Dockerben nincs
    hangkártya.

!!! tip "Mozgás a Gazebóban"
    Az egérgörgő nagyít, a húzás eltolja a nézetet. A nagy piros labda csak egy tárgy; a robot a
    kis piros korong a tetején a fekete LiDAR-ral.

## Vezesd a robotot kézzel

1. A második konténerterminálban indítsd el a billentyűzetes távirányítást:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

2. Kiírja a billentyűit:

   - `w` / `x`: a lineáris (előremeneti) sebesség növelése / csökkentése
   - `a` / `d`: a szögsebesség (fordulás) növelése / csökkentése
   - `s`: egyenesen tovább (a fordulás leállítása)
   - `Space`: azonnali megállás
   - `CAPS`: nagy lépések
   - `Ctrl-C`: kilépés

![A teleop_keyboard a Gazebo mellett; a billentyűk súgója jobbra lent.](yt:7RVY4gUWgz4@2:38)

3. Kattints a távirányító termináljába, és vezess. Minden billentyűleütés kicsit változtat a
   sebességen. A robot tartja ezt a sebességet, amíg meg nem változtatod; megállni a **Space**
   billentyűvel tudsz.

![A robot vezetése; minden billentyűleütés új sebességet ír ki.](yt:7RVY4gUWgz4@3:02)

## Indítsd el a SLAM-et és a Nav2-t

Hagyd futni a Gazebót és a távirányítást.

1. A harmadik konténerterminálban futtasd:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True
    ```

   A `use_sim_time:=true` a szimulátor óráját használja; a `slam:=True` új térképet épít ahelyett,
   hogy egy mentettet töltene be.

![A navigáció indítóparancsa.](yt:7RVY4gUWgz4@4:18#crop=0.5,0.35,0.5,0.15)

2. Megnyílik az RViz. SLAM-mel a Localization `inactive` állapotot mutat; ez így rendben van. A
   térképen a fehér a szabad padló, a sötét körvonalak a falak és a bútorok, a szürkészöld a
   feltáratlan terület.

![Az RViz a Displays és a Navigation 2 panellel.](yt:7RVY4gUWgz4@4:32)

!!! tip "Az ablakok elrendezése"
    Az RViz oldalpaneljeit a térkép bal szélén lévő kis nyíllal elrejtem, a Gazebót balra, az
    RViz-t jobbra, a terminálokat alulra teszem. Ha az RViz túl keskeny, a **Nav2 Goal** gomb egy
    `»` mögé bújik az eszköztáron; ilyenkor szélesítsd ki az ablakot.

3. Vezess egy kicsit a távirányítással, és nézd, ahogy nő a térkép.

![Vezetés távirányítással, miközben a SLAM építi a térképet.](yt:7RVY4gUWgz4@5:34)

4. Mielőtt hagynád, hogy a robot önállóan közlekedjen, állítsd le a távirányítást a **Ctrl-C**
   billentyűkkel, különben a távirányítás és a Nav2 a sebességparancsokon fognak összeveszni.

![A távirányítás leállítva a Ctrl-C-vel.](yt:7RVY4gUWgz4@5:50#crop=0.5,0.8,0.5,0.2)

## Küldd a robotot célpontokhoz

1. Kattints a **Nav2 Goal** gombra az RViz eszköztárán.

![A Nav2 Goal gomb.](yt:7RVY4gUWgz4@5:56#crop=0.43,0,0.57,0.25)

2. Kattints a bal egérgombbal oda, ahová a robotot küldeni szeretnéd, és tartsd lenyomva.
3. Húzd abba az irányba, amerre a robotnak néznie kell, amikor odaér. Egy zöld nyíl mutatja a
   célpontot.
4. Engedd fel.

![Kattints, tartsd lenyomva, és húzd; a zöld nyíl a célpont.](yt:7RVY4gUWgz4@6:12#crop=0.43,0,0.57,0.9)

5. A Nav2 útvonalat tervez (vékony rózsaszín vonal), és a robot követi. Megérkezéskor a
   navigációs terminál kiírja: `Reached the goal!` / `Goal succeeded`.

![A Nav2 útvonalat tervez, és a robot követi.](yt:7RVY4gUWgz4@6:46)

6. Adj meg újabb és újabb célpontokat, lehetőleg a feltérképezett (fehér) terület szélén, hogy a
   LiDAR a szoba új részeit is lássa.

<div class="pair" markdown="1">
![Egy távoli célpont egy feltáratlan sarokban.](yt:7RVY4gUWgz4@7:28#crop=0.43,0,0.57,0.9)
![A Nav2 a bútorokat kikerülve tervez.](yt:7RVY4gUWgz4@7:32#crop=0.43,0,0.57,0.9)
</div>

!!! tip "Ha a robot elakad"
    Ha a Navigation 2 panel **Recoveries** számlálója növekszik, jelenítsd meg az oldalpanelt,
    kattints a **Cancel** gombra, és adj meg egy közelebbi célpontot.

![Egy célpont visszavonása.](yt:7RVY4gUWgz4@7:58#crop=0.43,0,0.57,0.9)

7. Ismételd, amíg a falak zárt körvonalat nem alkotnak, és nem marad bennük szürkészöld rész.

![A kész térkép.](yt:7RVY4gUWgz4@9:24)

!!! note
    Az egész szobát kézzel is feltérképezheted a `teleop_keyboard` segítségével; a SLAM mindkét
    módon működik.

## Mentsd el a térképet

1. Egy szabad konténerterminálban futtasd:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

![A térképmentő parancs.](yt:7RVY4gUWgz4@9:46#crop=0.5,0.8,0.5,0.2)

2. Várd meg a `Map saved successfully` üzenetet. A `map.pgm` (a térkép képe) és a `map.yaml`
   (méret, felbontás, origó) a `/root/maps` mappába kerül, ami Windowson a `C:\maps`, Ubuntun a
   `~/maps`.

![A térkép elmentve: /root/maps/map.pgm és map.yaml.](yt:7RVY4gUWgz4@9:50#crop=0.5,0.8,0.5,0.2)

3. A megtekintéshez nyisd meg a `map.pgm` fájlt az XnView-ban.

![A mentett térkép az XnView-ban.](frames/living_room_map_viewed_in_xnview.jpg)

## Állíts le mindent

1. Zárd be az RViz-t. Amikor rákérdez, hogy mentse-e a `navigation.rviz` fájlt, kattints a
   **Discard** gombra, hacsak nem szándékosan változtattál az elrendezésen.

![Az RViz bezárása: kattints a Discard gombra.](yt:7RVY4gUWgz4@9:58#crop=0.43,0.3,0.4,0.2)

2. Nyomd meg a **Ctrl-C** billentyűket a navigációs és a Gazebo-terminálban, és várd meg, amíg
   kilépnek.
3. Írd be az `exit` parancsot minden konténerterminálban. Amikor a `docker run` terminálból
   lépsz ki, a konténer leáll, a `--rm` pedig törli. A térképed biztonságban van a PC-d
   `C:\maps` (vagy `~/maps`) mappájában.

![Kilépés a konténerből az exit paranccsal.](yt:7RVY4gUWgz4@10:06#crop=0.5,0.55,0.5,0.45)
