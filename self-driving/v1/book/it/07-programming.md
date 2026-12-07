# 7. Programma il tuo robot

In questo capitolo scrivi ed esegui due brevi programmi in Python:

- **Mettiti di fronte all'oggetto più vicino.** Il robot gira sul posto verso qualsiasi cosa entro
  25 cm. È abbastanza piccolo da provarlo sulla scrivania.
- **Seguimi.** Il robot segue l'oggetto più vicino davanti a sé, restando a 40 cm di distanza.
  Cammina piano e seguirà i tuoi piedi.

Provi ogni programma prima in simulazione (capitolo 6), poi sul robot vero. Non serve teoria di
robotica: copi il codice, lo esegui e guardi il robot. Dopo ogni programma trovi una breve
spiegazione.

## Come un programma parla con il robot

Il software del robot è basato su ROS 2, dove i programmi si scambiano messaggi su *topic* con un
nome. I tuoi programmi ne usano solo due:

- `/scan`: le letture di distanza del LiDAR, un giro completo circa cinque volte al secondo.
- `/cmd_vel`: i comandi di guida, una velocità in avanti e una velocità di rotazione. Anche l'app
  di teleoperazione da tastiera del capitolo 3 manda qui i suoi comandi.

Ogni programma legge `/scan`, decide come muoversi e manda un comando a `/cmd_vel`. Lo stesso
programma funziona in simulazione e sul robot vero.

## Prepara una cartella per il tuo codice

Il software del robot gira in un container Docker, e tutto ciò che salvi lì dentro va perso quando
il container termina. Tieni invece i tuoi programmi sul PC e condividi la cartella con il container.

1. Crea la cartella `C:\robot_code`.
2. Avvia il container per la simulazione come nel capitolo 6, con un'opzione `-v` in più per la
   cartella del codice:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Dentro il container, `C:\robot_code` compare come `/root/code`.

<div class="page-break"></div>

3. Scarica lì dentro entrambi i programmi:

    ```
    cd /root/code
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/it/face_closest.py
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/it/follow_me.py
    ```

    Puoi anche ricopiarli da questo capitolo: salva ciascuno in `C:\robot_code` con un editor di
    testo qualsiasi, per esempio il Blocco note, scegliendo **All files** (tutti i file) come tipo
    di file.

!!! note "PC Ubuntu"
    Usa il comando `docker run` per Ubuntu del capitolo 8 aggiungendo `-v ~/robot_code:/root/code`,
    e tieni i tuoi programmi in `~/robot_code`.

## Programma 1: mettiti di fronte all'oggetto più vicino

### Provalo in simulazione

1. Nel primo terminale del container, avvia il mondo simulato:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. In un secondo terminale del container, metti la palla rossa 30 cm a destra del robot:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -2.0 -y -0.8
    ```

    Il robot parte da `x = -2.0`, `y = -0.5`, rivolto lungo `x`. Posiziona sempre gli oggetti in
    modo che non si sovrappongano al robot; una palla creata sopra di lui lo fa volare via.

3. Esegui il programma:

    ```
    cd /root/code
    python3 face_closest.py
    ```

4. Guarda il robot girare a destra finché non è di fronte alla palla. Il terminale mostra cosa vede
   il robot, dove `0` significa dritto davanti:

    ```
    più vicino: 0.17 m a   -1 gradi
    ```

5. Nella finestra di Gazebo, premi **T** (modalità traslazione), trascina la palla in un altro
   punto vicino al robot e guardalo girare di nuovo. Tutto ciò che è più lontano di 25 cm viene
   ignorato.
6. Premi **Ctrl+C** per fermare il programma. Prima di uscire ferma le ruote.

### Il programma

```python
"""Gira sul posto per mettersi di fronte all'oggetto più vicino entro 25 cm.

Eseguilo dentro il container del software del robot:  python3 face_closest.py
Fermalo con Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # metri: ignora tutto ciò che è più lontano
TURN_SPEED = 1.0     # radianti al secondo, al massimo
ON_TARGET = math.radians(5)  # abbastanza allineato: smetti di girare


def robot_angle(scan, i):
    """Angolo del punto i della scansione visto dal robot: 0 = dritto davanti, + = sinistra, - = destra.

    Il LiDAR del robot è montato capovolto, quindi i suoi angoli girano nel verso opposto
    e partono da dietro. 180 gradi meno l'angolo della scansione corregge entrambe le cose.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # riporta nell'intervallo -180..180 gradi


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Trova il punto valido più vicino entro MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'più vicino: {closest:.2f} m a {math.degrees(angle):4.0f} gradi')
            if abs(angle) > ON_TARGET:
                # Gira verso l'oggetto: a sinistra per angoli positivi, a destra per quelli negativi.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # un Twist vuoto significa "fermati"


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # gestiamo noi Ctrl+C
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # ferma le ruote prima di uscire
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Come funziona

