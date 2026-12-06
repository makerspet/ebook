# 2. Instala el software en una PC con Windows

Video (en inglés): [Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

Este capítulo tiene dos partes. Primero, instala el Arduino IDE con el toolchain del ESP32 y el
firmware del robot, y comprueba que el firmware compila. Después, instala lo que corre en la PC y
controla el robot: ROS2 funciona en Linux, así que agregas WSL2, Docker Desktop, un servidor X (para
ver los programas gráficos de Linux) y PowerShell, y luego descargas la imagen del software del robot.

Necesitas una PC con Windows 10 (o posterior), al menos 8 GB de RAM y conexión a internet, pero no
el robot. Prepárate para descargas grandes y un par de reinicios.

!!! note
    En Ubuntu Linux, pasa directamente al capítulo 8. Si solo quieres la simulación (capítulo 6),
    omite la parte de Arduino: instala WSL2, Docker Desktop, el servidor X y PowerShell, y descarga
    la imagen de Docker.

!!! tip "¿Qué Arduino IDE usar?"
    Funcionan tanto Arduino IDE 2.x como 1.8.19. Recomiendo la **1.8.19**: es probada y confiable, y
    ya no cambia, así que no te sorprenderá, mientras que la 2.x me ha dado algunos dolores de cabeza.
    Este capítulo cubre primero la 2.x y luego la [1.8.19](#if-you-prefer-arduino-ide-1-8-19).

## Instala Arduino IDE 2

1. En arduino.cc, abre **Software** y, en **Arduino IDE 2.x**, descarga la primera opción de
   **Windows** (Win 10 y posteriores, 64 bits). En el video se usó Arduino IDE 2.3.4.
   ![Opciones de descarga de Arduino IDE 2.](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. Ejecuta el instalador, acepta las opciones predeterminadas y abre el IDE. Si el Firewall de
   Windows pregunta, haz clic en **Allow**.

## Agrega el toolchain ESP32 de Espressif

El cerebro del robot es un ESP32, así que el IDE necesita el compilador y el SDK de Espressif para
ESP32.

1. Ve a **File → Preferences**. En **Additional boards manager URLs**, pega esta URL y haz clic en
   **OK**:

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences: pega la URL de Espressif y haz clic en OK.](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. Ve a **Tools → Board → Boards Manager** (gestor de placas).
3. Busca `Espressif`. En **esp32 by Espressif Systems**, selecciona la versión **2.0.17**, no la más
   reciente, y haz clic en **INSTALL**. Luego cierra el IDE.
   ![Selecciona la versión 2.0.17.](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "Desde que se grabó el video"
    Quédate con el paquete de placas ESP32 **2.0.17**:

    - No la **2.0.15**: su HardwareSerial está roto, así que el firmware compila pero el LiDAR no
      devuelve datos. La 2.0.16 o posterior funciona; se recomienda la 2.0.17.
    - No la **3.x**: eliminó `ledcAttachPin`/`ledcSetup`, que el firmware usa.

## Descarga el proyecto del firmware del robot {: #download-the-robot-firmware-project }

1. Entra a [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) y haz clic en
   **Releases**.
   ![El repositorio kaiaai/firmware; Releases está a la derecha.](yt:IOQBNl0O_tI@1:34)
2. En la versión más reciente, despliega **Assets** y descarga **Source code (zip)**.
   ![Descarga Source code (zip).](yt:IOQBNl0O_tI@1:38)
3. Abre el ZIP (`firmware-0.8.6.zip` al momento de escribir esto) y entra a su carpeta `firmware-*`.
   Contiene `.arduinoIDE`, `kaiaai-esp32`, `libraries`, `tools` y algunos archivos.
   ![Dentro de la carpeta firmware-*.](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. Copia **todo** lo que hay en esa carpeta a tu carpeta de sketches de Arduino, normalmente
   `Documents\Arduino`. Así se instalan el proyecto del firmware y las versiones probadas de las
   bibliotecas que necesita.
   ![Copia todo a tu carpeta de sketches.](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    Tu carpeta de sketches aparece como **Sketchbook location** en **File → Preferences**. Si usas
    OneDrive, puede estar dentro de OneDrive, como en el video.

## Instala el plugin del Arduino IDE

El plugin `arduino-spiffs-upload` sube más adelante los archivos de configuración del robot al ESP32.

1. En el ZIP, entra a `.arduinoIDE` y luego a `plugins`.
2. Copia todo su contenido a la carpeta de plugins de tu Arduino IDE (créala si no existe):

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    Reemplaza `YourUserName` por tu nombre de usuario de Windows.

    ![Copia arduino-spiffs-upload-1.1.5.vsix a tu carpeta .arduinoIDE\plugins.](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## Compila el firmware

1. Abre el Arduino IDE. Si ofrece actualizar bibliotecas o placas, haz clic en **LATER**. Las
   versiones más nuevas pueden romper la compilación.
   ![Haz clic en LATER cuando ofrezca actualizaciones.](yt:IOQBNl0O_tI@2:20)
2. Ve a **File → Open** y abre el sketch `kaiaai-esp32` desde tu carpeta de sketches.
3. Haz clic en el selector de placa, elige **Select other board and port**, busca `doit`, selecciona
   **DOIT ESP32 DEVKIT V1** y haz clic en **OK**. Para compilar no hace falta un puerto.
   ![Selecciona DOIT ESP32 DEVKIT V1.](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. Haz clic en **Verify** (la marca de verificación). Compilar puede tardar unos minutos y debe
   terminar sin errores y con un resumen del uso de memoria.
   ![El firmware compiló.](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "Desde que se grabó el video"
    El Library Manager de Arduino IDE 2.x puede reemplazar sin avisar las bibliotecas incluidas
    `MotorController` y `PID` por bibliotecas del mismo nombre de otros autores, lo que causa errores
    como `use of deleted function MotorController()` o `ledcAttachPin was not declared`. Evítalo
    renombrando las bibliotecas de kaiaai en `Documents\Arduino\libraries` (por ejemplo, a
    `MotorController_kaia`).

!!! tip "Error de compilación: `#error This code runs on ESP32`"
    No hay ninguna placa ESP32 seleccionada. Selecciónala como en el paso 3. Si no aparece ninguna
    placa ESP32, primero agrega el toolchain de Espressif.

## Si prefieres Arduino IDE 1.8.19 {: #if-you-prefer-arduino-ide-1-8-19 }

Usa esto en lugar del IDE 2; si no, pasa a [Instala WSL2 de Windows](#install-windows-wsl2).

1. En **Software** de arduino.cc, en **Legacy IDE (1.8.X)**, descarga **Arduino IDE 1.8.19** para
   Windows (Win 7 y posteriores). Instálalo y ábrelo.
   ![Arduino IDE 1.8.19 en la sección Legacy IDE.](yt:IOQBNl0O_tI@2:56)
2. En **File → Preferences**, pega la misma URL de Espressif en **Additional Boards Manager URLs**.
   En **Tools → Board → Boards Manager**, busca `esp32`, selecciona la versión **2.0.17** de
   **esp32 by Espressif Systems** y haz clic en **Install**.

<div class="pair" markdown="1">
![File → Preferences en el IDE 1.8.19.](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager: esp32 2.0.17.](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. Copia el proyecto del firmware a `Documents\Arduino` como en
   [Descarga el proyecto del firmware del robot](#download-the-robot-firmware-project). Con el IDE
   1.8.19, la carpeta `tools` copiada agrega **Tools → ESP32 Sketch Data Upload**; omite el paso del
   plugin.
4. Ve a **File → Open** y abre `Documents\Arduino\kaiaai-esp32`.
5. Ve a **Tools → Board → ESP32 Arduino** y selecciona **ESP32 Dev Module**.
   ![Selecciona ESP32 Dev Module.](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. Haz clic en **Verify**. Puede tardar unos minutos y debe terminar sin errores.
   ![Compilando en Arduino IDE 1.8.19.](yt:IOQBNl0O_tI@4:16)

## Instala WSL2 de Windows {: #install-windows-wsl2 }

ROS2, el software que controla el robot, funciona en Linux. WSL2 (Windows Subsystem for Linux)
ejecuta Linux en tu PC con Windows.

1. Haz clic en **Start**, escribe `cmd` y, en **Command Prompt**, elige **Run as administrator**.
   ![Ejecuta Command Prompt como administrador.](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. Ejecuta este comando y espera hasta que indique que terminó con éxito:

    ```
    wsl --install --no-distribution
    ```

    ![WSL2 instalado; reinicia para terminar.](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. Reinicia tu PC.

!!! update "Desde que se grabó el video"
    Si WSL2 no se instala, sigue las instrucciones de instalación y solución de problemas de WSL de
    Microsoft en learn.microsoft.com. Como último recurso, ejecuta Ubuntu en una máquina virtual
    (apéndice A), aunque en mi experiencia eso hace que ROS2 vaya lento.

## Instala Docker Desktop

Docker instala y ejecuta de una sola vez una gran colección de software de robótica.

1. Ve a docs.docker.com/desktop/install/windows-install/ y descarga
   **Docker Desktop for Windows - x86_64** (para una PC típica con Intel o AMD).
   ![Descarga el instalador x86_64.](yt:IOQBNl0O_tI@4:54)
2. Ejecuta `Docker Desktop Installer.exe`, deja marcada **Add shortcut to desktop** y haz clic en
   **OK**.
3. En **Installation succeeded**, haz clic en **Close and restart**.
   ![Haz clic en Close and restart.](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    Docker Desktop es gratuito para uso personal; el uso comercial en empresas grandes requiere una
    suscripción de pago.

## Instala el servidor X

El servidor X muestra en tu escritorio de Windows la interfaz gráfica del software del robot en
Linux, como la vista del mapa. En el video se usa VcXsrv.

1. Entra a [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/) y haz clic
   en **Download**.
   ![Descarga VcXsrv desde SourceForge.](yt:IOQBNl0O_tI@5:34)
2. Ejecuta el instalador de `vcxsrv` con los componentes y la carpeta predeterminados.

## Abre Docker Desktop y el servidor X

1. Abre **Docker Desktop** desde su ícono en el escritorio. No necesitas una cuenta: haz clic en
   **Skip** en la pantalla de inicio de sesión y en la encuesta. Cuando Docker Engine haya arrancado,
   cierra la ventana; el motor sigue funcionando.

![Docker Engine arrancando.](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. Abre **XLaunch** desde tu escritorio. En **Display settings**, pon **Display number** en `0`
   (cero), deja **Multiple windows** y haz clic en **Next**. Acepta el resto de las opciones
   predeterminadas y haz clic en **Finish**.
   ![Pon Display number en 0.](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    Abre el servidor X después de cada reinicio de la PC, antes de iniciar cualquier interfaz gráfica
    del robot. Si RViz u otra interfaz gráfica de ROS2 muestra `could not connect to display`, el
    servidor X no está funcionando.

## Instala PowerShell

Escribirás los comandos de Docker del robot en PowerShell.

1. Entra a [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell) y haz clic
   en **Releases**.
   ![Abre las versiones de PowerShell.](yt:IOQBNl0O_tI@6:22)
2. En **Assets** de la versión más reciente, descarga `PowerShell-<version>-win-x64.exe` (en el
   video, `PowerShell-7.5.0-win-x64.exe`).
   ![Descarga el archivo win-x64.exe.](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. Ejecuta el instalador.
4. Haz clic en **Start**, escribe `powershell` y abre **PowerShell 7 (x64)**. Ánclalo a la barra de
   tareas.
   ![PowerShell 7 (x64), no el antiguo Windows PowerShell.](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## Descarga la imagen del software del robot

1. Asegúrate de que Docker Desktop esté funcionando.
2. En PowerShell, escribe:

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![docker pull en PowerShell.](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. La imagen es grande. Al terminar, PowerShell muestra
   `Status: Downloaded newer image for kaiaai/kaiaai:iron`.
   ![La imagen se descargó.](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "`docker pull` falla con `error during connect`"
    Un error como este:

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    significa que el motor de Docker no está funcionando. Abre Docker Desktop, espera a que arranque
    el motor y vuelve a intentarlo.

!!! update "Desde que se grabó el video"
    También hay una imagen de ROS2 Jazzy, `kaiaai/kaiaai:jazzy`. Este libro usa la imagen Iron,
    `kaiaai/kaiaai:iron`.

El software está instalado. A continuación, subirás el firmware y harás la puesta en marcha del robot.
