# 7. Je robot programmeren

In dit hoofdstuk schrijf en start je twee korte Python-programma's:

- **Draai naar het dichtstbijzijnde object.** De robot draait op de plaats naar alles binnen 25 cm.
  Het is klein genoeg om op je bureau uit te proberen.
- **Volg mij.** De robot volgt het dichtstbijzijnde object voor hem en blijft er 40 cm vandaan.
  Loop langzaam en hij volgt je voeten.

Je probeert elk programma eerst in de simulatie (hoofdstuk 6) en daarna op de echte robot. Je hebt
geen robotica-theorie nodig: je kopieert de code, start hem en kijkt naar de robot. Na elk programma
volgt een korte uitleg.

## Hoe een robotprogramma met de robot praat

De robotsoftware is gebouwd op ROS 2, waarin programma's berichten uitwisselen via benoemde
*topics*. Jouw programma's gebruiken er maar twee:

- `/scan`: de afstandsmetingen van de LiDAR, ongeveer vijf keer per seconde een volle cirkel.
- `/cmd_vel`: rijcommando's, een snelheid vooruit en een draaisnelheid. Ook de teleop-app voor het
  toetsenbord uit hoofdstuk 3 stuurt zijn commando's hierheen.

Elk programma leest `/scan`, beslist hoe de robot moet bewegen en stuurt een commando naar
`/cmd_vel`. Hetzelfde programma werkt in de simulatie en op de echte robot.

## Een map voor je code klaarzetten

De robotsoftware draait in een Docker-container, en alles wat je daarin opslaat, gaat verloren
wanneer de container stopt. Bewaar je programma's daarom op je pc en deel die map met de container.

1. Maak de map `C:\robot_code`.
2. Start de container voor de simulatie zoals in hoofdstuk 6, met één extra optie `-v` voor de
   codemap:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    In de container verschijnt `C:\robot_code` als `/root/code`.

<div class="page-break"></div>

3. Download beide programma's naar die map:

    ```
    cd /root/code
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/nl/face_closest.py
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/nl/follow_me.py
    ```

    Je kunt ze ook overtypen uit dit hoofdstuk: sla elk programma op in `C:\robot_code` met een
    willekeurige teksteditor, bijvoorbeeld Kladblok, en kies **All files** als bestandstype.

!!! note "Ubuntu-pc"
    Gebruik het Ubuntu-commando `docker run` uit hoofdstuk 8 met `-v ~/robot_code:/root/code`
    erbij, en bewaar je programma's in `~/robot_code`.

## Programma 1: draai naar het dichtstbijzijnde object

### Probeer het in de simulatie

1. Start in de eerste containerterminal de gesimuleerde wereld:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Zet in een tweede containerterminal de rode bal 30 cm rechts van de robot:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -2.0 -y -0.8
    ```

    De robot start op `x = -2.0`, `y = -0.5` en kijkt langs `x`. Zet objecten altijd zo neer dat ze
    de robot niet overlappen; een bal die bovenop de robot verschijnt, stoot hem weg.

3. Start het programma:

    ```
    cd /root/code
    python3 face_closest.py
    ```

4. Kijk hoe de robot naar rechts draait tot hij naar de bal kijkt. De terminal toont wat de robot
   ziet, waarbij `0` recht vooruit betekent:

    ```
    dichtstbij: 0.17 m op   -1 graden
    ```

5. Druk in het Gazebo-venster op **T** (translate mode, verplaatsen), sleep de bal naar een andere
   plek dicht bij de robot en kijk hoe hij weer draait. Alles verder dan 25 cm wordt genegeerd.
6. Druk op **Ctrl+C** om het programma te stoppen. Het zet de wielen stil voordat het eindigt.

### Het programma

```python
"""Draai op de plaats naar het dichtstbijzijnde object binnen 25 cm.

Start in de container van de robotsoftware:  python3 face_closest.py
Stop met Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # meter: negeer alles wat verder weg is
TURN_SPEED = 1.0     # radialen per seconde, hoogstens
ON_TARGET = math.radians(5)  # dichtbij genoeg: stop met draaien


def robot_angle(scan, i):
    """Hoek van scanpunt i zoals de robot het ziet: 0 = recht vooruit, + = links, - = rechts.

    De LiDAR van de robot zit ondersteboven, dus zijn hoeken lopen de andere kant op
    en beginnen aan de achterkant. 180 graden min de scanhoek corrigeert beide.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # terugbrengen naar -180..180 graden


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Zoek het dichtstbijzijnde geldige punt binnen MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'dichtstbij: {closest:.2f} m op {math.degrees(angle):4.0f} graden')
            if abs(angle) > ON_TARGET:
                # Draai ernaartoe: naar links bij positieve hoeken, naar rechts bij negatieve.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # een lege Twist betekent "stop"


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C handelen we zelf af
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # stop de wielen voordat het programma eindigt
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Hoe het werkt

