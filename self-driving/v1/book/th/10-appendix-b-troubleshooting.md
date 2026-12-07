# ภาคผนวก B. การแก้ปัญหาและคำถามที่พบบ่อย

ปัญหาที่พบบ่อยที่สุด เรียงตามอาการ ฉบับล่าสุดอยู่ที่ [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)

หาเบาะแสได้จากสองที่:

- **ESP32** ต่อ ESP32 ผ่าน USB เปิด Serial Monitor ของ Arduino ที่ 115200 baud แล้วกดปุ่ม EN (รีเซ็ต) เฟิร์มแวร์จะพิมพ์การตั้งค่า ความคืบหน้าของการเชื่อมต่อ และข้อมูล telemetry (ดู B.9)
- **ROS2** อ่านผลลัพธ์ในเชลล์ที่คุณใช้เปิด ROS2

## B.1 ขอความช่วยเหลือได้ที่ไหน

ถ้าภาคผนวกนี้ไม่ครอบคลุมปัญหาของคุณ ให้ถาม:

- ในฟอรัมช่วยเหลือ: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- ใน[เซิร์ฟเวอร์ Discord ของ Maker's Pet](https://discord.gg/3y2JKz5T25)

แนบผลลัพธ์จาก Serial Monitor ผลลัพธ์ทั้งหมดของ ROS2 คำสั่ง `docker run` ที่ใช้จริง ระบบที่ใช้ (Windows กับ WSL, Ubuntu หรือเครื่องเสมือน) และรูปถ่ายการเดินสายไฟ ถ้าเป็นปัญหาการนำทาง ให้แนบวิดีโอบันทึกหน้าจอ RViz และเทอร์มินัล พร้อมวิดีโอหุ่นยนต์ที่ถ่ายด้วยโทรศัพท์

## B.2 ไฟเลี้ยงและแบตเตอรี่

### ต่อแบตเตอรี่แล้ว แต่ไม่มีไฟ

- ตรวจสวิตช์ ON/OFF บนบอร์ด
- ตรวจว่าสายแบตเตอรี่อยู่ในเทอร์มินัลขันสกรูที่ถูกต้องและสัมผัสแน่นดี วัดแรงดันที่เทอร์มินัลไฟเลี้ยงของบอร์ด
- ตรวจขั้วไฟ **ถ้าต่อกลับขั้ว บอร์ดจะไหม้**
- ขยับถ่านในรางถ่าน วัดถ่านทีละก้อน และวัดแรงดันที่ขั้วของรางถ่าน
- ตรวจว่า LED ไฟเลี้ยงของ ESP32 ติดเมื่อเปิดสวิตช์ (ON)

### ใช้แบตเตอรี่ Li-Ion 18650 แทนถ่าน AA 6 ก้อนได้ไหม

บอร์ด BDC-30P ออกแบบมาสำหรับถ่านอัลคาไลน์ และ**ไม่มีวงจรป้องกันบนบอร์ด**สำหรับเซลล์แบตเตอรี่แบบชาร์จได้ ถ้ายังต้องการใช้ ฐานขนาด 120 mm ใส่รางถ่าน 18650 แบบ 2 ก้อนได้:

- ใช้เซลล์แบบ**มีวงจรป้องกัน** (ลัดวงจร กระแสเกิน ชาร์จเกิน คายประจุเกิน และอื่น ๆ) ต่ออนุกรมกัน
- ถอดเซลล์ออกมาชาร์จด้วยเครื่องชาร์จของคุณเอง
- หุ่นยนต์กินกระแสต่อเนื่องได้ถึงประมาณ 3 A และสูงสุดประมาณ 5 A แต่การใช้งานทั่วไปกินกระแสน้อยกว่านั้นมาก (ดู[การใช้พลังงาน](#power-consumption))

ติดตั้งเสาด้านหลังในรูสำรองด้านนอกของฐาน ใส่แผ่นกั้นท้ายรางถ่านไว้หลังแบตเตอรี่ด้วยสกรูหัวเตเปอร์ M3 สองตัว และใช้วงแหวนรอง LiDAR แบบกว้างที่ตรงกับตำแหน่งเสาด้านหลัง

!!! warning
    การใช้แบตเตอรี่แบบชาร์จได้ถือเป็นความเสี่ยงของคุณเอง

!!! tip
    ถ้ารางถ่าน 18650 ชนเสารอง LiDAR ให้ตรวจการประกอบเทียบกับรูปดัดแปลงสำหรับ 18650 ในบทที่ 1 เสาด้านหลังต้องอยู่ในรูสำรองด้านนอกของฐาน

### แรงดันแบตเตอรี่เท่าไรจึงขับมอเตอร์ได้ (Vbat, Vmot, JP2)

บอร์ด**เพิ่ม**แรงดันแบตเตอรี่ (Vbat) ขึ้นเป็นแรงดันมอเตอร์ (Vmot) โดยต้องมีส่วนต่างประมาณ 2 V:

- สำหรับ Vmot 12 V (JP2 ปิด ซึ่งเป็นค่าเริ่มต้น) Vbat ต้องอยู่ที่ประมาณ 6–10 V แบตเตอรี่ LiPo 3S (11.1 V) จะทำงานได้ไม่เสถียร ให้ใช้แพ็ก 2S (ประมาณ 7.4 V)
- สำหรับ Vmot 24 V (JP2 เปิด) Vbat อยู่ได้ที่ประมาณ 6–21 V

JP2 เลือกแรงดันขาออก Vmot ไม่ได้ส่งแรงดันแบตเตอรี่ดิบไปให้มอเตอร์

### การใช้พลังงาน {: #power-consumption }

วัดด้วยแบตเตอรี่ 9 V โดย ESP32 เชื่อมต่อกับ PC ที่รัน ROS2 ผ่าน WiFi (ถอดสาย USB) LiDAR LDROBOT LD14P กำลังหมุน และใช้มอเตอร์ N20 12 V สองตัว เฟิร์มแวร์ 0.8.0-iron:

| สภาวะ | กระแสจากแบตเตอรี่ |
|---|---|
| ปิดมอเตอร์ทั้งสองตัว | ประมาณ 240 mA |
| มอเตอร์ทั้งสองตัวเต็มกำลัง หมุนอิสระ | ประมาณ 430–450 mA |

## B.3 มอเตอร์และเอนโค้ดเดอร์

### มอเตอร์ไม่หมุน หรือทำงานผิดปกติ

เริ่มจากกลไกและการเดินสาย:

- ตรวจว่าเขี้ยวของเสารองบอร์ดไม่แตะมอเตอร์ (ดูรูป) มอเตอร์ที่ถูกขัดไว้อาจไหม้ได้
- ตรวจว่าสวิตช์อยู่ที่ ON และต่อแบตเตอรี่แล้ว และถ่านยังใหม่
- **ตรวจการต่อมอเตอร์ซ้ำอีกครั้ง** ซึ่งเป็นปัญหาที่พบบ่อยที่สุด:
    - ตัวเรือนคอนเนกเตอร์ของมอเตอร์อาจเลื่อนขึ้นจนหลุดจากขา กดกลับลงไปให้สุด
    - ตรวจว่าสายมอเตอร์ต่อเข้าเทอร์มินัลขันสกรูที่ถูกต้อง
    - สายในเทอร์มินัลขันสกรูอาจขาดหรือไม่สัมผัส ทำตามบทที่ 1 เพื่อให้การต่อแน่นหนา
- ดู LED สีเขียวบนมอเตอร์แต่ละตัว ถ้าดับแปลว่าเอนโค้ดเดอร์ไม่มีไฟเลี้ยง ให้ตรวจแบตเตอรี่ สวิตช์ และการต่อสายที่ปลายทั้งสองด้าน
- อย่าให้เศษผงเข้าไปในชุดเฟือง เพราะอาจทำให้เฟืองติดและมอเตอร์ไหม้
- อย่าขันสกรูยึดมอเตอร์แน่นเกินไป พลาสติกที่โก่ง (รวมถึงแผ่นฐาน) อาจไปเกี่ยวเฟืองหรือจานเอนโค้ดเดอร์จนมอเตอร์ไหม้
- หมุนแม่เหล็กเบา ๆ เพื่อหมุนแกนกลางของมอเตอร์ แกนควรหมุนได้อิสระ ถ้าไม่หมุน มอเตอร์หรือชุดเฟืองอาจติดขัด
- เซนเซอร์เอนโค้ดเดอร์ที่งออาจแตะล้อเอนโค้ดเดอร์ ดัดกลับให้ตรงแล้วตรวจว่าแม่เหล็กหมุนได้อิสระ

![เขี้ยวของเสารองบอร์ดต้องไม่แตะมอเตอร์อย่างในรูปนี้](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

จากนั้นทดสอบ: เริ่ม teleop ใน ROS2 แล้วกด **W** เพื่อให้มอเตอร์หมุนไปข้างหน้า

### มอเตอร์ไม่ขยับเลย

- ตรวจว่าไม่มีสายไฟขวางแม่เหล็กของเอนโค้ดเดอร์
- ตรวจว่าไม่มีมอเตอร์ตัวใดติดขัดทางกลไก
- ตรวจว่าสาย M1 และ M2 ต่อเข้ากับบอร์ดแน่นดี
- ตรวจว่าถ่านยังใหม่

### มอเตอร์ตัวหนึ่งทำงาน อีกตัวไม่ทำงาน

สลับมอเตอร์สองตัว (ดูบทที่ 1) ถ้าปัญหาย้ายตามมอเตอร์ไป แปลว่ามอเตอร์หรือสายของมันเสีย ถ้าปัญหายังอยู่ฝั่งเดิม ให้ตรวจการต่อบอร์ดฝั่งนั้น

### มอเตอร์หมุนเต็มความเร็วไปทิศเดียว ไม่ว่าจะสั่งอะไร

สั่งเดินหน้า ถอยหลัง หรือหยุด ผลก็เหมือนกันหมด

- สลับสายเอนโค้ดเดอร์ ENCA และ ENCB ของมอเตอร์ตัวนั้น
- ตรวจว่าสายเอนโค้ดเดอร์ทั้งสองเส้นต่อแน่นหนา

### มอเตอร์หมุนเต็มความเร็วอย่างเดียว แต่เปลี่ยนทิศได้

สายเอนโค้ดเดอร์เส้นหนึ่งน่าจะต่อไม่ดี ไม่ที่บอร์ดก็ที่มอเตอร์

### มอเตอร์ทั้งสองตัวหมุนที่ความเร็วคงที่ค่าเดียว และกดปุ่มซ้ำแล้วก็ไม่เปลี่ยน

ปกติเกิดจากการเดินสายมอเตอร์ ลองสลับ M+ กับ M− และ/หรือ ENCA กับ ENCB ([ฟอรัม #63](https://github.com/makerspet/support/discussions/63))

### มอเตอร์หมุนกลับทิศ แต่นอกนั้นตอบสนองถูกต้อง

สลับสาย ENCA และ ENCB ของมอเตอร์ตัวนั้น แล้วสลับสาย M1 และ M2 ของมันด้วย

### มอเตอร์หมุนไม่สม่ำเสมอ

- ตรวจหาจุดต่อสายที่หลวม
- ถ้าใช้มอเตอร์จากผู้ผลิตอื่น (ไม่ใช่ของ Maker's Pet) อาจต้องปรับค่าสัมประสิทธิ์ PID ของมอเตอร์ใน `config.yaml`

### มอเตอร์เปลี่ยนความเร็วกะทันหัน

ตรวจรอยบัดกรีบนบอร์ดเอนโค้ดเดอร์ของมอเตอร์ และบัดกรีชิ้นส่วนที่หลวมใหม่

![เซนเซอร์ Hall ที่บัดกรีไม่ดีบนบอร์ดเอนโค้ดเดอร์ของ N20](yt:jNF1pKFe9b8@0:02)

### มอเตอร์หมุนเต็มความเร็วตอนเปิดเครื่อง ก่อนที่ WiFi จะเชื่อมต่อ

ขา GPIO ของ ESP32 บางขาที่ใช้ขับมอเตอร์จะลอยหรือเป็น HIGH ระหว่างบูตหรือรีเซ็ต ทำให้มอเตอร์หมุนเต็มความเร็วจนกว่าเฟิร์มแวร์จะเข้าควบคุม ไม่ใช่ความผิดพลาดของการเดินสาย ให้สั่งขาเหล่านั้นเป็น LOW ด้วย `digitalWrite(pin, LOW);` ที่จุดเริ่มต้นของ `setup()`

### มอเตอร์ไม่หมุน ไม่เปลี่ยนความเร็ว หรือไม่หยุด (ไดรเวอร์มอเตอร์ภายนอก)

เมื่อใช้บอร์ดไดรเวอร์มอเตอร์แยก เฟิร์มแวร์จะส่ง PWM ไปที่อินพุต IN1/IN2 ของไดรเวอร์ TB6612FNG, DRV8871, DRV8833, DRV8835 และ L298N ใช้ได้ทั้งหมด โดยต้องทำสองอย่าง:

1. **ดึงขา enable ของไดรเวอร์ไว้ที่ HIGH** ไม่อย่างนั้นมอเตอร์จะไม่ขยับ บน TB6612FNG ให้ต่อ PWMA, PWMB และ STBY ไว้ที่ HIGH บน L298N คือ ENA และ ENB (ด้วยจัมเปอร์บนบอร์ดหรือต่อเข้า 5 V) จะต่อสายให้เป็น HIGH หรือเพิ่ม `digitalWrite(PWMA, HIGH);` (และขาอื่น ๆ ทำนองเดียวกัน) ไว้ที่ต้น `setup()` ก็ได้
2. **ตั้งชนิดไดรเวอร์ใน `config.yaml`** (`IN1_IN2` สำหรับไดรเวอร์เหล่านี้) และกำหนด GPIO ของมอเตอร์แต่ละตัว ถ้าล้อหมุนผิดทางหรือไม่หยุด ให้สลับ `in1`/`in2` ของมอเตอร์ตัวนั้น หรือสลับ `a`/`b` ของเอนโค้ดเดอร์

ดู[ตัวอย่างการต่อ TB6612FNG](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/) วงจรด้านล่าง ([ฟอรัม #24](https://github.com/makerspet/support/discussions/24)) และ[คู่มืออ้างอิงไฟล์การตั้งค่า](https://blog.kaia.ai/kaiaai-configuration-file) เลือก GPIO ใดก็ได้ที่อยู่ในข้อจำกัดของ ESP32 ([ESP32](https://makerspet.com/blog/esp32-gpio-limitations/), [ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/)) L298N ที่ต่อแบบนี้ใช้ได้กับเฟิร์มแวร์และ `config.yaml` ที่ไม่ได้แก้ไข ([ฟอรัม #77](https://github.com/makerspet/support/discussions/77))

![การต่อ TB6612FNG เข้ากับ ESP32 แบบ 30 ขา หมายเลข GPIO เป็นเพียงตัวอย่าง จากฟอรัม #24](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### ใช้มอเตอร์ BLDC ที่มีตัวควบคุมในตัว (แบบ ESC มีเอาต์พุต FG)

มอเตอร์ BLDC "แบบ ESC" ห้าสายมีไดรเวอร์ในตัว จึงไม่ต้องใช้ ESC ภายนอก ใน `config.yaml` ตั้ง `motor.driver.type: PWM_CW` และ `motor.encoder.type: FG` แล้วกำหนด GPIO ของ FG, PWM และ CW ของแต่ละข้าง

- FG บอกเฉพาะความเร็ว ไม่บอกทิศทาง ทิศทางเป็นไปตามอินพุต CW/CCW
- PID ต้องการประมาณ 1000 PPR สัญญาณ FG ที่มี PPR ต่ำทำให้การควบคุมที่ความเร็วต่ำกระตุก

!!! warning
    อินพุต PWM และ CW ของมอเตอร์ BLDC อาจถูก pull-up ภายในไว้ที่ 12 V หรือ 24 V ซึ่งจะทำให้ ESP32 เสียหาย ให้ใช้ตัวแปลงระดับลอจิก (logic-level converter)

### ใช้ IMU (BNO055, MPU6050) แทนเอนโค้ดเดอร์ของล้อได้ไหม

ไม่ได้ ไม่มีการรองรับ IMU ในตัว และ PID ของมอเตอร์ต้องใช้เอนโค้ดเดอร์ในการควบคุม RPM คุณทำแผนที่และนำทางโดยไม่ใช้ odometry ได้ (เป็นตัวเลือกใน `navigation.yaml`) แต่ทำโดยไม่มีเอนโค้ดเดอร์ไม่ได้ การสตรีมข้อมูล IMU ทำได้แต่ไม่ง่าย เพราะลิงก์ WiFi/UDP ทำแพ็กเก็ต IMU ที่ส่งถี่ ๆ หล่นหายไปบางส่วน

## B.4 Arduino IDE: การคอมไพล์และการอัปโหลด

### คอมไพล์ไม่ผ่านและขึ้น "This code runs on ESP32"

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

เลือกบอร์ดของคุณใน **Tools → Board → ESP32 Arduino** (ปกติคือ ESP32 Dev Module) ถ้าไม่มี ESP32 Arduino ในรายการ ให้เพิ่มแพ็กเกจบอร์ด ESP32 ของ Espressif (บทที่ 2 และ 8)

### ควรใช้แพ็กเกจบอร์ด ESP32 เวอร์ชันไหน

ใช้ **2.0.17**

- ไม่ใช่ 2.0.15: HardwareSerial ของเวอร์ชันนี้มีข้อบกพร่อง LiDAR จึงไม่ส่งข้อมูล ให้ใช้ 2.0.16 ขึ้นไป
- ไม่ใช่ 3.x: เวอร์ชันนี้ตัด `ledcAttachPin` และ `ledcSetup` ออก เฟิร์มแวร์จึงคอมไพล์ไม่ผ่าน

### "use of deleted function MotorController()" หรือ "ledcAttachPin was not declared"

Library Manager ของ Arduino IDE 2.x อาจแทนที่ไลบรารี MotorController และ PID ของเฟิร์มแวร์ด้วยไลบรารีชื่อเดียวกันโดยไม่แจ้งให้รู้ ให้คัดลอกไลบรารีของเฟิร์มแวร์กลับเข้าโฟลเดอร์ไลบรารีของ Arduino แล้วเปลี่ยนชื่อ (เช่น `MotorController_kaia`)

ไม่ต้องแก้บรรทัด `#include` ใน sketch เพราะ Arduino ค้นหาไลบรารีจากไฟล์ header ไม่ใช่จากชื่อโฟลเดอร์ อีกทางหนึ่งคือติดตั้ง Arduino IDE ใหม่ทั้งหมดและไม่ติดตั้งไลบรารีของผู้พัฒนาอื่นเลย ใช้เฉพาะไลบรารีที่มากับเฟิร์มแวร์

### อัปโหลดไม่สำเร็จและขึ้น "Failed to connect to ESP32: No serial data received"

การอัปโหลดหยุดอยู่ที่ `Connecting......`:

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

ลองใหม่ และทันทีที่ `Connecting...` ปรากฏ ให้กดปุ่ม **BOOT** ของ ESP32 ค้างไว้ 3–5 วินาทีแล้วปล่อย การอัปโหลดข้อมูล sketch (SPIFFS) ก็ทำแบบเดียวกัน บางบอร์ดไม่ต้องกด BOOT เลย

### อัปโหลดบน Ubuntu ไม่สำเร็จ: "No module named 'serial'"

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

ติดตั้ง pyserial (บทที่ 8):

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### Arduino IDE ไม่พบพอร์ต COM ของ ESP32

- ตรวจว่า ESP32 มีไฟเลี้ยงและ LED ไฟเลี้ยงติดอยู่
- ลองใช้สาย USB เส้นอื่น บางเส้น**ชาร์จไฟได้อย่างเดียว** ไม่มีสายรับส่งข้อมูล
- ชิปแปลง USB เป็นอนุกรมของ ESP32 อาจเสียได้ ลองเสียบ ESP32 กับ PC เครื่องอื่น และลองใช้ ESP32 ตัวอื่นกับ PC ของคุณ

### อัปโหลด SPIFFS ไม่สำเร็จ: "No port specified" หรือ "Could not open COM3"

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

ปิดแล้วเปิด Arduino IDE ใหม่ แล้วลองอีกครั้ง

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- **ปิด Serial Monitor** ซึ่งเป็นสาเหตุที่พบบ่อยที่สุด เพราะ Serial Monitor จับพอร์ตไว้
- ตรวจว่าต่อ ESP32 อยู่ และพอร์ตอนุกรม USB ของมันทำงานได้
- ลองใช้ PC เครื่องอื่น หรือ ESP32 ตัวอื่น

### อัปโหลด SPIFFS ไม่สำเร็จ: "SPIFFS_write error(-10010)"

```
SPIFFS_write error(-10010): unknown
error adding file!
```

มีชื่อไฟล์ในโฟลเดอร์ `data` ของ sketch ที่ยาวเกินไป ให้ตั้งชื่อไม่เกิน 30 ตัวอักษร

### อัปโหลด SPIFFS ไม่สำเร็จ: "This chip is ESP32-S3 not ESP32"

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

เลือกบอร์ดให้ถูกต้องใน Arduino IDE

### คำสั่งอัปโหลด SPIFFS ไม่ปรากฏใน Arduino IDE 2.x

Arduino IDE 2.x ต้องใช้ปลั๊กอินอัปโหลด SPIFFS แยกต่างหาก (บทที่ 2) ให้คัดลอกทุกอย่างในโฟลเดอร์ `.arduinoIDE` ของปลั๊กอินไปไว้ที่ `C:\Users\<your user name>\.arduinoIDE\plugins\` แล้วเปิด IDE ใหม่ ถ้าคำสั่งยังไม่ปรากฏ ให้ติดตั้ง Arduino IDE 1.8.19 พร้อมปลั๊กอิน SPIFFS ของมันไว้คู่กับ 2.x ([ฟอรัม #87](https://github.com/makerspet/support/discussions/87))

### อัปโหลด SPIFFS บน Ubuntu ไม่สำเร็จโดยไม่บอกสาเหตุ

ปลั๊กอินสร้างอิมเมจ ดูเหมือนไม่ได้ลองอัปโหลด แล้วก็ล้มเหลว:

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

ให้อัปโหลดข้อมูล sketch จาก PC ที่ใช้ Windows แทน ผู้สร้างหุ่นยนต์คนหนึ่งเจอปัญหานี้ทุกครั้งกับ Arduino IDE 1.8.19 บน Ubuntu 24.04 แต่ Arduino IDE 2.x บน Windows ใช้ได้ ([ฟอรัม #70](https://github.com/makerspet/support/discussions/70))

### Serial Monitor แสดงตัวอักษรขยะ

- ตั้ง Serial Monitor ไว้ที่ 115200 baud
- กดปุ่ม EN (รีเซ็ต) ของ ESP32 ตัวอักษรขยะมักขึ้นทันทีหลังอัปโหลดเฟิร์มแวร์

### รองรับบอร์ด ESP32 รุ่นไหนบ้าง

ESP32, ESP32-S3 และ ESP32-E แต่ละรุ่นมีไฟล์การตั้งค่าของตัวเองใน[โฟลเดอร์ data](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data) ของเฟิร์มแวร์ บอร์ดในชุดคิทใช้ [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml) ค่าเริ่มต้น

!!! warning
    ไฟล์การตั้งค่าของ ESP32-S3 บน ESP32 ธรรมดา (หรือกลับกัน) อาจทำให้บอร์ดบูตเข้าโหมดตั้งค่า WiFi (AP) ทุกครั้ง เพราะไฟล์การตั้งค่าแต่ละแบบใช้ GPIO ของปุ่มรีเซ็ตต่างกัน ปุ่มจึงดูเหมือนถูกกดค้างตลอดเวลา

## B.5 WiFi และการเชื่อมต่อกับ PC ที่รัน ROS2

### LED แสดงสถานะของ ESP32 บอกอะไร

| LED | ความหมาย |
|---|---|
| ติดค้าง | โหมด AP: ESP32 เปิดฮอตสปอต WiFi `KAIA.AI` ของตัวเองเพื่อตั้งค่า |
| กะพริบช้า วินาทีละครั้ง | กำลังเชื่อมต่อ WiFi ของคุณ |
| กะพริบช้ามาก 20 วินาทีครั้ง | เชื่อมต่อ WiFi แล้ว กำลังเชื่อมต่อกับ PC ที่รัน ROS2 |
| กะพริบเร็ว | เชื่อมต่อกับ PC ที่รัน ROS2 แล้ว |

### รีเซ็ตการตั้งค่า WiFi อย่างไร

เพื่อใส่ชื่อและรหัสผ่าน WiFi หรือหมายเลข IP ของ PC ใหม่:

1. จ่ายไฟให้ ESP32 (ผ่าน USB หรือแบตเตอรี่)
2. กดปุ่มรีเซ็ต (EN) ของ ESP32
3. ภายในหนึ่งวินาที ให้กดปุ่ม BOOT ค้างไว้ LED จะกะพริบเร็วมาก
4. กด BOOT ค้างไว้จนกว่า LED จะติดค้าง
5. ปล่อย BOOT ESP32 จะรีสตาร์ตเข้าโหมด AP (โหมดตั้งค่า WiFi)
6. เชื่อมต่อโทรศัพท์หรือ PC เข้ากับ WiFi `KAIA.AI` เปิด `http://192.168.4.1` ใส่การตั้งค่า แล้วคลิก **Connect** ปุ่ม Connect จะบันทึกการตั้งค่าและรีสตาร์ต ESP32 ไม่มีปุ่ม Save

!!! tip
    ระหว่างที่เชื่อมต่อกับ `KAIA.AI` อยู่ คุณตรวจสิ่งที่ ESP32 บันทึกไว้ได้ที่ `http://192.168.4.1/network.yaml` (การตั้งค่า WiFi) และ `http://192.168.4.1/config.yaml` (การตั้งค่าบอร์ด) ([ฟอรัม #93](https://github.com/makerspet/support/discussions/93))

### ESP32 ไม่เชื่อมต่อ WiFi

- ตรวจชื่อและรหัสผ่าน WiFi ที่ใส่ไว้
- WiFi ต้องเป็น **2.4 GHz** ESP32 ไม่รองรับ 5 GHz
- กดปุ่มรีเซ็ต (EN) ของ ESP32 ซึ่งมักช่วยได้ถ้าตั้งค่า WiFi ไว้ถูกต้อง
- ตรวจว่าอัปโหลด `config.yaml` ที่ถูกต้องสำหรับบอร์ดของคุณ (ดูหัวข้อถัดไป)
- รีเซ็ตการตั้งค่า WiFi (ดูข้างบน) แล้วใส่การตั้งค่าใหม่

### ESP32 เข้าโหมดตั้งค่า WiFi ทุกครั้ง: "BOOT button pressed"

ESP32 ไม่เคยเข้าร่วม WiFi ของคุณเลย ทุกครั้งที่เริ่มทำงาน Serial Monitor จะแสดงว่าปุ่ม BOOT ถูกกด และ ESP32 เปิดฮอตสปอต `KAIA.AI` สำหรับตั้งค่า ทั้งที่คุณไม่ได้แตะปุ่ม:

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

ปุ่ม BOOT แทบจะแน่นอนว่าไม่ได้เสีย แต่ข้อมูล sketch มี `config.yaml` ที่ไม่ตรงกับบอร์ดของคุณ บอร์ดแต่ละรุ่นที่เฟิร์มแวร์รองรับใช้ขา GPIO ของปุ่ม BOOT ต่างกัน ไฟล์การตั้งค่าที่เขียนไว้สำหรับบอร์ดอื่นจะชี้ไปที่ขาที่บอร์ดของคุณไม่ได้ใช้ และเฟิร์มแวร์อ่านขานั้นเป็นปุ่มที่ถูกกดค้าง

วิธีแก้คืออัปโหลดไฟล์การตั้งค่าที่ตรงกับบอร์ดของคุณเป็นข้อมูล sketch (บทที่ 3) สำหรับบอร์ดไดรเวอร์ BDC-30P ของ Maker's Pet ในชุดคิทกับโมดูล ESP32-E 30 ขาของ Maker's Pet ให้ใช้ [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml) ค่าเริ่มต้น

### ESP32 เชื่อมต่อ WiFi ได้ แต่ไม่เชื่อมต่อกับ PC ที่รัน ROS2

Serial Monitor พิมพ์ `Connecting to Micro-ROS agent ...` ไปเรื่อย ๆ โดยไม่มี `success`

- ตรวจว่าคอนเทนเนอร์ `kaiaai/kaiaai:iron` กำลังรันอยู่ และคุณรัน `ros2 launch kaiaai_bringup physical.launch.py` ข้างในแล้ว
- ตรวจว่าหุ่นยนต์และ PC อยู่ในเครือข่าย WiFi ภายในเดียวกัน
- WiFi ของร้านกาแฟ ร้านอาหาร และมหาวิทยาลัยมักกันไม่ให้อุปกรณ์คุยกันเอง ("client isolation") ลองทดสอบกับฮอตสปอตจากโทรศัพท์ ([ฟอรัม #69](https://github.com/makerspet/support/discussions/69))
- ตรวจว่าไฟร์วอลล์ของ PC ยอมรับการเชื่อมต่อขาเข้าจากเครือข่ายภายใน
- ลองปิดโปรแกรมแอนติไวรัส (Avast เริ่มบล็อกพอร์ตเหล่านี้ตั้งแต่เดือนธันวาคม ค.ศ. 2025)
- ตรวจว่าหมายเลข IP ของ PC เปลี่ยนไปหรือไม่ ถ้าเปลี่ยน ให้รีเซ็ตการตั้งค่า WiFi แล้วใส่หมายเลขใหม่

- ทางสุดท้าย ให้ผูกพอร์ตที่เปิดไว้เข้ากับหมายเลข IPv4 ของ PC ในคำสั่ง `docker run` วิธีนี้แก้ปัญหาให้ผู้ใช้ Windows คนหนึ่งที่ ping หุ่นยนต์ได้ ([ฟอรัม #93](https://github.com/makerspet/support/discussions/93)):

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### ข้อผิดพลาด CRC บ่อยครั้ง หรือ "message(s) lost"

บรรทัด `RESULT_CRC_ERROR` และ `N message(s) lost` ที่ขึ้นบ่อยในผลลัพธ์ของ ROS2 (และการค้างแบบ "queue full" ใน RViz) แทบทุกครั้งหมายถึงแพ็กเก็ต WiFi หล่นหาย ไม่ใช่ LiDAR เสีย

- วางหุ่นยนต์และ PC ไว้ใกล้เราเตอร์ WiFi
- ใช้เครือข่าย 2.4 GHz แยกเฉพาะ และหลีกเลี่ยงการใช้ WiFi หนัก ๆ ระหว่างที่หุ่นยนต์ทำงาน เช่น สตรีมวิดีโอ ดาวน์โหลดไฟล์ใหญ่ ซิงก์คลาวด์ (เช่น OneDrive)
- ตรวจว่า PC ไม่ขาด CPU หรือหน่วยความจำ และแบตเตอรี่ไม่อ่อน
- ให้เสาอากาศ PCB ของ ESP32 ห่างจากทองแดงและบอร์ดอื่นสักสองสามเซนติเมตร ทั้งด้านบนและด้านล่าง โดยหันปลายด้านเสาอากาศ/USB ออกด้านนอก อย่าวาง ESP32 ประกบอยู่ระหว่าง LiDAR กับบอร์ดหลัก ควรเลือกโมดูลที่เสาอากาศยื่นเลยขอบบอร์ดออกไป
- ถ้าเกิดกับหุ่นยนต์ตัวเดียว ลองใช้ ESP32 ที่รู้ว่าใช้งานได้ดี บางโมดูลส่งสัญญาณได้ไม่ดี ([ฟอรัม #47](https://github.com/makerspet/support/discussions/47))

### ข้อผิดพลาดของ Micro-ROS ใน Serial Monitor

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

กดปุ่มรีเซ็ต (EN) ของ ESP32

## B.6 Docker และ ROS2 บน PC

### `docker run` หรือ `docker pull` ไม่สำเร็จ: "error during connect"

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

Docker engine ไม่ได้รันอยู่ เปิด Docker Desktop แล้วลองอีกครั้ง

### `docker run` ไม่สำเร็จ: "Ports are not available"

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

รีบูต PC ที่ใช้ Windows

### `docker run` ไม่สำเร็จ: container name "/makerspet" is already in use

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

คอนเทนเนอร์ `makerspet` จากครั้งก่อนยังรันอยู่ ให้หยุดคอนเทนเนอร์แล้วรัน `docker run` อีกครั้ง:

```
docker container stop makerspet
```

เพื่อไม่ให้เกิดปัญหานี้ เมื่อใช้งานเสร็จให้ exit ออกจากทุกเชลล์ของคอนเทนเนอร์ แทนการปิดหน้าต่าง PowerShell เฉย ๆ

### RViz หรือ GUI อื่นเปิดไม่ขึ้น: "could not connect to display"

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

บน Windows ให้เปิด X server ก่อนเปิด GUI ใด ๆ บน Ubuntu ให้ตรวจว่าใช้คำสั่ง `docker run` ของ Ubuntu (บทที่ 8) ไม่ใช่ของ Windows

### ทำให้ X11 ใช้งานไม่ได้: ดู GUI ผ่าน VNC แทน

ใช้ VNC (เช่น แทน XQuartz บน Mac) ในอิมเมจมี TigerVNC และ Xfce อยู่แล้ว เริ่มคอนเทนเนอร์และ VNC server แล้วใช้โปรแกรม VNC viewer เชื่อมต่อไปที่ `localhost:5901`:

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### คำสั่ง ROS2 ไม่ยอมจบแม้กด Ctrl-C แล้ว

จากหน้าต่าง Bash อีกหน้าต่างหนึ่งในคอนเทนเนอร์ ให้แสดงรายการโปรเซสด้วย `ps -al` แล้ว `kill` โปรเซส `ros2` และ `python3` ที่ค้างอยู่ตามหมายเลข PID (ในที่นี้คือ 334 และ 272):

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### ติดตั้ง WSL2 บน Windows ไม่สำเร็จ

ทำตาม[คำแนะนำการติดตั้ง WSL](https://learn.microsoft.com/en-us/windows/wsl/install) และ[หน้าการแก้ปัญหา WSL](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting) ของ Microsoft ทางสุดท้ายคือรัน Ubuntu ในเครื่องเสมือน (ภาคผนวก A) แต่ ROS2 จะหน่วง

### เก็บการเปลี่ยนแปลงไว้อย่างไรเมื่อรีสตาร์ตคอนเทนเนอร์

คอนเทนเนอร์ใหม่ที่สร้างจากอิมเมจจะไม่มีการเปลี่ยนแปลงที่ทำไว้ในคอนเทนเนอร์เดิม ให้ commit คอนเทนเนอร์ที่กำลังรันอยู่ลงในอิมเมจ ถ้าต้องการสำรองไว้นอก PC ให้ push ขึ้น Docker Hub repository ของคุณเอง:

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

สำหรับอิมเมจ Jazzy ให้ใช้ `kaiaai/kaiaai:jazzy`

!!! warning
    อย่า commit หรือเผยแพร่อิมเมจที่มีข้อมูลลับอยู่ข้างใน เช่น ชื่อและรหัสผ่าน WiFi ของคุณ


### รันหุ่นยนต์หลายตัวจาก PC เครื่องเดียว

วิธีที่ง่ายที่สุด: ใช้คอนเทนเนอร์ Docker หนึ่งตัวต่อหุ่นยนต์หนึ่งตัว แต่ละตัวมี `--name` และพอร์ต UDP บนเครื่อง host ของตัวเอง แล้วตั้งค่า WiFi ของหุ่นยนต์แต่ละตัวให้ชี้ไปที่พอร์ตของมัน:

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

ถ้าต้องการแยก namespace ของ topic อย่างแท้จริง ให้แก้ไฟล์ YAML ใน `/ros_ws/src/makerspet_mini/config` (เช่น [`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml)) ในแบบเดียวกับ Turtlebot3 สำหรับอิมเมจ Jazzy คอนเทนเนอร์แต่ละตัวมีเครือข่ายของตัวเอง จึงไม่ต้องใช้ `--ipc=host`

### รันฝั่ง ROS2 บน Raspberry Pi (ARM64)

อิมเมจ Docker รองรับเฉพาะ x86-64 ดังนั้นบนบอร์ด ARM64 เช่น Raspberry Pi ให้ติดตั้ง ROS2 โดยตรง:

1. ติดตั้ง Ubuntu 22.04 บน Pi
2. ติดตั้ง ROS2 Iron ด้วย [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh) (หรือทำตามคำแนะนำการติดตั้ง ROS2 Iron บน Ubuntu อย่างเป็นทางการ)
3. ติดตั้งส่วนเสริมของ Kaia.ai ด้วย [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh)

สำหรับ ROS2 Jazzy ให้ใช้ Ubuntu 24.04 กับ [`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh) และ [`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh)

!!! note
    หุ่นยนต์ในชุดคิทไม่มี Raspberry Pi อยู่บนตัว Pi ทำหน้าที่แทน PC เท่านั้น

## B.7 LiDAR

ตรวจตามลำดับ: LiDAR หมุน ESP32 รับข้อมูลจาก LiDAR ได้ และข้อมูลไปถึง ROS2

### LiDAR ไม่หมุน

LiDAR ควรเริ่มหมุนเมื่อหุ่นยนต์เชื่อมต่อกับ PC ที่รัน ROS2 แล้ว ถ้าไม่หมุน:

- ตรวจการเดินสาย LiDAR
- ตรวจว่ารุ่นของคุณอยู่ใน[รายชื่อ LiDAR ที่รองรับ](https://github.com/kaiaai/kaiaai)
- ตรวจว่าทั้งเฟิร์มแวร์และ ROS2 ตั้งค่าไว้สำหรับรุ่นของคุณ (ดูด้านล่าง) ค่าเริ่มต้นของทั้งสองฝั่งคือ LDROBOT LD14P

### ตรวจว่า ESP32 รับข้อมูลจาก LiDAR ได้

ระหว่างที่ LiDAR หมุน ให้ดูข้อมูล telemetry ใน Serial Monitor **ค่า LiDAR RPM ต้องไม่เป็นศูนย์:**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

`LiDAR RPM 0.00` แปลว่า ESP32 ไม่ได้รับข้อมูลจาก LiDAR ให้ตรวจการเดินสายและการตั้งค่ารุ่น

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    รุ่นที่หน้าตาคล้ายกันไม่จำเป็นต้องใช้แทนกันได้ ผู้สร้างหุ่นยนต์คนหนึ่งที่ใช้ LDROBOT LD14 (ไม่ใช่ LD14P) เห็น `LiDAR RPM 0.00` และไม่มีข้อมูลสแกนใน RViz เปลี่ยนเป็น LD14P แล้วก็หาย ([ฟอรัม #62](https://github.com/makerspet/support/discussions/62))

### ตรวจว่าข้อมูลจาก LiDAR ไปถึง ROS2

เปิด RViz:

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

คุณควรเห็นจุดจาก LiDAR แบบสด ถ้าไม่เห็น ให้อ่านผลลัพธ์ในเทอร์มินัลของ ROS2:

- ตรวจรุ่น LiDAR ที่พิมพ์ออกมา (`LDS model ...`) ถ้าไม่ใช่รุ่นของคุณ แปลว่าฝั่ง ROS2 ตั้งค่าผิด (ดูด้านล่าง)
- มองหาข้อผิดพลาด CRC และบรรทัด "message(s) lost" WiFi ที่ไม่เสถียรทำให้เกิดขึ้นได้ (B.5) และรุ่น LiDAR ที่ตั้งผิดในการตั้งค่าของ ROS2 ก็ทำให้เกิดได้เช่นกัน

![รุ่น LiDAR ที่คาดไว้ถูกพิมพ์ออกมา ส่วน "message(s) lost" หมายถึงแพ็กเก็ต WiFi หล่นหาย จากฟอรัม #25](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### ใช้ LiDAR รุ่นอื่นที่ไม่ใช่ LD14P

เปลี่ยนรุ่นใน**สอง**ที่:

1. **เฟิร์มแวร์** ในส่วน `lidar:` ของ `config.yaml` ให้ใส่คอมเมนต์ทุกบรรทัด `model:` ยกเว้นรุ่นของคุณ แล้วอัปโหลดข้อมูล sketch อีกครั้ง ตอนบูต Serial Monitor ควรพิมพ์ `LIDAR model` ตามด้วยรุ่นของคุณ
2. **ROS2** ในคอนเทนเนอร์ ตั้งค่า `lidar_model` ใน `/ros_ws/src/makerspet_mini/config/telem.yaml` (เช่น `3IROBOTIX-DELTA-2G`) แล้ว commit คอนเทนเนอร์เพื่อเก็บการเปลี่ยนแปลงไว้ (B.6)

([ฟอรัม #25](https://github.com/makerspet/support/discussions/25)) คู่มือการเดินสาย:

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![Delta-2G ต่อเข้ากับพอร์ต LiDAR ของ BDC-30P จากฟอรัม #25](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![การจัดขาคอนเนกเตอร์ของ LDS02RR จากฟอรัม #45](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    ขา TX ของ Delta-2G ส่งออก 5 V ไม่ใช่ 3.3 V คุณใส่ตัวต้านทาน (100 Ω ถึง 10 kΩ) อนุกรมกับ TX ได้ ([ฟอรัม #25](https://github.com/makerspet/support/discussions/25))

### อะแดปเตอร์ DIY ราคาถูกกว่าสำหรับ LDS02RR

ถ้าค่าส่งอะแดปเตอร์ LDS02RR ตัวทางการแพงเกินไป ให้ขับมอเตอร์ของ LiDAR ด้วย TB6612FNG ที่ต่อตาม[วงจร LDS02RR-ADPT-V030](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf) ตำแหน่งคอนเนกเตอร์ดูได้จากรูปสินค้า (และการจัดขาข้างบน จาก[ฟอรัม #45](https://github.com/makerspet/support/discussions/45)) จึงไม่ต้องเปิดตัวเรือน ไฟล์สำหรับการผลิต (CAM/CPL) ของอะแดปเตอร์ไม่ได้เผยแพร่แล้ว

### ใช้ขา ESP32 ขาไหนสำหรับ UART ของ LiDAR (ESP32-S3, WROVER)

- **ESP32-S3:** พอร์ตอนุกรมฮาร์ดแวร์ 1 ที่ GPIO17 (TX) และ GPIO18 (RX)
- **ESP32-WROVER:** GPIO16 และ GPIO17 สงวนไว้สำหรับ PSRAM ให้ย้าย TX/RX ของ LiDAR ไปที่ GPIO32/33

ถ้า LiDAR ดับก่อนหมุนถึงความเร็วที่ต้องการ (ข้อผิดพลาด RPM ของมอเตอร์) ให้เพิ่มค่า `scan_rpm_err_thresh` เพื่อให้มีเวลาเร่งรอบ

## B.8 การทำแผนที่และการนำทาง

### เตรียมพื้นที่ก่อน

- บัง (เช่น ด้วยกระดาษแข็ง) วัตถุที่ LiDAR ตรวจไม่เห็น ได้แก่ วัตถุสีดำ (ไม่สะท้อนแสง) และวัตถุโปร่งใส วัตถุที่อยู่ต่ำกว่าระนาบเลเซอร์ วัตถุที่บางมาก เช่น ตาข่ายบาง ๆ โปร่ง ๆ กระจกเงาและวัตถุที่สะท้อนแสงสูง และวัตถุที่ถูกส่องด้วยแสงที่มีอินฟราเรดใกล้มาก (แสงแดด หลอดไส้)
- หุ่นยนต์ขับข้ามพรมหนาหรือธรณีประตูที่สูงเกินประมาณ 5 mm (1/5″) ไม่ได้
- ให้ฉากอยู่นิ่งระหว่างทำแผนที่ อย่าเปิดหรือปิดประตู
- เก็บของให้เรียบร้อย และเว้นที่ว่างระหว่างสิ่งกีดขวางให้มาก
- กั้นทางลาด พื้นที่ลาดเอียงทำให้ระนาบเลเซอร์ของ LiDAR เอียงและทำให้แผนที่เพี้ยน

### ข้อผิดพลาด "Goal Failed"

หุ่นยนต์หาเส้นทางที่ปลอดภัยไม่ได้ ซึ่งปกติเป็นเพราะสิ่งกีดขวางอยู่ชิดกันเกินไป หุ่นยนต์จะไม่ยอมใช้เส้นทางที่ผ่านใกล้สิ่งกีดขวางเกินไป แม้จะไม่ชนก็ตาม

- ตรวจว่าแผนที่ของคุณสะอาด
- เอาสิ่งกีดขวางออก และเว้นที่ว่างระหว่างสิ่งที่เหลือให้มาก

![แผนที่ที่สะอาด](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

PC ที่ช้าก็ทำให้การนำทางล้มเหลวได้ ข้อผิดพลาดอย่าง `Transform data too old when converting from odom to map` แปลว่าการประมวลผล odometry ใช้เวลานานเกินไป ให้ปิดโปรแกรมที่กินทรัพยากรมาก หรือใช้ PC ที่เร็วกว่า

ความเร็ว รัศมี inflation (ระยะที่หุ่นยนต์เว้นห่างจากสิ่งกีดขวาง) และการตั้งค่าอื่น ๆ อยู่ใน `/ros_ws/src/makerspet_mini/config/navigation.yaml` ในคอนเทนเนอร์ ([บน GitHub](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml)) สำหรับการปรับจูน ให้ค้นหา "ROS2 Nav2 tuning" ถ้าคุณเจอค่าที่ดีกว่า ช่วยแชร์ในฟอรัมด้วย

!!! note
    ถ้าคุณเปลี่ยนขนาดของหุ่นยนต์ (หุ่นยนต์ที่คุณสร้างเอง) ให้แก้ค่าใน `config.yaml` ของเฟิร์มแวร์ ใน URDF และอาจรวมถึง `navigation.yaml` ([ฟอรัม #60](https://github.com/makerspet/support/discussions/60))

### แผนที่เบี้ยวหรือผิดรูป

ทำแผนที่ช้า ๆ ทั้งตอนขับตรงและตอนเลี้ยว การเคลื่อนที่เร็วทำให้ SLAM สร้างแผนที่เบี้ยวมาก ตรวจเซนเซอร์ก่อนด้วย `ros2 launch kaiaai_bringup monitor_robot.launch.py` แล้วจึงทำแผนที่โดยขับด้วย teleop เริ่มจากห้องง่าย ๆ (มีสิ่งกีดขวางตรงกลางหนึ่งชิ้น)

ถ้าแผนที่ผิดรูปเฉพาะตอนหุ่นยนต์เคลื่อนที่ ให้ตรวจการปรับเทียบเอนโค้ดเดอร์ด้วย (หัวข้อถัดไป)

### แผนที่ผิดรูป หรือหุ่นยนต์ขับออกนอกแผนที่ (การปรับเทียบเอนโค้ดเดอร์)

ความเร็วล้อจริงน่าจะไม่ตรงกับความเร็วที่สั่ง ซึ่งปกติเป็นเพราะค่า PPR (จำนวนพัลส์ต่อรอบ) ของเอนโค้ดเดอร์ใน `config.yaml` ผิด

1. อ่านค่าปัจจุบัน:

        ros2 param get /pet motor.encoder.ppr

    ค่าอื่นที่มีประโยชน์: `motor.left.encoder.now` `motor.right.encoder.now` `motor.left.rpm.now` `motor.right.rpm.now` `base.wheel.diameter` และ `base.wheel.track`

2. นับจำนวน tick ของเอนโค้ดเดอร์ในหนึ่งรอบเต็มของล้อ แล้วหารด้วย 4 เฟิร์มแวร์คูณ PPR ที่ตั้งไว้ด้วย 4 สำหรับขอบสัญญาณแบบ quadrature จึงต้องใส่ค่าแบบ 1×
3. ตั้งค่า PPR ที่ถูกต้องและค่า Max RPM ที่มอเตอร์ทำได้จริง แล้วอัปโหลดข้อมูล sketch อีกครั้ง


### ข้อมูลสแกนหรือแผนที่เลื่อนไปด้านข้างเมื่อหุ่นยนต์ขับตรง

ถ้าข้อมูลสแกนหรือแผนที่เลื่อนไปพร้อมกับหุ่นยนต์ตอนขับตรง แต่ตอนเลี้ยวดูถูกต้อง (และปรับเทียบ odometry แล้ว) แปลว่า LiDAR ถูกติดตั้งหมุนไปจาก frame ใน URDF ให้เพิ่มค่า yaw ที่ชดเชยลงใน `rpy` ของ laser joint ถ้า LiDAR ติดตั้งกลับด้าน 180 องศา ให้เพิ่ม 3.14 rad

### หุ่นยนต์เคลื่อนที่ช้าเกินไประหว่างการนำทาง

ความเร็วในการนำทางกำหนดโดย controller ของ Nav2 ไม่ใช่ teleop ใน `navigation.yaml` ส่วน `controller_server` ใต้ `FollowPath`:

- `max_vel_x`: ความเร็วเดินหน้าสูงสุดในหน่วย m/s (ค่าเริ่มต้น 0.22) ซึ่งเป็นค่าหลัก ให้เพิ่มทีละน้อย เช่น เป็น 0.30 และตั้ง `max_speed_xy` เป็นค่าเดียวกัน
- `max_vel_theta`: ความเร็วเลี้ยวสูงสุดในหน่วย rad/s (ค่าเริ่มต้น 1.0)
- `acc_lim_x` และ `acc_lim_theta`: จะเพิ่มค่าเหล่านี้ด้วยก็ได้ เพื่อให้ถึงความเร็วเป้าหมายเร็วขึ้น

[`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml) ระบุขีดจำกัดของระบบขับเคลื่อนไว้ที่ `max_lin_vel: 0.4` m/s และ `max_ang_vel: 7.72` rad/s (สำหรับมอเตอร์ 200 RPM ลดพิกัดเหลือ 90%) ดังนั้นให้ `max_vel_x` ต่ำกว่า 0.4 พอสมควร ความเร็วที่สูงขึ้นทำให้ planner มีเวลาตอบสนองน้อยลง จึงควรเพิ่มค่าทีละน้อยแล้วทดสอบ

หลังแก้ไข ให้รีสตาร์ตการเปิดระบบนำทาง ถ้าต้องการเก็บการเปลี่ยนแปลงไว้ ให้ commit คอนเทนเนอร์ด้วย tag ของอิมเมจที่คุณใช้:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### หุ่นยนต์มีเสียงเคาะ

ถ้าคุณพิมพ์ชิ้นส่วนด้วยเครื่องพิมพ์ 3 มิติ ให้ตั้ง **Seam Position** เป็น **Random** ใน slicer สำหรับลูกกลิ้งประคอง ไม่อย่างนั้นรอยต่อ (seam) อาจทำให้มีเสียงเคาะ ทำแบบเดียวกันกับล้อ ไม่อย่างนั้นหุ่นยนต์อาจโยกเล็กน้อย (ภาคผนวก D)

## B.9 ผลลัพธ์อ้างอิงจาก Serial Monitor

### บูตปกติ: เชื่อมต่อ WiFi และ PC ที่รัน ROS2 แล้ว

หุ่นยนต์ที่ทำงานปกติหลังรีเซ็ต (ตัดบรรทัดของ boot ROM ออก):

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

ผลลัพธ์นี้บันทึกตอนใช้ไฟจาก USB และปิดแบตเตอรี่ไว้ จึงเห็นแรงดันประมาณ 1 V และ LiDAR RPM เป็นศูนย์ ถ้าเปิดแบตเตอรี่ คุณจะเห็นแรงดันแบตเตอรี่ของคุณและ LiDAR RPM ที่ไม่เป็นศูนย์ (B.7)

ตำแหน่งที่ผลลัพธ์หยุดบอกว่าควรตรวจที่ไหน:

- หยุดที่ `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`: อยู่ในโหมดตั้งค่า WiFi ให้เชื่อมต่อกับ `KAIA.AI` แล้วตั้งค่า (B.5)
- พิมพ์ `Connecting to WiFi ...` ซ้ำไปเรื่อย ๆ: ดู "ESP32 ไม่เชื่อมต่อ WiFi" (B.5)
- พิมพ์ `Connecting to Micro-ROS agent ...` ซ้ำไปเรื่อย ๆ: ดู "ESP32 เชื่อมต่อ WiFi ได้ แต่ไม่เชื่อมต่อกับ PC ที่รัน ROS2" (B.5)

### อัปโหลดเฟิร์มแวร์แล้ว แต่ไม่มีข้อมูล sketch

ESP32-E ในชุดคิทจะพิมพ์:

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

อัปโหลดข้อมูล sketch (บทที่ 3)
