# 7. Programozd a robotodat

Ebben a fejezetben két rövid Python-programot írsz meg és futtatsz:

- **Fordulj a legközelebbi tárgy felé.** A robot helyben fordul bármi felé, ami 25 cm-en belül
  van. Elég kicsi ahhoz, hogy az íróasztalodon is kipróbáld.
- **Kövess engem.** A robot követi az előtte lévő legközelebbi tárgyat, 40 cm távolságot tartva.
  Sétálj lassan, és a lábadat fogja követni.

Mindkét programot előbb szimulációban próbálod ki (6. fejezet), aztán a valódi roboton. Robotikai
elméletre nincs szükség: bemásolod a kódot, futtatod, és figyeled a robotot. Minden program után
rövid magyarázat következik.

## Hogyan beszél a program a robottal

A robotszoftver a ROS 2-re épül, amelyben a programok elnevezett *topicokon* (témákon) küldenek
egymásnak üzeneteket. A programjaid csak kettőt használnak:

- `/scan`: a LiDAR távolságmérései, másodpercenként körülbelül ötször egy teljes kör.
- `/cmd_vel`: vezetési parancsok, egy előremeneti és egy fordulási sebesség. A 3. fejezet
  billentyűzetes távirányító alkalmazása is ide küldi a parancsait.

Mindkét program olvassa a `/scan` topicot, eldönti, hogyan mozogjon, és parancsot küld a
`/cmd_vel` topicra. Ugyanaz a program működik a szimulációban és a valódi roboton is.

## Hozz létre mappát a kódodnak

A robotszoftver Docker-konténerben fut, és minden, amit benne mentesz, elvész, amikor a konténer
leáll. Ezért a programjaidat inkább a PC-den tárold, és oszd meg a mappát a konténerrel.

1. Hozd létre a `C:\robot_code` mappát.
2. Indítsd el a konténert a szimulációhoz a 6. fejezetben leírtak szerint, egy további `-v`
   kapcsolóval a kódmappához:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    A konténeren belül a `C:\robot_code` mappa `/root/code` néven jelenik meg.

<div class="page-break"></div>

3. Töltsd le bele mindkét programot:

    ```
    cd /root/code
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/hu/face_closest.py
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/hu/follow_me.py
    ```

    Be is gépelheted őket ebből a fejezetből: mentsd el mindegyiket a `C:\robot_code` mappába egy
    tetszőleges szövegszerkesztővel, például a Jegyzettömbbel, fájltípusként az **All files**
    (Minden fájl) lehetőséget választva.

!!! note "Ubuntu PC"
    Használd a 8. fejezet Ubuntus `docker run` parancsát, egészítsd ki a
    `-v ~/robot_code:/root/code` kapcsolóval, és a programjaidat a `~/robot_code` mappában tárold.

## 1. program: fordulj a legközelebbi tárgy felé

### Próbáld ki a szimulációban

1. Az első konténerterminálban indítsd el a szimulált világot:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Egy második konténerterminálban helyezd el a piros labdát 30 cm-re a robottól jobbra:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -2.0 -y -0.8
    ```

    A robot az `x = -2.0`, `y = -0.5` pontról indul, az `x` tengely irányába nézve. A tárgyakat
    mindig úgy helyezd el, hogy ne fedjék át a robotot; a rá helyezett labda ellöki a robotot.

3. Futtasd a programot:

    ```
    cd /root/code
    python3 face_closest.py
    ```

4. Nézd, ahogy a robot jobbra fordul, amíg a labda felé nem néz. A terminál kiírja, mit lát a
   robot; a `0` azt jelenti, hogy egyenesen előre:

    ```
    legközelebbi: 0.17 m, irány:   -1 fok
    ```

5. A Gazebo ablakában nyomd meg a **T** billentyűt (translate, azaz mozgatás mód), húzd a labdát
   egy másik helyre a robot közelében, és nézd, ahogy újra fordul. Ami 25 cm-nél távolabb van,
   azt figyelmen kívül hagyja.
6. A program leállításához nyomd meg a **Ctrl+C** billentyűket. Kilépés előtt megállítja a
   kerekeket.

### A program

```python
"""Helyben fordul, hogy a 25 cm-en belüli legközelebbi tárgy felé nézzen.

A robotszoftver konténerében futtasd:  python3 face_closest.py
Leállítás: Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # méter: a távolabbi tárgyakat figyelmen kívül hagyja
TURN_SPEED = 1.0     # radián másodpercenként, legfeljebb
ON_TARGET = math.radians(5)  # elég pontos: abbahagyja a fordulást


def robot_angle(scan, i):
    """Az i-edik szkenpont szöge a robot felől nézve: 0 = egyenesen előre, + = balra, - = jobbra.

    A robot LiDAR-ja fejjel lefelé van felszerelve, ezért a szögei fordított irányban nőnek,
    és hátulról indulnak. 180 fok mínusz a szken szöge mindkettőt korrigálja.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # -180..180 fok közé hozza


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # A MAX_DISTANCE-en belüli legközelebbi érvényes pont keresése.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'legközelebbi: {closest:.2f} m, irány: {math.degrees(angle):4.0f} fok')
            if abs(angle) > ON_TARGET:
                # Fordulás felé: pozitív szögnél balra, negatívnál jobbra.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # az üres Twist jelentése: „állj”


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # a Ctrl+C-t magunk kezeljük
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # kilépés előtt megállítja a kerekeket
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Hogyan működik

