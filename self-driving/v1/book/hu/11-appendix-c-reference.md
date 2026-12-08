# C függelék. Gyorsreferencia

## A robotszoftver indítása

**Windows (PowerShell).** Előbb indítsd el a Docker Desktopot és az X-szervert (XLaunch, 0-s
megjelenítőszám).

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu (terminál).**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**Újabb shell megnyitása a futó konténerben** (Ubuntun írd elé: `sudo`):

```
docker exec -it makerspet bash
```

**Még futó konténer leállítása** (például ha `exit` nélkül zártál be egy ablakot):

```
docker container stop makerspet
```

**A konténerben végzett módosítások megtartása:**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## ROS 2-parancsok (a konténeren belül)

| Feladat | Parancs |
|---|---|
| Csatlakozás a fizikai robothoz | `ros2 launch kaiaai_bringup physical.launch.py` |
| Vezetés billentyűzettel | `ros2 run kaiaai_teleop teleop_keyboard` |
| A LiDAR-szken megjelenítése RViz-ben | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| Térképezés vezetés közben (SLAM + Nav2) | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| Automatikus felfedezés | `ros2 launch explore_lite explore.launch.py` |
| A térkép mentése | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| Navigáció mentett térképen | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| A szimuláció indítása (Gazebo) | `ros2 launch kaiaai_gazebo world.launch.py` |
| Térképezés szimulációban | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| Robotparaméter lekérdezése | `ros2 param get /pet motor.encoder.ppr` |

További parancsokat a [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) oldalon lévő
parancsösszefoglalókban találsz; a konténer induláskor kiírja ezt a linket.

## Távirányító billentyűk

| Billentyű | Művelet |
|---|---|
| `w` / `x` | Előremeneti sebesség növelése / csökkentése (tolatáshoz nyomd tovább az `x`-et) |
| `a` / `d` | Gyorsabb fordulás balra / jobbra |
| `s` | Fordulás leállítása, egyenesen tovább |
| `Space` | Megállás |
| `Ctrl-C` | Kilépés |

## Az ESP32 aktivitásjelző LED-je

| LED | Jelentés |
|---|---|
| Folyamatosan világít | WiFi-konfigurációs (AP) mód: csatlakozz a `KAIA.AI` hálózathoz, és nyisd meg böngészőben a http://192.168.4.1 címet |
| Lassan villog, másodpercenként egyszer | Csatlakozás a WiFi-hez |
| Nagyon lassan villog, 20 másodpercenként egyszer | Csatlakozott a WiFi-hez, csatlakozik a ROS 2-t futtató PC-hez |
| Gyorsan villog | Csatlakozott a ROS 2-t futtató PC-hez |

**A WiFi-beállítások visszaállítása:** nyomd meg és engedd fel az ESP32 reset (EN) gombját, majd
egy másodpercen belül nyomd meg és tartsd lenyomva a BOOT gombot, amíg a LED folyamatosan nem
világít. Engedd fel a BOOT gombot; az ESP32 WiFi-konfigurációs módban indul újra.

## A könyvben használt verziók

| Elem | Verzió |
|---|---|
| Arduino IDE | 1.8.19 (ajánlott) vagy 2.x |
| ESP32 panelcsomag (esp32 by Espressif) | 2.0.17; kerüld a 2.0.15-öt és a 3.x-et |
| Robot-firmware | Kaia.ai 0.8.x (`-iron`) |
| ROS 2 | Iron, Docker-image: `kaiaai/kaiaai:iron` (Jazzy: `kaiaai/kaiaai:jazzy`) |
| A PC operációs rendszere | Windows 10/11 WSL2-vel, vagy Ubuntu 22.04 |

## Linkek

**Útmutatók és segítség**

- A videókurzus lejátszási listája: [youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- Naprakész összeszerelési útmutató és GYIK: [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- Szimulációs oktatóanyag: [makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- Támogatási fórum: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord: [discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**Szoftverek és konfiguráció**

- Robot-firmware: [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- ROS 2-csomagok és parancsösszefoglalók: [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- Robotmodell, navigációs és távirányítási beállítások: [github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- Alapértelmezett `config.yaml` (BDC-30P): [github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- A konfigurációs fájl leírása: [blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- Natív telepítőszkriptek (Docker nélkül): [github.com/kaiaai/install](https://github.com/kaiaai/install)

**Más LiDAR-ok**

- [YDLIDAR X3, X3PRO, X2, X2L, X4 és SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A, 2B és 2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**3D-nyomtatás**

Nyomtatási fájlok és a Fusion 360-modell: a
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/) oldal „Download
Files for 3D Printing” szakasza. Lásd a D függeléket.