- `on_scan` viene eseguita ogni volta che arriva una nuova scansione del LiDAR su `/scan`.
- Il ciclo passa in rassegna tutte le letture di distanza e tiene la più vicina sotto i 25 cm.
- `robot_angle` trasforma la posizione della lettura nella scansione in un angolo intorno al
  robot: `0` dritto davanti, positivo a sinistra, negativo a destra.
- Se l'oggetto è spostato di più di 5 gradi, il robot gira verso di lui. La velocità di rotazione
  cresce con l'angolo, quindi il robot rallenta man mano che si allinea. `twist.angular.z` è la
  velocità di rotazione.
- Pubblicare un `Twist` vuoto su `/cmd_vel` ferma il robot.

### Provalo sul robot

1. Metti in funzione il robot come nel capitolo 3, avviando il container con la cartella del
   codice in più:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Poi esegui `ros2 launch kaiaai_bringup physical.launch.py` e accendi il robot.

2. Metti il robot sulla scrivania, lontano da pareti e altri oggetti.
3. In un secondo terminale del container, esegui `python3 /root/code/face_closest.py`.
4. Tieni la mano o un piccolo oggetto, come una tazza, a circa 15–20 cm dal robot e muovilo. Il
   robot gira per mettersi di fronte. Con una tazza davanti a sinistra del robot, l'output è
   così:

    ```
    più vicino: 0.14 m a   52 gradi
    più vicino: 0.14 m a   52 gradi
    ...
    più vicino: 0.14 m a   -2 gradi
    ```

    All'inizio la tazza è 52 gradi a sinistra; quando il robot le sta di fronte, l'angolo scende a
    circa 0 e il robot si ferma.

    ![Il robot si è girato verso la tazza. Il portatile mostra la scansione del LiDAR in tempo reale in RViz.](frames/robot_faces_cup.jpg)



!!! tip "Dov'è il davanti?"
    Prima di fidarti dei movimenti del robot, controlla cosa stampa: tieni un oggetto davanti al
    robot e dovresti leggere circa `0 gradi`; alla sua sinistra, circa `90`; alla sua destra, circa
    `-90`.

## Programma 2: seguimi

### Provalo in simulazione

1. Avvia una simulazione nuova (`Ctrl+C` e rilancia `world.launch.py`) così il robot torna al suo
   punto di partenza, rivolto lungo `x`.
2. Metti la palla 70 cm davanti al robot:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -1.3 -y -0.5
    ```

3. Esegui il programma:

    ```
    python3 /root/code/follow_me.py
    ```

4. Il robot va verso la palla e si ferma a circa 40 cm da lei:

    ```
    seguo: 0.40 m a    3 gradi
    ```

5. In Gazebo, trascina la palla (**T**) un po' più lontano o di lato. Il robot la segue. Trascinala
   più vicino e il robot arretra.
6. Premi **Ctrl+C** per fermarlo.

### Il programma

```python
"""Segue l'oggetto più vicino davanti al robot, restando a 40 cm.

Eseguilo dentro il container del software del robot:  python3 follow_me.py
Fermalo con Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # metri: a che distanza restare dietro
SEE_DISTANCE = 1.00    # metri: ignora tutto ciò che è più lontano
SEE_ANGLE = math.radians(30)  # guarda 30 gradi per lato rispetto al davanti
MAX_SPEED = 0.15       # metri al secondo
MAX_TURN = 1.0         # radianti al secondo


def robot_angle(scan, i):
    """Angolo del punto i della scansione visto dal robot: 0 = dritto davanti, + = sinistra, - = destra.

    Il LiDAR del robot è montato capovolto, quindi i suoi angoli girano nel verso opposto
    e partono da dietro. 180 gradi meno l'angolo della scansione corregge entrambe le cose.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # riporta nell'intervallo -180..180 gradi


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Trova il punto più vicino nel cono davanti al robot.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'seguo: {closest:.2f} m a {math.degrees(angle):4.0f} gradi')
            # Avanza per ridurre la distanza (arretra se è troppo vicino) e sterza verso il bersaglio.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # niente in vista: fermati


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # gestiamo noi Ctrl+C
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # ferma le ruote prima di uscire
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Come funziona

