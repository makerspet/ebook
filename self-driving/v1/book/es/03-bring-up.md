# 3. Sube el firmware y pon en marcha el robot

Video (en inglés): [Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

Subes el firmware y su configuración ("datos del sketch") al ESP32, conectas el robot a tu WiFi
e inicias el software ROS2 en tu PC. Al final mueves las ruedas desde el teclado y ves los datos
del LiDAR en vivo.

Necesitas el robot ensamblado (capítulo 1) y el software de PC del capítulo 2. Calcula unos
30 minutos.

## Sube el firmware

Estos pasos usan Arduino IDE 2.x. Con IDE 1.8.19, consulta
[Si usas Arduino IDE 1.8.19](#ide1-upload) más abajo; solo cambian los menús.

1. Abre el sketch `kaiaai-esp32`. Si el IDE ofrece actualizar bibliotecas o placas, haz clic en **LATER**.

   ![Cierra las ventanas de actualización. No actualices.](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. Conecta el ESP32 a tu PC por USB, con el interruptor de encendido de la placa en **apagado**.

   ![Conecta el cable USB al ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. En el selector de placa, elige **DOIT ESP32 DEVKIT V1** y tu puerto COM (`COM3` en el video).

   ![Selecciona la placa y el puerto COM.](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. Haz clic en **Upload** (la flecha a la derecha). La primera compilación tarda un rato.
5. Cuando la salida muestre `Connecting....`, mantén presionado **BOOT** de 3 a 5 segundos para
   poner el ESP32 en modo de descarga.

   <div class="pair" markdown="1">
   ![La subida empieza a conectarse…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…presiona BOOT de 3 a 5 segundos ahora.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "Desde que se grabó el video"
    Algunas placas ESP32 no necesitan que presiones BOOT; si la subida funciona sin hacerlo, está bien.
    Si falla con `Failed to connect to ESP32: No serial data received`, reintenta y presiona BOOT en
    cuanto aparezca `Connecting...`.

6. Confirma que la subida funcionó: la salida termina con `Hash of data verified.` y
   `Hard resetting via RTS pin...`.

   ![Firmware subido con éxito.](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. Abre **Tools → Serial Monitor** (monitor serie) a **115200 baud** y presiona el botón **EN**
   (reset) del ESP32.

   ![Presiona el botón de reset (EN) del ESP32.](frames/press_esp32_reset.jpg)

8. El ESP32 arranca y pide los datos del sketch, como es de esperar:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![El ESP32 pide los datos del sketch.](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## Sube los datos del sketch

Los datos del sketch son el archivo de configuración del robot, `config.yaml`, más la página web de
configuración del WiFi. Están en un área de flash aparte (SPIFFS), así que se suben por separado.

1. **Cierra el Serial Monitor**; ocupa el puerto COM y la subida fallará.
2. Abre **Sketch → Show Sketch Folder** y entra en la carpeta `data`. Contiene `config.yaml`,
   que el firmware carga al encender, archivos de configuración para otro hardware, `favicon.png` e
   `index.html`.

   ![La carpeta data.](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. Borra todos los archivos `.yaml` **excepto** `config_mini_bdc_30p.yaml`, la configuración del
   BLD-120MM-PACK con la placa BDC-30P. Conserva `favicon.png` e `index.html`.
4. Cambia el nombre de `config_mini_bdc_30p.yaml` a `config.yaml`. Define los pines del ESP32, los
   motores y el modelo de LiDAR.

   <div class="pair" markdown="1">
   ![Conserva solo la configuración de la BDC-30P…](yt:tKfVU1n5TjA@1:44)
   ![…y cámbiale el nombre a config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. Haz clic dentro de la ventana de código, presiona **Ctrl+Shift+P**, escribe `Upload` y haz clic en
   **Upload SPIFFS to Pico/ESP8266/ESP32**. En `Connecting....`, mantén presionado **BOOT** de 3 a 5 segundos.

   ![Elige Upload SPIFFS to Pico/ESP8266/ESP32.](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   Confirma que la subida funcionó: el IDE muestra **SPIFFS upload completed!**

   ![Subida de los datos del sketch completada.](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. Si falla de inmediato con `ERROR: No port specified, check IDE menus.`, reinicia el IDE y
   reintenta. Pasa a menudo.

   ![Un error común al subir SPIFFS.](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "Si la subida de los datos del sketch sigue fallando"
    - `Could not open COM3, the port doesn't exist`: cierra el Serial Monitor, revisa el cable USB y
      reintenta.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: un nombre de archivo en `data` tiene
      más de 30 caracteres.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: placa incorrecta seleccionada en el IDE.

    Consulta el apéndice B para más detalles.

7. Cierra la pestaña de salida SPIFFS Upload, vuelve a abrir el Serial Monitor y presiona **EN**. El
   ESP32 carga `config.yaml` y entra en modo de configuración WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![Configuración cargada; listo para configurar el WiFi.](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## Si usas Arduino IDE 1.8.19 {: #ide1-upload }

Omite esta sección si usas IDE 2.x. Con IDE 1.8.19, sigue estos pasos en lugar de las dos
secciones anteriores.

### Sube el firmware

1. Abre el sketch `kaiaai-esp32`. Si el IDE ofrece actualizar bibliotecas o placas, recházalo.
2. Conecta el ESP32 a tu PC por USB, con el interruptor de encendido de la placa en **apagado**.

   ![Conecta el cable USB al ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Selecciona **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Elige ESP32 Dev Module.](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. Selecciona tu puerto COM en **Tools → Port**.
5. Haz clic en **Upload** (la flecha a la derecha). La primera compilación tarda un rato.
6. Cuando la salida muestre `Connecting....`, mantén presionado **BOOT** de 3 a 5 segundos.

   ![Presiona BOOT de 3 a 5 segundos ahora.](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "Desde que se grabó el video"
    Algunas placas ESP32 no necesitan que presiones BOOT; si la subida funciona sin hacerlo, está bien.
    Si falla con `Failed to connect to ESP32: No serial data received`, reintenta y presiona BOOT en
    cuanto aparezca `Connecting...`.

7. Espera a que termine la subida y confirma que funcionó: la salida termina con
   `Hash of data verified.` y `Hard resetting via RTS pin...`.

   ![Subiendo el firmware en IDE 1.8.19.](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. Abre **Tools → Serial Monitor** y ajusta la velocidad a **115200** baud.
9. Presiona el botón **EN** (reset) del ESP32.

   ![Presiona el botón de reset (EN) del ESP32.](frames/press_esp32_reset.jpg)

10. Confirma que el ESP32 arranca el nuevo firmware y pide los datos del sketch:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![El ESP32 arranca el nuevo firmware.](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### Sube los datos del sketch

1. **Cierra el Serial Monitor.** Mientras está abierto, ocupa el puerto COM y la subida de los datos
   del sketch falla.
2. Abre **Sketch → Show Sketch Folder** y entra en la carpeta `data`.
3. Borra todos los archivos `.yaml` **excepto** `config_mini_bdc_30p.yaml`. Conserva `favicon.png` e
   `index.html`.
4. Cambia el nombre de `config_mini_bdc_30p.yaml` a `config.yaml`.

   ![Cámbiale el nombre a config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. Ejecuta **Tools → ESP32 Sketch Data Upload**.

   ![Tools → ESP32 Sketch Data Upload.](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. Cuando la salida muestre `Connecting....`, mantén presionado **BOOT** de 3 a 5 segundos.

   <div class="pair" markdown="1">
   ![La salida muestra Connecting….](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…presiona BOOT de 3 a 5 segundos ahora.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. Confirma que la subida funcionó: la barra de estado muestra **SPIFFS Image Uploaded** y la salida
   termina con `Hash of data verified.` y `Hard resetting via RTS pin...`.

   ![Subida de los datos del sketch exitosa.](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "Si falla la subida de los datos del sketch"
    - `Could not open COM3, the port doesn't exist`: cierra el Serial Monitor, revisa el cable USB y
      reintenta.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: un nombre de archivo en `data` tiene
      más de 30 caracteres.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: placa incorrecta seleccionada en el IDE.

    Consulta el apéndice B para más detalles.

8. Vuelve a abrir **Tools → Serial Monitor**.
9. Presiona el botón **EN** (reset) del ESP32.
10. Confirma que el ESP32 carga `config.yaml` y entra en modo de configuración WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![El ESP32 arranca y carga config.yaml.](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## Configura el WiFi del robot

En modo de configuración (modo AP), el ESP32 crea su propio punto de acceso, `KAIA.AI`. Conéctate a
él y usa una página web para darle al robot el nombre y la contraseña de tu WiFi y la dirección IP
de tu PC, donde se ejecuta el software ROS2.

1. El LED azul de actividad del ESP32 queda **encendido fijo** en modo AP.

   ![LED de actividad encendido fijo: modo AP.](yt:tKfVU1n5TjA@4:04)

   | LED de actividad | Qué está haciendo el robot |
   |---|---|
   | Encendido fijo | Modo AP, esperando la configuración WiFi |
   | Parpadeo lento, una vez por segundo | Conectándose a tu WiFi |
   | Parpadeo muy lento, una vez cada 20 segundos | Conectado al WiFi, conectándose al PC con ROS2 |
   | Parpadeo rápido | Conectado al PC con ROS2 |

2. En tu PC, en PowerShell o `cmd.exe`, ejecuta:

    ```
    ipconfig
    ```

3. Anota la **IPv4 Address** bajo **Wireless LAN adapter Wi-Fi** (`192.168.1.113` en el video),
   no la de un adaptador de VMware u otro adaptador virtual.

   ![Anota la IPv4 Address del adaptador Wi-Fi.](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. Conecta tu PC a la red abierta **KAIA.AI**.

   ![Conéctate a KAIA.AI.](yt:tKfVU1n5TjA@4:34)

5. Abre `http://192.168.4.1` en el navegador para ver el **Kaia.ai Robot Configurator**.

   ![El Kaia.ai Robot Configurator.](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. Escribe el nombre de tu WiFi en **SSID 2.4GHz** y su contraseña en **WiFi Password**.
7. Escribe la dirección IPv4 de tu PC del paso 3 en **Local PC IPv4** y haz clic en **Connect**.

   ![Completa el WiFi y la IP del PC y haz clic en Connect.](yt:tKfVU1n5TjA@5:06)

!!! warning "Solo WiFi de 2.4 GHz"
    El ESP32 no puede usar 5 GHz. Si tu router tiene nombres de red separados, escribe el de 2.4 GHz
    (`NETGEAR48`, no `NETGEAR48_5G`, en el video).

8. La página muestra **Connecting to WiFi...** con los ajustes guardados (`dest_port 8888` es el
   puerto que usa el robot para llegar a tu PC). El robot los guarda en `/network.yaml`, se reinicia
   y se une a tu WiFi:

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![El robot se reinició y se unió a tu WiFi.](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. Asegúrate de que tu PC se haya vuelto a conectar a tu WiFi antes de continuar.

!!! note "Si cambia la dirección IP de tu PC"
    Por ejemplo, tras reiniciar el router, el robot se une al WiFi pero no encuentra el PC. Restablece
    los ajustes WiFi del robot (al final de este capítulo) y escribe la nueva dirección.

## Inicia el software del robot en tu PC

1. Asegúrate de que Docker Desktop esté en ejecución.

   ![Docker Desktop debe estar en ejecución.](yt:tKfVU1n5TjA@5:30)

2. Asegúrate de que tu servidor X esté en ejecución; muestra las ventanas del software del robot
   (RViz) en tu escritorio. En el video es VcXsrv, iniciado con XLaunch: pon **Display number** en
   `0` y luego haz clic en **Next** hasta **Finish**.

   ![En XLaunch, pon Display number en 0.](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. Abre Windows PowerShell e inicia el contenedor del software del robot:

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![Inicia el contenedor kaiaai/kaiaai:iron.](yt:tKfVU1n5TjA@5:54)

   El prompt cambia a algo como `root@6028bbee19de:/ros_ws#`: una terminal Linux dentro del
   contenedor. El robot habla con el PC por el puerto 8888/udp, de ahí `dest_port 8888`.

!!! tip "Si docker run falla"
    - `error during connect: ... dockerDesktopLinuxEngine ...`: inicia Docker Desktop.
    - `Conflict. The container name "/makerspet" is already in use`: el contenedor de tu sesión
      anterior sigue en ejecución. Ejecuta `docker container stop makerspet` y reintenta. La próxima
      vez, sal de cada terminal con `exit` en lugar de cerrar la ventana.
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`: reinicia tu PC.

## Pon en marcha el robot y prueba los motores

1. Abre el Serial Monitor de Arduino para ver los mensajes del robot.
2. Pon el robot sobre un pedestal, como una caja pequeña, para que las ruedas giren libremente.

   ![Ruedas en el aire.](yt:tKfVU1n5TjA@6:10)

3. Pon el interruptor de encendido en **encendido** y presiona **EN**. El robot se une a tu WiFi e
   intenta llegar a tu PC (`Connecting to Micro-ROS agent 192.168.1.113 ...`). Si el WiFi falla,
   presiona **EN** de nuevo.
4. En la terminal del contenedor, ejecuta:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Ejecuta el launch del robot físico.](yt:tKfVU1n5TjA@6:26)

5. El robot se conecta y el Serial Monitor imprime su estado periódicamente:

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![El robot informa su estado en el Serial Monitor.](frames/telem_robot_status.jpg)

6. El LED de actividad ahora parpadea rápido.

!!! tip "Lee la línea de estado"
    `Telem` muestra la velocidad del LiDAR, la velocidad de las ruedas, el voltaje de la batería y la
    señal WiFi (RSSI). **LiDAR RPM no debe ser cero.** Si se queda en `0.00`, revisa los cables del
    LiDAR y que `config.yaml` corresponda a tu LiDAR (LD14P por defecto).

!!! update "Desde que se grabó el video: antivirus"
    El antivirus puede bloquear la conexión del robot con tu PC. Mi Avast empezó a bloquear estos
    puertos en diciembre de 2025. Si el robot se une al WiFi pero nunca se conecta al PC, prueba a
    desactivar tu antivirus.

!!! tip "¿Conectado al WiFi, pero no al PC?"
    Si `Connecting to Micro-ROS agent ...` se repite sin `success`:

    - Comprueba que `physical.launch.py` se esté ejecutando en el contenedor.
    - Comprueba que el robot y el PC estén en la misma red y que esta no impida que los dispositivos
      se comuniquen entre sí ("aislamiento de clientes"), como suele pasar en redes de cafeterías,
      restaurantes y universidades.
    - Comprueba que la dirección IP de tu PC no haya cambiado.
    - Asegúrate de que tu PC acepte conexiones locales entrantes y de que tu antivirus no las
      bloquee (consulta el recuadro anterior).

    Consulta el apéndice B para más detalles.

7. En Windows Terminal, presiona **Alt+Shift+-** para dividir la ventana horizontalmente en un
   segundo panel de PowerShell.
8. Haz clic dentro de él y abre otra terminal en el contenedor en ejecución:

    ```
    docker exec -it makerspet bash
    ```

9. Ejecuta la aplicación de teleoperación:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![Una segunda terminal en el contenedor ejecuta teleop_keyboard.](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "Avanzado: historial de comandos"
    En una terminal del contenedor, presiona las flechas **arriba** y **abajo** para recorrer los
    comandos habituales del robot. Se precargaron en el historial de bash al construir la imagen
    de Docker.

10. Con el panel de teleoperación seleccionado, mueve las ruedas:
    - Presiona **w** varias veces para acelerar hacia adelante hasta el máximo. Observa cómo sube el
      RPM de las ruedas en el Serial Monitor.
    - Presiona **x** varias veces para frenar e ir en reversa.
    - Presiona **space** (espacio) para detenerte y luego **d** para girar a la derecha.
    - Presiona **space** para detenerte y luego **a** para girar a la izquierda.
    - Presiona **space** para detenerte.

    ![Las ruedas a velocidad máxima.](yt:tKfVU1n5TjA@7:12)

Si ambas ruedas giran en el sentido correcto, los motores funcionan. Si una rueda no gira, gira en
el sentido contrario o solo funciona a toda velocidad, consulta el apéndice B.

## Revisa el LiDAR

1. Apaga el robot y desconecta el cable USB.
2. Vuelve a fijar el LiDAR a los postes del LiDAR con **tornillos M3 de cabeza redonda hexagonal**.

   ![Vuelve a fijar el LiDAR.](yt:tKfVU1n5TjA@7:48)

3. Haz clic dentro de un panel de PowerShell y presiona **Alt+Shift+-** para dividirlo. Si un panel
   se abre en el lugar equivocado, escribe `exit` en él y reintenta.
4. Abre otra terminal del contenedor e inicia la visualización del LiDAR:

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Una tercera terminal abre RViz.](yt:tKfVU1n5TjA@8:14)

   Se abre una ventana de RViz vacía.

5. Enciende el robot. Los puntos blancos en RViz son lo que ve el LiDAR; la flecha roja muestra
   hacia dónde mira el robot.

   ![Escaneo del LiDAR en vivo en RViz.](yt:tKfVU1n5TjA@8:41)

!!! warning "¿RViz no se abre?"
    `could not connect to display host.docker.internal:0.0` significa que tu servidor X no está en
    ejecución. Inícialo (display number 0) y vuelve a ejecutar el comando.

!!! note
    Las líneas ocasionales `message(s) lost` y `RESULT_CRC_ERROR` son normales por WiFi. Para que
    sean raras, dale al robot una señal WiFi fuerte y mantén la red tranquila mientras el robot
    funciona: por ejemplo, no transmitas video en otro PC o teléfono en el mismo WiFi.

## Apaga todo

1. Apaga el robot.
2. Presiona **Ctrl+C** en cada terminal.
3. Escribe `exit` en cada terminal. Al salir de la terminal de `docker run` se detiene el
   contenedor, y `--rm` lo elimina para que el nombre quede libre la próxima vez.

A continuación, harás el mapa de tu espacio y el robot se moverá solo esquivando obstáculos.

## Restablece los ajustes WiFi del robot

Para cambiar la red WiFi o la dirección IP de tu PC:

1. Enciende el ESP32 (por USB o batería).
2. Presiona **EN** y, antes de que pase 1 segundo, mantén presionado **BOOT**. El LED parpadea muy rápido.
3. Sigue presionando hasta que el LED quede encendido fijo.
4. Suelta **BOOT**. El ESP32 se reinicia en modo AP; vuelve a configurar el WiFi como se explicó arriba.

<div class="pair" markdown="1">
![Presiona EN y luego mantén BOOT.](yt:tKfVU1n5TjA@9:16)
![Suelta BOOT: modo de configuración WiFi.](yt:tKfVU1n5TjA@9:24)
</div>

Documentación completa y solución de problemas:
[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/) y el apéndice B.
