# Phụ lục A. Chạy Ubuntu trong máy ảo trên Windows

Video (tiếng Anh): [How to set up Ubuntu 22.04 on a Windows PC - using a virtual machine](https://youtu.be/q9uG86FcqVA)
{: .video-link }

!!! note "Chỉ dùng cách này khi không cài được WSL2"
    Tôi không khuyến khích cách này: theo kinh nghiệm của tôi, máy ảo làm ROS2 chạy giật. Hãy dùng
    WSL2 nếu có thể.

Ở đây bạn sẽ tạo một máy ảo (VM) bằng VMware Workstation Player, miễn phí cho mục đích cá nhân, rồi
cài Ubuntu 22.04 vào đó. Sau đó tiếp tục với chương 8, chạy mọi lệnh bên trong máy ảo. Bạn có thể
giữ Arduino IDE trên Windows (chương 2) thay vì cài nó trong máy ảo.

Bạn cần khoảng 50 GB dung lượng đĩa trống và đủ RAM để cấp cho máy ảo ít nhất 4 GB; máy tính có
16 GB là thoải mái.

## Cài VMware Workstation Player

1. Tải bộ cài VMware Workstation cho Windows. Hiện phần mềm này miễn phí cho mục đích cá nhân, giáo
   dục và thương mại, không cần license key. Video dùng VMware Player 17.6.3.

    !!! tip "Tải ở đâu"
        Tôi đã tải từ TechSpot mà không gặp vấn đề gì (tìm "VMware Workstation TechSpot"). Bạn
        cũng có thể tải trực tiếp từ Broadcom, nhưng cần tài khoản Broadcom và, theo kinh nghiệm
        của tôi, khá phiền phức.

2. Chạy bộ cài, chấp nhận thỏa thuận cấp phép và nhấp **Next**.
3. Ở trang **Custom Setup**, giữ thư mục mặc định
   (`C:\Program Files (x86)\VMware\VMware Player\`) và ô **Add VMware Workstation console tools
   into system PATH**. Nhấp **Next**.

    ![Trang Custom Setup.](yt:q9uG86FcqVA@0:36#crop=0.33,0.26,0.34,0.47)

4. Ở trang **User Experience Settings**, chọn tùy chọn cập nhật và Customer Experience theo ý bạn rồi nhấp **Next**.

5. Giữ các shortcut, nhấp **Next**, rồi **Install**.

## Tải Ubuntu 22.04

1. Trong lúc VMware đang cài, tìm "Ubuntu 22.04 download" để đến `releases.ubuntu.com/jammy/`
   (bản 22.04.5 LTS vào lúc quay video).
2. Ở mục **Desktop image**, nhấp **64-bit PC (AMD64) desktop image**. File `.iso` nặng vài gigabyte.

![Tải bản desktop image 64-bit.](yt:q9uG86FcqVA@0:59)

!!! tip
    Hãy tải bản 22.04, không phải bản mới nhất. Phần mềm ROS2 của robot được thiết lập cho 22.04.

## Tạo máy ảo

1. Mở VMware Workstation Player và nhấp **Create a New Virtual Machine**.

2. Chọn **Installer disc image file (iso)**, nhấp **Browse...** và chọn file `.iso` của Ubuntu.
   VMware nhận ra "Ubuntu 64-bit 22.04.5" và sẽ dùng Easy Install. Nhấp **Next**.

    ![Chọn image Ubuntu đã tải.](yt:q9uG86FcqVA@1:16#crop=0.175,0.24,0.27,0.5)

3. Nhập họ tên, tên tài khoản Ubuntu và mật khẩu. Nhấp **Next**.

    ![Thông tin cho Easy Install.](yt:q9uG86FcqVA@1:25#crop=0.175,0.24,0.27,0.5)

4. Đặt tên cho máy ảo, ví dụ `Ubuntu 22.04`, và đặt **Location** ngoài OneDrive, ví dụ
   `C:\Users\<you>\VM\Ubuntu 22.04`. Nhấp **Next**.

    ![Đặt tên máy ảo và lưu ngoài OneDrive.](yt:q9uG86FcqVA@1:40#crop=0.175,0.24,0.27,0.5)

    !!! warning "Không để file máy ảo trên OneDrive"
        Vị trí mặc định là `...\OneDrive\Documents\Virtual Machines\`. OneDrive sẽ liên tục sao lưu
        các file máy ảo rất lớn và thay đổi liên tục, làm chậm máy tính và mạng của bạn.

5. Ở trang **Specify Disk Capacity**, tôi đặt **Maximum disk size** là `50` GB thay vì 20 GB được
   đề xuất và chọn **Store virtual disk as a single file**. File sẽ lớn dần khi cần. Nhấp **Next**.

    ![Ổ đĩa 50 GB, một file duy nhất.](yt:q9uG86FcqVA@1:46#crop=0.175,0.24,0.27,0.5)

6. Ở trang **Ready to Create Virtual Machine**, nhấp **Customize Hardware...**.
7. Đặt **Memory** và **Processors**. Máy tôi có 16 GB và 8 nhân, nên tôi cấp cho máy ảo 8 GB
   (8192 MB) và 4 nhân. Cấp ít nhất 4 GB. Nhấp **Close**.

    ![Bộ nhớ 8 GB và 4 nhân xử lý.](yt:q9uG86FcqVA@1:58#crop=0.075,0.08,0.47,0.83)

8. Để nguyên ô **Power on this virtual machine after creation** được chọn và nhấp **Finish**.

    ![Tóm tắt: ổ đĩa 50 GB, bộ nhớ 8192 MB, 4 nhân CPU.](yt:q9uG86FcqVA@2:01#crop=0.175,0.24,0.27,0.5)

## Cài Ubuntu trong máy ảo

Máy ảo khởi động vào trình cài đặt Ubuntu.

1. Chọn kiểu bàn phím và nhấp **Continue**.
2. Làm theo hướng dẫn của trình cài đặt. Các thiết lập mặc định đều dùng được; ổ đĩa bị xóa là ổ đĩa
   ảo của máy ảo, không phải ổ đĩa Windows của bạn.
3. Khi **Installation Complete** hiện ra, nhấp **Restart Now**, rồi đăng nhập.

!!! warning
    Nếu Ubuntu đề nghị nâng cấp lên 24.04, hãy từ chối. Phần mềm robot trong sách này cần 22.04.

## Gỡ phần cứng không cần thiết và thiết lập mạng

1. Tắt máy ảo: menu hệ thống (góc trên bên phải) > **Power Off / Log Out** > **Power Off...**.
2. Nếu VMware hiện gợi ý **Removable Devices**, nhấp **OK**. Mỗi thiết bị USB chỉ kết nối với
   Windows hoặc với máy ảo, không thể cả hai.

3. Trong VMware Workstation Player, nhấp chuột phải vào máy ảo `Ubuntu 22.04` và chọn **Settings...**.

    ![Mở phần cài đặt của máy ảo.](yt:q9uG86FcqVA@4:30#crop=0.045,0.085,0.46,0.7)

4. Chọn và **Remove** những thứ còn sót lại từ Easy Install: cả hai ổ **CD/DVD (SATA)** (file `.iso`
   của Ubuntu và `autoinst.iso`) và ổ **Floppy** (`autoinst.flp`).

    ![Gỡ các ổ CD/DVD và ổ đĩa mềm.](yt:q9uG86FcqVA@4:42#crop=0.04,0.01,0.48,0.85)

5. Để các máy khác trong mạng nội bộ kết nối được tới máy ảo, chọn **Network Adapter** và đổi
   **Network connection** từ **NAT** sang **Bridged: Connected directly to the physical network**.
   Giữ ô **Replicate physical network connection state** được chọn.

    ![Đặt kết nối mạng là Bridged.](yt:q9uG86FcqVA@4:52#crop=0.04,0.01,0.48,0.85)

    !!! tip "Tại sao dùng bridged?"
        Với NAT, máy ảo nấp sau địa chỉ IP của máy tính bạn. Bridged cho máy ảo địa chỉ riêng trong
        mạng, như một máy tính độc lập.

6. Nhấp **Configure Adapters** và chỉ chọn adapter vật lý bạn đang dùng. Máy tôi dùng Wi-Fi, nên tôi
   chỉ giữ **Realtek 8822CE Wireless LAN 802.11ac PCI-E NIC**. Tên trên máy bạn sẽ khác. Nhấp **OK**.

    ![Chỉ bridge với adapter Wi-Fi.](yt:q9uG86FcqVA@5:02#crop=0.045,0.045,0.2,0.29)

7. Nhấp **OK** và khởi động máy ảo.

## Cài phần mềm robot và kết nối thiết bị USB

Tiếp tục với chương 8 để cài Arduino, Docker và ROS2, chạy mọi lệnh bên trong máy ảo.

Khi bạn cắm một thiết bị USB, chẳng hạn bo mạch ESP32 của robot, VMware hỏi nên kết nối nó với
Windows (máy chủ, host) hay với máy ảo.

![Kết nối cầu USB-UART CP2102 của ESP32 với máy chủ hoặc máy ảo.](yt:q9uG86FcqVA@5:26#crop=0.355,0.365,0.29,0.28)

- **Connect to the host** nếu Arduino IDE chạy trên Windows.
- **Connect to a virtual machine** (`Ubuntu 22.04`) nếu Arduino IDE chạy trong máy ảo.

Đừng chọn **Remember my choice and do not ask again** cho đến khi bạn chắc chắn.
