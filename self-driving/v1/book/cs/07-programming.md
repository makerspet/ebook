# 7. Naprogramujte svého robota

V této kapitole napíšete a spustíte dva krátké programy v Pythonu:

- **„Otoč se k nejbližšímu předmětu“.** Robot se na místě otočí k čemukoli, co je blíž než 25 cm.
  Je dost malý na to, abyste ho vyzkoušeli na stole.
- **„Následuj mě“.** Robot jede za nejbližším předmětem před sebou a drží se od něj 40 cm. Když
  půjdete pomalu, bude sledovat vaše nohy.

Každý program nejprve vyzkoušíte v simulaci (kapitola 6), pak na skutečném robotovi. Teorii robotiky
znát nemusíte: zkopírujete kód, spustíte ho a sledujete robota. Za každým programem následuje
krátké vysvětlení.

## Jak program komunikuje s robotem

Software robota je postavený na ROS 2, kde si programy vyměňují zprávy na pojmenovaných *topicích*.
Vaše programy používají jen dva:

- `/scan`: měření vzdálenosti z LiDARu, jeden celý kruh asi pětkrát za sekundu.
- `/cmd_vel`: povely k jízdě, tedy rychlost vpřed a rychlost otáčení. Sem posílá své povely
  i aplikace dálkového ovládání z klávesnice z kapitoly 3.

Každý program čte `/scan`, rozhodne, jak se pohnout, a pošle povel na `/cmd_vel`. Stejný program
funguje v simulaci i na skutečném robotovi.

## Připravte složku pro kód

Software robota běží v kontejneru Dockeru a vše, co v něm uložíte, se při ukončení kontejneru
ztratí. Programy proto mějte na svém PC a složku s kontejnerem sdílejte.

1. Vytvořte složku `C:\robot_code`.
2. Spusťte kontejner pro simulaci jako v kapitole 6, s jednou volbou `-v` navíc pro složku s kódem:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    V kontejneru se `C:\robot_code` objeví jako `/root/code`.

<div class="page-break"></div>

3. Stáhněte do ní oba programy:

    ```
    cd /root/code
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/cs/face_closest.py
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/cs/follow_me.py
    ```

    Programy můžete také opsat z této kapitoly: každý uložte do `C:\robot_code` v libovolném
    textovém editoru, například v Poznámkovém bloku, a jako typ souboru zvolte **All files**.

!!! note "PC s Ubuntu"
    Použijte příkaz `docker run` pro Ubuntu z kapitoly 8, doplňte do něj
    `-v ~/robot_code:/root/code` a programy mějte v `~/robot_code`.

## Program 1: otoč se k nejbližšímu předmětu

### Vyzkoušejte ho v simulaci

1. V prvním terminálu kontejneru spusťte simulovaný svět:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Ve druhém terminálu kontejneru umístěte červený míč 30 cm napravo od robota:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -2.0 -y -0.8
    ```

    Robot startuje na `x = -2.0`, `y = -0.5`, natočený ve směru osy `x`. Předměty vždy umisťujte
    tak, aby se nepřekrývaly s robotem; míč vložený přímo na robota ho odhodí stranou.

3. Spusťte program:

    ```
    cd /root/code
    python3 face_closest.py
    ```

4. Sledujte, jak se robot otáčí doprava, dokud není natočený k míči. Terminál ukazuje, co robot
   vidí; `0` znamená přímo vpřed:

    ```
    nejbližší: 0.17 m, úhel   -1°
    ```

5. V okně Gazeba stiskněte **T** (režim posouvání, translate), přetáhněte míč na jiné místo poblíž
   robota a sledujte, jak se znovu otočí. Cokoli dál než 25 cm se ignoruje.
6. Program ukončete klávesami **Ctrl+C**. Před ukončením zastaví kola.

### Program

```python
"""Otáčí se na místě k nejbližšímu předmětu do vzdálenosti 25 cm.

Spusťte v kontejneru se softwarem robota:  python3 face_closest.py
Ukončete klávesami Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # metry: cokoli dál se ignoruje
TURN_SPEED = 1.0     # radiány za sekundu, nejvýš
ON_TARGET = math.radians(5)  # dost přesně: přestat se otáčet


def robot_angle(scan, i):
    """Úhel bodu skenu i z pohledu robota: 0 = přímo vpřed, + = vlevo, - = vpravo.

    LiDAR robota je namontovaný vzhůru nohama, takže jeho úhly běží opačným směrem
    a začínají vzadu. Obojí napraví 180 stupňů minus úhel skenu.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # převod do rozsahu -180..180°


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Najdi nejbližší platný bod do vzdálenosti MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'nejbližší: {closest:.2f} m, úhel {math.degrees(angle):4.0f}°')
            if abs(angle) > ON_TARGET:
                # Otoč se k němu: doleva pro kladné úhly, doprava pro záporné.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # prázdný Twist znamená „stůj“


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C obsluhujeme sami
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # před ukončením zastav kola
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Jak to funguje

