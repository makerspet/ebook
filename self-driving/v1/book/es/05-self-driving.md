# 5. Deja que el robot explore y se conduzca solo

Video (en inglés): [Arduino/ROS2 robot self-drives - operation instructions](https://youtu.be/81-9q7QfkHs)
{: .video-link }

Ahora tu robot se conduce solo. Primero explora tu espacio y construye un mapa. Luego guardas el
mapa y haces clic en cualquier punto en RViz; el robot planifica una ruta, va hasta allí y esquiva
los obstáculos.

Tu robot debe estar montado, puesto en marcha y conectado a la WiFi y a tu PC. El capítulo 4 ayuda:
usa la misma imagen de Docker, las mismas terminales y RViz. Calcula unos 30 minutos, casi todos
viendo explorar al robot.

![El robot se conduce solo bajo una silla; RViz muestra el mapa y la ruta planificada.](yt:RCPUQmvS37Q@0:14)

## Prepara tu espacio

El LiDAR ve obstáculos solo en un plano horizontal, a la altura del sensor; todo lo que está más
abajo es invisible. El robot además se atasca en alfombras gruesas y umbrales altos.

1. Quita los objetos bajos o bloquéalos con cartón para que el LiDAR pueda verlos.
2. Quita o bloquea las alfombras gruesas y los umbrales altos.

![Bloquea los obstáculos bajos con cartón o quítalos.](yt:81-9q7QfkHs@0:44)

![Quita las alfombras gruesas.](yt:81-9q7QfkHs@0:46)

!!! update "Desde que se grabó el video"
    Prepara también lo siguiente:

    - Bloquea (por ejemplo, con cartón) los objetos que el LiDAR no puede detectar: negros (no
      reflectantes), transparentes, demasiado bajos para el plano del láser, demasiado pequeños
      (como una malla fina y rala), espejos y objetos muy reflectantes, y objetos bajo luz intensa
      del infrarrojo cercano (luz solar, focos incandescentes).
    - El robot no puede pasar sobre alfombras gruesas ni umbrales de más de unos 5 mm (1/5″).
    - Mantén la escena estática mientras mapeas; por ejemplo, no abras ni cierres puertas.
    - Despeja el espacio y deja mucha distancia entre los obstáculos.
    - Bloquea las rampas inclinadas: inclinan el plano del láser del LiDAR y arruinan el mapa.

## Inicia el software de robótica

Usarás tres ventanas de comandos: una para el contenedor de Docker y el enlace con el robot, otra
para el mapeo y la navegación, y otra para la exploración y para guardar el mapa.

1. Abre Windows PowerShell, haz clic en su ventana y presiona **Alt+Shift+-** para dividirla
   horizontalmente. Repite hasta tener tres paneles: superior, central e inferior.

2. En la ventana superior, inicia la imagen de Docker:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   `-v c:\maps:/root/maps` comparte `c:\maps` de tu PC con el contenedor, así tu mapa guardado
   sobrevive cuando el contenedor se detiene.

![Inicia la imagen de Docker en la ventana superior.](yt:81-9q7QfkHs@1:16)

!!! tip
    Inicia primero el servidor X: abre **XLaunch** desde tu escritorio con el número de pantalla `0`
    (capítulo 2). Sin él, RViz no puede abrir su ventana.

!!! update "Desde que se grabó el video"
    También hay una imagen de ROS 2 Jazzy, `kaiaai/kaiaai:jazzy`, junto a `kaiaai/kaiaai:iron`.
    Para usarla, cambia la etiqueta al final del comando.

3. Haz Ctrl+clic en el enlace de ayuda `https://github.com/kaiaai/kaiaai` que muestra el contenedor.
   Todos los comandos de este capítulo están allí, en **Command cheat sheets**, listos para copiar
   y pegar.

![Haz Ctrl+clic en el enlace de ayuda para abrir la referencia de comandos.](yt:81-9q7QfkHs@1:24)

4. En cada una de las otras dos ventanas, abre una terminal Bash dentro del contenedor:

    ```
    docker exec -it makerspet bash
    ```

![Abre una terminal Bash en las ventanas central e inferior.](yt:81-9q7QfkHs@1:30)

## Conéctate a tu robot

1. En la ventana superior, inicia la comunicación con tu robot:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

![Inicia la comunicación con el robot en la ventana superior.](yt:81-9q7QfkHs@1:48)

2. Enciende tu robot y colócalo en el piso. Cuando se conecta a la WiFi y a tu PC, la ventana
   superior muestra sus mensajes.

![El robot está conectado: la ventana superior muestra sus mensajes.](yt:81-9q7QfkHs@2:02)

## Deja que el robot explore y cree un mapa

1. En la ventana central, inicia el mapeo, la navegación y la visualización. `slam:=True` construye
   un mapa nuevo mientras navega (SLAM: localización y mapeo simultáneos):

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

![Inicia el mapeo y la navegación en la ventana central.](yt:81-9q7QfkHs@2:14)

2. RViz se abre con el inicio del mapa y el panel **Navigation 2** a la izquierda.

![RViz con el inicio del mapa y el panel Navigation 2.](yt:81-9q7QfkHs@2:24#crop=0.18,0,0.82,1)

3. En la ventana inferior, inicia la exploración:

    ```
    ros2 launch explore_lite explore.launch.py
    ```

![Inicia la exploración en la ventana inferior.](yt:81-9q7QfkHs@2:34)

4. Mira cómo explora tu robot. El software lo sigue enviando a las *fronteras*, los bordes entre
   las zonas mapeadas y las desconocidas, hasta que no queda nada por explorar.

![El mapa crece a medida que el robot explora.](yt:81-9q7QfkHs@2:52)

5. Cuando no quedan fronteras, el robot vuelve a su punto de partida y la ventana inferior muestra
   `All frontiers traversed/tried out, stopping.`

![Exploración terminada: el mapa está completo.](yt:81-9q7QfkHs@2:56)

## Guarda el mapa

1. Presiona Ctrl-C en la ventana inferior para detener la exploración.

2. En la misma ventana, guarda el mapa:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

3. Busca `Map saved successfully`. El mapa son dos archivos, `/root/maps/map.pgm` (la imagen) y
   `/root/maps/map.yaml` (su configuración), que también están en `c:\maps` en tu PC.

![El guardado del mapa se completó con éxito.](yt:81-9q7QfkHs@3:24#crop=0.615,0.52,0.385,0.48)

## Envía el robot a un destino

La navegación sigue en ejecución con tu nuevo mapa, así que puedes enviar el robot a distintos
lugares de inmediato.

1. Haz clic en **Nav2 Goal** en la barra de herramientas de RViz.

![Haz clic en Nav2 Goal.](yt:81-9q7QfkHs@3:24)

2. Haz clic y mantén presionado en el mapa donde quieres que vaya el robot.
3. Arrastra para fijar la dirección hacia la que debe quedar mirando al llegar (la flecha verde).
4. Suelta y mira cómo tu robot se conduce solo.

<div class="pair" markdown="1">
![Haz clic y mantén presionado en el destino.](yt:81-9q7QfkHs@3:26)
![Arrastra para fijar la orientación y luego suelta.](yt:81-9q7QfkHs@3:28)
</div>

![El robot sigue la ruta planificada (la línea delgada) hasta el objetivo.](yt:81-9q7QfkHs@3:30)

5. Prueba algunos destinos más.

## Conducción autónoma con el mapa guardado

La próxima vez, sáltate la exploración y carga el mapa guardado.

1. Presiona Ctrl-C en la ventana central para detener el mapeo y la navegación.

2. En la ventana central, inicia la navegación con tu mapa guardado:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml
    ```

![Inicia la navegación con el mapa guardado.](yt:81-9q7QfkHs@4:06)

3. RViz muestra el mapa guardado. El robot todavía no sabe dónde está, así que el panel
   **Navigation 2** muestra `unknown`.

4. Haz clic en **2D Pose Estimate** en la barra de herramientas.

![Haz clic en 2D Pose Estimate.](yt:81-9q7QfkHs@4:20)

5. Haz clic y mantén presionado en la ubicación *actual* del robot en el mapa, arrastra en la
   dirección hacia la que mira y suelta.

![Haz clic en la ubicación del robot y arrastra para que coincida con su orientación.](yt:81-9q7QfkHs@4:28)

6. Aparece una nube de flechas verdes: las estimaciones del robot sobre su posición. Se va
   concentrando a medida que el robot avanza y compara las lecturas del LiDAR con el mapa. El robot
   está listo.

![La nube verde de partículas muestra la posición estimada.](yt:81-9q7QfkHs@4:32)

7. Fija un destino con **Nav2 Goal**, como antes.

8. El panel **Navigation 2** muestra si la navegación y la localización están `active`, el tiempo
   estimado de llegada, la distancia restante, el tiempo transcurrido y el número de recuperaciones.

![El panel Navigation 2 muestra el estado de la navegación.](yt:81-9q7QfkHs@4:50#crop=0,0.08,0.3,0.5)

<div class="page-break"></div>

## Apaga todo

1. Presiona Ctrl-C en cada ventana.

2. Escribe `exit` en la ventana superior para detener el contenedor de Docker. Se inició con
   `--rm`, así que se elimina; tu mapa está a salvo en `c:\maps`.

3. Cierra PowerShell.

## Si la navegación falla: errores "Goal Failed"

**Goal Failed** significa que el robot no encontró una ruta segura hasta tu objetivo. Normalmente
los obstáculos están demasiado juntos. El robot necesita mucho espacio a su alrededor: si la ruta
pasa demasiado cerca de un obstáculo, aunque no lo toque, el robot se niega a avanzar.

Para solucionarlo:

- Haz un mapa limpio. Si está torcido o desordenado, vuelve a mapear conduciendo despacio.
- Quita obstáculos.
- Deja mucho espacio entre los que queden.

![Un mapa bonito y limpio.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

!!! warning
    La navegación también falla si tu PC es demasiado lenta. Fíjate en errores como
    `Transform data too old when converting from odom to map`: procesar la odometría tardó
    demasiado. Cierra otros programas pesados o usa una PC más rápida.

## Ajuste de la navegación

Para ajustar el mapeo y la navegación, edita `navigation.yaml`. Dentro del contenedor está aquí:

```
/ros_ws/src/makerspet_mini/config/navigation.yaml
```

Ajustarla requiere experimentar; busca "ROS2 Nav2 tuning" para encontrar tutoriales. Los parámetros
que más probablemente cambiarás:

- **Velocidad.** La velocidad autónoma la fija el controlador de Nav2, no la teleoperación. En
  `controller_server`, dentro de `FollowPath`:
  - `max_vel_x`: velocidad máxima hacia adelante en m/s (0.22 por defecto). Súbela poco a poco,
    por ejemplo a 0.30, y pon `max_speed_xy` en el mismo valor.
  - `max_vel_theta`: velocidad máxima de giro en rad/s (1.0 por defecto).
  - `acc_lim_x` y `acc_lim_theta`: opcionalmente, para alcanzar antes la velocidad objetivo.
- **Radio de inflado (inflation radius).** Qué tan lejos se mantiene el robot de los obstáculos.
  Un valor mayor es más seguro, pero provoca más errores "Goal Failed" en espacios estrechos.

!!! warning
    Mantén `max_vel_x` holgadamente por debajo de 0.4 m/s, el límite mecánico de la transmisión
    (motor de 200 RPM, reducido al 90%). Una velocidad mayor también le da al planificador menos
    tiempo para reaccionar, así que sube los valores en pasos pequeños y prueba cada cambio.

Reinicia la navegación (Ctrl-C y vuelve a lanzarla) para aplicar los cambios. El contenedor con
`--rm` pierde tus ediciones al detenerse; para conservarlas, haz commit del contenedor a tu imagen
desde una ventana de comandos de Windows antes de salir:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

!!! tip
    ¿Encontraste valores mejores que los predeterminados de `navigation.yaml`? Compártelos en el
    foro de soporte de Maker's Pet.

!!! note "Usar más de un robot"
    Inicia un contenedor de Docker por robot, cada uno con un `--name` y un puerto UDP del host
    únicos, y apunta la configuración WiFi de cada robot a su puerto. Por ejemplo (las demás
    opciones como arriba):

    ```
    docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
    docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
    ```

    Luego abre una terminal con `docker exec -it makerspet1 bash` o `docker exec -it makerspet2 bash`.
