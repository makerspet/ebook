# 7. Zaprogramuj swojego robota

W tym rozdziale napiszesz i uruchomisz dwa krótkie programy w Pythonie:

- **Obróć się do najbliższego obiektu.** Robot obraca się w miejscu w stronę wszystkiego, co jest
  bliżej niż 25 cm. Jest na tyle mały, że możesz go wypróbować na biurku.
- **Podążaj za mną.** Robot jedzie za najbliższym obiektem przed sobą, trzymając się 40 cm od
  niego. Idź powoli, a pojedzie za twoimi stopami.

Każdy program najpierw wypróbujesz w symulacji (rozdział 6), a potem na prawdziwym robocie. Teoria
robotyki nie jest potrzebna: kopiujesz kod, uruchamiasz go i obserwujesz robota. Po każdym
programie jest krótkie objaśnienie.

## Jak program rozmawia z robotem

Oprogramowanie robota opiera się na ROS 2, w którym programy wymieniają wiadomości w nazwanych
*tematach* (topics). Twoje programy korzystają tylko z dwóch:

- `/scan`: odczyty odległości z LiDAR-u, pełny obrót mniej więcej pięć razy na sekundę.
- `/cmd_vel`: polecenia jazdy, czyli prędkość do przodu i prędkość obrotu. Aplikacja teleop
  z rozdziału 3 też wysyła tu swoje polecenia.

Każdy program czyta `/scan`, decyduje, jak się poruszyć, i wysyła polecenie do `/cmd_vel`. Ten sam
program działa w symulacji i na prawdziwym robocie.

## Przygotuj folder na kod

Oprogramowanie robota działa w kontenerze Dockera, a wszystko, co w nim zapiszesz, znika po
zamknięciu kontenera. Dlatego trzymaj programy na komputerze i udostępnij ten folder kontenerowi.

1. Utwórz folder `C:\robot_code`.
2. Uruchom kontener do symulacji jak w rozdziale 6, z jeszcze jedną opcją `-v` dla folderu z kodem:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    W kontenerze folder `C:\robot_code` jest widoczny jako `/root/code`.

<div class="page-break"></div>

3. Pobierz do niego oba programy:

    ```
    cd /root/code
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/pl/face_closest.py
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/pl/follow_me.py
    ```

    Możesz też przepisać je z tego rozdziału: zapisz każdy w `C:\robot_code` w dowolnym edytorze
    tekstu, na przykład w Notatniku, wybierając jako typ pliku **All files** (Wszystkie pliki).

!!! note "Komputer z Ubuntu"
    Użyj polecenia `docker run` dla Ubuntu z rozdziału 8 z dodaną opcją
    `-v ~/robot_code:/root/code` i trzymaj programy w `~/robot_code`.

## Program 1: obróć się do najbliższego obiektu

### Wypróbuj w symulacji

1. W pierwszym terminalu kontenera uruchom symulowany świat:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. W drugim terminalu kontenera umieść czerwoną kulę 30 cm na prawo od robota:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -2.0 -y -0.8
    ```

    Robot startuje w punkcie `x = -2.0`, `y = -0.5`, zwrócony wzdłuż osi `x`. Zawsze umieszczaj
    obiekty tak, żeby nie nachodziły na robota; kula utworzona na nim odepchnie go.

3. Uruchom program:

    ```
    cd /root/code
    python3 face_closest.py
    ```

4. Obserwuj, jak robot obraca się w prawo, aż stanie przodem do kuli. Terminal pokazuje, co widzi
   robot; `0` oznacza prosto przed nim:

    ```
    najbliższy: 0.17 m, kąt   -1°
    ```

5. W oknie Gazebo naciśnij **T** (tryb przesuwania), przeciągnij kulę w inne miejsce blisko
   robota i zobacz, jak znów się obraca. Wszystko dalej niż 25 cm jest pomijane.
6. Naciśnij **Ctrl+C**, aby zatrzymać program. Przed wyjściem zatrzymuje on koła.

### Program

```python
"""Obraca się w miejscu przodem do najbliższego obiektu w promieniu 25 cm.

Uruchom w kontenerze z oprogramowaniem robota:  python3 face_closest.py
Zatrzymaj klawiszami Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # metry: wszystko dalej jest pomijane
TURN_SPEED = 1.0     # radiany na sekundę, maksymalnie
ON_TARGET = math.radians(5)  # wystarczająco blisko celu: przestań się obracać


def robot_angle(scan, i):
    """Kąt punktu i skanu widziany przez robota: 0 = prosto przed nim, + = w lewo, - = w prawo.

    LiDAR robota jest zamontowany do góry nogami, więc jego kąty biegną w przeciwną stronę
    i zaczynają się z tyłu. 180 stopni minus kąt skanu naprawia oba problemy.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # sprowadź do zakresu od -180 do 180 stopni


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Znajdź najbliższy poprawny punkt bliżej niż MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'najbliższy: {closest:.2f} m, kąt {math.degrees(angle):4.0f}°')
            if abs(angle) > ON_TARGET:
                # Obróć się w jego stronę: w lewo dla kątów dodatnich, w prawo dla ujemnych.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # pusty Twist oznacza „stop”


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # sami obsługujemy Ctrl+C
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # zatrzymaj koła przed wyjściem
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Jak to działa

