# Phụ lục D. In 3D các chi tiết của robot

Các chi tiết nhựa của robot là mã nguồn mở. Nếu có máy in 3D, bạn có thể tự in thay vì mua. Phần
điện tử, động cơ và ốc vít vẫn lấy từ bộ kit lắp ráp hoặc do bạn tự tìm mua.

## Tải file

Tải file từ phần “Download Files for 3D Printing” của hướng dẫn lắp ráp tại
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Trang này luôn có
phiên bản mới nhất:

- **File 3MF** cho đế, các vành bao LiDAR, cột đỡ LiDAR, cột đỡ bo mạch, con lăn, giá đỡ con lăn
  và tấm chặn của giá pin 2S
- **File 3MF** cho bánh xe
- **File 3MF** cho kẹp động cơ
- Mô hình **Autodesk Fusion 360** đầy đủ (`.f3d`), nếu bạn muốn chỉnh sửa thiết kế

Đế được thiết kế cho kit phát triển Maker's Pet ESP32-E.

## Sợi nhựa

In các chi tiết bằng **PETG**. PLA cũng dùng được nhưng mềm ra ở nhiệt độ thấp hơn nhiều: robot bằng
PLA để ngoài nắng hoặc trong xe hơi nóng có thể bị cong vênh hoặc chảy.

## Cài đặt slicer

Trong slicer, đặt **Seam Position** thành **Random** cho **con lăn** và **bánh xe**. Nếu đường nối
(seam) thẳng hàng, con lăn sẽ gõ lạch cạch đều đặn khi lăn và bánh xe làm robot hơi lắc lư.

## Các phần không in

Trong danh sách bộ kit ở chương 1, những phần sau không in:

- Bo mạch điều khiển BDC-30P và kit phát triển 30 chân Maker's Pet ESP32-E
- LiDAR LDROBOT LD14P và cáp chuyển đổi của nó
- Hai động cơ giảm tốc N20 có encoder và hai cáp động cơ
- Hai lốp xe và trục kim loại của con lăn
- Hộp pin cho 6 pin AA
- Vít M3: đầu bằng và lục giác đầu tròn

## Tùy chọn: bản mod giá pin 18650

Bản mod 2×18650 dùng hai chi tiết in trong cùng bộ file: **tấm chặn của giá pin** và **vành bao
LiDAR loại rộng**. Chương 1 hướng dẫn cách lắp, kèm các cảnh báo an toàn cho pin sạc.
