# Annexe C. Aide-mémoire

## Démarrez le logiciel du robot

**Windows (PowerShell).** Démarrez d'abord Docker Desktop et le serveur X (XLaunch, numéro d'affichage 0).

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu (terminal).**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**Ouvrez un autre terminal dans le conteneur en cours d'exécution** (sous Ubuntu, ajoutez `sudo` devant) :

```
docker exec -it makerspet bash
```

**Arrêtez un conteneur toujours en cours d'exécution** (par exemple après avoir fermé une fenêtre sans `exit`) :

```
docker container stop makerspet
```

**Conservez les modifications faites dans le conteneur :**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## Commandes ROS 2 (dans le conteneur)

| Tâche | Commande |
|---|---|
| Se connecter au robot physique | `ros2 launch kaiaai_bringup physical.launch.py` |
| Piloter au clavier | `ros2 run kaiaai_teleop teleop_keyboard` |
| Afficher le scan LiDAR dans RViz | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| Cartographier en pilotant (SLAM + Nav2) | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| Explorer automatiquement | `ros2 launch explore_lite explore.launch.py` |
| Enregistrer la carte | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| Naviguer sur une carte enregistrée | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| Démarrer la simulation (Gazebo) | `ros2 launch kaiaai_gazebo world.launch.py` |
| Cartographier en simulation | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| Lire un paramètre du robot | `ros2 param get /pet motor.encoder.ppr` |

D'autres commandes figurent dans les aide-mémoire de commandes sur
[github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) ; le conteneur affiche ce lien au démarrage.

## Touches de téléopération

| Touche | Action |
|---|---|
| `w` / `x` | Augmenter / réduire la vitesse vers l'avant (continuez d'appuyer sur `x` pour reculer) |
| `a` / `d` | Tourner plus vite à gauche / à droite |
| `s` | Arrêter de tourner, continuer tout droit |
| `Space` | S'arrêter |
| `Ctrl-C` | Quitter |

## LED d'activité de l'ESP32

| LED | Signification |
|---|---|
| Allumée fixe | Mode de configuration WiFi (AP) : connectez-vous au réseau `KAIA.AI` et ouvrez http://192.168.4.1 dans le navigateur |
| Clignotement lent, une fois par seconde | Connexion au WiFi en cours |
| Clignotement très lent, une fois toutes les 20 secondes | Connecté au WiFi, connexion au PC ROS 2 en cours |
| Clignotement rapide | Connecté au PC ROS 2 |

**Réinitialisez les réglages WiFi :** appuyez brièvement sur le bouton de réinitialisation (EN) de
l'ESP32 puis, dans la seconde qui suit, maintenez BOOT enfoncé jusqu'à ce que la LED reste allumée
fixe. Relâchez BOOT ; l'ESP32 redémarre en mode de configuration WiFi.

## Versions utilisées dans ce livre

| Élément | Version |
|---|---|
| Arduino IDE | 1.8.19 (recommandée) ou 2.x |
| Paquet de cartes ESP32 (esp32 by Espressif) | 2.0.17 ; évitez 2.0.15 et 3.x |
| Firmware du robot | Kaia.ai 0.8.x (`-iron`) |
| ROS 2 | Iron, image Docker `kaiaai/kaiaai:iron` (Jazzy : `kaiaai/kaiaai:jazzy`) |
| Système d'exploitation du PC | Windows 10/11 avec WSL2, ou Ubuntu 22.04 |

## Liens

**Instructions et aide**

- Playlist du cours vidéo : [youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- Guide de montage à jour et FAQ : [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- Tutoriel de simulation : [makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- Forum d'assistance : [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord : [discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**Logiciels et configuration**

- Firmware du robot : [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- Paquets ROS 2 et aide-mémoire de commandes : [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- Modèle du robot, réglages de navigation et de téléopération : [github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- `config.yaml` par défaut (BDC-30P) : [github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- Référence du fichier de configuration : [blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- Scripts d'installation native (sans Docker) : [github.com/kaiaai/install](https://github.com/kaiaai/install)

**Autres LiDAR**

- [YDLIDAR X3, X3PRO, X2, X2L, X4 et SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A, 2B et 2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**Impression 3D**

Fichiers d'impression et modèle Fusion 360 : la section « Download Files for 3D Printing » de
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Voir l'annexe D.
