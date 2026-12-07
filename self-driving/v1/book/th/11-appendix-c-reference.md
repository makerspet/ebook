# ภาคผนวก C. ข้อมูลอ้างอิงฉบับย่อ

## เปิดซอฟต์แวร์ของหุ่นยนต์

**Windows (PowerShell)** เปิด Docker Desktop และ X server (XLaunch, display number 0) ก่อน

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu (เทอร์มินัล)**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**เปิดเชลล์อีกอันในคอนเทนเนอร์ที่กำลังรันอยู่** (บน Ubuntu ให้เติม `sudo` ข้างหน้า):

```
docker exec -it makerspet bash
```

**หยุดคอนเทนเนอร์ที่ยังรันค้างอยู่** (เช่น หลังจากปิดหน้าต่างโดยไม่ได้พิมพ์ `exit`):

```
docker container stop makerspet
```

**เก็บการเปลี่ยนแปลงที่คุณทำไว้ในคอนเทนเนอร์:**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## คำสั่ง ROS 2 (ในคอนเทนเนอร์)

| งาน | คำสั่ง |
|---|---|
| เชื่อมต่อกับหุ่นยนต์จริง | `ros2 launch kaiaai_bringup physical.launch.py` |
| ขับด้วยคีย์บอร์ด | `ros2 run kaiaai_teleop teleop_keyboard` |
| ดูข้อมูลสแกนของ LiDAR ใน RViz | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| ทำแผนที่ขณะขับ (SLAM + Nav2) | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| สำรวจอัตโนมัติ | `ros2 launch explore_lite explore.launch.py` |
| บันทึกแผนที่ | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| นำทางบนแผนที่ที่บันทึกไว้ | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| เปิดการจำลอง (Gazebo) | `ros2 launch kaiaai_gazebo world.launch.py` |
| ทำแผนที่ในการจำลอง | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| อ่านพารามิเตอร์ของหุ่นยนต์ | `ros2 param get /pet motor.encoder.ppr` |

ดูคำสั่งเพิ่มเติมได้ในชีตสรุปคำสั่ง (cheat sheet) ที่ [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) คอนเทนเนอร์จะแสดงลิงก์นี้ตอนเริ่มทำงาน

## ปุ่มสำหรับบังคับระยะไกล (teleop)

| ปุ่ม | การทำงาน |
|---|---|
| `w` / `x` | เพิ่ม / ลดความเร็วเดินหน้า (กด `x` ต่อไปเรื่อย ๆ เพื่อถอยหลัง) |
| `a` / `d` | เลี้ยวซ้าย / ขวาเร็วขึ้น |
| `s` | หยุดเลี้ยว แล้ววิ่งตรงต่อไป |
| `Space` | หยุด |
| `Ctrl-C` | ออก |

## LED แสดงสถานะของ ESP32

| LED | ความหมาย |
|---|---|
| ติดค้าง | โหมดตั้งค่า WiFi (AP): เชื่อมต่อเครือข่าย `KAIA.AI` แล้วเปิดเบราว์เซอร์ไปที่ http://192.168.4.1 |
| กะพริบช้า วินาทีละครั้ง | กำลังเชื่อมต่อ WiFi |
| กะพริบช้ามาก 20 วินาทีครั้ง | เชื่อมต่อ WiFi แล้ว กำลังเชื่อมต่อกับ PC ที่รัน ROS 2 |
| กะพริบเร็ว | เชื่อมต่อกับ PC ที่รัน ROS 2 แล้ว |

**รีเซ็ตการตั้งค่า WiFi:** กดแล้วปล่อยปุ่มรีเซ็ต (EN) ของ ESP32 จากนั้นภายในหนึ่งวินาที ให้กดปุ่ม BOOT ค้างไว้จน LED ติดค้าง ปล่อยปุ่ม BOOT แล้ว ESP32 จะรีสตาร์ตเข้าโหมดตั้งค่า WiFi

## เวอร์ชันที่ใช้ในหนังสือเล่มนี้

| รายการ | เวอร์ชัน |
|---|---|
| Arduino IDE | 1.8.19 (แนะนำ) หรือ 2.x |
| แพ็กเกจบอร์ด ESP32 (esp32 by Espressif) | 2.0.17 หลีกเลี่ยง 2.0.15 และ 3.x |
| เฟิร์มแวร์ของหุ่นยนต์ | Kaia.ai 0.8.x (`-iron`) |
| ROS 2 | Iron, อิมเมจ Docker `kaiaai/kaiaai:iron` (Jazzy: `kaiaai/kaiaai:jazzy`) |
| ระบบปฏิบัติการของ PC | Windows 10/11 พร้อม WSL2 หรือ Ubuntu 22.04 |

## ลิงก์

**คำแนะนำและความช่วยเหลือ**

- เพลย์ลิสต์คอร์สวิดีโอ: [youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- คู่มือการประกอบฉบับล่าสุดและคำถามที่พบบ่อย: [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- บทเรียนการจำลอง: [makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- ฟอรัมช่วยเหลือ: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord: [discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**ซอฟต์แวร์และการตั้งค่า**

- เฟิร์มแวร์ของหุ่นยนต์: [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- แพ็กเกจ ROS 2 และชีตสรุปคำสั่ง: [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- โมเดลหุ่นยนต์ และการตั้งค่าการนำทางและการบังคับระยะไกล: [github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- `config.yaml` ค่าเริ่มต้น (BDC-30P): [github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- ข้อมูลอ้างอิงไฟล์ตั้งค่า: [blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- สคริปต์ติดตั้งแบบเนทีฟ (ไม่ใช้ Docker): [github.com/kaiaai/install](https://github.com/kaiaai/install)

**LiDAR รุ่นอื่น**

- [YDLIDAR X3, X3PRO, X2, X2L, X4 และ SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A, 2B และ 2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**การพิมพ์ 3 มิติ**

ไฟล์สำหรับพิมพ์และโมเดล Fusion 360: ส่วน "Download Files for 3D Printing" ของ [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/) ดูภาคผนวก D