- `on_scan` se spustí pokaždé, když na `/scan` dorazí nový sken LiDARu.
- Smyčka projde všechna měření vzdálenosti a ponechá si nejbližší pod 25 cm.
- `robot_angle` převede polohu měření ve skenu na úhel kolem robota: `0` přímo vpřed, kladný
  vlevo, záporný vpravo.
- Pokud je předmět víc než 5 stupňů mimo, robot se k němu otočí. Rychlost otáčení roste s úhlem,
  takže robot zpomalí, jak se vyrovnává. `twist.angular.z` je rychlost otáčení.
- Odesláním prázdného `Twist` na `/cmd_vel` se robot zastaví.

### Vyzkoušejte ho na robotovi

1. Oživte robota jako v kapitole 3 a kontejner spusťte s přidanou složkou s kódem:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Pak spusťte `ros2 launch kaiaai_bringup physical.launch.py` a zapněte robota.

2. Postavte robota na stůl, dál od stěn a jiných předmětů.
3. Ve druhém terminálu kontejneru spusťte `python3 /root/code/face_closest.py`.
4. Držte ruku nebo malý předmět, například hrnek, asi 15–20 cm od robota a pohybujte s ním. Robot
   se k němu otáčí. S hrnkem postaveným vlevo před robotem vypadá výstup takto:

    ```
    nejbližší: 0.14 m, úhel   52°
    nejbližší: 0.14 m, úhel   52°
    ...
    nejbližší: 0.14 m, úhel   -2°
    ```

    Hrnek je na začátku 52 stupňů vlevo; jakmile je k němu robot natočený, úhel klesne asi na 0
    a robot se zastaví.

    ![Robot se otočil k hrnku. Notebook ukazuje živý sken LiDARu v RVizu.](frames/robot_faces_cup.jpg)



!!! tip "Kde je vpředu?"
    Než se budete na pohyby robota spoléhat, zkontrolujte výpis: předmět držený před robotem by měl
    ukazovat asi `0°`, nalevo od něj asi `90`, napravo asi `-90`.

## Program 2: následuj mě

### Vyzkoušejte ho v simulaci

1. Spusťte simulaci znovu (`Ctrl+C` a nové spuštění `world.launch.py`), aby byl robot zpět na
   startovním místě, natočený ve směru osy `x`.
2. Umístěte míč 70 cm před robota:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -1.3 -y -0.5
    ```

3. Spusťte program:

    ```
    python3 /root/code/follow_me.py
    ```

4. Robot jede k míči a zastaví se asi 40 cm od něj:

    ```
    sleduji: 0.40 m, úhel    3°
    ```

5. V Gazebu přetáhněte míč (**T**) o kousek dál nebo stranou. Robot jede za ním. Přitáhněte ho
   blíž a robot couvne.
6. Program ukončete klávesami **Ctrl+C**.

### Program

```python
"""Následuje nejbližší předmět před robotem a drží se 40 cm od něj.

Spusťte v kontejneru se softwarem robota:  python3 follow_me.py
Ukončete klávesami Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # metry: jak daleko za cílem zůstat
SEE_DISTANCE = 1.00    # metry: cokoli dál se ignoruje
SEE_ANGLE = math.radians(30)  # dívat se 30 stupňů na každou stranu od přímého směru
MAX_SPEED = 0.15       # metry za sekundu
MAX_TURN = 1.0         # radiány za sekundu


def robot_angle(scan, i):
    """Úhel bodu skenu i z pohledu robota: 0 = přímo vpřed, + = vlevo, - = vpravo.

    LiDAR robota je namontovaný vzhůru nohama, takže jeho úhly běží opačným směrem
    a začínají vzadu. Obojí napraví 180 stupňů minus úhel skenu.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # převod do rozsahu -180..180°


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Najdi nejbližší bod ve výseči před robotem.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'sleduji: {closest:.2f} m, úhel {math.degrees(angle):4.0f}°')
            # Jeď tak, aby se mezera zmenšila (příliš blízko: couvej), a zatáčej k cíli.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # nic v dohledu: stůj


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C obsluhujeme sami
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # před ukončením zastav kola
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Jak to funguje