- `on_scan` draait elke keer dat er een nieuwe LiDAR-scan binnenkomt op `/scan`.
- De lus loopt alle afstandsmetingen langs en onthoudt de dichtstbijzijnde onder 25 cm.
- `robot_angle` zet de positie van de meting in de scan om in een hoek rond de robot: `0` recht
  vooruit, positief naar links, negatief naar rechts.
- Staat het object meer dan 5 graden opzij, dan draait de robot ernaartoe. De draaisnelheid groeit
  met de hoek, dus hij draait langzamer naarmate hij beter gericht staat. `twist.angular.z` is de
  draaisnelheid.
- Een lege `Twist` publiceren op `/cmd_vel` stopt de robot.

### Probeer het op de robot

1. Neem de robot in gebruik zoals in hoofdstuk 3, en start de container met de codemap erbij:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Voer daarna `ros2 launch kaiaai_bringup physical.launch.py` uit en zet de robot aan.

2. Zet de robot op je bureau, uit de buurt van muren en andere objecten.
3. Voer in een tweede containerterminal `python3 /root/code/face_closest.py` uit.
4. Houd je hand of een klein object, zoals een beker, op ongeveer 15–20 cm van de robot en beweeg
   het rond. De robot draait ernaartoe. Met een beker links voor de robot ziet de uitvoer er zo uit:

    ```
    dichtstbij: 0.14 m op   52 graden
    dichtstbij: 0.14 m op   52 graden
    ...
    dichtstbij: 0.14 m op   -2 graden
    ```

    De beker staat eerst 52 graden naar links; zodra de robot ernaar kijkt, zakt de hoek naar
    ongeveer 0 en stopt de robot.

    ![De robot heeft zich naar de beker gedraaid. De laptop toont de live LiDAR-scan in RViz.](frames/robot_faces_cup.jpg)



!!! tip "Welke kant is voor?"
    Controleer de uitvoer voordat je op de bewegingen van de robot vertrouwt: houd een object voor
    de robot en je zou ongeveer `0 graden` moeten zien; links ervan ongeveer `90`; rechts ervan
    ongeveer `-90`.

## Programma 2: volg mij

### Probeer het in de simulatie

1. Start een nieuwe simulatie (`Ctrl+C` en start `world.launch.py` opnieuw), zodat de robot weer
   op zijn startplek staat en langs `x` kijkt.
2. Zet de bal 70 cm voor de robot:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -1.3 -y -0.5
    ```

3. Start het programma:

    ```
    python3 /root/code/follow_me.py
    ```

4. De robot rijdt naar de bal en stopt op ongeveer 40 cm ervan:

    ```
    volgen: 0.40 m op    3 graden
    ```

5. Sleep in Gazebo de bal (**T**) een stukje verder weg of opzij. De robot volgt. Sleep hem
   dichterbij en de robot rijdt achteruit.
6. Druk op **Ctrl+C** om te stoppen.

### Het programma

```python
"""Volg het dichtstbijzijnde object voor de robot en blijf er 40 cm vandaan.

Start in de container van de robotsoftware:  python3 follow_me.py
Stop met Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # meter: hoe ver de robot erachter blijft
SEE_DISTANCE = 1.00    # meter: negeer alles wat verder weg is
SEE_ANGLE = math.radians(30)  # kijk 30 graden naar elke kant van recht vooruit
MAX_SPEED = 0.15       # meter per seconde
MAX_TURN = 1.0         # radialen per seconde


def robot_angle(scan, i):
    """Hoek van scanpunt i zoals de robot het ziet: 0 = recht vooruit, + = links, - = rechts.

    De LiDAR van de robot zit ondersteboven, dus zijn hoeken lopen de andere kant op
    en beginnen aan de achterkant. 180 graden min de scanhoek corrigeert beide.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # terugbrengen naar -180..180 graden


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Zoek het dichtstbijzijnde punt in de kegel voor de robot.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'volgen: {closest:.2f} m op {math.degrees(angle):4.0f} graden')
            # Rijd om de afstand te verkleinen (achteruit als het te dichtbij is) en stuur naar het object.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # niets in zicht: stop


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C handelen we zelf af
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # stop de wielen voordat het programma eindigt
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Hoe het werkt

