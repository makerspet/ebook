# 7. Programa tu robot

En este capítulo escribes y ejecutas dos programas cortos en Python:

- **Mirar hacia el objeto más cercano.** El robot gira en el sitio hacia cualquier cosa que esté a
  menos de 25 cm. Es lo bastante pequeño para probarlo sobre tu escritorio.
- **Sígueme.** El robot sigue al objeto más cercano que tiene delante y se mantiene a 40 cm. Camina
  despacio y seguirá tus pies.

Primero pruebas cada programa en la simulación (capítulo 6) y luego en el robot real. No necesitas
teoría de robótica: copias el código, lo ejecutas y miras al robot. Después de cada programa hay una
breve explicación.

## Cómo habla un programa con el robot

El software del robot está construido sobre ROS 2, donde los programas intercambian mensajes en
*tópicos* con nombre. Tus programas usan solo dos:

- `/scan`: las lecturas de distancia del LiDAR, una vuelta completa unas cinco veces por segundo.
- `/cmd_vel`: comandos de movimiento, una velocidad hacia adelante y una velocidad de giro. La app de
  teleoperación con teclado del capítulo 3 también envía aquí sus comandos.

Cada programa lee `/scan`, decide cómo moverse y envía un comando a `/cmd_vel`. El mismo programa
funciona en la simulación y en el robot real.

## Prepara una carpeta para tu código

El software del robot se ejecuta en un contenedor de Docker, y todo lo que guardes dentro se pierde
cuando el contenedor termina. Mejor guarda tus programas en tu PC y comparte la carpeta con el
contenedor.

1. Crea la carpeta `C:\robot_code`.
2. Inicia el contenedor para la simulación como en el capítulo 6, con una opción `-v` más para la
   carpeta del código:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Dentro del contenedor, `C:\robot_code` aparece como `/root/code`.

<div class="page-break"></div>

3. Descarga ahí los dos programas:

    ```
    cd /root/code
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/es/face_closest.py
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/es/follow_me.py
    ```

    También puedes escribirlos a partir de este capítulo: guarda cada uno en `C:\robot_code` con
    cualquier editor de texto, por ejemplo el Bloc de notas (Notepad), eligiendo **All files** como
    tipo de archivo.

!!! note "PC con Ubuntu"
    Usa el comando `docker run` de Ubuntu del capítulo 8 añadiendo `-v ~/robot_code:/root/code`, y
    guarda tus programas en `~/robot_code`.

## Programa 1: mirar hacia el objeto más cercano

### Pruébalo en la simulación

1. En la primera terminal del contenedor, inicia el mundo simulado:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. En una segunda terminal del contenedor, coloca la pelota roja 30 cm a la derecha del robot:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -2.0 -y -0.8
    ```

    El robot empieza en `x = -2.0`, `y = -0.5`, mirando a lo largo de `x`. Coloca siempre los
    objetos de modo que no se superpongan con el robot; una pelota que aparece encima de él lo
    lanza lejos.

3. Ejecuta el programa:

    ```
    cd /root/code
    python3 face_closest.py
    ```

4. Mira cómo el robot gira a la derecha hasta quedar de frente a la pelota. La terminal muestra lo
   que ve el robot, donde `0` significa justo de frente:

    ```
    más cercano: 0.17 m a   -1 grados
    ```

5. En la ventana de Gazebo, presiona **T** (modo de traslación), arrastra la pelota a otro lugar
   cerca del robot y mira cómo vuelve a girar. Todo lo que esté a más de 25 cm se ignora.
6. Presiona **Ctrl+C** para detener el programa. Detiene las ruedas antes de salir.

### El programa

```python
"""Gira en el sitio para quedar de frente al objeto más cercano a menos de 25 cm.

Ejecútalo dentro del contenedor del software del robot:  python3 face_closest.py
Detenlo con Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # metros: ignora todo lo que esté más lejos
TURN_SPEED = 1.0     # radianes por segundo, como máximo
ON_TARGET = math.radians(5)  # suficientemente cerca: deja de girar


def robot_angle(scan, i):
    """Ángulo del punto i del escaneo visto desde el robot: 0 = de frente, + = izquierda, - = derecha.

    El LiDAR del robot está montado boca abajo, así que sus ángulos van en sentido contrario
    y empiezan desde atrás. 180 grados menos el ángulo del escaneo corrige ambas cosas.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # ajusta al rango -180..180 grados


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Busca el punto válido más cercano dentro de MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'más cercano: {closest:.2f} m a {math.degrees(angle):4.0f} grados')
            if abs(angle) > ON_TARGET:
                # Gira hacia él: a la izquierda con ángulos positivos, a la derecha con negativos.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # un Twist vacío significa "detente"


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # manejamos Ctrl+C nosotros mismos
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # detiene las ruedas antes de salir
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Cómo funciona

