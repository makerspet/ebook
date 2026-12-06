# Apéndice C. Referencia rápida

## Inicia el software del robot

**Windows (PowerShell).** Primero inicia Docker Desktop y el servidor X (XLaunch, número de pantalla 0).

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu (terminal).**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**Abre otra terminal en el contenedor en ejecución** (en Ubuntu, antepón `sudo`):

```
docker exec -it makerspet bash
```

**Detén un contenedor que sigue en ejecución** (por ejemplo, después de cerrar una ventana sin `exit`):

```
docker container stop makerspet
```

**Conserva los cambios que hiciste dentro del contenedor:**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## Comandos de ROS 2 (dentro del contenedor)

| Tarea | Comando |
|---|---|
| Conectarse al robot físico | `ros2 launch kaiaai_bringup physical.launch.py` |
| Conducir con el teclado | `ros2 run kaiaai_teleop teleop_keyboard` |
| Ver el escaneo del LiDAR en RViz | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| Mapear mientras conduces (SLAM + Nav2) | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| Explorar automáticamente | `ros2 launch explore_lite explore.launch.py` |
| Guardar el mapa | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| Navegar en un mapa guardado | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| Iniciar la simulación (Gazebo) | `ros2 launch kaiaai_gazebo world.launch.py` |
| Mapear en simulación | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| Leer un parámetro del robot | `ros2 param get /pet motor.encoder.ppr` |

Hay más comandos en las hojas de referencia de comandos en
[github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai); el contenedor muestra este enlace al iniciar.

## Teclas de teleoperación

| Tecla | Acción |
|---|---|
| `w` / `x` | Aumentar / reducir la velocidad hacia adelante (sigue presionando `x` para ir en reversa) |
| `a` / `d` | Girar más rápido a la izquierda / derecha |
| `s` | Dejar de girar y seguir recto |
| `Space` | Detenerse |
| `Ctrl-C` | Salir |

## LED de actividad del ESP32

| LED | Significado |
|---|---|
| Encendido fijo | Modo de configuración WiFi (AP): conéctate a la red `KAIA.AI` y abre http://192.168.4.1 en el navegador |
| Parpadeo lento, una vez por segundo | Conectándose a WiFi |
| Parpadeo muy lento, una vez cada 20 segundos | Conectado a WiFi, conectándose a la PC con ROS 2 |
| Parpadeo rápido | Conectado a la PC con ROS 2 |

**Restablece la configuración WiFi:** presiona y suelta el botón de reinicio (EN) del ESP32 y, en
menos de un segundo, mantén presionado BOOT hasta que el LED quede encendido fijo. Suelta BOOT; el
ESP32 se reinicia en modo de configuración WiFi.

## Versiones usadas en este libro

| Elemento | Versión |
|---|---|
| Arduino IDE | 1.8.19 (recomendada) o 2.x |
| Paquete de placas ESP32 (esp32 by Espressif) | 2.0.17; evita 2.0.15 y 3.x |
| Firmware del robot | Kaia.ai 0.8.x (`-iron`) |
| ROS 2 | Iron, imagen de Docker `kaiaai/kaiaai:iron` (Jazzy: `kaiaai/kaiaai:jazzy`) |
| Sistema operativo de la PC | Windows 10/11 con WSL2, o Ubuntu 22.04 |

## Enlaces

**Instrucciones y ayuda**

- Lista de reproducción del curso en video: [youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- Guía de montaje actualizada y preguntas frecuentes: [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- Tutorial de simulación: [makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- Foro de soporte: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord: [discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**Software y configuración**

- Firmware del robot: [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- Paquetes de ROS 2 y hojas de referencia de comandos: [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- Modelo del robot y ajustes de navegación y teleoperación: [github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- `config.yaml` predeterminado (BDC-30P): [github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- Referencia del archivo de configuración: [blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- Scripts de instalación nativa (sin Docker): [github.com/kaiaai/install](https://github.com/kaiaai/install)

**Otros LiDAR**

- [YDLIDAR X3, X3PRO, X2, X2L, X4 y SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A, 2B y 2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**Impresión 3D**

Archivos de impresión y el modelo de Fusion 360: la sección "Download Files for 3D Printing" de
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Consulta el apéndice D.
