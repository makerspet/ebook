# 2. Cài đặt phần mềm trên máy tính Windows

Video (tiếng Anh): [Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

Chương này gồm hai nửa. Đầu tiên, cài Arduino IDE cùng toolchain ESP32 và firmware của robot, rồi
kiểm tra firmware biên dịch được. Sau đó, cài phần mềm trên máy tính để điều khiển robot: ROS2 chạy
trên Linux, nên bạn cài thêm WSL2, Docker Desktop, một X server (để xem các chương trình Linux có
giao diện đồ họa) và PowerShell, rồi tải image phần mềm robot.

Bạn cần một máy tính Windows 10 (hoặc mới hơn) có ít nhất 8 GB RAM và kết nối internet, chưa cần
robot. Hãy chuẩn bị cho những lượt tải dung lượng lớn và vài lần khởi động lại máy.

!!! note
    Nếu dùng Ubuntu Linux, hãy chuyển sang chương 8. Nếu chỉ chạy mô phỏng (chương 6), bỏ qua phần
    Arduino: cài WSL2, Docker Desktop, X server và PowerShell, rồi tải Docker image.

!!! tip "Dùng Arduino IDE nào?"
    Cả Arduino IDE 2.x lẫn 1.8.19 đều dùng được. Tôi khuyên dùng **1.8.19**: bản này đã được kiểm
    chứng và không còn cập nhật, nên sẽ không thay đổi bất ngờ, còn 2.x từng khiến tôi đau đầu vài
    lần. Chương này trình bày 2.x trước, sau đó đến [1.8.19](#if-you-prefer-arduino-ide-1-8-19).

## Cài Arduino IDE 2

1. Trên arduino.cc, mở **Software** và trong mục **Arduino IDE 2.x**, tải tùy chọn **Windows** đầu
   tiên (Win 10 and newer, 64 bits). Video dùng Arduino IDE 2.3.4.
   ![Các tùy chọn tải Arduino IDE 2.](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. Chạy trình cài đặt, giữ các thiết lập mặc định rồi mở IDE. Nếu Windows Firewall hỏi, nhấp
   **Allow**.

## Thêm toolchain ESP32 của Espressif

Bộ não của robot là ESP32, nên IDE cần trình biên dịch và SDK cho ESP32 của Espressif.

1. Vào **File → Preferences**. Trong ô **Additional boards manager URLs**, dán URL này rồi nhấp
   **OK**:

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences: dán URL của Espressif và nhấp OK.](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. Vào **Tools → Board → Boards Manager** (trình quản lý board).
3. Tìm `Espressif`. Với **esp32 by Espressif Systems**, chọn phiên bản **2.0.17**, không chọn bản
   mới nhất, rồi nhấp **INSTALL**. Sau đó đóng IDE.
   ![Chọn phiên bản 2.0.17.](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "Cập nhật sau khi quay video"
    Hãy giữ gói board ESP32 ở phiên bản **2.0.17**:

    - Không dùng **2.0.15**: HardwareSerial của bản này bị lỗi, nên firmware vẫn biên dịch được
      nhưng LiDAR không trả về dữ liệu. Từ 2.0.16 trở lên đều chạy; khuyên dùng 2.0.17.
    - Không dùng **3.x**: bản này đã bỏ `ledcAttachPin`/`ledcSetup`, mà firmware lại dùng chúng.

## Tải project firmware của robot {: #download-the-robot-firmware-project }

1. Truy cập [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) và nhấp
   **Releases**.
   ![Repository kaiaai/firmware; Releases nằm bên phải.](yt:IOQBNl0O_tI@1:34)
2. Trong bản phát hành mới nhất, mở rộng **Assets** và tải **Source code (zip)**.
   ![Tải Source code (zip).](yt:IOQBNl0O_tI@1:38)
3. Mở file ZIP (`firmware-0.8.6.zip` vào thời điểm viết sách) và vào thư mục `firmware-*` bên
   trong. Thư mục này chứa `.arduinoIDE`, `kaiaai-esp32`, `libraries`, `tools` và vài file khác.
   ![Bên trong thư mục firmware-*.](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. Sao chép **toàn bộ** nội dung thư mục đó vào thư mục sketch Arduino của bạn, thường là
   `Documents\Arduino`. Bước này cài project firmware và các phiên bản thư viện đã được kiểm thử mà
   nó cần.
   ![Sao chép toàn bộ vào thư mục sketch.](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    Thư mục sketch của bạn hiển thị ở mục **Sketchbook location** trong **File → Preferences**. Nếu
    dùng OneDrive, thư mục này có thể nằm trong OneDrive, như trong video.

## Cài plugin cho Arduino IDE

Plugin `arduino-spiffs-upload` dùng để nạp các file cấu hình của robot lên ESP32 ở bước sau.

1. Trong file ZIP, vào `.arduinoIDE`, rồi `plugins`.
2. Sao chép toàn bộ nội dung bên trong vào thư mục plugin của Arduino IDE, tạo thư mục nếu chưa có:

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    Thay `YourUserName` bằng tên người dùng Windows của bạn.

    ![Sao chép arduino-spiffs-upload-1.1.5.vsix vào thư mục .arduinoIDE\plugins.](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## Biên dịch firmware

1. Mở Arduino IDE. Nếu IDE đề nghị cập nhật thư viện hoặc board, nhấp **LATER**. Phiên bản mới hơn
   có thể làm hỏng quá trình biên dịch.
   ![Nhấp LATER khi được đề nghị cập nhật.](yt:IOQBNl0O_tI@2:20)
2. Vào **File → Open** và mở sketch `kaiaai-esp32` từ thư mục sketch của bạn.
3. Nhấp ô chọn board, chọn **Select other board and port**, tìm `doit`, chọn
   **DOIT ESP32 DEVKIT V1** rồi nhấp **OK**. Không cần chọn cổng để biên dịch.
   ![Chọn DOIT ESP32 DEVKIT V1.](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. Nhấp **Verify** (dấu tích). Quá trình biên dịch có thể mất vài phút và phải kết thúc không lỗi,
   kèm bảng tóm tắt bộ nhớ.
   ![Firmware đã biên dịch xong.](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "Cập nhật sau khi quay video"
    Library Manager của Arduino IDE 2.x có thể âm thầm thay các thư viện `MotorController` và `PID`
    đi kèm bằng thư viện trùng tên của tác giả khác, gây ra lỗi như
    `use of deleted function MotorController()` hoặc `ledcAttachPin was not declared`. Để tránh,
    hãy đổi tên các thư viện kaiaai trong `Documents\Arduino\libraries` (ví dụ thành
    `MotorController_kaia`).

!!! tip "Lỗi biên dịch: `#error This code runs on ESP32`"
    Chưa chọn board ESP32. Chọn board như ở bước 3. Nếu danh sách không có board ESP32 nào, hãy thêm
    toolchain Espressif trước.

## Nếu bạn thích dùng Arduino IDE 1.8.19 {: #if-you-prefer-arduino-ide-1-8-19 }

Dùng phần này thay cho IDE 2; nếu không, chuyển thẳng đến [Cài WSL2 trên Windows](#install-windows-wsl2).

1. Trên trang **Software** của arduino.cc, trong mục **Legacy IDE (1.8.X)**, tải **Arduino IDE 1.8.19**
   cho Windows (Win 7 and newer). Cài đặt rồi mở IDE.
   ![Arduino IDE 1.8.19 trong mục Legacy IDE.](yt:IOQBNl0O_tI@2:56)
2. Trong **File → Preferences**, dán cùng URL của Espressif vào **Additional Boards Manager URLs**.
   Trong **Tools → Board → Boards Manager**, tìm `esp32`, chọn phiên bản **2.0.17** của
   **esp32 by Espressif Systems** rồi nhấp **Install**.

<div class="pair" markdown="1">
![File → Preferences trong IDE 1.8.19.](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager: esp32 2.0.17.](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. Sao chép project firmware vào `Documents\Arduino` như ở mục
   [Tải project firmware của robot](#download-the-robot-firmware-project). Với IDE 1.8.19, thư mục
   `tools` vừa sao chép sẽ thêm mục **Tools → ESP32 Sketch Data Upload**; bỏ qua bước cài plugin.
4. Vào **File → Open** và mở `Documents\Arduino\kaiaai-esp32`.
5. Vào **Tools → Board → ESP32 Arduino** và chọn **ESP32 Dev Module**.
   ![Chọn ESP32 Dev Module.](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. Nhấp **Verify**. Quá trình này có thể mất vài phút và phải kết thúc không lỗi.
   ![Biên dịch trong Arduino IDE 1.8.19.](yt:IOQBNl0O_tI@4:16)

## Cài WSL2 trên Windows {: #install-windows-wsl2 }

ROS2, phần mềm điều khiển robot, chạy trên Linux. WSL2 (Windows Subsystem for Linux) chạy Linux
ngay trên máy tính Windows của bạn.

1. Nhấp **Start**, gõ `cmd`, và tại **Command Prompt** chọn **Run as administrator**.
   ![Chạy Command Prompt với quyền quản trị.](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. Chạy lệnh sau và đợi đến khi lệnh báo thành công:

    ```
    wsl --install --no-distribution
    ```

    ![WSL2 đã cài xong; khởi động lại máy để hoàn tất.](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. Khởi động lại máy tính.

!!! update "Cập nhật sau khi quay video"
    Nếu không cài được WSL2, hãy làm theo hướng dẫn cài đặt và khắc phục sự cố WSL của Microsoft
    trên learn.microsoft.com. Phương án cuối cùng là chạy Ubuntu trong máy ảo (phụ lục A), dù theo
    kinh nghiệm của tôi cách này khiến ROS2 bị giật.

## Cài Docker Desktop

Docker cài và chạy cả một bộ phần mềm robot lớn chỉ trong một lần.

1. Vào docs.docker.com/desktop/install/windows-install/ và tải
   **Docker Desktop for Windows - x86_64** (cho máy tính Intel hoặc AMD thông thường).
   ![Tải trình cài đặt x86_64.](yt:IOQBNl0O_tI@4:54)
2. Chạy `Docker Desktop Installer.exe`, giữ nguyên dấu chọn ở **Add shortcut to desktop** rồi nhấp **OK**.
3. Khi thấy **Installation succeeded**, nhấp **Close and restart**.
   ![Nhấp Close and restart.](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    Docker Desktop miễn phí cho mục đích cá nhân; doanh nghiệp lớn dùng cho mục đích thương mại cần
    mua gói trả phí.

## Cài X server

X server hiển thị giao diện đồ họa của phần mềm robot chạy trên Linux, chẳng hạn khung xem bản đồ,
lên màn hình Windows của bạn. Video dùng VcXsrv.

1. Truy cập [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/) và nhấp
   **Download**.
   ![Tải VcXsrv từ SourceForge.](yt:IOQBNl0O_tI@5:34)
2. Chạy trình cài đặt `vcxsrv` với các thành phần và thư mục mặc định.

## Mở Docker Desktop và X server

1. Mở **Docker Desktop** từ biểu tượng trên desktop. Không cần tài khoản: nhấp **Skip** ở màn hình
   đăng nhập và màn hình khảo sát. Khi Docker Engine đã khởi động, đóng cửa sổ lại; engine vẫn
   tiếp tục chạy.

![Docker Engine đang khởi động.](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. Mở **XLaunch** từ desktop. Ở màn hình **Display settings**, đặt **Display number** là `0`
   (số không), giữ **Multiple windows** rồi nhấp **Next**. Giữ các thiết lập mặc định còn lại và
   nhấp **Finish**.
   ![Đặt Display number là 0.](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    Mở X server sau mỗi lần khởi động lại máy tính, trước khi chạy bất kỳ giao diện đồ họa nào của
    robot. Nếu RViz hoặc giao diện ROS2 khác báo `could not connect to display`, nghĩa là X server
    chưa chạy.

## Cài PowerShell

Bạn sẽ gõ các lệnh Docker của robot trong PowerShell.

1. Truy cập [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell) và nhấp
   **Releases**.
   ![Mở trang phát hành của PowerShell.](yt:IOQBNl0O_tI@6:22)
2. Trong **Assets** của bản phát hành mới nhất, tải `PowerShell-<version>-win-x64.exe` (trong video là
   `PowerShell-7.5.0-win-x64.exe`).
   ![Tải file win-x64.exe.](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. Chạy trình cài đặt.
4. Nhấp **Start**, gõ `powershell` và mở **PowerShell 7 (x64)**. Ghim nó vào thanh tác vụ.
   ![PowerShell 7 (x64), không phải Windows PowerShell cũ.](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## Tải image phần mềm robot

1. Đảm bảo Docker Desktop đang chạy.
2. Trong PowerShell, gõ:

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![docker pull trong PowerShell.](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. Image có dung lượng lớn. Khi tải xong, PowerShell hiển thị
   `Status: Downloaded newer image for kaiaai/kaiaai:iron`.
   ![Image đã tải xong.](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "`docker pull` lỗi với `error during connect`"
    Một lỗi như sau:

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    nghĩa là Docker engine chưa chạy. Mở Docker Desktop, đợi engine khởi động rồi thử lại.

!!! update "Cập nhật sau khi quay video"
    Ngoài ra còn có image ROS2 Jazzy, `kaiaai/kaiaai:jazzy`. Sách này dùng image Iron,
    `kaiaai/kaiaai:iron`.

Phần mềm đã được cài xong. Tiếp theo, bạn sẽ nạp firmware và chạy thử robot.
