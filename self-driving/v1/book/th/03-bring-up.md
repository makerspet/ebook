# 3. อัปโหลดเฟิร์มแวร์และเริ่มใช้งานหุ่นยนต์

วิดีโอ (ภาษาอังกฤษ): [Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

คุณจะอัปโหลดเฟิร์มแวร์และไฟล์ตั้งค่าของมัน ("ข้อมูล sketch") ไปยัง ESP32 เชื่อมต่อหุ่นยนต์เข้ากับ WiFi ของคุณ และเริ่มซอฟต์แวร์ ROS2 บน PC เมื่อจบบท คุณจะขับล้อด้วยคีย์บอร์ดได้และเห็นข้อมูลจาก LiDAR แบบสด

คุณต้องมีหุ่นยนต์ที่ประกอบเสร็จแล้ว (บทที่ 1) และซอฟต์แวร์บน PC จากบทที่ 2 เผื่อเวลาไว้ประมาณ 30 นาที

## อัปโหลดเฟิร์มแวร์

ขั้นตอนเหล่านี้ใช้ Arduino IDE 2.x ถ้าใช้ IDE 1.8.19 ให้ดู[ถ้าคุณใช้ Arduino IDE 1.8.19](#ide1-upload) ด้านล่าง ต่างกันแค่เมนู

1. เปิด sketch `kaiaai-esp32` ถ้า IDE เสนอให้อัปเดตไลบรารีหรือบอร์ด ให้คลิก **LATER**

   ![ปิดหน้าต่างแจ้งอัปเดต ไม่ต้องอัปเดต](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. ต่อ ESP32 เข้ากับ PC ผ่าน USB โดยให้สวิตช์เปิดปิดบนบอร์ดอยู่ที่**ปิด**

   ![เสียบสาย USB เข้ากับ ESP32](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. ในตัวเลือกบอร์ด เลือก **DOIT ESP32 DEVKIT V1** และพอร์ต COM ของคุณ (ในวิดีโอคือ `COM3`)

   ![เลือกบอร์ดและพอร์ต COM](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. คลิก **Upload** (ลูกศรชี้ขวา) การคอมไพล์ครั้งแรกใช้เวลาสักพัก
5. เมื่อหน้าต่างผลลัพธ์แสดง `Connecting....` ให้กดปุ่ม **BOOT** ค้างไว้ 3 ถึง 5 วินาที เพื่อให้ ESP32 เข้าสู่โหมดดาวน์โหลด

   <div class="pair" markdown="1">
   ![การอัปโหลดเริ่มเชื่อมต่อ…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…กด BOOT ค้างไว้ 3–5 วินาทีตอนนี้](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "หลังจากบันทึกวิดีโอ"
    บอร์ด ESP32 บางรุ่นไม่ต้องกด BOOT ถ้าอัปโหลดสำเร็จโดยไม่ต้องกดก็ไม่เป็นไร ถ้าล้มเหลวพร้อมข้อความ `Failed to connect to ESP32: No serial data received` ให้ลองใหม่และกด BOOT ทันทีที่ `Connecting...` ปรากฏ

6. ตรวจว่าอัปโหลดสำเร็จ: ผลลัพธ์จบด้วย `Hash of data verified.` และ `Hard resetting via RTS pin...`

   ![อัปโหลดเฟิร์มแวร์สำเร็จ](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. เปิด **Tools → Serial Monitor** ที่ **115200 baud** แล้วกดปุ่ม **EN** (รีเซ็ต) ของ ESP32

   ![กดปุ่มรีเซ็ต (EN) ของ ESP32](frames/press_esp32_reset.jpg)

8. ESP32 บูตขึ้นและขอข้อมูล sketch ตามที่ควรเป็น:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![ESP32 ขอข้อมูล sketch](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## อัปโหลดข้อมูล sketch

ข้อมูล sketch คือไฟล์ตั้งค่าของหุ่นยนต์ `config.yaml` รวมกับหน้าเว็บสำหรับตั้งค่า WiFi ข้อมูลนี้อยู่ในพื้นที่แฟลชแยกต่างหาก (SPIFFS) จึงต้องอัปโหลดแยก

1. **ปิด Serial Monitor** เพราะมันจับพอร์ต COM ไว้ และการอัปโหลดจะล้มเหลว
2. เปิด **Sketch → Show Sketch Folder** แล้วเข้าไปในโฟลเดอร์ `data` ข้างในมี `config.yaml` ซึ่งเฟิร์มแวร์โหลดตอนเปิดเครื่อง ไฟล์ตั้งค่าสำหรับฮาร์ดแวร์อื่น `favicon.png` และ `index.html`

   ![โฟลเดอร์ data](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. ลบไฟล์ `.yaml` ทุกไฟล์**ยกเว้น** `config_mini_bdc_30p.yaml` ซึ่งเป็นไฟล์ตั้งค่าของ BLD-120MM-PACK กับบอร์ด BDC-30P เก็บ `favicon.png` และ `index.html` ไว้
4. เปลี่ยนชื่อ `config_mini_bdc_30p.yaml` เป็น `config.yaml` ไฟล์นี้กำหนดขาของ ESP32 มอเตอร์ และรุ่นของ LiDAR

   <div class="pair" markdown="1">
   ![เก็บไว้แค่ไฟล์ตั้งค่าของ BDC-30P…](yt:tKfVU1n5TjA@1:44)
   ![…แล้วเปลี่ยนชื่อเป็น config.yaml](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. คลิกในหน้าต่างโค้ด กด **Ctrl+Shift+P** พิมพ์ `Upload` แล้วคลิก **Upload SPIFFS to Pico/ESP8266/ESP32** เมื่อขึ้น `Connecting....` ให้กด **BOOT** ค้างไว้ 3 ถึง 5 วินาที

   ![เลือก Upload SPIFFS to Pico/ESP8266/ESP32](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   ตรวจว่าอัปโหลดสำเร็จ: IDE แสดง **SPIFFS upload completed!**

   ![อัปโหลดข้อมูล sketch เสร็จแล้ว](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. ถ้าล้มเหลวทันทีพร้อมข้อความ `ERROR: No port specified, check IDE menus.` ให้รีสตาร์ต IDE แล้วลองใหม่ กรณีนี้เกิดขึ้นบ่อย

   ![ข้อผิดพลาดที่พบบ่อยในการอัปโหลด SPIFFS](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "ถ้าอัปโหลดข้อมูล sketch ยังล้มเหลว"
    - `Could not open COM3, the port doesn't exist`: ปิด Serial Monitor ตรวจสาย USB แล้วลองใหม่
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: มีชื่อไฟล์ใน `data` ยาวเกิน 30 ตัวอักษร
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: เลือกบอร์ดใน IDE ผิด

    ดูเพิ่มเติมในภาคผนวก B

7. ปิดแท็บผลลัพธ์ SPIFFS Upload เปิด Serial Monitor อีกครั้ง แล้วกด **EN** ESP32 จะโหลด `config.yaml` และเข้าสู่โหมดตั้งค่า WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![โหลดไฟล์ตั้งค่าแล้ว พร้อมสำหรับการตั้งค่า WiFi](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## ถ้าคุณใช้ Arduino IDE 1.8.19 {: #ide1-upload }

ข้ามส่วนนี้ถ้าคุณใช้ IDE 2.x ถ้าใช้ IDE 1.8.19 ให้ทำตามขั้นตอนเหล่านี้แทนสองหัวข้อข้างบน

### อัปโหลดเฟิร์มแวร์

1. เปิด sketch `kaiaai-esp32` ถ้า IDE เสนอให้อัปเดตไลบรารีหรือบอร์ด ให้ปฏิเสธ
2. ต่อ ESP32 เข้ากับ PC ผ่าน USB โดยให้สวิตช์เปิดปิดบนบอร์ดอยู่ที่**ปิด**

   ![เสียบสาย USB เข้ากับ ESP32](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. เลือก **Tools → Board → ESP32 Arduino → ESP32 Dev Module**

   ![เลือก ESP32 Dev Module](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. เลือกพอร์ต COM ของคุณใต้ **Tools → Port**
5. คลิก **Upload** (ลูกศรชี้ขวา) การคอมไพล์ครั้งแรกใช้เวลาสักพัก
6. เมื่อหน้าต่างผลลัพธ์แสดง `Connecting....` ให้กดปุ่ม **BOOT** ค้างไว้ 3 ถึง 5 วินาที

   ![กด BOOT ค้างไว้ 3–5 วินาทีตอนนี้](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "หลังจากบันทึกวิดีโอ"
    บอร์ด ESP32 บางรุ่นไม่ต้องกด BOOT ถ้าอัปโหลดสำเร็จโดยไม่ต้องกดก็ไม่เป็นไร ถ้าล้มเหลวพร้อมข้อความ `Failed to connect to ESP32: No serial data received` ให้ลองใหม่และกด BOOT ทันทีที่ `Connecting...` ปรากฏ

7. รอให้อัปโหลดเสร็จและตรวจว่าสำเร็จ: ผลลัพธ์จบด้วย `Hash of data verified.` และ `Hard resetting via RTS pin...`

   ![กำลังอัปโหลดเฟิร์มแวร์ใน IDE 1.8.19](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. เปิด **Tools → Serial Monitor** แล้วตั้งค่า baud rate เป็น **115200**
9. กดปุ่ม **EN** (รีเซ็ต) ของ ESP32

   ![กดปุ่มรีเซ็ต (EN) ของ ESP32](frames/press_esp32_reset.jpg)

10. ตรวจว่า ESP32 บูตเฟิร์มแวร์ใหม่และขอข้อมูล sketch:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![ESP32 บูตเฟิร์มแวร์ใหม่](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### อัปโหลดข้อมูล sketch

1. **ปิด Serial Monitor** ระหว่างที่เปิดอยู่ มันจะจับพอร์ต COM ไว้ และการอัปโหลดข้อมูล sketch จะล้มเหลว
2. เปิด **Sketch → Show Sketch Folder** แล้วเข้าไปในโฟลเดอร์ `data`
3. ลบไฟล์ `.yaml` ทุกไฟล์**ยกเว้น** `config_mini_bdc_30p.yaml` เก็บ `favicon.png` และ `index.html` ไว้
4. เปลี่ยนชื่อ `config_mini_bdc_30p.yaml` เป็น `config.yaml`

   ![เปลี่ยนชื่อเป็น config.yaml](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. รัน **Tools → ESP32 Sketch Data Upload**

   ![Tools → ESP32 Sketch Data Upload](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. เมื่อหน้าต่างผลลัพธ์แสดง `Connecting....` ให้กดปุ่ม **BOOT** ค้างไว้ 3 ถึง 5 วินาที

   <div class="pair" markdown="1">
   ![หน้าต่างผลลัพธ์แสดง Connecting…](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…กด BOOT ค้างไว้ 3–5 วินาทีตอนนี้](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. ตรวจว่าอัปโหลดสำเร็จ: แถบสถานะแสดง **SPIFFS Image Uploaded** และผลลัพธ์จบด้วย `Hash of data verified.` และ `Hard resetting via RTS pin...`

   ![อัปโหลดข้อมูล sketch สำเร็จ](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "ถ้าอัปโหลดข้อมูล sketch ล้มเหลว"
    - `Could not open COM3, the port doesn't exist`: ปิด Serial Monitor ตรวจสาย USB แล้วลองใหม่
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: มีชื่อไฟล์ใน `data` ยาวเกิน 30 ตัวอักษร
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: เลือกบอร์ดใน IDE ผิด

    ดูเพิ่มเติมในภาคผนวก B

8. เปิด **Tools → Serial Monitor** อีกครั้ง
9. กดปุ่ม **EN** (รีเซ็ต) ของ ESP32
10. ตรวจว่า ESP32 โหลด `config.yaml` และเข้าสู่โหมดตั้งค่า WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![ESP32 บูตและโหลด config.yaml](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## ตั้งค่า WiFi ของหุ่นยนต์

ในโหมดตั้งค่า (โหมด AP) ESP32 จะสร้างฮอตสปอตของตัวเองชื่อ `KAIA.AI` ให้เชื่อมต่อเข้าไปแล้วใช้หน้าเว็บกรอกชื่อและรหัสผ่าน WiFi ของคุณ รวมถึงที่อยู่ IP ของ PC ที่รันซอฟต์แวร์ ROS2 ให้หุ่นยนต์

1. ในโหมด AP LED แสดงสถานะสีน้ำเงินของ ESP32 จะ**ติดค้าง**

   ![LED แสดงสถานะติดค้าง: โหมด AP](yt:tKfVU1n5TjA@4:04)

   | LED แสดงสถานะ | หุ่นยนต์กำลังทำอะไร |
   |---|---|
   | ติดค้าง | โหมด AP รอการตั้งค่า WiFi |
   | กะพริบช้า วินาทีละครั้ง | กำลังเชื่อมต่อ WiFi ของคุณ |
   | กะพริบช้ามาก 20 วินาทีครั้ง | เชื่อมต่อ WiFi แล้ว กำลังเชื่อมต่อ PC ที่รัน ROS2 |
   | กะพริบเร็ว | เชื่อมต่อ PC ที่รัน ROS2 แล้ว |

2. บน PC ให้รันคำสั่งนี้ใน PowerShell หรือ `cmd.exe`:

    ```
    ipconfig
    ```

3. จด **IPv4 Address** ใต้ **Wireless LAN adapter Wi-Fi** (ในวิดีโอคือ `192.168.1.113`) ไม่ใช่ของอะแดปเตอร์ VMware หรืออะแดปเตอร์เสมือนอื่นๆ

   ![จด IPv4 Address ของอะแดปเตอร์ Wi-Fi](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. เชื่อมต่อ PC เข้ากับเครือข่ายแบบเปิด **KAIA.AI**

   ![เชื่อมต่อ KAIA.AI](yt:tKfVU1n5TjA@4:34)

5. เปิดเบราว์เซอร์ไปที่ `http://192.168.4.1` เพื่อเปิด **Kaia.ai Robot Configurator**

   ![Kaia.ai Robot Configurator](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. กรอกชื่อ WiFi ในช่อง **SSID 2.4GHz** และรหัสผ่านในช่อง **WiFi Password**
7. กรอกที่อยู่ IPv4 ของ PC จากขั้นตอนที่ 3 ในช่อง **Local PC IPv4** แล้วคลิก **Connect**

   ![กรอก WiFi และ IP ของ PC แล้วคลิก Connect](yt:tKfVU1n5TjA@5:06)

!!! warning "ใช้ได้เฉพาะ WiFi 2.4 GHz"
    ESP32 ใช้ 5 GHz ไม่ได้ ถ้าเราเตอร์ของคุณแยกชื่อเครือข่าย ให้กรอกชื่อของ 2.4 GHz (ในวิดีโอคือ `NETGEAR48` ไม่ใช่ `NETGEAR48_5G`)

8. หน้าเว็บแสดง **Connecting to WiFi...** พร้อมค่าที่บันทึกไว้ (`dest_port 8888` คือพอร์ตที่หุ่นยนต์ใช้ติดต่อ PC) หุ่นยนต์บันทึกค่าเหล่านี้ลงใน `/network.yaml` รีสตาร์ต แล้วเข้าร่วม WiFi ของคุณ:

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![หุ่นยนต์รีสตาร์ตและเข้าร่วม WiFi ของคุณแล้ว](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. ตรวจให้แน่ใจว่า PC เชื่อมต่อกลับเข้า WiFi ของคุณแล้วก่อนทำขั้นตอนต่อไป

!!! note "ถ้าที่อยู่ IP ของ PC เปลี่ยน"
    เช่น หลังรีสตาร์ตเราเตอร์ หุ่นยนต์จะเข้าร่วม WiFi ได้แต่หา PC ไม่เจอ ให้รีเซ็ตการตั้งค่า WiFi ของหุ่นยนต์ (ท้ายบทนี้) แล้วกรอกที่อยู่ใหม่

## เปิดซอฟต์แวร์หุ่นยนต์บน PC

1. ตรวจให้แน่ใจว่า Docker Desktop ทำงานอยู่

   ![Docker Desktop ต้องทำงานอยู่](yt:tKfVU1n5TjA@5:30)

2. ตรวจให้แน่ใจว่า X server ทำงานอยู่ มันแสดงหน้าต่างของซอฟต์แวร์หุ่นยนต์ (RViz) บนเดสก์ท็อป ในวิดีโอใช้ VcXsrv ซึ่งเปิดด้วย XLaunch: ตั้ง **Display number** เป็น `0` แล้วคลิก **Next** ไปเรื่อยๆ จนถึง **Finish**

   ![ใน XLaunch ตั้ง Display number เป็น 0](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. เปิด Windows PowerShell แล้วเริ่มคอนเทนเนอร์ซอฟต์แวร์หุ่นยนต์:

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![เริ่มคอนเทนเนอร์ kaiaai/kaiaai:iron](yt:tKfVU1n5TjA@5:54)

   พรอมต์จะเปลี่ยนเป็นประมาณ `root@6028bbee19de:/ros_ws#` ซึ่งคือเชลล์ Linux ภายในคอนเทนเนอร์ หุ่นยนต์สื่อสารกับ PC ผ่านพอร์ต 8888/udp จึงตั้ง `dest_port 8888`

!!! tip "ถ้า docker run ล้มเหลว"
    - `error during connect: ... dockerDesktopLinuxEngine ...`: เปิด Docker Desktop
    - `Conflict. The container name "/makerspet" is already in use`: คอนเทนเนอร์จากครั้งก่อนยังทำงานอยู่ รัน `docker container stop makerspet` แล้วลองใหม่ ครั้งต่อไปให้ออกจากเชลล์แต่ละอันด้วย `exit` แทนการปิดหน้าต่าง
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`: รีบูต PC

## เริ่มใช้งานหุ่นยนต์และทดสอบมอเตอร์

1. เปิด Serial Monitor ของ Arduino เพื่อดูข้อความจากหุ่นยนต์
2. วางหุ่นยนต์บนแท่นรอง เช่น กล่องเล็กๆ เพื่อให้ล้อหมุนได้อิสระ

   ![ล้อลอยจากพื้น](yt:tKfVU1n5TjA@6:10)

3. เปิดสวิตช์เปิดปิดไปที่**เปิด** แล้วกด **EN** หุ่นยนต์จะเข้าร่วม WiFi และพยายามติดต่อ PC (`Connecting to Micro-ROS agent 192.168.1.113 ...`) ถ้าเชื่อมต่อ WiFi ไม่สำเร็จ ให้กด **EN** อีกครั้ง
4. ในเชลล์ของคอนเทนเนอร์ ให้รัน:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![รัน launch ของหุ่นยนต์จริง](yt:tKfVU1n5TjA@6:26)

5. หุ่นยนต์เชื่อมต่อแล้ว และ Serial Monitor แสดงสถานะเป็นระยะ:

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![หุ่นยนต์รายงานสถานะใน Serial Monitor](frames/telem_robot_status.jpg)

6. ตอนนี้ LED แสดงสถานะกะพริบเร็ว

!!! tip "อ่านบรรทัดสถานะ"
    `Telem` แสดงความเร็วของ LiDAR ความเร็วล้อ แรงดันแบตเตอรี่ และความแรงสัญญาณ WiFi (RSSI) **LiDAR RPM ต้องไม่เป็นศูนย์** ถ้ายังคงเป็น `0.00` ให้ตรวจสาย LiDAR และตรวจว่า `config.yaml` ตรงกับ LiDAR ของคุณ (ค่าเริ่มต้นคือ LD14P)

!!! update "หลังจากบันทึกวิดีโอ: โปรแกรมแอนติไวรัส"
    โปรแกรมแอนติไวรัสอาจบล็อกการเชื่อมต่อระหว่างหุ่นยนต์กับ PC โปรแกรม Avast ของผมเริ่มบล็อกพอร์ตเหล่านี้ในเดือนธันวาคม ค.ศ. 2025 ถ้าหุ่นยนต์เข้าร่วม WiFi ได้แต่ไม่เคยเชื่อมต่อ PC ได้เลย ให้ลองปิดโปรแกรมแอนติไวรัส

!!! tip "เชื่อมต่อ WiFi ได้ แต่เชื่อมต่อ PC ไม่ได้?"
    ถ้า `Connecting to Micro-ROS agent ...` ขึ้นซ้ำไปเรื่อยๆ โดยไม่มี `success`:

    - ตรวจว่า `physical.launch.py` กำลังรันอยู่ในคอนเทนเนอร์
    - ตรวจว่าหุ่นยนต์และ PC อยู่ในเครือข่ายเดียวกัน และเครือข่ายนั้นไม่ได้บล็อกไม่ให้อุปกรณ์สื่อสารกันเอง ("client isolation") ซึ่งเครือข่ายในร้านกาแฟ ร้านอาหาร และมหาวิทยาลัยมักทำ
    - ตรวจว่าที่อยู่ IP ของ PC ไม่ได้เปลี่ยน
    - ตรวจให้แน่ใจว่า PC ยอมรับการเชื่อมต่อขาเข้าภายในเครือข่าย และโปรแกรมแอนติไวรัสไม่ได้บล็อก (ดูกรอบด้านบน)

    ดูเพิ่มเติมในภาคผนวก B

7. ใน Windows Terminal กด **Alt+Shift+-** เพื่อแบ่งหน้าต่างตามแนวนอน เป็นหน้าต่างย่อย (pane) PowerShell อันที่สอง
8. คลิกในหน้าต่างย่อยนั้น แล้วเปิดเชลล์อีกอันในคอนเทนเนอร์ที่กำลังทำงาน:

    ```
    docker exec -it makerspet bash
    ```

9. รันแอปการบังคับระยะไกล:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![เชลล์ที่สองในคอนเทนเนอร์รัน teleop_keyboard](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "ขั้นสูง: ประวัติคำสั่ง"
    ในเชลล์ของคอนเทนเนอร์ กดปุ่มลูกศร**ขึ้น**และ**ลง**เพื่อเลื่อนดูคำสั่งของหุ่นยนต์ที่ใช้บ่อย คำสั่งเหล่านี้ถูกใส่ไว้ในประวัติ bash ล่วงหน้าตอนสร้างอิมเมจ Docker

10. เลือกหน้าต่างย่อย teleop ไว้ แล้วขับล้อ:
    - กด **w** ซ้ำๆ เพื่อเร่งความเร็วไปข้างหน้าจนสุด ดูค่า RPM ของล้อเพิ่มขึ้นใน Serial Monitor
    - กด **x** หลายครั้งเพื่อลดความเร็วและถอยหลัง
    - กด **space** เพื่อหยุด แล้วกด **d** เพื่อหมุนตัวไปทางขวา
    - กด **space** เพื่อหยุด แล้วกด **a** เพื่อหมุนตัวไปทางซ้าย
    - กด **space** เพื่อหยุด

    ![ล้อหมุนที่ความเร็วสูงสุด](yt:tKfVU1n5TjA@7:12)

ถ้าล้อทั้งสองหมุนถูกทิศ แสดงว่ามอเตอร์ทำงานปกติ ถ้าล้อไม่หมุน หมุนผิดทิศ หรือหมุนได้แค่ความเร็วสูงสุด ให้ดูภาคผนวก B

## ตรวจ LiDAR

1. ปิดไฟและถอดสาย USB
2. ยึด LiDAR กลับเข้ากับเสารอง LiDAR ด้วย**สกรู M3 หัวกระดุมหกเหลี่ยม**

   ![ยึด LiDAR กลับเข้าที่](yt:tKfVU1n5TjA@7:48)

3. คลิกในหน้าต่างย่อย PowerShell แล้วกด **Alt+Shift+-** เพื่อแบ่งหน้าต่าง ถ้าหน้าต่างย่อยเปิดผิดที่ ให้พิมพ์ `exit` ในหน้าต่างนั้นแล้วลองใหม่
4. เปิดเชลล์ของคอนเทนเนอร์อีกอัน แล้วเริ่มการแสดงผล LiDAR:

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![เชลล์ที่สามเปิด RViz](yt:tKfVU1n5TjA@8:14)

   หน้าต่าง RViz ว่างๆ จะเปิดขึ้น

5. เปิดหุ่นยนต์ จุดสีขาวใน RViz คือสิ่งที่ LiDAR มองเห็น ส่วนลูกศรสีแดงแสดงทิศที่หุ่นยนต์หันหน้าไป

   ![ข้อมูลสแกนของ LiDAR แบบสดใน RViz](yt:tKfVU1n5TjA@8:41)

!!! warning "RViz ไม่เปิด?"
    `could not connect to display host.docker.internal:0.0` หมายความว่า X server ไม่ได้ทำงานอยู่ ให้เปิด X server (display number 0) แล้วรันคำสั่งอีกครั้ง

!!! note
    บรรทัด `message(s) lost` และ `RESULT_CRC_ERROR` ที่ขึ้นเป็นครั้งคราวถือว่าปกติเมื่อใช้ WiFi เพื่อให้เกิดน้อยที่สุด ให้หุ่นยนต์ได้รับสัญญาณ WiFi ที่แรง และไม่ใช้เครือข่ายหนักขณะที่หุ่นยนต์ทำงาน เช่น อย่าสตรีมวิดีโอบน PC หรือโทรศัพท์เครื่องอื่นที่ใช้ WiFi เดียวกัน

## ปิดระบบ

1. ปิดหุ่นยนต์
2. กด **Ctrl+C** ในแต่ละเชลล์
3. พิมพ์ `exit` ในแต่ละเชลล์ การออกจากเชลล์ของ `docker run` จะหยุดคอนเทนเนอร์ และ `--rm` จะลบคอนเทนเนอร์ทิ้ง ชื่อนั้นจึงว่างให้ใช้ในครั้งต่อไป

ต่อไป คุณจะทำแผนที่พื้นที่ของคุณและให้หุ่นยนต์ขับเคลื่อนเองโดยหลบสิ่งกีดขวาง

## รีเซ็ตการตั้งค่า WiFi ของหุ่นยนต์

เมื่อต้องการเปลี่ยนเครือข่าย WiFi หรือที่อยู่ IP ของ PC:

1. จ่ายไฟให้ ESP32 (ผ่าน USB หรือแบตเตอรี่)
2. กด **EN** แล้วภายใน 1 วินาทีให้กด **BOOT** ค้างไว้ LED จะกะพริบเร็วมาก
3. กดค้างไว้จน LED ติดค้าง
4. ปล่อย **BOOT** ESP32 จะรีบูตเข้าสู่โหมด AP ให้ตั้งค่า WiFi ใหม่ตามขั้นตอนข้างบน

<div class="pair" markdown="1">
![กด EN แล้วกด BOOT ค้างไว้](yt:tKfVU1n5TjA@9:16)
![ปล่อย BOOT: โหมดตั้งค่า WiFi](yt:tKfVU1n5TjA@9:24)
</div>

เอกสารฉบับเต็มและการแก้ปัญหา: [makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/) และภาคผนวก B
