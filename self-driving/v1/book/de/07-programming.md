# 7. Deinen Roboter programmieren

In diesem Kapitel schreibst du zwei kurze Python-Programme und führst sie aus:

- **Zum nächsten Objekt drehen.** Der Roboter dreht sich auf der Stelle zu allem, was näher als
  25 cm ist. Das Programm ist klein genug, um es auf deinem Schreibtisch auszuprobieren.
- **Folge mir.** Der Roboter folgt dem nächsten Objekt vor ihm und hält dabei 40 cm Abstand. Geh
  langsam, und er folgt deinen Füßen.

Du probierst jedes Programm zuerst in der Simulation aus (Kapitel 6), dann auf dem echten Roboter.
Robotik-Theorie brauchst du nicht: Du kopierst den Code, führst ihn aus und beobachtest den Roboter.
Nach jedem Programm folgt eine kurze Erklärung.

## Wie ein Roboterprogramm mit dem Roboter spricht

Die Robotersoftware baut auf ROS 2 auf, wo Programme Nachrichten über benannte *Topics*
austauschen. Deine Programme verwenden nur zwei:

- `/scan`: die Abstandsmesswerte des LiDAR, etwa fünfmal pro Sekunde ein voller Kreis.
- `/cmd_vel`: Fahrbefehle, bestehend aus einer Vorwärtsgeschwindigkeit und einer
  Drehgeschwindigkeit. Auch die Tastatur-Fernsteuerung aus Kapitel 3 schickt ihre Befehle hierhin.

Jedes Programm liest `/scan`, entscheidet, wie es sich bewegen soll, und schickt einen Befehl an
`/cmd_vel`. Dasselbe Programm funktioniert in der Simulation und auf dem echten Roboter.

## Einen Ordner für deinen Code einrichten

Die Robotersoftware läuft in einem Docker-Container, und alles, was du darin speicherst, geht
verloren, wenn der Container beendet wird. Bewahre deine Programme deshalb auf deinem PC auf und gib
den Ordner für den Container frei.

1. Lege den Ordner `C:\robot_code` an.
2. Starte den Container für die Simulation wie in Kapitel 6, mit einer zusätzlichen `-v`-Option für
   den Code-Ordner:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Im Container erscheint `C:\robot_code` als `/root/code`.

<div class="page-break"></div>

3. Lade beide Programme dort hinein herunter:

    ```
    cd /root/code
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/de/face_closest.py
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/de/follow_me.py
    ```

    Du kannst sie auch aus diesem Kapitel abtippen: Speichere jedes in `C:\robot_code` mit einem
    beliebigen Texteditor, zum Beispiel dem Editor (Notepad), und wähle als Dateityp **All files**.

!!! note "Ubuntu-PC"
    Verwende den Ubuntu-Befehl `docker run` aus Kapitel 8, ergänzt um `-v ~/robot_code:/root/code`,
    und bewahre deine Programme in `~/robot_code` auf.

## Programm 1: zum nächsten Objekt drehen

### In der Simulation ausprobieren

1. Starte im ersten Container-Terminal die simulierte Welt:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Platziere in einem zweiten Container-Terminal den roten Ball 30 cm rechts vom Roboter:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -2.0 -y -0.8
    ```

    Der Roboter startet bei `x = -2.0`, `y = -0.5` und schaut in Richtung `x`. Platziere Objekte
    immer so, dass sie den Roboter nicht überlappen; ein Ball, der auf ihm erscheint, stößt den
    Roboter weg.

3. Führe das Programm aus:

    ```
    cd /root/code
    python3 face_closest.py
    ```

4. Sieh zu, wie sich der Roboter nach rechts dreht, bis er zum Ball schaut. Das Terminal zeigt, was
   der Roboter sieht; `0` bedeutet geradeaus:

    ```
    am nächsten: 0.17 m bei   -1 Grad
    ```

5. Drücke im Gazebo-Fenster **T** (Verschiebemodus), ziehe den Ball an eine andere Stelle nahe dem
   Roboter und sieh zu, wie er sich wieder dreht. Alles, was weiter als 25 cm entfernt ist, wird
   ignoriert.
6. Drücke **Ctrl+C**, um das Programm zu beenden. Es hält die Räder an, bevor es sich beendet.

### Das Programm

```python
"""Dreht sich auf der Stelle zum nächsten Objekt innerhalb von 25 cm.

Im Container der Robotersoftware ausführen:  python3 face_closest.py
Mit Ctrl+C beenden.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # Meter: alles, was weiter weg ist, ignorieren
TURN_SPEED = 1.0     # Radiant pro Sekunde, höchstens
ON_TARGET = math.radians(5)  # nah genug: nicht mehr drehen


def robot_angle(scan, i):
    """Winkel von Scanpunkt i aus Sicht des Roboters: 0 = geradeaus, + = links, - = rechts.

    Der LiDAR des Roboters ist kopfüber montiert, deshalb laufen seine Winkel andersherum
    und beginnen hinten. 180 Grad minus Scanwinkel korrigiert beides.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # auf -180..180 Grad umrechnen


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Den nächsten gültigen Punkt innerhalb von MAX_DISTANCE suchen.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'am nächsten: {closest:.2f} m bei {math.degrees(angle):4.0f} Grad')
            if abs(angle) > ON_TARGET:
                # Dorthin drehen: bei positiven Winkeln nach links, bei negativen nach rechts.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # ein leerer Twist bedeutet "anhalten"


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C behandeln wir selbst
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # vor dem Beenden die Räder anhalten
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### So funktioniert es