- `on_scan` uruchamia się za każdym razem, gdy w `/scan` pojawi się nowy skan LiDAR-u.
- Pętla przechodzi przez wszystkie odczyty odległości i zapamiętuje najbliższy poniżej 25 cm.
- `robot_angle` zamienia pozycję odczytu w skanie na kąt wokół robota: `0` prosto przed nim,
  dodatni w lewo, ujemny w prawo.
- Jeśli obiekt jest odchylony o więcej niż 5 stopni, robot obraca się w jego stronę. Prędkość
  obrotu rośnie z kątem, więc robot zwalnia, gdy się ustawia. `twist.angular.z` to prędkość
  obrotu.
- Wysłanie pustego `Twist` do `/cmd_vel` zatrzymuje robota.

### Wypróbuj na robocie

1. Uruchom robota jak w rozdziale 3, startując kontener z dodanym folderem z kodem:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Potem uruchom `ros2 launch kaiaai_bringup physical.launch.py` i włącz robota.

2. Postaw robota na biurku, z dala od ścian i innych przedmiotów.
3. W drugim terminalu kontenera uruchom `python3 /root/code/face_closest.py`.
4. Trzymaj dłoń lub mały przedmiot, na przykład kubek, około 15–20 cm od robota i poruszaj nim.
   Robot obraca się przodem do niego. Z kubkiem postawionym z przodu po lewej stronie robota
   wyjście wygląda tak:

    ```
    najbliższy: 0.14 m, kąt   52°
    najbliższy: 0.14 m, kąt   52°
    ...
    najbliższy: 0.14 m, kąt   -2°
    ```

    Kubek jest na początku 52 stopnie w lewo; gdy robot staje do niego przodem, kąt spada do
    około 0 i robot się zatrzymuje.

    ![Robot obrócił się przodem do kubka. Laptop pokazuje w RViz skan LiDAR-u na żywo.](frames/robot_faces_cup.jpg)



!!! tip "Gdzie jest przód?"
    Zanim zaufasz ruchom robota, sprawdź wydruk: przedmiot trzymany przed robotem powinien dawać
    około `0°`; po jego lewej stronie około `90`; po prawej około `-90`.

## Program 2: podążaj za mną

### Wypróbuj w symulacji

1. Uruchom symulację od nowa (`Ctrl+C` i ponowne uruchomienie `world.launch.py`), aby robot wrócił
   na miejsce startu, zwrócony wzdłuż osi `x`.
2. Umieść kulę 70 cm przed robotem:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -1.3 -y -0.5
    ```

3. Uruchom program:

    ```
    python3 /root/code/follow_me.py
    ```

4. Robot podjeżdża do kuli i zatrzymuje się około 40 cm od niej:

    ```
    podążam: 0.40 m, kąt    3°
    ```

5. W Gazebo przeciągnij kulę (**T**) trochę dalej albo w bok. Robot jedzie za nią. Przeciągnij ją
   bliżej, a robot się cofnie.
6. Naciśnij **Ctrl+C**, aby zatrzymać.

### Program

```python
"""Podąża za najbliższym obiektem przed robotem, trzymając się 40 cm od niego.

Uruchom w kontenerze z oprogramowaniem robota:  python3 follow_me.py
Zatrzymaj klawiszami Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # metry: w jakiej odległości jechać za celem
SEE_DISTANCE = 1.00    # metry: wszystko dalej jest pomijane
SEE_ANGLE = math.radians(30)  # patrz 30 stopni w każdą stronę od kierunku na wprost
MAX_SPEED = 0.15       # metry na sekundę
MAX_TURN = 1.0         # radiany na sekundę


def robot_angle(scan, i):
    """Kąt punktu i skanu widziany przez robota: 0 = prosto przed nim, + = w lewo, - = w prawo.

    LiDAR robota jest zamontowany do góry nogami, więc jego kąty biegną w przeciwną stronę
    i zaczynają się z tyłu. 180 stopni minus kąt skanu naprawia oba problemy.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # sprowadź do zakresu od -180 do 180 stopni


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Znajdź najbliższy punkt w stożku przed robotem.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'podążam: {closest:.2f} m, kąt {math.degrees(angle):4.0f}°')
            # Jedź, aby zmniejszyć odstęp (cofnij się, gdy za blisko), i skręcaj w stronę celu.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # nic w zasięgu wzroku: stop


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # sami obsługujemy Ctrl+C
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # zatrzymaj koła przed wyjściem
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Jak to działa

