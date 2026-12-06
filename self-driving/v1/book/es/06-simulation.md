# 6. Practica en simulación (sin robot)

Video (en inglés): [Simulate Arduino/ROS2 LiDAR robot using ROS2 Gazebo](https://youtu.be/7RVY4gUWgz4)
{: .video-link }

Artículo complementario (en inglés): [Tutorial: Map, Navigate ROS2 Robot in Simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
{: .video-link }

Puedes hacer este capítulo en cualquier momento después de instalar el software del PC, incluso antes
de que llegue tu kit. Un robot Maker's Pet Mini simulado recorre una sala de estar simulada en Gazebo,
un simulador 3D de robots. "Ve" con un LiDAR simulado y ejecuta el mismo software de mapeo (SLAM) y
navegación (Nav2) de ROS2 que el robot real. Vas a:

1. iniciar el contenedor de Docker y la simulación de Gazebo,
2. manejar el robot con el teclado,
3. lanzar SLAM y Nav2 y ver cómo se construye el mapa en RViz,
4. enviar el robot a objetivos en el mapa hasta explorar la habitación,
5. guardar el mapa en tu PC.

Toma unos 15 minutos una vez instalado el software. El video está grabado en Windows; también se
incluyen los comandos de Ubuntu del artículo complementario.

!!! note "Lo que necesitas primero"
    - **PC con Windows:** WSL2, Docker Desktop, el servidor X VcXsrv (XLaunch), Windows PowerShell y
      la imagen de Docker `kaiaai/kaiaai:iron`, instalados como en el capítulo 2.
    - **PC con Ubuntu:** Docker Engine, Terminator y la imagen `kaiaai/kaiaai:iron`, como en el capítulo 8.
    - En ambos casos, omite los pasos de Arduino y del firmware.
    - Opcional: [XnView](https://www.xnview.com/) (o cualquier visor de `.pgm`) para ver el mapa guardado.

## Inicia Docker, el servidor X y PowerShell (Windows)

1. Inicia **Docker Desktop** y espera a que termine "Starting the Docker Engine…".
2. En la pestaña **Images**, comprueba que aparece `kaiaai/kaiaai` con la etiqueta `iron`. Si no,
   descárgala como en el capítulo 2.

![Docker Desktop está en ejecución con la imagen kaiaai/kaiaai:iron.](yt:7RVY4gUWgz4@0:32)

3. Inicia **XLaunch**. Deja **Multiple windows**, pon **Display number** en `0` (no el valor
   predeterminado `-1`) y termina el asistente como en el capítulo 2. Las ventanas de Gazebo y RViz
   aparecen en este servidor X.

![En XLaunch, pon el número de pantalla en 0.](yt:7RVY4gUWgz4@0:42#crop=0,0,0.36,0.45)

<div class="page-break"></div>

4. Inicia **Windows PowerShell**.

!!! tip
    El comando `docker run` de abajo comparte `C:\maps` con el contenedor como `/root/maps`, así que
    los mapas que guardes en Docker quedan en tu PC.

## Lanza el contenedor de Docker

1. En PowerShell, inicia el contenedor (copia el comando del artículo complementario para evitar errores
   de tipeo):

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   El prompt cambia a algo como `root@655461ab2cde:/ros_ws#`. `--name makerspet` te permite abrir
   más terminales en el mismo contenedor más adelante.

![El contenedor está en ejecución; el prompt empieza con root@.](yt:7RVY4gUWgz4@1:36#crop=0.5,0,0.5,0.3)

2. Abre dos terminales más. Yo divido la ventana en paneles (en Windows Terminal, presiona
   **Alt+Shift+-**); también sirven pestañas o ventanas.
3. En cada una nueva, entra al contenedor en ejecución:

    ```
    docker exec -it makerspet bash
    ```

![Un segundo panel abierto en el mismo contenedor con docker exec.](yt:7RVY4gUWgz4@1:58#crop=0.5,0,0.5,0.7)

!!! warning
    Un panel o pestaña nuevo empieza en PowerShell normal (`PS C:\Users\...>`), donde los comandos de
    ROS2 no funcionan. Ejecuta primero `docker exec -it makerspet bash` y comprueba que el prompt
    empieza con `root@`. Yo cometí este error en el video.

![Ups: este comando de ros2 se escribió en PowerShell. Ejecuta docker exec primero.](yt:7RVY4gUWgz4@3:56#crop=0.5,0.25,0.5,0.25)

### En un PC con Ubuntu

Usa en su lugar estos comandos del artículo complementario (divide Terminator en tres terminales):

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

```
sudo docker exec -it makerspet bash
```

Los mapas se guardan en `~/maps`.

## Lanza la simulación de Gazebo

1. En la primera terminal del contenedor, inicia el mundo simulado:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Espera la ventana de Gazebo; la primera vez tarda un rato. La terminal muestra
   `Successfully spawned entity [makerspet_mini]`.

<div class="pair" markdown="1">
![Gazebo está arrancando.](yt:7RVY4gUWgz4@2:08)
![La sala de estar simulada; el robot es el pequeño disco rojo cerca de la parte inferior.](yt:7RVY4gUWgz4@2:24)
</div>

!!! note
    Ignora los errores de ALSA / `Could not open playback device`: en Docker no hay tarjeta de sonido.

!!! tip "Cómo moverte en Gazebo"
    La rueda del mouse hace zoom y arrastrar desplaza la vista. La gran pelota roja es solo un objeto;
    el robot es el pequeño disco rojo con el LiDAR negro encima.

## Maneja el robot a mano

1. En la segunda terminal del contenedor, inicia la teleoperación con teclado:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

2. Muestra sus teclas:

   - `w` / `x`: aumenta / reduce la velocidad lineal (hacia adelante)
   - `a` / `d`: aumenta / reduce la velocidad angular (de giro)
   - `s`: sigue recto (deja de girar)
   - `Space`: parada forzada
   - `CAPS`: pasos grandes
   - `Ctrl-C`: salir

![teleop_keyboard junto a Gazebo; la ayuda de teclas abajo a la derecha.](yt:7RVY4gUWgz4@2:38)

3. Haz clic en la terminal de teleoperación y maneja. Cada pulsación cambia un poco la velocidad. El
   robot mantiene esa velocidad hasta que la cambies; presiona **Space** para detenerlo.

![Manejando el robot; cada pulsación muestra una nueva velocidad.](yt:7RVY4gUWgz4@3:02)

## Lanza SLAM y Nav2

Deja Gazebo y la teleoperación en ejecución.

1. En la tercera terminal del contenedor, ejecuta:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True
    ```

   `use_sim_time:=true` usa el reloj del simulador; `slam:=True` construye un mapa nuevo en lugar de
   cargar uno guardado.

![El comando para lanzar la navegación.](yt:7RVY4gUWgz4@4:18#crop=0.5,0.35,0.5,0.15)

2. Se abre RViz. Con SLAM, Localization muestra `inactive`; es lo esperado. En el mapa, el blanco es
   piso libre, los contornos oscuros son paredes y muebles, y el gris verdoso está sin explorar.

![RViz con los paneles Displays y Navigation 2.](yt:7RVY4gUWgz4@4:32)

!!! tip "Cómo acomodar las ventanas"
    Oculto los paneles laterales de RViz con la pequeña flecha del borde izquierdo del mapa y pongo
    Gazebo a la izquierda, RViz a la derecha y las terminales abajo. Si RViz es demasiado angosto, el
    botón **Nav2 Goal** se esconde detrás de un `»` en la barra de herramientas; ensancha la ventana.

3. Maneja un poco con la teleoperación y mira cómo crece el mapa.

![Manejando con la teleoperación mientras SLAM construye el mapa.](yt:7RVY4gUWgz4@5:34)

4. Antes de dejar que el robot se maneje solo, detén la teleoperación con **Ctrl-C**; si no, la
   teleoperación y Nav2 se pelearán por los comandos de velocidad.

![Teleoperación detenida con Ctrl-C.](yt:7RVY4gUWgz4@5:50#crop=0.5,0.8,0.5,0.2)

## Envía el robot a objetivos

1. Haz clic en **Nav2 Goal** en la barra de herramientas de RViz.

![El botón Nav2 Goal.](yt:7RVY4gUWgz4@5:56#crop=0.43,0,0.57,0.25)

2. Haz clic izquierdo y mantén presionado donde quieres que vaya el robot.
3. Arrastra hacia la dirección en la que debe quedar mirando al llegar. Una flecha verde muestra el
   objetivo.
4. Suelta.

![Haz clic, mantén y arrastra; la flecha verde es el objetivo.](yt:7RVY4gUWgz4@6:12#crop=0.43,0,0.57,0.9)

5. Nav2 planifica una ruta (línea rosa delgada) y el robot la sigue. Al llegar, la terminal de
   navegación muestra `Reached the goal!` / `Goal succeeded`.

![Nav2 planifica una ruta y el robot la sigue.](yt:7RVY4gUWgz4@6:46)

6. Sigue fijando objetivos, de preferencia en el borde del área explorada (blanca), para que el LiDAR
   vea partes nuevas de la habitación.

<div class="pair" markdown="1">
![Un objetivo lejano en una esquina sin explorar.](yt:7RVY4gUWgz4@7:28#crop=0.43,0,0.57,0.9)
![Nav2 planifica la ruta rodeando los muebles.](yt:7RVY4gUWgz4@7:32#crop=0.43,0,0.57,0.9)
</div>

!!! tip "Si el robot se atasca"
    Si el contador **Recoveries** del panel Navigation 2 sube, muestra el panel lateral, haz clic en
    **Cancel** y da un objetivo más cercano.

![Cancelando un objetivo.](yt:7RVY4gUWgz4@7:58#crop=0.43,0,0.57,0.9)

7. Repite hasta que las paredes formen un contorno cerrado sin gris verdoso adentro.

![El mapa terminado.](yt:7RVY4gUWgz4@9:24)

!!! note
    También puedes mapear toda la habitación a mano con `teleop_keyboard`; SLAM funciona de las dos
    maneras.

## Guarda el mapa

1. En una terminal libre del contenedor, ejecuta:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

![El comando para guardar el mapa.](yt:7RVY4gUWgz4@9:46#crop=0.5,0.8,0.5,0.2)

2. Espera a `Map saved successfully`. `map.pgm` (la imagen del mapa) y `map.yaml` (tamaño, resolución,
   origen) van a `/root/maps`, que es `C:\maps` en Windows o `~/maps` en Ubuntu.

![Mapa guardado: /root/maps/map.pgm y map.yaml.](yt:7RVY4gUWgz4@9:50#crop=0.5,0.8,0.5,0.2)

3. Abre `map.pgm` en XnView para verlo.

![El mapa guardado en XnView.](frames/living_room_map_viewed_in_xnview.jpg)

## Cierra todo

1. Cierra RViz. Cuando te pregunte si quieres guardar `navigation.rviz`, haz clic en **Discard**
   (descartar), a menos que hayas querido cambiar la disposición.

![Cerrando RViz: haz clic en Discard.](yt:7RVY4gUWgz4@9:58#crop=0.43,0.3,0.4,0.2)

2. Presiona **Ctrl-C** en las terminales de navegación y de Gazebo y espera a que terminen.
3. Escribe `exit` en cada terminal del contenedor. Al salir de la del `docker run` se detiene el
   contenedor, y `--rm` lo borra. Tu mapa queda a salvo en `C:\maps` (o `~/maps`) en tu PC.

![Saliendo del contenedor con exit.](yt:7RVY4gUWgz4@10:06#crop=0.5,0.55,0.5,0.45)