- `on_scan` läuft jedes Mal, wenn ein neuer LiDAR-Scan auf `/scan` ankommt.
- Die Schleife geht alle Abstandsmesswerte durch und behält den nächsten unter 25 cm.
- `robot_angle` rechnet die Position des Messwerts im Scan in einen Winkel um den Roboter um:
  `0` geradeaus, positiv nach links, negativ nach rechts.
- Liegt das Objekt mehr als 5 Grad daneben, dreht sich der Roboter zu ihm. Die Drehgeschwindigkeit
  wächst mit dem Winkel, deshalb wird er langsamer, je genauer er ausgerichtet ist.
  `twist.angular.z` ist die Drehgeschwindigkeit.
- Ein leerer `Twist`, auf `/cmd_vel` veröffentlicht, hält den Roboter an.

### Auf dem Roboter ausprobieren

1. Nimm den Roboter wie in Kapitel 3 in Betrieb und starte den Container dabei mit dem
   zusätzlichen Code-Ordner:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Führe dann `ros2 launch kaiaai_bringup physical.launch.py` aus und schalte den Roboter ein.

2. Stelle den Roboter auf deinen Schreibtisch, weg von Wänden und anderen Gegenständen.
3. Führe in einem zweiten Container-Terminal `python3 /root/code/face_closest.py` aus.
4. Halte deine Hand oder einen kleinen Gegenstand, etwa eine Tasse, etwa 15–20 cm vom Roboter
   entfernt und bewege sie herum. Der Roboter dreht sich zu ihr. Mit einer Tasse vorne links vom
   Roboter sieht die Ausgabe so aus:

    ```
    am nächsten: 0.14 m bei   52 Grad
    am nächsten: 0.14 m bei   52 Grad
    ...
    am nächsten: 0.14 m bei   -2 Grad
    ```

    Die Tasse steht anfangs 52 Grad links; sobald der Roboter zu ihr schaut, sinkt der Winkel auf
    etwa 0, und der Roboter hält an.

    ![Der Roboter hat sich zur Tasse gedreht. Der Laptop zeigt den LiDAR-Scan live in RViz.](frames/robot_faces_cup.jpg)



!!! tip "Wo ist vorne?"
    Bevor du dich auf die Bewegungen des Roboters verlässt, prüfe die Ausgabe: Ein Gegenstand vor
    dem Roboter sollte etwa `0 Grad` ergeben, links von ihm etwa `90`, rechts von ihm etwa `-90`.

## Programm 2: Folge mir

### In der Simulation ausprobieren

1. Starte eine frische Simulation (`Ctrl+C` und `world.launch.py` neu starten), damit der Roboter
   wieder an seinem Startpunkt steht und in Richtung `x` schaut.
2. Platziere den Ball 70 cm vor dem Roboter:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -1.3 -y -0.5
    ```

3. Führe das Programm aus:

    ```
    python3 /root/code/follow_me.py
    ```

4. Der Roboter fährt auf den Ball zu und hält etwa 40 cm davor an:

    ```
    folge: 0.40 m bei    3 Grad
    ```

5. Ziehe den Ball in Gazebo (**T**) etwas weiter weg oder zur Seite. Der Roboter folgt. Ziehst du
   ihn näher heran, fährt der Roboter zurück.
6. Drücke **Ctrl+C**, um das Programm zu beenden.

### Das Programm

```python
"""Folgt dem nächsten Objekt vor dem Roboter und hält 40 cm Abstand.

Im Container der Robotersoftware ausführen:  python3 follow_me.py
Mit Ctrl+C beenden.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # Meter: wie weit dahinter bleiben
SEE_DISTANCE = 1.00    # Meter: alles, was weiter weg ist, ignorieren
SEE_ANGLE = math.radians(30)  # 30 Grad nach jeder Seite von geradeaus schauen
MAX_SPEED = 0.15       # Meter pro Sekunde
MAX_TURN = 1.0         # Radiant pro Sekunde


def robot_angle(scan, i):
    """Winkel von Scanpunkt i aus Sicht des Roboters: 0 = geradeaus, + = links, - = rechts.

    Der LiDAR des Roboters ist kopfüber montiert, deshalb laufen seine Winkel andersherum
    und beginnen hinten. 180 Grad minus Scanwinkel korrigiert beides.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # auf -180..180 Grad umrechnen


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Den nächsten Punkt im Kegel vor dem Roboter suchen.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'folge: {closest:.2f} m bei {math.degrees(angle):4.0f} Grad')
            # Fahren, um den Abstand zu schließen (zurück, wenn zu nah), und zum Ziel lenken.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # nichts in Sicht: anhalten


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C behandeln wir selbst
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # vor dem Beenden die Räder anhalten
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### So funktioniert es

