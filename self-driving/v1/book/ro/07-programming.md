# 7. Programați-vă robotul

În acest capitol scrieți și rulați două programe Python scurte:

- **Întoarce-te spre cel mai apropiat obiect.** Robotul se rotește pe loc spre orice obiect aflat
  la cel mult 25 cm. Este destul de mic ca să-l încercați pe birou.
- **Urmează-mă.** Robotul urmează cel mai apropiat obiect din fața sa, păstrând o distanță de
  40 cm. Mergeți încet și vă urmează picioarele.

Încercați fiecare program mai întâi în simulare (capitolul 6), apoi pe robotul real. Nu este nevoie
de teorie de robotică: copiați codul, îl rulați și priviți robotul. După fiecare program urmează o
scurtă explicație.

## Cum comunică un program cu robotul

Software-ul robotului este construit pe ROS 2, unde programele schimbă mesaje pe *topicuri* cu
nume. Programele dumneavoastră folosesc doar două:

- `/scan`: citirile de distanță ale LiDAR-ului, un cerc complet de aproximativ cinci ori pe secundă.
- `/cmd_vel`: comenzile de deplasare, o viteză de înaintare și o viteză de viraj. Aplicația de
  teleoperare de la tastatură din capitolul 3 își trimite tot aici comenzile.

Fiecare program citește `/scan`, decide cum să se miște și trimite o comandă pe `/cmd_vel`. Același
program funcționează în simulare și pe robotul real.

## Pregătiți un folder pentru cod

Software-ul robotului rulează într-un container Docker, iar tot ce salvați în el se pierde când
containerul se oprește. Păstrați deci programele pe PC și partajați folderul cu containerul.

1. Creați folderul `C:\robot_code`.
2. Porniți containerul pentru simulare ca în capitolul 6, cu încă o opțiune `-v` pentru folderul
   de cod:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    În container, `C:\robot_code` apare ca `/root/code`.

<div class="page-break"></div>

3. Descărcați ambele programe în el:

    ```
    cd /root/code
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/ro/face_closest.py
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/ro/follow_me.py
    ```

    Le puteți și tasta din acest capitol: salvați-le pe fiecare în `C:\robot_code` cu orice editor
    de text, de exemplu Notepad, alegând **All files** ca tip de fișier.

!!! note "PC cu Ubuntu"
    Folosiți comanda `docker run` pentru Ubuntu din capitolul 8, la care adăugați
    `-v ~/robot_code:/root/code`, și păstrați programele în `~/robot_code`.

## Programul 1: „întoarce-te spre cel mai apropiat obiect”

### Încercați-l în simulare

1. În primul terminal din container, porniți lumea simulată:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Într-un al doilea terminal din container, așezați mingea roșie la 30 cm în dreapta robotului:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -2.0 -y -0.8
    ```

    Robotul pornește din `x = -2.0`, `y = -0.5`, orientat de-a lungul axei `x`. Așezați
    întotdeauna obiectele astfel încât să nu se suprapună cu robotul; o minge apărută peste el îl
    aruncă într-o parte.

3. Rulați programul:

    ```
    cd /root/code
    python3 face_closest.py
    ```

4. Priviți cum robotul se rotește spre dreapta până ajunge cu fața spre minge. Terminalul arată ce
   vede robotul, `0` însemnând drept înainte:

    ```
    cel mai apropiat: 0.17 m la   -1 grade
    ```

5. În fereastra Gazebo, apăsați **T** (modul de translație), trageți mingea în alt loc lângă robot
   și priviți-l cum se rotește din nou. Orice obiect aflat la mai mult de 25 cm este ignorat.
6. Apăsați **Ctrl+C** pentru a opri programul. Acesta oprește roțile înainte de a ieși.

### Programul

```python
"""Se rotește pe loc spre cel mai apropiat obiect aflat la cel mult 25 cm.

Se rulează în containerul software-ului robotului:  python3 face_closest.py
Oprire cu Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # metri: ignoră tot ce e mai departe
TURN_SPEED = 1.0     # radiani pe secundă, cel mult
ON_TARGET = math.radians(5)  # destul de aproape: oprește rotirea


def robot_angle(scan, i):
    """Unghiul punctului i din scanare, văzut de robot: 0 = drept înainte, + = stânga, - = dreapta.

    LiDAR-ul robotului este montat cu capul în jos, așa că unghiurile lui merg în sens invers
    și pornesc din spate. 180 de grade minus unghiul scanării le corectează pe amândouă.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # aduce în intervalul -180..180 de grade


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Caută cel mai apropiat punct valid aflat la cel mult MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'cel mai apropiat: {closest:.2f} m la {math.degrees(angle):4.0f} grade')
            if abs(angle) > ON_TARGET:
                # Se rotește spre el: la stânga pentru unghiuri pozitive, la dreapta pentru negative.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # un Twist gol înseamnă „stop”


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # tratăm noi Ctrl+C
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # oprește roțile înainte de ieșire
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Cum funcționează