- Az `on_scan` minden alkalommal lefut, amikor új LiDAR-szken érkezik a `/scan` topicon.
- A ciklus végigmegy az összes távolságmérésen, és megjegyzi a legközelebbit 25 cm alatt.
- A `robot_angle` a mérés szkenen belüli helyzetét a robot körüli szöggé alakítja: `0` egyenesen
  előre, pozitív balra, negatív jobbra.
- Ha a tárgy 5 foknál jobban eltér, a robot felé fordul. A fordulási sebesség a szöggel együtt
  nő, így a robot lelassul, ahogy beáll az irányba. A `twist.angular.z` a fordulási sebesség.
- Ha üres `Twist` üzenetet küldesz a `/cmd_vel` topicra, a robot megáll.

### Próbáld ki a roboton

1. Helyezd üzembe a robotot a 3. fejezetben leírtak szerint, de a konténert a kódmappával
   kiegészítve indítsd:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Ezután futtasd a `ros2 launch kaiaai_bringup physical.launch.py` parancsot, és kapcsold be a
    robotot.

2. Tedd a robotot az íróasztalodra, távol a falaktól és más tárgyaktól.
3. Egy második konténerterminálban futtasd: `python3 /root/code/face_closest.py`.
4. Tartsd a kezedet vagy egy kis tárgyat, például egy bögrét körülbelül 15–20 cm-re a robottól,
   és mozgasd körbe. A robot felé fordul. Ha a bögre a robot előtt balra áll, a kimenet így néz
   ki:

    ```
    legközelebbi: 0.14 m, irány:   52 fok
    legközelebbi: 0.14 m, irány:   52 fok
    ...
    legközelebbi: 0.14 m, irány:   -2 fok
    ```

    A bögre kezdetben 52 fokkal balra van; amint a robot felé néz, a szög nagyjából 0-ra csökken,
    és a robot megáll.

    ![A robot a bögre felé fordult. A laptop az RViz-ben mutatja az élő LiDAR-szkent.](frames/robot_faces_cup.jpg)



!!! tip "Merre van az eleje?"
    Mielőtt a robot mozgására hagyatkoznál, ellenőrizd a kiírást: ha egy tárgyat a robot elé
    tartasz, nagyjából `0 fok` értéket kell mutatnia; ha balra tőle, nagyjából `90`-et; ha jobbra,
    nagyjából `-90`-et.

## 2. program: kövess engem

### Próbáld ki a szimulációban

1. Indíts új szimulációt (`Ctrl+C`, majd indítsd újra a `world.launch.py` fájlt), hogy a robot
   visszakerüljön a kiindulási helyére, az `x` tengely irányába nézve.
2. Helyezd el a labdát 70 cm-re a robot elé:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -1.3 -y -0.5
    ```

3. Futtasd a programot:

    ```
    python3 /root/code/follow_me.py
    ```

4. A robot a labda felé halad, és körülbelül 40 cm-re tőle megáll:

    ```
    követés: 0.40 m, irány:    3 fok
    ```

5. A Gazebóban húzd a labdát (**T**) kicsit távolabb vagy oldalra. A robot követi. Ha közelebb
   húzod, a robot tolat.
6. A leállításhoz nyomd meg a **Ctrl+C** billentyűket.

### A program

```python
"""Követi a robot előtti legközelebbi tárgyat, 40 cm távolságot tartva.

A robotszoftver konténerében futtasd:  python3 follow_me.py
Leállítás: Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # méter: ekkora távolságból követ
SEE_DISTANCE = 1.00    # méter: a távolabbi tárgyakat figyelmen kívül hagyja
SEE_ANGLE = math.radians(30)  # az egyenes iránytól 30 fokig néz mindkét oldalra
MAX_SPEED = 0.15       # méter másodpercenként
MAX_TURN = 1.0         # radián másodpercenként


def robot_angle(scan, i):
    """Az i-edik szkenpont szöge a robot felől nézve: 0 = egyenesen előre, + = balra, - = jobbra.

    A robot LiDAR-ja fejjel lefelé van felszerelve, ezért a szögei fordított irányban nőnek,
    és hátulról indulnak. 180 fok mínusz a szken szöge mindkettőt korrigálja.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # -180..180 fok közé hozza


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # A legközelebbi pont keresése a robot előtti kúpban.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'követés: {closest:.2f} m, irány: {math.degrees(angle):4.0f} fok')
            # Behozza a lemaradást (ha túl közel van, tolat), és a cél felé kormányoz.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # semmi sincs a látómezőben: megáll


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # a Ctrl+C-t magunk kezeljük
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # kilépés előtt megállítja a kerekeket
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Hogyan működik

