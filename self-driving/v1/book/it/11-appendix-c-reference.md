# Appendice C. Riferimento rapido

## Avvia il software del robot

**Windows (PowerShell).** Prima avvia Docker Desktop e il server X (XLaunch, numero di display 0).

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu (terminale).**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**Apri un'altra shell nel container in esecuzione** (su Ubuntu, aggiungi `sudo` davanti):

```
docker exec -it makerspet bash
```

**Ferma un container ancora in esecuzione** (ad esempio dopo aver chiuso una finestra senza `exit`):

```
docker container stop makerspet
```

**Conserva le modifiche fatte dentro il container:**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## Comandi ROS 2 (dentro il container)

| Operazione | Comando |
|---|---|
| Collegarsi al robot fisico | `ros2 launch kaiaai_bringup physical.launch.py` |
| Guidare con la tastiera | `ros2 run kaiaai_teleop teleop_keyboard` |
| Vedere la scansione del LiDAR in RViz | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| Mappare mentre guidi (SLAM + Nav2) | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| Esplorare automaticamente | `ros2 launch explore_lite explore.launch.py` |
| Salvare la mappa | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| Navigare su una mappa salvata | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| Avviare la simulazione (Gazebo) | `ros2 launch kaiaai_gazebo world.launch.py` |
| Mappare in simulazione | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| Leggere un parametro del robot | `ros2 param get /pet motor.encoder.ppr` |

Altri comandi sono nei promemoria dei comandi su
[github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai); il container mostra questo link all'avvio.

## Tasti di teleoperazione

| Tasto | Azione |
|---|---|
| `w` / `x` | Aumenta / riduce la velocità in avanti (continua a premere `x` per andare in retromarcia) |
| `a` / `d` | Gira più velocemente a sinistra / destra |
| `s` | Smette di girare e prosegue dritto |
| `Space` | Stop |
| `Ctrl-C` | Esci |

## LED di attività dell'ESP32

| LED | Significato |
|---|---|
| Acceso fisso | Modalità di configurazione WiFi (AP): collegati alla rete `KAIA.AI` e apri http://192.168.4.1 nel browser |
| Lampeggio lento, una volta al secondo | Connessione al WiFi in corso |
| Lampeggio molto lento, una volta ogni 20 secondi | Connesso al WiFi, connessione al PC con ROS 2 in corso |
| Lampeggio veloce | Connesso al PC con ROS 2 |

**Reimposta le impostazioni WiFi:** premi e rilascia il pulsante di reset (EN) dell'ESP32, poi entro
un secondo tieni premuto BOOT finché il LED non resta acceso fisso. Rilascia BOOT; l'ESP32 si riavvia
in modalità di configurazione WiFi.

## Versioni usate in questo libro

| Elemento | Versione |
|---|---|
| Arduino IDE | 1.8.19 (consigliata) o 2.x |
| Pacchetto delle schede ESP32 (esp32 by Espressif) | 2.0.17; evita la 2.0.15 e la 3.x |
| Firmware del robot | Kaia.ai 0.8.x (`-iron`) |
| ROS 2 | Iron, immagine Docker `kaiaai/kaiaai:iron` (Jazzy: `kaiaai/kaiaai:jazzy`) |
| Sistema operativo del PC | Windows 10/11 con WSL2, o Ubuntu 22.04 |

## Link

**Istruzioni e aiuto**

- Playlist del corso video: [youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- Guida di montaggio aggiornata e domande frequenti: [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- Tutorial sulla simulazione: [makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- Forum di supporto: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord: [discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**Software e configurazione**

- Firmware del robot: [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- Pacchetti ROS 2 e promemoria dei comandi: [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- Modello del robot e impostazioni di navigazione e teleoperazione: [github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- `config.yaml` predefinito (BDC-30P): [github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- Riferimento del file di configurazione: [blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- Script di installazione nativa (senza Docker): [github.com/kaiaai/install](https://github.com/kaiaai/install)

**Altri LiDAR**

- [YDLIDAR X3, X3PRO, X2, X2L, X4 e SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A, 2B e 2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**Stampa 3D**

File di stampa e modello Fusion 360: la sezione "Download Files for 3D Printing" di
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Vedi l'appendice D.
