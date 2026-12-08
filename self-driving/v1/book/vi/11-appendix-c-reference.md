# Phụ lục C. Tra cứu nhanh

## Khởi động phần mềm robot

**Windows (PowerShell).** Trước tiên hãy khởi động Docker Desktop và X server (XLaunch, display number 0).

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu (terminal).**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**Mở thêm một shell trong container đang chạy** (trên Ubuntu, thêm `sudo` ở đầu):

```
docker exec -it makerspet bash
```

**Dừng một container vẫn đang chạy** (ví dụ sau khi đóng cửa sổ mà không gõ `exit`):

```
docker container stop makerspet
```

**Giữ lại các thay đổi bạn đã làm trong container:**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## Lệnh ROS 2 (trong container)

| Việc cần làm | Lệnh |
|---|---|
| Kết nối với robot thật | `ros2 launch kaiaai_bringup physical.launch.py` |
| Lái bằng bàn phím | `ros2 run kaiaai_teleop teleop_keyboard` |
| Xem dữ liệu quét LiDAR trong RViz | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| Lập bản đồ khi lái (SLAM + Nav2) | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| Tự động khám phá | `ros2 launch explore_lite explore.launch.py` |
| Lưu bản đồ | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| Điều hướng trên bản đồ đã lưu | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| Khởi động mô phỏng (Gazebo) | `ros2 launch kaiaai_gazebo world.launch.py` |
| Lập bản đồ trong mô phỏng | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| Đọc một tham số của robot | `ros2 param get /pet motor.encoder.ppr` |

Các lệnh khác có trong bảng tra cứu lệnh tại
[github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai); container in ra liên kết này khi khởi động.

## Phím điều khiển teleop

| Phím | Tác dụng |
|---|---|
| `w` / `x` | Tăng / giảm tốc độ tiến (tiếp tục nhấn `x` để lùi) |
| `a` / `d` | Rẽ trái / phải nhanh hơn |
| `s` | Ngừng rẽ, tiếp tục đi thẳng |
| `Space` | Dừng |
| `Ctrl-C` | Thoát |

## LED trạng thái của ESP32

| LED | Ý nghĩa |
|---|---|
| Sáng liên tục | Chế độ cấu hình WiFi (AP): kết nối vào mạng `KAIA.AI` và mở http://192.168.4.1 trong trình duyệt |
| Nhấp nháy chậm, mỗi giây một lần | Đang kết nối WiFi |
| Nhấp nháy rất chậm, 20 giây một lần | Đã kết nối WiFi, đang kết nối với máy tính chạy ROS 2 |
| Nhấp nháy nhanh | Đã kết nối với máy tính chạy ROS 2 |

**Đặt lại cài đặt WiFi:** nhấn và thả nút reset (EN) của ESP32, rồi trong vòng một giây nhấn giữ
nút BOOT cho đến khi LED sáng liên tục. Thả nút BOOT; ESP32 khởi động lại ở chế độ cấu hình WiFi.

## Phiên bản dùng trong sách

| Thành phần | Phiên bản |
|---|---|
| Arduino IDE | 1.8.19 (khuyên dùng) hoặc 2.x |
| Gói board ESP32 (esp32 by Espressif) | 2.0.17; tránh 2.0.15 và 3.x |
| Firmware robot | Kaia.ai 0.8.x (`-iron`) |
| ROS 2 | Iron, Docker image `kaiaai/kaiaai:iron` (Jazzy: `kaiaai/kaiaai:jazzy`) |
| Hệ điều hành máy tính | Windows 10/11 với WSL2, hoặc Ubuntu 22.04 |

## Liên kết

**Hướng dẫn và trợ giúp**

- Danh sách phát khóa học video: [youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- Hướng dẫn lắp ráp và câu hỏi thường gặp mới nhất: [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- Hướng dẫn mô phỏng: [makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- Diễn đàn hỗ trợ: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord: [discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**Phần mềm và cấu hình**

- Firmware robot: [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- Các package ROS 2 và bảng tra cứu lệnh: [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- Mô hình robot, cài đặt điều hướng và teleop: [github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- File `config.yaml` mặc định (BDC-30P): [github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- Tài liệu về file cấu hình: [blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- Script cài đặt trực tiếp (không dùng Docker): [github.com/kaiaai/install](https://github.com/kaiaai/install)

**LiDAR khác**

- [YDLIDAR X3, X3PRO, X2, X2L, X4 và SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A, 2B và 2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**In 3D**

File in và mô hình Fusion 360: phần “Download Files for 3D Printing” trên
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Xem phụ lục D.
