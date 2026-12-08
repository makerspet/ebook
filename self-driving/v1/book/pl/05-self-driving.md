# 5. Pozwól robotowi samodzielnie eksplorować i jeździć

Wideo (po angielsku): [Arduino/ROS2 robot self-drives - operation instructions](https://youtu.be/81-9q7QfkHs)
{: .video-link }

Teraz robot jeździ samodzielnie. Najpierw eksploruje pomieszczenie i buduje mapę. Potem zapisujesz
mapę i klikasz dowolne miejsce w RViz; robot planuje trasę, jedzie tam i omija przeszkody.

Robot powinien być zmontowany, uruchomiony i połączony z WiFi oraz z twoim komputerem. Przyda się
rozdział 4: korzysta z tego samego obrazu Dockera, tych samych terminali i RViz. Zarezerwuj około
30 minut, głównie na obserwowanie, jak robot eksploruje.

![Robot sam przejeżdża pod krzesłem; RViz pokazuje mapę i zaplanowaną trasę.](yt:RCPUQmvS37Q@0:14)

## Przygotuj pomieszczenie

LiDAR widzi przeszkody tylko w jednej poziomej płaszczyźnie, na wysokości czujnika; wszystko, co
niżej, jest dla niego niewidoczne. Robot grzęźnie też na grubym dywanie i wysokich progach.

1. Usuń niskie przedmioty albo zasłoń je kartonem, aby LiDAR mógł je zobaczyć.
2. Usuń lub odgrodź gruby dywan i wysokie progi.

![Zasłoń niskie przeszkody kartonem albo je usuń.](yt:81-9q7QfkHs@0:44)

![Usuń gruby dywan.](yt:81-9q7QfkHs@0:46)

!!! update "Od czasu nagrania filmu"
    Przygotuj też następujące rzeczy:

    - Zasłoń (na przykład kartonem) obiekty, których LiDAR nie wykrywa: czarne (nieodbijające
      światła), przezroczyste, zbyt niskie dla płaszczyzny lasera, zbyt małe (np. drobna, rzadka
      siatka), lustra i obiekty silnie odbijające światło oraz obiekty w jasnym świetle bliskiej
      podczerwieni (słońce, żarówki).
    - Robot nie przejedzie po grubym dywanie ani przez progi wyższe niż około 5 mm (1/5″).
    - Podczas mapowania nie zmieniaj otoczenia; na przykład nie otwieraj i nie zamykaj drzwi.
    - Uprzątnij pomieszczenie i zostaw dużo miejsca między przeszkodami.
    - Zasłoń pochyłe rampy: przechylają płaszczyznę lasera LiDAR-u i psują mapę.

## Uruchom oprogramowanie robota

Użyjesz trzech okien poleceń: jednego dla kontenera Dockera i połączenia z robotem, jednego dla
mapowania i nawigacji i jednego dla eksploracji i zapisu mapy.

1. Otwórz Windows PowerShell, kliknij w jego oknie i naciśnij **Alt+Shift+-**, aby podzielić je
   poziomo. Powtarzaj, aż będziesz mieć trzy panele: górny, środkowy i dolny.

2. W górnym oknie uruchom obraz Dockera:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   `-v c:\maps:/root/maps` udostępnia kontenerowi folder `c:\maps` z twojego komputera, więc
   zapisana mapa przetrwa zatrzymanie kontenera.

![Uruchom obraz Dockera w górnym oknie.](yt:81-9q7QfkHs@1:16)

!!! tip
    Najpierw uruchom serwer X: włącz **XLaunch** z pulpitu z numerem ekranu `0` (rozdział 2). Bez
    niego RViz nie otworzy okna.

!!! update "Od czasu nagrania filmu"
    Obok `kaiaai/kaiaai:iron` dostępny jest też obraz z ROS 2 Jazzy, `kaiaai/kaiaai:jazzy`. Aby go
    użyć, zmień tag na końcu polecenia.

3. Kliknij z wciśniętym Ctrl link pomocy `https://github.com/kaiaai/kaiaai`, który wyświetla
   kontener. Wszystkie polecenia z tego rozdziału znajdziesz tam w sekcji **Command cheat
   sheets**, gotowe do skopiowania i wklejenia.

![Kliknij z Ctrl link pomocy, aby otworzyć ściągę z poleceniami.](yt:81-9q7QfkHs@1:24)

4. W każdym z pozostałych dwóch okien otwórz powłokę Bash wewnątrz kontenera:

    ```
    docker exec -it makerspet bash
    ```

![Otwórz powłokę Bash w środkowym i dolnym oknie.](yt:81-9q7QfkHs@1:30)

## Połącz się z robotem

1. W górnym oknie uruchom komunikację z robotem:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

![Uruchom komunikację z robotem w górnym oknie.](yt:81-9q7QfkHs@1:48)

2. Włącz robota i postaw go na podłodze. Gdy połączy się z WiFi i twoim komputerem, górne okno
   wyświetli jego komunikaty.

![Robot jest połączony: górne okno pokazuje jego komunikaty.](yt:81-9q7QfkHs@2:02)

## Pozwól robotowi eksplorować i stworzyć mapę

1. W środkowym oknie uruchom mapowanie, nawigację i wizualizację. `slam:=True` buduje nową mapę
   podczas nawigacji (SLAM: jednoczesna lokalizacja i mapowanie):

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

![Uruchom mapowanie i nawigację w środkowym oknie.](yt:81-9q7QfkHs@2:14)

2. Otworzy się RViz z początkiem mapy i panelem **Navigation 2** po lewej.

![RViz z początkiem mapy i panelem Navigation 2.](yt:81-9q7QfkHs@2:24#crop=0.18,0,0.82,1)

3. W dolnym oknie uruchom eksplorację:

    ```
    ros2 launch explore_lite explore.launch.py
    ```

![Uruchom eksplorację w dolnym oknie.](yt:81-9q7QfkHs@2:34)

4. Obserwuj, jak robot eksploruje. Oprogramowanie wysyła go do kolejnych *granic* (frontiers),
   czyli krawędzi między zmapowanym a nieznanym obszarem, aż nie zostanie nic do zbadania.

![Mapa rośnie, gdy robot eksploruje.](yt:81-9q7QfkHs@2:52)

5. Gdy nie zostanie już żadna granica, robot wraca na start, a dolne okno wyświetla
   `All frontiers traversed/tried out, stopping.`

![Eksploracja zakończona: mapa jest gotowa.](yt:81-9q7QfkHs@2:56)

## Zapisz mapę

1. Naciśnij Ctrl-C w dolnym oknie, aby zatrzymać eksplorację.

2. W tym samym oknie zapisz mapę:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

3. Poczekaj na `Map saved successfully`. Mapa to dwa pliki, `/root/maps/map.pgm` (obraz)
   i `/root/maps/map.yaml` (jej ustawienia), dostępne też w `c:\maps` na twoim komputerze.

![Zapis mapy zakończony sukcesem.](yt:81-9q7QfkHs@3:24#crop=0.615,0.52,0.385,0.48)

## Wyślij robota do celu

Nawigacja nadal działa z nową mapą, więc od razu możesz wysyłać robota w różne miejsca.

1. Kliknij **Nav2 Goal** na pasku narzędzi RViz.

![Kliknij Nav2 Goal.](yt:81-9q7QfkHs@3:24)

2. Kliknij i przytrzymaj na mapie w miejscu, do którego ma pojechać robot.
3. Przeciągnij, aby ustawić kierunek, w którym ma być zwrócony po dotarciu (zielona strzałka).
4. Puść przycisk i obserwuj, jak robot jedzie samodzielnie.

<div class="pair" markdown="1">
![Kliknij i przytrzymaj w miejscu docelowym.](yt:81-9q7QfkHs@3:26)
![Przeciągnij, aby ustawić orientację, i puść.](yt:81-9q7QfkHs@3:28)
</div>

![Robot jedzie do celu zaplanowaną trasą (cienka linia).](yt:81-9q7QfkHs@3:30)

5. Wypróbuj jeszcze kilka celów.

## Jeździj samodzielnie z zapisaną mapą

Następnym razem pomiń eksplorację i wczytaj zapisaną mapę.

1. Naciśnij Ctrl-C w środkowym oknie, aby zatrzymać mapowanie i nawigację.

2. W środkowym oknie uruchom nawigację z zapisaną mapą:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml
    ```

![Uruchom nawigację z zapisaną mapą.](yt:81-9q7QfkHs@4:06)

3. RViz pokazuje zapisaną mapę. Robot nie wie jeszcze, gdzie jest, więc panel **Navigation 2**
   pokazuje `unknown`.

4. Kliknij **2D Pose Estimate** na pasku narzędzi.

![Kliknij 2D Pose Estimate.](yt:81-9q7QfkHs@4:20)

5. Kliknij i przytrzymaj w *aktualnym* położeniu robota na mapie, przeciągnij w kierunku, w którym
   jest zwrócony, i puść.

![Kliknij w położeniu robota i przeciągnij zgodnie z jego orientacją.](yt:81-9q7QfkHs@4:28)

6. Pojawi się chmura zielonych strzałek: przypuszczenia robota co do jego pozycji. Zagęszcza się,
   gdy robot jedzie i dopasowuje odczyty LiDAR-u do mapy. Robot jest gotowy.

![Chmura zielonych cząstek pokazuje szacowaną pozycję.](yt:81-9q7QfkHs@4:32)

7. Ustaw cel przyciskiem **Nav2 Goal**, tak jak wcześniej.

8. Panel **Navigation 2** pokazuje, czy nawigacja i lokalizacja są aktywne (`active`), a także
   szacowany czas dotarcia, pozostały dystans, czas jazdy i liczbę manewrów ratunkowych
   (recoveries).

![Panel Navigation 2 pokazuje stan nawigacji.](yt:81-9q7QfkHs@4:50#crop=0,0.08,0.3,0.5)

<div class="page-break"></div>

## Wyłącz wszystko

1. Naciśnij Ctrl-C w każdym oknie.

2. Wpisz `exit` w górnym oknie, aby zatrzymać kontener Dockera. Został uruchomiony z `--rm`, więc
   zostanie usunięty; twoja mapa jest bezpieczna w `c:\maps`.

3. Zamknij PowerShella.

## Gdy nawigacja zawodzi: błędy „Goal Failed”

**Goal Failed** oznacza, że robot nie znalazł bezpiecznej trasy do celu. Zwykle przeszkody stoją
zbyt blisko siebie. Robot potrzebuje dużo miejsca wokół siebie: jeśli trasa prowadzi zbyt blisko
przeszkody, nawet jej nie dotykając, robot odmawia jazdy.

Jak to naprawić:

- Zrób czystą mapę. Jeśli jest przekrzywiona albo chaotyczna, zmapuj od nowa, jeżdżąc powoli.
- Usuń przeszkody.
- Zostaw dużo miejsca między pozostałymi.

![Ładna, czysta mapa.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

!!! warning
    Nawigacja zawodzi też, gdy komputer jest zbyt wolny. Wypatruj błędów takich jak
    `Transform data too old when converting from odom to map`: przetwarzanie odometrii trwało za
    długo. Zamknij inne wymagające programy albo użyj szybszego komputera.

## Strojenie nawigacji

Aby dostroić mapowanie i nawigację, edytuj `navigation.yaml`. W kontenerze znajdziesz go tutaj:

```
/ros_ws/src/makerspet_mini/config/navigation.yaml
```

Strojenie wymaga eksperymentów; poradników szukaj pod hasłem „ROS2 Nav2 tuning”. Ustawienia,
które najpewniej zmienisz:

- **Prędkość.** Prędkość jazdy autonomicznej ustala kontroler Nav2, a nie teleop.
  W `controller_server`, w sekcji `FollowPath`:
  - `max_vel_x`: maksymalna prędkość do przodu w m/s (domyślnie 0.22). Zwiększaj ją stopniowo, na
    przykład do 0.30, i ustaw `max_speed_xy` na tę samą wartość.
  - `max_vel_theta`: maksymalna prędkość obrotu w rad/s (domyślnie 1.0).
  - `acc_lim_x` i `acc_lim_theta`: opcjonalnie szybsze osiąganie prędkości docelowej.
- **Promień strefy buforowej (inflation radius).** Jak daleko robot trzyma się od przeszkód.
  Większy jest bezpieczniejszy, ale w ciasnych miejscach powoduje więcej błędów „Goal Failed”.

!!! warning
    Trzymaj `max_vel_x` wyraźnie poniżej 0.4 m/s, mechanicznego limitu napędu (silnik 200 RPM,
    z zapasem 90%). Wyższa prędkość daje też planerowi mniej czasu na reakcję, więc zwiększaj
    wartości małymi krokami i testuj każdą zmianę.

Aby zastosować zmiany, uruchom ponownie nawigację (Ctrl-C, potem znowu polecenie launch). Kontener
z `--rm` traci twoje zmiany po zatrzymaniu; aby je zachować, przed wyjściem zapisz go jako obraz
z okna poleceń Windows:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

!!! tip
    Masz lepsze wartości niż domyślne w `navigation.yaml`? Podziel się nimi na forum wsparcia
    Maker's Pet.

!!! note "Więcej niż jeden robot"
    Uruchom osobny kontener Dockera dla każdego robota, z unikalną nazwą `--name` i portem UDP
    hosta, i wskaż ten port w konfiguracji WiFi każdego robota. Na przykład (pozostałe opcje jak
    wyżej):

    ```
    docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
    docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
    ```

    Potem otwórz powłokę poleceniem `docker exec -it makerspet1 bash` lub
    `docker exec -it makerspet2 bash`.