- `on_scan` rulează de fiecare dată când sosește o nouă scanare LiDAR pe `/scan`.
- Bucla parcurge toate citirile de distanță și o păstrează pe cea mai apropiată, sub 25 cm.
- `robot_angle` transformă poziția citirii în scanare într-un unghi în jurul robotului: `0` drept
  înainte, pozitiv la stânga, negativ la dreapta.
- Dacă obiectul este la mai mult de 5 grade de direcția robotului, acesta se rotește spre el.
  Viteza de rotire crește cu unghiul, așa că robotul încetinește pe măsură ce se aliniază.
  `twist.angular.z` este viteza de rotire.
- Publicarea unui `Twist` gol pe `/cmd_vel` oprește robotul.

### Încercați-l pe robot

1. Puneți robotul în funcțiune ca în capitolul 3, pornind containerul cu folderul de cod adăugat:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Apoi rulați `ros2 launch kaiaai_bringup physical.launch.py` și porniți robotul.

2. Așezați robotul pe birou, departe de pereți și de alte obiecte.
3. Într-un al doilea terminal din container, rulați `python3 /root/code/face_closest.py`.
4. Țineți mâna sau un obiect mic, de exemplu o cană, la 15–20 cm de robot și mișcați-l. Robotul
   se rotește spre el. Cu o cană așezată în fața robotului, în stânga, ieșirea arată așa:

    ```
    cel mai apropiat: 0.14 m la   52 grade
    cel mai apropiat: 0.14 m la   52 grade
    ...
    cel mai apropiat: 0.14 m la   -2 grade
    ```

    La început cana este la 52 de grade în stânga; după ce robotul ajunge cu fața spre ea, unghiul
    scade la aproximativ 0 și robotul se oprește.

    ![Robotul s-a rotit cu fața spre cană. Laptopul arată scanarea LiDAR în timp real în RViz.](frames/robot_faces_cup.jpg)



!!! tip "Unde este fața robotului?"
    Înainte să vă bazați pe mișcările robotului, verificați ce afișează: un obiect ținut în fața
    robotului trebuie să dea aproximativ `0 grade`; în stânga lui, aproximativ `90`; în dreapta
    lui, aproximativ `-90`.

## Programul 2: „urmează-mă”

### Încercați-l în simulare

1. Porniți o simulare nouă (`Ctrl+C` și relansați `world.launch.py`), ca robotul să revină la
   punctul de plecare, orientat de-a lungul axei `x`.
2. Așezați mingea la 70 cm în fața robotului:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -1.3 -y -0.5
    ```

3. Rulați programul:

    ```
    python3 /root/code/follow_me.py
    ```

4. Robotul merge spre minge și se oprește la aproximativ 40 cm de ea:

    ```
    urmăresc: 0.40 m la    3 grade
    ```

5. În Gazebo, trageți mingea (**T**) puțin mai departe sau într-o parte. Robotul o urmează.
   Trageți-o mai aproape și robotul dă înapoi.
6. Apăsați **Ctrl+C** pentru a opri.

### Programul

```python
"""Urmează cel mai apropiat obiect din fața robotului, păstrând o distanță de 40 cm.

Se rulează în containerul software-ului robotului:  python3 follow_me.py
Oprire cu Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # metri: la ce distanță rămâne în urmă
SEE_DISTANCE = 1.00    # metri: ignoră tot ce e mai departe
SEE_ANGLE = math.radians(30)  # privește 30 de grade de fiecare parte a direcției înainte
MAX_SPEED = 0.15       # metri pe secundă
MAX_TURN = 1.0         # radiani pe secundă


def robot_angle(scan, i):
    """Unghiul punctului i din scanare, văzut de robot: 0 = drept înainte, + = stânga, - = dreapta.

    LiDAR-ul robotului este montat cu capul în jos, așa că unghiurile lui merg în sens invers
    și pornesc din spate. 180 de grade minus unghiul scanării le corectează pe amândouă.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # aduce în intervalul -180..180 de grade


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Caută cel mai apropiat punct din conul din fața robotului.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'urmăresc: {closest:.2f} m la {math.degrees(angle):4.0f} grade')
            # Înaintează ca să reducă distanța (dă înapoi dacă e prea aproape) și virează spre țintă.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # nimic în raza vizuală: stop


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # tratăm noi Ctrl+C
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # oprește roțile înainte de ieșire
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Cum funcționează

