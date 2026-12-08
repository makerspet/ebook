# 8. Usa una PC con Ubuntu

Video (en inglés): [Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

Este capítulo repite los capítulos 2 y 3 en una PC con **Ubuntu 22.04**. Las diferencias: das a tu
usuario acceso a los puertos serie, instalas dos piezas de Python que necesita el cargador del ESP32,
usas Docker Engine en lugar de Docker Desktop y compartes tu pantalla X11 con el contenedor en lugar
de ejecutar un servidor X. Los pasos iguales a los de Windows se resumen y remiten al capítulo 3.

Calcula alrededor de una hora, más el tiempo de descarga de la imagen de Docker. Necesitas el robot
ensamblado, un cable USB para el ESP32 y una red WiFi de 2.4 GHz.

![Instalación del software y puesta en marcha en Ubuntu 22.04.](yt:fHPyjVdTNg4@0:21)

## Instala Arduino IDE 1.8.19

1. En arduino.cc, haz clic en **Software**, desplázate hasta **Legacy IDE (1.8.X)** y descarga
   **Arduino IDE 1.8.19** para **Linux 64 bits**. (**Just download** omite la donación).

   ![Descarga el Legacy IDE 1.8.19 para Linux de 64 bits.](yt:fHPyjVdTNg4@0:38)

2. Abre una terminal: haz clic en la cuadrícula **Apps**, escribe `terminal`, haz clic derecho en el
   ícono de Terminal y elige **Add to Favorites**.
3. Descomprime el archivo (pulsa **Tab** para completar los nombres de archivo):

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![Descompresión del archivo de Arduino.](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. Ejecuta el script de instalación. Pide tu contraseña porque instala para todo el sistema:

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![El script de instalación termina con "done!".](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. En **Apps**, agrega **Arduino IDE** a Favoritos y ábrelo.

## Agrega las herramientas del ESP32

Igual que en el capítulo 3.

1. En **File → Preferences**, pega esto en **Additional Boards Manager URLs**:

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![Agrega la URL de las placas de Espressif.](yt:fHPyjVdTNg4@1:58)

2. En **Tools → Board → Boards Manager** (gestor de placas), pon **Type** en **Contributed**, busca
   **esp32 by Espressif Systems**, selecciona **2.0.17** y haz clic en **Install**.

   ![Instala esp32 versión 2.0.17.](yt:fHPyjVdTNg4@2:12)

3. Selecciona **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Elige ESP32 Dev Module.](yt:fHPyjVdTNg4@2:25)

!!! update "Desde que se grabó el video"
    Quédate con el paquete de placas ESP32 **2.0.17**. En 2.0.15 HardwareSerial está roto: el firmware
    compila, pero el LiDAR no devuelve datos. La 3.x eliminó `ledcAttachPin`/`ledcSetup`, que el
    firmware necesita.

## Date acceso a los puertos serie e instala pyserial

En Ubuntu, solo los miembros del grupo `dialout` pueden abrir puertos serie, y el cargador del ESP32
(`esptool.py`) necesita dos arreglos de Python.

1. Agrega tu usuario a `dialout` (en el video, `YOUR_USERNAME` es `ilia`):

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. **Reinicia tu PC** para que se aplique la pertenencia al grupo.

3. Instala pip y la biblioteca serie de Python:

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![pyserial instalado.](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   Ignora la advertencia de que `pyserial-miniterm` y `pyserial-ports` no están en tu PATH; el
   Arduino IDE no los usa.

!!! tip "La subida falla con \"No module named 'serial'\""
    Sin pyserial, la subida termina con `ModuleNotFoundError: No module named 'serial'` y
    `Error compiling for board ESP32 Dev Module.` Ejecuta los dos comandos de arriba y vuelve a subir.

## Descarga el firmware y cópialo al sketchbook

1. En [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware), haz clic en **Releases**,
   despliega **Assets** bajo la versión más reciente y descarga **Source code (tar.gz)**.

   ![Descarga la versión más reciente del firmware.](yt:fHPyjVdTNg4@3:21)

2. Descomprímelo y copia su contenido a tu sketchbook, `~/Arduino`. El video usa la versión 0.8.4;
   usa el número de versión de tu archivo:

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   `ls` debería mostrar `kaiaai-esp32` (el sketch), `libraries`, `LICENSE`, `README.md` y `tools`.
   `tools` contiene el plugin **ESP32FS** para **ESP32 Sketch Data Upload**, así que, a diferencia de
   Windows, no instalas un plugin SPIFFS aparte.

3. Las herramientas de subida del ESP32 llaman a `python`, pero Ubuntu 22.04 solo tiene `python3`.
   Enlázalos:

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![Firmware copiado y enlace de python creado.](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    `ln: failed to create symbolic link '/usr/bin/python': File exists` significa que el enlace ya
    existe (por ejemplo, de `python-is-python3`); omite este paso.

## Sube el firmware

1. Reinicia el Arduino IDE para que cargue las nuevas bibliotecas y ESP32FS.
2. Abre `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino` (**File → Open**).
3. **Antes** de conectar el robot, anota los puertos de **Tools → Port**. En mi PC solo está
   `/dev/ttyS0`, un puerto serie integrado.

   ![Antes de conectar, solo aparece /dev/ttyS0.](yt:fHPyjVdTNg4@4:23)

4. Conecta el ESP32 con el interruptor de encendido del robot en **OFF**.
5. En **Tools → Port**, selecciona el puerto nuevo, normalmente `/dev/ttyUSB0`.

   ![Selecciona /dev/ttyUSB0.](yt:fHPyjVdTNg4@4:39)

    !!! tip
        O ejecuta `ls /dev/ttyUSB*` antes y después de conectarlo; la entrada nueva es tu robot.

6. Haz clic en **Upload**. Cuando la salida muestre `Connecting....`, mantén pulsado **BOOT** de 3 a
   5 segundos.

   ![Mantén pulsado BOOT de 3 a 5 segundos mientras el IDE se conecta.](yt:fHPyjVdTNg4@4:50)

## Sube los datos de configuración

La carpeta `data` del sketch contiene archivos YAML que describen los pines del ESP32 de la placa y
las propiedades del robot (diámetro de la base y de las ruedas, separación entre ruedas, tipo de
motor, pulsos del encoder y más).

1. Pulsa **Ctrl+K** (**Sketch → Show Sketch Folder**) y abre la carpeta `data`.
2. Conserva el archivo YAML de tu placa y tu robot y borra los demás archivos `config*.yaml`. Para el
   BLD-120MM-PACK (cuerpo Mini, placa BDC-30P), conserva `config_mini_bdc_30p.yaml`.

   ![Conserva config_mini_bdc_30p.yaml.](yt:fHPyjVdTNg4@5:12)

3. Cámbiale el nombre a `config.yaml`.

   ![Cámbiale el nombre a config.yaml.](yt:fHPyjVdTNg4@5:22)

4. Desconecta el ESP32 y vuelve a conectarlo.
5. Elige **Tools → ESP32 Sketch Data Upload** y mantén pulsado **BOOT** de 3 a 5 segundos mientras
   se conecta.

   ![Tools → ESP32 Sketch Data Upload.](yt:fHPyjVdTNg4@5:41)

6. Cuando termine, desconecta y vuelve a conectar el ESP32.

!!! update "La subida SPIFFS falla en Ubuntu"
    El plugin SPIFFS de Ubuntu a veces genera la imagen (`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`)
    y luego imprime `SPIFFS Upload failed!` sin intentar la subida. Si te pasa, sube los datos una vez
    desde una PC con Windows (capítulo 3) y luego sigue usando Ubuntu.

## Configura el WiFi del robot

1. Abre **Tools → Serial Monitor** (monitor serie) a **115200** baudios. Deberías ver la versión del
   firmware, `SPIFFS mounted successfully`, `/config.yaml found; loaded OK` y
   `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`.
2. Copia la dirección IP de tu PC (fíjate en la `I` mayúscula):

    ```bash
    hostname -I
    ```

   ![Configuración WiFi lista (arriba); la dirección IP de la PC (abajo).](yt:fHPyjVdTNg4@6:21)

    !!! note
        Si muestra varias direcciones (una puede ser de Docker), usa la de tu red doméstica, como
        `192.168.1.x`.

3. Conecta tu PC a la red WiFi **KAIA.AI**.
4. Abre `http://192.168.4.1` en el navegador, escribe el **SSID 2.4GHz** y la **WiFi Password** de tu
   red de 2.4 GHz, pega la IP de tu PC en **Local PC IPv4** y haz clic en **Connect**.

   ![La página Kaia.ai Robot Configurator.](yt:fHPyjVdTNg4@6:51)

5. Vuelve a conectar tu PC a tu WiFi local.
6. En el Serial Monitor, el robot imprime `Connecting to WiFi ...`; si se queda atascado, pulsa
   **EN** (reinicio). Una vez conectado, carga `/network.yaml`, imprime el modelo de la placa y del
   LiDAR, y repite `Connecting to Micro-ROS agent 192.168.1.139 ...` con la IP de tu PC. Es lo
   esperado: ROS2 aún no se está ejecutando.

   ![El robot se une a tu red WiFi.](yt:fHPyjVdTNg4@7:28)

## Instala Docker Engine

1. Abre la página de Docker [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/).
2. En **Install using the apt repository**, copia el paso 1 (*Set up Docker's apt repository*) y
   ejecútalo en tu terminal. Cópialo de la página de Docker, porque lo actualizan.

   ![Copia el paso 1 de la página de Docker.](yt:fHPyjVdTNg4@7:51)

3. Ejecuta el paso 2 (*Install the Docker packages*). Cuando se grabó el video era:

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![Instalación de los paquetes de Docker.](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. Pruébalo; deberías ver **Hello from Docker!**:

    ```bash
    sudo docker run hello-world
    ```

   ![Docker instalado.](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    Aquí todos los comandos `docker` empiezan con `sudo`. Para no tener que usarlo, consulta los
    [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/) de Docker.

## Descarga la imagen del software del robot

1. Deja abierto [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) en **Launch ROS2/Kaia.ai
   (Docker only)**; sus líneas `# Ubuntu` son los comandos de abajo.
2. Descarga la imagen (varios gigabytes):

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![Descarga de kaiaai/kaiaai:iron.](yt:fHPyjVdTNg4@8:54)

## Instala Terminator

**Terminator** divide una ventana en las tres o cuatro terminales que vas a necesitar.

1. Instálalo:

    ```bash
    sudo apt install terminator
    ```

   ![Instalación de Terminator.](yt:fHPyjVdTNg4@9:13)

2. Agrega **Terminator** a Favoritos y ábrelo.
3. Pulsa **Ctrl+Shift+O** (o haz clic derecho, **Split Horizontally**) para dividirlo en dos paneles.

   ![Ctrl+Shift+O divide la ventana.](yt:fHPyjVdTNg4@9:37)

## Inicia el software del robot

1. En el panel **superior**, inicia el contenedor (la versión para Ubuntu del `docker run` del
   capítulo 3):

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   Comparado con Windows:

   - `-v ~/maps:/root/maps` guarda los mapas en `~/maps` en lugar de `c:\maps`.
   - `-p 8888:8888/udp` es el puerto del agente micro-ROS del robot; `-p 4430:4430/tcp` es el mismo
     puerto adicional que en Windows.
   - `-e DISPLAY`, `-e QT_X11_NO_MITSHM=1` y los volúmenes `/tmp/.X11-unix` y `${XAUTHORITY}` permiten
     que RViz dibuje en tu escritorio, así que no hace falta un servidor X.

2. En el panel **inferior**, abre una segunda terminal en el contenedor:

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![Ambos paneles en el prompt del contenedor, root@...:/ros_ws#.](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## Pon en marcha el robot

De aquí en adelante, todo funciona como en el capítulo 3.

1. En el panel superior, inicia la puesta en marcha:

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![El agente micro-ROS arranca en el puerto 8888.](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. Desconecta el cable USB, monta el LiDAR si lo quitaste y enciende el robot (**ON**).

3. El robot se conecta, el panel superior imprime la telemetría y el LiDAR gira.

   ![El LiDAR gira cuando el robot se conecta.](yt:fHPyjVdTNg4@10:41)

    !!! note
        Las líneas ocasionales `1 message(s) lost` y `RESULT_CRC_ERROR` son paquetes WiFi perdidos y no
        causan problemas. Si aparecen sin parar o RViz se congela, consulta "Errores CRC frecuentes" en
        el apéndice B.

4. En el panel inferior, inicia la teleoperación con el teclado:

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   **w** avanza, **x** retrocede, **a** y **d** giran a la izquierda y a la derecha, **space** (barra
   espaciadora) detiene.

   ![Teleoperación en el panel inferior.](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## Visualiza el robot

1. Haz clic derecho en el panel superior, elige **Split Horizontally** y abre otra terminal del
   contenedor:

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. Inicia la visualización:

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Tres paneles: puesta en marcha, monitor y teleoperación.](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. RViz muestra el escaneo del LiDAR y una flecha roja de orientación. Conduce desde el panel de
   teleoperación y observa cómo se mueve el escaneo.

   ![RViz mientras conduces con d, a y space.](yt:fHPyjVdTNg4@11:44)

## Apaga todo

1. Cierra RViz.
2. Pulsa **Ctrl+C** en cada panel.
3. Escribe `exit` en el panel superior. `--rm` elimina el contenedor y cierra las demás terminales.
   Cierra Terminator.

   ![Ctrl+C en cada panel y luego exit en el panel superior.](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

La próxima vez, solo inicia el contenedor, ejecuta `physical.launch.py` y enciende el robot. En los
capítulos siguientes, usa el `sudo docker run` de este capítulo donde aparezca el de Windows.

!!! tip "Mapeo en Ubuntu"
    Los mapas guardados en `/root/maps` dentro del contenedor quedan en `~/maps` en tu PC. Para la
    simulación, quita `-p 4430:4430/tcp`:

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## Alternativas

**ROS2 sin Docker.** En Ubuntu 22.04, instala ROS2 Iron y los paquetes de Kaia.ai con dos scripts de
[github.com/kaiaai/install](https://github.com/kaiaai/install). Ejecútalos con tu usuario normal;
piden tu contraseña cuando necesitan `sudo`:

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

Donde este capítulo ejecuta `sudo docker exec -it makerspet bash`, abre en su lugar una terminal
normal.

**ROS2 Jazzy.** La imagen de Jazzy, `kaiaai/kaiaai:jazzy`, se inicia en Linux con `start_jazzy.sh`:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

Sin Docker, en Ubuntu 24.04:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "Imagen de Jazzy: agrega --ipc=host siempre que uses --net=host"
    La imagen de Jazzy pasa los mensajes de ROS2 por memoria compartida, y `start_jazzy.sh` usa
    `--net=host`. En tu propio `docker run` con `--net=host`, agrega `--ipc=host`. Sin él, los nodos
    de ROS2 fuera del contenedor (en tu PC o en otro contenedor con `--net=host`) ven sus tópicos,
    pero no reciben mensajes. Los nodos dentro del contenedor, y el robot, funcionan de cualquier
    forma.

**Raspberry Pi y otras placas ARM64.** La imagen de Docker es solo para x86-64. Instala Ubuntu 22.04
en la Pi y ejecuta los dos scripts de Iron de arriba (o sigue las instrucciones oficiales de ROS2
Iron para Ubuntu con paquetes .deb). Para Jazzy, usa Ubuntu 24.04 y los dos scripts de Jazzy.

**Ubuntu en una máquina virtual en Windows.** Si WSL2 no funciona, puedes seguir este capítulo en
una máquina virtual con Ubuntu 22.04. No lo recomiendo: en mi experiencia, la máquina virtual hace
que ROS2 vaya lento. También puedes subir el firmware desde Windows (capítulo 3) y ejecutar solo
ROS2 en la máquina virtual.
