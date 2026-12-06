# 4. Mapea tu espacio conduciendo el robot

Video (en inglés): [Map your room Step by Step using Arduino/ROS2 self-driving robot](https://youtu.be/7uo4BGxWHCA)
{: .video-link }

En este capítulo conduces el robot por tu casa con el teclado de la PC mientras ROS2 construye un
mapa a partir de los escaneos del LiDAR, y luego guardas el mapa en tu PC. En el siguiente capítulo
el robot usa este mapa para conducirse solo.

Necesitas el robot montado, programado y conectado (capítulos 1–3), además de Docker Desktop,
VcXsrv y PowerShell en tu PC con Windows. Mapear una o dos habitaciones toma unos 15–30 minutos.

![El robot mapea las habitaciones con su LiDAR y luego se conduce solo usando ese mapa.](yt:7uo4BGxWHCA@0:05)

## Prepara tu espacio

Un LiDAR ve una sola franja horizontal delgada a la altura de su láser, así que algunas cosas son
invisibles para él.

!!! update "Desde que se grabó el video"
    - Bloquea, por ejemplo con cartón, los objetos que el LiDAR no puede detectar: negros
      (no reflectantes), transparentes, demasiado bajos para llegar al plano del láser, muy delgados
      o ralos (malla fina), iluminados intensamente con luz del infrarrojo cercano (luz solar,
      focos incandescentes), y espejos u objetos muy reflectantes.
    - El robot no puede pasar sobre alfombras gruesas ni umbrales de más de unos 5 mm (1/5″).
    - Mantén la escena estática mientras mapeas; por ejemplo, no abras ni cierres puertas.
    - Despeja el espacio y deja mucha distancia entre los obstáculos.
    - Bloquea las rampas inclinadas. Una rampa inclina el plano del láser y arruina el mapa.

## Inicia el software de robótica

1. Asegúrate de que Docker Desktop esté en ejecución.

2. Inicia el servidor X, que RViz necesita para abrir su ventana: ejecuta XLaunch, deja **Multiple
   windows**, pon **Display number** en `0`, haz clic en **Next** en las demás pantallas y en
   **Finish**. Su icono aparece en la bandeja del sistema.

    ![En XLaunch, pon el Display number en cero.](yt:7uo4BGxWHCA@0:50#crop=0.05,0,0.9,0.62)

3. Abre Windows PowerShell.
4. Haz clic en la ventana de PowerShell y presiona **Alt+Shift+-** para dividirla horizontalmente.
   Repite hasta tener tres paneles: superior, central e inferior.

5. En la ventana **superior**, inicia el software de robótica:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Respecto al capítulo 3, esto agrega `-v c:\maps:/root/maps`, que comparte `C:\maps` de Windows
    con `/root/maps` (`~/maps`) en el contenedor. Sin esto, `--rm` borraría tu mapa al cerrarse el
    contenedor.

    ![Inicia la imagen de Docker con la carpeta de mapas compartida.](yt:7uo4BGxWHCA@1:23)

6. En las ventanas **central** e **inferior**, abre terminales en el mismo contenedor:

    ```
    docker exec -it makerspet bash
    ```

    Cada una muestra un prompt `root@...:/ros_ws#`.

    ![Abre dos terminales más con docker exec.](yt:7uo4BGxWHCA@1:30)

7. Haz clic en `https://github.com/kaiaai/kaiaai` en el mensaje de inicio y baja hasta
   **Command cheat sheets** › **Operate a physical robot** para copiar y pegar los comandos.

    ![La hoja de referencia para un robot físico.](yt:7uo4BGxWHCA@1:44#crop=0,0,0.42,1)

## Pon en marcha el robot

1. En la ventana **superior**, inicia ROS2 y el agente micro-ROS al que se conecta el robot:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

    ![Inicia ROS2 y micro-ROS en la ventana superior.](yt:7uo4BGxWHCA@1:52)

2. Enciende el robot y colócalo en el piso.

    <div class="pair" markdown="1">
    ![Enciende el interruptor de encendido.](yt:7uo4BGxWHCA@1:58)
    ![Coloca el robot en el piso.](yt:7uo4BGxWHCA@2:02)
    </div>

3. Cuando el robot se conecta, la ventana superior muestra sus mensajes, incluido el modelo del
   LiDAR.

    ![El robot se ha conectado.](yt:7uo4BGxWHCA@2:07#crop=0.59,0,0.41,0.28)

!!! note
    Las líneas ocasionales `message(s) lost` y `RESULT_CRC_ERROR` son normales por WiFi. Para que
    sean raras, dale al robot una señal WiFi fuerte y mantén la red tranquila mientras el robot
    funciona: por ejemplo, no transmitas video en otra PC o teléfono en la misma WiFi.

## Inicia la teleoperación y el mapeo

1. En la ventana **inferior**, inicia la teleoperación por teclado:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

    ![Inicia la teleoperación en la ventana inferior.](yt:7uo4BGxWHCA@2:15)

2. En la ventana **central**, inicia Nav2 con SLAM (localización y mapeo simultáneos) y RViz:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

    ![Inicia el mapeo en la ventana central.](yt:7uo4BGxWHCA@2:27)

3. RViz se abre tras unos segundos y muestra cómo el mapa empieza a formarse.

    ![El mapa empieza a formarse alrededor del robot.](yt:7uo4BGxWHCA@2:38)

!!! note
    La referencia de comandos también incluye `ros2 launch kaiaai_bringup cartographer.launch.py` en
    "Create a map while driving manually". El video usa `navigation.launch.py slam:=True`.

## Recorre y mapea tu espacio

1. Haz clic en la ventana **inferior** para que reciba las teclas que presionas.
2. Conduce el robot:

    | Tecla | Acción |
    |---|---|
    | `w` / `x` | aumentar / reducir la velocidad lineal (hacia adelante) |
    | `a` / `d` | aumentar / reducir la velocidad angular (de giro) |
    | `s` | seguir recto |
    | `CAPS` | paso grande |
    | `Space` | parada forzada |
    | `CTRL-C` | salir |

    Las teclas cambian la velocidad por pasos; el robot sigue moviéndose hasta que la cambies o
    presiones `Space`.

    ![Las teclas de teleoperación.](yt:7uo4BGxWHCA@2:30#crop=0.59,0.52,0.41,0.38)

3. Conduce lo más despacio posible. El video usa 0.05 m/s y 0.2 rad/s, una o dos pulsaciones de
   tecla partiendo del reposo.

    ![Conduce despacio para obtener un mejor mapa.](yt:7uo4BGxWHCA@2:53)

4. Recorre todas las habitaciones, siguiendo las paredes y rodeando los muebles, hasta que el mapa
   no tenga huecos.

    ![El mapa crece a medida que el robot explora (16× de velocidad).](yt:7uo4BGxWHCA@3:10)

!!! update "Desde que se grabó el video"
    **¿El mapa sale torcido o distorsionado?** Avanza y gira despacio; el movimiento rápido tuerce
    mucho el SLAM. Revisa los sensores con `ros2 launch kaiaai_bringup monitor_robot.launch.py` y
    empieza con una habitación sencilla (un solo obstáculo central).

    **¿El mapa se distorsiona o el robot se desplaza fuera de él?** Probablemente la velocidad de
    las ruedas no coincide con la ordenada, casi siempre por un PPR (pulsos por revolución) del
    encoder incorrecto en `config.yaml`. Léelo con `ros2 param get /pet motor.encoder.ppr`. Para
    medirlo, cuenta los ticks del encoder en una vuelta de la rueda y divide entre 4 (el firmware
    multiplica el PPR por 4 por los flancos de cuadratura). Configura el PPR correcto y un Max RPM
    alcanzable, y luego vuelve a subir los datos del sketch.

    **¿El escaneo se desliza de lado al avanzar en línea recta?** Si la rotación se ve bien y la
    odometría está calibrada, el LiDAR está montado girado respecto a su marco en el URDF. Suma el
    desfase de guiñada (yaw) al rpy de la articulación del láser; para un LiDAR montado al revés
    (180°), suma 3.14 rad.

## Guarda tu mapa y apaga todo

1. Haz clic en la ventana **inferior** y presiona **Ctrl+C** para detener la teleoperación.

2. En la misma ventana, guarda el mapa:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

    Esto escribe `map.pgm` (la imagen) y `map.yaml` (resolución y origen) en `C:\maps`. Espera a
    ver `Map saved successfully`.

    ![Guarda el mapa.](yt:7uo4BGxWHCA@4:23.5)

    ![Mapa guardado correctamente.](yt:7uo4BGxWHCA@4:25#crop=0.59,0.52,0.41,0.48)

3. Presiona **Ctrl+C** en las ventanas central y superior y espera a que terminen los procesos.

    ![Termina todas las tareas con Ctrl+C.](yt:7uo4BGxWHCA@4:30)

4. Escribe `exit` en cada terminal y cierra PowerShell.
5. Apaga el robot.

!!! update "Desde que se grabó el video"
    `--rm` descarta los cambios hechos dentro del contenedor (tu mapa está a salvo en `C:\maps`).
    Para conservar otros cambios, como archivos de configuración editados, haz commit del
    contenedor en ejecución desde otra ventana de PowerShell *antes* de salir de él:

    ```
    docker container commit makerspet kaiaai/kaiaai:iron
    ```

    No hagas commit ni publiques una imagen que contenga secretos como tus credenciales de WiFi.

## Mira tu mapa

1. Abre el Explorador de archivos y escribe `C:\maps` en la barra de direcciones.

    ![Ve a C:\maps en el Explorador de archivos.](yt:7uo4BGxWHCA@4:58#crop=0,0.33,1,0.67)

    ![map.pgm y map.yaml.](yt:7uo4BGxWHCA@5:03#crop=0,0.33,1,0.45)

2. Abre `map.pgm` en un visor compatible con PGM: GIMP para Windows
   (https://www.gimp.org/downloads/), como en el video, o el más ligero XnView. El blanco es
   espacio libre, el negro son obstáculos y el gris está sin explorar.

    ![El mapa en GIMP.](yt:7uo4BGxWHCA@5:12)

3. Si el mapa aparece girado, usa **View › Flip & Rotate › Rotate 90° counter-clockwise** (o la
   opción que corresponda) en GIMP.
   Esto gira la vista, no el archivo.

    ![Gira la vista en GIMP.](yt:7uo4BGxWHCA@5:18)

!!! tip
    No edites ni vuelvas a guardar `map.pgm`. El robot lo usa, junto con `map.yaml`, en el
    siguiente capítulo.

Un mapa limpio tiene paredes rectas, contornos cerrados y pocas manchas sueltas. Si el tuyo está
mucho más desordenado, despeja el espacio, conduce más despacio y vuelve a mapear.

![Un mapa limpio.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Siguiente: deja que el robot se conduzca solo usando este mapa.
