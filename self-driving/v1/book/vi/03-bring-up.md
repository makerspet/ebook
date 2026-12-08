# 3. Nạp firmware và chạy thử robot

Video (tiếng Anh): [Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

Bạn nạp firmware và cấu hình của nó (“dữ liệu sketch”) lên ESP32, kết nối robot với WiFi của bạn
và khởi động phần mềm ROS2 trên máy tính. Cuối chương, bạn sẽ điều khiển bánh xe từ bàn phím và
xem dữ liệu LiDAR trực tiếp.

Bạn cần robot đã lắp ráp (chương 1) và phần mềm trên máy tính từ chương 2. Hãy dành khoảng
30 phút.

## Nạp firmware

Các bước này dùng Arduino IDE 2.x. Với IDE 1.8.19, xem mục
[Nếu bạn dùng Arduino IDE 1.8.19](#ide1-upload) bên dưới; chỉ có menu là khác.

1. Mở sketch `kaiaai-esp32`. Nếu IDE đề nghị cập nhật thư viện hoặc board, nhấp **LATER**.

   ![Đóng các cửa sổ đề nghị cập nhật. Đừng cập nhật.](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. Nối ESP32 với máy tính qua USB, công tắc nguồn trên bo mạch để ở vị trí **tắt**.

   ![Cắm cáp USB vào ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Trong ô chọn board, chọn **DOIT ESP32 DEVKIT V1** và cổng COM của bạn (`COM3` trong video).

   ![Chọn board và cổng COM.](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. Nhấp **Upload** (mũi tên sang phải). Lần biên dịch đầu tiên mất khá lâu.
5. Khi cửa sổ output hiện `Connecting....`, nhấn giữ **BOOT** từ 3 đến 5 giây để đưa ESP32 vào chế
   độ nạp.

   <div class="pair" markdown="1">
   ![Quá trình nạp bắt đầu kết nối…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…nhấn BOOT ngay trong 3–5 giây.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "Cập nhật sau khi quay video"
    Một số bo mạch ESP32 không cần nhấn BOOT; nếu nạp thành công mà không nhấn thì cũng không sao.
    Nếu lỗi `Failed to connect to ESP32: No serial data received`, hãy thử lại và nhấn BOOT ngay khi
    `Connecting...` xuất hiện.

6. Xác nhận nạp thành công: output kết thúc bằng `Hash of data verified.` và
   `Hard resetting via RTS pin...`.

   ![Nạp firmware thành công.](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. Mở **Tools → Serial Monitor** (cửa sổ theo dõi cổng serial) ở tốc độ **115200 baud** và nhấn nút
   **EN** (reset) của ESP32.

   ![Nhấn nút reset (EN) của ESP32.](frames/press_esp32_reset.jpg)

8. ESP32 khởi động và yêu cầu dữ liệu sketch, đúng như dự kiến:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![ESP32 yêu cầu dữ liệu sketch.](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## Nạp dữ liệu sketch

Dữ liệu sketch gồm file cấu hình của robot, `config.yaml`, và trang web cài đặt WiFi. Dữ liệu này
nằm ở một vùng flash riêng (SPIFFS), nên được nạp riêng.

1. **Đóng Serial Monitor**; nó đang chiếm cổng COM và việc nạp sẽ thất bại.
2. Mở **Sketch → Show Sketch Folder** và vào thư mục `data`. Thư mục này chứa `config.yaml`, file
   firmware đọc khi bật nguồn, các file cấu hình cho phần cứng khác, `favicon.png` và
   `index.html`.

   ![Thư mục data.](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. Xóa mọi file `.yaml` **trừ** `config_mini_bdc_30p.yaml`, file cấu hình cho BLD-120MM-PACK dùng
   bo mạch BDC-30P. Giữ lại `favicon.png` và `index.html`.
4. Đổi tên `config_mini_bdc_30p.yaml` thành `config.yaml`. File này thiết lập các chân ESP32, động cơ và loại LiDAR.

   <div class="pair" markdown="1">
   ![Chỉ giữ file cấu hình BDC-30P…](yt:tKfVU1n5TjA@1:44)
   ![…và đổi tên thành config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. Nhấp vào bên trong cửa sổ code, nhấn **Ctrl+Shift+P**, gõ `Upload` và nhấp
   **Upload SPIFFS to Pico/ESP8266/ESP32**. Khi thấy `Connecting....`, nhấn giữ **BOOT** từ 3 đến 5 giây.

   ![Chọn Upload SPIFFS to Pico/ESP8266/ESP32.](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   Xác nhận nạp thành công: IDE hiển thị **SPIFFS upload completed!**

   ![Nạp dữ liệu sketch hoàn tất.](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. Nếu báo lỗi ngay với `ERROR: No port specified, check IDE menus.`, hãy khởi động lại IDE rồi thử
   lại. Lỗi này khá thường gặp.

   ![Một lỗi thường gặp khi nạp SPIFFS.](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "Nếu vẫn không nạp được dữ liệu sketch"
    - `Could not open COM3, the port doesn't exist`: đóng Serial Monitor, kiểm tra cáp USB, thử
      lại.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: có tên file trong `data` dài quá
      30 ký tự.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: chọn sai board trong IDE.

    Xem thêm ở phụ lục B.

7. Đóng tab output SPIFFS Upload, mở lại Serial Monitor và nhấn **EN**. ESP32 đọc `config.yaml` và
   vào chế độ cấu hình WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![Đã đọc cấu hình; sẵn sàng cấu hình WiFi.](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## Nếu bạn dùng Arduino IDE 1.8.19 {: #ide1-upload }

Bỏ qua mục này nếu bạn dùng IDE 2.x. Với IDE 1.8.19, làm theo các bước sau thay cho hai mục ở
trên.

### Nạp firmware

1. Mở sketch `kaiaai-esp32`. Nếu IDE đề nghị cập nhật thư viện hoặc board, hãy từ chối.
2. Nối ESP32 với máy tính qua USB, công tắc nguồn trên bo mạch để ở vị trí **tắt**.

   ![Cắm cáp USB vào ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Chọn **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Chọn ESP32 Dev Module.](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. Chọn cổng COM của bạn trong **Tools → Port**.
5. Nhấp **Upload** (mũi tên sang phải). Lần biên dịch đầu tiên mất khá lâu.
6. Khi output hiện `Connecting....`, nhấn giữ **BOOT** từ 3 đến 5 giây.

   ![Nhấn BOOT ngay trong 3–5 giây.](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "Cập nhật sau khi quay video"
    Một số bo mạch ESP32 không cần nhấn BOOT; nếu nạp thành công mà không nhấn thì cũng không sao.
    Nếu lỗi `Failed to connect to ESP32: No serial data received`, hãy thử lại và nhấn BOOT ngay khi
    `Connecting...` xuất hiện.

7. Đợi quá trình nạp kết thúc và xác nhận đã thành công: output kết thúc bằng
   `Hash of data verified.` và `Hard resetting via RTS pin...`.

   ![Nạp firmware trong IDE 1.8.19.](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. Mở **Tools → Serial Monitor** và đặt baud rate là **115200**.
9. Nhấn nút **EN** (reset) của ESP32.

   ![Nhấn nút reset (EN) của ESP32.](frames/press_esp32_reset.jpg)

10. Xác nhận ESP32 khởi động firmware mới và yêu cầu dữ liệu sketch:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![ESP32 khởi động firmware mới.](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### Nạp dữ liệu sketch

1. **Đóng Serial Monitor.** Khi đang mở, nó chiếm cổng COM và việc nạp dữ liệu sketch sẽ thất
   bại.
2. Mở **Sketch → Show Sketch Folder** và vào thư mục `data`.
3. Xóa mọi file `.yaml` **trừ** `config_mini_bdc_30p.yaml`. Giữ lại `favicon.png` và
   `index.html`.
4. Đổi tên `config_mini_bdc_30p.yaml` thành `config.yaml`.

   ![Đổi tên thành config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. Chạy **Tools → ESP32 Sketch Data Upload**.

   ![Tools → ESP32 Sketch Data Upload.](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. Khi output hiện `Connecting....`, nhấn giữ **BOOT** từ 3 đến 5 giây.

   <div class="pair" markdown="1">
   ![Output hiện Connecting….](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…nhấn BOOT ngay trong 3–5 giây.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. Xác nhận nạp thành công: thanh trạng thái hiển thị **SPIFFS Image Uploaded** và output kết thúc
   bằng `Hash of data verified.` và `Hard resetting via RTS pin...`.

   ![Nạp dữ liệu sketch thành công.](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "Nếu không nạp được dữ liệu sketch"
    - `Could not open COM3, the port doesn't exist`: đóng Serial Monitor, kiểm tra cáp USB, thử
      lại.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: có tên file trong `data` dài quá
      30 ký tự.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: chọn sai board trong IDE.

    Xem thêm ở phụ lục B.

8. Mở lại **Tools → Serial Monitor**.
9. Nhấn nút **EN** (reset) của ESP32.
10. Xác nhận ESP32 đọc `config.yaml` và vào chế độ cấu hình WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![ESP32 khởi động và đọc config.yaml.](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## Cấu hình WiFi cho robot

Ở chế độ cấu hình (chế độ AP), ESP32 tự tạo điểm phát WiFi (hotspot) riêng tên `KAIA.AI`. Kết nối
vào đó và dùng một trang web để khai báo cho robot tên và mật khẩu WiFi của bạn, cùng địa chỉ IP của
máy tính chạy phần mềm ROS2.

1. LED trạng thái màu xanh dương của ESP32 **sáng liên tục** ở chế độ AP.

   ![LED trạng thái sáng liên tục: chế độ AP.](yt:tKfVU1n5TjA@4:04)

   | LED trạng thái | Robot đang làm gì |
   |---|---|
   | Sáng liên tục | Chế độ AP, chờ cấu hình WiFi |
   | Nhấp nháy chậm, mỗi giây một lần | Đang kết nối với WiFi của bạn |
   | Nhấp nháy rất chậm, 20 giây một lần | Đã kết nối WiFi, đang kết nối với máy tính chạy ROS2 |
   | Nhấp nháy nhanh | Đã kết nối với máy tính chạy ROS2 |

2. Trên máy tính, trong PowerShell hoặc `cmd.exe`, chạy:

    ```
    ipconfig
    ```

3. Ghi lại **IPv4 Address** trong mục **Wireless LAN adapter Wi-Fi** (`192.168.1.113` trong video),
   không lấy của VMware hay card mạng ảo khác.

   ![Ghi lại IPv4 Address của card Wi-Fi.](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. Kết nối máy tính với mạng mở **KAIA.AI**.

   ![Kết nối với KAIA.AI.](yt:tKfVU1n5TjA@4:34)

5. Truy cập `http://192.168.4.1` để mở **Kaia.ai Robot Configurator**.

   ![Kaia.ai Robot Configurator.](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. Nhập tên WiFi vào **SSID 2.4GHz** và mật khẩu vào **WiFi Password**.
7. Nhập địa chỉ IPv4 của máy tính từ bước 3 vào **Local PC IPv4** rồi nhấp **Connect**.

   ![Điền WiFi và IP máy tính, rồi nhấp Connect.](yt:tKfVU1n5TjA@5:06)

!!! warning "Chỉ dùng WiFi 2.4 GHz"
    ESP32 không dùng được 5 GHz. Nếu router của bạn có các tên mạng riêng, hãy nhập tên
    mạng 2.4 GHz (trong video là `NETGEAR48`, không phải `NETGEAR48_5G`).

8. Trang web hiển thị **Connecting to WiFi...** cùng các thiết lập đã lưu (`dest_port 8888` là cổng
   robot dùng để liên lạc với máy tính). Robot lưu các thiết lập vào `/network.yaml`, khởi động lại
   và kết nối vào WiFi của bạn:

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![Robot đã khởi động lại và kết nối vào WiFi của bạn.](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. Đảm bảo máy tính đã kết nối lại với WiFi của bạn trước khi tiếp tục.

!!! note "Nếu địa chỉ IP của máy tính thay đổi"
    Ví dụ sau khi khởi động lại router, robot vẫn vào được WiFi nhưng không tìm thấy máy tính. Hãy
    đặt lại thiết lập WiFi của robot (cuối chương này) và nhập địa chỉ mới.

## Khởi động phần mềm robot trên máy tính

1. Đảm bảo Docker Desktop đang chạy.

   ![Docker Desktop phải đang chạy.](yt:tKfVU1n5TjA@5:30)

2. Đảm bảo X server đang chạy; nó hiển thị các cửa sổ của phần mềm robot (RViz) trên desktop.
   Trong video là VcXsrv, khởi động bằng XLaunch: đặt **Display number** là `0`, rồi nhấp **Next**
   cho đến **Finish**.

   ![Trong XLaunch, đặt Display number là 0.](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. Mở Windows PowerShell và khởi động container phần mềm robot:

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![Khởi động container kaiaai/kaiaai:iron.](yt:tKfVU1n5TjA@5:54)

   Dấu nhắc lệnh đổi thành dạng `root@6028bbee19de:/ros_ws#`: một shell Linux bên trong container.
   Robot liên lạc với máy tính qua cổng 8888/udp, vì thế mới có `dest_port 8888`.

!!! tip "Nếu docker run bị lỗi"
    - `error during connect: ... dockerDesktopLinuxEngine ...`: mở Docker Desktop.
    - `Conflict. The container name "/makerspet" is already in use`: container của phiên trước vẫn
      đang chạy. Chạy `docker container stop makerspet` rồi thử lại. Lần sau, hãy thoát từng shell
      bằng `exit` thay vì đóng cửa sổ.
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`: khởi động lại máy tính.

## Chạy thử robot và kiểm tra động cơ

1. Mở Serial Monitor của Arduino để theo dõi thông báo của robot.
2. Kê robot lên một bệ, chẳng hạn một hộp nhỏ, để bánh xe quay tự do.

   ![Bánh xe nhấc khỏi mặt bàn.](yt:tKfVU1n5TjA@6:10)

3. Bật công tắc nguồn sang **bật** và nhấn **EN**. Robot kết nối vào WiFi của bạn và thử liên lạc
   với máy tính (`Connecting to Micro-ROS agent 192.168.1.113 ...`). Nếu không vào được WiFi, nhấn
   **EN** lần nữa.
4. Trong shell của container, chạy:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Chạy file launch cho robot thật.](yt:tKfVU1n5TjA@6:26)

5. Robot kết nối, và Serial Monitor định kỳ in trạng thái:

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![Robot báo trạng thái trong Serial Monitor.](frames/telem_robot_status.jpg)

6. LED trạng thái giờ nhấp nháy nhanh.

!!! tip "Đọc dòng trạng thái"
    `Telem` cho biết tốc độ LiDAR, tốc độ bánh xe, điện áp pin và cường độ tín hiệu WiFi (RSSI).
    **LiDAR RPM không được bằng 0.** Nếu nó cứ ở `0.00`, hãy kiểm tra dây LiDAR và xem `config.yaml`
    có khớp với LiDAR của bạn không (mặc định là LD14P).

!!! update "Cập nhật sau khi quay video: phần mềm diệt virus"
    Phần mềm diệt virus có thể chặn kết nối của robot tới máy tính. Avast trên máy tôi bắt đầu chặn
    các cổng này từ tháng 12 năm 2025. Nếu robot vào được WiFi nhưng không bao giờ kết nối được với
    máy tính, hãy thử tắt phần mềm diệt virus.

!!! tip "Đã kết nối WiFi nhưng chưa kết nối được với máy tính?"
    Nếu `Connecting to Micro-ROS agent ...` cứ lặp lại mà không có `success`:

    - Kiểm tra `physical.launch.py` đang chạy trong container.
    - Kiểm tra robot và máy tính cùng một mạng, và mạng đó không chặn các thiết bị giao tiếp với
      nhau (cách ly client, “client isolation”), như mạng ở quán cà phê, nhà hàng và trường đại học
      thường làm.
    - Kiểm tra địa chỉ IP của máy tính không bị thay đổi.
    - Đảm bảo máy tính chấp nhận kết nối đến từ mạng nội bộ và phần mềm diệt virus không chặn
      chúng (xem khung ở trên).

    Xem thêm ở phụ lục B.

7. Trong Windows Terminal, nhấn **Alt+Shift+-** để chia cửa sổ theo chiều ngang, mở thêm một khung
   (pane) PowerShell thứ hai.
8. Nhấp vào khung đó và mở một shell khác trong container đang chạy:

    ```
    docker exec -it makerspet bash
    ```

9. Chạy ứng dụng điều khiển từ xa:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![Shell thứ hai trong container chạy teleop_keyboard.](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "Nâng cao: lịch sử lệnh"
    Trong shell của container, nhấn phím mũi tên **lên** và **xuống** để duyệt qua các lệnh robot
    thường dùng. Chúng đã được nạp sẵn vào lịch sử bash khi Docker image được build.

10. Khi đang chọn khung teleop, điều khiển bánh xe:
    - Nhấn **w** nhiều lần để tăng tốc tiến tới mức tối đa. Theo dõi RPM của bánh xe tăng lên trong
      Serial Monitor.
    - Nhấn **x** vài lần để giảm tốc và lùi lại.
    - Nhấn **space** để dừng, rồi **d** để quay sang phải.
    - Nhấn **space** để dừng, rồi **a** để quay sang trái.
    - Nhấn **space** để dừng.

    ![Bánh xe quay ở tốc độ tối đa.](yt:tKfVU1n5TjA@7:12)

Nếu cả hai bánh quay đúng chiều, động cơ hoạt động tốt. Nếu một bánh không quay, quay ngược chiều
hoặc chỉ chạy hết tốc độ, xem phụ lục B.

## Kiểm tra LiDAR

1. Tắt nguồn và rút cáp USB.
2. Bắt vít LiDAR trở lại các cột đỡ LiDAR bằng **vít M3 lục giác đầu tròn**.

   ![Gắn lại LiDAR.](yt:tKfVU1n5TjA@7:48)

3. Nhấp vào bên trong một khung PowerShell và nhấn **Alt+Shift+-** để chia khung. Nếu khung mới mở
   sai chỗ, gõ `exit` trong khung đó rồi thử lại.
4. Mở thêm một shell container và khởi động phần hiển thị LiDAR:

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Shell thứ ba mở RViz.](yt:tKfVU1n5TjA@8:14)

   Một cửa sổ RViz trống hiện ra.

5. Bật robot. Các chấm trắng trong RViz là những gì LiDAR nhìn thấy; mũi tên đỏ cho biết hướng
   robot đang quay mặt về.

   ![Dữ liệu quét LiDAR trực tiếp trong RViz.](yt:tKfVU1n5TjA@8:41)

!!! warning "RViz không mở?"
    `could not connect to display host.docker.internal:0.0` nghĩa là X server chưa chạy. Khởi động
    nó (display number 0) rồi chạy lại lệnh.

!!! note
    Thỉnh thoảng xuất hiện các dòng `message(s) lost` và `RESULT_CRC_ERROR` là bình thường khi dùng
    WiFi. Để chúng ít xảy ra, hãy cho robot tín hiệu WiFi mạnh và giữ mạng ít tải trong khi robot
    chạy: ví dụ, đừng xem video trực tuyến trên máy tính hay điện thoại khác cùng mạng WiFi.

## Tắt máy

1. Tắt robot.
2. Nhấn **Ctrl+C** trong từng shell.
3. Gõ `exit` trong từng shell. Thoát shell `docker run` sẽ dừng container, và `--rm` sẽ xóa nó để
   lần sau tên container vẫn dùng được.

Tiếp theo, bạn sẽ lập bản đồ nơi ở và cho robot tự hành, tránh vật cản.

## Đặt lại thiết lập WiFi của robot

Để đổi mạng WiFi hoặc địa chỉ IP của máy tính:

1. Cấp nguồn cho ESP32 (qua USB hoặc pin).
2. Nhấn **EN**, rồi trong vòng 1 giây nhấn giữ **BOOT**. LED nhấp nháy rất nhanh.
3. Giữ nút cho đến khi LED sáng liên tục.
4. Thả **BOOT**. ESP32 khởi động lại vào chế độ AP; cấu hình lại WiFi như ở trên.

<div class="pair" markdown="1">
![Nhấn EN, rồi giữ BOOT.](yt:tKfVU1n5TjA@9:16)
![Thả BOOT: chế độ cấu hình WiFi.](yt:tKfVU1n5TjA@9:24)
</div>

Tài liệu đầy đủ và hướng dẫn khắc phục sự cố:
[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/) và phụ lục B.
