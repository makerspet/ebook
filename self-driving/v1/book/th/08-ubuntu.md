# 8. ใช้ PC ที่ติดตั้ง Ubuntu แทน

วิดีโอ (ภาษาอังกฤษ): [Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

บทนี้ทำซ้ำบทที่ 2 และ 3 บน PC ที่ใช้ **Ubuntu 22.04** สิ่งที่ต่างออกไปคือ คุณต้องให้สิทธิ์ผู้ใช้ของคุณเข้าถึงพอร์ตอนุกรม ติดตั้งส่วนประกอบ Python สองตัวที่ตัวอัปโหลดของ ESP32 ต้องใช้ ใช้ Docker Engine แทน Docker Desktop และแชร์จอแสดงผล X11 ให้คอนเทนเนอร์แทนการรัน X server ขั้นตอนที่เหมือนกับบน Windows จะเขียนไว้สั้น ๆ และอ้างกลับไปที่บทที่ 3

เผื่อเวลาประมาณหนึ่งชั่วโมง บวกเวลาดาวน์โหลดอิมเมจ Docker คุณต้องมีหุ่นยนต์ที่ประกอบเสร็จแล้ว สาย USB สำหรับ ESP32 และเครือข่าย WiFi 2.4 GHz

![การติดตั้งซอฟต์แวร์และการเริ่มใช้งานบน Ubuntu 22.04](yt:fHPyjVdTNg4@0:21)

## ติดตั้ง Arduino IDE 1.8.19

1. บนเว็บ arduino.cc คลิก **Software** เลื่อนลงไปที่ **Legacy IDE (1.8.X)** แล้วดาวน์โหลด **Arduino IDE 1.8.19** สำหรับ **Linux 64 bits** (คลิก **Just download** เพื่อข้ามการบริจาค)

   ![ดาวน์โหลด Legacy IDE 1.8.19 สำหรับ Linux 64 บิต](yt:fHPyjVdTNg4@0:38)

2. เปิดเทอร์มินัล คลิกตาราง **Apps** พิมพ์ `terminal` คลิกขวาที่ไอคอน Terminal แล้วเลือก **Add to Favorites**
3. แตกไฟล์บีบอัด (กด **Tab** เพื่อเติมชื่อไฟล์อัตโนมัติ):

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![แตกไฟล์บีบอัดของ Arduino](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. รันสคริปต์ติดตั้ง สคริปต์จะถามรหัสผ่านเพราะติดตั้งให้ทั้งระบบ:

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![สคริปต์ติดตั้งทำงานเสร็จและแสดง "done!"](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. ใน **Apps** เพิ่ม **Arduino IDE** ลงใน Favorites แล้วเปิดโปรแกรม

## เพิ่มเครื่องมือของ ESP32

เหมือนกับบทที่ 3

1. ใน **File → Preferences** วาง URL นี้ลงในช่อง **Additional Boards Manager URLs**:

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![เพิ่ม URL บอร์ดของ Espressif](yt:fHPyjVdTNg4@1:58)

2. ใน **Tools → Board → Boards Manager** ตั้ง **Type** เป็น **Contributed** ค้นหา **esp32 by Espressif Systems** เลือกเวอร์ชัน **2.0.17** แล้วคลิก **Install**

   ![ติดตั้ง esp32 เวอร์ชัน 2.0.17](yt:fHPyjVdTNg4@2:12)

3. เลือก **Tools → Board → ESP32 Arduino → ESP32 Dev Module**

   ![เลือก ESP32 Dev Module](yt:fHPyjVdTNg4@2:25)

!!! update "หลังจากบันทึกวิดีโอ"
    ใช้แพ็กเกจบอร์ด ESP32 เวอร์ชัน **2.0.17** ต่อไป ในเวอร์ชัน 2.0.15 HardwareSerial มีข้อบกพร่อง เฟิร์มแวร์คอมไพล์ผ่านแต่ LiDAR ไม่ส่งข้อมูลออกมา ส่วนเวอร์ชัน 3.x ตัด `ledcAttachPin`/`ledcSetup` ซึ่งเฟิร์มแวร์ต้องใช้ออกไปแล้ว

## ให้สิทธิ์เข้าถึงพอร์ตอนุกรมและติดตั้ง pyserial

บน Ubuntu มีเพียงสมาชิกของกลุ่ม `dialout` เท่านั้นที่เปิดพอร์ตอนุกรมได้ และตัวอัปโหลดของ ESP32 (`esptool.py`) ต้องแก้ปัญหาเกี่ยวกับ Python สองจุด

1. เพิ่มผู้ใช้ของคุณเข้ากลุ่ม `dialout` (ในวิดีโอ `YOUR_USERNAME` คือ `ilia`):

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. **รีบูต PC** เพื่อให้การเป็นสมาชิกกลุ่มมีผล

3. ติดตั้ง pip และไลบรารีพอร์ตอนุกรมของ Python:

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![ติดตั้ง pyserial แล้ว](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   ไม่ต้องสนใจคำเตือนว่า `pyserial-miniterm` และ `pyserial-ports` ไม่อยู่ใน PATH เพราะ Arduino IDE ไม่ได้ใช้

!!! tip "อัปโหลดไม่สำเร็จและขึ้น \"No module named 'serial'\""
    ถ้าไม่มี pyserial การอัปโหลดจะจบด้วย `ModuleNotFoundError: No module named 'serial'` และ `Error compiling for board ESP32 Dev Module.` ให้รันสองคำสั่งข้างบนแล้วอัปโหลดอีกครั้ง

## ดาวน์โหลดเฟิร์มแวร์และคัดลอกลงใน sketchbook

1. ที่ [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) คลิก **Releases** ขยาย **Assets** ใต้รีลีสล่าสุด แล้วดาวน์โหลด **Source code (tar.gz)**

   ![ดาวน์โหลดเฟิร์มแวร์รีลีสล่าสุด](yt:fHPyjVdTNg4@3:21)

2. แตกไฟล์แล้วคัดลอกเนื้อหาข้างในลงใน sketchbook ของคุณ คือ `~/Arduino` ในวิดีโอใช้รีลีส 0.8.4 ให้ใช้หมายเลขเวอร์ชันตามไฟล์ของคุณ:

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   `ls` ควรแสดง `kaiaai-esp32` (ตัว sketch) `libraries` `LICENSE` `README.md` และ `tools` โดย `tools` มีปลั๊กอิน **ESP32FS** สำหรับ **ESP32 Sketch Data Upload** อยู่แล้ว จึงไม่ต้องติดตั้งปลั๊กอิน SPIFFS แยกต่างหากเหมือนบน Windows

3. เครื่องมืออัปโหลดของ ESP32 เรียกใช้ `python` แต่ Ubuntu 22.04 มีแค่ `python3` ให้สร้างลิงก์:

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![คัดลอกเฟิร์มแวร์และสร้างลิงก์ python แล้ว](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    ถ้าขึ้น `ln: failed to create symbolic link '/usr/bin/python': File exists` แปลว่ามีลิงก์อยู่แล้ว (เช่น จากแพ็กเกจ `python-is-python3`) ให้ข้ามขั้นตอนนี้

## อัปโหลดเฟิร์มแวร์

1. ปิดแล้วเปิด Arduino IDE ใหม่ เพื่อให้โหลดไลบรารีใหม่และ ESP32FS
2. เปิด `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino` (**File → Open**)
3. **ก่อน**เสียบสายหุ่นยนต์ ให้จดพอร์ตที่อยู่ใน **Tools → Port** ไว้ บน PC ของผมมีแค่ `/dev/ttyS0` ซึ่งเป็นพอร์ตอนุกรมในตัวเครื่อง

   ![ก่อนเสียบสาย มีแค่ /dev/ttyS0](yt:fHPyjVdTNg4@4:23)

4. เสียบสาย ESP32 โดยให้สวิตช์เปิดปิดของหุ่นยนต์อยู่ที่ **OFF**
5. ใน **Tools → Port** เลือกพอร์ตที่เพิ่มขึ้นมาใหม่ ซึ่งปกติคือ `/dev/ttyUSB0`

   ![เลือก /dev/ttyUSB0](yt:fHPyjVdTNg4@4:39)

    !!! tip
        หรือรัน `ls /dev/ttyUSB*` ก่อนและหลังเสียบสาย รายการที่เพิ่มขึ้นมาคือหุ่นยนต์ของคุณ

6. คลิก **Upload** เมื่อหน้าต่างผลลัพธ์แสดง `Connecting....` ให้กดปุ่ม **BOOT** ค้างไว้ 3–5 วินาที

   ![กด BOOT ค้างไว้ 3–5 วินาทีระหว่างที่ IDE กำลังเชื่อมต่อ](yt:fHPyjVdTNg4@4:50)

## อัปโหลดข้อมูลการตั้งค่า

โฟลเดอร์ `data` ของ sketch มีไฟล์ YAML ที่ระบุขา ESP32 ของบอร์ดและคุณสมบัติของหุ่นยนต์ (ฐานและเส้นผ่านศูนย์กลางล้อ ระยะห่างระหว่างล้อ ชนิดมอเตอร์ จำนวนพัลส์ของเอนโค้ดเดอร์ และอื่น ๆ)

1. กด **Ctrl+K** (**Sketch → Show Sketch Folder**) แล้วเปิดโฟลเดอร์ `data`
2. เก็บไฟล์ YAML ของบอร์ดและหุ่นยนต์ของคุณไว้ แล้วลบไฟล์ `config*.yaml` อื่น ๆ สำหรับ BLD-120MM-PACK (ตัวถัง Mini บอร์ด BDC-30P) ให้เก็บ `config_mini_bdc_30p.yaml`

   ![เก็บ config_mini_bdc_30p.yaml ไว้](yt:fHPyjVdTNg4@5:12)

3. เปลี่ยนชื่อไฟล์เป็น `config.yaml`

   ![เปลี่ยนชื่อเป็น config.yaml](yt:fHPyjVdTNg4@5:22)

4. ถอดสาย ESP32 แล้วเสียบกลับเข้าไปใหม่
5. เลือก **Tools → ESP32 Sketch Data Upload** แล้วกด **BOOT** ค้างไว้ 3–5 วินาทีระหว่างที่กำลังเชื่อมต่อ

   ![Tools → ESP32 Sketch Data Upload](yt:fHPyjVdTNg4@5:41)

6. เมื่ออัปโหลดเสร็จ ให้ถอดสาย ESP32 แล้วเสียบใหม่

!!! update "อัปโหลด SPIFFS บน Ubuntu ไม่สำเร็จ"
    บางครั้งปลั๊กอิน SPIFFS บน Ubuntu สร้างอิมเมจได้ (`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`) แล้วพิมพ์ `SPIFFS Upload failed!` ออกมาโดยไม่ได้ลองอัปโหลดเลย ถ้าเป็นแบบนี้ ให้อัปโหลดข้อมูลจาก PC ที่ใช้ Windows หนึ่งครั้ง (บทที่ 3) แล้วกลับมาใช้ Ubuntu ต่อ

## ตั้งค่า WiFi ของหุ่นยนต์

1. เปิด **Tools → Serial Monitor** ที่ **115200** baud คุณควรเห็นเวอร์ชันของเฟิร์มแวร์ `SPIFFS mounted successfully` `/config.yaml found; loaded OK` และ `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`
2. คัดลอกหมายเลข IP ของ PC (สังเกตว่าเป็นตัว `I` พิมพ์ใหญ่):

    ```bash
    hostname -I
    ```

   ![พร้อมตั้งค่า WiFi (ด้านบน) หมายเลข IP ของ PC (ด้านล่าง)](yt:fHPyjVdTNg4@6:21)

    !!! note
        ถ้าคำสั่งแสดงหลายหมายเลข (หมายเลขหนึ่งอาจเป็นของ Docker) ให้ใช้หมายเลขในเครือข่ายที่บ้าน เช่น `192.168.1.x`

3. เชื่อมต่อ PC เข้ากับเครือข่าย WiFi **KAIA.AI**
4. เปิดเบราว์เซอร์ไปที่ `http://192.168.4.1` ใส่ชื่อเครือข่าย 2.4 GHz ในช่อง **SSID 2.4GHz** และรหัสผ่านในช่อง **WiFi Password** วาง IP ของ PC ลงในช่อง **Local PC IPv4** แล้วคลิก **Connect**

   ![หน้า Kaia.ai Robot Configurator](yt:fHPyjVdTNg4@6:51)

5. เชื่อมต่อ PC กลับเข้า WiFi ในบ้านของคุณ
6. ใน Serial Monitor หุ่นยนต์จะพิมพ์ `Connecting to WiFi ...` ถ้าค้างอยู่อย่างนั้น ให้กด **EN** (รีเซ็ต) เมื่อเชื่อมต่อได้แล้ว หุ่นยนต์จะโหลด `/network.yaml` พิมพ์รุ่นของบอร์ดและ LiDAR แล้วพิมพ์ `Connecting to Micro-ROS agent 192.168.1.139 ...` พร้อม IP ของ PC ซ้ำไปเรื่อย ๆ ซึ่งเป็นเรื่องปกติ เพราะ ROS2 ยังไม่ได้รัน

   ![หุ่นยนต์เข้าร่วมเครือข่าย WiFi ของคุณ](yt:fHPyjVdTNg4@7:28)

## ติดตั้ง Docker Engine

1. เปิดหน้า [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/) ของ Docker
2. ใต้หัวข้อ **Install using the apt repository** คัดลอกขั้นตอนที่ 1 (*Set up Docker's apt repository*) แล้วรันในเทอร์มินัล ให้คัดลอกจากหน้าเว็บของ Docker เพราะทาง Docker มีการอัปเดตอยู่เรื่อย ๆ

   ![คัดลอกขั้นตอนที่ 1 จากหน้าเว็บของ Docker](yt:fHPyjVdTNg4@7:51)

3. รันขั้นตอนที่ 2 (*Install the Docker packages*) ตอนที่บันทึกวิดีโอ คำสั่งคือ:

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![ติดตั้งแพ็กเกจของ Docker](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. ทดสอบ คุณควรเห็น **Hello from Docker!**:

    ```bash
    sudo docker run hello-world
    ```

   ![ติดตั้ง Docker แล้ว](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    คำสั่ง `docker` ทุกคำสั่งในบทนี้ขึ้นต้นด้วย `sudo` ถ้าไม่อยากพิมพ์ ดู [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/) ของ Docker

## ดาวน์โหลดอิมเมจซอฟต์แวร์ของหุ่นยนต์

1. เปิด [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) ค้างไว้ที่หัวข้อ **Launch ROS2/Kaia.ai (Docker only)** บรรทัด `# Ubuntu` ในหัวข้อนั้นคือคำสั่งด้านล่าง
2. ดึงอิมเมจ (ขนาดหลายกิกะไบต์):

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![ดึงอิมเมจ kaiaai/kaiaai:iron](yt:fHPyjVdTNg4@8:54)

## ติดตั้ง Terminator

**Terminator** แบ่งหน้าต่างเดียวออกเป็นเชลล์สามหรือสี่ช่องตามที่คุณต้องใช้

1. ติดตั้ง:

    ```bash
    sudo apt install terminator
    ```

   ![ติดตั้ง Terminator](yt:fHPyjVdTNg4@9:13)

2. เพิ่ม **Terminator** ลงใน Favorites แล้วเปิดโปรแกรม
3. กด **Ctrl+Shift+O** (หรือคลิกขวาแล้วเลือก **Split Horizontally**) เพื่อแบ่งเป็นหน้าต่างย่อยสองช่อง

   ![Ctrl+Shift+O แบ่งหน้าต่าง](yt:fHPyjVdTNg4@9:37)

## เปิดซอฟต์แวร์ของหุ่นยนต์

1. ในหน้าต่างย่อย**ด้านบน** ให้เริ่มคอนเทนเนอร์ (คำสั่ง `docker run` ของบทที่ 3 ในแบบ Ubuntu):

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   เทียบกับบน Windows:

   - `-v ~/maps:/root/maps` เก็บแผนที่ไว้ใน `~/maps` แทน `c:\maps`
   - `-p 8888:8888/udp` คือพอร์ตของ micro-ROS agent ของหุ่นยนต์ ส่วน `-p 4430:4430/tcp` คือพอร์ตเพิ่มเติมตัวเดียวกับบน Windows
   - `-e DISPLAY` `-e QT_X11_NO_MITSHM=1` และโวลุม `/tmp/.X11-unix` กับ `${XAUTHORITY}` ช่วยให้ RViz วาดบนเดสก์ท็อปของคุณได้ จึงไม่ต้องใช้ X server

2. ในหน้าต่างย่อย**ด้านล่าง** ให้เปิดเชลล์ที่สองในคอนเทนเนอร์:

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![หน้าต่างย่อยทั้งสองอยู่ที่พรอมต์ของคอนเทนเนอร์ root@...:/ros_ws#](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## เริ่มใช้งานหุ่นยนต์

จากตรงนี้ไป ทุกอย่างทำงานเหมือนในบทที่ 3

1. ในหน้าต่างย่อยด้านบน เริ่มการเริ่มใช้งาน (bring-up):

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![micro-ROS agent เริ่มทำงานที่พอร์ต 8888](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. ถอดสาย USB ติดตั้ง LiDAR กลับถ้าถอดออกไว้ แล้วเปิดหุ่นยนต์ (**ON**)

3. หุ่นยนต์จะเชื่อมต่อ หน้าต่างย่อยด้านบนจะพิมพ์ข้อมูล telemetry และ LiDAR จะเริ่มหมุน

   ![LiDAR หมุนเมื่อหุ่นยนต์เชื่อมต่อแล้ว](yt:fHPyjVdTNg4@10:41)

    !!! note
        บรรทัด `1 message(s) lost` และ `RESULT_CRC_ERROR` ที่โผล่มาเป็นครั้งคราวคือแพ็กเก็ต WiFi ที่หายไป ไม่เป็นอันตราย ถ้าขึ้นต่อเนื่องไม่หยุดหรือ RViz ค้าง ดู "ข้อผิดพลาด CRC บ่อยครั้ง" ในภาคผนวก B

4. ในหน้าต่างย่อยด้านล่าง เริ่มการบังคับระยะไกลด้วยคีย์บอร์ด:

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   **w** เดินหน้า **x** ถอยหลัง **a** และ **d** เลี้ยวซ้ายและขวา **space** หยุด

   ![teleop ในหน้าต่างย่อยด้านล่าง](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## แสดงภาพหุ่นยนต์

1. คลิกขวาที่หน้าต่างย่อยด้านบน เลือก **Split Horizontally** แล้วเปิดเชลล์ของคอนเทนเนอร์อีกอัน:

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. เปิดการแสดงภาพ:

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![หน้าต่างย่อยสามช่อง: bring-up, monitor และ teleop](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. RViz แสดงข้อมูลสแกนของ LiDAR และลูกศรสีแดงบอกทิศทางของหุ่นยนต์ ขับหุ่นยนต์จากหน้าต่างย่อย teleop แล้วดูข้อมูลสแกนขยับตาม

   ![RViz ระหว่างขับด้วย d, a และ space](yt:fHPyjVdTNg4@11:44)

## ปิดระบบ

1. ปิด RViz
2. กด **Ctrl+C** ในทุกหน้าต่างย่อย
3. พิมพ์ `exit` ในหน้าต่างย่อยด้านบน `--rm` จะลบคอนเทนเนอร์และปิดเชลล์อื่น ๆ ไปด้วย แล้วปิด Terminator

   ![กด Ctrl+C ในทุกหน้าต่างย่อย แล้วพิมพ์ exit ในหน้าต่างย่อยด้านบน](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

ครั้งต่อไป แค่เริ่มคอนเทนเนอร์ รัน `physical.launch.py` แล้วเปิดหุ่นยนต์ ในบทถัด ๆ ไป ให้ใช้คำสั่ง `sudo docker run` ของบทนี้ทุกที่ที่แสดงคำสั่งของ Windows

!!! tip "การทำแผนที่บน Ubuntu"
    แผนที่ที่บันทึกไว้ใน `/root/maps` ในคอนเทนเนอร์จะไปอยู่ที่ `~/maps` บน PC ของคุณ สำหรับการจำลอง ให้ตัด `-p 4430:4430/tcp` ออก:

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## ทางเลือกอื่น

**ROS2 โดยไม่ใช้ Docker** บน Ubuntu 22.04 ติดตั้ง ROS2 Iron และแพ็กเกจ Kaia.ai ด้วยสคริปต์สองตัวจาก [github.com/kaiaai/install](https://github.com/kaiaai/install) ให้รันในฐานะผู้ใช้ปกติ สคริปต์จะถามรหัสผ่านเมื่อต้องใช้ `sudo`:

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

ทุกที่ที่บทนี้รัน `sudo docker exec -it makerspet bash` ให้เปิดเทอร์มินัลธรรมดาแทน

**ROS2 Jazzy** อิมเมจ Jazzy คือ `kaiaai/kaiaai:jazzy` บน Linux เริ่มได้ด้วย `start_jazzy.sh`:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

ถ้าไม่ใช้ Docker บน Ubuntu 24.04:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "อิมเมจ Jazzy: เพิ่ม --ipc=host ทุกครั้งที่ใช้ --net=host"
    อิมเมจ Jazzy ส่งข้อความของ ROS2 ผ่านหน่วยความจำที่ใช้ร่วมกัน (shared memory) และ `start_jazzy.sh` ใช้ `--net=host` ถ้าคุณเขียนคำสั่ง `docker run` เองโดยใช้ `--net=host` ให้เพิ่ม `--ipc=host` ด้วย ถ้าไม่เพิ่ม โหนดของ ROS2 ที่อยู่นอกคอนเทนเนอร์ (บน PC ของคุณหรือในคอนเทนเนอร์ `--net=host` อื่น) จะเห็น topic ของคอนเทนเนอร์แต่ไม่ได้รับข้อความใด ๆ ส่วนโหนดที่อยู่ในคอนเทนเนอร์และตัวหุ่นยนต์ทำงานได้ทั้งสองแบบ

**Raspberry Pi และบอร์ด ARM64 อื่น ๆ** อิมเมจ Docker รองรับเฉพาะ x86-64 ให้ติดตั้ง Ubuntu 22.04 บน Pi แล้วรันสคริปต์ Iron สองตัวข้างบน (หรือทำตามคำแนะนำการติดตั้ง ROS2 Iron แบบ .deb บน Ubuntu อย่างเป็นทางการ) สำหรับ Jazzy ให้ใช้ Ubuntu 24.04 และสคริปต์ Jazzy สองตัว

**Ubuntu ในเครื่องเสมือนบน Windows** ถ้าใช้ WSL2 ไม่ได้ คุณทำตามบทนี้ในเครื่องเสมือน (VM) ที่ติดตั้ง Ubuntu 22.04 ได้ แต่ผมไม่แนะนำ จากประสบการณ์ของผม VM ทำให้ ROS2 หน่วง คุณยังอัปโหลดเฟิร์มแวร์จาก Windows (บทที่ 3) แล้วรันเฉพาะ ROS2 ใน VM ก็ได้
