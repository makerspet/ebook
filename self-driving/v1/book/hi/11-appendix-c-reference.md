# परिशिष्ट C. क्विक रेफ़रेंस

## रोबोट सॉफ़्टवेयर शुरू करें

**Windows (PowerShell)।** पहले Docker Desktop और X सर्वर (XLaunch, डिस्प्ले नंबर 0) शुरू करें।

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu (टर्मिनल)।**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**चल रहे कंटेनर में एक और शेल खोलें** (Ubuntu पर कमांड के आगे `sudo` लगाएँ):

```
docker exec -it makerspet bash
```

**जो कंटेनर अब भी चल रहा है, उसे रोकें** (जैसे, `exit` किए बिना विंडो बंद करने के बाद):

```
docker container stop makerspet
```

**कंटेनर के अंदर किए गए बदलाव सहेजें:**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## ROS 2 कमांड (कंटेनर के अंदर)

| काम | कमांड |
|---|---|
| असली रोबोट से कनेक्ट करें | `ros2 launch kaiaai_bringup physical.launch.py` |
| कीबोर्ड से चलाएँ | `ros2 run kaiaai_teleop teleop_keyboard` |
| RViz में LiDAR स्कैन देखें | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| चलाते हुए मैप बनाएँ (SLAM + Nav2) | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| अपने-आप एक्सप्लोर करें | `ros2 launch explore_lite explore.launch.py` |
| मैप सहेजें | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| सहेजे गए मैप पर नेविगेट करें | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| सिमुलेशन शुरू करें (Gazebo) | `ros2 launch kaiaai_gazebo world.launch.py` |
| सिमुलेशन में मैप बनाएँ | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| रोबोट का कोई पैरामीटर पढ़ें | `ros2 param get /pet motor.encoder.ppr` |

और कमांड [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) पर कमांड चीट शीट में हैं;
कंटेनर शुरू होते समय यह लिंक दिखाता है।

## टेलीऑप कीज़

| की | क्या होता है |
|---|---|
| `w` / `x` | आगे की स्पीड बढ़ाएँ / घटाएँ (पीछे जाने के लिए `x` दबाते रहें) |
| `a` / `d` | बाएँ / दाएँ मुड़ने की रफ़्तार बढ़ाएँ |
| `s` | मुड़ना बंद करें, सीधे चलते रहें |
| `Space` | रुकें |
| `Ctrl-C` | बाहर निकलें |

## ESP32 की एक्टिविटी LED

| LED | मतलब |
|---|---|
| लगातार जलती है | WiFi कॉन्फ़िगरेशन (AP) मोड: `KAIA.AI` नेटवर्क से जुड़ें और ब्राउज़र में http://192.168.4.1 खोलें |
| धीरे ब्लिंक, हर सेकंड में एक बार | WiFi से कनेक्ट हो रहा है |
| बहुत धीरे ब्लिंक, हर 20 सेकंड में एक बार | WiFi से कनेक्ट है, ROS 2 PC से कनेक्ट हो रहा है |
| तेज़ ब्लिंक | ROS 2 PC से कनेक्ट है |

**WiFi सेटिंग्स रीसेट करें:** ESP32 का रीसेट (EN) बटन दबाकर छोड़ें, फिर एक सेकंड के अंदर BOOT दबाएँ
और तब तक दबाए रखें जब तक LED लगातार न जलने लगे। BOOT छोड़ दें; ESP32 WiFi कॉन्फ़िगरेशन मोड में
रीस्टार्ट होता है।

## इस पुस्तक में इस्तेमाल किए गए वर्शन

| चीज़ | वर्शन |
|---|---|
| Arduino IDE | 1.8.19 (सुझाया गया) या 2.x |
| ESP32 बोर्ड पैकेज (esp32 by Espressif) | 2.0.17; 2.0.15 और 3.x से बचें |
| रोबोट फ़र्मवेयर | Kaia.ai 0.8.x (`-iron`) |
| ROS 2 | Iron, Docker इमेज `kaiaai/kaiaai:iron` (Jazzy: `kaiaai/kaiaai:jazzy`) |
| PC का ऑपरेटिंग सिस्टम | WSL2 के साथ Windows 10/11, या Ubuntu 22.04 |

## लिंक

**निर्देश और मदद**

- वीडियो कोर्स की प्लेलिस्ट: [youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- ताज़ा बिल्ड गाइड और FAQ: [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- सिमुलेशन ट्यूटोरियल: [makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- सपोर्ट फ़ोरम: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord: [discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**सॉफ़्टवेयर और कॉन्फ़िगरेशन**

- रोबोट फ़र्मवेयर: [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- ROS 2 पैकेज और कमांड चीट शीट: [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- रोबोट मॉडल, नेविगेशन और टेलीऑप सेटिंग्स: [github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- डिफ़ॉल्ट `config.yaml` (BDC-30P): [github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- कॉन्फ़िगरेशन फ़ाइल रेफ़रेंस: [blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- नेटिव इंस्टॉल स्क्रिप्ट (Docker के बिना): [github.com/kaiaai/install](https://github.com/kaiaai/install)

**दूसरे LiDAR**

- [YDLIDAR X3, X3PRO, X2, X2L, X4 और SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A, 2B और 2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**3D प्रिंटिंग**

प्रिंट फ़ाइलें और Fusion 360 मॉडल:
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/) पर
"Download Files for 3D Printing" सेक्शन। परिशिष्ट D देखें।
