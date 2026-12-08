# 부록 A. Windows 가상 머신에서 Ubuntu 실행하기

동영상(영어): [How to set up Ubuntu 22.04 on a Windows PC - using a virtual machine](https://youtu.be/q9uG86FcqVA)
{: .video-link }

!!! note "WSL2를 설치할 수 없을 때만 사용하세요"
    이 방법은 권장하지 않아요. 제 경험으로는 가상 머신에서는 ROS2가 버벅거려요. 가능하면 WSL2를
    사용하세요.

여기서는 개인 용도로 무료인 VMware Workstation Player로 가상 머신(VM)을 만들고 그 안에 Ubuntu
22.04를 설치해요. 그다음 8장을 따라 하면서 모든 명령을 VM 안에서 실행하세요. Arduino IDE는 VM에
설치하지 않고 Windows(2장)에 그대로 두어도 돼요.

디스크 여유 공간이 50 GB 정도 필요하고, VM에 최소 4 GB를 줄 수 있을 만큼 RAM이 있어야 해요.
PC에 16 GB가 있으면 넉넉해요.

## VMware Workstation Player 설치하기

1. Windows용 VMware Workstation 설치 파일을 다운로드하세요. 이제 개인, 교육, 상업 용도 모두 무료이고
   라이선스 키도 필요 없어요. 영상에서는 VMware Player 17.6.3을 사용해요.

    !!! tip "다운로드할 곳"
        저는 TechSpot에서 다운로드했을 때 문제가 없었어요(“VMware Workstation TechSpot”으로
        검색하세요). Broadcom에서 직접 다운로드할 수도 있지만 Broadcom 계정이 필요하고, 제 경험으로는
        번거로워요.

2. 설치 파일을 실행하고 라이선스 계약에 동의한 다음 **Next**를 클릭하세요.
3. **Custom Setup**에서 기본 폴더(`C:\Program Files (x86)\VMware\VMware Player\`)와
   **Add VMware Workstation console tools into system PATH** 체크박스를 그대로 두세요.
   **Next**를 클릭하세요.

    ![Custom Setup 페이지.](yt:q9uG86FcqVA@0:36#crop=0.33,0.26,0.34,0.47)

4. **User Experience Settings**에서 업데이트와 Customer Experience 옵션을 고르고 **Next**를 클릭하세요.

5. 바로 가기는 그대로 두고 **Next**, 그다음 **Install**을 클릭하세요.

## Ubuntu 22.04 다운로드하기

1. VMware가 설치되는 동안 “Ubuntu 22.04 download”를 검색해 `releases.ubuntu.com/jammy/`로
   가세요(녹화 당시 22.04.5 LTS).
2. **Desktop image**에서 **64-bit PC (AMD64) desktop image**를 클릭하세요. `.iso` 파일은 몇 GB예요.

![64비트 데스크톱 이미지 다운로드.](yt:q9uG86FcqVA@0:59)

!!! tip
    최신 릴리스가 아니라 22.04를 다운로드하세요. 로봇의 ROS2 소프트웨어는 22.04에 맞춰져 있어요.

## 가상 머신 만들기

1. VMware Workstation Player를 실행하고 **Create a New Virtual Machine**을 클릭하세요.

2. **Installer disc image file (iso)**를 선택하고 **Browse...**를 클릭해 Ubuntu `.iso`를 고르세요.
   VMware가 “Ubuntu 64-bit 22.04.5”를 감지하고 Easy Install을 사용해요. **Next**를 클릭하세요.

    ![다운로드한 Ubuntu 이미지 선택.](yt:q9uG86FcqVA@1:16#crop=0.175,0.24,0.27,0.5)

3. 전체 이름, Ubuntu 사용자 이름, 비밀번호를 입력하고 **Next**를 클릭하세요.

    ![Easy Install Information.](yt:q9uG86FcqVA@1:25#crop=0.175,0.24,0.27,0.5)

4. VM 이름을 정하고(예: `Ubuntu 22.04`) **Location**을 OneDrive 밖으로 지정하세요(예:
   `C:\Users\<you>\VM\Ubuntu 22.04`). **Next**를 클릭하세요.

    ![VM 이름을 정하고 OneDrive 밖에 저장하기.](yt:q9uG86FcqVA@1:40#crop=0.175,0.24,0.27,0.5)

    !!! warning "VM 파일을 OneDrive에 두지 마세요"
        기본 위치는 `...\OneDrive\Documents\Virtual Machines\`예요. 그러면 OneDrive가 계속 바뀌는
        거대한 VM 파일을 끊임없이 백업해서 PC와 네트워크가 느려져요.

5. **Specify Disk Capacity**에서 저는 **Maximum disk size**를 권장값 20 GB 대신 `50` GB로 정하고
   **Store virtual disk as a single file**을 선택해요. 파일은 필요한 만큼 커져요. **Next**를 클릭하세요.

    ![50 GB 디스크, 단일 파일.](yt:q9uG86FcqVA@1:46#crop=0.175,0.24,0.27,0.5)

6. **Ready to Create Virtual Machine**에서 **Customize Hardware...**를 클릭하세요.
7. **Memory**와 **Processors**를 설정하세요. 제 PC는 16 GB에 8코어라서 VM에 8 GB(8192 MB)와 4코어를
   줘요. 최소 4 GB는 주세요. **Close**를 클릭하세요.

    ![메모리 8 GB와 프로세서 코어 4개.](yt:q9uG86FcqVA@1:58#crop=0.075,0.08,0.47,0.83)

8. **Power on this virtual machine after creation**을 체크한 채로 두고 **Finish**를 클릭하세요.

    ![요약: 디스크 50 GB, 메모리 8192 MB, CPU 코어 4개.](yt:q9uG86FcqVA@2:01#crop=0.175,0.24,0.27,0.5)

## VM에 Ubuntu 설치하기

VM이 부팅되면 Ubuntu 설치 프로그램이 시작돼요.

1. 키보드 레이아웃을 고르고 **Continue**를 클릭하세요.
2. 설치 프로그램의 안내를 따르세요. 기본값으로 충분해요. 설치 프로그램이 지우는 디스크는 Windows
   드라이브가 아니라 VM의 가상 디스크예요.
3. **Installation Complete**가 나타나면 **Restart Now**를 클릭하고 로그인하세요.

!!! warning
    Ubuntu가 24.04로 업그레이드하라고 하면 거절하세요. 이 책의 로봇 소프트웨어는 22.04가 필요해요.

## 불필요한 하드웨어 제거와 네트워크 설정하기

1. VM을 종료하세요. 시스템 메뉴(오른쪽 위) > **Power Off / Log Out** > **Power Off...**.
2. VMware에 **Removable Devices** 안내가 나오면 **OK**를 클릭하세요. USB 장치는 Windows와 VM 중
   한쪽에만 연결되고, 양쪽에 동시에 연결되지는 않아요.

3. VMware Workstation Player에서 `Ubuntu 22.04` VM을 마우스 오른쪽 버튼으로 클릭하고
   **Settings...**를 선택하세요.

    ![VM 설정 열기.](yt:q9uG86FcqVA@4:30#crop=0.045,0.085,0.46,0.7)

4. Easy Install이 남긴 항목을 선택해 **Remove**하세요. **CD/DVD (SATA)** 드라이브 두 개(Ubuntu
   `.iso`와 `autoinst.iso`)와 **Floppy**(`autoinst.flp`)예요.

    ![CD/DVD 드라이브와 플로피 제거.](yt:q9uG86FcqVA@4:42#crop=0.04,0.01,0.48,0.85)

5. 로컬 네트워크에서 VM에 접근할 수 있도록 **Network Adapter**를 선택하고 **Network connection**을
   **NAT**에서 **Bridged: Connected directly to the physical network**로 바꾸세요.
   **Replicate physical network connection state**는 체크한 채로 두세요.

    ![네트워크 연결을 Bridged로 설정.](yt:q9uG86FcqVA@4:52#crop=0.04,0.01,0.48,0.85)

    !!! tip "왜 브리지 모드인가요?"
        NAT에서는 VM이 PC의 IP 주소 뒤에 숨어요. 브리지 모드에서는 VM이 별도의 컴퓨터처럼 네트워크에서
        자기 주소를 받아요.

6. **Configure Adapters**를 클릭하고 사용하는 물리 어댑터만 체크하세요. 제 PC는 Wi-Fi를 사용하므로
   **Realtek 8822CE Wireless LAN 802.11ac PCI-E NIC**만 남겨요. 어댑터 이름은 PC마다 달라요.
   **OK**를 클릭하세요.

    ![Wi-Fi 어댑터에만 브리지 연결.](yt:q9uG86FcqVA@5:02#crop=0.045,0.045,0.2,0.29)

7. **OK**를 클릭하고 VM을 실행하세요.

## 로봇 소프트웨어 설치와 USB 장치 연결하기

8장을 따라 Arduino, Docker, ROS2를 설치하세요. 모든 명령은 VM 안에서 실행해요.

로봇의 ESP32 보드 같은 USB 장치를 연결하면 VMware가 Windows(호스트)와 VM 중 어디에 연결할지 물어봐요.

![ESP32의 CP2102 USB-UART 브리지를 호스트나 VM에 연결.](yt:q9uG86FcqVA@5:26#crop=0.355,0.365,0.29,0.28)

- Arduino IDE를 Windows에서 실행한다면 **Connect to the host**를 선택하세요.
- Arduino IDE를 VM에서 실행한다면 **Connect to a virtual machine**(`Ubuntu 22.04`)을 선택하세요.

확실해지기 전까지는 **Remember my choice and do not ask again**을 체크하지 마세요.
