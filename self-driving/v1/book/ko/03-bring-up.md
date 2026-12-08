# 3. 펌웨어를 업로드하고 로봇 브링업하기

동영상(영어): [Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

펌웨어와 설정 파일(“스케치 데이터”)을 ESP32에 업로드하고, 로봇을 WiFi에 연결한 다음 PC에서 ROS2
소프트웨어를 시작해요. 마지막에는 키보드로 바퀴를 돌리고 LiDAR 데이터를 실시간으로 확인해요.

조립한 로봇(1장)과 2장에서 설치한 PC 소프트웨어가 필요해요. 30분 정도 잡으세요.

## 펌웨어 업로드하기

이 단계는 Arduino IDE 2.x 기준이에요. IDE 1.8.19를 쓴다면 아래의
[Arduino IDE 1.8.19를 쓰는 경우](#ide1-upload)를 보세요. 메뉴만 달라요.

1. `kaiaai-esp32` 스케치를 여세요. IDE가 라이브러리나 보드 업데이트를 권하면 **LATER**를 클릭하세요.

   ![업데이트 팝업을 닫으세요. 업데이트하지 마세요.](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. 보드의 전원 스위치를 **끈** 상태로 ESP32를 USB로 PC에 연결하세요.

   ![USB 케이블을 ESP32에 꽂으세요.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. 보드 선택 메뉴에서 **DOIT ESP32 DEVKIT V1**과 COM 포트(영상에서는 `COM3`)를 고르세요.

   ![보드와 COM 포트를 고르세요.](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. **Upload**(오른쪽 화살표)를 클릭하세요. 첫 컴파일은 시간이 좀 걸려요.
5. 출력 창에 `Connecting....`이 나오면 **BOOT**를 3–5초 동안 길게 눌러 ESP32를 다운로드 모드로
   전환하세요.

   <div class="pair" markdown="1">
   ![업로드가 연결을 시도하면…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…지금 BOOT를 3–5초 동안 누르세요.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "영상 촬영 이후 바뀐 점"
    BOOT를 누르지 않아도 되는 ESP32 보드도 있어요. 누르지 않고 업로드가 성공하면 괜찮아요.
    `Failed to connect to ESP32: No serial data received`로 실패하면 다시 시도하고
    `Connecting...`이 나오자마자 BOOT를 누르세요.

6. 업로드가 성공했는지 확인하세요. 출력이 `Hash of data verified.`와
   `Hard resetting via RTS pin...`으로 끝나야 해요.

   ![펌웨어 업로드 성공.](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. **Tools → Serial Monitor**(시리얼 모니터)를 **115200 baud**로 열고 ESP32의 **EN**(리셋) 버튼을 누르세요.

   ![ESP32의 리셋(EN) 버튼을 누르세요.](frames/press_esp32_reset.jpg)

8. ESP32가 부팅되고, 예상대로 스케치 데이터를 요청해요.

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![ESP32가 스케치 데이터를 요청해요.](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## 스케치 데이터 업로드하기

스케치 데이터는 로봇의 설정 파일 `config.yaml`과 WiFi 설정 웹 페이지예요. 별도의 플래시
영역(SPIFFS)에 저장되므로 따로 업로드해요.

1. **Serial Monitor를 닫으세요.** 열려 있으면 COM 포트를 점유해 업로드가 실패해요.
2. **Sketch → Show Sketch Folder**를 열고 `data` 폴더로 들어가세요. 펌웨어가 전원을 켤 때 읽는
   `config.yaml`, 다른 하드웨어용 설정 파일들, `favicon.png`, `index.html`이 들어 있어요.

   ![data 폴더.](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. BDC-30P 보드를 쓰는 BLD-120MM-PACK용 설정 파일인 `config_mini_bdc_30p.yaml`을 **제외한** 모든
   `.yaml` 파일을 지우세요. `favicon.png`와 `index.html`은 남겨 두세요.
4. `config_mini_bdc_30p.yaml`의 이름을 `config.yaml`로 바꾸세요. 이 파일이 ESP32 핀, 모터, LiDAR 모델을 설정해요.

   <div class="pair" markdown="1">
   ![BDC-30P 설정 파일만 남기고…](yt:tKfVU1n5TjA@1:44)
   ![…이름을 config.yaml로 바꾸세요.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. 코드 창 안을 클릭하고 **Ctrl+Shift+P**를 누른 다음 `Upload`를 입력하고
   **Upload SPIFFS to Pico/ESP8266/ESP32**를 클릭하세요. `Connecting....`이 나오면 **BOOT**를 3–5초 동안 누르고 있으세요.

   ![Upload SPIFFS to Pico/ESP8266/ESP32를 고르세요.](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   업로드가 성공했는지 확인하세요. IDE에 **SPIFFS upload completed!**가 표시돼요.

   ![스케치 데이터 업로드 완료.](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. `ERROR: No port specified, check IDE menus.`로 바로 실패하면 IDE를 다시 시작하고 다시 시도하세요.
   자주 있는 일이에요.

   ![흔한 SPIFFS 업로드 오류.](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "그래도 스케치 데이터 업로드가 실패하면"
    - `Could not open COM3, the port doesn't exist`: Serial Monitor를 닫고 USB 케이블을 확인한 다음
      다시 시도하세요.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: `data` 안에 이름이 30자를 넘는
      파일이 있어요.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: IDE에서 보드를 잘못 선택했어요.

    자세한 내용은 부록 B를 보세요.

7. SPIFFS Upload 출력 탭을 닫고 Serial Monitor를 다시 연 다음 **EN**을 누르세요. ESP32가
   `config.yaml`을 읽고 WiFi 설정 모드로 들어가요.

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![설정을 읽었어요. WiFi 설정 준비 완료.](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## Arduino IDE 1.8.19를 쓰는 경우 {: #ide1-upload }

IDE 2.x를 쓴다면 이 절은 건너뛰세요. IDE 1.8.19를 쓴다면 위의 두 절 대신 다음 단계를 따르세요.

### 펌웨어 업로드하기

1. `kaiaai-esp32` 스케치를 여세요. IDE가 라이브러리나 보드 업데이트를 권하면 거절하세요.
2. 보드의 전원 스위치를 **끈** 상태로 ESP32를 USB로 PC에 연결하세요.

   ![USB 케이블을 ESP32에 꽂으세요.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. **Tools → Board → ESP32 Arduino → ESP32 Dev Module**을 선택하세요.

   ![ESP32 Dev Module을 고르세요.](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. **Tools → Port**에서 COM 포트를 선택하세요.
5. **Upload**(오른쪽 화살표)를 클릭하세요. 첫 컴파일은 시간이 좀 걸려요.
6. 출력 창에 `Connecting....`이 나오면 **BOOT**를 3–5초 동안 길게 누르세요.

   ![지금 BOOT를 3–5초 동안 누르세요.](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "영상 촬영 이후 바뀐 점"
    BOOT를 누르지 않아도 되는 ESP32 보드도 있어요. 누르지 않고 업로드가 성공하면 괜찮아요.
    `Failed to connect to ESP32: No serial data received`로 실패하면 다시 시도하고
    `Connecting...`이 나오자마자 BOOT를 누르세요.

7. 업로드가 끝날 때까지 기다린 다음 성공했는지 확인하세요. 출력이
   `Hash of data verified.`와 `Hard resetting via RTS pin...`으로 끝나야 해요.

   ![IDE 1.8.19에서 펌웨어를 업로드하는 모습.](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. **Tools → Serial Monitor**(시리얼 모니터)를 열고 전송 속도를 **115200**으로 설정하세요.
9. ESP32의 **EN**(리셋) 버튼을 누르세요.

   ![ESP32의 리셋(EN) 버튼을 누르세요.](frames/press_esp32_reset.jpg)

10. ESP32가 새 펌웨어로 부팅되고 스케치 데이터를 요청하는지 확인하세요.

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![ESP32가 새 펌웨어로 부팅돼요.](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### 스케치 데이터 업로드하기

1. **Serial Monitor를 닫으세요.** 열려 있는 동안에는 COM 포트를 점유해 스케치 데이터 업로드가
   실패해요.
2. **Sketch → Show Sketch Folder**를 열고 `data` 폴더로 들어가세요.
3. `config_mini_bdc_30p.yaml`을 **제외한** 모든 `.yaml` 파일을 지우세요. `favicon.png`와
   `index.html`은 남겨 두세요.
4. `config_mini_bdc_30p.yaml`의 이름을 `config.yaml`로 바꾸세요.

   ![이름을 config.yaml로 바꾸세요.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. **Tools → ESP32 Sketch Data Upload**를 실행하세요.

   ![Tools → ESP32 Sketch Data Upload.](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. 출력 창에 `Connecting....`이 나오면 **BOOT**를 3–5초 동안 길게 누르세요.

   <div class="pair" markdown="1">
   ![출력 창에 Connecting…이 나오면](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…지금 BOOT를 3–5초 동안 누르세요.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. 업로드가 성공했는지 확인하세요. 상태 표시줄에 **SPIFFS Image Uploaded**가 표시되고 출력이
   `Hash of data verified.`와 `Hard resetting via RTS pin...`으로 끝나야 해요.

   ![스케치 데이터 업로드 성공.](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "스케치 데이터 업로드가 실패하면"
    - `Could not open COM3, the port doesn't exist`: Serial Monitor를 닫고 USB 케이블을 확인한 다음
      다시 시도하세요.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: `data` 안에 이름이 30자를 넘는
      파일이 있어요.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: IDE에서 보드를 잘못 선택했어요.

    자세한 내용은 부록 B를 보세요.

8. **Tools → Serial Monitor**를 다시 여세요.
9. ESP32의 **EN**(리셋) 버튼을 누르세요.
10. ESP32가 `config.yaml`을 읽고 WiFi 설정 모드로 들어가는지 확인하세요.

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![ESP32가 부팅되고 config.yaml을 읽어요.](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## 로봇의 WiFi 설정하기

설정(AP) 모드에서 ESP32는 자체 핫스팟 `KAIA.AI`를 만들어요. 여기에 접속한 다음 웹 페이지에서
로봇에게 WiFi 이름과 비밀번호, 그리고 ROS2 소프트웨어가 실행되는 PC의 IP 주소를 알려 주세요.

1. AP 모드에서는 ESP32의 파란색 상태 LED가 **계속 켜져** 있어요.

   ![상태 LED 계속 켜짐: AP 모드.](yt:tKfVU1n5TjA@4:04)

   | 상태 LED | 로봇이 하는 일 |
   |---|---|
   | 계속 켜짐 | AP 모드, WiFi 설정을 기다리는 중 |
   | 느린 깜박임, 1초에 한 번 | WiFi에 연결하는 중 |
   | 아주 느린 깜박임, 20초에 한 번 | WiFi에 연결됨, ROS2 PC에 연결하는 중 |
   | 빠른 깜박임 | ROS2 PC에 연결됨 |

2. PC의 PowerShell이나 `cmd.exe`에서 다음을 실행하세요.

    ```
    ipconfig
    ```

3. VMware 같은 가상 어댑터가 아니라 **Wireless LAN adapter Wi-Fi** 아래의 **IPv4 Address**를
   적어 두세요(영상에서는 `192.168.1.113`).

   ![Wi-Fi 어댑터의 IPv4 Address를 적어 두세요.](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. PC를 공개 네트워크 **KAIA.AI**에 연결하세요.

   ![KAIA.AI에 연결하세요.](yt:tKfVU1n5TjA@4:34)

5. 브라우저에서 `http://192.168.4.1`로 가서 **Kaia.ai Robot Configurator**를 여세요.

   ![Kaia.ai Robot Configurator.](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. **SSID 2.4GHz**에 WiFi 이름을, **WiFi Password**에 비밀번호를 입력하세요.
7. 3단계에서 적어 둔 PC의 IPv4 주소를 **Local PC IPv4**에 입력하고 **Connect**를 클릭하세요.

   ![WiFi와 PC IP를 입력하고 Connect를 클릭하세요.](yt:tKfVU1n5TjA@5:06)

!!! warning "2.4 GHz WiFi만 가능"
    ESP32는 5 GHz를 사용할 수 없어요. 공유기의 네트워크 이름이 따로 나뉘어 있다면 2.4 GHz 쪽을
    입력하세요(영상에서는 `NETGEAR48_5G`가 아니라 `NETGEAR48`).

8. 페이지에 저장된 설정과 함께 **Connecting to WiFi...**가 표시돼요(`dest_port 8888`은 로봇이 PC에
   접속할 때 쓰는 포트예요). 로봇은 설정을 `/network.yaml`에 저장하고 다시 시작해 WiFi에
   접속해요.

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![로봇이 다시 시작해 WiFi에 접속했어요.](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. 다음으로 넘어가기 전에 PC가 원래 WiFi에 다시 연결됐는지 확인하세요.

!!! note "PC의 IP 주소가 바뀌면"
    예를 들어 공유기를 다시 시작한 뒤에는 로봇이 WiFi에 접속해도 PC를 찾지 못해요. 로봇의 WiFi
    설정을 초기화하고(이 장의 끝 참고) 새 주소를 입력하세요.

## PC에서 로봇 소프트웨어 실행하기

1. Docker Desktop이 실행 중인지 확인하세요.

   ![Docker Desktop이 실행 중이어야 해요.](yt:tKfVU1n5TjA@5:30)

2. X 서버가 실행 중인지 확인하세요. X 서버가 로봇 소프트웨어의 창(RViz)을 바탕 화면에 보여 줘요.
   영상에서는 XLaunch로 시작한 VcXsrv를 써요. **Display number**를 `0`으로 설정한 다음
   **Finish**까지 **Next**를 클릭하세요.

   ![XLaunch에서 Display number를 0으로 설정하세요.](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. Windows PowerShell을 열고 로봇 소프트웨어 컨테이너를 시작하세요.

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![kaiaai/kaiaai:iron 컨테이너를 시작하세요.](yt:tKfVU1n5TjA@5:54)

   프롬프트가 `root@6028bbee19de:/ros_ws#`처럼 바뀌어요. 컨테이너 안의 Linux 셸이에요. 로봇은
   8888/udp 포트로 PC와 통신하고, 그래서 `dest_port 8888`이에요.

!!! tip "docker run이 실패하면"
    - `error during connect: ... dockerDesktopLinuxEngine ...`: Docker Desktop을 실행하세요.
    - `Conflict. The container name "/makerspet" is already in use`: 지난번 세션의 컨테이너가 아직
      실행 중이에요. `docker container stop makerspet`을 실행하고 다시 시도하세요. 다음부터는 창을
      닫지 말고 각 셸에서 `exit`로 나가세요.
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`: PC를 재부팅하세요.

## 로봇을 브링업하고 모터 테스트하기

1. Arduino Serial Monitor를 열어 로봇의 메시지를 지켜보세요.
2. 바퀴가 자유롭게 돌도록 로봇을 작은 상자 같은 받침대 위에 올려놓으세요.

   ![바퀴가 공중에 뜬 모습.](yt:tKfVU1n5TjA@6:10)

3. 전원 스위치를 **켜고** **EN**을 누르세요. 로봇이 WiFi에 접속하고 PC에 연결을
   시도해요(`Connecting to Micro-ROS agent 192.168.1.113 ...`). WiFi 연결이 실패하면 **EN**을 다시 누르세요.
4. 컨테이너 셸에서 다음을 실행하세요.

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![실제 로봇용 launch를 실행하세요.](yt:tKfVU1n5TjA@6:26)

5. 로봇이 연결되고, Serial Monitor에 주기적으로 상태가 출력돼요.

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![로봇이 Serial Monitor에 상태를 보고해요.](frames/telem_robot_status.jpg)

6. 이제 상태 LED가 빠르게 깜박여요.

!!! tip "상태 줄 읽는 법"
    `Telem`은 LiDAR 속도, 바퀴 속도, 배터리 전압, WiFi 신호 세기(RSSI)를 보여 줘요. **LiDAR RPM은
    0이면 안 돼요.** 계속 `0.00`이면 LiDAR 전선을 확인하고, `config.yaml`이 LiDAR(기본값 LD14P)와
    맞는지 확인하세요.

!!! update "영상 촬영 이후 바뀐 점: 백신 프로그램"
    백신 프로그램이 로봇과 PC의 연결을 막을 수 있어요. 제 Avast는 2025년 12월부터 이 포트들을 막기
    시작했어요. 로봇이 WiFi에는 접속하는데 PC에 끝내 연결되지 않으면 백신 프로그램을 꺼 보세요.

!!! tip "WiFi에는 연결됐는데 PC에는 연결되지 않나요?"
    `Connecting to Micro-ROS agent ...`가 `success` 없이 반복되면:

    - 컨테이너에서 `physical.launch.py`가 실행 중인지 확인하세요.
    - 로봇과 PC가 같은 네트워크에 있는지, 그 네트워크가 기기끼리의 통신을 막지 않는지(클라이언트
      격리, “client isolation”) 확인하세요. 카페, 식당, 대학 네트워크는 흔히 막아요.
    - PC의 IP 주소가 바뀌지 않았는지 확인하세요.
    - PC가 로컬에서 들어오는 연결을 허용하는지, 백신 프로그램이 막고 있지 않은지 확인하세요(위
      상자 참고).

    자세한 내용은 부록 B를 보세요.

7. Windows Terminal에서 **Alt+Shift+-**를 눌러 창을 가로로 나눠 두 번째 PowerShell 분할 창을
   여세요.
8. 그 안을 클릭하고 실행 중인 컨테이너에서 셸을 하나 더 여세요.

    ```
    docker exec -it makerspet bash
    ```

9. 원격 조종 앱을 실행하세요.

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![컨테이너의 두 번째 셸에서 teleop_keyboard를 실행해요.](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "고급: 명령어 기록"
    컨테이너 셸에서 **위**, **아래** 화살표 키를 누르면 자주 쓰는 로봇 명령어를 하나씩 불러올 수
    있어요. Docker 이미지를 만들 때 bash 기록에 미리 넣어 두었어요.

10. 텔레옵 분할 창을 선택한 상태에서 바퀴를 움직여 보세요.
    - **w**를 여러 번 눌러 최대 속도까지 전진 속도를 높이세요. Serial Monitor에서 바퀴 RPM이
      올라가는 것을 지켜보세요.
    - **x**를 여러 번 눌러 속도를 줄이고 후진하세요.
    - **space**로 멈춘 다음 **d**로 오른쪽으로 제자리 회전하세요.
    - **space**로 멈춘 다음 **a**로 왼쪽으로 제자리 회전하세요.
    - **space**로 멈추세요.

    ![최대 속도로 도는 바퀴.](yt:tKfVU1n5TjA@7:12)

두 바퀴가 모두 올바른 방향으로 돌면 모터는 정상이에요. 바퀴가 돌지 않거나, 반대로 돌거나, 최대
속도로만 돈다면 부록 B를 보세요.

## LiDAR 확인하기

1. 전원을 끄고 USB 케이블을 뽑으세요.
2. **M3 육각 버튼헤드 나사**로 LiDAR를 LiDAR 지지대에 다시 고정하세요.

   ![LiDAR를 다시 고정하세요.](yt:tKfVU1n5TjA@7:48)

3. PowerShell 분할 창 안을 클릭하고 **Alt+Shift+-**를 눌러 나누세요. 분할 창이 엉뚱한 곳에
   열리면 그 창에 `exit`를 입력하고 다시 시도하세요.
4. 컨테이너 셸을 하나 더 열고 LiDAR 시각화를 시작하세요.

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![세 번째 셸이 RViz를 열어요.](yt:tKfVU1n5TjA@8:14)

   빈 RViz 창이 열려요.

5. 로봇을 켜세요. RViz의 흰 점들이 LiDAR가 보는 것이고, 빨간 화살표는 로봇이 향한 방향이에요.

   ![RViz에 표시되는 실시간 LiDAR 스캔.](yt:tKfVU1n5TjA@8:41)

!!! warning "RViz가 열리지 않나요?"
    `could not connect to display host.docker.internal:0.0`은 X 서버가 실행 중이 아니라는
    뜻이에요. X 서버를 시작하고(디스플레이 번호 0) 명령을 다시 실행하세요.

!!! note
    WiFi에서는 가끔 `message(s) lost`와 `RESULT_CRC_ERROR` 줄이 나오는 게 정상이에요. 드물게
    나오게 하려면 로봇의 WiFi 신호를 강하게 하고, 로봇이 동작하는 동안 네트워크를 한가하게 두세요.
    예를 들어 같은 WiFi의 다른 PC나 휴대폰으로 동영상을 스트리밍하지 마세요.

## 종료하기

1. 로봇을 끄세요.
2. 각 셸에서 **Ctrl+C**를 누르세요.
3. 각 셸에 `exit`를 입력하세요. `docker run` 셸에서 나가면 컨테이너가 멈추고, `--rm` 덕분에
   컨테이너가 삭제되어 다음에 같은 이름을 다시 쓸 수 있어요.

다음은 공간의 지도를 만들고 로봇이 장애물을 피해 스스로 주행하게 할 차례예요.

## 로봇의 WiFi 설정 초기화하기

WiFi 네트워크나 PC의 IP 주소를 바꾸려면:

1. ESP32에 전원을 넣으세요(USB 또는 배터리).
2. **EN**을 누르고 1초 안에 **BOOT**를 길게 누르세요. LED가 아주 빠르게 깜박여요.
3. LED가 계속 켜질 때까지 누르고 있으세요.
4. **BOOT**에서 손을 떼세요. ESP32가 AP 모드로 재부팅돼요. 위와 같이 WiFi를 다시 설정하세요.

<div class="pair" markdown="1">
![EN을 누른 다음 BOOT를 길게 누르세요.](yt:tKfVU1n5TjA@9:16)
![BOOT에서 손을 떼면 WiFi 설정 모드예요.](yt:tKfVU1n5TjA@9:24)
</div>

전체 문서와 문제 해결:
[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/)과 부록 B.
