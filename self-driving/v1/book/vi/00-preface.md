# Về cuốn sách này

Cuốn hướng dẫn từng bước này đưa bạn từ một túi linh kiện đến chiếc robot LiDAR của riêng bạn: nó
tự lập bản đồ ngôi nhà và tự đi đến bất kỳ điểm nào bạn nhấp chọn trên bản đồ. Bạn sẽ lắp ráp robot,
lập bản đồ nơi ở, lập trình cho nó và để một trợ lý AI điều khiển nó. Sách bám theo khóa học video
Maker's Pet của tôi, bổ sung các bản sửa lỗi và mẹo tôi thu thập từ những người đã lắp robot sau khi
quay video, và gom tất cả vào một chỗ để bạn đọc ngay tại bàn làm việc.


## Bạn sẽ chế tạo gì

Robot có đường kính khoảng 120 mm. Một vi điều khiển ESP32, lập trình bằng Arduino IDE, điều khiển
hai động cơ giảm tốc N20 có encoder và đọc dữ liệu từ một cảm biến khoảng cách LiDAR quay. Qua WiFi,
ESP32 giao tiếp với ROS 2 (Robot Operating System, hệ điều hành cho robot) chạy trên máy tính của
bạn. ROS 2 đảm nhận phần việc nặng: dựng bản đồ, xác định robot đang ở đâu và lập kế hoạch đường đi
tránh vật cản.

Sau khi lắp xong, robot của bạn có thể:

- **Tự lập bản đồ toàn bộ nơi ở**, nhờ SLAM và khám phá vùng biên (frontier exploration)
- **Tự đi** đến bất kỳ vị trí nào bạn chọn trên bản đồ, tránh vật cản trên đường đi
- **Được lái bằng tay** từ bàn phím máy tính
- **Hiển thị dữ liệu LiDAR** trực tiếp trên màn hình
- **Chạy trong mô phỏng 3D**, lập bản đồ và điều hướng trong một thế giới ảo
- **Được lập trình lại** bằng Python hoặc C++ để thay đổi hành vi hoặc xử lý dữ liệu cảm biến

![Robot hoàn chỉnh tự điều hướng, bên cạnh bản đồ nó dựng theo thời gian thực.](frames/finished_robot_navigating_on_its_own.jpg)

## Bạn cần chuẩn bị gì

- **Linh kiện robot.** Bộ kit lắp ráp Maker's Pet *Arduino/ROS2 Self-Driving Robot 120mm Build Pack*
  (BLD-120MM-PACK) có đủ mọi thứ, gồm bo mạch điều khiển BDC-30P, kit phát triển Maker's Pet ESP32-E
  và LiDAR LDROBOT LD14P. Nếu có máy in 3D, bạn có thể tự in các chi tiết nhựa; danh sách file in
  nằm ở phụ lục D.
- **Sáu pin AA alkaline.**
- **Một máy tính** chạy Windows 10/11 hoặc Ubuntu 22.04. Máy tính chạy “bộ não” của robot, nên máy
  càng nhanh thì việc lập bản đồ và điều hướng càng mượt.
- **Một mạng WiFi 2.4 GHz** mà cả robot lẫn máy tính đều kết nối được. ESP32 không dùng được 5 GHz.
- **Một cáp USB truyền dữ liệu** cho ESP32. Một số cáp chỉ dùng để sạc và sẽ không hoạt động.
- **Một tua vít nhỏ và một kìm tuốt dây.**

Không cần kinh nghiệm về robot.

**Phần cứng không bắt buộc.** Bạn có thể học mà không cần robot thật. Chương 6 chạy một robot mô
phỏng trong thế giới 3D trên máy tính của bạn: bạn lái nó, lập bản đồ một căn phòng và gửi nó đến
các điểm đích. Các chương trình ở chương 7 cũng chạy được trên robot mô phỏng. Bạn chỉ cần một máy
tính.

**Mất bao lâu.** Nếu bạn đã từng lắp một bộ kit tương tự, hãy dành khoảng một giờ cho mỗi phần: cài
đặt phần mềm, lắp ráp và chạy thử. Nếu là lần đầu, hãy dành ra một ngày.

## Cách tổ chức cuốn sách

