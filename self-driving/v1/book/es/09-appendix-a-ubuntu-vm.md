# Apéndice A. Ejecuta Ubuntu en una máquina virtual en Windows

Video (en inglés): [How to set up Ubuntu 22.04 on a Windows PC - using a virtual machine](https://youtu.be/q9uG86FcqVA)
{: .video-link }

!!! note "Úsalo solo si WSL2 no se instala"
    No recomiendo este método: en mi experiencia, una máquina virtual hace que ROS2 vaya lento. Usa
    WSL2 si puedes.

Aquí crearás una máquina virtual (VM) con VMware Workstation Player, gratuito para uso personal, e
instalarás Ubuntu 22.04 en ella. Después sigue con el capítulo 8 y ejecuta cada comando dentro de la
VM. Puedes mantener el Arduino IDE en Windows (capítulo 2) en lugar de instalarlo en la VM.

Necesitas unos 50 GB de espacio libre en disco y suficiente RAM para darle a la VM al menos 4 GB;
con 16 GB en la PC vas cómodo.

## Instala VMware Workstation Player

1. Descarga el instalador de VMware Workstation para Windows. Ahora es gratuito para uso personal,
   educativo y comercial, sin clave de licencia. El video usa VMware Player 17.6.3.

    !!! tip "Dónde descargarlo"
        He tenido buena experiencia descargándolo de TechSpot (busca "VMware Workstation
        TechSpot"). También puedes descargarlo directamente de Broadcom, pero eso requiere una
        cuenta de Broadcom y, en mi experiencia, es una molestia.

2. Ejecuta el instalador, acepta el acuerdo de licencia y haz clic en **Next**.
3. En **Custom Setup**, conserva la carpeta predeterminada
   (`C:\Program Files (x86)\VMware\VMware Player\`) y la casilla **Add VMware Workstation console tools
   into system PATH**. Haz clic en **Next**.

    ![Página Custom Setup.](yt:q9uG86FcqVA@0:36#crop=0.33,0.26,0.34,0.47)

4. En **User Experience Settings**, elige tus opciones de actualizaciones y de Customer Experience y
   haz clic en **Next**.

5. Conserva los accesos directos, haz clic en **Next** y luego en **Install**.

## Descarga Ubuntu 22.04

1. Mientras VMware se instala, busca "Ubuntu 22.04 download" para llegar a `releases.ubuntu.com/jammy/`
   (22.04.5 LTS cuando se grabó el video).
2. En **Desktop image**, haz clic en **64-bit PC (AMD64) desktop image**. El `.iso` ocupa varios
   gigabytes.

![Descarga la imagen de escritorio de 64 bits.](yt:q9uG86FcqVA@0:59)

!!! tip
    Descarga 22.04, no la versión más reciente. El software ROS2 del robot está preparado para 22.04.

## Crea la máquina virtual

1. Abre VMware Workstation Player y haz clic en **Create a New Virtual Machine**.

2. Selecciona **Installer disc image file (iso)**, haz clic en **Browse...** y elige el `.iso` de
   Ubuntu. VMware detecta "Ubuntu 64-bit 22.04.5" y usará Easy Install. Haz clic en **Next**.

    ![Selecciona la imagen de Ubuntu descargada.](yt:q9uG86FcqVA@1:16#crop=0.175,0.24,0.27,0.5)

3. Escribe tu nombre completo, tu nombre de usuario de Ubuntu y tu contraseña. Haz clic en **Next**.

    ![Easy Install Information.](yt:q9uG86FcqVA@1:25#crop=0.175,0.24,0.27,0.5)

4. Ponle nombre a la VM, por ejemplo `Ubuntu 22.04`, y establece **Location** fuera de OneDrive, por
   ejemplo `C:\Users\<you>\VM\Ubuntu 22.04`. Haz clic en **Next**.

    ![Ponle nombre a la VM y guárdala fuera de OneDrive.](yt:q9uG86FcqVA@1:40#crop=0.175,0.24,0.27,0.5)

    !!! warning "Mantén los archivos de la VM fuera de OneDrive"
        La ubicación predeterminada es `...\OneDrive\Documents\Virtual Machines\`. OneDrive estaría
        respaldando sin parar los enormes archivos de la VM, que cambian constantemente, y haría
        más lentos tu PC y tu red.

5. En **Specify Disk Capacity**, pongo **Maximum disk size** en `50` GB en lugar de los 20 GB
   recomendados y elijo **Store virtual disk as a single file**. El archivo crece según haga falta.
   Haz clic en **Next**.

    ![Disco de 50 GB, un solo archivo.](yt:q9uG86FcqVA@1:46#crop=0.175,0.24,0.27,0.5)

6. En **Ready to Create Virtual Machine**, haz clic en **Customize Hardware...**.
7. Ajusta **Memory** y **Processors**. Mi PC tiene 16 GB y 8 núcleos, así que le doy a la VM 8 GB
   (8192 MB) y 4 núcleos. Usa al menos 4 GB. Haz clic en **Close**.

    ![8 GB de memoria y 4 núcleos de procesador.](yt:q9uG86FcqVA@1:58#crop=0.075,0.08,0.47,0.83)

8. Deja marcada **Power on this virtual machine after creation** y haz clic en **Finish**.

    ![Resumen: disco de 50 GB, 8192 MB de memoria, 4 núcleos de CPU.](yt:q9uG86FcqVA@2:01#crop=0.175,0.24,0.27,0.5)

## Instala Ubuntu en la VM

La VM arranca en el instalador de Ubuntu.

1. Elige la distribución de tu teclado y haz clic en **Continue**.
2. Sigue las indicaciones del instalador. Sus valores predeterminados funcionan; el disco que borra
   es el disco virtual de la VM, no tu unidad de Windows.
3. Cuando aparezca **Installation Complete**, haz clic en **Restart Now** e inicia sesión.

!!! warning
    Si Ubuntu ofrece actualizar a 24.04, recházalo. El software del robot de este libro necesita
    22.04.

## Quita el hardware innecesario y configura la red

1. Apaga la VM: menú del sistema (arriba a la derecha) > **Power Off / Log Out** > **Power Off...**.
2. Si VMware muestra un aviso de **Removable Devices**, haz clic en **OK**. Cada dispositivo USB se
   conecta a Windows o a la VM, no a ambos.

3. En VMware Workstation Player, haz clic derecho en tu VM `Ubuntu 22.04` y elige **Settings...**.

    ![Abre la configuración de la VM.](yt:q9uG86FcqVA@4:30#crop=0.045,0.085,0.46,0.7)

4. Selecciona y quita con **Remove** lo que dejó Easy Install: las dos unidades **CD/DVD (SATA)** (el
   `.iso` de Ubuntu y `autoinst.iso`) y el **Floppy** (`autoinst.flp`).

    ![Quita las unidades de CD/DVD y el disquete.](yt:q9uG86FcqVA@4:42#crop=0.04,0.01,0.48,0.85)

5. Para que la VM sea accesible desde tu red local, selecciona **Network Adapter** y cambia
   **Network connection** de **NAT** a **Bridged: Connected directly to the physical network**.
   Deja marcada **Replicate physical network connection state**.

    ![Pon la conexión de red en Bridged.](yt:q9uG86FcqVA@4:52#crop=0.04,0.01,0.48,0.85)

    !!! tip "¿Por qué Bridged?"
        Con NAT, la VM se oculta detrás de la dirección IP de tu PC. Bridged le da su propia
        dirección en tu red, como si fuera otra computadora.

6. Haz clic en **Configure Adapters** y marca solo el adaptador físico que usas. Mi PC está en Wi-Fi,
   así que dejo solo **Realtek 8822CE Wireless LAN 802.11ac PCI-E NIC**. Tus nombres serán distintos.
   Haz clic en **OK**.

    ![Puente solo con el adaptador Wi-Fi.](yt:q9uG86FcqVA@5:02#crop=0.045,0.045,0.2,0.29)

7. Haz clic en **OK** e inicia la VM.

## Instala el software del robot y conecta los dispositivos USB

Sigue con el capítulo 8 para instalar Arduino, Docker y ROS2, y ejecuta cada comando dentro de la VM.

Cuando conectas un dispositivo USB, como la placa ESP32 del robot, VMware pregunta si conectarlo a
Windows (el host) o a la VM.

![Conecta el puente USB a UART CP2102 del ESP32 al host o a la VM.](yt:q9uG86FcqVA@5:26#crop=0.355,0.365,0.29,0.28)

- **Connect to the host** si el Arduino IDE se ejecuta en Windows.
- **Connect to a virtual machine** (`Ubuntu 22.04`) si el Arduino IDE se ejecuta en la VM.

No marques **Remember my choice and do not ask again** hasta que estés seguro.
