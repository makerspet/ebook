# 8. Ubuntu PC를 사용하는 경우

동영상(영어): [Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

이 장에서는 2장과 3장의 내용을 **Ubuntu 22.04**를 실행하는 PC에서 다시 진행해요. 다른 점은 이래요.
사용자 계정에 시리얼 포트 접근 권한을 주고, ESP32 업로더에 필요한 Python 구성 요소 두 가지를
설치하고, Docker Desktop 대신 Docker Engine을 사용하고, X 서버를 실행하는 대신 X11 디스플레이를
컨테이너와 공유해요. Windows와 같은 단계는 짧게 적고 3장을 참고하도록 했어요.

Docker 이미지 다운로드 시간을 빼고 1시간 정도 걸려요. 조립한 로봇, ESP32용 USB 케이블,
2.4 GHz WiFi 네트워크가 필요해요.

![Ubuntu 22.04에서 소프트웨어 설치와 브링업.](yt:fHPyjVdTNg4@0:21)

## Arduino IDE 1.8.19 설치하기

1. arduino.cc에서 **Software**를 클릭하고 **Legacy IDE (1.8.X)**까지 스크롤한 다음 **Linux 64 bits**용
   **Arduino IDE 1.8.19**를 다운로드하세요. (**Just download**를 누르면 기부를 건너뛰어요.)

   ![64비트 Linux용 Legacy IDE 1.8.19 다운로드.](yt:fHPyjVdTNg4@0:38)

2. 터미널을 여세요. **Apps** 그리드를 클릭하고 `terminal`을 입력한 다음, Terminal 아이콘을 마우스
   오른쪽 버튼으로 클릭하고 **Add to Favorites**를 선택하세요.
3. 압축을 푸세요(**Tab**을 누르면 파일 이름이 자동 완성돼요).

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![Arduino 압축 파일 풀기.](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. 설치 스크립트를 실행하세요. 시스템 전체에 설치하므로 비밀번호를 물어봐요.

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![설치 스크립트가 “done!”으로 끝나요.](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. **Apps**에서 **Arduino IDE**를 즐겨찾기에 추가하고 실행하세요.

## ESP32 툴체인 추가하기

3장과 같아요.

1. **File → Preferences**에서 **Additional Boards Manager URLs**에 다음 주소를 붙여 넣으세요.

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![Espressif 보드 URL 추가.](yt:fHPyjVdTNg4@1:58)

2. **Tools → Board → Boards Manager**에서 **Type**을 **Contributed**로 바꾸고, **esp32 by
   Espressif Systems**를 찾아 **2.0.17**을 선택한 다음 **Install**을 클릭하세요.

   ![esp32 버전 2.0.17 설치.](yt:fHPyjVdTNg4@2:12)

3. **Tools → Board → ESP32 Arduino → ESP32 Dev Module**을 선택하세요.

   ![ESP32 Dev Module 선택.](yt:fHPyjVdTNg4@2:25)

!!! update "영상 촬영 이후 바뀐 점"
    ESP32 보드 패키지는 **2.0.17**을 유지하세요. 2.0.15는 HardwareSerial이 고장 나 있어서 펌웨어는
    컴파일되지만 LiDAR 데이터가 들어오지 않아요. 3.x에서는 펌웨어에 필요한
    `ledcAttachPin`/`ledcSetup`이 없어졌어요.

## 시리얼 포트 접근 권한 얻기와 pyserial 설치하기

Ubuntu에서는 `dialout` 그룹 구성원만 시리얼 포트를 열 수 있고, ESP32 업로더(`esptool.py`)에는
Python 관련 수정 두 가지가 필요해요.

1. 사용자를 `dialout`에 추가하세요(영상에서 `YOUR_USERNAME`은 `ilia`예요).

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. 그룹 구성원 변경이 적용되도록 **PC를 재부팅하세요.**

3. pip와 Python 시리얼 라이브러리를 설치하세요.

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![pyserial 설치 완료.](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   `pyserial-miniterm`과 `pyserial-ports`가 PATH에 없다는 경고는 무시하세요. Arduino IDE는 이
   둘을 사용하지 않아요.

!!! tip "업로드할 때 “No module named 'serial'” 오류가 나는 경우"
    pyserial이 없으면 업로드가 `ModuleNotFoundError: No module named 'serial'`과
    `Error compiling for board ESP32 Dev Module.`로 끝나요. 위의 두 명령을 실행하고 다시 업로드하세요.

## 펌웨어를 다운로드해 스케치북에 복사하기

1. [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)에서 **Releases**를 클릭하고,
   최신 릴리스의 **Assets**를 펼쳐 **Source code (tar.gz)**를 다운로드하세요.

   ![최신 펌웨어 릴리스 다운로드.](yt:fHPyjVdTNg4@3:21)

2. 압축을 풀고 내용물을 스케치북 폴더 `~/Arduino`에 복사하세요. 영상에서는 0.8.4 릴리스를
   사용해요. 다운로드한 파일의 버전 번호를 사용하세요.

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   `ls` 결과에 `kaiaai-esp32`(스케치), `libraries`, `LICENSE`, `README.md`, `tools`가 보여야 해요.
   `tools`에는 **ESP32 Sketch Data Upload**용 **ESP32FS** 플러그인이 들어 있어서, Windows와 달리
   SPIFFS 플러그인을 따로 설치하지 않아도 돼요.

3. ESP32 업로드 도구는 `python`을 호출하지만 Ubuntu 22.04에는 `python3`만 있어요. 링크를 만드세요.

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![펌웨어 복사와 python 링크 생성 완료.](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    `ln: failed to create symbolic link '/usr/bin/python': File exists`가 나오면 링크가 이미
    있다는 뜻이에요(예: `python-is-python3`로 만들어진 경우). 이 단계는 건너뛰세요.

## 펌웨어 업로드하기

1. 새 라이브러리와 ESP32FS를 인식하도록 Arduino IDE를 다시 시작하세요.
2. `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino`를 여세요(**File → Open**).
3. 로봇을 연결하기 **전에** **Tools → Port**에 있는 포트를 확인해 두세요. 제 PC에는 내장 시리얼
   포트인 `/dev/ttyS0`만 있어요.

   ![연결하기 전에는 /dev/ttyS0만 보여요.](yt:fHPyjVdTNg4@4:23)

4. 로봇의 전원 스위치를 **OFF**로 둔 채 ESP32를 연결하세요.
5. **Tools → Port**에서 새로 생긴 포트를 선택하세요. 보통 `/dev/ttyUSB0`이에요.

   ![/dev/ttyUSB0 선택.](yt:fHPyjVdTNg4@4:39)

    !!! tip
        연결하기 전과 후에 `ls /dev/ttyUSB*`를 실행해 봐도 돼요. 새로 생긴 항목이 로봇이에요.

6. **Upload**를 클릭하세요. 출력에 `Connecting....`이 나타나면 **BOOT**를 3–5초 동안 누르고 있으세요.

   ![IDE가 연결하는 동안 BOOT를 3–5초 동안 누르기.](yt:fHPyjVdTNg4@4:50)

## 설정 데이터 업로드하기

스케치의 `data` 폴더에는 보드의 ESP32 핀과 로봇의 속성(베이스와 바퀴 지름, 바퀴 간격, 모터 종류,
엔코더 펄스 등)을 정의하는 YAML 파일이 들어 있어요.

1. **Ctrl+K**(**Sketch → Show Sketch Folder**)를 누르고 `data` 폴더를 여세요.
2. 보드와 로봇에 맞는 YAML 파일만 남기고 나머지 `config*.yaml` 파일은 삭제하세요.
   BLD-120MM-PACK(Mini 바디, BDC-30P 보드)이라면 `config_mini_bdc_30p.yaml`을 남기세요.

   ![config_mini_bdc_30p.yaml 남기기.](yt:fHPyjVdTNg4@5:12)

3. 파일 이름을 `config.yaml`로 바꾸세요.

   ![이름을 config.yaml로 변경.](yt:fHPyjVdTNg4@5:22)

4. ESP32를 뽑았다가 다시 연결하세요.
5. **Tools → ESP32 Sketch Data Upload**를 선택하고, 연결하는 동안 **BOOT**를 3–5초 동안 누르고 있으세요.

   ![Tools → ESP32 Sketch Data Upload.](yt:fHPyjVdTNg4@5:41)

6. 업로드가 끝나면 ESP32를 뽑았다가 다시 연결하세요.

!!! update "Ubuntu에서 SPIFFS 업로드가 실패하는 경우"
    Ubuntu용 SPIFFS 플러그인이 이미지를 만든 다음(`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`)
    업로드를 시도하지도 않고 `SPIFFS Upload failed!`를 출력할 때가 있어요. 그렇다면 데이터는
    Windows PC에서 한 번 업로드하고(3장), 이후에는 계속 Ubuntu를 사용하세요.

## 로봇의 WiFi 설정하기

1. **Tools → Serial Monitor**를 **115200** baud로 여세요. 펌웨어 버전,
   `SPIFFS mounted successfully`, `/config.yaml found; loaded OK`,
   `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`이 보여야 해요.
2. PC의 IP 주소를 복사하세요(대문자 `I`에 주의하세요).

    ```bash
    hostname -I
    ```

   ![WiFi 설정 준비 완료(위), PC의 IP 주소(아래).](yt:fHPyjVdTNg4@6:21)

    !!! note
        주소가 여러 개 나오면(하나는 Docker의 주소일 수 있어요) `192.168.1.x`처럼 집 네트워크의
        주소를 사용하세요.

3. PC를 **KAIA.AI** WiFi 네트워크에 연결하세요.
4. 브라우저에서 `http://192.168.4.1`을 열고 2.4 GHz 네트워크의 **SSID 2.4GHz**와 **WiFi Password**를
   입력한 다음, **Local PC IPv4**에 PC의 IP를 붙여 넣고 **Connect**를 클릭하세요.

   ![Kaia.ai Robot Configurator 페이지.](yt:fHPyjVdTNg4@6:51)

5. PC를 다시 집 WiFi에 연결하세요.
6. Serial Monitor에 `Connecting to WiFi ...`가 출력돼요. 여기서 멈춰 있으면 **EN**(리셋)을
   누르세요. 연결되면 `/network.yaml`을 읽고 보드와 LiDAR 모델을 출력한 다음, PC의 IP와 함께
   `Connecting to Micro-ROS agent 192.168.1.139 ...`를 반복해서 출력해요. 아직 ROS2가 실행되지
   않았으니 정상이에요.

   ![로봇이 WiFi 네트워크에 접속해요.](yt:fHPyjVdTNg4@7:28)

## Docker Engine 설치하기

1. Docker의 [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/) 페이지를 여세요.
2. **Install using the apt repository**에서 1단계(*Set up Docker's apt repository*)를 복사해
   터미널에서 실행하세요. 내용이 업데이트되므로 Docker 페이지에서 직접 복사하세요.

   ![Docker 페이지에서 1단계 복사.](yt:fHPyjVdTNg4@7:51)

3. 2단계(*Install the Docker packages*)를 실행하세요. 영상을 찍을 때는 다음과 같았어요.

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![Docker 패키지 설치.](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. 테스트해 보세요. **Hello from Docker!**가 보여야 해요.

    ```bash
    sudo docker run hello-world
    ```

   ![Docker 설치 완료.](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    여기서 모든 `docker` 명령은 `sudo`로 시작해요. `sudo` 없이 쓰려면 Docker의
    [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/)를 참고하세요.

## 로봇 소프트웨어 이미지 다운로드하기

1. [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)의 **Launch ROS2/Kaia.ai
   (Docker only)** 부분을 열어 두세요. 그곳의 `# Ubuntu` 줄이 아래 명령이에요.
2. 이미지를 받으세요(몇 GB예요).

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![kaiaai/kaiaai:iron 받기.](yt:fHPyjVdTNg4@8:54)

## Terminator 설치하기

**Terminator**는 창 하나를 필요한 셸 3–4개로 나눠 줘요.

1. 설치하세요.

    ```bash
    sudo apt install terminator
    ```

   ![Terminator 설치.](yt:fHPyjVdTNg4@9:13)

2. **Terminator**를 즐겨찾기에 추가하고 실행하세요.
3. **Ctrl+Shift+O**를 누르거나 마우스 오른쪽 버튼을 클릭해 **Split Horizontally**를 선택하면 분할
   창 2개로 나뉘어요.

   ![Ctrl+Shift+O로 창 나누기.](yt:fHPyjVdTNg4@9:37)

## 로봇 소프트웨어 실행하기

1. **위쪽** 분할 창에서 컨테이너를 시작하세요(3장의 `docker run`의 Ubuntu 버전이에요).

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   Windows와 비교하면 다음과 같아요.

   - `-v ~/maps:/root/maps`는 지도를 `c:\maps` 대신 `~/maps`에 저장해요.
   - `-p 8888:8888/udp`는 로봇의 micro-ROS agent 포트이고, `-p 4430:4430/tcp`는 Windows와 같은
     추가 포트예요.
   - `-e DISPLAY`, `-e QT_X11_NO_MITSHM=1`, 그리고 `/tmp/.X11-unix`와 `${XAUTHORITY}` 볼륨 덕분에
     RViz가 데스크톱에 바로 그려지므로 X 서버가 필요 없어요.

2. **아래쪽** 분할 창에서 컨테이너의 두 번째 셸을 여세요.

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![두 분할 창 모두 컨테이너 프롬프트 root@...:/ros_ws#에 있어요.](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## 로봇 브링업하기

여기부터는 모두 3장과 같아요.

1. 위쪽 분할 창에서 브링업을 시작하세요.

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![micro-ROS agent가 8888번 포트에서 시작돼요.](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. USB 케이블을 뽑고, LiDAR를 떼어 냈다면 다시 장착한 다음 로봇 전원을 **ON**으로 켜세요.

3. 로봇이 연결되면 위쪽 분할 창에 텔레메트리가 출력되고 LiDAR가 회전해요.

   ![로봇이 연결되면 LiDAR가 회전해요.](yt:fHPyjVdTNg4@10:41)

    !!! note
        가끔 나오는 `1 message(s) lost`와 `RESULT_CRC_ERROR` 줄은 WiFi 패킷이 손실된 것으로,
        문제없어요. 계속 쏟아지거나 RViz가 멈추면 부록 B의 “잦은 CRC 오류” 항목을 참고하세요.

4. 아래쪽 분할 창에서 키보드 원격 조종을 시작하세요.

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   **w**는 전진, **x**는 후진, **a**와 **d**는 좌회전과 우회전, **space**는 정지예요.

   ![아래쪽 분할 창의 텔레옵.](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## 로봇 시각화하기

1. 위쪽 분할 창을 마우스 오른쪽 버튼으로 클릭하고 **Split Horizontally**를 선택한 다음, 컨테이너
   셸을 하나 더 여세요.

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. 시각화를 실행하세요.

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![분할 창 3개: 브링업, 모니터, 텔레옵.](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. RViz에 LiDAR 스캔과 빨간색 방향 화살표가 보여요. 텔레옵 분할 창에서 로봇을 조종하면서 스캔이 움직이는 것을 지켜보세요.

   ![d, a, space로 조종하는 동안의 RViz.](yt:fHPyjVdTNg4@11:44)

## 종료하기

1. RViz를 닫으세요.
2. 각 분할 창에서 **Ctrl+C**를 누르세요.
3. 위쪽 분할 창에 `exit`를 입력하세요. `--rm` 옵션 때문에 컨테이너가 삭제되고 다른 셸도 종료돼요.
   Terminator를 닫으세요.

   ![각 분할 창에서 Ctrl+C, 그다음 위쪽 분할 창에서 exit.](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

다음부터는 컨테이너를 시작하고 `physical.launch.py`를 실행한 다음 로봇을 켜기만 하면 돼요. 이후
장에서 Windows용 `docker run`이 나오면 이 장의 `sudo docker run`을 사용하세요.

!!! tip "Ubuntu에서 지도 작성하기"
    컨테이너의 `/root/maps`에 저장한 지도는 PC의 `~/maps`에 생겨요. 시뮬레이션에서는
    `-p 4430:4430/tcp`를 빼세요.

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## 다른 방법

**Docker 없이 ROS2 사용하기.** Ubuntu 22.04에서는
[github.com/kaiaai/install](https://github.com/kaiaai/install)의 스크립트 두 개로 ROS2 Iron과
Kaia.ai 패키지를 설치할 수 있어요. 일반 사용자로 실행하세요. `sudo`가 필요할 때 비밀번호를 물어봐요.

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

이 장에서 `sudo docker exec -it makerspet bash`를 실행하는 곳에서는 대신 일반 터미널을 여세요.

**ROS2 Jazzy.** Jazzy 이미지 `kaiaai/kaiaai:jazzy`는 Linux에서 `start_jazzy.sh`로 시작해요.

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

Docker 없이 Ubuntu 24.04에서 사용하려면 다음과 같이 하세요.

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "Jazzy 이미지: --net=host를 쓸 때는 항상 --ipc=host를 추가하세요"
    Jazzy 이미지는 ROS2 메시지를 공유 메모리로 주고받고, `start_jazzy.sh`는 `--net=host`를
    사용해요. 직접 `--net=host`로 `docker run`을 실행할 때는 `--ipc=host`를 추가하세요. 이 옵션이
    없으면 컨테이너 밖의 ROS2 노드(PC나 다른 `--net=host` 컨테이너)가 토픽은 볼 수 있지만 메시지를
    받지 못해요. 컨테이너 안의 노드와 로봇은 어느 쪽이든 동작해요.

**Raspberry Pi와 다른 ARM64 보드.** Docker 이미지는 x86-64 전용이에요. Pi에 Ubuntu 22.04를
설치하고 위의 Iron 스크립트 두 개를 실행하세요(또는 공식 ROS2 Iron Ubuntu .deb 설치 안내를
따르세요). Jazzy라면 Ubuntu 24.04와 Jazzy 스크립트 두 개를 사용하세요.

**Windows의 가상 머신에서 Ubuntu 사용하기.** WSL2가 동작하지 않으면 Ubuntu 22.04 VM에서 이 장을
따라 할 수 있어요. 하지만 권장하지 않아요. 제 경험으로는 VM에서는 ROS2가 버벅거려요. 펌웨어는
Windows에서 업로드하고(3장) VM에서는 ROS2만 실행하는 방법도 있어요.
