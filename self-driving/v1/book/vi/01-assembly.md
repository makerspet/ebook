# 1. Lắp ráp robot

Video (tiếng Anh): [How to Create a Self-Driving LiDAR Robot with Arduino, ESP32, ROS2](https://youtu.be/6GtjAB19GP8)
{: .video-link }

Bạn sẽ đấu dây động cơ vào bo mạch điều khiển BDC-30P, lắp khung robot, gắn ESP32, pin và LiDAR,
rồi kết nối ESP32 với máy tính. Chưa cần phần mềm nào. Khi đã quen các bước, việc lắp ráp mất khoảng
một giờ; lần đầu hãy dành nhiều thời gian hơn.

![Robot hoàn chỉnh: ESP32, động cơ N20 và LiDAR.](yt:6GtjAB19GP8@0:05)

!!! note
    Video trình bày hướng dẫn của tháng 2 năm 2025. Các khung “Cập nhật sau khi quay video” bổ sung
    những chỗ sửa sau này, lấy từ hướng dẫn chạy thử và khắc phục sự cố
    ([makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/)).

## Trong bộ kit có gì và dụng cụ cần chuẩn bị

Bày hết mọi thứ ra trước khi bắt đầu:

- **Đế robot** (tròn, màu trắng).
- **Cột đỡ bo mạch** (4) và **cột đỡ LiDAR** (4).
- **Giá đỡ con lăn** (2), **con lăn** và **trục kim loại** của nó.
- **Kẹp động cơ** (2) và hai **động cơ giảm tốc N20 có encoder**.
- **Bánh xe** (2) và **lốp** (2).
- **Cáp động cơ** (2): một đầu có đầu cắm, đầu kia là dây trần.
- **Bo mạch điều khiển BDC-30P** (mã nguồn mở).
- **Kit phát triển 30 chân Maker's Pet ESP32-E**, tương thích với ESP32 DOIT DevKit v1 30 chân bản gốc.
- **LiDAR LDROBOT LD14P** và **cáp chuyển đổi** của nó.
- **Vành bao LiDAR** (vòng trắng giữ LiDAR).
- **Hộp pin** cho 6 pin AA.
- **Vít M3** hai loại: *vít đầu bằng* (đầu côn) bắt ở mặt dưới của đế; *vít lục giác đầu tròn*
  dùng cho mọi chỗ còn lại.

Dụng cụ:

- Tua vít bake (Phillips) cho vít đầu bằng và các terminal vít (tua vít điện là tùy chọn).
- Khóa lục giác hoặc mũi vít lục giác cho vít lục giác đầu tròn.
- Kìm tuốt dây.
- Cáp USB cho ESP32.

![Bộ kit được bày ra.](yt:6GtjAB19GP8@0:16)

!!! tip "Tự in các chi tiết"
    Các chi tiết nhựa là mã nguồn mở. Phụ lục D liệt kê các file in và một thiết lập slicer quan
    trọng duy nhất.

## Đấu dây động cơ vào bo mạch

Đấu các terminal vít trước, khi bo mạch còn cầm trên tay.

1. Vặn mở hết cỡ tất cả terminal vít trên bo mạch.

![Vặn mở hết cỡ tất cả terminal.](frames/open_up_all_terminals.jpg)

2. Tuốt 8–10 mm vỏ cách điện của một dây động cơ.
3. Gập các sợi đồng trần ngược lại lên lớp vỏ. Đầu dây dày hơn sẽ được kẹp chắc hơn.
4. Luồn dây vào với phần đồng trần hướng **lên trên** và siết vít.

<div class="pair" markdown="1">
![Luồn dây vào với phần kim loại ở trên.](yt:6GtjAB19GP8@0:31)
![Siết vít terminal.](frames/tighten_the_terminal_screw.jpg)
</div>

5. Đấu các dây còn lại theo cách tương tự, mỗi cáp động cơ vào một cụm terminal động cơ. Kéo nhẹ từng dây để kiểm tra dây đã được giữ chắc.

<div class="keep" markdown="1">
Cả hai cụm terminal động cơ dùng cùng một thứ tự:

| Terminal | M2 | M1 | GND | ENCA | ENCB | +Venc |
|---|---|---|---|---|---|---|
| Màu dây | đỏ | trắng | xanh dương | xanh lá | vàng | đen |
</div>

!!! note
    Đây là màu của loại cáp đang được giao hiện nay. Cáp ở các đợt hàng sau có thể khác màu; khi đó,
    hãy dựa vào thứ tự chân trên đầu cắm và nhãn terminal trên bo mạch.

![Đã đấu xong cả hai cáp động cơ.](frames/bdc-30p-with-motor-wires-attached-on-both-sides.jpg)

!!! warning
    Terminal vít bị lỏng là nguyên nhân phổ biến nhất khiến động cơ “không chạy”, thường do đầu dây
    tuốt quá ngắn. Nếu không chắc, hãy tuốt dài hơn 8–10 mm (xem
    [Khắc phục sự cố](#troubleshooting-tips)).

## Lắp khung robot

### Cột đỡ

1. Gắn bốn **cột đỡ bo mạch** (loại cột ngắn hơn) vào đế bằng **vít M3 đầu bằng**. Xoay tai của mỗi
   cột theo đúng hướng như hình: cầm cột và tai của nó bằng tay rồi cẩn thận vặn vào vị trí.

<div class="pair" markdown="1">
![Gắn các cột đỡ bo mạch.](frames/attach_board_posts_process.jpg)
![Cả bốn cột đỡ bo mạch đã vào vị trí.](frames/attach_board_posts_result.jpg)
</div>

2. Gắn bốn **cột đỡ LiDAR** (loại dài hơn) theo cách tương tự, xoay đúng hướng như hình.

<div class="pair" markdown="1">
![Gắn các cột đỡ LiDAR.](frames/attach_lidar_posts_process.jpg)
![Cột đỡ bo mạch và cột đỡ LiDAR đã vào vị trí, đúng hướng như hình.](frames/attach_lidar_posts_result.jpg)
</div>

### Con lăn

1. Gắn hai **giá đỡ con lăn** vào phía sau đế bằng **vít M3 lục giác đầu tròn**, để hơi lỏng.

<div class="pair" markdown="1">
![Gắn các giá đỡ con lăn.](frames/attach_caster_mounts_process.jpg)
![Giá đỡ con lăn đã vào vị trí.](frames/attach_caster_mounts_result.jpg)
</div>

2. Luồn trục kim loại qua con lăn.
3. Đặt hai đầu trục vào hai giá đỡ con lăn.
4. Siết các vít của giá đỡ con lăn.
5. Ấn con lăn xuống mặt bàn và lăn đế tới lui cho đến khi con lăn quay trơn.

<div class="pair" markdown="1">
![Luồn trục qua con lăn.](frames/insert_roller_shaft_process.jpg)
![Đặt hai đầu trục vào giá đỡ con lăn.](frames/attach_roller_process.jpg)
</div>

<div class="pair" markdown="1">
![Con lăn đã vào vị trí, nhìn từ dưới.](frames/base_with_pcb_lidar_posts_and_roller_view_from_bottom.jpg)
![Siết các vít của giá đỡ con lăn.](frames/tighten_caster_screws_process.jpg)
</div>

<div class="pair" markdown="1">
![Lăn đế để con lăn quay trơn.](frames/loosen_the_roller_process.jpg)
![Cột đỡ và con lăn đã vào vị trí, nhìn từ trên.](frames/base_with_pcb_lidar_posts_and_roller_view_from_top.jpg)
</div>

### Động cơ

1. Lắp từng động cơ vào kẹp của nó, mặt trước động cơ bằng phẳng với mặt kẹp.
2. Gắn từng động cơ vào đế bằng **ba vít M3 đầu bằng**, trục hướng ra ngoài.
3. Đừng siết quá chặt; làm vậy có thể làm cong đế nhựa.

<div class="pair" markdown="1">
![Lắp động cơ vào kẹp động cơ.](yt:6GtjAB19GP8@1:42)
![Bắt vít động cơ vào đế; đừng siết quá chặt.](yt:6GtjAB19GP8@2:05)
</div>

![Cả hai động cơ đã được gắn, trục hướng ra ngoài.](yt:6GtjAB19GP8@2:08.5)

<div class="keep" markdown="1">
!!! update "Cập nhật sau khi quay video"
    Kiểm tra để không có tai cột đỡ bo mạch nào chạm vào động cơ. Cột đè lên động cơ có thể làm kẹt
    động cơ, và động cơ bị kẹt có thể cháy khi cấp điện. Nếu có cột chạm, hãy xoay cột để tai quay
    ra hướng khác.

![Đảm bảo tai cột đỡ bo mạch không chạm vào động cơ.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)
</div>

!!! update "Cập nhật sau khi quay video"
    Nhựa bị cong, kể cả đế, có thể cọ vào bánh răng hoặc đĩa encoder của động cơ, làm động cơ bị
    kẹt và cháy. Chỉ siết vít động cơ vừa đủ chặt.

### Bánh xe

1. Đảm bảo mỗi bánh xe sạch, không dính bụi bẩn.
2. Ấn lốp vào rãnh của từng bánh xe, đều hết một vòng.

<div class="pair" markdown="1">
![Lắp lốp vào bánh xe.](frames/attach_tire_process.jpg)
![Dùng ngón tay ấn lốp vào rãnh.](frames/press_tire_in_using_your_fingers.jpg)
</div>

3. Tìm mặt vát trên trục động cơ và mặt vát tương ứng trong moay-ơ của bánh xe.

<div class="pair" markdown="1">
![Mặt vát trên trục động cơ.](frames/motor_shaft_flat_being_pointed_out.jpg)
![Mặt vát trong moay-ơ bánh xe.](frames/wheel_shaft_pocket_flat_being_pointed_out.jpg)
</div>

4. Gióng thẳng hai mặt vát và dùng cả hai tay ấn bánh xe vào hết trục.
5. Quay từng bánh xe bằng tay để kiểm tra bánh không bị cọ.

![Dùng cả hai tay ấn bánh xe vào hết trục. Kiểm tra bánh quay.](frames/press_wheel_onto_shaft_fully_with_both_hands.jpg)

!!! update "Cập nhật sau khi quay video"
    Sạn hoặc vụn nhựa lọt vào hộp số có thể làm kẹt bánh răng và cháy động cơ. Đó là lý do bạn cần
    làm sạch bánh xe và moay-ơ trước.

## Gắn bo mạch

1. Gióng đầu cắm của từng cáp động cơ với đầu nối ở mặt sau động cơ rồi ấn nhẹ vào. Nếu không vào, hãy kiểm tra lại vị trí thay vì cố ấn mạnh.

<div class="pair" markdown="1">
![Gióng đầu cắm với ổ cắm của động cơ.](frames/align_plug_with_the_motors_receptacle.jpg)
![Ấn nhẹ đầu cắm vào.](frames/press_plug_into_motor_receptable_gently.jpg)
</div>

2. Luồn cáp dưới bo mạch và nhẹ nhàng uốn dây hướng xuống tại đầu cắm động cơ.

![Luồn cáp dưới bo mạch. Nhẹ nhàng uốn dây hướng xuống tại đầu cắm động cơ.](yt:6GtjAB19GP8@2:50)

3. Gắn bo mạch lên các cột đỡ bằng **bốn vít M3 lục giác đầu tròn**.

![Gắn bo mạch lên các cột đỡ.](frames/attach_board_to_posts_using_screws.jpg)

!!! tip
    Trước khi cắm từng cáp, hãy kiểm tra đầu nối của động cơ: vỏ nhựa của nó có thể trượt lên khỏi
    các chân. Xem [Khắc phục sự cố](#troubleshooting-tips).

## Đấu pin

1. Đấu dây của hộp pin vào terminal vít `+BAT`, `GND`, `ExtVmot`: dây đỏ vào `+BAT`, dây đen vào `GND`.
2. Kiểm tra cực tính **trước khi** bật nguồn. Đấu ngược cực sẽ làm cháy bo mạch.
3. Lần này **đừng** gập ngược phần lõi dây đã tuốt; cắm thẳng vào.

![Dây pin trong terminal vít: dây đỏ vào +BAT, dây đen vào GND.](frames/positive_and_negative_battery_wires_attached_to_board_screw_terminals.jpg)


## Cắm module ESP32

Cắm **kit phát triển 30 chân Maker's Pet ESP32-E** vào đế cắm trên bo mạch, đầu nối USB hướng về
phía **terminal vít của pin**. Kiểm tra trước khi ấn hết vào: cắm ngược, module sẽ nhận nhầm chân
nguồn.

![Cắm module ESP32. Kiểm tra hướng cắm.](frames/check_the_module_orientation.jpg)

!!! note
    Tôi kiểm thử và hỗ trợ bộ kit với Maker's Pet ESP32-E, loại tương thích với ESP32 DOIT DevKit v1
    30 chân bản gốc. Các bản sao của nhà sản xuất khác có thể chạy được, nhưng không được hỗ trợ.

## Chuẩn bị LiDAR

1. Gắn **vành bao LiDAR** vào LiDAR bằng **ba vít M3 lục giác đầu tròn**, không để hở khe.

<div class="pair" markdown="1">
![Gắn vành bao LiDAR.](frames/attach_lidar_skirt.jpg)
![Không có khe hở giữa vành bao và LiDAR.](yt:6GtjAB19GP8@3:40.5)
</div>

## Pin

1. Đảm bảo công tắc nguồn trên bo mạch đang ở vị trí **OFF**.
2. Lắp 6 pin AA vào hộp pin và đặt hộp lên đế như hình.

<div class="pair" markdown="1">
![Đảm bảo công tắc nguồn ở vị trí OFF.](frames/make_sure_power_switch_is_off.jpg)
![Đặt hộp pin vào.](frames/place_the_battery.jpg)
</div>

!!! update "Cập nhật sau khi quay video: bản độ giá pin sạc 18650"
    BDC-30P được thiết kế cho pin **alkaline không sạc** (6 pin AA) và không có mạch bảo vệ cho pin
    sạc; pin sạc có thể nguy hiểm nếu dùng sai cách. **Bạn tự chịu rủi ro khi dùng pin sạc.**

    Nếu vẫn dùng giá pin 18650 hai cell (vừa với đế 120 mm):

    - Chỉ dùng cell **có mạch bảo vệ** (chống đoản mạch, quá dòng, sạc quá mức và xả quá mức), mắc **nối tiếp**.
    - Tháo cell ra khỏi giá và sạc bằng bộ sạc riêng của bạn.
    - Chọn cell chịu được khoảng 3 A liên tục và 5 A đỉnh.
    - Gắn các cột phía sau vào **các lỗ dự phòng phía ngoài** của đế.
    - Gắn tấm chặn pin phía sau pin vào hai lỗ dự phòng, bằng hai vít M3 đầu bằng.
    - Dùng **vành bao LiDAR rộng hơn**, khớp với vị trí mới của các cột phía sau.

![Bản độ giá pin 18650.](https://makerspet.com/wp-content/uploads/2026/04/Mini_with_BDC_30P_18650_battery_holder.webp)

## Kết nối LiDAR

1. Đấu các dây của cáp chuyển đổi LiDAR vào header `LIDAR` trên bo mạch:

    | Chân header | GND | TX | PWM | +5V |
    |---|---|---|---|---|
    | Màu dây | đen | vàng | đỏ | xanh lá |

    Cáp ở các đợt hàng sau có thể dùng màu khác; hãy dựa vào nhãn chân.

![Đấu dây LiDAR vào bo mạch.](frames/connect_lidar_wires.jpg)

2. Gióng đầu cắm với đầu nối của LiDAR và ấn nhẹ vào cho đến khi nghe tiếng tách.
3. Xếp gọn dây và đặt LiDAR lên robot.

<div class="pair" markdown="1">
![Gióng đầu cắm và ấn nhẹ vào cho đến khi nghe tiếng tách.](frames/align_plug_with_lidar_connector_and_push_plug_in_gently_until_click.jpg)
![Xếp gọn dây và đặt LiDAR lên.](frames/fold_wires_and_place_lidar.jpg)
</div>

Chưa bắt vít cố định LiDAR cho đến khi nạp firmware xong.


## Kết nối với máy tính

Cẩn thận đặt LiDAR sang một bên trên bàn, vẫn nối với bo mạch, để tiếp cận đầu nối USB của
ESP32-E. Nối ESP32 với máy tính bằng cáp USB. Robot đã sẵn sàng để nạp firmware.

![Sẵn sàng nạp firmware!](yt:6GtjAB19GP8@4:32)

!!! tip
    Nếu máy tính không nhận ESP32, hãy thử cáp USB khác. Một số cáp chỉ cấp nguồn.

## Mẹo khắc phục sự cố {: #troubleshooting-tips }

**Kết nối terminal vít không ăn.** Thường do đầu dây tuốt quá ngắn. Hãy tuốt dài hơn cả trong
video.

![Tuốt dây dài hơn cả trong hình.](frames/even_longer_than_shown.jpg)

**Vít không bắt chặt vào nhựa.** Siết quá chặt đã làm toét ren. Nhét một mẩu tăm gỗ nhỏ vào lỗ rồi
bắt vít lại.

![Nhét một mẩu tăm gỗ để sửa ren.](frames/insert_a_splinter_to_fix_thread.jpg)

**Vỏ nhựa của đầu nối động cơ bị trượt lên.** Vỏ nhựa có thể trượt lên, ra khỏi các chân của đầu
nối. Ấn nó xuống hết cỡ trước khi cắm cáp.

![Vỏ nhựa của đầu nối đã trượt lên hết; ấn nó xuống lại.](frames/slide_connector_housing_up_fully.jpg)

**Một động cơ chạy, động cơ kia không.** Đổi chỗ kết nối của hai động cơ. Nếu lỗi chuyển sang bên
kia, động cơ (hoặc cáp của nó) bị hỏng; nếu lỗi vẫn ở bên cũ, hãy kiểm tra các terminal vít bên đó.

![Đổi chỗ kết nối của hai động cơ.](frames/swap_two_motors_connections.jpg)

**Kiểm tra đèn xanh lá của encoder.** Khi đã cắm pin, bo mạch encoder của mỗi động cơ phải sáng đèn
xanh lá. Nếu một đèn tắt, encoder đó không có nguồn: kiểm tra pin, công tắc, kết nối giữa động cơ
và cáp, và giữa cáp và bo mạch.

![Kiểm tra đèn encoder của động cơ.](frames/check_motor_encoder_lights.jpg)

!!! update "Cập nhật sau khi quay video: thêm các bước kiểm tra động cơ từ hướng dẫn"
    - Không có **tai cột đỡ bo mạch nào chạm vào động cơ** (xem *Động cơ*).
    - **Công tắc nguồn ở vị trí ON**, pin đã được đấu và chưa yếu. LED nguồn của ESP32 phải sáng.
    - Dây động cơ nằm đúng **terminal vít**, không dây nào đứt hay lỏng.
    - **Không có bụi bẩn trong hộp số**; bụi bẩn có thể làm kẹt bánh răng và cháy động cơ.
    - **Vít động cơ không bị siết quá chặt**; nhựa bị cong có thể cọ vào bánh răng hoặc đĩa encoder.
    - Nhẹ nhàng xoay nam châm để quay trục lõi của động cơ. Trục phải quay trơn; nếu không, động cơ hoặc hộp số có thể đã bị kẹt.
    - Cảm biến encoder có thể bị cong và chạm vào bánh encoder. Cẩn thận uốn chúng lại và kiểm tra nam châm encoder quay trơn.
    - Không có cáp nào cọ vào nam châm encoder của động cơ.

    Các bước kiểm tra cần firmware và ROS2 đang chạy, chẳng hạn động cơ chỉ quay hết tốc độ hoặc
    chỉ quay một chiều, nằm ở chương chạy thử.

!!! update "Cập nhật sau khi quay video: đã đấu pin nhưng không có nguồn"
    - Kiểm tra công tắc ON/OFF trên bo mạch.
    - Kiểm tra dây pin nằm đúng terminal và tiếp xúc tốt; đo điện áp tại terminal nguồn của bo mạch.
    - Kiểm tra **cực tính**. Đấu ngược cực sẽ làm cháy bo mạch.
    - Kiểm tra pin tiếp xúc tốt trong hộp (lắc nhẹ những viên lắp chặt) và đo từng viên.

Tiếp theo, hãy cài đặt phần mềm và nạp firmware.

![Robot hoàn chỉnh. Chúc bạn lắp ráp vui vẻ!](frames/the_finished_robot.jpg)