- Robot se dívá jen do výseče 60 stupňů přímo před sebou (`SEE_ANGLE`, 30 stupňů na každou stranu)
  a do vzdálenosti 1 m (`SEE_DISTANCE`). Jede za tím, co je v této výseči nejblíž.
- Rychlost vpřed závisí na mezeře: příliš daleko, jede vpřed; příliš blízko, couvá; na 40 cm
  (`KEEP_DISTANCE`) stojí. `twist.linear.x` je rychlost vpřed.
- Rychlost otáčení natáčí robota k předmětu, stejně jako v programu 1.
- Když ve výseči nic není, robot se zastaví.

### Vyzkoušejte ho na robotovi

1. Oživte robota jako u programu 1 a postavte ho na podlahu na volné místo.
2. Postavte se asi 60 cm před něj a spusťte `python3 /root/code/follow_me.py`.
3. Pomalu couvejte. Robot sleduje vaše nohy. Udělejte krok k němu a robot couvne.
   Takto vypadá výstup, když mám před robotem nohu a pohybuji s ní:

    ```
    sleduji: 0.66 m, úhel   25°
    sleduji: 0.55 m, úhel   -2°
    sleduji: 0.57 m, úhel   30°
    sleduji: 0.37 m, úhel   -4°
    sleduji: 0.29 m, úhel    0°
    ```

    ![Robot sleduje mou nohu.](frames/robot_follows_foot.jpg)

4. Program ukončete klávesami **Ctrl+C**.

!!! warning
    Udržujte okolí volné, začněte pomalu a mějte ruku u **Ctrl+C**. Robot jede za tím, co je před
    ním nejblíž, a to může být spíš noha židle než vy.

## Upravte si to

Každé nastavení je pojmenovaná hodnota na začátku programu. Změňte ji, uložte soubor a spusťte
program znovu:

- **„Otoč se k nejbližšímu předmětu“:** nastavte `MAX_DISTANCE = 0.5` a robot bude reagovat na
  předměty až do 50 cm.
- **„Následuj mě“:** nastavte `KEEP_DISTANCE = 0.6`, aby se robot držel dál, nebo
  `SEE_ANGLE = math.radians(15)` pro užší zorné pole, ve kterém si robot méně často splete cíl
  s nohou židle.
- **Rychlost:** pro jemnější pohyby snižte `TURN_SPEED`, `MAX_SPEED` nebo `MAX_TURN`.

Držte `MAX_SPEED` hluboko pod nejvyšší rychlostí robota, která je asi 0.4 m/s.

## Nechte robota řídit AI asistenta

AI asistent pro programování, který umí spouštět příkazy na vašem PC, například Claude Code, může
robota ovládat přes stejný kontejner: prohlédnout si sken LiDARu, spouštět vaše programy a posílat
povely k jízdě, a to vše na základě požadavků v běžném jazyce. Právě tak byly programy z této
kapitoly otestovány na skutečném robotovi.

1. Nainstalujte si AI asistenta pro programování, který umí spouštět příkazy terminálu na vašem PC.
2. Oživte robota jako v kapitole 3, aby běžel kontejner `makerspet` a robot byl připojený.
3. V první zprávě asistentovi sdělte potřebné informace a svá bezpečnostní pravidla:

    ```
    Software mého robota běží v kontejneru Dockeru s názvem makerspet a robot je připojený.
    Příkazy v něm spouštěj takto: docker exec makerspet bash -lc "<příkaz>"
    Sken LiDARu je na /scan; povely k jízdě jdou na /cmd_vel (geometry_msgs/Twist).
    Úhly skenu jsou zrcadlené: úhel kolem robota je 180 stupňů minus úhel skenu.
    Pravidla: než se pohneš, podívej se; drž rychlost pod 0.15 m/s; každý pohyb omez na 15 sekund
    a vždy skonči odesláním nulového Twist na /cmd_vel.
    Nejdřív mi řekni, co robot vidí do vzdálenosti 50 cm.
    ```

4. Pak požádejte o to, co chcete, například:
    - „Vedle robota teď stojí hrnek. Kde je?“
    - „Zkopíruj face_closest.py do kontejneru a spusť ho na 15 sekund.“
    - „Před robotem mám nohu. Ať ji robot 10 sekund sleduje.“

!!! warning
    AI asistenti dělají chyby. Každý příkaz si před schválením zkontrolujte, nechte robota na
    podlaze a dál od okrajů a mějte ruku u vypínače.
