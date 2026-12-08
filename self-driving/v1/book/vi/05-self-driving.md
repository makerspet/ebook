# 5. Để robot tự khám phá và tự hành

Video (tiếng Anh): [Arduino/ROS2 robot self-drives - operation instructions](https://youtu.be/81-9q7QfkHs)
{: .video-link }

Giờ robot của bạn tự lái. Trước tiên, nó khám phá nơi ở của bạn và dựng bản đồ. Sau đó bạn lưu bản
đồ và nhấp vào bất kỳ điểm nào trong RViz; robot lập kế hoạch đường đi, chạy đến đó và lách qua các
vật cản.

Robot của bạn cần được lắp ráp, chạy thử và kết nối với WiFi và máy tính. Chương 4 sẽ giúp ích: nó
dùng cùng Docker image, terminal và RViz. Hãy dành khoảng 30 phút, phần lớn là để xem robot khám
phá.

![Robot tự lái vào gầm ghế; RViz hiển thị bản đồ và đường đi đã lập.](yt:RCPUQmvS37Q@0:14)

## Chuẩn bị nơi ở

LiDAR chỉ thấy vật cản trong một mặt phẳng nằm ngang, ở độ cao của cảm biến; mọi thứ thấp hơn đều vô
hình với nó. Robot cũng bị kẹt trên thảm dày và ngưỡng cửa cao.

1. Dọn các vật thấp đi, hoặc che chúng bằng bìa các-tông để LiDAR nhìn thấy.
2. Dọn đi hoặc che chắn thảm dày và ngưỡng cửa cao.

![Che các vật cản thấp bằng bìa các-tông, hoặc dọn chúng đi.](yt:81-9q7QfkHs@0:44)

![Dọn thảm dày đi.](yt:81-9q7QfkHs@0:46)

!!! update "Cập nhật sau khi quay video"
    Chuẩn bị thêm những điều sau:

    - Che chắn (ví dụ bằng bìa các-tông) những vật LiDAR không phát hiện được: vật màu đen (không
      phản xạ), trong suốt, quá thấp so với mặt phẳng laser, quá nhỏ (như lưới thưa mắt nhỏ), gương
      và vật phản xạ mạnh, và vật dưới ánh sáng hồng ngoại gần mạnh (ánh nắng, bóng đèn sợi đốt).
    - Robot không đi qua được thảm dày hoặc ngưỡng cửa cao hơn khoảng 5 mm (1/5″).
    - Giữ nguyên khung cảnh khi lập bản đồ; ví dụ, đừng mở hay đóng cửa.
    - Dọn bớt đồ đạc và chừa nhiều khoảng trống giữa các vật cản.
    - Che chắn các đường dốc nghiêng: chúng làm nghiêng mặt phẳng laser của LiDAR và làm hỏng bản
      đồ.

## Khởi chạy phần mềm robot

Bạn sẽ dùng ba cửa sổ lệnh: một cho Docker container và kết nối với robot, một cho lập bản đồ và
điều hướng, và một cho khám phá và lưu bản đồ.

1. Mở Windows PowerShell, nhấp vào cửa sổ và nhấn **Alt+Shift+-** để chia đôi theo chiều ngang.
   Lặp lại cho đến khi có ba khung: trên, giữa và dưới.

2. Trong cửa sổ trên, khởi chạy Docker image:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   `-v c:\maps:/root/maps` chia sẻ thư mục `c:\maps` trên máy tính với container, nên bản đồ đã
   lưu vẫn còn khi container dừng.

![Khởi chạy Docker image trong cửa sổ trên.](yt:81-9q7QfkHs@1:16)

!!! tip
    Hãy khởi động X server trước: mở **XLaunch** từ desktop với display number `0` (chương 2). Không
    có nó, RViz không mở được cửa sổ.

!!! update "Cập nhật sau khi quay video"
    Ngoài `kaiaai/kaiaai:iron`, còn có image ROS 2 Jazzy là `kaiaai/kaiaai:jazzy`. Để dùng nó, hãy
    đổi tag ở cuối lệnh.

3. Ctrl-nhấp vào liên kết trợ giúp `https://github.com/kaiaai/kaiaai` mà container in ra. Mọi lệnh
   trong chương này đều nằm ở mục **Command cheat sheets** tại đó, sẵn sàng để sao chép và dán.

![Ctrl-nhấp vào liên kết trợ giúp để mở bảng tra cứu lệnh.](yt:81-9q7QfkHs@1:24)

4. Trong mỗi cửa sổ còn lại, mở một shell Bash bên trong container:

    ```
    docker exec -it makerspet bash
    ```

![Mở shell Bash trong cửa sổ giữa và dưới.](yt:81-9q7QfkHs@1:30)

## Kết nối với robot

1. Trong cửa sổ trên, khởi chạy kết nối với robot:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

![Khởi chạy kết nối với robot trong cửa sổ trên.](yt:81-9q7QfkHs@1:48)

2. Bật robot và đặt nó xuống sàn. Khi robot kết nối với WiFi và máy tính, cửa sổ trên in ra các
   thông báo của nó.

![Robot đã kết nối: cửa sổ trên hiển thị các thông báo của nó.](yt:81-9q7QfkHs@2:02)

## Để robot khám phá và tạo bản đồ

1. Trong cửa sổ giữa, khởi chạy lập bản đồ, điều hướng và hiển thị. `slam:=True` dựng bản đồ mới
   trong khi điều hướng (SLAM: định vị và lập bản đồ đồng thời):

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

![Khởi chạy lập bản đồ và điều hướng trong cửa sổ giữa.](yt:81-9q7QfkHs@2:14)

2. RViz mở ra với phần đầu của bản đồ và bảng **Navigation 2** ở bên trái.

![RViz với phần đầu của bản đồ và bảng Navigation 2.](yt:81-9q7QfkHs@2:24#crop=0.18,0,0.82,1)

3. Trong cửa sổ dưới, khởi chạy khám phá:

    ```
    ros2 launch explore_lite explore.launch.py
    ```

![Khởi chạy khám phá trong cửa sổ dưới.](yt:81-9q7QfkHs@2:34)

4. Xem robot khám phá. Phần mềm liên tục gửi robot đến các *vùng biên* (frontier), tức ranh giới
   giữa vùng đã lập bản đồ và vùng chưa biết, cho đến khi không còn gì để khám phá.

![Bản đồ lớn dần khi robot khám phá.](yt:81-9q7QfkHs@2:52)

5. Khi không còn vùng biên nào, robot quay về điểm xuất phát và cửa sổ dưới báo
   `All frontiers traversed/tried out, stopping.`

![Khám phá xong: bản đồ đã hoàn chỉnh.](yt:81-9q7QfkHs@2:56)

## Lưu bản đồ

1. Nhấn Ctrl-C trong cửa sổ dưới để dừng khám phá.

2. Trong cùng cửa sổ đó, lưu bản đồ:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

3. Tìm dòng `Map saved successfully`. Bản đồ gồm hai file, `/root/maps/map.pgm` (ảnh bản đồ) và
   `/root/maps/map.yaml` (thiết lập của nó), cũng có trong `c:\maps` trên máy tính của bạn.

![Trình lưu bản đồ báo thành công.](yt:81-9q7QfkHs@3:24#crop=0.615,0.52,0.385,0.48)

## Gửi robot đến một điểm đích

Điều hướng vẫn đang chạy với bản đồ mới, nên bạn có thể gửi robot đi ngay.

1. Nhấp **Nav2 Goal** trên thanh công cụ RViz.

![Nhấp Nav2 Goal.](yt:81-9q7QfkHs@3:24)

2. Nhấp và giữ chuột trên bản đồ tại nơi bạn muốn robot đến.
3. Kéo để đặt hướng robot sẽ quay mặt khi đến nơi (mũi tên xanh lá).
4. Thả chuột và xem robot tự lái.

<div class="pair" markdown="1">
![Nhấp và giữ tại điểm đích.](yt:81-9q7QfkHs@3:26)
![Kéo để đặt hướng, rồi thả chuột.](yt:81-9q7QfkHs@3:28)
</div>

![Robot đi theo đường đã lập (đường mảnh) đến điểm đích.](yt:81-9q7QfkHs@3:30)

5. Thử thêm vài điểm đích khác.

## Tự lái với bản đồ đã lưu

Lần sau, bỏ qua bước khám phá và tải bản đồ đã lưu.

1. Nhấn Ctrl-C trong cửa sổ giữa để dừng lập bản đồ và điều hướng.

2. Trong cửa sổ giữa, khởi chạy điều hướng với bản đồ đã lưu:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml
    ```

![Khởi chạy điều hướng với bản đồ đã lưu.](yt:81-9q7QfkHs@4:06)

3. RViz hiển thị bản đồ đã lưu. Robot chưa biết mình đang ở đâu, nên bảng **Navigation 2** hiện
   `unknown`.

4. Nhấp **2D Pose Estimate** trên thanh công cụ.

![Nhấp 2D Pose Estimate.](yt:81-9q7QfkHs@4:20)

5. Nhấp và giữ tại vị trí *hiện tại* của robot trên bản đồ, kéo theo hướng robot đang quay mặt, rồi
   thả chuột.

![Nhấp tại vị trí của robot và kéo cho khớp với hướng của nó.](yt:81-9q7QfkHs@4:28)

6. Một đám mũi tên xanh lá xuất hiện: đó là các phỏng đoán của robot về vị trí của nó. Đám này thu
   hẹp lại khi robot di chuyển và so khớp dữ liệu LiDAR với bản đồ. Robot đã sẵn sàng.

![Đám hạt màu xanh lá thể hiện vị trí ước lượng.](yt:81-9q7QfkHs@4:32)

7. Đặt điểm đích bằng **Nav2 Goal** như trước.

8. Bảng **Navigation 2** cho biết điều hướng và định vị có đang `active` hay không, thời gian dự
   kiến đến nơi (ETA), quãng đường còn lại, thời gian đã đi và số lần phục hồi (recovery).

![Bảng Navigation 2 hiển thị trạng thái điều hướng.](yt:81-9q7QfkHs@4:50#crop=0,0.08,0.3,0.5)

<div class="page-break"></div>

## Tắt máy

1. Nhấn Ctrl-C trong từng cửa sổ.

2. Gõ `exit` trong cửa sổ trên để dừng Docker container. Container được khởi động với `--rm`, nên
   nó bị xóa; bản đồ của bạn vẫn an toàn trong `c:\maps`.

3. Đóng PowerShell.

## Nếu điều hướng thất bại: lỗi “Goal Failed”

**Goal Failed** nghĩa là robot không tìm được đường đi an toàn đến điểm đích. Thường là do các vật
cản quá sát nhau. Robot cần nhiều khoảng trống quanh mình: nếu đường đi đi quá gần một vật cản, dù
không chạm vào, robot vẫn từ chối di chuyển.

Cách khắc phục:

- Tạo một bản đồ sạch. Nếu bản đồ bị lệch hoặc lộn xộn, hãy lập lại, lái thật chậm.
- Dọn bớt vật cản.
- Chừa nhiều khoảng trống giữa các vật cản còn lại.

![Một bản đồ đẹp và sạch.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

!!! warning
    Điều hướng cũng thất bại nếu máy tính của bạn quá chậm. Hãy để ý các lỗi như
    `Transform data too old when converting from odom to map`: xử lý odometry mất quá nhiều thời
    gian. Đóng các chương trình nặng khác, hoặc dùng máy tính nhanh hơn.

## Tinh chỉnh điều hướng

Để tinh chỉnh việc lập bản đồ và điều hướng, hãy sửa `navigation.yaml`. Bên trong container, file
nằm ở đây:

```
/ros_ws/src/makerspet_mini/config/navigation.yaml
```

Tinh chỉnh đòi hỏi thử nghiệm; hãy tìm “ROS2 Nav2 tuning” để xem các bài hướng dẫn. Những thiết lập
bạn nhiều khả năng sẽ thay đổi:

- **Tốc độ.** Controller của Nav2, chứ không phải teleop, quyết định tốc độ khi tự hành. Trong
  `controller_server`, ở mục `FollowPath`:
  - `max_vel_x`: tốc độ tiến tối đa, tính bằng m/s (mặc định 0.22). Tăng dần, ví dụ lên 0.30, và
    đặt `max_speed_xy` bằng cùng giá trị.
  - `max_vel_theta`: tốc độ quay tối đa, tính bằng rad/s (mặc định 1.0).
  - `acc_lim_x` và `acc_lim_theta`: tùy chọn, để đạt tốc độ mục tiêu nhanh hơn.
- **Bán kính inflation.** Khoảng cách robot giữ với vật cản. Lớn hơn thì an toàn hơn nhưng gây nhiều
  lỗi “Goal Failed” hơn ở chỗ chật hẹp.

!!! warning
    Giữ `max_vel_x` thấp hơn hẳn 0.4 m/s, giới hạn cơ khí của hệ truyền động (động cơ 200 RPM, giảm
    tải 90%). Tốc độ cao hơn cũng khiến bộ lập kế hoạch có ít thời gian phản ứng hơn, nên hãy tăng
    các giá trị từng chút một và thử lại sau mỗi thay đổi.

Khởi động lại lệnh launch điều hướng (Ctrl-C, rồi launch lại) để áp dụng thay đổi. Container `--rm`
mất các chỉnh sửa của bạn khi nó dừng; để giữ lại, hãy commit nó vào image từ một cửa sổ lệnh
Windows trước khi thoát:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

!!! tip
    Bạn tìm được giá trị tốt hơn mặc định trong `navigation.yaml`? Hãy chia sẻ trên diễn đàn hỗ trợ
    Maker's Pet.

!!! note "Chạy nhiều robot cùng lúc"
    Chạy một Docker container cho mỗi robot, mỗi container có `--name` và cổng UDP trên máy chủ
    riêng, rồi trỏ cấu hình WiFi của từng robot đến cổng của nó. Ví dụ (các tùy chọn khác như trên):

    ```
    docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
    docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
    ```

    Sau đó mở shell bằng `docker exec -it makerspet1 bash` hoặc `docker exec -it makerspet2 bash`.
