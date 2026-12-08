# 6. Thực hành trên mô phỏng (không cần robot)

Video (tiếng Anh): [Simulate Arduino/ROS2 LiDAR robot using ROS2 Gazebo](https://youtu.be/7RVY4gUWgz4)
{: .video-link }

Bài viết đi kèm (tiếng Anh): [Tutorial: Map, Navigate ROS2 Robot in Simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
{: .video-link }

Bạn có thể làm chương này bất cứ lúc nào sau khi cài phần mềm trên máy tính, kể cả trước khi nhận
được bộ kit. Một robot Maker's Pet Mini mô phỏng chạy quanh một phòng khách mô phỏng trong Gazebo,
một trình mô phỏng robot 3D. Robot “nhìn” bằng một LiDAR mô phỏng và chạy cùng phần mềm lập bản đồ
(SLAM) và điều hướng (Nav2) của ROS2 như robot thật. Bạn sẽ:

1. khởi động Docker container và mô phỏng Gazebo,
2. lái robot bằng bàn phím,
3. khởi chạy SLAM và Nav2 và xem bản đồ hình thành trong RViz,
4. gửi robot đến các điểm đích trên bản đồ cho đến khi khám phá hết căn phòng,
5. lưu bản đồ vào máy tính.

Mất khoảng 15 phút khi phần mềm đã được cài. Video được quay trên Windows; sách cũng kèm các lệnh
Ubuntu từ bài viết đi kèm.

!!! note "Cần chuẩn bị trước"
    - **Máy tính Windows:** WSL2, Docker Desktop, X server VcXsrv (XLaunch), Windows PowerShell và
      Docker image `kaiaai/kaiaai:iron`, cài như ở chương 2.
    - **Máy tính Ubuntu:** Docker Engine, Terminator và image `kaiaai/kaiaai:iron`, như ở chương 8.
    - Dù dùng máy nào, hãy bỏ qua các bước về Arduino và firmware.
    - Không bắt buộc: [XnView](https://www.xnview.com/) (hoặc bất kỳ trình xem `.pgm` nào) để xem
      bản đồ đã lưu.

## Khởi động Docker, X server và PowerShell (Windows)

1. Khởi động **Docker Desktop** và chờ đến khi nó xong bước “Starting the Docker Engine…”.
2. Trên thẻ **Images**, kiểm tra xem `kaiaai/kaiaai` với tag `iron` có trong danh sách không. Nếu
   không, hãy pull image như ở chương 2.

![Docker Desktop đang chạy với image kaiaai/kaiaai:iron.](yt:7RVY4gUWgz4@0:32)

3. Khởi động **XLaunch**. Giữ **Multiple windows**, đặt **Display number** là `0` (không phải mặc
   định `-1`) và hoàn tất trình hướng dẫn như ở chương 2. Cửa sổ Gazebo và RViz sẽ hiện trên X
   server này.

![Trong XLaunch, đặt display number bằng 0.](yt:7RVY4gUWgz4@0:42#crop=0,0,0.36,0.45)

<div class="page-break"></div>

4. Khởi động **Windows PowerShell**.

!!! tip
    Lệnh `docker run` bên dưới chia sẻ thư mục `C:\maps` với container dưới tên `/root/maps`, nên
    bản đồ bạn lưu trong Docker sẽ nằm trên máy tính của bạn.

## Khởi chạy Docker container

1. Trong PowerShell, khởi động container (sao chép lệnh từ bài viết đi kèm để tránh gõ sai):

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   Dấu nhắc đổi thành dạng `root@655461ab2cde:/ros_ws#`. `--name makerspet` cho phép bạn mở thêm
   terminal trong cùng container sau này.

![Container đang chạy; dấu nhắc bắt đầu bằng root@.](yt:7RVY4gUWgz4@1:36#crop=0.5,0,0.5,0.3)

2. Mở thêm hai terminal. Tôi chia cửa sổ thành các khung (trong Windows Terminal, nhấn
   **Alt+Shift+-**); dùng thẻ hoặc cửa sổ riêng cũng được.
3. Trong mỗi terminal mới, vào container đang chạy:

    ```
    docker exec -it makerspet bash
    ```

![Khung thứ hai được mở trong cùng container bằng docker exec.](yt:7RVY4gUWgz4@1:58#crop=0.5,0,0.5,0.7)

!!! warning
    Khung hoặc thẻ mới khởi động ở PowerShell thông thường (`PS C:\Users\...>`), nơi các lệnh ROS2
    không chạy. Hãy chạy `docker exec -it makerspet bash` trước và kiểm tra dấu nhắc bắt đầu bằng
    `root@`. Tôi đã mắc lỗi này trong video.

![Ối: lệnh ros2 này được gõ vào PowerShell. Hãy chạy docker exec trước.](yt:7RVY4gUWgz4@3:56#crop=0.5,0.25,0.5,0.25)

### Trên máy tính Ubuntu

Thay vào đó, dùng các lệnh sau từ bài viết đi kèm (chia Terminator thành ba terminal):

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

```
sudo docker exec -it makerspet bash
```

Bản đồ được lưu vào `~/maps`.

## Khởi chạy mô phỏng Gazebo

1. Trong terminal container thứ nhất, khởi động thế giới mô phỏng:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Chờ cửa sổ Gazebo; lần khởi động đầu mất một lúc. Terminal in ra
   `Successfully spawned entity [makerspet_mini]`.

<div class="pair" markdown="1">
![Gazebo đang khởi động.](yt:7RVY4gUWgz4@2:08)
![Phòng khách mô phỏng; robot là chiếc đĩa đỏ nhỏ gần mép dưới.](yt:7RVY4gUWgz4@2:24)
</div>

!!! note
    Bỏ qua các lỗi ALSA / `Could not open playback device`: trong Docker không có card âm thanh.

!!! tip "Di chuyển góc nhìn trong Gazebo"
    Con lăn chuột để phóng to, kéo chuột để di chuyển khung nhìn. Quả bóng đỏ lớn chỉ là một đồ vật;
    robot là chiếc đĩa đỏ nhỏ có LiDAR màu đen ở trên.

## Lái robot bằng tay

1. Trong terminal container thứ hai, khởi động teleop bằng bàn phím:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

2. Chương trình liệt kê các phím:

   - `w` / `x`: tăng / giảm tốc độ thẳng (tiến)
   - `a` / `d`: tăng / giảm tốc độ góc (quay)
   - `s`: đi thẳng (ngừng quay)
   - `Space`: dừng ngay
   - `CAPS`: bước lớn
   - `Ctrl-C`: thoát

![teleop_keyboard bên cạnh Gazebo; hướng dẫn phím ở góc dưới bên phải.](yt:7RVY4gUWgz4@2:38)

3. Nhấp vào terminal teleop và lái. Mỗi lần nhấn phím thay đổi tốc độ một chút. Robot giữ tốc độ đó
   cho đến khi bạn thay đổi; nhấn **Space** để dừng.

![Lái robot; mỗi lần nhấn phím in ra vận tốc mới.](yt:7RVY4gUWgz4@3:02)

## Khởi chạy SLAM và Nav2

Để Gazebo và teleop tiếp tục chạy.

1. Trong terminal container thứ ba, chạy:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True
    ```

   `use_sim_time:=true` dùng đồng hồ của trình mô phỏng; `slam:=True` dựng bản đồ mới thay vì tải
   bản đồ đã lưu.

![Lệnh launch điều hướng.](yt:7RVY4gUWgz4@4:18#crop=0.5,0.35,0.5,0.15)

2. RViz mở ra. Khi dùng SLAM, Localization hiện `inactive`; điều đó là bình thường. Trên bản đồ,
   màu trắng là sàn trống, đường viền sẫm là tường và đồ đạc, màu xám xanh là vùng chưa khám phá.

![RViz với bảng Displays và Navigation 2.](yt:7RVY4gUWgz4@4:32)

!!! tip "Sắp xếp các cửa sổ"
    Tôi ẩn các bảng bên của RViz bằng mũi tên nhỏ ở mép trái bản đồ, đặt Gazebo bên trái, RViz bên
    phải, các terminal ở dưới. Nếu RViz quá hẹp, nút **Nav2 Goal** bị ẩn sau dấu `»` trên thanh
    công cụ; hãy nới rộng cửa sổ.

3. Lái robot một chút bằng teleop và xem bản đồ lớn dần.

![Lái bằng teleop trong khi SLAM dựng bản đồ.](yt:7RVY4gUWgz4@5:34)

4. Trước khi để robot tự lái, hãy dừng teleop bằng **Ctrl-C**, nếu không teleop và Nav2 sẽ tranh
   nhau gửi lệnh tốc độ.

![Đã dừng teleop bằng Ctrl-C.](yt:7RVY4gUWgz4@5:50#crop=0.5,0.8,0.5,0.2)

## Gửi robot đến các điểm đích

1. Nhấp **Nav2 Goal** trên thanh công cụ RViz.

![Nút Nav2 Goal.](yt:7RVY4gUWgz4@5:56#crop=0.43,0,0.57,0.25)

2. Nhấp chuột trái và giữ tại nơi bạn muốn robot đến.
3. Kéo về hướng robot sẽ quay mặt khi đến nơi. Một mũi tên xanh lá biểu thị điểm đích.
4. Thả chuột.

![Nhấp, giữ và kéo; mũi tên xanh lá là điểm đích.](yt:7RVY4gUWgz4@6:12#crop=0.43,0,0.57,0.9)

5. Nav2 lập kế hoạch đường đi (đường mảnh màu hồng) và robot đi theo. Khi đến nơi, terminal điều
   hướng in ra `Reached the goal!` / `Goal succeeded`.

![Nav2 lập kế hoạch đường đi và robot đi theo.](yt:7RVY4gUWgz4@6:46)

6. Tiếp tục đặt điểm đích, tốt nhất là ở rìa vùng đã khám phá (màu trắng), để LiDAR thấy được những
   phần mới của căn phòng.

<div class="pair" markdown="1">
![Một điểm đích xa, ở góc chưa khám phá.](yt:7RVY4gUWgz4@7:28#crop=0.43,0,0.57,0.9)
![Nav2 lập đường đi vòng qua đồ đạc.](yt:7RVY4gUWgz4@7:32#crop=0.43,0,0.57,0.9)
</div>

!!! tip "Nếu robot bị kẹt"
    Nếu bộ đếm **Recoveries** trong bảng Navigation 2 tăng lên, hãy hiện bảng bên, nhấp **Cancel**
    và đặt một điểm đích gần hơn.

![Hủy một điểm đích.](yt:7RVY4gUWgz4@7:58#crop=0.43,0,0.57,0.9)

7. Lặp lại cho đến khi các bức tường tạo thành đường viền khép kín, bên trong không còn màu xám
   xanh.

![Bản đồ hoàn chỉnh.](yt:7RVY4gUWgz4@9:24)

!!! note
    Bạn cũng có thể tự lập bản đồ cả căn phòng bằng `teleop_keyboard`; cách nào SLAM cũng hoạt
    động.

## Lưu bản đồ

1. Trong một terminal container đang rảnh, chạy:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

![Lệnh lưu bản đồ.](yt:7RVY4gUWgz4@9:46#crop=0.5,0.8,0.5,0.2)

2. Chờ dòng `Map saved successfully`. `map.pgm` (ảnh bản đồ) và `map.yaml` (kích thước, độ phân
   giải, gốc tọa độ) được lưu vào `/root/maps`, tức `C:\maps` trên Windows hoặc `~/maps` trên
   Ubuntu.

![Đã lưu bản đồ: /root/maps/map.pgm và map.yaml.](yt:7RVY4gUWgz4@9:50#crop=0.5,0.8,0.5,0.2)

3. Mở `map.pgm` bằng XnView để xem.

![Bản đồ đã lưu trong XnView.](frames/living_room_map_viewed_in_xnview.jpg)

## Tắt mọi thứ

1. Đóng RViz. Khi được hỏi có lưu `navigation.rviz` không, hãy nhấp **Discard**, trừ khi bạn thật
   sự muốn thay đổi bố cục.

![Đóng RViz: nhấp Discard.](yt:7RVY4gUWgz4@9:58#crop=0.43,0.3,0.4,0.2)

2. Nhấn **Ctrl-C** trong terminal điều hướng và terminal Gazebo, rồi chờ chúng thoát.
3. Gõ `exit` trong từng terminal container. Thoát khỏi terminal chạy `docker run` sẽ dừng
   container, và `--rm` xóa nó. Bản đồ của bạn vẫn an toàn trong `C:\maps` (hoặc `~/maps`) trên
   máy tính.

![Thoát khỏi container bằng exit.](yt:7RVY4gUWgz4@10:06#crop=0.5,0.55,0.5,0.45)
