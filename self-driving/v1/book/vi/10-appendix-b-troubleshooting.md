# Phụ lục B. Khắc phục sự cố và câu hỏi thường gặp

Các sự cố thường gặp nhất, xếp theo triệu chứng. Phiên bản mới nhất có tại
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Hãy tìm manh mối ở hai nơi:

- **ESP32.** Kết nối qua USB, mở Serial Monitor của Arduino ở 115200 baud và nhấn EN (reset).
  Firmware in ra cấu hình, tiến trình kết nối và dữ liệu telemetry (xem B.9).
- **ROS2.** Đọc output trong shell mà bạn đã khởi chạy ROS2.

## B.1 Nơi nhận trợ giúp

Nếu phụ lục này không đề cập vấn đề của bạn, hãy hỏi:

- Trên diễn đàn hỗ trợ: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions).
- Trên [máy chủ Discord của Maker's Pet](https://discord.gg/3y2JKz5T25).

Kèm theo output của Serial Monitor, toàn bộ output của ROS2, đúng lệnh `docker run` bạn dùng, hệ
thống (Windows với WSL, Ubuntu, máy ảo) và ảnh chụp phần đấu dây. Với sự cố điều hướng, thêm video
quay màn hình RViz và terminal, cùng một video quay robot bằng điện thoại.

## B.2 Nguồn và pin

### Đã nối pin nhưng không có điện

- Kiểm tra công tắc ON/OFF trên bo mạch.
- Kiểm tra dây pin đã vào đúng terminal vít và tiếp xúc tốt. Đo điện áp tại các terminal nguồn của
  bo mạch.
- Kiểm tra cực tính. **Đấu ngược cực sẽ làm cháy bo mạch.**
- Lắc nhẹ pin trong hộp pin. Đo từng viên pin, và điện áp tại các cực của hộp pin.
- Kiểm tra LED nguồn của ESP32 sáng khi bật công tắc ON.

### Có thể dùng pin Li-Ion 18650 thay cho 6 pin AA không?

Bo mạch BDC-30P được thiết kế cho pin alkaline và **không có mạch bảo vệ** cho pin sạc. Nếu bạn
vẫn muốn dùng, đế 120 mm vừa với giá pin 18650 hai cell:

- Dùng cell **có mạch bảo vệ** mắc nối tiếp (chống ngắn mạch, quá dòng, sạc quá mức, xả quá mức,
  v.v.).
- Tháo cell ra để sạc bằng bộ sạc riêng của bạn.
- Robot tiêu thụ tới khoảng 3 A liên tục và khoảng 5 A khi đạt đỉnh; mức tiêu thụ thông thường
  thấp hơn nhiều (xem [Công suất tiêu thụ](#power-consumption)).

Lắp các cột phía sau vào các lỗ dự phòng phía ngoài của đế, gắn tấm chặn pin phía sau pin bằng hai
vít đầu bằng M3, và dùng vành bao LiDAR loại rộng khớp với vị trí cột phía sau.

!!! warning
    Bạn tự chịu rủi ro khi dùng pin sạc.

!!! tip
    Nếu giá pin 18650 chạm vào cột đỡ LiDAR, hãy đối chiếu phần lắp ráp với ảnh bản độ 18650 ở
    chương 1: các cột phía sau lắp vào lỗ dự phòng phía ngoài của đế.

### Điện áp pin nào cấp cho động cơ? (Vbat, Vmot, JP2)

Bo mạch **nâng** điện áp pin (Vbat) lên điện áp động cơ (Vmot), với khoảng dự trữ khoảng 2 V:

- Với Vmot 12 V (JP2 đóng, mặc định), Vbat phải khoảng 6–10 V. Pin LiPo 3S (11.1 V) sẽ không hoạt
  động ổn định; hãy dùng pin 2S (khoảng 7.4 V).
- Với Vmot 24 V (JP2 mở), Vbat có thể khoảng 6–21 V.

JP2 chọn điện áp đầu ra Vmot; nó không đưa thẳng điện áp pin tới động cơ.

### Công suất tiêu thụ {: #power-consumption }

Đo với pin 9 V, ESP32 kết nối với máy tính chạy ROS2 qua WiFi (đã rút USB), LiDAR LDROBOT LD14P
đang chạy và hai động cơ N20 12 V, firmware 0.8.0-iron:

| Tình trạng | Dòng điện từ pin |
|---|---|
| Cả hai động cơ tắt | khoảng 240 mA |
| Cả hai động cơ chạy hết tốc lực, quay tự do | khoảng 430–450 mA |

## B.3 Động cơ và encoder

### Động cơ không quay, hoặc hoạt động bất thường

Bắt đầu với phần cơ khí và đấu dây:

- Đảm bảo vấu cột đỡ bo mạch không chạm vào động cơ (xem hình). Động cơ bị kẹt có thể cháy.
- Kiểm tra công tắc đang ON và pin đã được nối, còn mới.
- **Kiểm tra kỹ các kết nối động cơ**, đây là lỗi thường gặp nhất:
    - Vỏ nhựa của đầu nối động cơ có thể trượt lên, tuột khỏi chân. Ấn nó xuống hết cỡ.
    - Đảm bảo dây động cơ vào đúng terminal vít.
    - Dây trong terminal vít có thể bị đứt hoặc không tiếp xúc. Làm theo chương 1 để có kết nối
      chắc chắn.
- Kiểm tra LED xanh lá trên mỗi động cơ. Tắt nghĩa là encoder không có điện: kiểm tra pin, công
  tắc và kết nối cáp ở cả hai đầu.
- Không để mảnh vụn lọt vào hộp số; chúng có thể làm kẹt bánh răng và cháy động cơ.
- Đừng siết vít động cơ quá chặt. Nhựa bị cong (kể cả đế) có thể cọ vào bánh răng hoặc đĩa encoder
  và làm cháy động cơ.
- Xoay nhẹ nam châm để quay trục lõi của động cơ. Trục phải quay trơn; nếu không, động cơ hoặc hộp số có thể bị kẹt.
- Cảm biến encoder bị cong có thể chạm vào bánh encoder. Uốn chúng lại và kiểm tra nam châm quay
  tự do.

![Vấu cột đỡ không được chạm vào động cơ như ở đây.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

Sau đó thử: khởi động teleop trong ROS2 và nhấn **W** để động cơ quay tới.

### Động cơ hoàn toàn không chuyển động

- Kiểm tra xem có dây cáp nào chặn nam châm encoder không.
- Kiểm tra không có động cơ nào bị kẹt về cơ khí.
- Kiểm tra dây M1 và M2 đã nối chắc vào bo mạch.
- Kiểm tra pin còn mới.

### Một động cơ chạy, động cơ kia không

Đổi chỗ hai động cơ (xem chương 1). Nếu lỗi đi theo động cơ, thì động cơ hoặc cáp của nó có vấn đề;
nếu lỗi vẫn ở cùng một bên, hãy kiểm tra các kết nối trên bo mạch ở bên đó.

### Động cơ quay hết tốc lực theo một chiều dù bạn ra lệnh gì

Tiến, lùi hay dừng đều cho cùng một kết quả.

- Đổi chỗ hai dây encoder ENCA và ENCB của động cơ đó.
- Kiểm tra cả hai dây encoder đều được nối chắc chắn.

### Động cơ chỉ quay hết tốc lực, nhưng vẫn đổi chiều

Có thể một dây encoder tiếp xúc kém, ở phía bo mạch hoặc phía động cơ.

### Cả hai động cơ quay ở một tốc độ cố định và nhấn phím nhiều lần cũng không đổi

Thường là do đấu dây động cơ. Thử đổi chỗ M+ và M−, và/hoặc ENCA và ENCB
([forum #63](https://github.com/makerspet/support/discussions/63)).

### Động cơ quay ngược chiều nhưng ngoài ra phản hồi đúng

Đổi chỗ dây ENCA và ENCB của động cơ đó, rồi đổi chỗ dây M1 và M2 của nó.

### Động cơ quay không đều

- Kiểm tra các mối nối dây chập chờn.
- Với động cơ của bên thứ ba (không phải của Maker's Pet), bạn có thể cần chỉnh các hệ số PID của
  động cơ trong `config.yaml`.

### Động cơ đột ngột đổi tốc độ

Kiểm tra các mối hàn trên bo mạch encoder của động cơ và hàn lại các linh kiện bị lỏng.

![Cảm biến Hall hàn kém trên bo mạch encoder của N20.](yt:jNF1pKFe9b8@0:02)

### Động cơ chạy hết tốc lực khi vừa bật nguồn, trước khi WiFi kết nối

Một số GPIO điều khiển động cơ của ESP32 bị thả nổi hoặc lên mức HIGH trong lúc khởi động hoặc
reset, làm động cơ quay hết tốc lực cho đến khi firmware nắm quyền điều khiển. Đây không phải lỗi
đấu dây. Hãy kéo các chân đó xuống LOW bằng `digitalWrite(pin, LOW);` ngay đầu `setup()`.

### Động cơ không quay, không đổi tốc độ hoặc không dừng (driver động cơ ngoài)

Với một bo mạch driver động cơ riêng, firmware xuất PWM ra các đầu vào IN1/IN2 của driver.
TB6612FNG, DRV8871, DRV8833, DRV8835 và L298N đều dùng được. Cần hai điều:

1. **Giữ các chân enable của driver ở mức HIGH**, nếu không động cơ sẽ không chạy. Trên TB6612FNG,
   nối PWMA, PWMB và STBY lên mức cao; trên L298N là ENA và ENB (bằng jumper có sẵn trên bo hoặc
   nối lên 5 V). Hoặc đấu dây chúng lên mức cao, hoặc thêm `digitalWrite(PWMA, HIGH);` (và tương
   tự) ở đầu `setup()`.
2. **Đặt loại driver trong `config.yaml`** (`IN1_IN2` cho các driver này) và gán GPIO cho từng động
   cơ. Nếu một bánh quay ngược chiều hoặc không dừng, đổi `in1`/`in2` của động cơ đó, hoặc `a`/`b`
   của encoder.

Xem [ví dụ chi tiết với TB6612FNG](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/),
sơ đồ mạch bên dưới ([forum #24](https://github.com/makerspet/support/discussions/24)) và
[tài liệu tham khảo về file cấu hình](https://blog.kaia.ai/kaiaai-configuration-file). Chọn GPIO
bất kỳ trong giới hạn của ESP32
([ESP32](https://makerspet.com/blog/esp32-gpio-limitations/),
[ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/)).
Một L298N đấu theo cách này hoạt động với firmware và `config.yaml` nguyên bản
([forum #77](https://github.com/makerspet/support/discussions/77)).

![Đấu TB6612FNG với ESP32 30 chân; số GPIO chỉ là ví dụ. Từ forum #24.](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### Dùng động cơ BLDC có bộ điều khiển tích hợp (kiểu ESC, đầu ra FG)

Động cơ BLDC năm dây “kiểu ESC” có sẵn driver bên trong, nên không cần ESC ngoài. Trong
`config.yaml`, đặt `motor.driver.type: PWM_CW` và `motor.encoder.type: FG`, rồi gán GPIO FG, PWM
và CW cho từng bên.

- FG chỉ báo tốc độ, không báo chiều quay; chiều quay theo đầu vào CW/CCW.
- PID cần khoảng 1000 PPR. Tín hiệu FG có PPR thấp làm việc điều khiển ở tốc độ thấp bị giật.

!!! warning
    Các đầu vào PWM và CW của động cơ BLDC có thể được kéo lên nội bộ tới 12 V hoặc 24 V, sẽ làm
    hỏng ESP32. Hãy dùng mạch chuyển đổi mức logic.

### Có thể dùng IMU (BNO055, MPU6050) thay cho encoder bánh xe không?

Không. Firmware không hỗ trợ sẵn IMU, và PID của động cơ cần encoder để điều khiển RPM. Bạn có thể
lập bản đồ và điều hướng mà không dùng odometry (một tùy chọn trong `navigation.yaml`), nhưng không
thể thiếu encoder. Truyền dữ liệu IMU là khả thi nhưng không đơn giản: kết nối WiFi/UDP làm rơi một
số gói IMU tần số cao.

## B.4 Arduino IDE: biên dịch và nạp

### Biên dịch thất bại với "This code runs on ESP32"

```
aiaai-esp32:16:4: error: #error This code runs on ESP32
   #error This code runs on ESP32
    ^~~~~
In file included from /home/ilia/Arduino/kaiaai-esp32/kaiaai-esp32.ino:19:0:
robot_config.h:16:10: fatal error: SPIFFS.h: No such file or directory
 #include <SPIFFS.h>
          ^~~~~~~~~~
compilation terminated.
exit status 1
#error This code runs on ESP32
```

Chọn board của bạn trong **Tools → Board → ESP32 Arduino** (thường là ESP32 Dev Module). Nếu không
thấy ESP32 Arduino, hãy thêm gói board ESP32 của Espressif (chương 2 và 8).

### Nên dùng gói board ESP32 phiên bản nào?

Dùng **2.0.17**.

- Không dùng 2.0.15: HardwareSerial của nó bị lỗi, nên LiDAR không trả về dữ liệu. Hãy dùng 2.0.16
  trở lên.
- Không dùng 3.x: bản này đã bỏ `ledcAttachPin` và `ledcSetup`, nên firmware không biên dịch được.

### "use of deleted function MotorController()" hoặc "ledcAttachPin was not declared"

Library Manager của Arduino IDE 2.x có thể âm thầm thay các thư viện MotorController và PID của
firmware bằng các thư viện trùng tên. Chép lại các thư viện của firmware vào thư mục thư viện
Arduino và đổi tên chúng (ví dụ `MotorController_kaia`).

Không cần sửa các dòng `#include` trong sketch: Arduino tìm thư viện theo file header, không theo
tên thư mục. Cách khác là cài lại Arduino IDE từ đầu và không cài thư viện bên thứ ba nào; chỉ dùng
các thư viện đi kèm firmware.

### Nạp thất bại với "Failed to connect to ESP32: No serial data received"

Quá trình nạp dừng ở `Connecting......`:

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

Thử lại, và ngay khi `Connecting...` xuất hiện, giữ nút **BOOT** của ESP32 trong 3–5 giây rồi thả
ra. Điều này cũng áp dụng khi nạp dữ liệu sketch (SPIFFS). Một số board hoàn toàn không cần BOOT.

### Nạp thất bại trên Ubuntu: "No module named 'serial'"

```
Traceback (most recent call last):
  File "/home/ilia/.arduino15/packages/esp32/tools/esptool_py/4.5.1/esptool.py", line 31, in <module>
    import esptool
  ...
  File "/home/ilia/.arduino15/packages/esp32/tools/esptool_py/4.5.1/esptool/loader.py", line 30, in <module>
    import serial
ModuleNotFoundError: No module named 'serial'
exit status 1
Error compiling for board ESP32 Dev Module.
```

Cài pyserial (chương 8):

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### Arduino IDE không nhận cổng COM của ESP32

- Đảm bảo ESP32 có điện và LED nguồn đang sáng.
- Thử cáp USB khác. Một số cáp **chỉ để sạc**, không có dây dữ liệu.
- Chip chuyển USB sang serial của ESP32 có thể hỏng. Thử ESP32 trên máy tính khác, và thử ESP32
  khác trên máy của bạn.

### Nạp SPIFFS thất bại: "No port specified" hoặc "Could not open COM3"

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

Khởi động lại Arduino IDE và thử lại.

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- **Đóng Serial Monitor**, đây là nguyên nhân thường gặp nhất; nó đang chiếm cổng.
- Đảm bảo ESP32 đã được kết nối và cổng serial USB của nó hoạt động.
- Thử máy tính khác, hoặc ESP32 khác.

### Nạp SPIFFS thất bại: "SPIFFS_write error(-10010)"

```
SPIFFS_write error(-10010): unknown
error adding file!
```

Một tên file trong thư mục `data` của sketch quá dài. Giữ tên file không quá 30 ký tự.

### Nạp SPIFFS thất bại: "This chip is ESP32-S3 not ESP32"

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

Chọn đúng board trong Arduino IDE.

### Lệnh nạp SPIFFS không xuất hiện trong Arduino IDE 2.x

Arduino IDE 2.x cần một plugin nạp SPIFFS riêng (chương 2): chép toàn bộ nội dung trong thư mục
`.arduinoIDE` của plugin vào `C:\Users\<your user name>\.arduinoIDE\plugins\` rồi khởi động lại
IDE. Nếu lệnh vẫn không hiện ra, hãy cài thêm Arduino IDE 1.8.19 kèm plugin SPIFFS của nó, song
song với bản 2.x ([forum #87](https://github.com/makerspet/support/discussions/87)).

### Nạp SPIFFS thất bại trên Ubuntu mà không rõ lý do

Plugin tạo image, có vẻ không thử nạp, rồi báo lỗi:

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

Thay vào đó, hãy nạp dữ liệu sketch từ máy tính Windows. Một người lắp ráp gặp lỗi này lần nào
cũng vậy với Arduino IDE 1.8.19 trên Ubuntu 24.04; Arduino IDE 2.x trên Windows thì hoạt động
([forum #70](https://github.com/makerspet/support/discussions/70)).

### Serial Monitor in ra ký tự rác

- Đặt Serial Monitor ở 115200 baud.
- Nhấn nút EN (reset) của ESP32. Ký tự rác thường xuất hiện ngay sau khi nạp firmware.

### Những board ESP32 nào được hỗ trợ?

ESP32, ESP32-S3 và ESP32-E. Mỗi loại có một file cấu hình tương ứng trong
[thư mục data](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data) của firmware. Bo
mạch trong bộ kit dùng [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
mặc định.

!!! warning
    Dùng cấu hình ESP32-S3 trên ESP32 thường (hoặc ngược lại) có thể khiến board liên tục khởi động
    vào chế độ cài đặt WiFi (chế độ AP): các cấu hình dùng GPIO khác nhau cho nút reset, nên nút
    trông như luôn bị nhấn.

## B.5 WiFi và kết nối với máy tính chạy ROS2

### Ý nghĩa của LED trạng thái trên ESP32

| LED | Ý nghĩa |
|---|---|
| Sáng liên tục | Chế độ AP: ESP32 phát điểm phát WiFi `KAIA.AI` riêng để cài đặt |
| Nhấp nháy chậm, mỗi giây một lần | Đang kết nối WiFi của bạn |
| Nhấp nháy rất chậm, 20 giây một lần | Đã kết nối WiFi, đang kết nối máy tính chạy ROS2 |
| Nhấp nháy nhanh | Đã kết nối máy tính chạy ROS2 |

### Cách đặt lại cấu hình WiFi

Để nhập lại tên mạng và mật khẩu WiFi hoặc địa chỉ IP của máy tính:

1. Cấp điện cho ESP32 (qua USB hoặc pin).
2. Nhấn nút reset (EN) của ESP32.
3. Trong vòng một giây, nhấn giữ BOOT. LED nhấp nháy rất nhanh.
4. Tiếp tục giữ BOOT cho đến khi LED sáng liên tục.
5. Thả BOOT. ESP32 khởi động lại ở chế độ AP (cấu hình WiFi).
6. Kết nối điện thoại hoặc máy tính với WiFi `KAIA.AI`, mở `http://192.168.4.1`, nhập thông tin và
   nhấp **Connect**. Connect lưu thông tin và khởi động lại ESP32; không có nút Save.

!!! tip
    Khi đang kết nối với `KAIA.AI`, bạn có thể xem những gì ESP32 đã lưu tại
    `http://192.168.4.1/network.yaml` (thiết lập WiFi) và `http://192.168.4.1/config.yaml`
    (cấu hình bo mạch) ([forum #93](https://github.com/makerspet/support/discussions/93)).

### ESP32 không kết nối được WiFi

- Kiểm tra tên mạng và mật khẩu WiFi bạn đã nhập.
- WiFi của bạn phải là **2.4 GHz**; ESP32 không hỗ trợ 5 GHz.
- Nhấn nút reset (EN) của ESP32. Cách này thường có tác dụng nếu WiFi đã được cấu hình đúng.
- Đảm bảo bạn đã nạp đúng `config.yaml` cho bo mạch của mình (xem mục tiếp theo).
- Đặt lại cấu hình WiFi (ở trên) và nhập lại thông tin.

### ESP32 luôn khởi động vào chế độ cài đặt WiFi: "BOOT button pressed"

ESP32 không bao giờ vào được WiFi của bạn. Thay vào đó, mỗi lần khởi động, Serial Monitor báo nút
BOOT đang được nhấn và ESP32 bật điểm phát cài đặt `KAIA.AI`, dù bạn không hề chạm vào nút:

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

Gần như chắc chắn nút BOOT không có vấn đề. Dữ liệu sketch đang chứa `config.yaml` sai cho bo mạch
của bạn. Các bo mạch mà firmware hỗ trợ dùng chân GPIO khác nhau cho nút BOOT. Một cấu hình viết
cho bo mạch khác sẽ trỏ tới một chân mà bo mạch của bạn không dùng, và firmware đọc chân đó như một
nút đang bị giữ.

Để sửa, hãy nạp cấu hình đúng với bo mạch của bạn làm dữ liệu sketch (chương 3). Với bo mạch điều
khiển Maker's Pet BDC-30P và kit phát triển Maker's Pet ESP32-E 30 chân trong bộ kit, đó là
[`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml) mặc
định.

### ESP32 kết nối được WiFi nhưng không kết nối được máy tính chạy ROS2

Serial Monitor liên tục in `Connecting to Micro-ROS agent ...` mà không có `success`.

- Đảm bảo container `kaiaai/kaiaai:iron` đang chạy và bên trong nó bạn đã khởi chạy
  `ros2 launch kaiaai_bringup physical.launch.py`.
- Đảm bảo robot và máy tính ở cùng một mạng WiFi nội bộ.
- WiFi ở quán cà phê, nhà hàng và trường đại học thường chặn các thiết bị giao tiếp với nhau (cách
  ly client, client isolation). Hãy thử với điểm phát WiFi (hotspot) từ điện thoại
  ([forum #69](https://github.com/makerspet/support/discussions/69)).
- Đảm bảo tường lửa của máy tính cho phép các kết nối đến trong mạng nội bộ.
- Thử tắt phần mềm diệt virus. (Avast bắt đầu chặn các cổng này từ tháng 12 năm 2025.)
- Kiểm tra xem địa chỉ IP của máy tính có thay đổi không. Nếu có, hãy đặt lại cấu hình WiFi và nhập
  địa chỉ mới.

- Cách cuối cùng: gắn các cổng được publish vào địa chỉ IPv4 của máy tính trong lệnh `docker run`.
  Cách này đã giải quyết được cho một người dùng Windows vẫn ping được robot
  ([forum #93](https://github.com/makerspet/support/discussions/93)):

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### Lỗi CRC thường xuyên hoặc "message(s) lost"

Các dòng `RESULT_CRC_ERROR` và `N message(s) lost` xuất hiện thường xuyên trong output của ROS2 (và
RViz bị đứng với lỗi "queue full") gần như luôn có nghĩa là mất gói WiFi, không phải LiDAR bị lỗi.

- Đặt robot và máy tính gần router WiFi.
- Dùng một mạng 2.4 GHz riêng, và tránh dùng WiFi nặng khi robot đang chạy: xem video trực tuyến,
  tải file lớn, đồng bộ đám mây (ví dụ OneDrive).
- Kiểm tra máy tính không thiếu CPU hay bộ nhớ, và pin không bị yếu.
- Giữ anten PCB của ESP32 cách đồng và các bo mạch khác vài centimet, cả phía trên lẫn phía dưới,
  với đầu anten/USB hướng ra ngoài. Đừng kẹp ESP32 giữa LiDAR và bo mạch chính. Nên chọn module có
  anten nhô ra khỏi mép bo mạch.
- Nếu chỉ xảy ra trên một robot, hãy thử một ESP32 chắc chắn còn tốt. Một số module phát sóng kém
  ([forum #47](https://github.com/makerspet/support/discussions/47)).

### Lỗi micro-ROS trong Serial Monitor

```
rmw_uros_sync_session() error 1
OK
UTC time Thu Jan  1 00:00:06 1970
rclc_node_init_default(pet) error 1
addROSParams() error 1
...
rclc_executor_spin_some() error 1
rcl_publish(telem_msg) error 300
rclc_executor_spin_some() error 1
...
```

Nhấn nút reset (EN) của ESP32.

## B.6 Docker và ROS2 trên máy tính

### `docker run` hoặc `docker pull` thất bại: "error during connect"

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

Docker engine chưa chạy. Mở Docker Desktop và thử lại.

### `docker run` thất bại: "Ports are not available"

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

Khởi động lại máy tính Windows.

### `docker run` thất bại: container name "/makerspet" is already in use

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

Container `makerspet` từ lần trước vẫn đang chạy. Dừng nó rồi chạy lại `docker run`:

```
docker container stop makerspet
```

Để tránh lỗi này, khi xong việc hãy thoát tất cả các shell của container thay vì chỉ đóng cửa sổ
PowerShell.

### RViz hoặc giao diện đồ họa khác không khởi động được: "could not connect to display"

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

Trên Windows, hãy khởi động X server trước khi mở bất kỳ giao diện đồ họa nào. Trên Ubuntu, kiểm
tra bạn đã dùng lệnh `docker run` cho Ubuntu (chương 8), không phải lệnh cho Windows.

### Không chạy được X11: xem giao diện đồ họa qua VNC

Dùng VNC (ví dụ thay cho XQuartz trên Mac); TigerVNC và Xfce có sẵn trong image. Khởi động
container và VNC server, rồi trỏ một trình xem VNC tới `localhost:5901`:

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### Lệnh ROS2 không thoát kể cả sau khi nhấn Ctrl-C

Từ một cửa sổ Bash khác trong container, liệt kê các tiến trình bằng `ps -al` và `kill` các tiến
trình `ros2` và `python3` bị treo theo PID (ở đây là 334 và 272):

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### Cài WSL2 trên Windows thất bại

Làm theo [hướng dẫn cài đặt WSL](https://learn.microsoft.com/en-us/windows/wsl/install) và
[trang khắc phục sự cố WSL](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting) của
Microsoft. Cách cuối cùng là chạy Ubuntu trong máy ảo (phụ lục A); ROS2 sẽ chạy giật.

### Làm sao giữ lại thay đổi khi khởi động lại container?

Container mới tạo từ image sẽ mất các thay đổi đã làm trong container cũ. Hãy commit container đang
chạy vào image; để sao lưu ra ngoài máy tính, push nó lên repository Docker Hub của riêng bạn:

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

Với image Jazzy, dùng `kaiaai/kaiaai:jazzy`.

!!! warning
    Đừng commit hay công khai một image có chứa thông tin bí mật, chẳng hạn thông tin đăng nhập WiFi.


### Chạy nhiều robot từ một máy tính

Đơn giản nhất: mỗi robot một Docker container, mỗi container có `--name` và cổng UDP trên máy chủ
riêng. Trỏ cấu hình WiFi của từng robot tới cổng của nó:

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

Để tách namespace topic thật sự, sửa các file YAML trong `/ros_ws/src/makerspet_mini/config` (ví
dụ [`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml)), theo
kiểu Turtlebot3. Với image Jazzy, mỗi container có mạng riêng, nên không cần `--ipc=host`.

### Chạy phần ROS2 trên Raspberry Pi (ARM64)

Docker image chỉ hỗ trợ x86-64, nên trên board ARM64 như Raspberry Pi, hãy cài ROS2 trực tiếp:

1. Cài Ubuntu 22.04 lên Pi.
2. Cài ROS2 Iron bằng
   [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh)
   (hoặc theo hướng dẫn chính thức cài ROS2 Iron trên Ubuntu).
3. Cài các thành phần bổ sung của Kaia.ai bằng
   [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh).

Với ROS2 Jazzy, dùng Ubuntu 24.04 cùng
[`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh)
và [`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh).

!!! note
    Robot trong bộ kit không có Raspberry Pi trên thân; Pi chỉ thay thế cho máy tính.

## B.7 LiDAR

Kiểm tra theo thứ tự: LiDAR quay, ESP32 nhận được dữ liệu của nó, dữ liệu đến được ROS2.

### LiDAR không quay

LiDAR sẽ bắt đầu quay khi robot kết nối với máy tính chạy ROS2. Nếu không:

- Kiểm tra dây nối LiDAR.
- Kiểm tra model của bạn có trong [danh sách các model LiDAR được hỗ trợ](https://github.com/kaiaai/kaiaai).
- Đảm bảo cả firmware lẫn ROS2 đều được cấu hình cho model của bạn (xem bên dưới). Cả hai mặc định
  là LDROBOT LD14P.

### Kiểm tra ESP32 nhận được dữ liệu LiDAR

Khi LiDAR đang quay, theo dõi dữ liệu telemetry trong Serial Monitor. **LiDAR RPM không được bằng 0:**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

`LiDAR RPM 0.00` nghĩa là ESP32 không nhận được dữ liệu LiDAR. Kiểm tra dây nối và cấu hình model.

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    Các model trông giống nhau chưa chắc đã tương thích. Một người lắp ráp dùng LDROBOT LD14 (không
    phải LD14P) thấy `LiDAR RPM 0.00` và không có dữ liệu quét trong RViz; đổi sang LD14P thì hết
    lỗi ([forum #62](https://github.com/makerspet/support/discussions/62)).

### Kiểm tra dữ liệu LiDAR đến được ROS2

Khởi chạy RViz:

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

Bạn sẽ thấy các điểm LiDAR cập nhật trực tiếp. Nếu không, hãy đọc output trong terminal ROS2:

- Kiểm tra model LiDAR được in ra (`LDS model ...`). Nếu không phải model của bạn, phía ROS2 bị cấu
  hình sai (xem bên dưới).
- Tìm các dòng lỗi CRC và "message(s) lost". WiFi không ổn định gây ra chúng (B.5), và model LiDAR
  sai trong cấu hình ROS2 cũng vậy.

![Model LiDAR mong đợi được in ra; "message(s) lost" nghĩa là mất gói WiFi. Từ forum #25.](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### Dùng LiDAR khác ngoài LD14P

Đổi model ở **hai** nơi:

1. **Firmware.** Trong mục `lidar:` của `config.yaml`, comment tất cả các dòng `model:` trừ dòng
   của bạn, rồi nạp lại dữ liệu sketch. Khi khởi động, Serial Monitor sẽ in `LIDAR model` và model
   của bạn.
2. **ROS2.** Trong container, đặt `lidar_model` trong `/ros_ws/src/makerspet_mini/config/telem.yaml`
   (ví dụ `3IROBOTIX-DELTA-2G`). Commit container để giữ thay đổi (B.6).

([forum #25](https://github.com/makerspet/support/discussions/25).) Hướng dẫn đấu dây (tiếng Anh):

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![Delta-2G nối vào cổng LiDAR của BDC-30P. Từ forum #25.](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![Sơ đồ chân đầu nối của LDS02RR. Từ forum #45.](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    Chân TX của Delta-2G xuất 5 V, không phải 3.3 V. Bạn có thể mắc nối tiếp một điện trở (100 Ω
    đến 10 kΩ) với TX ([forum #25](https://github.com/makerspet/support/discussions/25)).

### Mạch chuyển đổi tự làm, rẻ hơn cho LDS02RR

Nếu phí vận chuyển mạch chuyển đổi LDS02RR chính hãng quá đắt, hãy điều khiển động cơ LiDAR bằng
một TB6612FNG đấu theo
[sơ đồ mạch LDS02RR-ADPT-V030](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf).
Vị trí đầu nối có trong ảnh sản phẩm (và sơ đồ chân ở trên, từ
[forum #45](https://github.com/makerspet/support/discussions/45)), nên bạn không cần mở vỏ LiDAR.
Các file sản xuất (CAM/CPL) của mạch chuyển đổi không còn được phát hành nữa.

### Dùng chân ESP32 nào cho UART của LiDAR? (ESP32-S3, WROVER)

- **ESP32-S3:** cổng serial phần cứng 1 trên GPIO17 (TX) và GPIO18 (RX).
- **ESP32-WROVER:** GPIO16 và GPIO17 được dành cho PSRAM. Chuyển TX/RX của LiDAR sang GPIO32/33.

Nếu LiDAR tắt trước khi đạt tốc độ (lỗi RPM động cơ), hãy tăng `scan_rpm_err_thresh` để nó có thời
gian tăng tốc.

## B.8 Lập bản đồ và điều hướng

### Chuẩn bị nơi ở trước

- Che chắn (ví dụ bằng bìa các-tông) những vật LiDAR không phát hiện được: vật màu đen (không phản
  xạ) và trong suốt, vật thấp hơn mặt phẳng tia laser, vật rất mảnh như lưới thưa và mảnh, gương và
  vật phản xạ mạnh, và vật được chiếu bởi ánh sáng giàu hồng ngoại gần (ánh nắng, bóng đèn sợi đốt).
- Robot không đi qua được thảm dày hoặc gờ cửa cao hơn khoảng 5 mm (1/5″).
- Giữ khung cảnh đứng yên khi lập bản đồ; đừng mở hay đóng cửa.
- Dọn bớt đồ đạc, và chừa nhiều khoảng trống giữa các vật cản.
- Chặn các đoạn dốc. Sàn dốc làm nghiêng mặt phẳng tia laser của LiDAR và làm hỏng bản đồ.

### Lỗi "Goal Failed"

Robot không tìm được đường đi an toàn, thường vì các vật cản quá sát nhau. Robot từ chối đường đi
quá gần vật cản, kể cả khi không chạm vào nó.

- Đảm bảo bạn có một bản đồ sạch.
- Dọn bớt vật cản, và chừa nhiều khoảng trống giữa những vật còn lại.

![Một bản đồ sạch.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Máy tính chậm cũng có thể làm điều hướng thất bại. Các lỗi như
`Transform data too old when converting from odom to map` nghĩa là việc xử lý odometry mất quá nhiều
thời gian. Đóng các chương trình nặng, hoặc dùng máy tính nhanh hơn.

Tốc độ, bán kính inflation (khoảng cách robot giữ với vật cản) và các thiết lập khác nằm trong
`/ros_ws/src/makerspet_mini/config/navigation.yaml` trong container
([trên GitHub](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml)). Để
tinh chỉnh, hãy tìm "ROS2 Nav2 tuning"; nếu bạn tìm được giá trị tốt hơn, hãy chia sẻ trên diễn đàn.

!!! note
    Nếu bạn đã thay đổi kích thước robot (bản tự chế của riêng bạn), hãy cập nhật nó trong
    `config.yaml` của firmware, trong URDF và có thể cả `navigation.yaml`
    ([forum #60](https://github.com/makerspet/support/discussions/60)).

### Bản đồ bị lệch hoặc méo

Lập bản đồ thật chậm, cả khi đi thẳng lẫn khi rẽ; di chuyển nhanh làm SLAM lệch bản đồ rất nhiều.
Trước tiên hãy kiểm tra cảm biến bằng `ros2 launch kaiaai_bringup monitor_robot.launch.py`, rồi lập
bản đồ bằng cách lái với teleop. Bắt đầu với một căn phòng đơn giản (một vật cản ở giữa).

Nếu bản đồ bị méo đúng lúc robot di chuyển, hãy kiểm tra thêm việc hiệu chỉnh encoder (mục tiếp theo).

### Bản đồ bị méo, hoặc robot chạy ra ngoài bản đồ (hiệu chỉnh encoder)

Có lẽ tốc độ bánh xe thực tế không khớp với tốc độ được ra lệnh, thường vì PPR (số xung mỗi vòng)
của encoder trong `config.yaml` bị sai.

1. Đọc các giá trị hiện tại:

        ros2 param get /pet motor.encoder.ppr

    Cũng hữu ích: `motor.left.encoder.now`, `motor.right.encoder.now`, `motor.left.rpm.now`,
    `motor.right.rpm.now`, `base.wheel.diameter` và `base.wheel.track`.

2. Đếm số tick encoder trong một vòng quay đầy đủ của bánh xe rồi chia cho 4. Firmware nhân PPR
   trong cấu hình với 4 cho các sườn tín hiệu quadrature, nên hãy nhập giá trị 1×.
3. Đặt PPR đúng và một Max RPM mà động cơ thực sự đạt được, rồi nạp lại dữ liệu sketch.


### Dữ liệu quét hoặc bản đồ trượt ngang khi robot đi thẳng

Nếu dữ liệu quét hoặc bản đồ trượt theo robot khi đi thẳng, nhưng khi rẽ thì trông đúng (và
odometry đã được hiệu chỉnh), thì LiDAR đã bị lắp xoay so với frame của nó trong URDF. Thêm độ lệch
yaw tương ứng vào `rpy` của laser joint; với LiDAR lắp xoay 180 độ, thêm 3.14 rad.

### Robot di chuyển quá chậm khi điều hướng

Bộ điều khiển (controller) của Nav2, chứ không phải teleop, quyết định tốc độ điều hướng. Trong
`navigation.yaml`, mục `controller_server`, phần `FollowPath`:

- `max_vel_x`: tốc độ tiến tối đa tính bằng m/s (mặc định 0.22), đây là thông số chính. Tăng dần,
  ví dụ lên 0.30, và đặt `max_speed_xy` bằng cùng giá trị.
- `max_vel_theta`: tốc độ quay tối đa tính bằng rad/s (mặc định 1.0).
- `acc_lim_x` và `acc_lim_theta`: có thể tăng để đạt tốc độ mục tiêu nhanh hơn.

[`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml)
ghi giới hạn của hệ truyền động là `max_lin_vel: 0.4` m/s và `max_ang_vel: 7.72` rad/s (cho động cơ
200 RPM, đã giảm còn 90%), nên hãy giữ `max_vel_x` thấp hơn hẳn 0.4. Tốc độ cao hơn khiến bộ lập kế
hoạch có ít thời gian phản ứng hơn, nên hãy tăng từng chút một và chạy thử.

Khởi chạy lại phần điều hướng sau khi sửa. Để giữ thay đổi, commit container với tag của image bạn
đang chạy:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### Robot phát ra tiếng lạch cạch

Nếu bạn tự in 3D các chi tiết, hãy đặt **Seam Position** thành **Random** trong slicer khi in con
lăn, nếu không đường nối (seam) có thể làm nó kêu lạch cạch. Làm tương tự với bánh xe, nếu không
robot có thể hơi lắc lư (phụ lục D).

## B.9 Output mẫu của Serial Monitor

### Khởi động bình thường: đã kết nối WiFi và máy tính chạy ROS2

Một robot hoạt động tốt sau khi reset (đã bỏ các dòng của boot ROM):

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
Board model BDC-30P, version v1.1.0, manufacturer makerspet.com
LIDAR model LDROBOT LD14P
LIDAR RX buffer size 1024, baud rate 230400
Battery ADC attenuation 7.00, voltage 0.99V
Motor driver type IN1_IN2; motor encoder type AB_QUAD
Motor Max RPM 180.00; encoder PPR 1035.00 TPR 4140.00

Connecting to WiFi NETGEAR48 ... connected, IP 192.168.1.5
Connecting to Micro-ROS agent 192.168.1.113 ... success
Syncing time ... OK
UTC time Tue Feb 11 23:02:53 2025
micro-ROS client key 0xDD9181CC; ROS2 node /pet
Micro-ROS initialized
LiDAR info Model: LDROBOT LD14P
startLIDAR() result: OK

Telem avg 106 max 5667ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

Output này được ghi lại khi cấp điện qua USB và tắt pin, nên điện áp khoảng 1 V và LiDAR RPM bằng 0.
Khi bật pin, bạn sẽ thấy điện áp pin của mình và LiDAR RPM khác 0 (B.7).

Chỗ output dừng lại cho biết cần tìm lỗi ở đâu:

- Dừng ở `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`: chế độ cài đặt WiFi. Kết nối với
  `KAIA.AI` và cấu hình (B.5).
- Lặp lại `Connecting to WiFi ...`: xem “ESP32 không kết nối được WiFi” (B.5).
- Lặp lại `Connecting to Micro-ROS agent ...`: xem “ESP32 kết nối được WiFi nhưng không kết nối được
  máy tính chạy ROS2” (B.5).

### Đã nạp firmware nhưng chưa có dữ liệu sketch

ESP32-E trong bộ kit in ra:

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

Nạp dữ liệu sketch (chương 3).
