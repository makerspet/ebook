# 4. Térképezd fel az otthonod a robot kézi vezetésével

Videó (angolul): [Map your room Step by Step using Arduino/ROS2 self-driving robot](https://youtu.be/7uo4BGxWHCA)
{: .video-link }

Ebben a fejezetben a PC billentyűzetéről vezeted körbe a robotot az otthonodban, miközben a ROS2
a LiDAR-szkenekből térképet épít, majd a térképet elmented a PC-re. A következő fejezetben a robot
ezt a térképet használja, hogy önállóan közlekedjen.

Szükséged lesz az összeszerelt, flashelt és csatlakoztatott robotra (1–3. fejezet), valamint a
Docker Desktopra, a VcXsrv-re és a PowerShellre a Windows PC-den. Egy-két szoba feltérképezése
körülbelül 15–30 percig tart.

![A robot a LiDAR-jával feltérképezi a szobákat, aztán e térkép alapján önállóan közlekedik.](yt:7uo4BGxWHCA@0:05)

## Készítsd elő a terepet

A LiDAR egyetlen vékony, vízszintes szeletet lát a lézere magasságában, ezért bizonyos dolgok
láthatatlanok számára.

!!! update "A videó felvétele óta"
    - Takard el, például kartonnal, azokat a tárgyakat, amelyeket a LiDAR nem érzékel: a fekete
      (nem fényvisszaverő), az átlátszó, a lézer síkjáig nem érő túl alacsony, a nagyon vékony
      vagy ritka (finom háló), az erős közeli infravörös fénnyel (napfény, izzólámpa) megvilágított
      tárgyakat, valamint a tükröket és az erősen fényvisszaverő tárgyakat.
    - A robot nem tud áthajtani vastag szőnyegen, sem kb. 5 mm-nél (1/5″) magasabb küszöbön.
    - Térképezés közben ne változzon a környezet; például ne nyiss ki és ne csukj be ajtókat.
    - Rakj rendet, és hagyj bőven helyet az akadályok között.
    - Zárd el a lejtős rámpákat. A rámpa megdönti a lézer síkját, és elrontja a térképet.

## Indítsd el a robotszoftvert

1. Ellenőrizd, hogy fut-e a Docker Desktop.

2. Indítsd el az X-szervert, amelyre az RViz-nek szüksége van az ablaka megnyitásához: futtasd az
   XLaunch-ot, hagyd meg a **Multiple windows** beállítást, a **Display number** értéke legyen
   `0`, a többi lépésen kattints végig a **Next** gombbal, végül a **Finish** gombbal. Az ikonja
   megjelenik a tálcán, az értesítési területen.

    ![Az XLaunch-ban állítsd a Display number értékét nullára.](yt:7uo4BGxWHCA@0:50#crop=0.05,0,0.9,0.62)

3. Indítsd el a Windows PowerShellt.
4. Kattints a PowerShell-ablakba, és az **Alt+Shift+-** billentyűkkel oszd fel vízszintesen.
   Ismételd, amíg három paneled nem lesz: felső, középső és alsó.

5. A **felső** ablakban indítsd el a robotszoftvert:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    A 3. fejezethez képest ez a `-v c:\maps:/root/maps` kapcsolóval bővül, amely a Windows
    `C:\maps` mappáját megosztja a konténer `/root/maps` (`~/maps`) mappájával. Enélkül a `--rm`
    törölné a térképedet, amikor a konténer leáll.

    ![Indítsd el a Docker-image-et a megosztott maps mappával.](yt:7uo4BGxWHCA@1:23)

6. A **középső** és az **alsó** ablakban nyiss shellt ugyanabban a konténerben:

    ```
    docker exec -it makerspet bash
    ```

    Mindkettőben megjelenik a `root@...:/ros_ws#` prompt.

    ![Nyiss még két shellt a docker exec paranccsal.](yt:7uo4BGxWHCA@1:30)

7. Kattints az indulási üzenetben a `https://github.com/kaiaai/kaiaai` linkre, és görgess le a
   **Command cheat sheets** › **Operate a physical robot** részhez; innen másolhatod ki a
   parancsokat.

    ![A fizikai robot parancsösszefoglalója.](yt:7uo4BGxWHCA@1:44#crop=0,0,0.42,1)

## Helyezd üzembe a robotot

1. A **felső** ablakban indítsd el a ROS2-t és a micro-ROS agentet, amelyhez a robot csatlakozik:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

    ![Indítsd el a ROS2-t és a micro-ROS-t a felső ablakban.](yt:7uo4BGxWHCA@1:52)

2. Kapcsold be a robotot, és tedd le a padlóra.

    <div class="pair" markdown="1">
    ![Kapcsold be a főkapcsolót.](yt:7uo4BGxWHCA@1:58)
    ![Tedd le a robotot a padlóra.](yt:7uo4BGxWHCA@2:02)
    </div>

3. Amint a robot csatlakozik, a felső ablak kiírja az üzeneteit, köztük a LiDAR típusát.

    ![A robot csatlakozott.](yt:7uo4BGxWHCA@2:07#crop=0.59,0,0.41,0.28)

!!! note
    Az alkalmankénti `message(s) lost` és `RESULT_CRC_ERROR` sorok WiFi-n normálisak. Hogy ritkák
    maradjanak, biztosíts erős WiFi-jelet a robotnak, és amíg a robot fut, ne terheld a hálózatot:
    például ne nézz videót egy másik PC-n vagy telefonon ugyanazon a WiFi-n.

## Indítsd el a távirányítást és a térképezést

1. Az **alsó** ablakban indítsd el a billentyűzetes távirányítást:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

    ![Indítsd el a távirányítást az alsó ablakban.](yt:7uo4BGxWHCA@2:15)

2. A **középső** ablakban indítsd el a Nav2-t SLAM-mel (szimultán lokalizáció és térképezés) és
   az RViz-zel:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

    ![Indítsd el a térképezést a középső ablakban.](yt:7uo4BGxWHCA@2:27)

3. Néhány másodperc múlva megnyílik az RViz, és megmutatja, ahogy a térkép kezd kirajzolódni.

    ![A térkép kezd kirajzolódni a robot körül.](yt:7uo4BGxWHCA@2:38)

!!! note
    A parancsösszefoglaló a „Create a map while driving manually” rész alatt a
    `ros2 launch kaiaai_bringup cartographer.launch.py` parancsot is felsorolja. A videó a
    `navigation.launch.py slam:=True` parancsot használja.

## Vezesd körbe a robotot, és térképezd fel a terepet

1. Kattints az **alsó** ablakba, hogy az kapja a billentyűleütéseidet.
2. Vezesd a robotot:

    | Billentyű | Művelet |
    |---|---|
    | `w` / `x` | a lineáris (előremeneti) sebesség növelése / csökkentése |
    | `a` / `d` | a szögsebesség (fordulás) növelése / csökkentése |
    | `s` | egyenesen tovább |
    | `CAPS` | nagy lépés |
    | `Space` | azonnali megállás |
    | `CTRL-C` | kilépés |

    A billentyűk lépésenként változtatják a sebességet; a robot addig mozog, amíg meg nem
    változtatod, vagy meg nem nyomod a `Space` billentyűt.

    ![A távirányító billentyűk.](yt:7uo4BGxWHCA@2:30#crop=0.59,0.52,0.41,0.38)

3. Vezess a lehető leglassabban. A videóban 0.05 m/s és 0.2 rad/s a sebesség: álló helyzetből
   egy-két billentyűleütés.

    ![Vezess lassan, hogy jobb legyen a térkép.](yt:7uo4BGxWHCA@2:53)

4. Járj be minden szobát, haladj a falak mentén, kerüld körbe a bútorokat, amíg a térképen nem
   marad hézag.

    ![A térkép nő, ahogy a robot felfedez (16× gyorsítás).](yt:7uo4BGxWHCA@3:10)

!!! update "A videó felvétele óta"
    **Ferde vagy torz a térkép?** Haladj és fordulj lassan; a gyors mozgás nagyon eltorzítja a
    SLAM-et. Ellenőrizd az érzékelőket a `ros2 launch kaiaai_bringup monitor_robot.launch.py`
    paranccsal, és kezdd egy egyszerű szobával (egy akadállyal középen).

    **Torzul a térkép, vagy a robot lecsúszik róla?** Valószínűleg a kerekek sebessége nem egyezik a
    paranccsal, általában a `config.yaml` hibás enkóder-PPR-értéke (impulzus/fordulat) miatt.
    Olvasd ki a `ros2 param get /pet motor.encoder.ppr` paranccsal. A méréshez számold meg az
    enkóder impulzusait a kerék egy teljes fordulata alatt, és oszd el 4-gyel (a firmware a
    kvadratúra élek miatt megszorozza a PPR-t 4-gyel). Állítsd be a helyes PPR-t és egy elérhető
    Max RPM értéket, majd töltsd fel újra a sketch adatait.

    **Egyenes haladásnál oldalra csúszik a szken?** Ha a forgás jónak tűnik, és az odometria
    kalibrálva van, akkor a LiDAR az URDF-keretéhez képest elforgatva van felszerelve. Add hozzá
    a yaw-eltolást a lézercsukló rpy-értékéhez; 180°-kal elforgatott LiDAR esetén adj hozzá 3.14
    rad-t.

## Mentsd el a térképet, és állítsd le a rendszert

1. Kattints az **alsó** ablakba, és a **Ctrl+C** billentyűkkel állítsd le a távirányítást.

2. Ugyanebben az ablakban mentsd el a térképet:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

    Ez a `C:\maps` mappába írja a `map.pgm` (a kép) és a `map.yaml` (felbontás és origó) fájlt.
    Várd meg a `Map saved successfully` üzenetet.

    ![Mentsd el a térképet.](yt:7uo4BGxWHCA@4:23.5)

    ![A térkép mentése sikerült.](yt:7uo4BGxWHCA@4:25#crop=0.59,0.52,0.41,0.48)

3. Nyomd meg a **Ctrl+C** billentyűket a középső és a felső ablakban, és várd meg, amíg a
   folyamatok befejeződnek.

    ![Állíts le minden feladatot a Ctrl+C-vel.](yt:7uo4BGxWHCA@4:30)

4. Írd be az `exit` parancsot minden shellben, és zárd be a PowerShellt.
5. Kapcsold ki a robotot.

!!! update "A videó felvétele óta"
    A `--rm` eldobja a konténerben végzett módosításokat (a térképed biztonságban van a `C:\maps`
    mappában). Ha más módosításokat, például szerkesztett konfigurációs fájlokat is meg akarsz
    tartani, egy másik PowerShell-ablakból commitold a futó konténert, *mielőtt* kilépsz belőle:

    ```
    docker container commit makerspet kaiaai/kaiaai:iron
    ```

    Ne commitolj és ne tegyél közzé olyan image-et, amely titkos adatokat, például a WiFi-hozzáférési
    adataidat tartalmazza.

## Nézd meg a térképedet

1. Nyisd meg a Fájlkezelőt, és írd be a címsorba: `C:\maps`.

    ![Nyisd meg a C:\maps mappát a Fájlkezelőben.](yt:7uo4BGxWHCA@4:58#crop=0,0.33,1,0.67)

    ![A map.pgm és a map.yaml.](yt:7uo4BGxWHCA@5:03#crop=0,0.33,1,0.45)

2. Nyisd meg a `map.pgm` fájlt egy PGM-et kezelő képnézegetőben: a Windowsos GIMP-ben
   (https://www.gimp.org/downloads/), ahogy a videóban, vagy a könnyebb XnView-ban. A fehér a
   szabad terület, a fekete az akadály, a szürke a feltáratlan rész.

    ![A térkép a GIMP-ben.](yt:7uo4BGxWHCA@5:12)

3. Ha a térkép elforgatva jelenik meg, a GIMP-ben használd a **View › Flip & Rotate › Rotate 90°
   counter-clockwise** menüpontot (vagy amelyik illik).
   Ez a nézetet forgatja el, nem a fájlt.

    ![Forgasd el a nézetet a GIMP-ben.](yt:7uo4BGxWHCA@5:18)

!!! tip
    Ne szerkeszd és ne mentsd újra a `map.pgm` fájlt. A következő fejezetben a robot ezt használja
    a `map.yaml` fájllal együtt.

Egy tiszta térképen egyenesek a falak, zártak a körvonalak, és kevés a szórványos pötty. Ha a
tiéd sokkal kuszább, rakj rendet, vezess lassabban, és térképezz újra.

![Egy tiszta térkép.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Következik: a robot önállóan közlekedik ezzel a térképpel.