- `on_scan` se ejecuta cada vez que llega un nuevo escaneo del LiDAR a `/scan`.
- El bucle recorre todas las lecturas de distancia y se queda con la más cercana por debajo de 25 cm.
- `robot_angle` convierte la posición de la lectura en el escaneo en un ángulo alrededor del robot:
  `0` justo de frente, positivo a la izquierda, negativo a la derecha.
- Si el objeto está desviado más de 5 grados, el robot gira hacia él. La velocidad de giro crece con
  el ángulo, así que va más lento a medida que se alinea. `twist.angular.z` es la velocidad de giro.
- Publicar un `Twist` vacío en `/cmd_vel` detiene el robot.

### Pruébalo en el robot

1. Pon en marcha el robot como en el capítulo 3, iniciando el contenedor con la carpeta del código
   añadida:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Luego ejecuta `ros2 launch kaiaai_bringup physical.launch.py` y enciende el robot.

2. Pon el robot sobre tu escritorio, lejos de paredes y otros objetos.
3. En una segunda terminal del contenedor, ejecuta `python3 /root/code/face_closest.py`.
4. Sostén la mano o un objeto pequeño, como una taza, a unos 15–20 cm del robot y muévelo. El robot
   gira para quedar de frente a él. Con una taza colocada delante y a la izquierda del robot, la
   salida se ve así:

    ```
    más cercano: 0.14 m a   52 grados
    más cercano: 0.14 m a   52 grados
    ...
    más cercano: 0.14 m a   -2 grados
    ```

    La taza empieza 52 grados a la izquierda; cuando el robot queda de frente a ella, el ángulo baja
    a cerca de 0 y el robot se detiene.

    ![El robot giró hasta quedar de frente a la taza. La laptop muestra el escaneo del LiDAR en vivo en RViz.](frames/robot_faces_cup.jpg)



!!! tip "¿Hacia dónde está el frente?"
    Antes de confiar en los movimientos del robot, revisa lo que imprime: con un objeto delante del
    robot debería marcar cerca de `0 grados`; a su izquierda, cerca de `90`; a su derecha, cerca de
    `-90`.

## Programa 2: sígueme

### Pruébalo en la simulación

1. Inicia una simulación nueva (`Ctrl+C` y vuelve a lanzar `world.launch.py`) para que el robot
   regrese a su punto de partida, mirando a lo largo de `x`.
2. Coloca la pelota 70 cm delante del robot:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -1.3 -y -0.5
    ```

3. Ejecuta el programa:

    ```
    python3 /root/code/follow_me.py
    ```

4. El robot avanza hacia la pelota y se detiene a unos 40 cm de ella:

    ```
    siguiendo: 0.40 m a    3 grados
    ```

5. En Gazebo, arrastra la pelota (**T**) un poco más lejos o hacia un lado. El robot la sigue.
   Arrástrala más cerca y el robot retrocede.
6. Presiona **Ctrl+C** para detenerlo.

### El programa

```python
"""Sigue al objeto más cercano frente al robot, manteniéndose a 40 cm.

Ejecútalo dentro del contenedor del software del robot:  python3 follow_me.py
Detenlo con Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # metros: a qué distancia quedarse detrás
SEE_DISTANCE = 1.00    # metros: ignora todo lo que esté más lejos
SEE_ANGLE = math.radians(30)  # mira 30 grados a cada lado del frente
MAX_SPEED = 0.15       # metros por segundo
MAX_TURN = 1.0         # radianes por segundo


def robot_angle(scan, i):
    """Ángulo del punto i del escaneo visto desde el robot: 0 = de frente, + = izquierda, - = derecha.

    El LiDAR del robot está montado boca abajo, así que sus ángulos van en sentido contrario
    y empiezan desde atrás. 180 grados menos el ángulo del escaneo corrige ambas cosas.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # ajusta al rango -180..180 grados


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Busca el punto más cercano en el cono frente al robot.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'siguiendo: {closest:.2f} m a {math.degrees(angle):4.0f} grados')
            # Avanza para cerrar la distancia (retrocede si está demasiado cerca) y gira hacia el objetivo.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # nada a la vista: detente


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # manejamos Ctrl+C nosotros mismos
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # detiene las ruedas antes de salir
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Cómo funciona