- Robotul privește doar un con de 60 de grade drept înainte (`SEE_ANGLE`, 30 de grade de fiecare
  parte) și până la 1 m distanță (`SEE_DISTANCE`). Urmează ce este cel mai aproape în acel con.
- Viteza de înaintare depinde de distanță: prea departe, merge înainte; prea aproape, dă înapoi;
  la 40 cm (`KEEP_DISTANCE`), stă pe loc. `twist.linear.x` este viteza de înaintare.
- Viteza de viraj îl orientează spre obiect, ca în programul 1.
- Dacă nu este nimic în con, robotul se oprește.

### Încercați-l pe robot

1. Puneți robotul în funcțiune ca la programul 1 și așezați-l pe podea, într-un spațiu liber.
2. Stați la aproximativ 60 cm în fața lui și rulați `python3 /root/code/follow_me.py`.
3. Faceți încet câțiva pași înapoi. Robotul vă urmează picioarele. Faceți un pas spre el și dă
   înapoi. Iată ieșirea cu piciorul meu în fața robotului, mișcându-l în diverse direcții:

    ```
    urmăresc: 0.66 m la   25 grade
    urmăresc: 0.55 m la   -2 grade
    urmăresc: 0.57 m la   30 grade
    urmăresc: 0.37 m la   -4 grade
    urmăresc: 0.29 m la    0 grade
    ```

    ![Robotul îmi urmează piciorul.](frames/robot_follows_foot.jpg)

4. Apăsați **Ctrl+C** pentru a opri.

!!! warning
    Eliberați zona, începeți încet și țineți o mână aproape de **Ctrl+C**. Robotul urmează ce este
    cel mai aproape în fața lui, care poate fi un picior de scaun, nu dumneavoastră.

## Adaptați programele

Fiecare setare este o valoare cu nume în partea de sus a fiecărui program. Schimbați una, salvați
fișierul și rulați din nou programul:

- **„Întoarce-te spre cel mai apropiat obiect”:** setați `MAX_DISTANCE = 0.5` ca robotul să
  reacționeze la obiecte aflate la cel mult 50 cm.
- **„Urmează-mă”:** setați `KEEP_DISTANCE = 0.6` ca robotul să stea mai în spate, sau
  `SEE_ANGLE = math.radians(15)` pentru un câmp vizual mai îngust, care prinde mai greu un picior
  de scaun.
- **Viteza:** micșorați `TURN_SPEED`, `MAX_SPEED` sau `MAX_TURN` pentru mișcări mai blânde.

Păstrați `MAX_SPEED` mult sub viteza maximă a robotului, de aproximativ 0.4 m/s.

## Lăsați un asistent AI să vă conducă robotul

Un asistent AI de programare care poate rula comenzi pe PC, cum ar fi Claude Code, poate controla
robotul prin același container: se uită la scanarea LiDAR, vă rulează programele și trimite
comenzi de deplasare, totul pornind de la cereri formulate în limbaj obișnuit. Așa au fost testate
pe un robot real programele din acest capitol.

1. Instalați un asistent AI de programare care poate rula comenzi de terminal pe PC.
2. Puneți robotul în funcțiune ca în capitolul 3, astfel încât containerul `makerspet` să ruleze
   și robotul să fie conectat.
3. În primul mesaj, dați-i asistentului informațiile de care are nevoie și regulile de siguranță:

    ```
    Software-ul robotului meu rulează într-un container Docker numit makerspet, iar robotul este conectat.
    Rulează comenzi în el cu: docker exec makerspet bash -lc "<comandă>"
    Scanarea LiDAR este pe /scan; comenzile de deplasare merg pe /cmd_vel (geometry_msgs/Twist).
    Unghiurile scanării sunt în oglindă: unghiul în jurul robotului este 180 de grade minus unghiul scanării.
    Reguli: uită-te înainte să te miști, păstrează viteza sub 0.15 m/s, limitează fiecare mișcare la 15 secunde
    și încheie întotdeauna publicând un Twist zero pe /cmd_vel.
    Mai întâi, spune-mi ce vede robotul pe o rază de 50 cm.
    ```

4. Apoi cereți ce doriți, de exemplu:
    - „Am pus o cană lângă robot. Unde este?”
    - „Copiază face_closest.py în container și rulează-l timp de 15 secunde.”
    - „Am pus piciorul în fața robotului. Fă-l să-mi urmeze piciorul timp de 10 secunde.”

!!! warning
    Asistenții AI greșesc. Verificați fiecare comandă înainte de a o aproba, țineți robotul pe
    podea și departe de margini și țineți o mână aproape de întrerupătorul de alimentare.
