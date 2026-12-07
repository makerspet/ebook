# Ek C. Hızlı başvuru

## Robot yazılımını başlatın

**Windows (PowerShell).** Önce Docker Desktop'ı ve X sunucusunu (XLaunch, ekran numarası 0) başlatın.

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu (terminal).**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**Çalışan konteynerde başka bir terminal açın** (Ubuntu'da başına `sudo` ekleyin):

```
docker exec -it makerspet bash
```

**Hâlâ çalışan bir konteyneri durdurun** (örneğin bir pencereyi `exit` yazmadan kapattıktan sonra):

```
docker container stop makerspet
```

**Konteynerin içinde yaptığınız değişiklikleri saklayın:**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## ROS 2 komutları (konteynerin içinde)

| Görev | Komut |
|---|---|
| Fiziksel robota bağlanmak | `ros2 launch kaiaai_bringup physical.launch.py` |
| Klavyeyle sürmek | `ros2 run kaiaai_teleop teleop_keyboard` |
| LiDAR taramasını RViz'de görmek | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| Sürerken harita çıkarmak (SLAM + Nav2) | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| Otomatik keşif | `ros2 launch explore_lite explore.launch.py` |
| Haritayı kaydetmek | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| Kayıtlı bir haritada navigasyon | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| Simülasyonu başlatmak (Gazebo) | `ros2 launch kaiaai_gazebo world.launch.py` |
| Simülasyonda harita çıkarmak | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| Bir robot parametresini okumak | `ros2 param get /pet motor.encoder.ppr` |

Daha fazla komut, [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) adresindeki komut
özet sayfalarında; konteyner başlarken bu bağlantıyı yazdırır.

## Teleoperasyon tuşları

| Tuş | İşlev |
|---|---|
| `w` / `x` | İleri hızı artır / azalt (geri gitmek için `x`'e basmaya devam edin) |
| `a` / `d` | Sola / sağa daha hızlı dön |
| `s` | Dönmeyi bırak, düz devam et |
| `Space` | Dur |
| `Ctrl-C` | Çık |

## ESP32 etkinlik LED'i

| LED | Anlamı |
|---|---|
| Sürekli yanıyor | WiFi yapılandırma (AP) modu: `KAIA.AI` ağına bağlanın ve tarayıcıda http://192.168.4.1 adresini açın |
| Yavaş yanıp sönme, saniyede bir | WiFi'a bağlanıyor |
| Çok yavaş yanıp sönme, 20 saniyede bir | WiFi'a bağlandı, ROS 2 PC'sine bağlanıyor |
| Hızlı yanıp sönme | ROS 2 PC'sine bağlandı |

**WiFi ayarlarını sıfırlayın:** ESP32'nin reset (EN) düğmesine basıp bırakın, ardından bir saniye
içinde BOOT düğmesine basın ve LED sürekli yanana kadar basılı tutun. BOOT'u bırakın; ESP32, WiFi
yapılandırma modunda yeniden başlar.

## Bu kitapta kullanılan sürümler

| Öğe | Sürüm |
|---|---|
| Arduino IDE | 1.8.19 (önerilen) veya 2.x |
| ESP32 kart paketi (esp32 by Espressif) | 2.0.17; 2.0.15 ve 3.x'ten kaçının |
| Robot firmware'i | Kaia.ai 0.8.x (`-iron`) |
| ROS 2 | Iron, Docker imajı `kaiaai/kaiaai:iron` (Jazzy: `kaiaai/kaiaai:jazzy`) |
| PC işletim sistemi | WSL2 ile Windows 10/11 veya Ubuntu 22.04 |

## Bağlantılar

**Talimatlar ve yardım**

- Video kursu oynatma listesi: [youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- Güncel montaj kılavuzu ve SSS: [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- Simülasyon eğitimi: [makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- Destek forumu: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord: [discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**Yazılım ve yapılandırma**

- Robot firmware'i: [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- ROS 2 paketleri ve komut özet sayfaları: [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- Robot modeli, navigasyon ve teleoperasyon ayarları: [github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- Varsayılan `config.yaml` (BDC-30P): [github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- Yapılandırma dosyası başvurusu: [blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- Yerel kurulum betikleri (Docker'sız): [github.com/kaiaai/install](https://github.com/kaiaai/install)

**Diğer LiDAR'lar**

- [YDLIDAR X3, X3PRO, X2, X2L, X4 ve SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A, 2B ve 2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**3D baskı**

Baskı dosyaları ve Fusion 360 modeli:
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/) sayfasındaki
"Download Files for 3D Printing" bölümü. Ek D'ye bakın.