- Robot patrzy tylko w stożek 60 stopni prosto przed sobą (`SEE_ANGLE`, po 30 stopni w każdą
  stronę) i do 1 m (`SEE_DISTANCE`). Jedzie za tym, co jest najbliżej w tym stożku.
- Prędkość do przodu zależy od odstępu: za daleko – jedzie do przodu; za blisko – cofa się; przy
  40 cm (`KEEP_DISTANCE`) stoi w miejscu. `twist.linear.x` to prędkość do przodu.
- Prędkość obrotu kieruje robota w stronę obiektu, tak jak w programie 1.
- Jeśli w stożku nic nie ma, robot się zatrzymuje.

### Wypróbuj na robocie

1. Uruchom robota jak przy programie 1 i postaw go na podłodze w wolnej przestrzeni.
2. Stań około 60 cm przed nim i uruchom `python3 /root/code/follow_me.py`.
3. Powoli się cofaj. Robot jedzie za twoimi stopami. Zrób krok w jego stronę, a się cofnie.
   Oto wyjście, gdy trzymam stopę przed robotem i nią poruszam:

    ```
    podążam: 0.66 m, kąt   25°
    podążam: 0.55 m, kąt   -2°
    podążam: 0.57 m, kąt   30°
    podążam: 0.37 m, kąt   -4°
    podążam: 0.29 m, kąt    0°
    ```

    ![Robot podąża za moją stopą.](frames/robot_follows_foot.jpg)

4. Naciśnij **Ctrl+C**, aby zatrzymać.

!!! warning
    Zrób wolne miejsce, zaczynaj powoli i trzymaj rękę blisko **Ctrl+C**. Robot jedzie za tym, co
    jest najbliżej przed nim, a może to być noga krzesła zamiast ciebie.

## Dostosuj go do siebie

Każde ustawienie to nazwana wartość na początku programu. Zmień ją, zapisz plik i uruchom program
ponownie:

- **Obróć się do najbliższego obiektu:** ustaw `MAX_DISTANCE = 0.5`, aby reagować na obiekty do
  50 cm.
- **Podążaj za mną:** ustaw `KEEP_DISTANCE = 0.6`, aby trzymać się dalej, albo
  `SEE_ANGLE = math.radians(15)`, aby zawęzić pole widzenia i rzadziej łapać nogę krzesła.
- **Prędkość:** zmniejsz `TURN_SPEED`, `MAX_SPEED` lub `MAX_TURN`, aby ruchy były łagodniejsze.

Trzymaj `MAX_SPEED` wyraźnie poniżej maksymalnej prędkości robota, około 0.4 m/s.

## Oddaj stery asystentowi AI

Asystent AI do programowania, który może uruchamiać polecenia na twoim komputerze, na przykład
Claude Code, potrafi sterować robotem przez ten sam kontener: obejrzeć skan LiDAR-u, uruchomić
twoje programy i wysyłać polecenia jazdy, a wszystko na podstawie próśb pisanych zwykłym językiem.
Właśnie tak testowałem programy z tego rozdziału na prawdziwym robocie.

1. Zainstaluj asystenta AI do programowania, który może uruchamiać polecenia terminala na twoim
   komputerze.
2. Uruchom robota jak w rozdziale 3, tak aby kontener `makerspet` działał, a robot był połączony.
3. W pierwszej wiadomości przekaż asystentowi potrzebne informacje i swoje zasady bezpieczeństwa:

    ```
    Oprogramowanie mojego robota działa w kontenerze Dockera o nazwie makerspet, a robot jest połączony.
    Uruchamiaj w nim polecenia tak: docker exec makerspet bash -lc "<polecenie>"
    Skan LiDAR-u jest w /scan; polecenia jazdy idą do /cmd_vel (geometry_msgs/Twist).
    Kąty skanu są odwrócone: kąt wokół robota to 180 stopni minus kąt skanu.
    Zasady: zanim ruszysz, sprawdź otoczenie, trzymaj prędkość poniżej 0.15 m/s, ogranicz każdy ruch do 15 sekund
    i zawsze kończ, wysyłając zerowy Twist do /cmd_vel.
    Najpierw powiedz mi, co robot widzi w promieniu 50 cm.
    ```

4. Potem poproś o to, czego chcesz, na przykład:
    - „Obok robota stoi kubek. Gdzie dokładnie?”
    - „Skopiuj face_closest.py do kontenera i uruchom go na 15 sekund.”
    - „Przed robotem jest moja stopa. Niech robot jedzie za nią przez 10 sekund.”

!!! warning
    Asystenci AI popełniają błędy. Przejrzyj każde polecenie, zanim je zatwierdzisz, trzymaj robota
    na podłodze, z dala od krawędzi, i trzymaj rękę blisko włącznika zasilania.
