# 4. Zmapuj pomieszczenie, sterując robotem

Wideo (po angielsku): [Map your room Step by Step using Arduino/ROS2 self-driving robot](https://youtu.be/7uo4BGxWHCA)
{: .video-link }

W tym rozdziale jeździsz robotem po domu, sterując nim z klawiatury komputera, a ROS2 buduje mapę
ze skanów LiDAR-u. Potem zapisujesz mapę na komputerze. W następnym rozdziale robot użyje tej mapy,
żeby jeździć samodzielnie.

Potrzebujesz zmontowanego robota z wgranym firmware'em, połączonego z siecią (rozdziały 1–3), oraz
Docker Desktop, VcXsrv i PowerShella na komputerze z Windows. Zmapowanie jednego lub dwóch pokoi
zajmuje około 15–30 minut.

![Robot mapuje pokoje LiDAR-em, a potem jeździ samodzielnie, korzystając z tej mapy.](yt:7uo4BGxWHCA@0:05)

## Przygotuj pomieszczenie

LiDAR widzi jeden cienki poziomy przekrój na wysokości swojego lasera, więc niektórych rzeczy po
prostu nie dostrzega.

!!! update "Od czasu nagrania filmu"
    - Zasłoń, na przykład kartonem, obiekty, których LiDAR nie wykrywa: czarne (nieodbijające
      światła), przezroczyste, zbyt niskie, by sięgnąć płaszczyzny lasera, bardzo cienkie lub
      ażurowe (drobna siatka), mocno oświetlone bliską podczerwienią (słońce, żarówki), a także
      lustra i obiekty silnie odbijające światło.
    - Robot nie przejedzie po grubym dywanie ani przez progi wyższe niż około 5 mm (1/5″).
    - Podczas mapowania nie zmieniaj otoczenia; na przykład nie otwieraj i nie zamykaj drzwi.
    - Uprzątnij pomieszczenie i zostaw dużo miejsca między przeszkodami.
    - Zasłoń pochyłe rampy. Rampa przechyla płaszczyznę lasera i psuje mapę.

## Uruchom oprogramowanie robota

1. Upewnij się, że Docker Desktop jest uruchomiony.

2. Uruchom serwer X, którego RViz potrzebuje do otwarcia okna: włącz XLaunch, zostaw **Multiple
   windows**, ustaw **Display number** na `0`, klikaj **Next** aż do końca, a na koniec **Finish**.
   Jego ikona pojawi się w zasobniku systemowym.

    ![W XLaunch ustaw Display number na zero.](yt:7uo4BGxWHCA@0:50#crop=0.05,0,0.9,0.62)

3. Uruchom Windows PowerShell.
4. Kliknij w oknie PowerShella i naciśnij **Alt+Shift+-**, aby podzielić je poziomo. Powtarzaj, aż
   będziesz mieć trzy panele: górny, środkowy i dolny.

5. W **górnym** oknie uruchom oprogramowanie robota:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    W porównaniu z rozdziałem 3 dochodzi tu `-v c:\maps:/root/maps`, które udostępnia folder
    `C:\maps` z Windows jako `/root/maps` (`~/maps`) w kontenerze. Bez tego `--rm` usunąłby twoją
    mapę po zamknięciu kontenera.

    ![Uruchom obraz Dockera z udostępnionym folderem map.](yt:7uo4BGxWHCA@1:23)

6. W **środkowym** i **dolnym** oknie otwórz powłoki w tym samym kontenerze:

    ```
    docker exec -it makerspet bash
    ```

    W każdym pojawi się znak zachęty `root@...:/ros_ws#`.

    ![Otwórz dwie kolejne powłoki poleceniem docker exec.](yt:7uo4BGxWHCA@1:30)

7. Kliknij `https://github.com/kaiaai/kaiaai` w komunikacie startowym i przewiń do
   **Command cheat sheets** › **Operate a physical robot**, aby kopiować i wklejać polecenia.

    ![Ściąga dla fizycznego robota.](yt:7uo4BGxWHCA@1:44#crop=0,0,0.42,1)

## Uruchom robota

1. W **górnym** oknie uruchom ROS2 i agenta micro-ROS, z którym łączy się robot:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

    ![Uruchom ROS2 i micro-ROS w górnym oknie.](yt:7uo4BGxWHCA@1:52)

2. Włącz robota i postaw go na podłodze.

    <div class="pair" markdown="1">
    ![Włącz włącznik zasilania.](yt:7uo4BGxWHCA@1:58)
    ![Postaw robota na podłodze.](yt:7uo4BGxWHCA@2:02)
    </div>

3. Gdy robot się połączy, górne okno wyświetli jego komunikaty, w tym model LiDAR-u.

    ![Robot się połączył.](yt:7uo4BGxWHCA@2:07#crop=0.59,0,0.41,0.28)

!!! note
    Pojedyncze wiersze `message(s) lost` i `RESULT_CRC_ERROR` są przy WiFi normalne. Żeby
    pojawiały się rzadko, zapewnij robotowi silny sygnał WiFi i nie obciążaj sieci, gdy robot
    działa: na przykład nie oglądaj filmów na innym komputerze ani telefonie w tej samej sieci WiFi.

## Uruchom teleoperację i mapowanie

1. W **dolnym** oknie uruchom teleoperację (zdalne sterowanie) z klawiatury:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

    ![Uruchom teleoperację w dolnym oknie.](yt:7uo4BGxWHCA@2:15)

2. W **środkowym** oknie uruchom Nav2 z SLAM (jednoczesną lokalizacją i mapowaniem) oraz RViz:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

    ![Uruchom mapowanie w środkowym oknie.](yt:7uo4BGxWHCA@2:27)

3. Po kilku sekundach otworzy się RViz i pokaże, jak zaczyna powstawać mapa.

    ![Wokół robota zaczyna powstawać mapa.](yt:7uo4BGxWHCA@2:38)

!!! note
    W ściądze z poleceniami jest też `ros2 launch kaiaai_bringup cartographer.launch.py`
    w punkcie „Create a map while driving manually”. Na filmie użyto
    `navigation.launch.py slam:=True`.

## Jeździj i mapuj pomieszczenie

1. Kliknij w **dolnym** oknie, aby to ono odbierało naciśnięcia klawiszy.
2. Steruj robotem:

    | Klawisz | Działanie |
    |---|---|
    | `w` / `x` | zwiększ / zmniejsz prędkość liniową (do przodu) |
    | `a` / `d` | zwiększ / zmniejsz prędkość kątową (skręt) |
    | `s` | jedź prosto |
    | `CAPS` | duży krok |
    | `Space` | natychmiastowe zatrzymanie |
    | `CTRL-C` | wyjście |

    Klawisze zmieniają prędkość krokowo; robot jedzie dalej, dopóki jej nie zmienisz albo nie
    naciśniesz `Space`.

    ![Klawisze teleoperacji.](yt:7uo4BGxWHCA@2:30#crop=0.59,0.52,0.41,0.38)

3. Jeździj możliwie wolno. Na filmie robot jedzie z prędkością 0.05 m/s i 0.2 rad/s, czyli jedno
   lub dwa naciśnięcia klawisza od zatrzymania.

    ![Jeździj wolno, a mapa będzie lepsza.](yt:7uo4BGxWHCA@2:53)

4. Odwiedź każdy pokój, jadąc wzdłuż ścian i okrążając meble, aż na mapie nie będzie luk.

    ![Mapa rośnie, gdy robot eksploruje (przyspieszenie 16×).](yt:7uo4BGxWHCA@3:10)

!!! update "Od czasu nagrania filmu"
    **Mapa jest przekrzywiona lub zniekształcona?** Jeździj i skręcaj powoli; szybki ruch mocno
    zaburza SLAM. Sprawdź czujniki poleceniem `ros2 launch kaiaai_bringup monitor_robot.launch.py`
    i zacznij od prostego pokoju (z jedną przeszkodą pośrodku).

    **Mapa się zniekształca albo robot „odpływa” z mapy?** Prędkość kół prawdopodobnie nie zgadza
    się z poleceniem, zwykle z powodu złej wartości PPR enkodera (impulsów na obrót) w
    `config.yaml`. Odczytaj ją poleceniem `ros2 param get /pet motor.encoder.ppr`. Aby ją
    zmierzyć, policz impulsy enkodera na jeden obrót koła i podziel przez 4 (firmware mnoży PPR
    przez 4, licząc zbocza kwadraturowe). Ustaw poprawne PPR i osiągalne Max RPM, a potem wgraj
    ponownie dane szkicu.

    **Skan przesuwa się na boki przy jeździe prosto?** Jeśli obrót wygląda poprawnie, a odometria
    jest skalibrowana, LiDAR jest zamontowany obrócony względem swojego układu w URDF. Dodaj
    przesunięcie kąta yaw do rpy złącza lasera; dla LiDAR-u obróconego o 180° dodaj 3.14 rad.

## Zapisz mapę i wyłącz wszystko

1. Kliknij w **dolnym** oknie i naciśnij **Ctrl+C**, aby zatrzymać teleoperację.

2. W tym samym oknie zapisz mapę:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

    Polecenie zapisuje w `C:\maps` pliki `map.pgm` (obraz) i `map.yaml` (rozdzielczość
    i początek układu). Poczekaj na komunikat `Map saved successfully`.

    ![Zapisz mapę.](yt:7uo4BGxWHCA@4:23.5)

    ![Mapa zapisana.](yt:7uo4BGxWHCA@4:25#crop=0.59,0.52,0.41,0.48)

3. Naciśnij **Ctrl+C** w środkowym i górnym oknie i poczekaj, aż procesy się zakończą.

    ![Zakończ wszystkie zadania klawiszami Ctrl+C.](yt:7uo4BGxWHCA@4:30)

4. Wpisz `exit` w każdej powłoce i zamknij PowerShella.
5. Wyłącz robota.

!!! update "Od czasu nagrania filmu"
    `--rm` odrzuca zmiany wprowadzone w kontenerze (twoja mapa jest bezpieczna w `C:\maps`). Aby
    zachować inne zmiany, na przykład edytowane pliki konfiguracyjne, zapisz działający kontener
    jako obraz z innego okna PowerShella, *zanim* z niego wyjdziesz:

    ```
    docker container commit makerspet kaiaai/kaiaai:iron
    ```

    Nie zapisuj ani nie publikuj obrazu, który zawiera sekrety, takie jak dane logowania do WiFi.

## Obejrzyj mapę

1. Otwórz Eksplorator plików i wpisz `C:\maps` w pasku adresu.

    ![Przejdź do C:\maps w Eksploratorze plików.](yt:7uo4BGxWHCA@4:58#crop=0,0.33,1,0.67)

    ![map.pgm i map.yaml.](yt:7uo4BGxWHCA@5:03#crop=0,0.33,1,0.45)

2. Otwórz `map.pgm` w przeglądarce obsługującej format PGM: w GIMP dla Windows
   (https://www.gimp.org/downloads/), jak na filmie, albo w lżejszym XnView. Białe to wolna
   przestrzeń, czarne to przeszkody, szare to obszar niezbadany.

    ![Mapa w GIMP.](yt:7uo4BGxWHCA@5:12)

3. Jeśli mapa jest obrócona, użyj w GIMP polecenia **View › Flip & Rotate › Rotate 90°
   counter-clockwise** (albo tego, które pasuje).
   To obraca widok, nie plik.

    ![Obróć widok w GIMP.](yt:7uo4BGxWHCA@5:18)

!!! tip
    Nie edytuj i nie zapisuj ponownie `map.pgm`. Robot użyje go razem z `map.yaml` w następnym
    rozdziale.

Czysta mapa ma proste ściany, zamknięte kontury i niewiele przypadkowych kropek. Jeśli twoja jest
dużo bardziej chaotyczna, uprzątnij pomieszczenie, jeździj wolniej i zmapuj je od nowa.

![Czysta mapa.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Dalej: robot jeździ samodzielnie, korzystając z tej mapy.