- Der Roboter schaut nur in einen 60-Grad-Kegel geradeaus (`SEE_ANGLE`, 30 Grad nach jeder Seite)
  und bis zu 1 m weit (`SEE_DISTANCE`). Was in diesem Kegel am nächsten ist, dem folgt er.
- Die Vorwärtsgeschwindigkeit hängt vom Abstand ab: zu weit, vorwärts fahren; zu nah, zurückfahren;
  bei 40 cm (`KEEP_DISTANCE`) stehen bleiben. `twist.linear.x` ist die Vorwärtsgeschwindigkeit.
- Die Drehgeschwindigkeit lenkt zum Objekt hin, wie in Programm 1.
- Ist nichts im Kegel, hält der Roboter an.

### Auf dem Roboter ausprobieren

1. Nimm den Roboter wie bei Programm 1 in Betrieb und stelle ihn auf den Boden, wo viel Platz ist.
2. Stell dich etwa 60 cm vor ihn und führe `python3 /root/code/follow_me.py` aus.
3. Geh langsam rückwärts. Der Roboter folgt deinen Füßen. Gehst du auf ihn zu, fährt er zurück.
   Hier ist die Ausgabe, während ich meinen Fuß vor dem Roboter hin und her bewege:

    ```
    folge: 0.66 m bei   25 Grad
    folge: 0.55 m bei   -2 Grad
    folge: 0.57 m bei   30 Grad
    folge: 0.37 m bei   -4 Grad
    folge: 0.29 m bei    0 Grad
    ```

    ![Der Roboter folgt meinem Fuß.](frames/robot_follows_foot.jpg)

4. Drücke **Ctrl+C**, um das Programm zu beenden.

!!! warning
    Halte den Bereich frei, fang langsam an und halte eine Hand in der Nähe von **Ctrl+C**. Der
    Roboter folgt dem, was vor ihm am nächsten ist, und das kann auch ein Stuhlbein sein statt du.

## Mach es zu deinem

Jede Einstellung ist ein benannter Wert am Anfang des jeweiligen Programms. Ändere einen, speichere
die Datei und führe das Programm erneut aus:

- **Zum nächsten Objekt drehen:** Setze `MAX_DISTANCE = 0.5`, um auf Objekte bis 50 cm Entfernung
  zu reagieren.
- **Folge mir:** Setze `KEEP_DISTANCE = 0.6`, um weiter zurückzubleiben, oder
  `SEE_ANGLE = math.radians(15)` für einen schmaleren Blick, der seltener ein Stuhlbein erfasst.
- **Geschwindigkeit:** Verringere `TURN_SPEED`, `MAX_SPEED` oder `MAX_TURN` für sanftere
  Bewegungen.

Halte `MAX_SPEED` deutlich unter der Höchstgeschwindigkeit des Roboters von etwa 0.4 m/s.

## Einen KI-Assistenten deinen Roboter steuern lassen

Ein KI-Programmierassistent, der Befehle auf deinem PC ausführen kann, etwa Claude Code, kann den
Roboter über denselben Container steuern: den LiDAR-Scan ansehen, deine Programme ausführen und
Fahrbefehle schicken, alles auf Zuruf in normaler Sprache. So wurden die Programme dieses Kapitels
auf einem echten Roboter getestet.

1. Installiere einen KI-Programmierassistenten, der Terminalbefehle auf deinem PC ausführen kann.
2. Nimm den Roboter wie in Kapitel 3 in Betrieb, sodass der Container `makerspet` läuft und der
   Roboter verbunden ist.
3. Gib dem Assistenten in deiner ersten Nachricht die nötigen Fakten und deine Sicherheitsregeln:

    ```
    Die Software meines Roboters läuft in einem Docker-Container namens makerspet, und der Roboter ist verbunden.
    Führe Befehle darin so aus: docker exec makerspet bash -lc "<Befehl>"
    Der LiDAR-Scan liegt auf /scan; Fahrbefehle gehen an /cmd_vel (geometry_msgs/Twist).
    Die Scanwinkel sind gespiegelt: Der Winkel um den Roboter ist 180 Grad minus Scanwinkel.
    Regeln: Schau, bevor du bewegst, bleib unter 0.15 m/s, begrenze jede Bewegung auf 15 Sekunden
    und schließe immer ab, indem du einen Null-Twist auf /cmd_vel veröffentlichst.
    Sag mir zuerst, was der Roboter im Umkreis von 50 cm sieht.
    ```

4. Bitte ihn dann um das, was du möchtest, zum Beispiel:
    - "Ich habe eine Tasse neben den Roboter gestellt. Wo ist sie?"
    - "Kopiere face_closest.py in den Container und führe es 15 Sekunden lang aus."
    - "Ich habe meinen Fuß vor den Roboter gestellt. Lass ihn 10 Sekunden lang meinem Fuß folgen."

!!! warning
    KI-Assistenten machen Fehler. Prüfe jeden Befehl, bevor du ihn freigibst, lass den Roboter auf
    dem Boden und weg von Kanten, und halte eine Hand in der Nähe des Ein/Aus-Schalters.
