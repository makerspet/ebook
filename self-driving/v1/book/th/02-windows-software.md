# 2. ติดตั้งซอฟต์แวร์บน PC ที่ใช้ Windows

วิดีโอ (ภาษาอังกฤษ): [Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

บทนี้แบ่งเป็นสองส่วน ส่วนแรก ติดตั้ง Arduino IDE พร้อม toolchain ของ ESP32 และเฟิร์มแวร์ของหุ่นยนต์ แล้วตรวจว่าเฟิร์มแวร์คอมไพล์ผ่าน ส่วนที่สอง ติดตั้งซอฟต์แวร์ฝั่ง PC ที่ควบคุมหุ่นยนต์: ROS2 รันบน Linux คุณจึงต้องติดตั้ง WSL2, Docker Desktop, X server (เพื่อแสดงโปรแกรม GUI ของ Linux) และ PowerShell แล้วดาวน์โหลดอิมเมจซอฟต์แวร์ของหุ่นยนต์

คุณต้องมี PC ที่ใช้ Windows 10 (หรือใหม่กว่า) ซึ่งมี RAM อย่างน้อย 8 GB และต่ออินเทอร์เน็ตได้ แต่ยังไม่ต้องใช้หุ่นยนต์ เตรียมรับการดาวน์โหลดไฟล์ขนาดใหญ่และการรีบูตสองสามครั้ง

!!! note
    ถ้าใช้ Ubuntu Linux ให้ข้ามไปบทที่ 8 แทน ถ้าต้องการแค่การจำลอง (บทที่ 6) ให้ข้ามส่วนของ Arduino: ติดตั้ง WSL2, Docker Desktop, X server และ PowerShell แล้วดาวน์โหลดอิมเมจ Docker

!!! tip "ใช้ Arduino IDE รุ่นไหนดี"
    ใช้ได้ทั้ง Arduino IDE 2.x และ 1.8.19 ผมแนะนำ **1.8.19**: ผ่านการใช้งานมานานจนเชื่อถือได้ และหยุดพัฒนาแล้ว จึงไม่เปลี่ยนไปโดยไม่รู้ตัว ส่วน 2.x เคยทำให้ผมปวดหัวมาบ้าง บทนี้อธิบาย 2.x ก่อน แล้วจึงเป็น [1.8.19](#if-you-prefer-arduino-ide-1-8-19)

## ติดตั้ง Arduino IDE 2

1. ที่ arduino.cc เปิดหน้า **Software** แล้วใต้ **Arduino IDE 2.x** ให้ดาวน์โหลดตัวเลือก **Windows** แรกสุด (Win 10 and newer, 64 bits) วิดีโอใช้ Arduino IDE 2.3.4
   ![ตัวเลือกการดาวน์โหลด Arduino IDE 2](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. รันตัวติดตั้ง ใช้ค่าเริ่มต้นทั้งหมด แล้วเปิด IDE ถ้า Windows Firewall ถาม ให้คลิก **Allow**

## เพิ่ม toolchain ESP32 ของ Espressif

สมองของหุ่นยนต์คือ ESP32 ดังนั้น IDE ต้องมีคอมไพเลอร์และ SDK สำหรับ ESP32 ของ Espressif

1. ไปที่ **File → Preferences** ในช่อง **Additional boards manager URLs** ให้วาง URL นี้ แล้วคลิก **OK**:

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences: วาง URL ของ Espressif แล้วคลิก OK](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. ไปที่ **Tools → Board → Boards Manager** (ตัวจัดการบอร์ด)
3. ค้นหา `Espressif` ที่ **esp32 by Espressif Systems** ให้เลือกเวอร์ชัน **2.0.17** ไม่ใช่เวอร์ชันล่าสุด แล้วคลิก **INSTALL** จากนั้นปิด IDE
   ![เลือกเวอร์ชัน 2.0.17](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "หลังจากบันทึกวิดีโอ"
    ใช้แพ็กเกจบอร์ด ESP32 เวอร์ชัน **2.0.17** ต่อไป:

    - ไม่ใช่ **2.0.15**: HardwareSerial ของเวอร์ชันนี้มีบั๊ก เฟิร์มแวร์จึงคอมไพล์ผ่าน แต่ LiDAR ไม่ส่งข้อมูลกลับมา เวอร์ชัน 2.0.16 ขึ้นไปใช้ได้ แนะนำ 2.0.17
    - ไม่ใช่ **3.x**: เวอร์ชันนี้ตัด `ledcAttachPin`/`ledcSetup` ออก ซึ่งเฟิร์มแวร์ใช้อยู่

## ดาวน์โหลดโปรเจกต์เฟิร์มแวร์ของหุ่นยนต์ {: #download-the-robot-firmware-project }

1. เข้าไปที่ [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) แล้วคลิก **Releases**
   ![รีโพสิทอรี kaiaai/firmware โดย Releases อยู่ทางขวา](yt:IOQBNl0O_tI@1:34)
2. ใน release ล่าสุด ให้กางส่วน **Assets** แล้วดาวน์โหลด **Source code (zip)**
   ![ดาวน์โหลด Source code (zip)](yt:IOQBNl0O_tI@1:38)
3. เปิดไฟล์ ZIP (ขณะที่เขียนคือ `firmware-0.8.6.zip`) แล้วเข้าไปในโฟลเดอร์ `firmware-*` ข้างในมี `.arduinoIDE`, `kaiaai-esp32`, `libraries`, `tools` และไฟล์อีกไม่กี่ไฟล์
   ![ภายในโฟลเดอร์ firmware-*](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. คัดลอก**ทุกอย่าง**ในโฟลเดอร์นั้นไปไว้ในโฟลเดอร์ sketch ของ Arduino ซึ่งปกติคือ `Documents\Arduino` ขั้นตอนนี้ติดตั้งโปรเจกต์เฟิร์มแวร์และไลบรารีที่ต้องใช้ในเวอร์ชันที่ทดสอบแล้ว
   ![คัดลอกทุกอย่างไปไว้ในโฟลเดอร์ sketch](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    โฟลเดอร์ sketch ของคุณแสดงอยู่ที่ **Sketchbook location** ใน **File → Preferences** ถ้าใช้ OneDrive โฟลเดอร์อาจอยู่ใต้ OneDrive เหมือนในวิดีโอ

## ติดตั้งปลั๊กอินของ Arduino IDE

ปลั๊กอิน `arduino-spiffs-upload` ใช้อัปโหลดไฟล์ตั้งค่าของหุ่นยนต์ไปยัง ESP32 ในภายหลัง

1. ในไฟล์ ZIP ให้เข้าไปที่ `.arduinoIDE` แล้วเข้า `plugins`
2. คัดลอกทุกอย่างในนั้นไปไว้ในโฟลเดอร์ปลั๊กอินของ Arduino IDE ถ้ายังไม่มีโฟลเดอร์ให้สร้างขึ้น:

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    แทน `YourUserName` ด้วยชื่อผู้ใช้ Windows ของคุณ

    ![คัดลอก arduino-spiffs-upload-1.1.5.vsix ไปไว้ในโฟลเดอร์ .arduinoIDE\plugins](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## คอมไพล์เฟิร์มแวร์

1. เปิด Arduino IDE ถ้าโปรแกรมเสนอให้อัปเดตไลบรารีหรือบอร์ด ให้คลิก **LATER** เวอร์ชันใหม่กว่าอาจทำให้คอมไพล์ไม่ผ่าน
   ![คลิก LATER เมื่อมีข้อเสนอให้อัปเดต](yt:IOQBNl0O_tI@2:20)
2. ไปที่ **File → Open** แล้วเปิด sketch `kaiaai-esp32` จากโฟลเดอร์ sketch ของคุณ
3. คลิกตัวเลือกบอร์ด เลือก **Select other board and port** ค้นหา `doit` เลือก **DOIT ESP32 DEVKIT V1** แล้วคลิก **OK** การคอมไพล์ไม่ต้องเลือกพอร์ต
   ![เลือก DOIT ESP32 DEVKIT V1](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. คลิก **Verify** (รูปเครื่องหมายถูก) การคอมไพล์อาจใช้เวลาหลายนาที และควรจบโดยไม่มีข้อผิดพลาด พร้อมสรุปการใช้หน่วยความจำ
   ![คอมไพล์เฟิร์มแวร์ผ่านแล้ว](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "หลังจากบันทึกวิดีโอ"
    Library Manager ของ Arduino IDE 2.x อาจแทนที่ไลบรารี `MotorController` และ `PID` ที่มากับโปรเจกต์ด้วยไลบรารีชื่อเดียวกันของผู้เขียนคนอื่นโดยไม่แจ้งให้ทราบ ทำให้เกิดข้อผิดพลาดอย่าง `use of deleted function MotorController()` หรือ `ledcAttachPin was not declared` ป้องกันได้โดยเปลี่ยนชื่อไลบรารีของ kaiaai ใน `Documents\Arduino\libraries` (เช่น เป็น `MotorController_kaia`)

!!! tip "คอมไพล์ไม่ผ่าน: `#error This code runs on ESP32`"
    ยังไม่ได้เลือกบอร์ด ESP32 ให้เลือกตามขั้นตอนที่ 3 ถ้าไม่มีบอร์ด ESP32 ในรายการ ให้เพิ่ม toolchain ของ Espressif ก่อน

## ถ้าต้องการใช้ Arduino IDE 1.8.19 {: #if-you-prefer-arduino-ide-1-8-19 }

ใช้ส่วนนี้แทน IDE 2 ถ้าไม่ใช้ ให้ข้ามไปที่[ติดตั้ง WSL2 ของ Windows](#install-windows-wsl2)

1. ที่หน้า **Software** ของ arduino.cc ใต้ **Legacy IDE (1.8.X)** ให้ดาวน์โหลด **Arduino IDE 1.8.19** สำหรับ Windows (Win 7 and newer) ติดตั้งแล้วเปิดโปรแกรม
   ![Arduino IDE 1.8.19 ในส่วน Legacy IDE](yt:IOQBNl0O_tI@2:56)
2. ใน **File → Preferences** ให้วาง URL ของ Espressif เดียวกันลงในช่อง **Additional Boards Manager URLs** ใน **Tools → Board → Boards Manager** ค้นหา `esp32` เลือกเวอร์ชัน **2.0.17** ของ **esp32 by Espressif Systems** แล้วคลิก **Install**

<div class="pair" markdown="1">
![File → Preferences ใน IDE 1.8.19](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager: esp32 2.0.17](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. คัดลอกโปรเจกต์เฟิร์มแวร์ไปไว้ใน `Documents\Arduino` ตามหัวข้อ[ดาวน์โหลดโปรเจกต์เฟิร์มแวร์ของหุ่นยนต์](#download-the-robot-firmware-project) สำหรับ IDE 1.8.19 โฟลเดอร์ `tools` ที่คัดลอกไปจะเพิ่มเมนู **Tools → ESP32 Sketch Data Upload** ให้ ข้ามขั้นตอนติดตั้งปลั๊กอินได้เลย
4. ไปที่ **File → Open** แล้วเปิด `Documents\Arduino\kaiaai-esp32`
5. ไปที่ **Tools → Board → ESP32 Arduino** แล้วเลือก **ESP32 Dev Module**
   ![เลือก ESP32 Dev Module](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. คลิก **Verify** อาจใช้เวลาหลายนาที และควรจบโดยไม่มีข้อผิดพลาด
   ![กำลังคอมไพล์ใน Arduino IDE 1.8.19](yt:IOQBNl0O_tI@4:16)

## ติดตั้ง WSL2 ของ Windows {: #install-windows-wsl2 }

ROS2 ซึ่งเป็นซอฟต์แวร์ที่ควบคุมหุ่นยนต์ รันบน Linux ส่วน WSL2 (Windows Subsystem for Linux) ทำให้รัน Linux บน PC ที่ใช้ Windows ได้

1. คลิก **Start** พิมพ์ `cmd` แล้วที่ **Command Prompt** ให้เลือก **Run as administrator**
   ![รัน Command Prompt ในฐานะผู้ดูแลระบบ](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. รันคำสั่งนี้ แล้วรอจนแจ้งว่าสำเร็จ:

    ```
    wsl --install --no-distribution
    ```

    ![ติดตั้ง WSL2 แล้ว รีบูตเพื่อให้เสร็จสมบูรณ์](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. รีบูต PC

!!! update "หลังจากบันทึกวิดีโอ"
    ถ้าติดตั้ง WSL2 ไม่สำเร็จ ให้ทำตามคำแนะนำการติดตั้งและการแก้ปัญหา WSL ของ Microsoft ที่ learn.microsoft.com ทางเลือกสุดท้ายคือรัน Ubuntu ในเครื่องเสมือน (ภาคผนวก A) แต่จากประสบการณ์ของผม วิธีนี้ทำให้ ROS2 หน่วง

## ติดตั้ง Docker Desktop

Docker ติดตั้งและรันซอฟต์แวร์หุ่นยนต์ชุดใหญ่ได้ในคราวเดียว

1. ไปที่ docs.docker.com/desktop/install/windows-install/ แล้วดาวน์โหลด **Docker Desktop for Windows - x86_64** (สำหรับ PC ทั่วไปที่ใช้ Intel หรือ AMD)
   ![ดาวน์โหลดตัวติดตั้ง x86_64](yt:IOQBNl0O_tI@4:54)
2. รัน `Docker Desktop Installer.exe` ติ๊ก **Add shortcut to desktop** ไว้ แล้วคลิก **OK**
3. เมื่อขึ้น **Installation succeeded** ให้คลิก **Close and restart**
   ![คลิก Close and restart](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    Docker Desktop ใช้ฟรีสำหรับการใช้งานส่วนตัว การใช้งานเชิงพาณิชย์ในองค์กรขนาดใหญ่ต้องสมัครสมาชิกแบบเสียเงิน

## ติดตั้ง X server

X server แสดง GUI ของซอฟต์แวร์หุ่นยนต์บน Linux เช่น หน้าจอแผนที่ บนเดสก์ท็อป Windows ของคุณ วิดีโอใช้ VcXsrv

1. เข้าไปที่ [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/) แล้วคลิก **Download**
   ![ดาวน์โหลด VcXsrv จาก SourceForge](yt:IOQBNl0O_tI@5:34)
2. รันตัวติดตั้ง `vcxsrv` โดยใช้คอมโพเนนต์และโฟลเดอร์ตามค่าเริ่มต้น

## เปิด Docker Desktop และ X server

1. เปิด **Docker Desktop** จากไอคอนบนเดสก์ท็อป ไม่ต้องมีบัญชี: คลิก **Skip** ที่หน้าลงชื่อเข้าใช้และหน้าแบบสอบถาม เมื่อ Docker Engine เริ่มทำงานแล้วก็ปิดหน้าต่างได้ engine จะยังทำงานต่อ

![Docker Engine กำลังเริ่มทำงาน](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. เปิด **XLaunch** จากเดสก์ท็อป ที่หน้า **Display settings** ตั้ง **Display number** เป็น `0` (ศูนย์) คง **Multiple windows** ไว้ แล้วคลิก **Next** ใช้ค่าเริ่มต้นในหน้าที่เหลือ แล้วคลิก **Finish**
   ![ตั้ง Display number เป็น 0](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    เปิด X server ทุกครั้งหลังรีสตาร์ต PC ก่อนเปิด GUI ของหุ่นยนต์ ถ้า RViz หรือ GUI อื่นของ ROS2 แจ้ง `could not connect to display` แสดงว่า X server ไม่ได้ทำงานอยู่

## ติดตั้ง PowerShell

คุณจะพิมพ์คำสั่ง Docker ของหุ่นยนต์ใน PowerShell

1. เข้าไปที่ [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell) แล้วคลิก **Releases**
   ![เปิดหน้า releases ของ PowerShell](yt:IOQBNl0O_tI@6:22)
2. ในส่วน **Assets** ของ release ล่าสุด ให้ดาวน์โหลด `PowerShell-<version>-win-x64.exe` (ในวิดีโอคือ `PowerShell-7.5.0-win-x64.exe`)
   ![ดาวน์โหลดไฟล์ win-x64.exe](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. รันตัวติดตั้ง
4. คลิก **Start** พิมพ์ `powershell` แล้วเปิด **PowerShell 7 (x64)** ปักหมุดไว้ที่แถบงาน
   ![PowerShell 7 (x64) ไม่ใช่ Windows PowerShell รุ่นเก่า](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## ดาวน์โหลดอิมเมจซอฟต์แวร์ของหุ่นยนต์

1. ตรวจให้แน่ใจว่า Docker Desktop ทำงานอยู่
2. ใน PowerShell พิมพ์:

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![docker pull ใน PowerShell](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. อิมเมจมีขนาดใหญ่ เมื่อดาวน์โหลดเสร็จ PowerShell จะแสดง `Status: Downloaded newer image for kaiaai/kaiaai:iron`
   ![ดาวน์โหลดอิมเมจเสร็จแล้ว](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "`docker pull` ล้มเหลวพร้อมข้อความ `error during connect`"
    ข้อผิดพลาดแบบนี้:

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    หมายความว่า Docker engine ไม่ได้ทำงานอยู่ ให้เปิด Docker Desktop รอให้ engine เริ่มทำงาน แล้วลองใหม่

!!! update "หลังจากบันทึกวิดีโอ"
    มีอิมเมจ ROS2 Jazzy คือ `kaiaai/kaiaai:jazzy` ให้ใช้ด้วย หนังสือเล่มนี้ใช้อิมเมจ Iron คือ `kaiaai/kaiaai:iron`

ติดตั้งซอฟต์แวร์เสร็จแล้ว ต่อไปคุณจะอัปโหลดเฟิร์มแวร์และเริ่มใช้งานหุ่นยนต์
