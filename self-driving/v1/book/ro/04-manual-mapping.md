# 4. Cartografiați-vă locuința conducând robotul

Videoclip (în engleză): [Map your room Step by Step using Arduino/ROS2 self-driving robot](https://youtu.be/7uo4BGxWHCA)
{: .video-link }

În acest capitol conduceți robotul prin casă de la tastatura PC-ului, în timp ce ROS2 construiește o
hartă din scanările LiDAR-ului, apoi salvați harta pe PC. În capitolul următor robotul folosește
această hartă pentru a se deplasa singur.

Aveți nevoie de robotul asamblat, programat și conectat (capitolele 1–3), plus Docker Desktop,
VcXsrv și PowerShell pe PC-ul cu Windows. Cartografierea uneia sau a două camere durează cam 15–30
de minute.

![Robotul cartografiază camerele cu LiDAR-ul, apoi se deplasează singur folosind acea hartă.](yt:7uo4BGxWHCA@0:05)

## Pregătiți locuința

Un LiDAR vede o singură felie orizontală subțire, la înălțimea laserului său, așa că unele lucruri
îi sunt invizibile.

!!! update "De la înregistrarea videoclipului"
    - Acoperiți, de exemplu cu carton, obiectele pe care LiDAR-ul nu le poate detecta: negre
      (nereflectorizante), transparente, prea joase pentru a ajunge în planul laserului, foarte
      subțiri sau rare (plasă fină), puternic luminate de lumină în infraroșu apropiat (lumina
      soarelui, becuri cu incandescență), precum și oglinzile sau obiectele foarte reflectorizante.
    - Robotul nu poate trece peste covoare groase sau praguri mai înalte de aproximativ 5 mm (1/5″).
    - Păstrați scena nemișcată în timpul cartografierii; de exemplu, nu deschideți și nu închideți uși.
    - Faceți ordine și lăsați mult spațiu între obstacole.
    - Blocați rampele înclinate. O rampă înclină planul laserului și strică harta.

## Porniți software-ul robotului

1. Asigurați-vă că Docker Desktop rulează.

2. Porniți serverul X, de care RViz are nevoie pentru a-și deschide fereastra: rulați XLaunch,
   păstrați **Multiple windows**, setați **Display number** la `0`, faceți clic pe **Next** în
   restul pașilor și pe **Finish**. Pictograma sa apare în zona de notificare.

    ![În XLaunch, setați Display number la zero.](yt:7uo4BGxWHCA@0:50#crop=0.05,0,0.9,0.62)

3. Porniți Windows PowerShell.
4. Faceți clic în fereastra PowerShell și apăsați **Alt+Shift+-** pentru a o împărți orizontal.
   Repetați până aveți trei panouri: sus, mijloc și jos.

5. În fereastra de **sus**, porniți software-ul robotului:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Față de capitolul 3, comanda adaugă `-v c:\maps:/root/maps`, care partajează `C:\maps` din
    Windows cu `/root/maps` (`~/maps`) din container. Fără ea, `--rm` v-ar șterge harta la ieșirea
    din container.

    ![Porniți imaginea Docker cu folderul de hărți partajat.](yt:7uo4BGxWHCA@1:23)

6. În ferestrele din **mijloc** și de **jos**, deschideți shell-uri în același container:

    ```
    docker exec -it makerspet bash
    ```

    Fiecare afișează promptul `root@...:/ros_ws#`.

    ![Deschideți încă două shell-uri cu docker exec.](yt:7uo4BGxWHCA@1:30)

7. Faceți clic pe `https://github.com/kaiaai/kaiaai` în mesajul de pornire și derulați la
   **Command cheat sheets** › **Operate a physical robot** pentru a copia și lipi comenzile.

    ![Fișa cu comenzi pentru un robot fizic.](yt:7uo4BGxWHCA@1:44#crop=0,0,0.42,1)

## Puneți robotul în funcțiune

1. În fereastra de **sus**, porniți ROS2 și agentul micro-ROS la care se conectează robotul:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

    ![Porniți ROS2 și micro-ROS în fereastra de sus.](yt:7uo4BGxWHCA@1:52)

2. Porniți robotul și așezați-l pe podea.

    <div class="pair" markdown="1">
    ![Puneți întrerupătorul de alimentare pe pornit.](yt:7uo4BGxWHCA@1:58)
    ![Așezați robotul pe podea.](yt:7uo4BGxWHCA@2:02)
    </div>

3. După ce robotul se conectează, fereastra de sus îi afișează mesajele, inclusiv modelul LiDAR-ului.

    ![Robotul s-a conectat.](yt:7uo4BGxWHCA@2:07#crop=0.59,0,0.41,0.28)

!!! note
    Liniile ocazionale `message(s) lost` și `RESULT_CRC_ERROR` sunt normale prin WiFi. Ca să fie
    rare, asigurați-i robotului un semnal WiFi puternic și păstrați rețeaua liniștită cât timp
    rulează robotul: de exemplu, nu transmiteți video pe alt PC sau telefon din aceeași rețea WiFi.

## Porniți teleoperarea și cartografierea

1. În fereastra de **jos**, porniți teleoperarea de la tastatură:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

    ![Porniți teleoperarea în fereastra de jos.](yt:7uo4BGxWHCA@2:15)

2. În fereastra din **mijloc**, porniți Nav2 cu SLAM (localizare și cartografiere simultană) și
   RViz:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

    ![Porniți cartografierea în fereastra din mijloc.](yt:7uo4BGxWHCA@2:27)

3. RViz se deschide după câteva secunde și arată harta care începe să se formeze.

    ![Harta începe să se formeze în jurul robotului.](yt:7uo4BGxWHCA@2:38)

!!! note
    Lista de comenzi include și `ros2 launch kaiaai_bringup cartographer.launch.py` la
    „Create a map while driving manually”. Videoclipul folosește `navigation.launch.py slam:=True`.

## Conduceți robotul și cartografiați locuința

1. Faceți clic în fereastra de **jos**, ca să primească apăsările de taste.
2. Conduceți robotul:

    | Tastă | Acțiune |
    |---|---|
    | `w` / `x` | crește / scade viteza liniară (înainte) |
    | `a` / `d` | crește / scade viteza unghiulară (de viraj) |
    | `s` | mers drept |
    | `CAPS` | pas mare |
    | `Space` | oprire forțată |
    | `CTRL-C` | ieșire |

    Tastele schimbă viteza în trepte; robotul continuă să se miște până o schimbați sau apăsați
    `Space`.

    ![Tastele de teleoperare.](yt:7uo4BGxWHCA@2:30#crop=0.59,0.52,0.41,0.38)

3. Conduceți cât mai încet posibil. Videoclipul folosește 0.05 m/s și 0.2 rad/s, adică una sau două
   apăsări de tastă de pe loc.

    ![Conduceți încet pentru o hartă mai bună.](yt:7uo4BGxWHCA@2:53)

4. Treceți prin fiecare cameră, de-a lungul pereților și în jurul mobilei, până când harta nu mai
   are goluri.

    ![Harta crește pe măsură ce robotul explorează (viteză 16×).](yt:7uo4BGxWHCA@3:10)

!!! update "De la înregistrarea videoclipului"
    **Harta e strâmbă sau deformată?** Conduceți și virați încet; mișcările rapide deformează mult
    SLAM-ul. Verificați senzorii cu `ros2 launch kaiaai_bringup monitor_robot.launch.py` și începeți
    cu o cameră simplă (un singur obstacol în centru).

    **Harta se deformează sau robotul alunecă de pe ea?** Probabil viteza roților nu corespunde
    comenzii, de obicei din cauza unui PPR (impulsuri pe rotație) greșit al encoderului în
    `config.yaml`. Citiți-l cu `ros2 param get /pet motor.encoder.ppr`. Ca să-l măsurați, numărați
    impulsurile encoderului la o rotație a roții și împărțiți la 4 (firmware-ul înmulțește PPR-ul cu
    4 pentru fronturile în cuadratură). Setați PPR-ul corect și un Max RPM realizabil, apoi
    reîncărcați datele sketch-ului.

    **Scanarea alunecă lateral când mergeți drept?** Dacă rotația pare corectă și odometria este
    calibrată, LiDAR-ul este montat rotit față de cadrul său din URDF. Adăugați decalajul de yaw la
    rpy-ul articulației laserului; pentru un LiDAR montat rotit cu 180°, adăugați 3.14 rad.

## Salvați harta și opriți totul

1. Faceți clic în fereastra de **jos** și apăsați **Ctrl+C** pentru a opri teleoperarea.

2. În aceeași fereastră, salvați harta:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

    Comanda scrie `map.pgm` (imaginea) și `map.yaml` (rezoluția și originea) în `C:\maps`.
    Așteptați mesajul `Map saved successfully`.

    ![Salvați harta.](yt:7uo4BGxWHCA@4:23.5)

    ![Harta a fost salvată cu succes.](yt:7uo4BGxWHCA@4:25#crop=0.59,0.52,0.41,0.48)

3. Apăsați **Ctrl+C** în ferestrele din mijloc și de sus și așteptați să se încheie procesele.

    ![Opriți toate procesele cu Ctrl+C.](yt:7uo4BGxWHCA@4:30)

4. Tastați `exit` în fiecare shell și închideți PowerShell.
5. Opriți robotul.

!!! update "De la înregistrarea videoclipului"
    `--rm` renunță la modificările făcute în container (harta este în siguranță în `C:\maps`). Ca
    să păstrați alte modificări, de exemplu fișiere de configurare editate, faceți commit
    containerului care rulează dintr-o altă fereastră PowerShell, *înainte* de a ieși din el:

    ```
    docker container commit makerspet kaiaai/kaiaai:iron
    ```

    Nu faceți commit și nu publicați o imagine care conține date secrete, cum ar fi datele de
    autentificare WiFi.

## Vizualizați harta

1. Deschideți File Explorer și tastați `C:\maps` în bara de adrese.

    ![Mergeți la C:\maps în File Explorer.](yt:7uo4BGxWHCA@4:58#crop=0,0.33,1,0.67)

    ![map.pgm și map.yaml.](yt:7uo4BGxWHCA@5:03#crop=0,0.33,1,0.45)

2. Deschideți `map.pgm` într-un program care citește PGM: GIMP pentru Windows
   (https://www.gimp.org/downloads/), ca în videoclip, sau XnView, mai ușor. Albul este spațiu
   liber, negrul înseamnă obstacole, griul este neexplorat.

    ![Harta în GIMP.](yt:7uo4BGxWHCA@5:12)

3. Dacă harta apare rotită, folosiți **View › Flip & Rotate › Rotate 90° counter-clockwise** (sau
   varianta potrivită) în GIMP.
   Aceasta rotește vizualizarea, nu fișierul.

    ![Rotiți vizualizarea în GIMP.](yt:7uo4BGxWHCA@5:18)

!!! tip
    Nu editați și nu salvați din nou `map.pgm`. Robotul îl folosește, împreună cu `map.yaml`, în
    capitolul următor.

O hartă curată are pereți drepți, contururi închise și puține puncte rătăcite. Dacă a dumneavoastră
e mult mai dezordonată, faceți ordine, conduceți mai încet și cartografiați din nou.

![O hartă curată.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

În continuare: lăsați robotul să se deplaseze singur folosind această hartă.
