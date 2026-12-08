# 4. Lái robot để lập bản đồ nơi ở của bạn

Video (tiếng Anh): [Map your room Step by Step using Arduino/ROS2 self-driving robot](https://youtu.be/7uo4BGxWHCA)
{: .video-link }

Trong chương này, bạn lái robot đi khắp nhà bằng bàn phím máy tính trong khi ROS2 dựng bản đồ từ
các lần quét LiDAR, rồi lưu bản đồ vào máy tính. Ở chương sau, robot dùng bản đồ này để tự lái.

Bạn cần robot đã lắp ráp, đã nạp firmware và đã kết nối (chương 1–3), cùng Docker Desktop, VcXsrv
và PowerShell trên máy tính Windows. Lập bản đồ một hoặc hai phòng mất khoảng 15–30 phút.

![Robot lập bản đồ các phòng bằng LiDAR, rồi tự lái theo bản đồ đó.](yt:7uo4BGxWHCA@0:05)

## Chuẩn bị nơi ở

LiDAR chỉ thấy một lát cắt mỏng nằm ngang ở độ cao tia laser của nó, nên có những thứ nó không nhìn
thấy.

!!! update "Cập nhật sau khi quay video"
    - Che chắn, chẳng hạn bằng bìa các-tông, những vật LiDAR không phát hiện được: vật màu đen
      (không phản xạ), trong suốt, quá thấp so với mặt phẳng laser, rất mảnh hoặc thưa (lưới mắt
      nhỏ), bị chiếu sáng mạnh bởi ánh sáng hồng ngoại gần (ánh nắng, bóng đèn sợi đốt), gương hoặc
      vật phản xạ mạnh.
    - Robot không đi qua được thảm dày hoặc ngưỡng cửa cao hơn khoảng 5 mm (1/5″).
    - Giữ nguyên khung cảnh khi lập bản đồ; ví dụ, đừng mở hay đóng cửa.
    - Dọn bớt đồ đạc và chừa nhiều khoảng trống giữa các vật cản.
    - Che chắn các đường dốc nghiêng. Dốc làm nghiêng mặt phẳng laser và làm hỏng bản đồ.

## Khởi chạy phần mềm robot

1. Kiểm tra Docker Desktop đang chạy.

2. Khởi động X server mà RViz cần để mở cửa sổ: chạy XLaunch, giữ **Multiple windows**, đặt
   **Display number** là `0`, nhấp **Next** qua các bước còn lại rồi **Finish**. Biểu tượng của nó
   xuất hiện ở khay hệ thống.

    ![Trong XLaunch, đặt Display number bằng 0.](yt:7uo4BGxWHCA@0:50#crop=0.05,0,0.9,0.62)

3. Mở Windows PowerShell.
4. Nhấp vào cửa sổ PowerShell và nhấn **Alt+Shift+-** để chia đôi theo chiều ngang. Lặp lại cho đến
   khi có ba khung: trên, giữa và dưới.

5. Trong cửa sổ **trên**, khởi chạy phần mềm robot:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    So với chương 3, lệnh này thêm `-v c:\maps:/root/maps`, chia sẻ thư mục `C:\maps` trên Windows
    với `/root/maps` (`~/maps`) trong container. Nếu không có nó, `--rm` sẽ xóa bản đồ của bạn khi
    container thoát.

    ![Khởi động Docker image với thư mục maps được chia sẻ.](yt:7uo4BGxWHCA@1:23)

6. Trong cửa sổ **giữa** và **dưới**, mở shell trong cùng container:

    ```
    docker exec -it makerspet bash
    ```

    Mỗi cửa sổ hiện dấu nhắc `root@...:/ros_ws#`.

    ![Mở thêm hai shell bằng docker exec.](yt:7uo4BGxWHCA@1:30)

7. Nhấp vào `https://github.com/kaiaai/kaiaai` trong thông báo khởi động và cuộn đến
   **Command cheat sheets** › **Operate a physical robot** để sao chép và dán lệnh.

    ![Bảng tra cứu lệnh cho robot thật.](yt:7uo4BGxWHCA@1:44#crop=0,0,0.42,1)

## Chạy thử robot

1. Trong cửa sổ **trên**, khởi động ROS2 và micro-ROS agent mà robot kết nối tới:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

    ![Khởi chạy ROS2 và micro-ROS trong cửa sổ trên.](yt:7uo4BGxWHCA@1:52)

2. Bật robot và đặt nó xuống sàn.

    <div class="pair" markdown="1">
    ![Bật công tắc nguồn.](yt:7uo4BGxWHCA@1:58)
    ![Đặt robot xuống sàn.](yt:7uo4BGxWHCA@2:02)
    </div>

3. Khi robot kết nối, cửa sổ trên in ra các thông báo của nó, kể cả model LiDAR.

    ![Robot đã kết nối.](yt:7uo4BGxWHCA@2:07#crop=0.59,0,0.41,0.28)

!!! note
    Thỉnh thoảng xuất hiện dòng `message(s) lost` và `RESULT_CRC_ERROR` là bình thường qua WiFi. Để
    chúng ít xuất hiện, hãy cho robot tín hiệu WiFi mạnh và giữ mạng yên tĩnh khi robot chạy: ví dụ,
    đừng xem video trực tuyến trên máy tính hay điện thoại khác dùng cùng mạng WiFi.

## Bắt đầu điều khiển từ xa và lập bản đồ

1. Trong cửa sổ **dưới**, khởi chạy điều khiển từ xa bằng bàn phím:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

    ![Khởi chạy teleop trong cửa sổ dưới.](yt:7uo4BGxWHCA@2:15)

2. Trong cửa sổ **giữa**, khởi chạy Nav2 cùng SLAM (định vị và lập bản đồ đồng thời) và RViz:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

    ![Khởi chạy lập bản đồ trong cửa sổ giữa.](yt:7uo4BGxWHCA@2:27)

3. Sau vài giây, RViz mở ra và hiển thị bản đồ bắt đầu hình thành.

    ![Bản đồ bắt đầu hình thành quanh robot.](yt:7uo4BGxWHCA@2:38)

!!! note
    Bảng tra cứu lệnh còn ghi `ros2 launch kaiaai_bringup cartographer.launch.py` trong mục
    “Create a map while driving manually”. Video dùng `navigation.launch.py slam:=True`.

## Lái robot đi khắp nơi để lập bản đồ

1. Nhấp vào cửa sổ **dưới** để nó nhận các phím bạn nhấn.
2. Lái robot:

    | Phím | Tác dụng |
    |---|---|
    | `w` / `x` | tăng / giảm vận tốc thẳng (tiến) |
    | `a` / `d` | tăng / giảm vận tốc góc (quay) |
    | `s` | đi thẳng |
    | `CAPS` | bước lớn |
    | `Space` | dừng ngay |
    | `CTRL-C` | thoát |

    Mỗi phím thay đổi tốc độ theo từng bước; robot tiếp tục chạy cho đến khi bạn đổi tốc độ hoặc
    nhấn `Space`.

    ![Các phím điều khiển từ xa.](yt:7uo4BGxWHCA@2:30#crop=0.59,0.52,0.41,0.38)

3. Lái càng chậm càng tốt. Video dùng 0.05 m/s và 0.2 rad/s, tức nhấn một hoặc hai lần từ trạng
   thái đứng yên.

    ![Lái chậm để có bản đồ tốt hơn.](yt:7uo4BGxWHCA@2:53)

4. Đi qua mọi phòng, men theo tường và vòng quanh đồ đạc, cho đến khi bản đồ không còn chỗ trống.

    ![Bản đồ lớn dần khi robot khám phá (tốc độ 16×).](yt:7uo4BGxWHCA@3:10)

!!! update "Cập nhật sau khi quay video"
    **Bản đồ bị lệch hoặc méo?** Lái và quay chậm; chuyển động nhanh làm SLAM lệch nặng. Kiểm tra
    cảm biến bằng `ros2 launch kaiaai_bringup monitor_robot.launch.py`, và bắt đầu với một căn phòng
    đơn giản (một vật cản ở giữa).

    **Bản đồ bị méo hoặc robot trôi lệch khỏi bản đồ?** Có lẽ tốc độ bánh xe không khớp với lệnh,
    thường do PPR (số xung mỗi vòng) của encoder trong `config.yaml` bị sai. Đọc giá trị bằng
    `ros2 param get /pet motor.encoder.ppr`. Để đo, hãy đếm số xung encoder trong một vòng quay bánh
    xe rồi chia cho 4 (firmware nhân PPR với 4 vì đếm cả các sườn xung vuông pha). Đặt PPR đúng và
    Max RPM mà động cơ đạt được, rồi nạp lại dữ liệu sketch.

    **Dữ liệu quét trượt sang ngang khi robot đi thẳng?** Nếu chuyển động quay trông đúng và
    odometry đã được hiệu chỉnh, LiDAR đang được lắp xoay lệch so với frame của nó trong URDF. Cộng
    độ lệch yaw vào rpy của laser joint; với LiDAR lắp xoay 180°, cộng 3.14 rad.

## Lưu bản đồ và tắt máy

1. Nhấp vào cửa sổ **dưới** và nhấn **Ctrl+C** để dừng điều khiển từ xa.

2. Trong cùng cửa sổ đó, lưu bản đồ:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

    Lệnh này ghi `map.pgm` (ảnh bản đồ) và `map.yaml` (độ phân giải và gốc tọa độ) vào `C:\maps`.
    Chờ đến khi thấy `Map saved successfully`.

    ![Lưu bản đồ.](yt:7uo4BGxWHCA@4:23.5)

    ![Đã lưu bản đồ thành công.](yt:7uo4BGxWHCA@4:25#crop=0.59,0.52,0.41,0.48)

3. Nhấn **Ctrl+C** trong cửa sổ giữa và cửa sổ trên, rồi chờ các tiến trình kết thúc.

    ![Dừng mọi tác vụ bằng Ctrl+C.](yt:7uo4BGxWHCA@4:30)

4. Gõ `exit` trong từng shell và đóng PowerShell.
5. Tắt robot.

!!! update "Cập nhật sau khi quay video"
    `--rm` bỏ đi mọi thay đổi bên trong container (bản đồ của bạn vẫn an toàn trong `C:\maps`). Để
    giữ các thay đổi khác, chẳng hạn file cấu hình đã sửa, hãy commit container đang chạy từ một cửa
    sổ PowerShell khác *trước khi* thoát khỏi nó:

    ```
    docker container commit makerspet kaiaai/kaiaai:iron
    ```

    Đừng commit hay công bố một image chứa thông tin bí mật như thông tin đăng nhập WiFi của bạn.

## Xem bản đồ

1. Mở File Explorer và gõ `C:\maps` vào thanh địa chỉ.

    ![Mở C:\maps trong File Explorer.](yt:7uo4BGxWHCA@4:58#crop=0,0.33,1,0.67)

    ![map.pgm và map.yaml.](yt:7uo4BGxWHCA@5:03#crop=0,0.33,1,0.45)

2. Mở `map.pgm` bằng một trình xem ảnh đọc được PGM: GIMP for Windows
   (https://www.gimp.org/downloads/) như trong video, hoặc XnView nhẹ hơn. Màu trắng là chỗ trống,
   màu đen là vật cản, màu xám là vùng chưa khám phá.

    ![Bản đồ trong GIMP.](yt:7uo4BGxWHCA@5:12)

3. Nếu bản đồ hiện bị xoay, hãy dùng **View › Flip & Rotate › Rotate 90° counter-clockwise** (hoặc
   tùy chọn phù hợp) trong GIMP.
   Thao tác này chỉ xoay phần hiển thị, không thay đổi file.

    ![Xoay phần hiển thị trong GIMP.](yt:7uo4BGxWHCA@5:18)

!!! tip
    Đừng sửa rồi lưu lại `map.pgm`. Ở chương sau, robot dùng nó cùng với `map.yaml`.

Một bản đồ sạch có tường thẳng, đường viền khép kín và ít đốm lạc. Nếu bản đồ của bạn lộn xộn hơn
nhiều, hãy dọn bớt đồ đạc, lái chậm hơn và lập bản đồ lại.

![Một bản đồ sạch.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Tiếp theo: để robot tự lái theo bản đồ này.