- Il robot guarda solo in un cono di 60 gradi dritto davanti a sé (`SEE_ANGLE`, 30 gradi per lato)
  e fino a 1 m di distanza (`SEE_DISTANCE`). Segue la cosa più vicina in quel cono.
- La velocità in avanti dipende dalla distanza: troppo lontano, va avanti; troppo vicino, arretra;
  a 40 cm (`KEEP_DISTANCE`), sta fermo. `twist.linear.x` è la velocità in avanti.
- La velocità di rotazione lo fa sterzare verso l'oggetto, come nel programma 1.
- Se nel cono non c'è niente, il robot si ferma.

### Provalo sul robot

1. Metti in funzione il robot come per il programma 1 e appoggialo sul pavimento in uno spazio
   libero.
2. Mettiti a circa 60 cm davanti a lui ed esegui `python3 /root/code/follow_me.py`.
3. Arretra piano. Il robot segue i tuoi piedi. Fai un passo verso di lui e arretra.
   Ecco l'output con il mio piede davanti al robot, mentre lo muovo:

    ```
    seguo: 0.66 m a   25 gradi
    seguo: 0.55 m a   -2 gradi
    seguo: 0.57 m a   30 gradi
    seguo: 0.37 m a   -4 gradi
    seguo: 0.29 m a    0 gradi
    ```

    ![Il robot che segue il mio piede.](frames/robot_follows_foot.jpg)

4. Premi **Ctrl+C** per fermarlo.

!!! warning
    Tieni la zona sgombra, parti piano e tieni una mano vicino a **Ctrl+C**. Il robot segue
    qualunque cosa sia più vicina davanti a lui, che potrebbe essere la gamba di una sedia invece
    di te.

## Rendilo tuo

Ogni impostazione è un valore con un nome all'inizio di ciascun programma. Cambiane uno, salva il
file ed esegui di nuovo il programma:

- **Mettiti di fronte all'oggetto più vicino:** imposta `MAX_DISTANCE = 0.5` per reagire agli
  oggetti fino a 50 cm di distanza.
- **Seguimi:** imposta `KEEP_DISTANCE = 0.6` per restare più indietro, o
  `SEE_ANGLE = math.radians(15)` per una visuale più stretta che difficilmente prende la gamba di
  una sedia.
- **Velocità:** abbassa `TURN_SPEED`, `MAX_SPEED` o `MAX_TURN` per movimenti più dolci.

Tieni `MAX_SPEED` ben sotto la velocità massima del robot, circa 0.4 m/s.

## Lascia che un assistente IA guidi il tuo robot

Un assistente IA per la programmazione che può eseguire comandi sul tuo PC, come Claude Code, può
controllare il robot attraverso lo stesso container: guardare la scansione del LiDAR, eseguire i
tuoi programmi e mandare comandi di guida, il tutto a partire da richieste in italiano semplice. È
così che i programmi di questo capitolo sono stati provati su un robot vero.

1. Installa un assistente IA per la programmazione che possa eseguire comandi da terminale sul tuo
   PC.
2. Metti in funzione il robot come nel capitolo 3, così il container `makerspet` è in esecuzione e
   il robot è connesso.
3. Nel primo messaggio, dai all'assistente le informazioni che gli servono e le tue regole di
   sicurezza:

    ```
    Il software del mio robot gira in un container Docker chiamato makerspet, e il robot è connesso.
    Esegui i comandi al suo interno con: docker exec makerspet bash -lc "<comando>"
    La scansione del LiDAR è su /scan; i comandi di guida vanno su /cmd_vel (geometry_msgs/Twist).
    Gli angoli della scansione sono speculari: l'angolo intorno al robot è 180 gradi meno l'angolo della scansione.
    Regole: guarda prima di muoverti, tieni la velocità sotto 0.15 m/s, limita ogni movimento a 15 secondi
    e finisci sempre pubblicando un Twist a zero su /cmd_vel.
    Per prima cosa, dimmi che cosa vede il robot entro 50 cm.
    ```

4. Poi chiedi quello che vuoi, per esempio:
    - "Ho messo una tazza accanto al robot. Dov'è?"
    - "Copia face_closest.py nel container ed eseguilo per 15 secondi."
    - "Ho messo il piede davanti al robot. Fagli seguire il mio piede per 10 secondi."

!!! warning
    Gli assistenti IA sbagliano. Controlla ogni comando prima di approvarlo, tieni il robot sul
    pavimento e lontano dai bordi, e tieni una mano vicino all'interruttore di accensione.
