# Příloha C. Rychlý přehled

## Spuštění softwaru robota

**Windows (PowerShell).** Nejprve spusťte Docker Desktop a X server (XLaunch, číslo displeje 0).

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu (terminál).**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**Otevření dalšího shellu v běžícím kontejneru** (na Ubuntu přidejte na začátek `sudo`):

```
docker exec -it makerspet bash
```

**Zastavení kontejneru, který stále běží** (např. po zavření okna bez `exit`):

```
docker container stop makerspet
```

**Uložení změn provedených v kontejneru:**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## Příkazy ROS 2 (v kontejneru)

| Úkol | Příkaz |
|---|---|
| Připojit se k fyzickému robotovi | `ros2 launch kaiaai_bringup physical.launch.py` |
| Řídit z klávesnice | `ros2 run kaiaai_teleop teleop_keyboard` |
| Zobrazit sken LiDARu v RVizu | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| Mapovat za jízdy (SLAM + Nav2) | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| Automaticky prozkoumat okolí | `ros2 launch explore_lite explore.launch.py` |
| Uložit mapu | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| Navigovat v uložené mapě | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| Spustit simulaci (Gazebo) | `ros2 launch kaiaai_gazebo world.launch.py` |
| Mapovat v simulaci | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| Přečíst parametr robota | `ros2 param get /pet motor.encoder.ppr` |

Další příkazy najdete v tahácích s příkazy na
[github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai); kontejner tento odkaz vypíše při spuštění.

## Klávesy dálkového ovládání

| Klávesa | Akce |
|---|---|
| `w` / `x` | Zvýšit / snížit rychlost vpřed (dalším mačkáním `x` robot couvá) |
| `a` / `d` | Zatáčet rychleji doleva / doprava |
| `s` | Přestat zatáčet, jet rovně |
| `Space` | Zastavit |
| `Ctrl-C` | Ukončit |

## LED aktivity na ESP32

| LED | Význam |
|---|---|
| Svítí trvale | Režim konfigurace WiFi (AP): připojte se k síti `KAIA.AI` a v prohlížeči otevřete http://192.168.4.1 |
| Bliká pomalu, jednou za sekundu | Připojuje se k WiFi |
| Bliká velmi pomalu, jednou za 20 sekund | Připojeno k WiFi, připojuje se k PC s ROS 2 |
| Bliká rychle | Připojeno k PC s ROS 2 |

**Reset nastavení WiFi:** stiskněte a uvolněte tlačítko reset (EN) na ESP32 a do jedné sekundy
stiskněte a držte BOOT, dokud LED nezačne svítit trvale. Uvolněte BOOT; ESP32 se restartuje
v režimu konfigurace WiFi.

## Verze použité v této knize

| Položka | Verze |
|---|---|
| Arduino IDE | 1.8.19 (doporučeno) nebo 2.x |
| Balíček desek ESP32 (esp32 by Espressif) | 2.0.17; vyhněte se verzím 2.0.15 a 3.x |
| Firmware robota | Kaia.ai 0.8.x (`-iron`) |
| ROS 2 | Iron, obraz Dockeru `kaiaai/kaiaai:iron` (Jazzy: `kaiaai/kaiaai:jazzy`) |
| Operační systém PC | Windows 10/11 s WSL2, nebo Ubuntu 22.04 |

## Odkazy

**Návody a pomoc**

- Playlist videokurzu: [youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- Aktuální návod ke stavbě a časté dotazy: [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- Návod k simulaci: [makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- Fórum podpory: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord: [discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**Software a konfigurace**

- Firmware robota: [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- Balíčky ROS 2 a taháky s příkazy: [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- Model robota, nastavení navigace a dálkového ovládání: [github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- Výchozí `config.yaml` (BDC-30P): [github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- Popis konfiguračního souboru: [blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- Skripty pro nativní instalaci (bez Dockeru): [github.com/kaiaai/install](https://github.com/kaiaai/install)

**Jiné LiDARy**

- [YDLIDAR X3, X3PRO, X2, X2L, X4 a SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A, 2B a 2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**3D tisk**

Soubory pro tisk a model ve Fusion 360: sekce „Download Files for 3D Printing“ na
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Viz přílohu D.
