# Bijlage C. Beknopt naslagwerk

## De robotsoftware starten

**Windows (PowerShell).** Start eerst Docker Desktop en de X-server (XLaunch, displaynummer 0).

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu (terminal).**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**Nog een shell openen in de draaiende container** (zet er op Ubuntu `sudo` voor):

```
docker exec -it makerspet bash
```

**Een container stoppen die nog draait** (bijvoorbeeld nadat je een venster hebt gesloten zonder `exit`):

```
docker container stop makerspet
```

**Wijzigingen bewaren die je in de container hebt gemaakt:**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## ROS 2-commando's (in de container)

| Taak | Commando |
|---|---|
| Verbinden met de fysieke robot | `ros2 launch kaiaai_bringup physical.launch.py` |
| Rijden met het toetsenbord | `ros2 run kaiaai_teleop teleop_keyboard` |
| De LiDAR-scan bekijken in RViz | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| In kaart brengen tijdens het rijden (SLAM + Nav2) | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| Automatisch verkennen | `ros2 launch explore_lite explore.launch.py` |
| De kaart opslaan | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| Navigeren op een opgeslagen kaart | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| De simulatie starten (Gazebo) | `ros2 launch kaiaai_gazebo world.launch.py` |
| In kaart brengen in de simulatie | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| Een robotparameter uitlezen | `ros2 param get /pet motor.encoder.ppr` |

Meer commando's staan in de spiekbriefjes met commando's op
[github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai); de container toont deze link bij het starten.

## Toetsen voor teleoperatie

| Toets | Actie |
|---|---|
| `w` / `x` | Snelheid vooruit verhogen / verlagen (blijf op `x` drukken om achteruit te rijden) |
| `a` / `d` | Sneller naar links / rechts draaien |
| `s` | Stoppen met draaien, rechtdoor blijven rijden |
| `Space` | Stoppen |
| `Ctrl-C` | Afsluiten |

## Activiteits-LED van de ESP32

| LED | Betekenis |
|---|---|
| Brandt continu | Wifi-configuratiemodus (AP): maak verbinding met het netwerk `KAIA.AI` en ga in de browser naar http://192.168.4.1 |
| Knippert langzaam, één keer per seconde | Maakt verbinding met wifi |
| Knippert heel langzaam, één keer per 20 seconden | Verbonden met wifi, maakt verbinding met de ROS 2-pc |
| Knippert snel | Verbonden met de ROS 2-pc |

**De wifi-instellingen resetten:** druk de resetknop (EN) van de ESP32 in en laat hem los; houd dan
binnen één seconde BOOT ingedrukt tot de LED continu brandt. Laat BOOT los; de ESP32 start opnieuw
op in de wifi-configuratiemodus.

## Versies in dit boek

| Onderdeel | Versie |
|---|---|
| Arduino IDE | 1.8.19 (aanbevolen) of 2.x |
| ESP32-boardpakket (esp32 by Espressif) | 2.0.17; vermijd 2.0.15 en 3.x |
| Robotfirmware | Kaia.ai 0.8.x (`-iron`) |
| ROS 2 | Iron, Docker-image `kaiaai/kaiaai:iron` (Jazzy: `kaiaai/kaiaai:jazzy`) |
| Besturingssysteem van de pc | Windows 10/11 met WSL2, of Ubuntu 22.04 |

## Links

**Handleidingen en hulp**

- Afspeellijst van de videocursus: [youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- Actuele bouwhandleiding en veelgestelde vragen: [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- Tutorial voor de simulatie: [makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- Supportforum: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord: [discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**Software en configuratie**

- Robotfirmware: [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- ROS 2-pakketten en spiekbriefjes met commando's: [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- Robotmodel en instellingen voor navigatie en teleoperatie: [github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- Standaard-`config.yaml` (BDC-30P): [github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- Naslag voor het configuratiebestand: [blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- Native installatiescripts (zonder Docker): [github.com/kaiaai/install](https://github.com/kaiaai/install)

**Andere LiDAR's**

- [YDLIDAR X3, X3PRO, X2, X2L, X4 en SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A, 2B en 2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**3D-printen**

Printbestanden en het Fusion 360-model: de sectie "Download Files for 3D Printing" op
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Zie bijlage D.
