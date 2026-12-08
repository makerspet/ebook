# נספח C. דף עזר מהיר

## הפעלת תוכנת הרובוט

**Windows (PowerShell).** קודם להפעיל את Docker Desktop ואת שרת ה-X (XLaunch, מספר תצוגה 0).

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu (טרמינל).**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**פתיחת מעטפת נוספת בקונטיינר שרץ** (ב-Ubuntu, להוסיף `sudo` בהתחלה):

```
docker exec -it makerspet bash
```

**עצירת קונטיינר שעדיין רץ** (למשל אחרי סגירת חלון בלי `exit`):

```
docker container stop makerspet
```

**שמירת שינויים שנעשו בתוך הקונטיינר:**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## פקודות ROS 2 (בתוך הקונטיינר)

| משימה | פקודה |
|---|---|
| התחברות לרובוט הפיזי | `ros2 launch kaiaai_bringup physical.launch.py` |
| היגוי מהמקלדת | `ros2 run kaiaai_teleop teleop_keyboard` |
| הצגת סריקת ה-LiDAR ב-RViz | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| מיפוי תוך כדי נסיעה (SLAM + Nav2) | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| חקירה אוטומטית | `ros2 launch explore_lite explore.launch.py` |
| שמירת המפה | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| ניווט על מפה שמורה | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| הפעלת הסימולציה (Gazebo) | `ros2 launch kaiaai_gazebo world.launch.py` |
| מיפוי בסימולציה | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| קריאת פרמטר של הרובוט | `ros2 param get /pet motor.encoder.ppr` |

פקודות נוספות נמצאות בדפי העזר של הפקודות בכתובת
[github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai); הקונטיינר מדפיס את הקישור הזה כשהוא עולה.

## מקשי השליטה מרחוק (teleop)

| מקש | פעולה |
|---|---|
| `w` / `x` | הגברה / הורדה של מהירות הנסיעה קדימה (לחיצות נוספות על `x` לנסיעה לאחור) |
| `a` / `d` | פנייה מהירה יותר שמאלה / ימינה |
| `s` | הפסקת הפנייה, המשך ישר |
| `Space` | עצירה |
| `Ctrl-C` | יציאה |

## נורית הפעילות של ה-ESP32

| נורית | משמעות |
|---|---|
| דולקת ברציפות | מצב הגדרת WiFi (AP): להתחבר לרשת `KAIA.AI` ולגלוש אל http://192.168.4.1 |
| הבהוב איטי, פעם בשנייה | מתחבר ל-WiFi |
| הבהוב איטי מאוד, פעם ב-20 שניות | מחובר ל-WiFi, מתחבר למחשב ה-ROS 2 |
| הבהוב מהיר | מחובר למחשב ה-ROS 2 |

**איפוס הגדרות ה-WiFi:** ללחוץ ולשחרר את לחצן האיפוס (EN) של ה-ESP32, ובתוך שנייה אחת ללחוץ
לחיצה ארוכה על BOOT עד שהנורית נדלקת ברציפות. לשחרר את BOOT; ה-ESP32 יופעל מחדש במצב הגדרת WiFi.

## הגרסאות בספר הזה

| רכיב | גרסה |
|---|---|
| Arduino IDE | 1.8.19 (מומלצת) או 2.x |
| חבילת הלוחות ESP32 (esp32 by Espressif) | 2.0.17; להימנע מ-2.0.15 ומ-3.x |
| קושחת הרובוט | Kaia.ai 0.8.x (`-iron`) |
| ROS 2 | Iron, אימג' Docker `kaiaai/kaiaai:iron` (Jazzy: `kaiaai/kaiaai:jazzy`) |
| מערכת ההפעלה של המחשב | Windows 10/11 עם WSL2, או Ubuntu 22.04 |

## קישורים

**הוראות ועזרה**

- רשימת ההשמעה של קורס הווידאו: [youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- מדריך בנייה עדכני ושאלות נפוצות: [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- מדריך הסימולציה: [makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- פורום התמיכה: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord: [discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**תוכנה והגדרות**

- קושחת הרובוט: [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- חבילות ROS 2 ודפי עזר של פקודות: [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- מודל הרובוט והגדרות הניווט והשליטה מרחוק: [github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- קובץ `config.yaml` ברירת המחדל (BDC-30P): [github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- תיעוד קובץ ההגדרות: [blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- סקריפטים להתקנה ישירה (בלי Docker): [github.com/kaiaai/install](https://github.com/kaiaai/install)

**חיישני LiDAR אחרים**

- [YDLIDAR X3, X3PRO, X2, X2L, X4 ו-SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A, 2B ו-2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**הדפסה בתלת-ממד**

קובצי ההדפסה ומודל ה-Fusion 360: בקטע "Download Files for 3D Printing" בכתובת
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). פרטים בנספח D.
