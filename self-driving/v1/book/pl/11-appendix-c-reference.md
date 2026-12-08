# Dodatek C. Ściąga

## Uruchom oprogramowanie robota

**Windows (PowerShell).** Najpierw uruchom Docker Desktop i serwer X (XLaunch, numer ekranu 0).

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu (terminal).**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**Otwórz kolejną powłokę w działającym kontenerze** (w Ubuntu dodaj na początku `sudo`):

```
docker exec -it makerspet bash
```

**Zatrzymaj kontener, który nadal działa** (np. po zamknięciu okna bez `exit`):

```
docker container stop makerspet
```

**Zachowaj zmiany wprowadzone w kontenerze** (zapisz kontener jako obraz):

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## Polecenia ROS 2 (w kontenerze)

| Zadanie | Polecenie |
|---|---|
| Połącz się z fizycznym robotem | `ros2 launch kaiaai_bringup physical.launch.py` |
| Steruj z klawiatury | `ros2 run kaiaai_teleop teleop_keyboard` |
| Wyświetl skan LiDAR-u w RViz | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| Mapuj podczas jazdy (SLAM + Nav2) | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| Eksploruj automatycznie | `ros2 launch explore_lite explore.launch.py` |
| Zapisz mapę | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| Nawiguj na zapisanej mapie | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| Uruchom symulację (Gazebo) | `ros2 launch kaiaai_gazebo world.launch.py` |
| Mapuj w symulacji | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| Odczytaj parametr robota | `ros2 param get /pet motor.encoder.ppr` |

Więcej poleceń znajdziesz w ściągach z poleceniami na
[github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai); kontener wyświetla ten link przy starcie.

## Klawisze teleoperacji

| Klawisz | Działanie |
|---|---|
| `w` / `x` | Zwiększ / zmniejsz prędkość do przodu (naciskaj dalej `x`, aby jechać do tyłu) |
| `a` / `d` | Skręcaj szybciej w lewo / w prawo |
| `s` | Przestań skręcać, jedź prosto |
| `Space` | Zatrzymaj |
| `Ctrl-C` | Wyjście |

## Dioda aktywności ESP32

| Dioda | Znaczenie |
|---|---|
| Świeci światłem ciągłym | Tryb konfiguracji WiFi (AP): połącz się z siecią `KAIA.AI` i otwórz w przeglądarce http://192.168.4.1 |
| Miga wolno, raz na sekundę | Łączenie z WiFi |
| Miga bardzo wolno, raz na 20 sekund | Połączono z WiFi, trwa łączenie z komputerem z ROS 2 |
| Miga szybko | Połączono z komputerem z ROS 2 |

**Reset ustawień WiFi:** naciśnij i puść przycisk resetu (EN) na ESP32, a potem w ciągu sekundy
naciśnij i przytrzymaj BOOT, aż dioda zaświeci się światłem ciągłym. Puść BOOT; ESP32 uruchomi się
ponownie w trybie konfiguracji WiFi.

## Wersje użyte w tej książce

| Element | Wersja |
|---|---|
| Arduino IDE | 1.8.19 (zalecana) lub 2.x |
| Pakiet płytek ESP32 (esp32 by Espressif) | 2.0.17; unikaj 2.0.15 i 3.x |
| Firmware robota | Kaia.ai 0.8.x (`-iron`) |
| ROS 2 | Iron, obraz Dockera `kaiaai/kaiaai:iron` (Jazzy: `kaiaai/kaiaai:jazzy`) |
| System operacyjny komputera | Windows 10/11 z WSL2 lub Ubuntu 22.04 |

## Linki

**Instrukcje i pomoc**

- Playlista kursu wideo: [youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- Aktualna instrukcja montażu i FAQ: [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- Samouczek symulacji: [makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- Forum wsparcia: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord: [discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**Oprogramowanie i konfiguracja**

- Firmware robota: [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- Pakiety ROS 2 i ściągi z poleceniami: [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- Model robota, ustawienia nawigacji i teleoperacji: [github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- Domyślny `config.yaml` (BDC-30P): [github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- Opis pliku konfiguracyjnego: [blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- Skrypty instalacji natywnej (bez Dockera): [github.com/kaiaai/install](https://github.com/kaiaai/install)

**Inne LiDAR-y**

- [YDLIDAR X3, X3PRO, X2, X2L, X4 i SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A, 2B i 2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**Druk 3D**

Pliki do druku i model Fusion 360: sekcja „Download Files for 3D Printing” na stronie
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Zob. dodatek D.
