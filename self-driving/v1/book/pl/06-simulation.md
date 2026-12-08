# 6. Ćwicz w symulacji (bez robota)

Wideo (po angielsku): [Simulate Arduino/ROS2 LiDAR robot using ROS2 Gazebo](https://youtu.be/7RVY4gUWgz4)
{: .video-link }

Artykuł uzupełniający (po angielsku): [Tutorial: Map, Navigate ROS2 Robot in Simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
{: .video-link }

Ten rozdział możesz przerobić w dowolnym momencie po zainstalowaniu oprogramowania na komputerze,
nawet zanim dotrze do ciebie zestaw. Symulowany robot Maker's Pet Mini jeździ po symulowanym salonie
w Gazebo, symulatorze robotów 3D. „Widzi” symulowanym LiDAR-em i korzysta z tego samego
oprogramowania ROS2 do mapowania (SLAM) i nawigacji (Nav2) co prawdziwy robot. Oto co zrobisz:

1. uruchomisz kontener Dockera i symulację Gazebo,
2. będziesz sterować robotem z klawiatury,
3. uruchomisz SLAM i Nav2 i zobaczysz, jak w RViz powstaje mapa,
4. będziesz wysyłać robota do celów na mapie, aż pokój zostanie zbadany,
5. zapiszesz mapę na komputerze.

Po zainstalowaniu oprogramowania zajmuje to około 15 minut. Film nagrano w Windows; polecenia dla
Ubuntu z artykułu uzupełniającego również tu są.

!!! note "Co musisz mieć"
    - **Komputer z Windows:** WSL2, Docker Desktop, serwer X VcXsrv (XLaunch), Windows PowerShell
      i obraz Dockera `kaiaai/kaiaai:iron`, zainstalowane jak w rozdziale 2.
    - **Komputer z Ubuntu:** Docker Engine, Terminator i obraz `kaiaai/kaiaai:iron`, jak
      w rozdziale 8.
    - W obu przypadkach pomiń kroki dotyczące Arduino i firmware'u.
    - Opcjonalnie: [XnView](https://www.xnview.com/) (lub dowolna przeglądarka plików `.pgm`), aby
      obejrzeć zapisaną mapę.

## Uruchom Dockera, serwer X i PowerShella (Windows)

1. Uruchom **Docker Desktop** i poczekaj, aż skończy „Starting the Docker Engine…”.
2. Na karcie **Images** sprawdź, czy jest na liście `kaiaai/kaiaai` z tagiem `iron`. Jeśli nie,
   pobierz go jak w rozdziale 2.

![Docker Desktop działa, obraz kaiaai/kaiaai:iron jest na liście.](yt:7RVY4gUWgz4@0:32)

3. Uruchom **XLaunch**. Zostaw **Multiple windows**, ustaw **Display number** na `0` (nie domyślne
   `-1`) i dokończ kreator jak w rozdziale 2. Okna Gazebo i RViz pojawiają się na tym serwerze X.

![W XLaunch ustaw numer ekranu na 0.](yt:7RVY4gUWgz4@0:42#crop=0,0,0.36,0.45)

<div class="page-break"></div>

4. Uruchom **Windows PowerShell**.

!!! tip
    Poniższe polecenie `docker run` udostępnia kontenerowi folder `C:\maps` jako `/root/maps`, więc
    mapy zapisane w Dockerze trafiają na twój komputer.

## Uruchom kontener Dockera

1. W PowerShellu uruchom kontener (skopiuj polecenie z artykułu uzupełniającego, aby uniknąć
   literówek):

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   Znak zachęty zmieni się na coś w rodzaju `root@655461ab2cde:/ros_ws#`. Dzięki
   `--name makerspet` możesz później otworzyć kolejne terminale w tym samym kontenerze.

![Kontener działa; znak zachęty zaczyna się od root@.](yt:7RVY4gUWgz4@1:36#crop=0.5,0,0.5,0.3)

2. Otwórz jeszcze dwa terminale. Ja dzielę okno na panele (w Windows Terminal naciśnij
   **Alt+Shift+-**); karty lub osobne okna też się sprawdzą.
3. W każdym nowym terminalu wejdź do działającego kontenera:

    ```
    docker exec -it makerspet bash
    ```

![Drugi panel otwarty w tym samym kontenerze poleceniem docker exec.](yt:7RVY4gUWgz4@1:58#crop=0.5,0,0.5,0.7)

!!! warning
    Nowy panel lub karta startuje w zwykłym PowerShellu (`PS C:\Users\...>`), gdzie polecenia ROS2
    nie działają. Najpierw uruchom `docker exec -it makerspet bash` i sprawdź, czy znak zachęty
    zaczyna się od `root@`. Na filmie popełniłem ten błąd.

![Ups: to polecenie ros2 wpisano w PowerShellu. Najpierw uruchom docker exec.](yt:7RVY4gUWgz4@3:56#crop=0.5,0.25,0.5,0.25)

### Na komputerze z Ubuntu

Zamiast tego użyj tych poleceń z artykułu uzupełniającego (podziel Terminator na trzy terminale):

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

```
sudo docker exec -it makerspet bash
```

Mapy zapisują się w `~/maps`.

## Uruchom symulację Gazebo

1. W pierwszym terminalu kontenera uruchom symulowany świat:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Poczekaj na okno Gazebo; pierwsze uruchomienie trwa chwilę. Terminal wyświetli
   `Successfully spawned entity [makerspet_mini]`.

<div class="pair" markdown="1">
![Gazebo się uruchamia.](yt:7RVY4gUWgz4@2:08)
![Symulowany salon; robot to mały czerwony krążek u dołu.](yt:7RVY4gUWgz4@2:24)
</div>

!!! note
    Zignoruj błędy ALSA / `Could not open playback device`: w Dockerze nie ma karty dźwiękowej.

!!! tip "Poruszanie się w Gazebo"
    Kółko myszy przybliża, przeciąganie przesuwa widok. Duża czerwona kula to tylko obiekt; robot to
    mały czerwony krążek z czarnym LiDAR-em na górze.

## Steruj robotem ręcznie

1. W drugim terminalu kontenera uruchom teleop z klawiatury:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

2. Program wyświetli listę klawiszy:

   - `w` / `x`: zwiększ / zmniejsz prędkość liniową (do przodu)
   - `a` / `d`: zwiększ / zmniejsz prędkość kątową (skręt)
   - `s`: jedź prosto (przestań skręcać)
   - `Space`: natychmiastowe zatrzymanie
   - `CAPS`: duże kroki
   - `Ctrl-C`: wyjście

![teleop_keyboard obok Gazebo; opis klawiszy w prawym dolnym rogu.](yt:7RVY4gUWgz4@2:38)

3. Kliknij w terminalu teleop i steruj. Każde naciśnięcie klawisza trochę zmienia prędkość. Robot
   utrzymuje ją, dopóki jej nie zmienisz; naciśnij **Space**, aby się zatrzymać.

![Sterowanie robotem; każde naciśnięcie klawisza wypisuje nową prędkość.](yt:7RVY4gUWgz4@3:02)

## Uruchom SLAM i Nav2

Zostaw Gazebo i teleop uruchomione.

1. W trzecim terminalu kontenera wpisz:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True
    ```

   `use_sim_time:=true` używa zegara symulatora; `slam:=True` buduje nową mapę zamiast wczytywać
   zapisaną.

![Polecenie uruchamiające nawigację.](yt:7RVY4gUWgz4@4:18#crop=0.5,0.35,0.5,0.15)

2. Otworzy się RViz. Przy SLAM pole Localization pokazuje `inactive`; tak ma być. Na mapie białe to
   wolna podłoga, ciemne kontury to ściany i meble, szarozielone to obszar niezbadany.

![RViz z panelami Displays i Navigation 2.](yt:7RVY4gUWgz4@4:32)

!!! tip "Rozmieszczenie okien"
    Chowam boczne panele RViz małą strzałką przy lewej krawędzi mapy i ustawiam Gazebo po lewej,
    RViz po prawej, a terminale pod spodem. Jeśli RViz jest zbyt wąski, przycisk **Nav2 Goal**
    chowa się za `»` na pasku narzędzi; poszerz okno.

3. Pojeździj trochę z teleop i obserwuj, jak rośnie mapa.

![Jazda z teleop, gdy SLAM buduje mapę.](yt:7RVY4gUWgz4@5:34)

4. Zanim pozwolisz robotowi jeździć samodzielnie, zatrzymaj teleop klawiszami **Ctrl-C**, inaczej
   teleop i Nav2 będą się kłócić o polecenia prędkości.

![Teleop zatrzymany klawiszami Ctrl-C.](yt:7RVY4gUWgz4@5:50#crop=0.5,0.8,0.5,0.2)

## Wysyłaj robota do celów

1. Kliknij **Nav2 Goal** na pasku narzędzi RViz.

![Przycisk Nav2 Goal.](yt:7RVY4gUWgz4@5:56#crop=0.43,0,0.57,0.25)

2. Kliknij lewym przyciskiem i przytrzymaj w miejscu, do którego ma pojechać robot.
3. Przeciągnij w kierunku, w którym ma być zwrócony po dotarciu. Zielona strzałka pokazuje cel.
4. Puść przycisk.

![Kliknij, przytrzymaj i przeciągnij; zielona strzałka to cel.](yt:7RVY4gUWgz4@6:12#crop=0.43,0,0.57,0.9)

5. Nav2 planuje trasę (cienka różowa linia), a robot nią jedzie. Po dotarciu terminal nawigacji
   wyświetla `Reached the goal!` / `Goal succeeded`.

![Nav2 planuje trasę, a robot nią jedzie.](yt:7RVY4gUWgz4@6:46)

6. Ustawiaj kolejne cele, najlepiej na skraju zbadanego (białego) obszaru, aby LiDAR widział nowe
   części pokoju.

<div class="pair" markdown="1">
![Odległy cel w niezbadanym kącie.](yt:7RVY4gUWgz4@7:28#crop=0.43,0,0.57,0.9)
![Nav2 planuje trasę wokół mebli.](yt:7RVY4gUWgz4@7:32#crop=0.43,0,0.57,0.9)
</div>

!!! tip "Gdy robot utknie"
    Jeśli licznik **Recoveries** w panelu Navigation 2 rośnie, pokaż panel boczny, kliknij
    **Cancel** i wskaż bliższy cel.

![Anulowanie celu.](yt:7RVY4gUWgz4@7:58#crop=0.43,0,0.57,0.9)

7. Powtarzaj, aż ściany utworzą zamknięty kontur bez szarozielonych obszarów w środku.

![Gotowa mapa.](yt:7RVY4gUWgz4@9:24)

!!! note
    Cały pokój możesz też zmapować ręcznie za pomocą `teleop_keyboard`; SLAM działa w obu
    przypadkach.

## Zapisz mapę

1. W wolnym terminalu kontenera wpisz:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

![Polecenie zapisu mapy.](yt:7RVY4gUWgz4@9:46#crop=0.5,0.8,0.5,0.2)

2. Poczekaj na `Map saved successfully`. `map.pgm` (obraz mapy) i `map.yaml` (rozmiar,
   rozdzielczość, początek układu) trafiają do `/root/maps`, czyli `C:\maps` w Windows lub
   `~/maps` w Ubuntu.

![Mapa zapisana: /root/maps/map.pgm i map.yaml.](yt:7RVY4gUWgz4@9:50#crop=0.5,0.8,0.5,0.2)

3. Otwórz `map.pgm` w XnView, aby ją obejrzeć.

![Zapisana mapa w XnView.](frames/living_room_map_viewed_in_xnview.jpg)

## Wyłącz wszystko

1. Zamknij RViz. Gdy pojawi się pytanie o zapis `navigation.rviz`, kliknij **Discard**, chyba że
   chcesz zmienić układ.

![Zamykanie RViz: kliknij Discard.](yt:7RVY4gUWgz4@9:58#crop=0.43,0.3,0.4,0.2)

2. Naciśnij **Ctrl-C** w terminalach nawigacji i Gazebo i poczekaj, aż się zakończą.
3. Wpisz `exit` w każdym terminalu kontenera. Wyjście z terminala z `docker run` zatrzymuje
   kontener, a `--rm` go usuwa. Twoja mapa jest bezpieczna w `C:\maps` (lub `~/maps`) na
   komputerze.

![Wychodzenie z kontenera poleceniem exit.](yt:7RVY4gUWgz4@10:06#crop=0.5,0.55,0.5,0.45)
