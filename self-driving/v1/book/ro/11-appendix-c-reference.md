# Anexa C. Referință rapidă

## Porniți software-ul robotului

**Windows (PowerShell).** Porniți mai întâi Docker Desktop și serverul X (XLaunch, numărul de afișaj 0).

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu (terminal).**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**Deschideți încă un shell în containerul care rulează** (pe Ubuntu, adăugați `sudo` în față):

```
docker exec -it makerspet bash
```

**Opriți un container care încă rulează** (de exemplu, după ce ați închis o fereastră fără `exit`):

```
docker container stop makerspet
```

**Păstrați modificările făcute în container:**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## Comenzi ROS 2 (în container)

| Sarcină | Comandă |
|---|---|
| Conectare la robotul fizic | `ros2 launch kaiaai_bringup physical.launch.py` |
| Conducere de la tastatură | `ros2 run kaiaai_teleop teleop_keyboard` |
| Vizualizarea scanării LiDAR în RViz | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| Cartografiere în timpul conducerii (SLAM + Nav2) | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| Explorare automată | `ros2 launch explore_lite explore.launch.py` |
| Salvarea hărții | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| Navigare pe o hartă salvată | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| Pornirea simulării (Gazebo) | `ros2 launch kaiaai_gazebo world.launch.py` |
| Cartografiere în simulare | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| Citirea unui parametru al robotului | `ros2 param get /pet motor.encoder.ppr` |

Mai multe comenzi găsiți în fișele cu comenzi de la
[github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai); containerul afișează acest link la pornire.

## Tastele de teleoperare

| Tastă | Acțiune |
|---|---|
| `w` / `x` | Crește / scade viteza înainte (apăsați în continuare `x` pentru a merge înapoi) |
| `a` / `d` | Viraj mai rapid la stânga / la dreapta |
| `s` | Oprește virajul, continuă drept înainte |
| `Space` | Oprire |
| `Ctrl-C` | Ieșire |

## LED-ul de activitate al ESP32

| LED | Semnificație |
|---|---|
| Aprins continuu | Mod de configurare WiFi (AP): conectați-vă la rețeaua `KAIA.AI` și deschideți în browser http://192.168.4.1 |
| Clipire lentă, o dată pe secundă | Se conectează la WiFi |
| Clipire foarte lentă, o dată la 20 de secunde | Conectat la WiFi, se conectează la PC-ul cu ROS 2 |
| Clipire rapidă | Conectat la PC-ul cu ROS 2 |

**Resetați setările WiFi:** apăsați și eliberați butonul de reset (EN) al ESP32-ului, apoi, în
decurs de o secundă, apăsați și țineți apăsat BOOT până când LED-ul rămâne aprins continuu.
Eliberați BOOT; ESP32-ul repornește în modul de configurare WiFi.

## Versiunile folosite în această carte

| Element | Versiune |
|---|---|
| Arduino IDE | 1.8.19 (recomandat) sau 2.x |
| Pachetul de plăci ESP32 (esp32 by Espressif) | 2.0.17; evitați 2.0.15 și 3.x |
| Firmware-ul robotului | Kaia.ai 0.8.x (`-iron`) |
| ROS 2 | Iron, imaginea Docker `kaiaai/kaiaai:iron` (Jazzy: `kaiaai/kaiaai:jazzy`) |
| Sistemul de operare al PC-ului | Windows 10/11 cu WSL2 sau Ubuntu 22.04 |

## Linkuri

**Instrucțiuni și ajutor**

- Lista de redare a cursului video: [youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- Ghidul de asamblare actualizat și întrebări frecvente: [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- Tutorial de simulare: [makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- Forum de suport: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord: [discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**Software și configurare**

- Firmware-ul robotului: [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- Pachetele ROS 2 și fișele cu comenzi: [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- Modelul robotului, setările de navigare și de teleoperare: [github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- Fișierul `config.yaml` implicit (BDC-30P): [github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- Referința fișierului de configurare: [blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- Scripturi de instalare nativă (fără Docker): [github.com/kaiaai/install](https://github.com/kaiaai/install)

**Alte LiDAR-uri**

- [YDLIDAR X3, X3PRO, X2, X2L, X4 și SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A, 2B și 2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**Imprimare 3D**

Fișierele de imprimare și modelul Fusion 360: secțiunea „Download Files for 3D Printing” de la
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Vezi anexa D.
