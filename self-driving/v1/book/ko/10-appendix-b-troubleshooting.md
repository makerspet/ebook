# 부록 B. 문제 해결과 FAQ

자주 생기는 문제를 증상별로 정리했어요. 최신 버전은
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)에 있어요.

단서는 두 곳에서 찾으세요.

- **ESP32.** USB로 연결하고 Arduino Serial Monitor(시리얼 모니터)를 115200 baud로 연 다음 EN(리셋)을
  누르세요. 펌웨어가 설정, 연결 진행 상황, 텔레메트리를 출력해요(B.9 참고).
- **ROS2.** ROS2를 실행한 셸의 출력을 읽어 보세요.

## B.1 도움받을 곳

이 부록에 없는 문제라면 다음 곳에 물어보세요.

- 지원 포럼: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions).
- [Maker's Pet Discord 서버](https://discord.gg/3y2JKz5T25).

Serial Monitor 출력, ROS2 전체 출력, 정확한 `docker run` 명령, 사용 환경(WSL을 쓰는 Windows,
Ubuntu, 가상 머신), 배선 사진을 함께 올려 주세요. 내비게이션 문제라면 RViz와 터미널의 화면 녹화,
그리고 로봇을 휴대폰으로 찍은 동영상도 추가하세요.

## B.2 전원과 배터리

### 배터리를 연결했는데 전원이 들어오지 않아요

- 보드의 ON/OFF 스위치를 확인하세요.
- 배터리 선이 올바른 스크루 터미널에 들어가 있고 접촉이 잘 되는지 확인하세요. 보드 전원 터미널의
  전압을 측정하세요.
- 극성을 확인하세요. **극성을 반대로 연결하면 보드가 타요.**
- 홀더 안의 건전지를 흔들어 보세요. 건전지 하나하나의 전압과 홀더 단자의 전압을 측정하세요.
- 스위치를 ON으로 했을 때 ESP32 전원 LED가 켜지는지 확인하세요.

### AA 건전지 6개 대신 18650 리튬이온 배터리를 써도 되나요?

BDC-30P 보드는 알카라인 건전지용으로 설계되어 충전지를 위한 **보호 회로가 보드에 없어요.** 그래도
사용한다면 120 mm 베이스에 18650 2셀 홀더가 들어가요.

- 직렬로 연결한 **보호 회로 내장** 배터리를 사용하세요(단락, 과전류, 과충전, 과방전 등 보호).
- 충전할 때는 배터리를 꺼내 별도의 충전기로 충전하세요.
- 로봇은 연속 최대 약 3 A, 피크 약 5 A를 소비해요. 일반적인 소비 전류는 훨씬 낮아요
  ([소비 전력](#power-consumption) 참고).

뒤쪽 지지대를 베이스 바깥쪽 여분 구멍에 장착하고, 배터리 뒤에 배터리 홀더 스토퍼를 M3 접시머리
나사 2개로 고정한 다음, 뒤쪽 지지대 위치에 맞는 폭이 넓은 LiDAR 스커트를 사용하세요.

!!! warning
    충전지 사용에 따른 위험은 본인이 책임져야 해요.

!!! tip
    18650 홀더가 LiDAR 지지대에 닿으면 1장의 18650 개조 사진과 조립 상태를 비교해 보세요. 뒤쪽
    지지대는 베이스 바깥쪽 여분 구멍에 들어가요.

### 모터를 구동하는 배터리 전압은 얼마인가요? (Vbat, Vmot, JP2)

보드는 배터리 전압(Vbat)을 모터 전압(Vmot)으로 **승압**하며, 약 2 V의 여유가 필요해요.

- Vmot 12 V(JP2 닫힘, 기본값)라면 Vbat는 약 6–10 V여야 해요. 3S LiPo(11.1 V)는 안정적으로 동작하지
  않아요. 2S 팩(약 7.4 V)을 사용하세요.
- Vmot 24 V(JP2 열림)라면 Vbat는 약 6–21 V까지 돼요.

JP2는 Vmot 출력을 선택할 뿐, 배터리 전압을 모터에 그대로 전달하지 않아요.

### 소비 전력 {: #power-consumption }

9 V 배터리, WiFi로 ROS2 PC에 연결된 ESP32(USB 분리), 동작 중인 LDROBOT LD14P LiDAR, 12 V N20
모터 2개, 펌웨어 0.8.0-iron 조건에서 측정했어요.

| 조건 | 배터리 전류 |
|---|---|
| 모터 2개 모두 정지 | 약 240 mA |
| 모터 2개 모두 최대 출력, 무부하 회전 | 약 430–450 mA |

## B.3 모터와 엔코더

### 모터가 돌지 않거나 이상하게 동작해요

기계 부분과 배선부터 확인하세요.

- 보드 지지대의 탭이 모터에 닿지 않는지 확인하세요(그림 참고). 막힌 모터는 타 버릴 수 있어요.
- 스위치가 ON이고 배터리가 연결되어 있으며 새것인지 확인하세요.
- 가장 흔한 원인인 **모터 연결을 다시 확인하세요.**
    - 모터 커넥터 하우징이 위로 밀려 핀에서 빠질 수 있어요. 끝까지 다시 눌러 끼우세요.
    - 모터 선이 올바른 스크루 터미널에 들어갔는지 확인하세요.
    - 스크루 터미널의 선이 끊어지거나 접촉이 안 될 수 있어요. 확실하게 연결하려면 1장을 따르세요.
- 각 모터의 녹색 LED를 확인하세요. 꺼져 있으면 엔코더에 전원이 없다는 뜻이에요. 배터리, 스위치,
  케이블 양쪽 끝의 연결을 확인하세요.
- 기어박스에 이물질이 들어가지 않게 하세요. 기어가 걸려 모터가 타 버릴 수 있어요.
- 모터 나사를 너무 세게 조이지 마세요. 휘어진 플라스틱(베이스 포함)이 기어나 엔코더 디스크에 걸려
  모터가 타 버릴 수 있어요.
- 자석을 살살 돌려 모터의 중심 축을 돌려 보세요. 자유롭게 돌아야 해요. 돌지 않으면 모터나 기어박스가 걸려 있을 수 있어요.
- 휘어진 엔코더 센서가 엔코더 휠에 닿을 수 있어요. 원래대로 펴고 자석이 자유롭게 도는지 확인하세요.

![보드 지지대 탭이 여기처럼 모터에 닿으면 안 돼요.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

그다음 테스트하세요. ROS2에서 텔레옵을 시작하고 **W**를 눌러 모터를 전진 방향으로 돌려 보세요.

### 모터가 전혀 움직이지 않아요

- 케이블이 엔코더 자석을 막고 있지 않은지 확인하세요.
- 두 모터 모두 기계적으로 걸려 있지 않은지 확인하세요.
- M1과 M2 선이 보드에 단단히 연결되어 있는지 확인하세요.
- 배터리가 새것인지 확인하세요.

### 모터 하나는 되는데 다른 하나는 안 돼요

두 모터를 서로 바꿔 보세요(1장 참고). 문제가 모터를 따라가면 모터나 그 케이블이 원인이고, 같은
쪽에 남아 있으면 그쪽의 보드 연결을 확인하세요.

### 어떤 명령을 해도 모터가 한 방향으로 최고 속도로 돌아요

전진, 후진, 정지 모두 결과가 같아요.

- 그 모터의 ENCA와 ENCB 엔코더 선을 서로 바꾸세요.
- 엔코더 선 두 개가 모두 확실하게 연결되어 있는지 확인하세요.

### 모터가 최고 속도로만 돌지만 방향은 바뀌어요

보드나 모터 쪽에서 엔코더 선 하나가 접촉 불량일 가능성이 높아요.

### 두 모터가 일정한 속도로만 돌고 키를 여러 번 눌러도 바뀌지 않아요

보통 모터 배선 문제예요. M+와 M−를 바꾸거나 ENCA와 ENCB를 바꿔 보세요(둘 다 해 봐도 돼요)
([포럼 #63](https://github.com/makerspet/support/discussions/63)).

### 모터가 반대로 돌지만 그 밖에는 제대로 반응해요

그 모터의 ENCA와 ENCB 선을 바꾸고, 그다음 M1과 M2 선을 바꾸세요.

### 모터가 고르지 않게 돌아요

- 접촉이 불안정한 선이 없는지 확인하세요.
- Maker's Pet 제품이 아닌 다른 모터를 쓴다면 `config.yaml`에서 모터 PID 계수를 조정해야 할 수 있어요.

### 모터 속도가 갑자기 바뀌어요

모터 엔코더 보드의 납땜을 확인하고, 헐거운 부품은 다시 납땜하세요.

![N20 엔코더 보드에 잘못 납땜된 홀 센서.](yt:jNF1pKFe9b8@0:02)

### 전원을 켜면 WiFi가 연결되기 전에 모터가 최고 속도로 돌아요

ESP32의 일부 모터 드라이버 GPIO는 부팅이나 리셋 중에 플로팅 상태가 되거나 HIGH가 되어, 펌웨어가
제어를 넘겨받을 때까지 모터를 최고 속도로 돌려요. 배선 문제가 아니에요. `setup()`의 맨 처음에
`digitalWrite(pin, LOW);`로 해당 핀을 LOW로 만드세요.

### 모터가 돌지 않거나 속도가 바뀌지 않거나 멈추지 않아요(외부 모터 드라이버)

별도의 모터 드라이버 보드를 쓰면 펌웨어가 드라이버의 IN1/IN2 입력에 PWM 신호를 보내요.
TB6612FNG, DRV8871, DRV8833, DRV8835, L298N 모두 동작해요. 두 가지가 꼭 필요해요.

1. **드라이버의 enable 핀을 HIGH로 유지하세요.** 그러지 않으면 모터가 움직이지 않아요. TB6612FNG는
   PWMA, PWMB, STBY를, L298N은 ENA와 ENB를(보드의 점퍼나 5 V로) HIGH로 연결하세요. 배선으로 HIGH에
   연결하거나 `setup()`의 맨 앞에 `digitalWrite(PWMA, HIGH);` 등을 추가하세요.
2. **`config.yaml`에서 드라이버 종류를 설정하고**(이 드라이버들은 `IN1_IN2`) 각 모터의 GPIO를
   지정하세요. 바퀴가 반대로 돌거나 멈추지 않으면 그 모터의 `in1`/`in2` 또는 엔코더 `a`/`b`를
   바꾸세요.

[TB6612FNG 연결 예제](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/),
아래 회로도([포럼 #24](https://github.com/makerspet/support/discussions/24)),
[설정 파일 레퍼런스](https://blog.kaia.ai/kaiaai-configuration-file)를 참고하세요. GPIO는 ESP32의
제약 안에서 아무거나 골라도 돼요
([ESP32](https://makerspet.com/blog/esp32-gpio-limitations/),
[ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/)).
이렇게 배선한 L298N은 수정하지 않은 펌웨어와 `config.yaml`로 동작해요
([포럼 #77](https://github.com/makerspet/support/discussions/77)).

![30핀 ESP32에 TB6612FNG 배선. GPIO 번호는 예시예요. 포럼 #24에서.](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### 컨트롤러 내장 BLDC 모터 사용하기(ESC 방식, FG 출력)

5선식 “ESC 방식” BLDC 모터는 드라이버가 내장되어 있어서 외부 ESC가 필요 없어요.
`config.yaml`에서 `motor.driver.type: PWM_CW`와 `motor.encoder.type: FG`로 설정하고, 양쪽의
FG, PWM, CW GPIO를 지정하세요.

- FG는 속도만 알려 주고 방향은 알려 주지 않아요. 방향은 CW/CCW 입력을 따라요.
- PID에는 대략 1000 PPR이 필요해요. FG 신호의 PPR이 낮으면 저속 제어가 불안정해요.

!!! warning
    BLDC 모터의 PWM과 CW 입력은 내부에서 12 V나 24 V로 풀업되어 있을 수 있고, 그러면 ESP32가
    손상돼요. 로직 레벨 변환기를 사용하세요.

### 바퀴 엔코더 대신 IMU(BNO055, MPU6050)를 써도 되나요?

안 돼요. IMU 지원 기능이 내장되어 있지 않고, 모터 PID가 RPM을 제어하려면 엔코더가 필요해요.
오도메트리 없이 지도를 만들고 내비게이션할 수는 있지만(`navigation.yaml`의 옵션), 엔코더 없이는
안 돼요. IMU 데이터 스트리밍은 가능하지만 간단하지 않아요. WiFi/UDP 링크에서 높은 주기의 IMU
패킷 일부가 손실돼요.

## B.4 Arduino IDE: 컴파일과 업로드

### 컴파일할 때 “This code runs on ESP32” 오류가 나요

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

**Tools → Board → ESP32 Arduino**에서 보드를 선택하세요(보통 ESP32 Dev Module). ESP32 Arduino가
목록에 없으면 Espressif ESP32 보드 패키지를 추가하세요(2장과 8장).

### ESP32 보드 패키지는 어떤 버전을 써야 하나요?

**2.0.17**을 사용하세요.

- 2.0.15는 안 돼요. HardwareSerial이 고장 나 있어서 LiDAR 데이터가 들어오지 않아요. 2.0.16 이상을
  사용하세요.
- 3.x도 안 돼요. `ledcAttachPin`과 `ledcSetup`이 없어져서 펌웨어가 컴파일되지 않아요.

### “use of deleted function MotorController()” 또는 “ledcAttachPin was not declared”

Arduino IDE 2.x의 Library Manager가 펌웨어의 MotorController와 PID 라이브러리를 같은 이름의 다른
라이브러리로 몰래 바꿔 버릴 수 있어요. 펌웨어의 라이브러리를 Arduino 라이브러리 폴더에 다시
복사하고 이름을 바꾸세요(예: `MotorController_kaia`).

스케치의 `#include` 줄은 바꾸지 않아도 돼요. Arduino는 폴더 이름이 아니라 헤더 파일로 라이브러리를
찾아요. 아니면 Arduino IDE를 처음부터 다시 설치하고 서드파티 라이브러리는 설치하지 마세요.
펌웨어에 포함된 라이브러리만 사용하세요.

### 업로드할 때 “Failed to connect to ESP32: No serial data received” 오류가 나요

업로드가 `Connecting......`에서 멈춰요.

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

다시 시도하고, `Connecting...`이 나타나자마자 ESP32의 **BOOT** 버튼을 3–5초 동안 눌렀다가 떼세요.
스케치 데이터(SPIFFS) 업로드도 마찬가지예요. BOOT가 전혀 필요 없는 보드도 있어요.

### Ubuntu에서 업로드할 때 “No module named 'serial'” 오류가 나요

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

pyserial을 설치하세요(8장).

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### Arduino IDE가 ESP32의 COM 포트를 찾지 못해요

- ESP32에 전원이 들어와 있고 전원 LED가 켜져 있는지 확인하세요.
- 다른 USB 케이블을 써 보세요. 데이터 선이 없는 **충전 전용** 케이블도 있어요.
- ESP32의 USB-시리얼 칩이 고장 났을 수 있어요. 그 ESP32를 다른 PC에 연결해 보고, 내 PC에는 다른
  ESP32를 연결해 보세요.

### SPIFFS 업로드 실패: “No port specified” 또는 “Could not open COM3”

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

Arduino IDE를 다시 시작하고 재시도하세요.

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- 가장 흔한 원인은 Serial Monitor가 포트를 잡고 있는 거예요. **Serial Monitor를 닫으세요.**
- ESP32가 연결되어 있고 USB 시리얼 포트가 동작하는지 확인하세요.
- 다른 PC나 다른 ESP32로 시도해 보세요.

### SPIFFS 업로드 실패: “SPIFFS_write error(-10010)”

```
SPIFFS_write error(-10010): unknown
error adding file!
```

스케치의 `data` 폴더에 있는 파일 이름이 너무 길어요. 이름은 30자 이하로 하세요.

### SPIFFS 업로드 실패: “This chip is ESP32-S3 not ESP32”

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

Arduino IDE에서 올바른 보드를 선택하세요.

### Arduino IDE 2.x에 SPIFFS 업로드 명령이 보이지 않아요

Arduino IDE 2.x에는 별도의 SPIFFS 업로드 플러그인이 필요해요(2장). 플러그인의 `.arduinoIDE` 폴더
안에 있는 내용을 모두 `C:\Users\<your user name>\.arduinoIDE\plugins\`에 복사하고 IDE를 다시
시작하세요. 그래도 명령이 보이지 않으면 2.x와 함께 Arduino IDE 1.8.19와 그 SPIFFS 플러그인을
설치하세요([포럼 #87](https://github.com/makerspet/support/discussions/87)).

### Ubuntu에서 SPIFFS 업로드가 이유 없이 실패해요

플러그인이 이미지를 만들고, 업로드는 시도하지도 않는 것처럼 보이다가 실패해요.

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

스케치 데이터는 Windows PC에서 업로드하세요. 키트를 만든 분 중 한 분은 Ubuntu 24.04의 Arduino IDE
1.8.19에서 매번 이 문제를 겪었고, Windows의 Arduino IDE 2.x에서는 잘 됐어요
([포럼 #70](https://github.com/makerspet/support/discussions/70)).

### Serial Monitor에 깨진 글자가 나와요

- Serial Monitor를 115200 baud로 설정하세요.
- ESP32의 EN(리셋) 버튼을 누르세요. 펌웨어를 업로드한 직후에는 깨진 글자가 자주 나와요.

### 어떤 ESP32 보드를 지원하나요?

ESP32, ESP32-S3, ESP32-E예요. 펌웨어의
[data 폴더](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data)에 보드마다 맞는 설정
파일이 있어요. 키트의 보드는 기본
[`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)을 사용해요.

!!! warning
    일반 ESP32에 ESP32-S3 설정을 쓰면(또는 그 반대) 보드가 계속 WiFi 설정(AP) 모드로 부팅될 수
    있어요. 설정마다 리셋 버튼 GPIO가 달라서 버튼이 계속 눌린 것처럼 보이기 때문이에요.

## B.5 WiFi와 ROS2 PC 연결

### ESP32 상태 LED가 알려 주는 것

| LED | 의미 |
|---|---|
| 계속 켜짐 | AP 모드: ESP32가 설정용 `KAIA.AI` WiFi 핫스팟을 직접 운영 |
| 1초에 한 번씩 느리게 깜박임 | WiFi에 연결하는 중 |
| 20초에 한 번씩 아주 느리게 깜박임 | WiFi에 연결됨, ROS2 PC에 연결하는 중 |
| 빠르게 깜박임 | ROS2 PC에 연결됨 |

### WiFi 설정 초기화 방법

WiFi 이름과 비밀번호, 또는 PC의 IP 주소를 다시 입력하려면 다음과 같이 하세요.

1. ESP32에 전원을 넣으세요(USB 또는 배터리).
2. ESP32의 리셋(EN) 버튼을 누르세요.
3. 1초 안에 BOOT를 길게 누르세요. LED가 아주 빠르게 깜박여요.
4. LED가 계속 켜질 때까지 BOOT를 누르고 있으세요.
5. BOOT를 떼세요. ESP32가 AP(WiFi 설정) 모드로 다시 시작해요.
6. 휴대폰이나 PC를 `KAIA.AI` WiFi에 연결하고 `http://192.168.4.1`을 열어 설정을 입력한 다음
   **Connect**를 클릭하세요. Connect를 누르면 설정이 저장되고 ESP32가 다시 시작해요. 별도의 저장 버튼은 없어요.

!!! tip
    `KAIA.AI`에 연결된 상태에서 ESP32가 저장한 내용을
    `http://192.168.4.1/network.yaml`(WiFi 설정)과 `http://192.168.4.1/config.yaml`
    (보드 설정)에서 확인할 수 있어요([포럼 #93](https://github.com/makerspet/support/discussions/93)).

### ESP32가 WiFi에 연결되지 않아요

- 입력한 WiFi 이름과 비밀번호를 확인하세요.
- WiFi는 **2.4 GHz**여야 해요. ESP32는 5 GHz를 지원하지 않아요.
- ESP32의 리셋(EN) 버튼을 누르세요. WiFi 설정이 올바르다면 이걸로 해결될 때가 많아요.
- 보드에 맞는 `config.yaml`을 업로드했는지 확인하세요(다음 항목 참고).
- WiFi 설정을 초기화하고(위 참고) 설정을 다시 입력하세요.

### ESP32가 항상 WiFi 설정으로 시작해요: “BOOT button pressed”

ESP32가 WiFi에 전혀 접속하지 않아요. 대신 시작할 때마다 버튼을 건드리지 않았는데도 Serial
Monitor에 BOOT 버튼이 눌렸다고 나오고, ESP32가 `KAIA.AI` 설정용 핫스팟을 시작해요.

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

BOOT 버튼은 거의 확실히 정상이에요. 스케치 데이터에 보드와 맞지 않는 `config.yaml`이 들어 있는
거예요. 펌웨어가 지원하는 보드들은 BOOT 버튼에 서로 다른 GPIO 핀을 사용해요. 다른 보드용 설정은
내 보드가 쓰지 않는 핀을 가리키고, 펌웨어는 그 핀을 버튼이 눌린 상태로 읽어요.

해결하려면 보드에 맞는 설정을 스케치 데이터로 업로드하세요(3장). 키트의 Maker's Pet BDC-30P
드라이버 보드와 Maker's Pet ESP32-E 30핀 모듈이라면 기본
[`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)이에요.

### ESP32가 WiFi에는 연결되지만 ROS2 PC에는 연결되지 않아요

Serial Monitor에 `Connecting to Micro-ROS agent ...`가 `success` 없이 계속 출력돼요.

- `kaiaai/kaiaai:iron` 컨테이너가 실행 중이고, 그 안에서
  `ros2 launch kaiaai_bringup physical.launch.py`를 실행했는지 확인하세요.
- 로봇과 PC가 같은 로컬 WiFi 네트워크에 있는지 확인하세요.
- 카페, 식당, 대학교 WiFi는 기기끼리 통신하지 못하게 막아 두는 경우가 많아요(클라이언트 격리,
  “client isolation”). 휴대폰 핫스팟으로 테스트해 보세요
  ([포럼 #69](https://github.com/makerspet/support/discussions/69)).
- PC의 방화벽이 로컬에서 들어오는 연결을 허용하는지 확인하세요.
- 백신 프로그램을 꺼 보세요. (Avast는 2025년 12월부터 이 포트들을 차단하기 시작했어요.)
- PC의 IP 주소가 바뀌지 않았는지 확인하세요. 바뀌었다면 WiFi 설정을 초기화하고 새 주소를 입력하세요.

- 마지막 수단으로, `docker run` 명령에서 공개 포트를 PC의 IPv4 주소에 바인딩하세요. 로봇에 ping은
  되던 Windows 사용자가 이 방법으로 해결했어요
  ([포럼 #93](https://github.com/makerspet/support/discussions/93)).

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### 잦은 CRC 오류 또는 “message(s) lost”

ROS2 출력에 `RESULT_CRC_ERROR`와 `N message(s) lost` 줄이 자주 나오면(RViz에서 “queue full”로
멈추는 경우 포함) 거의 항상 WiFi 패킷 손실 때문이고, LiDAR 고장이 아니에요.

- 로봇과 PC를 WiFi 공유기 가까이에 두세요.
- 전용 2.4 GHz 네트워크를 사용하고, 로봇이 동작하는 동안에는 동영상 스트리밍, 대용량 다운로드,
  클라우드 동기화(예: OneDrive)처럼 WiFi를 많이 쓰는 작업을 피하세요.
- PC의 CPU나 메모리가 부족하지 않은지, 배터리가 부족하지 않은지 확인하세요.
- ESP32의 PCB 안테나 위아래로 구리나 다른 보드와 몇 cm 거리를 두고, 안테나/USB 쪽 끝이 바깥을
  향하게 하세요. ESP32를 LiDAR와 메인 보드 사이에 끼워 넣지 마세요. 안테나가 보드 가장자리 밖으로
  튀어나온 모듈이 좋아요.
- 로봇 한 대에서만 생긴다면 정상 동작이 확인된 ESP32로 바꿔 보세요. 송신 성능이 나쁜 모듈도 있어요
  ([포럼 #47](https://github.com/makerspet/support/discussions/47)).

### Serial Monitor의 Micro-ROS 오류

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

ESP32의 리셋(EN) 버튼을 누르세요.

## B.6 PC의 Docker와 ROS2

### `docker run`이나 `docker pull` 실패: “error during connect”

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

Docker 엔진이 실행되고 있지 않아요. Docker Desktop을 시작하고 다시 시도하세요.

### `docker run` 실패: “Ports are not available”

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

Windows PC를 재부팅하세요.

### `docker run` 실패: 컨테이너 이름 “/makerspet”이 이미 사용 중

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

지난번 `makerspet` 컨테이너가 아직 실행 중이에요. 중지한 다음 `docker run`을 다시 실행하세요.

```
docker container stop makerspet
```

이런 일을 막으려면 작업을 마칠 때 PowerShell 창을 그냥 닫지 말고 컨테이너의 셸을 모두 종료하세요.

### RViz나 다른 GUI가 시작되지 않아요: “could not connect to display”

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

Windows에서는 GUI를 실행하기 전에 X 서버를 시작하세요. Ubuntu에서는 Windows용이 아니라 Ubuntu용
`docker run` 명령(8장)을 사용했는지 확인하세요.

### X11이 동작하지 않아요: 대신 VNC로 GUI 보기

VNC를 사용하세요(예: Mac에서 XQuartz 대신). 이미지에 TigerVNC와 Xfce가 들어 있어요. 컨테이너와
VNC 서버를 시작한 다음 VNC 뷰어로 `localhost:5901`에 접속하세요.

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### Ctrl-C를 눌러도 ROS2 명령이 끝나지 않아요

컨테이너의 다른 Bash 창에서 `ps -al`로 프로세스 목록을 보고, 멈춘 `ros2`와 `python3` 프로세스를
PID로 `kill`하세요(여기서는 334와 272).

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### Windows WSL2 설치가 실패해요

Microsoft의 [WSL 설치 안내](https://learn.microsoft.com/en-us/windows/wsl/install)와
[WSL 문제 해결 페이지](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting)를 따르세요.
마지막 수단으로 가상 머신에서 Ubuntu를 실행하세요(부록 A). ROS2가 버벅거릴 거예요.

### 컨테이너를 다시 시작해도 바꾼 내용을 유지하려면 어떻게 하나요?

이미지에서 새로 만든 컨테이너에는 이전 컨테이너 안에서 바꾼 내용이 남아 있지 않아요. 실행 중인
컨테이너를 이미지에 커밋하세요. PC 밖에 백업하려면 내 Docker Hub 저장소에 push하세요.

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

Jazzy 이미지라면 `kaiaai/kaiaai:jazzy`를 사용하세요.

!!! warning
    WiFi 접속 정보 같은 비밀 정보가 들어 있는 이미지는 커밋하거나 공개하지 마세요.


### PC 한 대로 로봇 여러 대 실행하기

가장 간단한 방법은 로봇마다 Docker 컨테이너를 하나씩 두고, 각각 다른 `--name`과 호스트 UDP 포트를
주는 거예요. 각 로봇의 WiFi 설정에서 해당 포트를 지정하세요.

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

토픽 네임스페이스를 제대로 나누려면 Turtlebot3 방식으로 `/ros_ws/src/makerspet_mini/config`의
YAML 파일(예: [`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml))을
수정하세요. Jazzy 이미지에서는 컨테이너마다 자체 네트워크를 가지므로 `--ipc=host`가 필요 없어요.

### Raspberry Pi(ARM64)에서 ROS2 쪽 실행하기

Docker 이미지는 x86-64 전용이므로, Raspberry Pi 같은 ARM64 보드에서는 ROS2를 직접 설치하세요.

1. Pi에 Ubuntu 22.04를 설치하세요.
2. [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh)로
   ROS2 Iron을 설치하세요(또는 공식 ROS2 Iron Ubuntu 설치 안내를 따르세요).
3. [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh)로
   Kaia.ai 추가 패키지를 설치하세요.

ROS2 Jazzy라면 Ubuntu 24.04에서
[`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh)와
[`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh)를 사용하세요.

!!! note
    키트의 로봇에는 Raspberry Pi가 들어 있지 않아요. Pi는 PC를 대신할 뿐이에요.

## B.7 LiDAR

LiDAR가 회전하는지, ESP32가 LiDAR 데이터를 받는지, 데이터가 ROS2까지 가는지 순서대로 확인하세요.

### LiDAR가 회전하지 않아요

로봇이 ROS2 PC에 연결되면 LiDAR가 회전하기 시작해야 해요. 회전하지 않으면 다음을 확인하세요.

- LiDAR 배선을 확인하세요.
- 내 모델이 [지원 LiDAR 모델 목록](https://github.com/kaiaai/kaiaai)에 있는지 확인하세요.
- 펌웨어와 ROS2가 모두 내 모델에 맞게 설정되어 있는지 확인하세요(아래 참고). 둘 다 기본값은
  LDROBOT LD14P예요.

### ESP32가 LiDAR 데이터를 받는지 확인하기

LiDAR가 회전하는 상태에서 Serial Monitor의 텔레메트리를 보세요. **LiDAR RPM이 0이면 안 돼요.**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

`LiDAR RPM 0.00`은 ESP32가 LiDAR 데이터를 받지 못한다는 뜻이에요. 배선과 모델 설정을 확인하세요.

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    비슷하게 생긴 모델이라고 꼭 호환되는 건 아니에요. LDROBOT LD14(LD14P가 아님)를 쓴 분은
    `LiDAR RPM 0.00`이 나오고 RViz에 스캔이 보이지 않았는데, LD14P로 바꾸자 해결됐어요
    ([포럼 #62](https://github.com/makerspet/support/discussions/62)).

### LiDAR 데이터가 ROS2까지 오는지 확인하기

RViz를 실행하세요.

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

LiDAR 점이 실시간으로 보여야 해요. 보이지 않으면 ROS2 터미널 출력을 읽어 보세요.

- 출력된 LiDAR 모델(`LDS model ...`)을 확인하세요. 내 모델이 아니면 ROS2 쪽 설정이 잘못된 거예요
  (아래 참고).
- CRC 오류와 “message(s) lost” 줄이 있는지 보세요. 불안정한 WiFi 때문에 생기지만(B.5), ROS2 설정의
  LiDAR 모델이 잘못되어도 생길 수 있어요.

![기대한 LiDAR 모델이 출력돼요. “message(s) lost”는 WiFi 패킷 손실을 뜻해요. 포럼 #25에서.](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### LD14P가 아닌 LiDAR 사용하기

모델을 **두** 곳에서 바꾸세요.

1. **펌웨어.** `config.yaml`의 `lidar:` 섹션에서 내 모델을 뺀 모든 `model:` 줄을 주석 처리하고,
   스케치 데이터를 다시 업로드하세요. 부팅할 때 Serial Monitor에 `LIDAR model`과 내 모델이
   출력돼야 해요.
2. **ROS2.** 컨테이너 안에서 `/ros_ws/src/makerspet_mini/config/telem.yaml`의 `lidar_model`을
   설정하세요(예: `3IROBOTIX-DELTA-2G`). 변경 내용을 유지하려면 컨테이너를 커밋하세요(B.6).

([포럼 #25](https://github.com/makerspet/support/discussions/25).) 배선 가이드(영어):

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![BDC-30P LiDAR 포트에 연결한 Delta-2G. 포럼 #25에서.](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![LDS02RR 커넥터 핀 배치. 포럼 #45에서.](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    Delta-2G의 TX는 3.3 V가 아니라 5 V를 출력해요. TX에 저항(100 Ω–10 kΩ)을 직렬로 넣어도
    돼요([포럼 #25](https://github.com/makerspet/support/discussions/25)).

### LDS02RR용 저렴한 DIY 어댑터

공식 LDS02RR 어댑터의 배송비가 너무 비싸다면,
[LDS02RR-ADPT-V030 회로도](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf)대로
배선한 TB6612FNG로 LiDAR 모터를 구동하세요. 커넥터 위치는 제품 사진(그리고
[포럼 #45](https://github.com/makerspet/support/discussions/45)의 위 핀 배치)에 나와 있으니
하우징을 열지 않아도 돼요. 어댑터의 제조용(CAM/CPL) 파일은 더 이상 공개하지 않아요.

### LiDAR UART에는 ESP32의 어떤 핀을 쓰나요? (ESP32-S3, WROVER)

- **ESP32-S3:** GPIO17(TX)과 GPIO18(RX)의 하드웨어 시리얼 포트 1.
- **ESP32-WROVER:** GPIO16과 GPIO17은 PSRAM용으로 예약되어 있어요. LiDAR TX/RX를 GPIO32/33으로 옮기세요.

LiDAR가 속도에 도달하기 전에 꺼진다면(모터 RPM 오류) `scan_rpm_err_thresh`를 높여 회전 속도가
올라갈 시간을 주세요.

## B.8 지도 작성과 내비게이션

### 먼저 공간을 준비하세요

- LiDAR가 감지하지 못하는 물체는 (예를 들어 골판지로) 가리세요. 검은색(반사하지 않는) 물체와 투명한
  물체, 레이저 평면보다 낮은 물체, 촘촘하지 않은 가는 철망처럼 아주 가는 물체, 거울과 반사가 아주
  심한 물체, 근적외선이 많은 빛(햇빛, 백열전구)을 받는 물체예요.
- 로봇은 두꺼운 카펫이나 높이가 약 5 mm(1/5″)를 넘는 문턱을 넘지 못해요.
- 지도를 만드는 동안에는 주변을 그대로 두세요. 문을 열거나 닫지 마세요.
- 물건을 정리하고 장애물 사이에 공간을 넉넉히 두세요.
- 경사로는 막아 두세요. 경사진 바닥은 LiDAR의 레이저 평면을 기울여 지도를 망가뜨려요.

### “Goal Failed” 오류

로봇이 안전한 경로를 찾지 못한 거예요. 보통 장애물이 서로 너무 가깝기 때문이에요. 로봇은 장애물에
닿지 않더라도 너무 가까이 지나가는 경로는 거부해요.

- 깨끗한 지도인지 확인하세요.
- 장애물을 치우고, 남은 장애물 사이에는 공간을 넉넉히 두세요.

![깨끗한 지도.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

PC가 느려도 내비게이션이 실패할 수 있어요.
`Transform data too old when converting from odom to map` 같은 오류는 오도메트리 처리가 너무
오래 걸렸다는 뜻이에요. 무거운 프로그램을 닫거나 더 빠른 PC를 사용하세요.

속도, 인플레이션 반경(inflation radius, 로봇이 장애물과 유지하는 거리) 등의 설정은 컨테이너의
`/ros_ws/src/makerspet_mini/config/navigation.yaml`에 있어요
([GitHub에서 보기](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml)).
튜닝 방법은 “ROS2 Nav2 tuning”으로 검색해 보세요. 더 좋은 값을 찾으면 포럼에 공유해 주세요.

!!! note
    로봇 크기를 바꿨다면(직접 만든 로봇) 펌웨어 `config.yaml`, URDF, 그리고 필요하면
    `navigation.yaml`에서도 크기를 고치세요
    ([포럼 #60](https://github.com/makerspet/support/discussions/60)).

### 지도가 기울거나 일그러져요

직진할 때도, 회전할 때도 천천히 움직이며 지도를 만드세요. 빠르게 움직이면 SLAM이 지도를 심하게
기울여요. 먼저 `ros2 launch kaiaai_bringup monitor_robot.launch.py`로 센서를 확인한 다음,
텔레옵으로 조종하며 지도를 만드세요. 간단한 방(가운데 장애물 하나)부터 시작하세요.

특히 로봇이 움직일 때 지도가 일그러진다면 엔코더 보정도 확인하세요(다음 항목).

### 지도가 일그러지거나 로봇이 지도 밖으로 벗어나요(엔코더 보정)

실제 바퀴 속도가 명령한 속도와 맞지 않을 가능성이 높아요. 보통 `config.yaml`의 엔코더 PPR(1회전당
펄스 수)이 잘못된 경우예요.

1. 실시간 값을 읽으세요.

        ros2 param get /pet motor.encoder.ppr

    `motor.left.encoder.now`, `motor.right.encoder.now`, `motor.left.rpm.now`,
    `motor.right.rpm.now`, `base.wheel.diameter`, `base.wheel.track`도 유용해요.

2. 바퀴가 정확히 한 바퀴 도는 동안의 엔코더 틱 수를 세고 4로 나누세요. 펌웨어가 쿼드러처 에지를
   위해 설정된 PPR에 4를 곱하므로, 1배 값을 입력하세요.
3. 올바른 PPR과 모터가 실제로 낼 수 있는 Max RPM을 설정하고 스케치 데이터를 다시 업로드하세요.


### 로봇이 직진할 때 스캔이나 지도가 옆으로 밀려요

직진할 때 스캔이나 지도가 로봇과 함께 밀리지만 회전은 정상이라면(그리고 오도메트리가 보정되어
있다면), LiDAR가 URDF 좌표계에 대해 회전된 채로 장착된 거예요. 레이저 조인트의 `rpy`에 해당하는
yaw 오프셋을 더하세요. LiDAR를 180도 돌려 장착했다면 3.14 rad를 더하세요.

### 내비게이션 중 로봇이 너무 느려요

내비게이션 속도는 텔레옵이 아니라 Nav2 컨트롤러가 정해요. `navigation.yaml`의 `controller_server`
섹션, `FollowPath` 아래에서 다음을 바꾸세요.

- `max_vel_x`: 최대 전진 속도(m/s, 기본값 0.22). 가장 중요한 값이에요. 예를 들어 0.30까지 조금씩
  올리고, `max_speed_xy`도 같은 값으로 설정하세요.
- `max_vel_theta`: 최대 회전 속도(rad/s, 기본값 1.0).
- `acc_lim_x`와 `acc_lim_theta`: 목표 속도에 더 빨리 도달하려면 이 값도 올려 보세요(선택).

[`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml)에는
구동계 한계가 `max_lin_vel: 0.4` m/s, `max_ang_vel: 7.72` rad/s로 적혀 있어요(200 RPM 모터를
90%로 낮춘 값). 그러니 `max_vel_x`는 0.4보다 넉넉히 낮게 두세요. 속도가 빠를수록 플래너가 반응할
시간이 줄어드니, 값을 조금씩 올리며 테스트하세요.

수정한 다음에는 내비게이션 launch를 다시 시작하세요. 변경 내용을 유지하려면 실행 중인 이미지의
태그로 컨테이너를 커밋하세요.

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### 로봇에서 덜컥거리는 소리가 나요

부품을 3D 프린팅했다면 캐스터 휠은 슬라이서에서 **Seam Position**을 **Random**으로 설정하세요.
그러지 않으면 심(seam) 때문에 덜컥거릴 수 있어요. 바퀴도 똑같이 설정하세요. 그러지 않으면 로봇이
약간 흔들릴 수 있어요(부록 D).

## B.9 Serial Monitor 출력 예시

### 정상 부팅: WiFi와 ROS2 PC에 연결됨

리셋 후 정상 동작하는 로봇의 출력이에요(부트 ROM 줄은 뺐어요).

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

배터리를 끄고 USB 전원으로 캡처했기 때문에 전압이 약 1 V이고 LiDAR RPM이 0이에요. 배터리를 켜면
배터리 전압과 0이 아닌 LiDAR RPM이 나와야 해요(B.7).

출력이 멈추는 위치를 보면 어디를 확인해야 할지 알 수 있어요.

- `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`에서 멈춤: WiFi 설정 모드예요. `KAIA.AI`에
  연결해 설정하세요(B.5).
- `Connecting to WiFi ...`를 반복: “ESP32가 WiFi에 연결되지 않아요”(B.5)를 참고하세요.
- `Connecting to Micro-ROS agent ...`를 반복: “ESP32가 WiFi에는 연결되지만 ROS2 PC에는 연결되지
  않아요”(B.5)를 참고하세요.

### 펌웨어는 업로드했지만 스케치 데이터가 없어요

키트의 ESP32-E는 다음과 같이 출력해요.

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

스케치 데이터를 업로드하세요(3장).
