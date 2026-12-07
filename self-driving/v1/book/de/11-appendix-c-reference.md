# Anhang C. Kurzreferenz

## Die Robotersoftware starten

**Windows (PowerShell).** Starte zuerst Docker Desktop und den X-Server (XLaunch, Display-Nummer 0).

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu (Terminal).**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**Eine weitere Shell im laufenden Container öffnen** (unter Ubuntu mit vorangestelltem `sudo`):

```
docker exec -it makerspet bash
```

**Einen Container stoppen, der noch läuft** (z. B. nachdem du ein Fenster ohne `exit` geschlossen hast):

```
docker container stop makerspet
```

**Änderungen behalten, die du im Container gemacht hast:**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## ROS-2-Befehle (im Container)

| Aufgabe | Befehl |
|---|---|
| Mit dem echten Roboter verbinden | `ros2 launch kaiaai_bringup physical.launch.py` |
| Mit der Tastatur steuern | `ros2 run kaiaai_teleop teleop_keyboard` |
| LiDAR-Scan in RViz anzeigen | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| Beim Fahren kartieren (SLAM + Nav2) | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| Automatisch erkunden | `ros2 launch explore_lite explore.launch.py` |
| Karte speichern | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| Auf einer gespeicherten Karte navigieren | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| Simulation starten (Gazebo) | `ros2 launch kaiaai_gazebo world.launch.py` |
| In der Simulation kartieren | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| Einen Roboterparameter auslesen | `ros2 param get /pet motor.encoder.ppr` |

Weitere Befehle stehen in den Befehlsübersichten (Cheat Sheets) unter
[github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai); der Container zeigt diesen Link beim Start an.

## Tasten für die Fernsteuerung

| Taste | Aktion |
|---|---|
| `w` / `x` | Vorwärtsgeschwindigkeit erhöhen / verringern (halte `x` weiter gedrückt, um rückwärts zu fahren) |
| `a` / `d` | Schneller nach links / rechts drehen |
| `s` | Drehen beenden, geradeaus weiterfahren |
| `Space` | Anhalten |
| `Ctrl-C` | Beenden |

## Aktivitäts-LED des ESP32

| LED | Bedeutung |
|---|---|
| Leuchtet dauerhaft | WLAN-Konfigurationsmodus (AP): Verbinde dich mit dem Netz `KAIA.AI` und öffne http://192.168.4.1 im Browser |
| Langsames Blinken, einmal pro Sekunde | Verbindet sich mit dem WLAN |
| Sehr langsames Blinken, einmal alle 20 Sekunden | Mit dem WLAN verbunden, verbindet sich mit dem ROS-2-PC |
| Schnelles Blinken | Mit dem ROS-2-PC verbunden |

**WLAN-Einstellungen zurücksetzen:** Drücke kurz die Reset-Taste (EN) des ESP32 und halte dann
innerhalb einer Sekunde BOOT gedrückt, bis die LED dauerhaft leuchtet. Lass BOOT los; der ESP32
startet im WLAN-Konfigurationsmodus neu.

## In diesem Buch verwendete Versionen

| Komponente | Version |
|---|---|
| Arduino IDE | 1.8.19 (empfohlen) oder 2.x |
| ESP32-Board-Paket (esp32 by Espressif) | 2.0.17; meide 2.0.15 und 3.x |
| Roboter-Firmware | Kaia.ai 0.8.x (`-iron`) |
| ROS 2 | Iron, Docker-Image `kaiaai/kaiaai:iron` (Jazzy: `kaiaai/kaiaai:jazzy`) |
| PC-Betriebssystem | Windows 10/11 mit WSL2 oder Ubuntu 22.04 |

## Links

**Anleitungen und Hilfe**

- Playlist des Videokurses: [youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- Aktuelle Bauanleitung und FAQ: [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- Simulations-Tutorial: [makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- Support-Forum: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord: [discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**Software und Konfiguration**

- Roboter-Firmware: [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- ROS-2-Pakete und Befehlsübersichten: [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- Robotermodell, Navigations- und Fernsteuerungseinstellungen: [github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- Standard-`config.yaml` (BDC-30P): [github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- Referenz der Konfigurationsdatei: [blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- Skripte für die native Installation (ohne Docker): [github.com/kaiaai/install](https://github.com/kaiaai/install)

**Andere LiDARs**

- [YDLIDAR X3, X3PRO, X2, X2L, X4 und SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A, 2B und 2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**3D-Druck**

Druckdateien und das Fusion-360-Modell: Abschnitt "Download Files for 3D Printing" auf
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Siehe Anhang D.