- A robot csak az egyenesen előre néző 60 fokos kúpot figyeli (`SEE_ANGLE`, mindkét oldalra 30
  fok), legfeljebb 1 m távolságig (`SEE_DISTANCE`). Ami ebben a kúpban a legközelebb van, azt
  követi.
- Az előremeneti sebesség a távolságtól függ: ha túl messze van, előremegy; ha túl közel, tolat;
  40 cm-nél (`KEEP_DISTANCE`) egy helyben áll. A `twist.linear.x` az előremeneti sebesség.
- A fordulási sebesség a tárgy felé kormányoz, mint az 1. programban.
- Ha semmi sincs a kúpban, a robot megáll.

### Próbáld ki a roboton

1. Helyezd üzembe a robotot, mint az 1. programnál, és tedd a padlóra egy szabad területen.
2. Állj körülbelül 60 cm-re elé, és futtasd: `python3 /root/code/follow_me.py`.
3. Lassan lépj hátra. A robot követi a lábadat. Ha felé lépsz, tolat.
   Íme a kimenet, miközben a lábamat a robot előtt ide-oda mozgatom:

    ```
    követés: 0.66 m, irány:   25 fok
    követés: 0.55 m, irány:   -2 fok
    követés: 0.57 m, irány:   30 fok
    követés: 0.37 m, irány:   -4 fok
    követés: 0.29 m, irány:    0 fok
    ```

    ![A robot a lábamat követi.](frames/robot_follows_foot.jpg)

4. A leállításhoz nyomd meg a **Ctrl+C** billentyűket.

!!! warning
    Tartsd szabadon a területet, kezdd lassan, és tartsd a kezed a **Ctrl+C** közelében. A robot
    azt követi, ami előtte a legközelebb van, és ez lehet egy székláb is, nem te.

## Tedd a magadévá

Minden beállítás egy elnevezett érték a programok elején. Módosíts egyet, mentsd el a fájlt, és
futtasd újra a programot:

- **Fordulj a legközelebbi tárgy felé:** a `MAX_DISTANCE = 0.5` beállítással 50 cm-ig reagál a
  tárgyakra.
- **Kövess engem:** a `KEEP_DISTANCE = 0.6` beállítással távolabb marad, a
  `SEE_ANGLE = math.radians(15)` beállítással pedig szűkebb lesz a látómezeje, így kisebb eséllyel
  akad rá egy széklábra.
- **Sebesség:** a finomabb mozgáshoz csökkentsd a `TURN_SPEED`, a `MAX_SPEED` vagy a `MAX_TURN`
  értékét.

A `MAX_SPEED` maradjon jóval a robot körülbelül 0.4 m/s-os legnagyobb sebessége alatt.

## Bízd egy MI-asszisztensre a robotod vezetését

Egy MI-alapú programozási asszisztens, amely parancsokat tud futtatni a PC-den, például a Claude
Code, ugyanazon a konténeren keresztül irányíthatja a robotot: megnézi a LiDAR-szkent, futtatja a
programjaidat, és vezetési parancsokat küld, mindezt köznapi nyelven megfogalmazott kérésekre. Így
teszteltem a fejezet programjait egy valódi roboton.

1. Telepíts egy MI-alapú programozási asszisztenst, amely terminálparancsokat tud futtatni a
   PC-den.
2. Helyezd üzembe a robotot a 3. fejezetben leírtak szerint, hogy a `makerspet` konténer fusson,
   és a robot csatlakozva legyen.
3. Az első üzenetedben add meg az asszisztensnek a szükséges tudnivalókat és a biztonsági
   szabályaidat:

    ```
    A robotom szoftvere egy makerspet nevű Docker-konténerben fut, és a robot csatlakozva van.
    Parancsokat így futtathatsz benne: docker exec makerspet bash -lc "<parancs>"
    A LiDAR-szken a /scan topicon van; a vezetési parancsok a /cmd_vel topicra mennek (geometry_msgs/Twist).
    A szken szögei tükrözöttek: a robot körüli szög 180 fok mínusz a szken szöge.
    Szabályok: mielőtt mozogsz, nézz körül, a sebesség maradjon 0.15 m/s alatt, minden mozgás legfeljebb 15 másodpercig tartson,
    és mindig egy nulla Twist üzenet /cmd_vel topicra küldésével fejezd be.
    Először mondd meg, mit lát a robot 50 cm-en belül.
    ```

4. Aztán kérd, amit szeretnél, például:
    - „Tettem egy bögrét a robot mellé. Hol van?”
    - „Másold be a face_closest.py-t a konténerbe, és futtasd 15 másodpercig.”
    - „A lábamat a robot elé tettem. Kövesse a lábamat 10 másodpercig.”

!!! warning
    Az MI-asszisztensek hibáznak. Minden parancsot nézz át, mielőtt jóváhagyod, tartsd a robotot a
    padlón, távol a szélektől, és tartsd a kezed a főkapcsoló közelében.
