# 5. Lăsați robotul să exploreze și să se deplaseze singur

Videoclip (în engleză): [Arduino/ROS2 robot self-drives - operation instructions](https://youtu.be/81-9q7QfkHs)
{: .video-link }

Acum robotul se deplasează singur. Mai întâi vă explorează locuința și construiește o hartă. Apoi
salvați harta și faceți clic pe orice punct din RViz; robotul planifică un traseu, merge acolo și
ocolește obstacolele.

Robotul trebuie să fie asamblat, pus în funcțiune și conectat la WiFi și la PC. Capitolul 4 vă
ajută: folosește aceeași imagine Docker, aceleași terminale și RViz. Socotiți cam 30 de minute,
mai ales privind robotul cum explorează.

![Robotul se deplasează singur pe sub un scaun; RViz arată harta și traseul planificat.](yt:RCPUQmvS37Q@0:14)

## Pregătiți locuința

LiDAR-ul vede obstacolele doar într-un singur plan orizontal, la înălțimea senzorului; tot ce este
mai jos îi este invizibil. Robotul se mai blochează și pe covoare groase și praguri înalte.

1. Îndepărtați obiectele joase sau acoperiți-le cu carton, ca LiDAR-ul să le poată vedea.
2. Îndepărtați sau blocați covoarele groase și pragurile înalte.

![Acoperiți obstacolele joase cu carton sau îndepărtați-le.](yt:81-9q7QfkHs@0:44)

![Îndepărtați covoarele groase.](yt:81-9q7QfkHs@0:46)

!!! update "De la înregistrarea videoclipului"
    Pregătiți și următoarele:

    - Acoperiți (de exemplu, cu carton) obiectele pe care LiDAR-ul nu le poate detecta: negre
      (nereflectorizante), transparente, prea joase pentru planul laserului, prea mici (de exemplu,
      plasă fină și rară), oglinzile și obiectele foarte reflectorizante, precum și obiectele aflate
      în lumină puternică în infraroșu apropiat (lumina soarelui, becuri cu incandescență).
    - Robotul nu poate trece peste covoare groase sau praguri mai înalte de aproximativ 5 mm (1/5″).
    - Păstrați scena nemișcată în timpul cartografierii; de exemplu, nu deschideți și nu închideți uși.
    - Faceți ordine și lăsați mult spațiu între obstacole.
    - Blocați rampele înclinate: ele înclină planul laserului LiDAR-ului și strică harta.

## Porniți software-ul robotului

Veți folosi trei ferestre de comandă: una pentru containerul Docker și legătura cu robotul, una
pentru cartografiere și navigare și una pentru explorare și salvarea hărții.

1. Deschideți Windows PowerShell, faceți clic în fereastra sa și apăsați **Alt+Shift+-** pentru a o
   împărți orizontal. Repetați până aveți trei panouri: sus, mijloc și jos.

2. În fereastra de sus, porniți imaginea Docker:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   `-v c:\maps:/root/maps` partajează `c:\maps` de pe PC cu containerul, așa că harta salvată
   rămâne și după oprirea containerului.

![Porniți imaginea Docker în fereastra de sus.](yt:81-9q7QfkHs@1:16)

!!! tip
    Porniți mai întâi serverul X: lansați **XLaunch** de pe desktop cu display number `0`
    (capitolul 2). Fără el, RViz nu își poate deschide fereastra.

!!! update "De la înregistrarea videoclipului"
    Pe lângă `kaiaai/kaiaai:iron` este disponibilă și o imagine ROS 2 Jazzy, `kaiaai/kaiaai:jazzy`.
    Ca s-o folosiți, schimbați eticheta (tag-ul) de la sfârșitul comenzii.

3. Faceți Ctrl-clic pe linkul de ajutor `https://github.com/kaiaai/kaiaai` afișat de container.
   Toate comenzile din acest capitol se află acolo, la **Command cheat sheets**, gata de copiat și
   lipit.

![Faceți Ctrl-clic pe linkul de ajutor pentru a deschide lista de comenzi.](yt:81-9q7QfkHs@1:24)

4. În fiecare dintre celelalte două ferestre, deschideți un shell Bash în container:

    ```
    docker exec -it makerspet bash
    ```

![Deschideți un shell Bash în ferestrele din mijloc și de jos.](yt:81-9q7QfkHs@1:30)

## Conectați-vă la robot

1. În fereastra de sus, porniți comunicarea cu robotul:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

![Porniți comunicarea cu robotul în fereastra de sus.](yt:81-9q7QfkHs@1:48)

2. Porniți robotul și așezați-l pe podea. După ce se conectează la WiFi și la PC, fereastra de sus
   îi afișează mesajele.

![Robotul este conectat: fereastra de sus îi afișează mesajele.](yt:81-9q7QfkHs@2:02)

## Lăsați robotul să exploreze și să creeze o hartă

1. În fereastra din mijloc, porniți cartografierea, navigarea și vizualizarea. `slam:=True`
   construiește o hartă nouă în timpul navigării (SLAM: localizare și cartografiere simultană):

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

![Porniți cartografierea și navigarea în fereastra din mijloc.](yt:81-9q7QfkHs@2:14)

2. RViz se deschide cu începutul hărții și panoul **Navigation 2** în stânga.

![RViz cu începutul hărții și panoul Navigation 2.](yt:81-9q7QfkHs@2:24#crop=0.18,0,0.82,1)

3. În fereastra de jos, porniți explorarea:

    ```
    ros2 launch explore_lite explore.launch.py
    ```

![Porniți explorarea în fereastra de jos.](yt:81-9q7QfkHs@2:34)

4. Priviți robotul cum explorează. Software-ul îl trimite mereu spre *frontiere*, marginile dintre
   zonele cartografiate și cele necunoscute, până nu mai rămâne nimic de explorat.

![Harta crește pe măsură ce robotul explorează.](yt:81-9q7QfkHs@2:52)

5. Când nu mai rămân frontiere, robotul se întoarce la punctul de plecare, iar fereastra de jos
   afișează `All frontiers traversed/tried out, stopping.`

![Explorarea s-a încheiat: harta este completă.](yt:81-9q7QfkHs@2:56)

## Salvați harta

1. Apăsați Ctrl-C în fereastra de jos pentru a opri explorarea.

2. În aceeași fereastră, salvați harta:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

3. Căutați mesajul `Map saved successfully`. Harta înseamnă două fișiere, `/root/maps/map.pgm`
   (imaginea) și `/root/maps/map.yaml` (setările ei), aflate și în `c:\maps` pe PC.

![Programul de salvare a hărții raportează succesul.](yt:81-9q7QfkHs@3:24#crop=0.615,0.52,0.385,0.48)

## Trimiteți robotul la o destinație

Navigarea rulează în continuare cu harta nouă, așa că puteți trimite robotul imediat în diverse
locuri.

1. Faceți clic pe **Nav2 Goal** în bara de instrumente din RViz.

![Faceți clic pe Nav2 Goal.](yt:81-9q7QfkHs@3:24)

2. Faceți clic și țineți apăsat pe hartă acolo unde vreți să meargă robotul.
3. Trageți pentru a stabili direcția în care trebuie să fie orientat la sosire (săgeata verde).
4. Eliberați butonul și priviți robotul cum se deplasează singur.

<div class="pair" markdown="1">
![Faceți clic și țineți apăsat pe destinație.](yt:81-9q7QfkHs@3:26)
![Trageți pentru a stabili orientarea, apoi eliberați.](yt:81-9q7QfkHs@3:28)
</div>

![Robotul urmează traseul planificat (linia subțire) până la obiectiv.](yt:81-9q7QfkHs@3:30)

5. Încercați încă câteva destinații.

## Deplasare autonomă cu harta salvată

Data viitoare, săriți peste explorare și încărcați harta salvată.

1. Apăsați Ctrl-C în fereastra din mijloc pentru a opri cartografierea și navigarea.

2. În fereastra din mijloc, porniți navigarea cu harta salvată:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml
    ```

![Porniți navigarea cu harta salvată.](yt:81-9q7QfkHs@4:06)

3. RViz arată harta salvată. Robotul încă nu știe unde se află, așa că panoul **Navigation 2**
   afișează `unknown`.

4. Faceți clic pe **2D Pose Estimate** în bara de instrumente.

![Faceți clic pe 2D Pose Estimate.](yt:81-9q7QfkHs@4:20)

5. Faceți clic și țineți apăsat în locul unde se află *acum* robotul pe hartă, trageți în direcția
   în care este orientat și eliberați.

![Faceți clic în locul robotului și trageți pentru a-i potrivi orientarea.](yt:81-9q7QfkHs@4:28)

6. Apare un nor de săgeți verzi: estimările robotului despre poziția sa. Norul se strânge pe măsură
   ce robotul merge și potrivește citirile LiDAR-ului cu harta. Robotul este gata.

![Norul verde de particule arată poziția estimată.](yt:81-9q7QfkHs@4:32)

7. Stabiliți o destinație cu **Nav2 Goal**, ca înainte.

8. Panoul **Navigation 2** arată dacă navigarea și localizarea sunt `active`, timpul estimat de
   sosire, distanța rămasă, timpul scurs și numărul de recuperări.

![Panoul Navigation 2 arată starea navigării.](yt:81-9q7QfkHs@4:50#crop=0,0.08,0.3,0.5)

<div class="page-break"></div>

## Oprirea

1. Apăsați Ctrl-C în fiecare fereastră.

2. Tastați `exit` în fereastra de sus pentru a opri containerul Docker. A fost pornit cu `--rm`,
   așa că este șters; harta este în siguranță în `c:\maps`.

3. Închideți PowerShell.

## Dacă navigarea eșuează: erori „Goal Failed”

**Goal Failed** înseamnă că robotul nu a găsit un traseu sigur până la obiectiv. De obicei,
obstacolele sunt prea apropiate unele de altele. Robotul vrea mult spațiu în jurul său: dacă
traseul trece prea aproape de un obstacol, chiar fără să-l atingă, robotul refuză să meargă.

Ca să remediați problema:

- Faceți o hartă curată. Dacă e strâmbă sau dezordonată, cartografiați din nou, conducând încet.
- Îndepărtați obstacolele.
- Lăsați mult spațiu între cele rămase.

![O hartă frumoasă și curată.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

!!! warning
    Navigarea eșuează și dacă PC-ul este prea lent. Urmăriți erori precum
    `Transform data too old when converting from odom to map`: prelucrarea odometriei a durat prea
    mult. Închideți alte programe solicitante sau folosiți un PC mai rapid.

## Reglarea navigării

Pentru a regla cartografierea și navigarea, editați `navigation.yaml`. În container se află aici:

```
/ros_ws/src/makerspet_mini/config/navigation.yaml
```

Reglarea cere experimente; căutați „ROS2 Nav2 tuning” pentru tutoriale. Setările pe care le veți
schimba cel mai probabil:

- **Viteza.** Viteza în modul autonom o stabilește controllerul Nav2, nu teleoperarea. În
  `controller_server`, la `FollowPath`:
  - `max_vel_x`: viteza maximă înainte, în m/s (implicit 0.22). Creșteți-o treptat, de exemplu la
    0.30, și setați `max_speed_xy` la aceeași valoare.
  - `max_vel_theta`: viteza maximă de viraj, în rad/s (implicit 1.0).
  - `acc_lim_x` și `acc_lim_theta`: opțional, pentru a atinge mai repede viteza dorită.
- **Raza de inflare (inflation radius).** Cât de departe stă robotul de obstacole. O valoare mai
  mare e mai sigură, dar provoacă mai multe erori „Goal Failed” în spații înguste.

!!! warning
    Păstrați `max_vel_x` cu o marjă confortabilă sub 0.4 m/s, limita mecanică a transmisiei (motor
    de 200 RPM, la 90% din capacitate). O viteză mai mare îi lasă și planificatorului mai puțin timp
    de reacție, așa că măriți valorile în pași mici și testați fiecare modificare.

Reporniți lansarea navigării (Ctrl-C, apoi porniți din nou) pentru a aplica modificările.
Containerul pornit cu `--rm` vă pierde modificările când se oprește; ca să le păstrați, faceți
commit containerului în imagine dintr-o fereastră de comandă Windows, înainte de a ieși:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

!!! tip
    Ați găsit valori mai bune decât cele implicite din `navigation.yaml`? Vă rog să le împărtășiți
    pe forumul de suport Maker's Pet.

!!! note "Mai mulți roboți deodată"
    Porniți câte un container Docker pentru fiecare robot, fiecare cu un `--name` unic și propriul
    port UDP pe gazdă, și configurați WiFi-ul fiecărui robot spre portul său. De exemplu (celelalte
    opțiuni ca mai sus):

    ```
    docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
    docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
    ```

    Apoi deschideți un shell cu `docker exec -it makerspet1 bash` sau `docker exec -it makerspet2 bash`.
