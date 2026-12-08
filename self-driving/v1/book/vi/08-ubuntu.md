# 8. Chuyển sang dùng máy tính Ubuntu

Video (tiếng Anh): [Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

Chương này làm lại chương 2 và 3 trên máy tính chạy **Ubuntu 22.04**. Những điểm khác: bạn cấp
cho tài khoản của mình quyền truy cập cổng serial, cài hai thành phần Python mà công cụ nạp ESP32
cần, dùng Docker Engine thay cho Docker Desktop, và chia sẻ màn hình X11 với container thay vì chạy
một X server. Các bước giống Windows được viết ngắn gọn và dẫn về chương 3.

Hãy dành khoảng một giờ, cộng thêm thời gian tải Docker image. Bạn cần robot đã lắp xong, một cáp
USB cho ESP32 và một mạng WiFi 2.4 GHz.

![Cài phần mềm và chạy thử robot trên Ubuntu 22.04.](yt:fHPyjVdTNg4@0:21)

## Cài Arduino IDE 1.8.19

1. Trên arduino.cc, nhấp **Software**, cuộn xuống **Legacy IDE (1.8.X)** và tải **Arduino IDE
   1.8.19** bản **Linux 64 bits**. (**Just download** để bỏ qua phần quyên góp.)

   ![Tải Legacy IDE 1.8.19 cho Linux 64-bit.](yt:fHPyjVdTNg4@0:38)

2. Mở terminal: nhấp lưới **Apps**, gõ `terminal`, nhấp chuột phải vào biểu tượng Terminal và
   chọn **Add to Favorites**.
3. Giải nén file (nhấn **Tab** để tự hoàn thành tên file):

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![Giải nén file Arduino.](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. Chạy script cài đặt. Script hỏi mật khẩu vì nó cài cho toàn hệ thống:

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![Script cài đặt kết thúc với "done!".](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. Trong **Apps**, thêm **Arduino IDE** vào Favorites và mở nó.

## Thêm bộ công cụ ESP32

Giống chương 3.

1. Trong **File → Preferences**, dán dòng này vào **Additional Boards Manager URLs**:

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![Thêm URL board của Espressif.](yt:fHPyjVdTNg4@1:58)

2. Trong **Tools → Board → Boards Manager**, đặt **Type** thành **Contributed**, tìm **esp32 by
   Espressif Systems**, chọn **2.0.17** và nhấp **Install**.

   ![Cài esp32 phiên bản 2.0.17.](yt:fHPyjVdTNg4@2:12)

3. Chọn **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Chọn ESP32 Dev Module.](yt:fHPyjVdTNg4@2:25)

!!! update "Cập nhật sau khi quay video"
    Hãy giữ gói board ESP32 ở bản **2.0.17**. Ở bản 2.0.15, HardwareSerial bị lỗi: firmware vẫn
    biên dịch được nhưng LiDAR không trả về dữ liệu. Bản 3.x đã bỏ `ledcAttachPin`/`ledcSetup`, mà
    firmware cần các hàm này.

## Cấp quyền truy cập cổng serial và cài pyserial

Trên Ubuntu, chỉ thành viên nhóm `dialout` mới mở được cổng serial, và công cụ nạp ESP32
(`esptool.py`) cần hai bản sửa cho Python.

1. Thêm tài khoản của bạn vào `dialout` (trong video, `YOUR_USERNAME` là `ilia`):

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. **Khởi động lại máy tính** để quyền thành viên nhóm có hiệu lực.

3. Cài pip và thư viện serial của Python:

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![Đã cài pyserial.](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   Bỏ qua cảnh báo rằng `pyserial-miniterm` và `pyserial-ports` không nằm trong PATH; Arduino IDE
   không dùng chúng.

!!! tip "Nạp thất bại với \"No module named 'serial'\""
    Khi thiếu pyserial, quá trình nạp kết thúc với `ModuleNotFoundError: No module named 'serial'`
    và `Error compiling for board ESP32 Dev Module.` Chạy hai lệnh ở trên rồi nạp lại.

## Tải firmware và chép vào thư mục sketchbook

1. Trên [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware), nhấp **Releases**, mở
   rộng **Assets** dưới bản phát hành mới nhất và tải **Source code (tar.gz)**.

   ![Tải bản phát hành firmware mới nhất.](yt:fHPyjVdTNg4@3:21)

2. Giải nén và chép nội dung vào sketchbook, `~/Arduino`. Video dùng bản 0.8.4; hãy dùng số phiên
   bản trong tên file của bạn:

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   `ls` sẽ liệt kê `kaiaai-esp32` (sketch), `libraries`, `LICENSE`, `README.md` và `tools`.
   `tools` chứa plugin **ESP32FS** cho **ESP32 Sketch Data Upload**, nên khác với Windows, bạn
   không phải cài riêng plugin SPIFFS.

3. Công cụ nạp ESP32 gọi `python`, nhưng Ubuntu 22.04 chỉ có `python3`. Tạo liên kết:

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![Đã chép firmware và tạo liên kết python.](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    `ln: failed to create symbolic link '/usr/bin/python': File exists` nghĩa là liên kết đã có sẵn
    (chẳng hạn từ `python-is-python3`); bỏ qua bước này.

## Nạp firmware

1. Khởi động lại Arduino IDE để nó nhận các thư viện mới và ESP32FS.
2. Mở `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino` (**File → Open**).
3. **Trước khi** cắm robot, ghi lại các cổng trong **Tools → Port**. Trên máy tôi chỉ có
   `/dev/ttyS0`, một cổng serial có sẵn trên máy.

   ![Trước khi cắm, chỉ có /dev/ttyS0.](yt:fHPyjVdTNg4@4:23)

4. Cắm ESP32 khi công tắc nguồn của robot đang **OFF**.
5. Trong **Tools → Port**, chọn cổng mới xuất hiện, thường là `/dev/ttyUSB0`.

   ![Chọn /dev/ttyUSB0.](yt:fHPyjVdTNg4@4:39)

    !!! tip
        Hoặc chạy `ls /dev/ttyUSB*` trước và sau khi cắm; mục mới xuất hiện chính là robot của bạn.

6. Nhấp **Upload**. Khi cửa sổ output hiện `Connecting....`, giữ **BOOT** trong 3–5 giây.

   ![Giữ BOOT 3–5 giây trong lúc IDE kết nối.](yt:fHPyjVdTNg4@4:50)

## Nạp dữ liệu cấu hình

Thư mục `data` của sketch chứa các file YAML mô tả chân ESP32 của bo mạch và thông số của robot
(đường kính đế và bánh xe, khoảng cách giữa hai bánh, loại động cơ, số xung encoder và nhiều thứ
khác).

1. Nhấn **Ctrl+K** (**Sketch → Show Sketch Folder**) và mở thư mục `data`.
2. Giữ file YAML ứng với bo mạch và robot của bạn, xóa các file `config*.yaml` còn lại. Với
   BLD-120MM-PACK (thân Mini, bo mạch BDC-30P), giữ `config_mini_bdc_30p.yaml`.

   ![Giữ config_mini_bdc_30p.yaml.](yt:fHPyjVdTNg4@5:12)

3. Đổi tên file thành `config.yaml`.

   ![Đổi tên thành config.yaml.](yt:fHPyjVdTNg4@5:22)

4. Rút ESP32 ra rồi cắm lại.
5. Chọn **Tools → ESP32 Sketch Data Upload** và giữ **BOOT** 3–5 giây khi nó kết nối.

   ![Tools → ESP32 Sketch Data Upload.](yt:fHPyjVdTNg4@5:41)

6. Khi nạp xong, rút ESP32 ra rồi cắm lại.

!!! update "Nạp SPIFFS thất bại trên Ubuntu"
    Plugin SPIFFS trên Ubuntu đôi khi tạo xong image (`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`)
    rồi in `SPIFFS Upload failed!` mà không hề thử nạp. Nếu gặp trường hợp này, hãy nạp dữ liệu một
    lần từ máy tính Windows (chương 3), sau đó tiếp tục dùng Ubuntu.

## Cấu hình WiFi cho robot

1. Mở **Tools → Serial Monitor** ở tốc độ **115200** baud. Bạn sẽ thấy phiên bản firmware,
   `SPIFFS mounted successfully`, `/config.yaml found; loaded OK` và
   `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`.
2. Chép địa chỉ IP của máy tính (lưu ý chữ `I` viết hoa):

    ```bash
    hostname -I
    ```

   ![WiFi sẵn sàng để cấu hình (trên); địa chỉ IP của máy tính (dưới).](yt:fHPyjVdTNg4@6:21)

    !!! note
        Nếu lệnh in ra nhiều địa chỉ (một địa chỉ có thể là của Docker), hãy dùng địa chỉ thuộc mạng
        nhà bạn, chẳng hạn `192.168.1.x`.

3. Kết nối máy tính với mạng WiFi **KAIA.AI**.
4. Mở trình duyệt đến `http://192.168.4.1`, nhập **SSID 2.4GHz** và **WiFi Password** của mạng
   2.4 GHz, dán IP của máy tính vào **Local PC IPv4** và nhấp **Connect**.

   ![Trang Kaia.ai Robot Configurator.](yt:fHPyjVdTNg4@6:51)

5. Kết nối máy tính trở lại WiFi nhà bạn.
6. Trong Serial Monitor, robot in `Connecting to WiFi ...`; nếu bị kẹt ở đó, nhấn **EN** (reset).
   Khi đã kết nối, robot tải `/network.yaml`, in model bo mạch và LiDAR, rồi lặp lại
   `Connecting to Micro-ROS agent 192.168.1.139 ...` với IP máy tính của bạn. Điều này là bình
   thường: ROS2 chưa chạy.

   ![Robot kết nối vào mạng WiFi của bạn.](yt:fHPyjVdTNg4@7:28)

## Cài Docker Engine

1. Mở trang [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/) của Docker.
2. Ở mục **Install using the apt repository**, chép bước 1 (*Set up Docker's apt repository*) và
   chạy trong terminal. Hãy chép từ trang của Docker, vì họ thường cập nhật nó.

   ![Chép bước 1 từ trang của Docker.](yt:fHPyjVdTNg4@7:51)

3. Chạy bước 2 (*Install the Docker packages*). Lúc quay video, lệnh là:

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![Cài các package Docker.](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. Chạy thử; bạn sẽ thấy **Hello from Docker!**:

    ```bash
    sudo docker run hello-world
    ```

   ![Đã cài Docker.](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    Mọi lệnh `docker` ở đây đều bắt đầu bằng `sudo`. Để bỏ `sudo`, xem
    [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/) của Docker.

## Tải image phần mềm robot

1. Để trang [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) mở ở mục **Launch
   ROS2/Kaia.ai (Docker only)**; các dòng `# Ubuntu` ở đó chính là các lệnh dưới đây.
2. Tải image (vài gigabyte):

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![Đang tải kaiaai/kaiaai:iron.](yt:fHPyjVdTNg4@8:54)

## Cài Terminator

**Terminator** chia một cửa sổ thành ba hoặc bốn shell mà bạn sẽ cần.

1. Cài đặt:

    ```bash
    sudo apt install terminator
    ```

   ![Cài Terminator.](yt:fHPyjVdTNg4@9:13)

2. Thêm **Terminator** vào Favorites và mở nó.
3. Nhấn **Ctrl+Shift+O** (hoặc nhấp chuột phải, chọn **Split Horizontally**) để chia thành hai khung.

   ![Ctrl+Shift+O chia đôi cửa sổ.](yt:fHPyjVdTNg4@9:37)

## Khởi chạy phần mềm robot

1. Ở khung **trên**, khởi động container (phiên bản Ubuntu của lệnh `docker run` ở chương 3):

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   So với Windows:

   - `-v ~/maps:/root/maps` lưu bản đồ vào `~/maps` thay vì `c:\maps`.
   - `-p 8888:8888/udp` là cổng micro-ROS agent của robot; `-p 4430:4430/tcp` là cổng bổ sung giống
     như trên Windows.
   - `-e DISPLAY`, `-e QT_X11_NO_MITSHM=1` cùng các volume `/tmp/.X11-unix` và `${XAUTHORITY}` cho
     phép RViz vẽ lên màn hình desktop của bạn, nên không cần X server.

2. Ở khung **dưới**, mở shell thứ hai trong container:

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![Cả hai khung ở dấu nhắc của container, root@...:/ros_ws#.](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## Chạy thử robot

Từ đây trở đi, mọi thứ giống như chương 3.

1. Ở khung trên, khởi động chương trình chạy thử:

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![micro-ROS agent khởi động ở cổng 8888.](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. Rút cáp USB, lắp LiDAR nếu bạn đã tháo ra, và bật robot **ON**.

3. Robot kết nối, khung trên in dữ liệu telemetry và LiDAR bắt đầu quay.

   ![LiDAR quay khi robot đã kết nối.](yt:fHPyjVdTNg4@10:41)

    !!! note
        Thỉnh thoảng có dòng `1 message(s) lost` và `RESULT_CRC_ERROR` là do mất gói WiFi và vô hại.
        Nếu chúng chạy liên tục hoặc RViz bị đứng, xem “Lỗi CRC thường xuyên” ở phụ lục B.

4. Ở khung dưới, bắt đầu điều khiển từ xa bằng bàn phím:

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   **w** chạy tới, **x** lùi lại, **a** và **d** rẽ trái và phải, **space** dừng.

   ![Teleop ở khung dưới.](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## Hiển thị robot

1. Nhấp chuột phải vào khung trên, chọn **Split Horizontally**, và mở thêm một shell trong container:

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. Khởi chạy phần hiển thị:

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Ba khung: chạy thử, hiển thị và teleop.](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. RViz hiển thị dữ liệu quét LiDAR và một mũi tên đỏ chỉ hướng. Lái robot từ khung teleop và quan
   sát dữ liệu quét thay đổi.

   ![RViz khi lái bằng d, a và space.](yt:fHPyjVdTNg4@11:44)

## Tắt

1. Đóng RViz.
2. Nhấn **Ctrl+C** trong từng khung.
3. Gõ `exit` ở khung trên. `--rm` xóa container và kết thúc các shell còn lại. Đóng Terminator.

   ![Ctrl+C trong từng khung, rồi exit ở khung trên.](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

Lần sau, bạn chỉ cần khởi động container, chạy `physical.launch.py` và bật robot. Ở các chương
tiếp theo, hãy dùng lệnh `sudo docker run` của chương này ở mọi chỗ có lệnh dành cho Windows.

!!! tip "Lập bản đồ trên Ubuntu"
    Bản đồ lưu vào `/root/maps` trong container sẽ nằm trong `~/maps` trên máy tính của bạn. Khi
    chạy mô phỏng, bỏ `-p 4430:4430/tcp`:

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## Các lựa chọn khác

**ROS2 không dùng Docker.** Trên Ubuntu 22.04, cài ROS2 Iron và các package Kaia.ai bằng hai script
từ [github.com/kaiaai/install](https://github.com/kaiaai/install). Chạy chúng bằng tài khoản thường
của bạn; script sẽ hỏi mật khẩu khi cần `sudo`:

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

Ở mọi chỗ chương này chạy `sudo docker exec -it makerspet bash`, hãy mở một terminal bình thường thay thế.

**ROS2 Jazzy.** Image Jazzy, `kaiaai/kaiaai:jazzy`, được khởi động trên Linux bằng `start_jazzy.sh`:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

Không dùng Docker, trên Ubuntu 24.04:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "Image Jazzy: thêm --ipc=host mỗi khi dùng --net=host"
    Image Jazzy truyền message ROS2 qua bộ nhớ dùng chung (shared memory), và `start_jazzy.sh` dùng
    `--net=host`. Trong lệnh `docker run` của riêng bạn có `--net=host`, hãy thêm `--ipc=host`. Nếu
    thiếu, các node ROS2 bên ngoài container (trên máy tính của bạn hoặc trong một container
    `--net=host` khác) vẫn thấy topic của nó nhưng không nhận được message nào. Các node bên trong
    container, và robot, vẫn hoạt động bình thường dù có hay không.

**Raspberry Pi và các board ARM64 khác.** Docker image chỉ hỗ trợ x86-64. Cài Ubuntu 22.04 lên Pi
và chạy hai script Iron ở trên (hoặc làm theo hướng dẫn chính thức cài ROS2 Iron bằng gói .deb cho
Ubuntu). Với Jazzy, dùng Ubuntu 24.04 và hai script Jazzy.

**Ubuntu trong máy ảo trên Windows.** Nếu WSL2 không hoạt động, bạn có thể làm theo chương này
trong một máy ảo Ubuntu 22.04. Tôi không khuyến khích cách này: theo kinh nghiệm của tôi, máy ảo làm
ROS2 chạy giật. Bạn cũng có thể nạp firmware từ Windows (chương 3) và chỉ chạy ROS2 trong máy ảo.