| Chương | Bạn làm gì | Video |
|---|---|---|
| 1. Lắp ráp robot | Lắp các phần cơ khí và điện với nhau | 5 phút |
| 2. Cài đặt phần mềm trên máy tính Windows | Cài Arduino IDE, firmware, WSL2, Docker và một X server | 7 phút |
| 3. Nạp firmware và chạy thử robot | Nạp ESP32, kết nối WiFi, kiểm tra động cơ và LiDAR | 9 phút |
| 4. Lái robot để lập bản đồ nơi ở của bạn | Lái robot bằng bàn phím để tạo bản đồ đầu tiên | 6 phút |
| 5. Để robot tự khám phá và tự hành | Tự khám phá và điều hướng đến điểm đích | 6 phút |
| 6. Thực hành trên mô phỏng | Lập bản đồ và điều hướng tương tự trong trình mô phỏng 3D, không cần phần cứng | 10 phút |
| 7. Lập trình robot của bạn | Hai chương trình Python (quay về phía vật gần nhất, đi theo tôi), rồi để trợ lý AI điều khiển | |
| 8. Chuyển sang dùng máy tính Ubuntu | Chương 2 và 3, theo cách của Linux | 13 phút |
| Phụ lục A | Chạy Ubuntu trong máy ảo trên Windows | 6 phút |
| Phụ lục B | Khắc phục sự cố và câu hỏi thường gặp | |
| Phụ lục C | Tra cứu nhanh: lệnh, mã đèn LED và liên kết | |
| Phụ lục D | In 3D các chi tiết nhựa của robot | |

<div class="keep" markdown="1">
Chọn lộ trình của bạn:

- **Máy tính Windows:** chương 1 → 2 → 3 → 4 → 5.
- **Máy tính Ubuntu:** chương 1 → 8 → 4 → 5.
- **Chưa có robot?** Cài phần mềm trên máy tính (chương 2 hoặc 8, bỏ qua các phần về Arduino), rồi
  chuyển thẳng đến chương 6 và 7.
</div>

Mỗi chương bắt đầu bằng liên kết đến video tương ứng. Hình minh họa là các khung hình lấy từ video
đó, nên nếu một bước chưa rõ qua hình, bạn có thể xem đoạn đó trong video.

<div class="page-break"></div>

## Quy ước

Lệnh bạn gõ được trình bày như sau:

```
docker container stop makerspet
```

Lệnh bắt đầu bằng `docker` chạy trong cửa sổ Windows PowerShell (hoặc terminal Ubuntu); lệnh bắt
đầu bằng `ros2` chạy trong shell Linux của phần mềm robot, cách mở shell này được trình bày ở
chương 3.

!!! update "Cập nhật sau khi quay video"
    Các khung như thế này đánh dấu những chỗ sửa và bổ sung sau khi video được đăng. Khi sách và
    video khác nhau, hãy làm theo sách.

!!! tip
    Mẹo giúp một bước dễ hơn hoặc giúp bạn tránh một lỗi thường gặp.

!!! warning
    Cảnh báo bảo vệ robot, pin và máy tính của bạn. Đừng bỏ qua chúng.

## Phiên bản phần mềm

Phiên bản sách này được viết cho firmware Kaia.ai 0.8.0 (ROS 2 Iron), gói board ESP32 cho Arduino
2.0.17 và Docker image `kaiaai/kaiaai:iron`. Ngoài ra còn có image ROS 2 Jazzy,
`kaiaai/kaiaai:jazzy`; xem chương 8.

<div class="page-break"></div>

## Mã nguồn mở và nơi nhận trợ giúp

Mọi thứ trong dự án này đều là mã nguồn mở. Phần mềm robot được cấp phép Apache 2.0, nên bạn cứ
thoải mái fork và chỉnh sửa; chỉ xin giữ lại lời ghi nhận nguồn gốc.

Nếu gặp khó khăn, trước tiên hãy xem phụ lục B. Nếu phụ lục không đề cập vấn đề của bạn, hãy hỏi
trên diễn đàn hỗ trợ tại
[github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions) hoặc trên
[máy chủ Discord của Maker's Pet](https://discord.gg/3y2JKz5T25). Ghi chú lắp ráp mới nhất luôn có tại
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Chúc bạn lắp ráp vui vẻ!
