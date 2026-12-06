# Apéndice B. Solución de problemas y preguntas frecuentes

Los problemas más comunes, ordenados por síntoma. La versión más reciente está en
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Busca pistas en dos lugares:

- **El ESP32.** Conéctalo por USB, abre el Serial Monitor (monitor serie) de Arduino a 115200 baudios y
  presiona EN (reinicio). El firmware imprime su configuración, el progreso de la conexión y la
  telemetría (consulta B.9).
- **ROS2.** Lee la salida en la terminal donde lo lanzaste.

## B.1 Dónde obtener ayuda

Si este apéndice no cubre tu problema, pregunta:

- En el foro de soporte: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions).
- En el [servidor de Discord de Maker's Pet](https://discord.gg/3y2JKz5T25).

Incluye la salida del Serial Monitor, la salida completa de ROS2, el comando `docker run` exacto, tu
sistema (Windows con WSL, Ubuntu, una máquina virtual) y fotos del cableado. Para problemas de
navegación, agrega una grabación de pantalla de RViz y la terminal, y un video del robot hecho con
el teléfono.

## B.2 Alimentación y pilas

### Las pilas están conectadas, pero no hay energía

- Revisa el interruptor ON/OFF de la placa.
- Revisa que los cables de las pilas estén en las borneras de tornillo correctas y hagan buen
  contacto. Mide el voltaje en las borneras de alimentación de la placa.
- Revisa la polaridad. **La polaridad invertida quemará la placa.**
- Mueve un poco las pilas en el portapilas. Mide cada pila y el voltaje en los terminales del
  portapilas.
- Revisa que el LED de encendido del ESP32 se encienda con el interruptor en ON.

### ¿Puedo usar baterías de iones de litio 18650 en lugar de 6 pilas AA?

La placa BDC-30P está diseñada para pilas alcalinas y **no tiene protección integrada** para
celdas recargables. Si aun así las usas, en la base de 120 mm cabe un portapilas 18650 de 2 celdas:

- Usa celdas **protegidas** en serie (contra cortocircuito, sobrecorriente, sobrecarga, sobredescarga,
  etc.).
- Saca las celdas para cargarlas en tu propio cargador.
- El robot consume hasta unos 3 A continuos y unos 5 A de pico; el consumo típico es mucho menor
  (consulta [Consumo de energía](#power-consumption)).

Monta los postes traseros en los agujeros libres exteriores de la base, coloca el tope del
portapilas detrás de la batería con dos tornillos avellanados M3 y usa el aro del LiDAR más ancho,
que coincide con la posición de los postes traseros.

!!! warning
    Usar baterías recargables es bajo tu propio riesgo.

!!! tip
    Si el portapilas 18650 choca con los postes del LiDAR, compara el montaje con la foto de la
    modificación 18650 del capítulo 1: los postes traseros van en los agujeros libres exteriores de
    la base.

### ¿Qué voltaje de batería mueve los motores? (Vbat, Vmot, JP2)

La placa **eleva** el voltaje de la batería (Vbat) al voltaje de los motores (Vmot), con unos 2 V
de margen:

- Para Vmot de 12 V (JP2 cerrado, la opción predeterminada), Vbat debe ser de unos 6–10 V. Una LiPo
  3S (11.1 V) no funcionará de forma fiable; usa un paquete 2S (unos 7.4 V).
- Para Vmot de 24 V (JP2 abierto), Vbat puede ser de unos 6–21 V.

JP2 selecciona la salida Vmot; no pasa el voltaje directo de la batería a los motores.

### Consumo de energía {: #power-consumption }

Medido con una batería de 9 V, el ESP32 conectado a la PC con ROS2 por WiFi (USB desconectado), un
LiDAR LDROBOT LD14P en marcha y dos motores N20 de 12 V, firmware 0.8.0-iron:

| Condición | Corriente de la batería |
|---|---|
| Ambos motores apagados | unos 240 mA |
| Ambos motores a plena potencia, girando libremente | unos 430–450 mA |

## B.3 Motores y encoders

### Un motor no gira o se comporta de forma extraña

Empieza por la mecánica y el cableado:

- Asegúrate de que la pestaña del poste de la placa no toque un motor (consulta la figura). Un motor
  bloqueado puede quemarse.
- Revisa que el interruptor esté en ON y que las pilas estén conectadas y nuevas.
- **Revisa dos veces las conexiones del motor**, el problema más común:
    - La carcasa del conector del motor puede deslizarse hacia arriba y salirse de sus pines.
      Presiónala de nuevo hasta el fondo.
    - Asegúrate de que los cables del motor vayan a las borneras de tornillo correctas.
    - Un cable en una bornera de tornillo puede romperse o no hacer contacto. Sigue el capítulo 1
      para lograr conexiones fiables.
- Revisa el LED verde de cada motor. Si está apagado, el encoder no tiene alimentación: revisa la
  batería, el interruptor y las conexiones del cable en ambos extremos.
- Evita que entre suciedad en la caja reductora; puede trabar los engranajes y quemar el motor.
- No aprietes demasiado los tornillos del motor. El plástico doblado (incluida la base) puede
  rozar los engranajes o el disco del encoder y quemar el motor.
- Gira suavemente el imán para hacer girar el eje interno del motor. Debe girar libremente; si no,
  el motor o su caja reductora pueden estar trabados.
- Los sensores del encoder doblados pueden tocar la rueda del encoder. Enderézalos y comprueba que
  el imán gire libremente.

![La pestaña del poste no debe tocar el motor, como ocurre aquí.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

Luego prueba: inicia la teleoperación en ROS2 y presiona **W** para mover los motores hacia
adelante.

### Un motor no se mueve en absoluto

- Revisa que ningún cable bloquee el imán del encoder.
- Revisa que ningún motor esté trabado mecánicamente.
- Revisa que los cables M1 y M2 estén bien conectados a la placa.
- Revisa que las pilas estén nuevas.

### Un motor funciona y el otro no

Intercambia los dos motores (consulta el capítulo 1). Si el problema sigue al motor, la falla está
en el motor o en su cable; si se queda del mismo lado, revisa las conexiones de la placa de ese
lado.

### Un motor gira a máxima velocidad en un sentido, sin importar la orden

Adelante, atrás y detenerse dan el mismo resultado.

- Intercambia los cables ENCA y ENCB del encoder del motor.
- Revisa que ambos cables del encoder estén bien conectados.

### Un motor gira solo a máxima velocidad, pero sí cambia de sentido

Probablemente un cable del encoder hace mal contacto, en la placa o en el motor.

### Ambos motores giran a una velocidad fija y presionar una tecla varias veces no la cambia

Suele ser el cableado de los motores. Prueba a intercambiar M+ y M−, o ENCA y ENCB, o ambos
([foro #63](https://github.com/makerspet/support/discussions/63)).

### Un motor gira al revés, pero por lo demás responde bien

Intercambia los cables ENCA y ENCB del motor y luego sus cables M1 y M2.

### Un motor gira de forma irregular

- Revisa si hay conexiones de cables flojas.
- Con motores de terceros (no de Maker's Pet), quizás debas ajustar los coeficientes PID del motor
  en `config.yaml`.

### El motor cambia de velocidad bruscamente

Revisa las soldaduras de la placa del encoder del motor y vuelve a soldar los componentes flojos.

![Un sensor Hall mal soldado en la placa del encoder N20.](yt:jNF1pKFe9b8@0:02)

### Un motor gira a máxima velocidad al encender, antes de conectarse al WiFi

Algunos GPIO del ESP32 que controlan el driver de los motores quedan flotando o en HIGH durante el
arranque o el reinicio, y hacen girar un motor a máxima velocidad hasta que el firmware toma el
control. No es una falla del cableado. Pon esos pines en LOW con `digitalWrite(pin, LOW);` al
principio de `setup()`.

### Mi motor no gira, no cambia de velocidad o no se detiene (driver de motores externo)

Con una placa de driver de motores aparte, el firmware aplica PWM a las entradas IN1/IN2 del driver.
TB6612FNG, DRV8871, DRV8833, DRV8835 y L298N funcionan. Se necesitan dos cosas:

1. **Mantén en HIGH los pines de habilitación del driver**, o el motor no se moverá. En un
   TB6612FNG, conecta PWMA, PWMB y STBY a nivel alto; en un L298N, ENA y ENB (con los jumpers de la
   placa o a 5 V). Cabléalos a nivel alto, o agrega `digitalWrite(PWMA, HIGH);` (y así con los
   demás) al principio de `setup()`.
2. **Configura el tipo de driver en `config.yaml`** (`IN1_IN2` para estos drivers) y asigna los
   GPIO de cada motor. Si una rueda gira al revés o no se detiene, intercambia `in1`/`in2` de ese
   motor, o `a`/`b` de su encoder.

Consulta el [ejemplo resuelto con TB6612FNG](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/),
el esquema de abajo ([foro #24](https://github.com/makerspet/support/discussions/24)) y la
[referencia del archivo de configuración](https://blog.kaia.ai/kaiaai-configuration-file). Elige
cualquier GPIO dentro de las limitaciones del ESP32
([ESP32](https://makerspet.com/blog/esp32-gpio-limitations/),
[ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/)).
Un L298N cableado de esta manera funciona con el firmware y el `config.yaml` sin modificar
([foro #77](https://github.com/makerspet/support/discussions/77)).

![Cableado de un TB6612FNG a un ESP32 de 30 pines; los números de GPIO son un ejemplo. Del foro #24.](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### Usar un motor BLDC con controlador integrado (tipo ESC, salida FG)

Los motores BLDC "tipo ESC" de cinco cables tienen un driver integrado, así que no se necesita un
ESC externo. En `config.yaml`, configura `motor.driver.type: PWM_CW` y `motor.encoder.type: FG`, y
luego asigna los GPIO FG, PWM y CW de cada lado.

- FG solo informa la velocidad, no el sentido; el sentido lo determina la entrada CW/CCW.
- El PID necesita unos 1000 PPR. Una señal FG con pocos PPR hace que el control a baja velocidad
  sea inestable.

!!! warning
    Las entradas PWM y CW de un motor BLDC pueden tener un pull-up interno a 12 V o 24 V, lo que
    dañará el ESP32. Usa un convertidor de niveles lógicos.

### ¿Puedo usar una IMU (BNO055, MPU6050) en lugar de los encoders de las ruedas?

No. No hay soporte integrado para IMU, y el PID de los motores necesita encoders para controlar las
RPM. Puedes mapear y navegar sin odometría (una opción en `navigation.yaml`), pero no sin encoders.
Transmitir datos de una IMU es posible, pero no trivial: el enlace WiFi/UDP pierde algunos paquetes
de IMU de alta frecuencia.

## B.4 Arduino IDE: compilar y subir

### La compilación falla con "This code runs on ESP32"

```
aiaai-esp32:16:4: error: #error This code runs on ESP32
   #error This code runs on ESP32
    ^~~~~
In file included from /home/ilia/Arduino/kaiaai-esp32/kaiaai-esp32.ino:19:0:
robot_config.h:16:10: fatal error: SPIFFS.h: No such file or directory
 #include <SPIFFS.h>
          ^~~~~~~~~~
compilation terminated.
exit status 1
#error This code runs on ESP32
```

Selecciona tu placa en **Tools → Board → ESP32 Arduino** (normalmente ESP32 Dev Module). Si ESP32
Arduino no aparece, agrega el paquete de placas ESP32 de Espressif (capítulos 2 y 8).

### ¿Qué versión del paquete de placas ESP32 debo usar?

Usa la **2.0.17**.

- No la 2.0.15: su HardwareSerial está roto, así que el LiDAR no devuelve datos. Usa la 2.0.16 o
  más reciente.
- No la 3.x: eliminó `ledcAttachPin` y `ledcSetup`, así que el firmware no compila.

### "use of deleted function MotorController()" o "ledcAttachPin was not declared"

El Library Manager (gestor de bibliotecas) de Arduino IDE 2.x puede reemplazar sin avisar las
bibliotecas MotorController y PID del firmware por otras con el mismo nombre. Vuelve a copiar las
bibliotecas del firmware en tu carpeta de bibliotecas de Arduino y cámbiales el nombre (por ejemplo,
`MotorController_kaia`).

No hace falta cambiar las líneas `#include` del sketch: Arduino encuentra las bibliotecas por sus
archivos de cabecera, no por el nombre de su carpeta. Otra opción es reinstalar Arduino IDE desde
cero y no instalar bibliotecas de terceros; usa solo las que vienen con el firmware.

### La subida falla con "Failed to connect to ESP32: No serial data received"

La subida se detiene en `Connecting......`:

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

Vuelve a intentarlo y, en cuanto aparezca `Connecting...`, mantén presionado el botón **BOOT** del
ESP32 durante 3–5 segundos y suéltalo. Lo mismo vale para subir los datos del sketch (SPIFFS).
Algunas placas no necesitan BOOT en absoluto.

### La subida falla en Ubuntu: "No module named 'serial'"

```
Traceback (most recent call last):
  File "/home/ilia/.arduino15/packages/esp32/tools/esptool_py/4.5.1/esptool.py", line 31, in <module>
    import esptool
  ...
  File "/home/ilia/.arduino15/packages/esp32/tools/esptool_py/4.5.1/esptool/loader.py", line 30, in <module>
    import serial
ModuleNotFoundError: No module named 'serial'
exit status 1
Error compiling for board ESP32 Dev Module.
```

Instala pyserial (capítulo 8):

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### Arduino IDE no detecta el puerto COM del ESP32

- Asegúrate de que el ESP32 tenga alimentación y su LED de encendido esté prendido.
- Prueba otro cable USB. Algunos son **solo de carga**, sin cables de datos.
- El chip USB a serie del ESP32 puede fallar. Prueba el ESP32 en otra PC y otro ESP32 en la tuya.

### La subida de SPIFFS falla: "No port specified" o "Could not open COM3"

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

Reinicia Arduino IDE y vuelve a intentarlo.

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- **Cierra el Serial Monitor**, la causa más común; mantiene ocupado el puerto.
- Asegúrate de que el ESP32 esté conectado y de que su puerto serie USB funcione.
- Prueba otra PC u otro ESP32.

### La subida de SPIFFS falla: "SPIFFS_write error(-10010)"

```
SPIFFS_write error(-10010): unknown
error adding file!
```

Un nombre de archivo en la carpeta `data` del sketch es demasiado largo. Usa nombres de 30
caracteres o menos.

### La subida de SPIFFS falla: "This chip is ESP32-S3 not ESP32"

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

Selecciona la placa correcta en Arduino IDE.

### El comando para subir SPIFFS no aparece en Arduino IDE 2.x

Arduino IDE 2.x necesita un plugin aparte para subir SPIFFS (capítulo 2): copia todo el contenido de
la carpeta `.arduinoIDE` del plugin en `C:\Users\<your user name>\.arduinoIDE\plugins\` y reinicia
el IDE. Si el comando sigue sin aparecer, instala Arduino IDE 1.8.19 con su plugin de SPIFFS junto
a la 2.x ([foro #87](https://github.com/makerspet/support/discussions/87)).

### La subida de SPIFFS falla en Ubuntu sin motivo

El plugin genera la imagen, no parece intentar subirla y falla:

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

Sube los datos del sketch desde una PC con Windows. A un usuario le pasaba siempre con Arduino IDE
1.8.19 en Ubuntu 24.04; Arduino IDE 2.x en Windows funcionó
([foro #70](https://github.com/makerspet/support/discussions/70)).

### El Serial Monitor muestra caracteres basura

- Configura el Serial Monitor a 115200 baudios.
- Presiona el botón EN (reinicio) del ESP32. Los caracteres basura suelen aparecer justo después de
  subir el firmware.

### ¿Qué placas ESP32 son compatibles?

ESP32, ESP32-S3 y ESP32-E. Cada una tiene su archivo de configuración en la
[carpeta data](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data) del firmware. La
placa del kit usa el [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
predeterminado.

!!! warning
    Una configuración de ESP32-S3 en un ESP32 normal (o al revés) puede hacer que la placa arranque
    siempre en el modo de configuración WiFi (AP): las configuraciones usan un GPIO distinto para el
    botón de reinicio, así que el botón parece estar presionado todo el tiempo.

## B.5 WiFi y conexión a la PC con ROS2

### Lo que indica el LED de actividad del ESP32

| LED | Significado |
|---|---|
| Encendido fijo | Modo AP: el ESP32 crea su propio punto de acceso WiFi `KAIA.AI` para la configuración |
| Parpadeo lento, una vez por segundo | Conectándose a tu WiFi |
| Parpadeo muy lento, una vez cada 20 segundos | Conectado al WiFi, conectándose a la PC con ROS2 |
| Parpadeo rápido | Conectado a la PC con ROS2 |

### Cómo restablecer la configuración WiFi

Para volver a ingresar el nombre y la contraseña de tu WiFi o la dirección IP de tu PC:

1. Enciende el ESP32 (por USB o con la batería).
2. Presiona el botón de reinicio (EN) del ESP32.
3. En menos de un segundo, mantén presionado BOOT. El LED parpadea muy rápido.
4. Sigue presionando BOOT hasta que el LED quede encendido fijo.
5. Suelta BOOT. El ESP32 se reinicia en modo AP (configuración WiFi).
6. Conecta tu teléfono o PC al WiFi `KAIA.AI`, abre `http://192.168.4.1`, ingresa tus datos
   y haz clic en **Connect**. Connect guarda la configuración y reinicia el ESP32; no hay botón
   Save.

!!! tip
    Mientras estés conectado a `KAIA.AI`, puedes ver lo que guardó el ESP32 en
    `http://192.168.4.1/network.yaml` (configuración WiFi) y `http://192.168.4.1/config.yaml`
    (configuración de la placa) ([foro #93](https://github.com/makerspet/support/discussions/93)).

### El ESP32 no se conecta al WiFi

- Revisa el nombre y la contraseña del WiFi que ingresaste.
- Tu WiFi debe ser de **2.4 GHz**; el ESP32 no es compatible con 5 GHz.
- Presiona el botón de reinicio (EN) del ESP32. Suele ayudar si el WiFi está bien configurado.
- Asegúrate de haber subido el `config.yaml` correcto para tu placa (consulta la siguiente
  entrada).
- Restablece la configuración WiFi (ver arriba) y vuelve a ingresar tus datos.

### El ESP32 siempre entra en la configuración WiFi: "BOOT button pressed"

El ESP32 nunca se une a tu WiFi. En cambio, cada vez que arranca, el Serial Monitor muestra el botón
BOOT como presionado y el ESP32 inicia su punto de acceso de configuración `KAIA.AI`, aunque no
estés tocando el botón:

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

Casi seguro que el botón BOOT está bien. Los datos del sketch contienen un `config.yaml` que no
corresponde a tu placa. Las placas que admite el firmware usan pines GPIO distintos para el botón
BOOT. Una configuración escrita para otra placa apunta a un pin que tu placa no usa, y el firmware
interpreta ese pin como un botón presionado.

Para solucionarlo, sube como datos del sketch la configuración que corresponde a tu placa
(capítulo 3). Para la placa controladora BDC-30P de Maker's Pet del kit, con el módulo ESP32-E de
30 pines de Maker's Pet, es el
[`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
predeterminado.

### El ESP32 se conecta al WiFi, pero no a la PC con ROS2

El Serial Monitor sigue imprimiendo `Connecting to Micro-ROS agent ...` sin `success`.

- Asegúrate de que el contenedor `kaiaai/kaiaai:iron` esté en ejecución y de que dentro de él hayas
  lanzado `ros2 launch kaiaai_bringup physical.launch.py`.
- Asegúrate de que el robot y la PC estén en la misma red WiFi local.
- El WiFi de cafeterías, restaurantes y universidades suele impedir que los dispositivos se
  comuniquen entre sí ("aislamiento de clientes"). Prueba con el punto de acceso de un teléfono
  ([foro #69](https://github.com/makerspet/support/discussions/69)).
- Asegúrate de que el firewall de tu PC acepte conexiones locales entrantes.
- Prueba a desactivar el antivirus. (Avast empezó a bloquear estos puertos en diciembre de 2025.)
- Revisa si cambió la dirección IP de tu PC. Si es así, restablece la configuración WiFi e ingresa
  la nueva dirección.

- Como último recurso, vincula los puertos publicados a la dirección IPv4 de tu PC en el comando
  `docker run`. Esto lo resolvió para un usuario de Windows que podía hacer ping al robot
  ([foro #93](https://github.com/makerspet/support/discussions/93)):

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### Errores CRC frecuentes o "message(s) lost"

Las líneas `RESULT_CRC_ERROR` y `N message(s) lost` frecuentes en la salida de ROS2 (y los bloqueos
por "queue full" en RViz) casi siempre indican paquetes WiFi perdidos, no una falla del LiDAR.

- Mantén el robot y la PC cerca del router WiFi.
- Usa una red de 2.4 GHz dedicada y evita el uso intensivo del WiFi mientras el robot funciona:
  streaming de video, descargas grandes, sincronización en la nube (OneDrive, por ejemplo).
- Revisa que a la PC no le falte CPU ni memoria y que la batería no esté baja.
- Deja la antena de PCB del ESP32 a unos centímetros de cobre y de otras placas, por arriba y por
  abajo, con el extremo de la antena/USB hacia afuera. No coloques el ESP32 entre el LiDAR y la
  placa principal. Es preferible un módulo cuya antena sobresalga del borde de la placa.
- Si ocurre solo en un robot, prueba con un ESP32 que sepas que funciona. Algunos módulos
  transmiten mal ([foro #47](https://github.com/makerspet/support/discussions/47)).

### Errores de Micro-ROS en el Serial Monitor

```
rmw_uros_sync_session() error 1
OK
UTC time Thu Jan  1 00:00:06 1970
rclc_node_init_default(pet) error 1
addROSParams() error 1
...
rclc_executor_spin_some() error 1
rcl_publish(telem_msg) error 300
rclc_executor_spin_some() error 1
...
```

Presiona el botón de reinicio (EN) del ESP32.

## B.6 Docker y ROS2 en la PC

### `docker run` o `docker pull` falla: "error during connect"

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

El motor de Docker no está en ejecución. Inicia Docker Desktop y vuelve a intentarlo.

### `docker run` falla: "Ports are not available"

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

Reinicia tu PC con Windows.

### `docker run` falla: el nombre de contenedor "/makerspet" ya está en uso

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

Un contenedor `makerspet` sigue en ejecución desde la última vez. Detenlo y vuelve a ejecutar
`docker run`:

```
docker container stop makerspet
```

Para evitarlo, sal de todas las terminales del contenedor al terminar, en lugar de solo cerrar la
ventana de PowerShell.

### RViz u otra interfaz gráfica no arranca: "could not connect to display"

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

En Windows, inicia el servidor X antes de lanzar cualquier interfaz gráfica. En Ubuntu, revisa que
hayas usado el comando `docker run` para Ubuntu (capítulo 8), no el de Windows.

### No logro que funcione X11: usa VNC para ver las interfaces gráficas

Usa VNC (por ejemplo, en lugar de XQuartz en una Mac); TigerVNC y Xfce vienen en la imagen. Inicia
el contenedor y el servidor VNC, y luego conecta un visor VNC a `localhost:5901`:

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### Un comando de ROS2 no termina ni siquiera con Ctrl-C

Desde otra ventana de Bash en el contenedor, lista los procesos con `ps -al` y termina con `kill`
los procesos `ros2` y `python3` atascados por su PID (aquí 334 y 272):

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### Falla la instalación de WSL2 en Windows

Sigue las [instrucciones de instalación de WSL](https://learn.microsoft.com/en-us/windows/wsl/install)
y la [página de solución de problemas de WSL](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting)
de Microsoft. Como último recurso, ejecuta Ubuntu en una máquina virtual (apéndice A); ROS2 irá
lento.

### ¿Cómo conservo mis cambios al reiniciar el contenedor?

Un contenedor nuevo creado desde la imagen pierde los cambios hechos dentro del anterior. Haz commit
del contenedor en ejecución a la imagen; para tener una copia de seguridad fuera de tu PC, súbela a
tu propio repositorio de Docker Hub:

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

Para la imagen de Jazzy, usa `kaiaai/kaiaai:jazzy`.

!!! warning
    No hagas commit ni publiques una imagen que contenga secretos, como tus credenciales de WiFi.


### Controlar más de un robot desde una PC

Lo más sencillo: un contenedor de Docker por robot, cada uno con su propio `--name` y puerto UDP del
host. Apunta la configuración WiFi de cada robot a su puerto:

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

Para tener espacios de nombres de tópicos reales, edita los archivos YAML de
`/ros_ws/src/makerspet_mini/config` (por ejemplo,
[`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml)), al estilo
de Turtlebot3. Con la imagen de Jazzy, cada contenedor tiene su propia red, así que no hace falta
`--ipc=host`.

### Ejecutar la parte de ROS2 en una Raspberry Pi (ARM64)

La imagen de Docker es solo para x86-64, así que en una placa ARM64 como una Raspberry Pi instala
ROS2 de forma nativa:

1. Instala Ubuntu 22.04 en la Pi.
2. Instala ROS2 Iron con
   [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh)
   (o con las instrucciones oficiales de ROS2 Iron para Ubuntu).
3. Instala los complementos de Kaia.ai con
   [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh).

Para ROS2 Jazzy, usa Ubuntu 24.04 con
[`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh)
y [`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh).

!!! note
    El robot del kit no lleva una Raspberry Pi a bordo; la Pi solo reemplaza a la PC.

## B.7 LiDAR

Revisa en este orden: el LiDAR gira, el ESP32 captura sus datos, los datos llegan a ROS2.

### El LiDAR no gira

El LiDAR debería empezar a girar cuando el robot se conecta a la PC con ROS2. Si no lo hace:

- Revisa el cableado del LiDAR.
- Revisa que tu modelo esté en la [lista de modelos de LiDAR compatibles](https://github.com/kaiaai/kaiaai).
- Asegúrate de que tanto el firmware como ROS2 estén configurados para tu modelo (ver abajo). Ambos
  usan por defecto el LDROBOT LD14P.

### Comprueba que el ESP32 capture los datos del LiDAR

Con el LiDAR girando, observa la telemetría en el Serial Monitor. **LiDAR RPM no debe ser cero:**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

`LiDAR RPM 0.00` significa que el ESP32 no recibe datos del LiDAR. Revisa el cableado y la
configuración del modelo.

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    Los modelos parecidos no son necesariamente compatibles. Un usuario con un LDROBOT LD14 (no
    LD14P) veía `LiDAR RPM 0.00` y ningún escaneo en RViz; un LD14P lo resolvió
    ([foro #62](https://github.com/makerspet/support/discussions/62)).

### Comprueba que los datos del LiDAR lleguen a ROS2

Lanza RViz:

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

Deberías ver los puntos del LiDAR en vivo. Si no, lee la salida de la terminal de ROS2:

- Revisa el modelo de LiDAR que se imprime (`LDS model ...`). Si no es el tuyo, la parte de ROS2
  está mal configurada (ver abajo).
- Busca errores CRC y líneas "message(s) lost". Los causa un WiFi poco fiable (B.5), y también un
  modelo de LiDAR incorrecto en la configuración de ROS2.

![Se imprime el modelo de LiDAR esperado; "message(s) lost" indica paquetes WiFi perdidos. Del foro #25.](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### Usar un LiDAR distinto del LD14P

Cambia el modelo en **dos** lugares:

1. **El firmware.** En la sección `lidar:` de `config.yaml`, comenta todas las líneas `model:`
   excepto la tuya y vuelve a subir los datos del sketch. Al arrancar, el Serial Monitor debería
   imprimir `LIDAR model` y tu modelo.
2. **ROS2.** En el contenedor, configura `lidar_model` en `/ros_ws/src/makerspet_mini/config/telem.yaml`
   (por ejemplo, `3IROBOTIX-DELTA-2G`). Haz commit del contenedor para conservar el cambio (B.6).

([foro #25](https://github.com/makerspet/support/discussions/25).) Guías de cableado (en inglés):

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![Delta-2G conectado al puerto del LiDAR de la BDC-30P. Del foro #25.](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![Distribución de pines del conector del LDS02RR. Del foro #45.](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    El TX del Delta-2G entrega 5 V, no 3.3 V. Puedes poner una resistencia (de 100 Ω a 10 kΩ) en
    serie con TX ([foro #25](https://github.com/makerspet/support/discussions/25)).

### Adaptador casero más barato para el LDS02RR

Si el envío del adaptador oficial del LDS02RR es demasiado caro, controla el motor del LiDAR con un
TB6612FNG cableado según el [esquema LDS02RR-ADPT-V030](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf).
La ubicación del conector se ve en las fotos del producto (y en la distribución de pines de arriba,
del [foro #45](https://github.com/makerspet/support/discussions/45)), así que no necesitas abrir la
carcasa. Los archivos de fabricación (CAM/CPL) del adaptador ya no se publican.

### ¿Qué pines del ESP32 usar para el UART del LiDAR? (ESP32-S3, WROVER)

- **ESP32-S3:** puerto serie por hardware 1 en GPIO17 (TX) y GPIO18 (RX).
- **ESP32-WROVER:** GPIO16 y GPIO17 están reservados para la PSRAM. Mueve TX/RX del LiDAR a
  GPIO32/33.

Si el LiDAR se apaga antes de alcanzar la velocidad (un error de RPM del motor), aumenta
`scan_rpm_err_thresh` para darle tiempo de acelerar.

## B.8 Mapeo y navegación

### Prepara primero el lugar

- Tapa (con cartón, por ejemplo) los objetos que el LiDAR no puede detectar: objetos negros (no
  reflectantes) y transparentes, objetos por debajo del plano del láser, objetos muy delgados como
  una malla fina y espaciada, espejos y objetos muy reflectantes, y objetos iluminados con luz rica
  en infrarrojo cercano (luz solar, bombillas incandescentes).
- El robot no puede pasar sobre alfombras gruesas ni umbrales de más de unos 5 mm (1/5″).
- Mantén la escena inmóvil mientras mapeas; no abras ni cierres puertas.
- Ordena el espacio y deja bastante distancia entre los obstáculos.
- Bloquea las rampas. Un piso inclinado inclina el plano del láser del LiDAR y estropea el mapa.

### Errores "Goal Failed"

El robot no encuentra una ruta segura, normalmente porque los obstáculos están demasiado juntos.
Rechaza una ruta que pase demasiado cerca de un obstáculo, aunque no lo toque.

- Asegúrate de tener un mapa limpio.
- Retira obstáculos y deja bastante espacio entre los demás.

![Un mapa limpio.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Una PC lenta también puede hacer fallar la navegación. Errores como
`Transform data too old when converting from odom to map` significan que el procesamiento de la
odometría tardó demasiado. Cierra los programas pesados o usa una PC más rápida.

La velocidad, el radio de inflado (a qué distancia se mantiene el robot de los obstáculos) y otros
ajustes están en `/ros_ws/src/makerspet_mini/config/navigation.yaml` dentro del contenedor
([en GitHub](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml)). Para
ajustarlos, busca "ROS2 Nav2 tuning"; si encuentras mejores valores, compártelos en el foro.

!!! note
    Si cambiaste el tamaño del robot (tu propio diseño), actualízalo en el `config.yaml` del
    firmware, en el URDF y posiblemente en `navigation.yaml`
    ([foro #60](https://github.com/makerspet/support/discussions/60)).

### El mapa sale torcido o deformado

Mapea despacio, tanto al avanzar en línea recta como al girar; el movimiento rápido hace que SLAM
tuerza mucho el mapa. Revisa primero los sensores con
`ros2 launch kaiaai_bringup monitor_robot.launch.py` y luego mapea conduciendo con teleoperación.
Empieza con una habitación sencilla (un obstáculo en el centro).

Si el mapa se deforma justo cuando el robot se mueve, revisa también la calibración de los encoders
(siguiente entrada).

### El mapa se deforma o el robot se sale del mapa (calibración de los encoders)

Probablemente la velocidad real de las ruedas no coincide con la ordenada, normalmente porque el
PPR (pulsos por revolución) del encoder en `config.yaml` es incorrecto.

1. Lee los valores en vivo:

        ros2 param get /pet motor.encoder.ppr

    También son útiles: `motor.left.encoder.now`, `motor.right.encoder.now`, `motor.left.rpm.now`,
    `motor.right.rpm.now`, `base.wheel.diameter` y `base.wheel.track`.

2. Cuenta los pulsos del encoder en una vuelta completa de la rueda y divide entre 4. El firmware
   multiplica por 4 el PPR configurado por los flancos de cuadratura, así que ingresa el valor 1×.
3. Configura el PPR correcto y unas Max RPM que el motor realmente pueda alcanzar, y luego vuelve a
   subir los datos del sketch.


### El escaneo o el mapa se desliza de lado cuando el robot avanza en línea recta

Si el escaneo o el mapa se desliza con el robot al avanzar en línea recta, pero los giros se ven
bien (y la odometría está calibrada), el LiDAR está montado girado respecto a su marco en el URDF.
Agrega el desfase de guiñada (yaw) correspondiente al `rpy` de la articulación del láser; para un
LiDAR montado girado 180 grados, suma 3.14 rad.

### El robot se mueve demasiado lento durante la navegación

La velocidad de navegación la fija el controlador de Nav2, no la teleoperación. En
`navigation.yaml`, sección `controller_server`, bajo `FollowPath`:

- `max_vel_x`: velocidad máxima hacia adelante en m/s (0.22 por defecto), la principal. Auméntala
  poco a poco, por ejemplo a 0.30, y pon `max_speed_xy` al mismo valor.
- `max_vel_theta`: velocidad máxima de giro en rad/s (1.0 por defecto).
- `acc_lim_x` y `acc_lim_theta`: opcionalmente, auméntalos para alcanzar antes la velocidad
  objetivo.

[`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml)
indica como límite de la tracción `max_lin_vel: 0.4` m/s y `max_ang_vel: 7.72` rad/s (para el motor
de 200 RPM, reducido al 90 %), así que mantén `max_vel_x` bastante por debajo de 0.4. A mayor
velocidad, el planificador tiene menos tiempo para reaccionar, así que aumenta los valores en pasos
pequeños y prueba.

Reinicia el launch de navegación después de editar. Para conservar el cambio, haz commit del
contenedor con la etiqueta de la imagen que usas:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### El robot hace un ruido de golpeteo

Si imprimiste las piezas en 3D, configura **Seam Position** en **Random** en tu slicer para el
rodillo, o la costura puede hacerlo golpetear. Haz lo mismo con las ruedas, o el robot puede
tambalearse un poco (apéndice D).

## B.9 Salida de referencia del Serial Monitor

### Arranque correcto: conectado al WiFi y a la PC con ROS2

Un robot que funciona, después de un reinicio (sin las líneas de la ROM de arranque):

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
Board model BDC-30P, version v1.1.0, manufacturer makerspet.com
LIDAR model LDROBOT LD14P
LIDAR RX buffer size 1024, baud rate 230400
Battery ADC attenuation 7.00, voltage 0.99V
Motor driver type IN1_IN2; motor encoder type AB_QUAD
Motor Max RPM 180.00; encoder PPR 1035.00 TPR 4140.00

Connecting to WiFi NETGEAR48 ... connected, IP 192.168.1.5
Connecting to Micro-ROS agent 192.168.1.113 ... success
Syncing time ... OK
UTC time Tue Feb 11 23:02:53 2025
micro-ROS client key 0xDD9181CC; ROS2 node /pet
Micro-ROS initialized
LiDAR info Model: LDROBOT LD14P
startLIDAR() result: OK

Telem avg 106 max 5667ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

Esto se capturó con alimentación por USB y la batería apagada; de ahí el voltaje de alrededor de 1 V
y las RPM del LiDAR en cero. Con la batería encendida, verás el voltaje de tu batería y unas RPM del
LiDAR distintas de cero (B.7).

El punto donde se detiene te dice dónde buscar:

- Se detiene en `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`: modo de configuración WiFi.
  Conéctate a `KAIA.AI` y configúralo (B.5).
- Repite `Connecting to WiFi ...`: consulta "El ESP32 no se conecta al WiFi" (B.5).
- Repite `Connecting to Micro-ROS agent ...`: consulta "El ESP32 se conecta al WiFi, pero no a la
  PC con ROS2" (B.5).

### Firmware subido, pero sin datos del sketch

El ESP32-E del kit imprime:

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

Sube los datos del sketch (capítulo 3).
