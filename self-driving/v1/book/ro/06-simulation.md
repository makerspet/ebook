# 6. Exersați în simulare (fără robot)

Videoclip (în engleză): [Simulate Arduino/ROS2 LiDAR robot using ROS2 Gazebo](https://youtu.be/7RVY4gUWgz4)
{: .video-link }

Articol însoțitor (în engleză): [Tutorial: Map, Navigate ROS2 Robot in Simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
{: .video-link }

Puteți parcurge acest capitol oricând după instalarea software-ului pe PC, chiar înainte să vă
sosească kitul. Un robot Maker's Pet Mini simulat se deplasează printr-o sufragerie simulată în
Gazebo, un simulator 3D de roboți. „Vede” cu un LiDAR simulat și rulează același software ROS2 de
cartografiere (SLAM) și navigare (Nav2) ca robotul real. Veți:

1. porni containerul Docker și simularea Gazebo,
2. conduce robotul de la tastatură,
3. lansa SLAM și Nav2 și urmări cum se construiește harta în RViz,
4. trimite robotul spre obiective pe hartă până când camera este explorată,
5. salva harta pe PC.

Durează cam 15 minute după instalarea software-ului. Videoclipul este înregistrat pe Windows;
sunt incluse și comenzile pentru Ubuntu din articolul însoțitor.

!!! note "De ce aveți nevoie mai întâi"
    - **PC cu Windows:** WSL2, Docker Desktop, serverul X VcXsrv (XLaunch), Windows PowerShell și
      imaginea Docker `kaiaai/kaiaai:iron`, instalate ca în capitolul 2.
    - **PC cu Ubuntu:** Docker Engine, Terminator și imaginea `kaiaai/kaiaai:iron`, ca în capitolul 8.
    - În ambele cazuri, săriți pașii despre Arduino și firmware.
    - Opțional: [XnView](https://www.xnview.com/) (sau orice program care afișează `.pgm`) pentru
      a vedea harta salvată.

## Porniți Docker, serverul X și PowerShell (Windows)

1. Porniți **Docker Desktop** și așteptați să termine „Starting the Docker Engine…”.
2. În fila **Images**, verificați că apare `kaiaai/kaiaai` cu eticheta `iron`. Dacă nu, descărcați-o
   ca în capitolul 2.

![Docker Desktop rulează, cu imaginea kaiaai/kaiaai:iron.](yt:7RVY4gUWgz4@0:32)

3. Porniți **XLaunch**. Păstrați **Multiple windows**, setați **Display number** la `0` (nu la
   valoarea implicită `-1`) și terminați asistentul ca în capitolul 2. Ferestrele Gazebo și RViz
   apar pe acest server X.

![În XLaunch, setați display number la 0.](yt:7RVY4gUWgz4@0:42#crop=0,0,0.36,0.45)

<div class="page-break"></div>

4. Porniți **Windows PowerShell**.

!!! tip
    Comanda `docker run` de mai jos partajează `C:\maps` cu containerul ca `/root/maps`, așa că
    hărțile salvate în Docker ajung pe PC.

## Porniți containerul Docker

1. În PowerShell, porniți containerul (copiați comanda din articolul însoțitor ca să evitați greșelile de tastare):

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   Promptul se schimbă în ceva de genul `root@655461ab2cde:/ros_ws#`. `--name makerspet` vă permite
   să deschideți ulterior mai multe terminale în același container.

![Containerul rulează; promptul începe cu root@.](yt:7RVY4gUWgz4@1:36#crop=0.5,0,0.5,0.3)

2. Deschideți încă două terminale. Eu împart fereastra în panouri (în Windows Terminal, apăsați
   **Alt+Shift+-**); merg și file sau ferestre.
3. În fiecare terminal nou, intrați în containerul care rulează:

    ```
    docker exec -it makerspet bash
    ```

![Un al doilea panou deschis în același container cu docker exec.](yt:7RVY4gUWgz4@1:58#crop=0.5,0,0.5,0.7)

!!! warning
    Un panou sau o filă nouă pornește în PowerShell simplu (`PS C:\Users\...>`), unde comenzile
    ROS2 nu funcționează. Rulați mai întâi `docker exec -it makerspet bash` și verificați că
    promptul începe cu `root@`. Am făcut această greșeală în videoclip.

![Hopa: această comandă ros2 este tastată în PowerShell. Rulați mai întâi docker exec.](yt:7RVY4gUWgz4@3:56#crop=0.5,0.25,0.5,0.25)

### Pe un PC cu Ubuntu

Folosiți în schimb aceste comenzi din articolul însoțitor (împărțiți Terminator în trei terminale):

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

```
sudo docker exec -it makerspet bash
```

Hărțile se salvează în `~/maps`.

## Porniți simularea Gazebo

1. În primul terminal din container, porniți lumea simulată:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Așteptați fereastra Gazebo; prima pornire durează ceva timp. Terminalul afișează
   `Successfully spawned entity [makerspet_mini]`.

<div class="pair" markdown="1">
![Gazebo pornește.](yt:7RVY4gUWgz4@2:08)
![Sufrageria simulată; robotul este discul roșu mic din partea de jos.](yt:7RVY4gUWgz4@2:24)
</div>

!!! note
    Ignorați erorile ALSA / `Could not open playback device`: în Docker nu există placă de sunet.

!!! tip "Cum vă deplasați în Gazebo"
    Rotița mouse-ului face zoom, tragerea mută vederea. Mingea roșie mare este doar un obiect;
    robotul este discul roșu mic cu LiDAR-ul negru deasupra.

## Conduceți robotul manual

1. În al doilea terminal din container, porniți teleoperarea de la tastatură:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

2. Programul își afișează tastele:

   - `w` / `x`: crește / scade viteza liniară (înainte)
   - `a` / `d`: crește / scade viteza unghiulară (de viraj)
   - `s`: mers drept (oprește virajul)
   - `Space`: oprire forțată
   - `CAPS`: pași mari
   - `Ctrl-C`: ieșire

![teleop_keyboard lângă Gazebo; ajutorul pentru taste în dreapta jos.](yt:7RVY4gUWgz4@2:38)

3. Faceți clic în terminalul de teleoperare și conduceți. Fiecare apăsare de tastă schimbă puțin
   viteza. Robotul păstrează acea viteză până o schimbați; apăsați **Space** ca să-l opriți.

![Conducerea robotului; fiecare apăsare de tastă afișează o nouă viteză.](yt:7RVY4gUWgz4@3:02)

## Porniți SLAM și Nav2

Lăsați Gazebo și teleoperarea să ruleze.

1. În al treilea terminal din container, rulați:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True
    ```

   `use_sim_time:=true` folosește ceasul simulatorului; `slam:=True` construiește o hartă nouă în
   loc să încarce una salvată.

![Comanda de lansare a navigării.](yt:7RVY4gUWgz4@4:18#crop=0.5,0.35,0.5,0.15)

2. Se deschide RViz. Cu SLAM, Localization afișează `inactive`; este normal. Pe hartă, albul este
   podea liberă, contururile întunecate sunt pereți și mobilă, gri-verdele este neexplorat.

![RViz cu panourile Displays și Navigation 2.](yt:7RVY4gUWgz4@4:32)

!!! tip "Aranjarea ferestrelor"
    Ascund panourile laterale din RViz cu săgeata mică de pe marginea stângă a hărții și pun Gazebo
    în stânga, RViz în dreapta și terminalele dedesubt. Dacă RViz este prea îngust, butonul
    **Nav2 Goal** se ascunde după un `»` în bara de instrumente; lărgiți fereastra.

3. Conduceți puțin cu teleoperarea și urmăriți cum crește harta.

![Conducerea cu teleoperarea în timp ce SLAM construiește harta.](yt:7RVY4gUWgz4@5:34)

4. Înainte de a lăsa robotul să meargă singur, opriți teleoperarea cu **Ctrl-C**, altfel
   teleoperarea și Nav2 se vor bate pe comenzile de viteză.

![Teleoperarea oprită cu Ctrl-C.](yt:7RVY4gUWgz4@5:50#crop=0.5,0.8,0.5,0.2)

## Trimiteți robotul spre obiective

1. Faceți clic pe **Nav2 Goal** în bara de instrumente din RViz.

![Butonul Nav2 Goal.](yt:7RVY4gUWgz4@5:56#crop=0.43,0,0.57,0.25)

2. Faceți clic stânga și țineți apăsat acolo unde vreți să meargă robotul.
3. Trageți spre direcția în care trebuie să fie orientat la sosire. O săgeată verde arată
   obiectivul.
4. Eliberați butonul.

![Faceți clic, țineți apăsat și trageți; săgeata verde este obiectivul.](yt:7RVY4gUWgz4@6:12#crop=0.43,0,0.57,0.9)

5. Nav2 planifică un traseu (linia roz subțire), iar robotul îl urmează. La sosire, terminalul de
   navigare afișează `Reached the goal!` / `Goal succeeded`.

![Nav2 planifică un traseu, iar robotul îl urmează.](yt:7RVY4gUWgz4@6:46)

6. Continuați să stabiliți obiective, de preferință la marginea zonei explorate (albe), ca LiDAR-ul
   să vadă părți noi ale camerei.

<div class="pair" markdown="1">
![Un obiectiv îndepărtat, într-un colț neexplorat.](yt:7RVY4gUWgz4@7:28#crop=0.43,0,0.57,0.9)
![Nav2 planifică un traseu care ocolește mobila.](yt:7RVY4gUWgz4@7:32#crop=0.43,0,0.57,0.9)
</div>

!!! tip "Dacă robotul se blochează"
    Dacă numărătorul **Recoveries** din panoul Navigation 2 crește, afișați panoul lateral, faceți
    clic pe **Cancel** și dați un obiectiv mai apropiat.

![Anularea unui obiectiv.](yt:7RVY4gUWgz4@7:58#crop=0.43,0,0.57,0.9)

7. Repetați până când pereții formează un contur închis fără gri-verde rămas în interior.

![Harta terminată.](yt:7RVY4gUWgz4@9:24)

!!! note
    Puteți cartografia toată camera și manual, cu `teleop_keyboard`; SLAM funcționează în ambele
    cazuri.

## Salvați harta

1. Într-un terminal liber din container, rulați:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

![Comanda de salvare a hărții.](yt:7RVY4gUWgz4@9:46#crop=0.5,0.8,0.5,0.2)

2. Așteptați mesajul `Map saved successfully`. `map.pgm` (imaginea hărții) și `map.yaml`
   (dimensiunea, rezoluția, originea) ajung în `/root/maps`, adică `C:\maps` pe Windows sau
   `~/maps` pe Ubuntu.

![Harta a fost salvată: /root/maps/map.pgm și map.yaml.](yt:7RVY4gUWgz4@9:50#crop=0.5,0.8,0.5,0.2)

3. Deschideți `map.pgm` în XnView ca s-o vedeți.

![Harta salvată, în XnView.](frames/living_room_map_viewed_in_xnview.jpg)

## Opriți totul

1. Închideți RViz. Când vi se cere să salvați `navigation.rviz`, faceți clic pe **Discard**, dacă
   nu ați vrut să schimbați aranjamentul.

![La închiderea RViz: faceți clic pe Discard.](yt:7RVY4gUWgz4@9:58#crop=0.43,0.3,0.4,0.2)

2. Apăsați **Ctrl-C** în terminalele de navigare și Gazebo și așteptați să se închidă.
3. Tastați `exit` în fiecare terminal din container. Ieșirea din cel cu `docker run` oprește
   containerul, iar `--rm` îl șterge. Harta este în siguranță în `C:\maps` (sau `~/maps`) pe PC.

![Ieșirea din container cu exit.](yt:7RVY4gUWgz4@10:06#crop=0.5,0.55,0.5,0.45)
