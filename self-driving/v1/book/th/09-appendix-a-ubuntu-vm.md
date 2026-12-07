# ภาคผนวก A. รัน Ubuntu ในเครื่องเสมือนบน Windows

วิดีโอ (ภาษาอังกฤษ): [How to set up Ubuntu 22.04 on a Windows PC - using a virtual machine](https://youtu.be/q9uG86FcqVA)
{: .video-link }

!!! note "ใช้วิธีนี้เฉพาะเมื่อติดตั้ง WSL2 ไม่ได้"
    ผมไม่แนะนำวิธีนี้ จากประสบการณ์ของผม เครื่องเสมือนทำให้ ROS2 หน่วง ถ้าใช้ WSL2 ได้ให้ใช้ WSL2

ในภาคผนวกนี้ คุณจะสร้างเครื่องเสมือน (VM) ด้วย VMware Workstation Player ซึ่งใช้ฟรีสำหรับการใช้งานส่วนตัว แล้วติดตั้ง Ubuntu 22.04 ลงไป จากนั้นทำต่อตามบทที่ 8 โดยรันทุกคำสั่งใน VM คุณจะใช้ Arduino IDE บน Windows ต่อไป (บทที่ 2) แทนการติดตั้งใน VM ก็ได้

คุณต้องมีพื้นที่ว่างในดิสก์ประมาณ 50 GB และ RAM มากพอจะแบ่งให้ VM อย่างน้อย 4 GB ถ้า PC มี RAM 16 GB จะใช้งานได้สบาย

## ติดตั้ง VMware Workstation Player

1. ดาวน์โหลดตัวติดตั้ง VMware Workstation สำหรับ Windows ตอนนี้ใช้ฟรีทั้งสำหรับการใช้งานส่วนตัว การศึกษา และเชิงพาณิชย์ โดยไม่ต้องใช้ license key ในวิดีโอใช้ VMware Player 17.6.3

    !!! tip "ดาวน์โหลดจากที่ไหน"
        ผมดาวน์โหลดจาก TechSpot แล้วไม่มีปัญหา (ค้นหา "VMware Workstation TechSpot") คุณดาวน์โหลดจาก Broadcom โดยตรงก็ได้ แต่ต้องมีบัญชี Broadcom และจากประสบการณ์ของผม ค่อนข้างยุ่งยาก

2. รันตัวติดตั้ง ยอมรับข้อตกลงสัญญาอนุญาต แล้วคลิก **Next**
3. ในหน้า **Custom Setup** ใช้โฟลเดอร์ค่าเริ่มต้น (`C:\Program Files (x86)\VMware\VMware Player\`) และคงเครื่องหมายถูกที่ **Add VMware Workstation console tools into system PATH** ไว้ คลิก **Next**

    ![หน้า Custom Setup](yt:q9uG86FcqVA@0:36#crop=0.33,0.26,0.34,0.47)

4. ในหน้า **User Experience Settings** เลือกตัวเลือกการอัปเดตและ Customer Experience ตามต้องการ แล้วคลิก **Next**

5. คงทางลัดไว้ คลิก **Next** แล้วคลิก **Install**

## ดาวน์โหลด Ubuntu 22.04

1. ระหว่างที่ VMware กำลังติดตั้ง ให้ค้นหา "Ubuntu 22.04 download" เพื่อไปที่ `releases.ubuntu.com/jammy/` (ตอนบันทึกวิดีโอเป็นเวอร์ชัน 22.04.5 LTS)
2. ใต้หัวข้อ **Desktop image** คลิก **64-bit PC (AMD64) desktop image** ไฟล์ `.iso` มีขนาดหลายกิกะไบต์

![ดาวน์โหลดอิมเมจเดสก์ท็อป 64 บิต](yt:q9uG86FcqVA@0:59)

!!! tip
    ดาวน์โหลดเวอร์ชัน 22.04 ไม่ใช่รีลีสใหม่ล่าสุด ซอฟต์แวร์ ROS2 ของหุ่นยนต์ตั้งค่าไว้สำหรับ 22.04

## สร้างเครื่องเสมือน

1. เปิด VMware Workstation Player แล้วคลิก **Create a New Virtual Machine**

2. เลือก **Installer disc image file (iso)** คลิก **Browse...** แล้วเลือกไฟล์ `.iso` ของ Ubuntu VMware จะตรวจพบ "Ubuntu 64-bit 22.04.5" และใช้ Easy Install คลิก **Next**

    ![เลือกอิมเมจ Ubuntu ที่ดาวน์โหลดมา](yt:q9uG86FcqVA@1:16#crop=0.175,0.24,0.27,0.5)

3. ใส่ชื่อเต็ม ชื่อผู้ใช้ Ubuntu และรหัสผ่าน คลิก **Next**

    ![หน้า Easy Install Information](yt:q9uG86FcqVA@1:25#crop=0.175,0.24,0.27,0.5)

4. ตั้งชื่อ VM เช่น `Ubuntu 22.04` และตั้ง **Location** ไว้นอก OneDrive เช่น `C:\Users\<you>\VM\Ubuntu 22.04` คลิก **Next**

    ![ตั้งชื่อ VM และเก็บไว้นอก OneDrive](yt:q9uG86FcqVA@1:40#crop=0.175,0.24,0.27,0.5)

    !!! warning "อย่าเก็บไฟล์ VM ไว้ใน OneDrive"
        ตำแหน่งค่าเริ่มต้นคือ `...\OneDrive\Documents\Virtual Machines\` OneDrive จะคอยสำรองไฟล์ VM ที่ใหญ่มากและเปลี่ยนแปลงตลอดเวลา ทำให้ PC และเครือข่ายของคุณช้าลง

5. ในหน้า **Specify Disk Capacity** ผมตั้ง **Maximum disk size** เป็น `50` GB แทนค่าแนะนำ 20 GB และเลือก **Store virtual disk as a single file** ไฟล์จะขยายขนาดตามที่ใช้จริง คลิก **Next**

    ![ดิสก์ 50 GB แบบไฟล์เดียว](yt:q9uG86FcqVA@1:46#crop=0.175,0.24,0.27,0.5)

6. ในหน้า **Ready to Create Virtual Machine** คลิก **Customize Hardware...**
7. ตั้งค่า **Memory** และ **Processors** PC ของผมมี RAM 16 GB และ 8 คอร์ ผมจึงให้ VM ใช้ 8 GB (8192 MB) และ 4 คอร์ ให้อย่างน้อย 4 GB คลิก **Close**

    ![หน่วยความจำ 8 GB และโปรเซสเซอร์ 4 คอร์](yt:q9uG86FcqVA@1:58#crop=0.075,0.08,0.47,0.83)

8. คงเครื่องหมายถูกที่ **Power on this virtual machine after creation** ไว้ แล้วคลิก **Finish**

    ![สรุป: ดิสก์ 50 GB หน่วยความจำ 8192 MB ซีพียู 4 คอร์](yt:q9uG86FcqVA@2:01#crop=0.175,0.24,0.27,0.5)

## ติดตั้ง Ubuntu ใน VM

VM จะบูตเข้าสู่ตัวติดตั้ง Ubuntu

1. เลือกรูปแบบแป้นพิมพ์แล้วคลิก **Continue**
2. ทำตามขั้นตอนของตัวติดตั้ง ใช้ค่าเริ่มต้นได้เลย ดิสก์ที่ถูกลบคือดิสก์เสมือนของ VM ไม่ใช่ไดรฟ์ Windows ของคุณ
3. เมื่อขึ้น **Installation Complete** ให้คลิก **Restart Now** แล้วเข้าสู่ระบบ

!!! warning
    ถ้า Ubuntu เสนอให้อัปเกรดเป็น 24.04 ให้ปฏิเสธ ซอฟต์แวร์หุ่นยนต์ในหนังสือเล่มนี้ต้องใช้ 22.04

## ถอดฮาร์ดแวร์ที่ไม่ใช้และตั้งค่าเครือข่าย

1. ปิด VM: เมนูระบบ (มุมขวาบน) > **Power Off / Log Out** > **Power Off...**
2. ถ้า VMware แสดงคำแนะนำ **Removable Devices** ให้คลิก **OK** อุปกรณ์ USB แต่ละตัวเชื่อมต่อได้กับ Windows หรือกับ VM อย่างใดอย่างหนึ่ง ไม่ใช่ทั้งสองพร้อมกัน

3. ใน VMware Workstation Player คลิกขวาที่ VM `Ubuntu 22.04` แล้วเลือก **Settings...**

    ![เปิดการตั้งค่าของ VM](yt:q9uG86FcqVA@4:30#crop=0.045,0.085,0.46,0.7)

4. เลือกและ **Remove** อุปกรณ์ที่ Easy Install ทิ้งไว้ ได้แก่ไดรฟ์ **CD/DVD (SATA)** ทั้งสองตัว (ไฟล์ `.iso` ของ Ubuntu และ `autoinst.iso`) และ **Floppy** (`autoinst.flp`)

    ![ถอดไดรฟ์ CD/DVD และฟลอปปี้ออก](yt:q9uG86FcqVA@4:42#crop=0.04,0.01,0.48,0.85)

5. เพื่อให้อุปกรณ์ในเครือข่ายภายในเข้าถึง VM ได้ ให้เลือก **Network Adapter** แล้วเปลี่ยน **Network connection** จาก **NAT** เป็น **Bridged: Connected directly to the physical network** คงเครื่องหมายถูกที่ **Replicate physical network connection state** ไว้

    ![ตั้งการเชื่อมต่อเครือข่ายเป็น Bridged](yt:q9uG86FcqVA@4:52#crop=0.04,0.01,0.48,0.85)

    !!! tip "ทำไมต้องเป็น Bridged"
        ในโหมด NAT VM จะซ่อนอยู่หลังหมายเลข IP ของ PC ส่วนโหมด Bridged ให้ VM มีหมายเลข IP ของตัวเองในเครือข่าย เหมือนเป็นคอมพิวเตอร์อีกเครื่อง

6. คลิก **Configure Adapters** แล้วเลือกเฉพาะอะแดปเตอร์จริงที่คุณใช้ PC ของผมต่อ Wi-Fi ผมจึงเลือกไว้แค่ **Realtek 8822CE Wireless LAN 802.11ac PCI-E NIC** ชื่อในเครื่องของคุณจะต่างออกไป คลิก **OK**

    ![Bridge เข้ากับอะแดปเตอร์ Wi-Fi เท่านั้น](yt:q9uG86FcqVA@5:02#crop=0.045,0.045,0.2,0.29)

7. คลิก **OK** แล้วเปิด VM

## ติดตั้งซอฟต์แวร์ของหุ่นยนต์และเชื่อมต่ออุปกรณ์ USB

ทำต่อตามบทที่ 8 เพื่อติดตั้ง Arduino, Docker และ ROS2 โดยรันทุกคำสั่งใน VM

เมื่อคุณเสียบอุปกรณ์ USB เช่นบอร์ด ESP32 ของหุ่นยนต์ VMware จะถามว่าจะเชื่อมต่ออุปกรณ์เข้ากับ Windows (host) หรือกับ VM

![เชื่อมต่อชิปแปลง USB เป็น UART CP2102 ของ ESP32 เข้ากับ host หรือ VM](yt:q9uG86FcqVA@5:26#crop=0.355,0.365,0.29,0.28)

- เลือก **Connect to the host** ถ้า Arduino IDE รันบน Windows
- เลือก **Connect to a virtual machine** (`Ubuntu 22.04`) ถ้า Arduino IDE รันใน VM

อย่าเพิ่งเลือก **Remember my choice and do not ask again** จนกว่าจะแน่ใจ
