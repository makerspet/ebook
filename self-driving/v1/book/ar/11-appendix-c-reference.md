# الملحق C. مرجع سريع

## شغّل برمجيات الروبوت

**Windows (PowerShell).** شغّل Docker Desktop وخادم X (XLaunch، رقم الشاشة 0) أولًا.

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu (الطرفية).**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**افتح سطر أوامر آخر في الحاوية العاملة** (على Ubuntu، أضف `sudo` في بداية الأمر):

```
docker exec -it makerspet bash
```

**أوقف حاوية لا تزال تعمل** (مثلًا بعد إغلاق نافذة دون `exit`):

```
docker container stop makerspet
```

**احتفظ بالتغييرات التي أجريتها داخل الحاوية:**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## أوامر ROS 2 (داخل الحاوية)

| المهمة | الأمر |
|---|---|
| الاتصال بالروبوت الحقيقي | `ros2 launch kaiaai_bringup physical.launch.py` |
| القيادة بلوحة المفاتيح | `ros2 run kaiaai_teleop teleop_keyboard` |
| عرض مسح LiDAR في RViz | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| رسم الخريطة أثناء القيادة (SLAM + Nav2) | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| الاستكشاف التلقائي | `ros2 launch explore_lite explore.launch.py` |
| حفظ الخريطة | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| الملاحة على خريطة محفوظة | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| تشغيل المحاكاة (Gazebo) | `ros2 launch kaiaai_gazebo world.launch.py` |
| رسم الخريطة في المحاكاة | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| قراءة أحد معاملات الروبوت | `ros2 param get /pet motor.encoder.ppr` |

تجد مزيدًا من الأوامر في الأوراق المرجعية للأوامر على
[github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)؛ وتطبع الحاوية هذا الرابط عند بدء تشغيلها.

## مفاتيح التحكم عن بُعد

| المفتاح | الوظيفة |
|---|---|
| `w` / `x` | زيادة / تقليل السرعة الأمامية (واصل الضغط على `x` للرجوع إلى الخلف) |
| `a` / `d` | الانعطاف يسارًا / يمينًا بسرعة أكبر |
| `s` | إيقاف الانعطاف ومواصلة السير بخط مستقيم |
| `Space` | التوقف |
| `Ctrl-C` | الخروج |

## مصباح النشاط في ESP32

| المصباح | المعنى |
|---|---|
| مضاء باستمرار | وضع إعداد WiFi (AP): اتصل بشبكة `KAIA.AI` وافتح http://192.168.4.1 في المتصفح |
| وميض بطيء، مرة كل ثانية | جارٍ الاتصال بشبكة WiFi |
| وميض بطيء جدًا، مرة كل 20 ثانية | متصل بشبكة WiFi، وجارٍ الاتصال بحاسوب ROS 2 |
| وميض سريع | متصل بحاسوب ROS 2 |

**إعادة ضبط إعدادات WiFi:** اضغط زر إعادة الضبط (EN) في ESP32 ثم حرّره، ثم خلال ثانية واحدة اضغط
مع الاستمرار على BOOT حتى يضيء المصباح باستمرار. حرّر BOOT؛ فيُعاد تشغيل ESP32 في وضع إعداد WiFi.

## الإصدارات المستخدمة في هذا الكتاب

| العنصر | الإصدار |
|---|---|
| Arduino IDE | 1.8.19 (موصى به) أو 2.x |
| حزمة لوحات ESP32 (esp32 by Espressif) | 2.0.17؛ تجنّب 2.0.15 و3.x |
| البرنامج الثابت للروبوت | Kaia.ai 0.8.x (`-iron`) |
| ROS 2 | Iron، صورة Docker `kaiaai/kaiaai:iron` (Jazzy: `kaiaai/kaiaai:jazzy`) |
| نظام تشغيل الحاسوب | Windows 10/11 مع WSL2، أو Ubuntu 22.04 |

## الروابط

**التعليمات والمساعدة**

- قائمة تشغيل الدورة المصوّرة: [youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- دليل التجميع المحدَّث والأسئلة الشائعة: [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- درس المحاكاة: [makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- منتدى الدعم: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord: [discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**البرمجيات والإعدادات**

- البرنامج الثابت للروبوت: [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- حزم ROS 2 والأوراق المرجعية للأوامر: [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- نموذج الروبوت وإعدادات الملاحة والتحكم عن بُعد: [github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- ملف `config.yaml` الافتراضي (BDC-30P): [github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- مرجع ملف الإعدادات: [blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- سكربتات التثبيت المباشر (دون Docker): [github.com/kaiaai/install](https://github.com/kaiaai/install)

**مستشعرات LiDAR أخرى**

- [YDLIDAR X3 وX3PRO وX2 وX2L وX4 وSCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A و2B و2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**الطباعة ثلاثية الأبعاد**

ملفات الطباعة ونموذج Fusion 360: قسم «Download Files for 3D Printing» في
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). انظر الملحق D.