- El robot solo mira un cono de 60 grados justo al frente (`SEE_ANGLE`, 30 grados a cada lado) y
  hasta 1 m de distancia (`SEE_DISTANCE`). Lo más cercano dentro de ese cono es lo que sigue.
- La velocidad hacia adelante depende de la distancia: si está demasiado lejos, avanza; si está
  demasiado cerca, retrocede; a 40 cm (`KEEP_DISTANCE`), se queda quieto. `twist.linear.x` es la
  velocidad hacia adelante.
- La velocidad de giro lo orienta hacia el objeto, como en el programa 1.
- Si no hay nada en el cono, el robot se detiene.

### Pruébalo en el robot

1. Pon en marcha el robot como en el programa 1 y colócalo en el piso, en un espacio despejado.
2. Párate a unos 60 cm delante de él y ejecuta `python3 /root/code/follow_me.py`.
3. Retrocede despacio. El robot sigue tus pies. Da un paso hacia él y retrocede.
   Esta es la salida con mi pie delante del robot, moviéndolo de un lado a otro:

    ```
    siguiendo: 0.66 m a   25 grados
    siguiendo: 0.55 m a   -2 grados
    siguiendo: 0.57 m a   30 grados
    siguiendo: 0.37 m a   -4 grados
    siguiendo: 0.29 m a    0 grados
    ```

    ![El robot siguiendo mi pie.](frames/robot_follows_foot.jpg)

4. Presiona **Ctrl+C** para detenerlo.

!!! warning
    Mantén el área despejada, empieza despacio y ten una mano cerca de **Ctrl+C**. El robot sigue lo
    que esté más cerca delante de él, que puede ser la pata de una silla en lugar de ti.

## Hazlo tuyo

Cada ajuste es un valor con nombre al principio de cada programa. Cambia uno, guarda el archivo y
vuelve a ejecutar el programa:

- **Mirar hacia el objeto más cercano:** pon `MAX_DISTANCE = 0.5` para reaccionar a objetos hasta a
  50 cm.
- **Sígueme:** pon `KEEP_DISTANCE = 0.6` para quedarte más atrás, o `SEE_ANGLE = math.radians(15)`
  para una vista más estrecha con menos probabilidad de tomar la pata de una silla.
- **Velocidad:** baja `TURN_SPEED`, `MAX_SPEED` o `MAX_TURN` para movimientos más suaves.

Mantén `MAX_SPEED` muy por debajo de la velocidad máxima del robot, de unos 0.4 m/s.

## Deja que un asistente de IA maneje tu robot

Un asistente de programación con IA que pueda ejecutar comandos en tu PC, como Claude Code, puede
controlar el robot a través del mismo contenedor: mirar el escaneo del LiDAR, ejecutar tus programas
y enviar comandos de movimiento, todo a partir de peticiones en lenguaje cotidiano. Así se probaron
los programas de este capítulo en un robot real.

1. Instala un asistente de programación con IA que pueda ejecutar comandos de terminal en tu PC.
2. Pon en marcha el robot como en el capítulo 3, para que el contenedor `makerspet` esté en ejecución
   y el robot esté conectado.
3. En tu primer mensaje, dale al asistente los datos que necesita y tus reglas de seguridad:

    ```
    El software de mi robot se ejecuta en un contenedor de Docker llamado makerspet, y el robot está conectado.
    Ejecuta comandos en él con: docker exec makerspet bash -lc "<comando>"
    El escaneo del LiDAR está en /scan; los comandos de movimiento van a /cmd_vel (geometry_msgs/Twist).
    Los ángulos del escaneo están invertidos: el ángulo alrededor del robot es 180 grados menos el ángulo del escaneo.
    Reglas: mira antes de mover el robot, mantén la velocidad por debajo de 0.15 m/s, limita cada movimiento a 15 segundos
    y termina siempre publicando un Twist en cero en /cmd_vel.
    Primero, dime qué ve el robot a menos de 50 cm.
    ```

4. Luego pide lo que quieras, por ejemplo:
    - "Puse una taza junto al robot. ¿Dónde está?"
    - "Copia face_closest.py al contenedor y ejecútalo durante 15 segundos."
    - "Puse mi pie delante del robot. Haz que siga mi pie durante 10 segundos."

!!! warning
    Los asistentes de IA cometen errores. Revisa cada comando antes de aprobarlo, mantén el robot en
    el piso y lejos de bordes, y ten una mano cerca del interruptor de encendido.