- De robot kijkt alleen naar een kegel van 60 graden recht vooruit (`SEE_ANGLE`, 30 graden naar
  elke kant) en tot 1 m ver (`SEE_DISTANCE`). Wat in die kegel het dichtstbij is, volgt hij.
- De snelheid vooruit hangt af van de afstand: te ver, dan rijdt hij vooruit; te dichtbij, dan
  rijdt hij achteruit; op 40 cm (`KEEP_DISTANCE`) staat hij stil. `twist.linear.x` is de snelheid
  vooruit.
- De draaisnelheid stuurt naar het object, zoals in programma 1.
- Staat er niets in de kegel, dan stopt de robot.

### Probeer het op de robot

1. Neem de robot in gebruik zoals bij programma 1 en zet hem op de vloer in een open ruimte.
2. Ga ongeveer 60 cm voor hem staan en voer `python3 /root/code/follow_me.py` uit.
3. Stap langzaam achteruit. De robot volgt je voeten. Stap naar hem toe en hij rijdt achteruit.
   Dit is de uitvoer met mijn voet voor de robot, terwijl ik hem heen en weer beweeg:

    ```
    volgen: 0.66 m op   25 graden
    volgen: 0.55 m op   -2 graden
    volgen: 0.57 m op   30 graden
    volgen: 0.37 m op   -4 graden
    volgen: 0.29 m op    0 graden
    ```

    ![De robot volgt mijn voet.](frames/robot_follows_foot.jpg)

4. Druk op **Ctrl+C** om te stoppen.

!!! warning
    Houd de ruimte vrij, begin langzaam en houd een hand bij **Ctrl+C**. De robot volgt wat het
    dichtstbij voor hem is, en dat kan een stoelpoot zijn in plaats van jij.

## Maak het je eigen

Elke instelling is een benoemde waarde bovenaan elk programma. Verander er een, sla het bestand op
en start het programma opnieuw:

- **Draai naar het dichtstbijzijnde object:** zet `MAX_DISTANCE = 0.5` om te reageren op objecten
  tot 50 cm ver.
- **Volg mij:** zet `KEEP_DISTANCE = 0.6` om verder achter te blijven, of
  `SEE_ANGLE = math.radians(15)` voor een smaller blikveld dat minder snel een stoelpoot oppikt.
- **Snelheid:** verlaag `TURN_SPEED`, `MAX_SPEED` of `MAX_TURN` voor rustigere bewegingen.

Houd `MAX_SPEED` ruim onder de topsnelheid van de robot van ongeveer 0.4 m/s.

## Laat een AI-assistent je robot besturen

Een AI-codeerassistent die commando's op je pc kan uitvoeren, zoals Claude Code, kan de robot
via dezelfde container aansturen: naar de LiDAR-scan kijken, je programma's starten en
rijcommando's sturen, allemaal op basis van verzoeken in gewone taal. Zo zijn de programma's in dit
hoofdstuk op een echte robot getest.

1. Installeer een AI-codeerassistent die terminalcommando's op je pc kan uitvoeren.
2. Neem de robot in gebruik zoals in hoofdstuk 3, zodat de container `makerspet` draait en de robot
   verbonden is.
3. Geef de assistent in je eerste bericht de informatie die hij nodig heeft en je veiligheidsregels:

    ```
    De software van mijn robot draait in een Docker-container met de naam makerspet, en de robot is verbonden.
    Voer commando's daarin uit met: docker exec makerspet bash -lc "<commando>"
    De LiDAR-scan staat op /scan; rijcommando's gaan naar /cmd_vel (geometry_msgs/Twist).
    De scanhoeken zijn gespiegeld: de hoek rond de robot is 180 graden min de scanhoek.
    Regels: kijk voordat je beweegt, blijf onder 0.15 m/s, beperk elke beweging tot 15 seconden,
    en sluit altijd af door een Twist met alleen nullen te publiceren op /cmd_vel.
    Vertel me eerst wat de robot binnen 50 cm ziet.
    ```

4. Vraag daarna wat je wilt, bijvoorbeeld:
    - "Ik heb een beker naast de robot gezet. Waar staat hij?"
    - "Kopieer face_closest.py naar de container en laat het 15 seconden draaien."
    - "Ik heb mijn voet voor de robot gezet. Laat hem 10 seconden mijn voet volgen."

!!! warning
    AI-assistenten maken fouten. Controleer elk commando voordat je het goedkeurt, houd de robot op
    de vloer en uit de buurt van randen, en houd een hand bij de aan/uit-schakelaar.
