# Παράρτημα C. Σύντομος οδηγός αναφοράς

## Εκκινήστε το λογισμικό του ρομπότ

**Windows (PowerShell).** Εκκινήστε πρώτα το Docker Desktop και τον διακομιστή X (XLaunch, αριθμός οθόνης 0).

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu (τερματικό).**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**Ανοίξτε ένα ακόμη κέλυφος στο κοντέινερ που τρέχει** (στο Ubuntu, βάλτε μπροστά `sudo`):

```
docker exec -it makerspet bash
```

**Σταματήστε ένα κοντέινερ που τρέχει ακόμη** (π.χ. αφού κλείσατε ένα παράθυρο χωρίς `exit`):

```
docker container stop makerspet
```

**Κρατήστε τις αλλαγές που κάνατε μέσα στο κοντέινερ:**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## Εντολές ROS 2 (μέσα στο κοντέινερ)

| Εργασία | Εντολή |
|---|---|
| Σύνδεση με το φυσικό ρομπότ | `ros2 launch kaiaai_bringup physical.launch.py` |
| Οδήγηση με το πληκτρολόγιο | `ros2 run kaiaai_teleop teleop_keyboard` |
| Προβολή της σάρωσης του LiDAR στο RViz | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| Χαρτογράφηση κατά την οδήγηση (SLAM + Nav2) | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| Αυτόματη εξερεύνηση | `ros2 launch explore_lite explore.launch.py` |
| Αποθήκευση του χάρτη | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| Πλοήγηση σε αποθηκευμένο χάρτη | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| Εκκίνηση της προσομοίωσης (Gazebo) | `ros2 launch kaiaai_gazebo world.launch.py` |
| Χαρτογράφηση σε προσομοίωση | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| Ανάγνωση μιας παραμέτρου του ρομπότ | `ros2 param get /pet motor.encoder.ppr` |

Περισσότερες εντολές θα βρείτε στους συνοπτικούς οδηγούς εντολών στο
[github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)· το κοντέινερ εμφανίζει αυτόν τον σύνδεσμο όταν ξεκινά.

## Πλήκτρα τηλεχειρισμού

| Πλήκτρο | Ενέργεια |
|---|---|
| `w` / `x` | Αύξηση / μείωση της ταχύτητας προς τα εμπρός (συνεχίστε να πατάτε `x` για όπισθεν) |
| `a` / `d` | Πιο γρήγορη στροφή αριστερά / δεξιά |
| `s` | Τέλος στροφής, συνέχεια σε ευθεία |
| `Space` | Στάση |
| `Ctrl-C` | Έξοδος |

## LED δραστηριότητας του ESP32

| LED | Σημασία |
|---|---|
| Σταθερά αναμμένο | Λειτουργία ρύθμισης WiFi (AP): συνδεθείτε στο δίκτυο `KAIA.AI` και ανοίξτε στον browser τη διεύθυνση http://192.168.4.1 |
| Αργό αναβόσβημα, μία φορά το δευτερόλεπτο | Σύνδεση στο WiFi |
| Πολύ αργό αναβόσβημα, μία φορά στα 20 δευτερόλεπτα | Συνδεδεμένο στο WiFi, σύνδεση με το PC του ROS 2 |
| Γρήγορο αναβόσβημα | Συνδεδεμένο με το PC του ROS 2 |

**Επαναφορά των ρυθμίσεων WiFi:** πατήστε και αφήστε το κουμπί επαναφοράς (EN) του ESP32 και μέσα
σε ένα δευτερόλεπτο πατήστε και κρατήστε πατημένο το BOOT μέχρι το LED να μείνει σταθερά αναμμένο.
Αφήστε το BOOT· το ESP32 επανεκκινεί σε λειτουργία ρύθμισης WiFi.

## Εκδόσεις που χρησιμοποιούνται στο βιβλίο

| Στοιχείο | Έκδοση |
|---|---|
| Arduino IDE | 1.8.19 (συνιστάται) ή 2.x |
| Πακέτο πλακέτας ESP32 (esp32 by Espressif) | 2.0.17· αποφύγετε τις 2.0.15 και 3.x |
| Firmware του ρομπότ | Kaia.ai 0.8.x (`-iron`) |
| ROS 2 | Iron, Docker image `kaiaai/kaiaai:iron` (Jazzy: `kaiaai/kaiaai:jazzy`) |
| Λειτουργικό σύστημα του PC | Windows 10/11 με WSL2 ή Ubuntu 22.04 |

## Σύνδεσμοι

**Οδηγίες και βοήθεια**

- Λίστα αναπαραγωγής της σειράς βίντεο: [youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- Ενημερωμένος οδηγός κατασκευής και συχνές ερωτήσεις: [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- Οδηγός για την προσομοίωση: [makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- Φόρουμ υποστήριξης: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord: [discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**Λογισμικό και ρυθμίσεις**

- Firmware του ρομπότ: [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- Πακέτα ROS 2 και συνοπτικοί οδηγοί εντολών: [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- Μοντέλο του ρομπότ, ρυθμίσεις πλοήγησης και τηλεχειρισμού: [github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- Προεπιλεγμένο `config.yaml` (BDC-30P): [github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- Αναφορά του αρχείου ρυθμίσεων: [blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- Σενάρια εγγενούς εγκατάστασης (χωρίς Docker): [github.com/kaiaai/install](https://github.com/kaiaai/install)

**Άλλα LiDAR**

- [YDLIDAR X3, X3PRO, X2, X2L, X4 και SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A, 2B και 2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**3D εκτύπωση**

Αρχεία εκτύπωσης και το μοντέλο Fusion 360: η ενότητα «Download Files for 3D Printing» στο
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Δείτε το παράρτημα D.
