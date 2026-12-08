# 2. Windows PC에 소프트웨어 설치하기

동영상(영어): [Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

이 장은 두 부분으로 나뉘어요. 먼저 ESP32 툴체인과 로봇 펌웨어가 포함된 Arduino IDE를 설치하고
펌웨어가 컴파일되는지 확인해요. 다음으로 로봇을 제어하는 PC 쪽을 설치해요. ROS2는 Linux에서
실행되므로 WSL2, Docker Desktop, X 서버(Linux GUI 프로그램을 보기 위해), PowerShell을 설치한 다음
로봇 소프트웨어 이미지를 내려받아요.

RAM이 8 GB 이상이고 인터넷에 연결된 Windows 10(또는 이후 버전) PC가 필요해요. 로봇은 아직 필요
없어요. 내려받을 파일이 크고 재부팅도 두어 번 해야 해요.

!!! note
    Ubuntu Linux라면 대신 8장으로 넘어가세요. 시뮬레이션만 할 거라면(6장) Arduino 부분은 건너뛰고
    WSL2, Docker Desktop, X 서버, PowerShell을 설치한 다음 Docker 이미지를 내려받으세요.

!!! tip "어떤 Arduino IDE를 쓸까요?"
    Arduino IDE 2.x와 1.8.19 모두 동작해요. 저는 **1.8.19**를 추천해요. 오래 검증됐고 개발이 멈춰
    있어서 갑자기 바뀌지 않거든요. 반면 2.x는 저를 몇 번 골치 아프게 했어요. 이 장은 2.x를 먼저
    다루고, 그다음 [1.8.19](#if-you-prefer-arduino-ide-1-8-19)를 다뤄요.

## Arduino IDE 2 설치하기

1. arduino.cc에서 **Software**를 열고 **Arduino IDE 2.x** 아래의 첫 번째 **Windows** 항목(Win 10
   and newer, 64 bits)을 내려받으세요. 영상에서는 Arduino IDE 2.3.4를 썼어요.
   ![Arduino IDE 2 다운로드 항목.](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. 설치 프로그램을 실행해 기본 설정 그대로 설치하고 IDE를 실행하세요. Windows 방화벽이 물으면
   **Allow**(허용)를 클릭하세요.

## Espressif ESP32 툴체인 추가하기

로봇의 두뇌는 ESP32이므로 IDE에 Espressif의 ESP32 컴파일러와 SDK가 필요해요.

1. **File → Preferences**로 가세요. **Additional boards manager URLs**에 다음 URL을 붙여 넣고
   **OK**를 클릭하세요.

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences: Espressif URL을 붙여 넣고 OK를 클릭하세요.](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. **Tools → Board → Boards Manager**로 가세요.
3. `Espressif`를 검색하세요. **esp32 by Espressif Systems**에서 최신 버전이 아닌 **2.0.17** 버전을
   선택하고 **INSTALL**을 클릭하세요. 그다음 IDE를 닫으세요.
   ![2.0.17 버전을 선택하세요.](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "영상 촬영 이후 바뀐 점"
    ESP32 보드 패키지는 **2.0.17**을 유지하세요.

    - **2.0.15**는 안 돼요. HardwareSerial에 버그가 있어 펌웨어는 컴파일되지만 LiDAR가 데이터를
      보내지 않아요. 2.0.16 이상은 동작하고, 2.0.17을 추천해요.
    - **3.x**도 안 돼요. 펌웨어가 쓰는 `ledcAttachPin`/`ledcSetup`이 제거됐어요.

## 로봇 펌웨어 프로젝트 내려받기 {: #download-the-robot-firmware-project }

1. [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)로 가서 **Releases**를
   클릭하세요.
   ![kaiaai/firmware 저장소. Releases는 오른쪽에 있어요.](yt:IOQBNl0O_tI@1:34)
2. 최신 릴리스에서 **Assets**를 펼치고 **Source code (zip)**을 내려받으세요.
   ![Source code (zip)을 내려받으세요.](yt:IOQBNl0O_tI@1:38)
3. ZIP 파일(이 글을 쓰는 시점에는 `firmware-0.8.6.zip`)을 열고 그 안의 `firmware-*` 폴더로 들어가세요.
   `.arduinoIDE`, `kaiaai-esp32`, `libraries`, `tools`와 파일 몇 개가 들어 있어요.
   ![firmware-* 폴더 안.](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. 그 폴더 안의 **모든 것**을 Arduino 스케치 폴더(보통 `Documents\Arduino`)에 복사하세요. 그러면
   펌웨어 프로젝트와, 펌웨어에 필요한 라이브러리의 테스트된 버전이 설치돼요.
   ![모든 것을 스케치 폴더에 복사하세요.](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    스케치 폴더는 **File → Preferences**의 **Sketchbook location**에 표시돼요. OneDrive를 쓴다면
    영상처럼 OneDrive 아래에 있을 수 있어요.

## Arduino IDE 플러그인 설치하기

`arduino-spiffs-upload` 플러그인은 나중에 로봇의 설정 파일을 ESP32에 업로드해요.

1. ZIP 파일에서 `.arduinoIDE`, 그다음 `plugins`로 들어가세요.
2. 그 안의 모든 것을 Arduino IDE 플러그인 폴더에 복사하세요. 폴더가 없으면 만드세요.

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    `YourUserName`은 Windows 사용자 이름으로 바꾸세요.

    ![arduino-spiffs-upload-1.1.5.vsix를 .arduinoIDE\plugins 폴더에 복사하세요.](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## 펌웨어 컴파일하기

1. Arduino IDE를 실행하세요. 라이브러리나 보드 업데이트를 권하면 **LATER**를 클릭하세요. 새 버전은
   컴파일을 깨뜨릴 수 있어요.
   ![업데이트 권유에는 LATER를 클릭하세요.](yt:IOQBNl0O_tI@2:20)
2. **File → Open**으로 가서 스케치 폴더의 `kaiaai-esp32` 스케치를 여세요.
3. 보드 선택 메뉴를 클릭하고 **Select other board and port**를 고른 다음 `doit`을 검색해
   **DOIT ESP32 DEVKIT V1**을 선택하고 **OK**를 클릭하세요. 컴파일에는 포트가 필요 없어요.
   ![DOIT ESP32 DEVKIT V1을 선택하세요.](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. **Verify**(체크 표시)를 클릭하세요. 컴파일에는 몇 분이 걸릴 수 있고, 오류 없이 메모리 사용량
   요약으로 끝나야 해요.
   ![펌웨어가 컴파일됐어요.](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "영상 촬영 이후 바뀐 점"
    Arduino IDE 2.x의 Library Manager가 함께 들어 있는 `MotorController`와 `PID` 라이브러리를
    다른 저자의 같은 이름 라이브러리로 몰래 바꿔 버릴 수 있어요. 그러면
    `use of deleted function MotorController()`나 `ledcAttachPin was not declared` 같은 오류가
    나요. `Documents\Arduino\libraries`에 있는 kaiaai 라이브러리의 이름을 바꿔(예:
    `MotorController_kaia`) 이를 막으세요.

!!! tip "컴파일 오류: `#error This code runs on ESP32`"
    ESP32 보드가 선택되지 않았어요. 3단계처럼 선택하세요. ESP32 보드가 목록에 없으면 먼저 Espressif
    툴체인을 추가하세요.

## Arduino IDE 1.8.19를 쓰고 싶다면 {: #if-you-prefer-arduino-ide-1-8-19 }

IDE 2 대신 이 방법을 쓰세요. 아니라면 [Windows WSL2 설치하기](#install-windows-wsl2)로 넘어가세요.

1. arduino.cc의 **Software**에서 **Legacy IDE (1.8.X)** 아래의 Windows용(Win 7 and newer)
   **Arduino IDE 1.8.19**를 내려받으세요. 설치하고 실행하세요.
   ![Legacy IDE 섹션의 Arduino IDE 1.8.19.](yt:IOQBNl0O_tI@2:56)
2. **File → Preferences**에서 같은 Espressif URL을 **Additional Boards Manager URLs**에 붙여
   넣으세요. **Tools → Board → Boards Manager**에서 `esp32`를 검색하고 **esp32 by Espressif
   Systems**의 **2.0.17** 버전을 선택한 다음 **Install**을 클릭하세요.

<div class="pair" markdown="1">
![IDE 1.8.19의 File → Preferences.](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager: esp32 2.0.17.](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. [로봇 펌웨어 프로젝트 내려받기](#download-the-robot-firmware-project)에서처럼 펌웨어 프로젝트를
   `Documents\Arduino`에 복사하세요. IDE 1.8.19에서는 복사한 `tools` 폴더가
   **Tools → ESP32 Sketch Data Upload** 메뉴를 추가하므로 플러그인 단계는 건너뛰세요.
4. **File → Open**으로 가서 `Documents\Arduino\kaiaai-esp32`를 여세요.
5. **Tools → Board → ESP32 Arduino**로 가서 **ESP32 Dev Module**을 선택하세요.
   ![ESP32 Dev Module을 선택하세요.](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. **Verify**를 클릭하세요. 몇 분이 걸릴 수 있고, 오류 없이 끝나야 해요.
   ![Arduino IDE 1.8.19에서 컴파일하는 모습.](yt:IOQBNl0O_tI@4:16)

## Windows WSL2 설치하기 {: #install-windows-wsl2 }

로봇을 제어하는 소프트웨어인 ROS2는 Linux에서 실행돼요. WSL2(Windows Subsystem for Linux)는
Windows PC에서 Linux를 실행해 줘요.

1. **Start**(시작)를 클릭하고 `cmd`를 입력한 다음 **Command Prompt**에서 **Run as administrator**(관리자 권한으로 실행)를 고르세요.
   ![명령 프롬프트를 관리자 권한으로 실행하세요.](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. 다음 명령을 실행하고 성공했다는 메시지가 나올 때까지 기다리세요.

    ```
    wsl --install --no-distribution
    ```

    ![WSL2 설치 완료. 재부팅하면 끝나요.](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. PC를 재부팅하세요.

!!! update "영상 촬영 이후 바뀐 점"
    WSL2 설치가 실패하면 learn.microsoft.com에 있는 Microsoft의 WSL 설치 및 문제 해결 안내를
    따르세요. 최후의 수단으로 가상 머신에서 Ubuntu를 실행할 수도 있지만(부록 A), 제 경험상 ROS2가
    느려져요.

## Docker Desktop 설치하기

Docker는 방대한 로봇 소프트웨어를 한 번에 설치하고 실행해 줘요.

1. docs.docker.com/desktop/install/windows-install/로 가서
   **Docker Desktop for Windows - x86_64**를 내려받으세요(일반적인 Intel 또는 AMD PC용).
   ![x86_64 설치 프로그램을 내려받으세요.](yt:IOQBNl0O_tI@4:54)
2. `Docker Desktop Installer.exe`를 실행하고, **Add shortcut to desktop**을 체크한 채로 두고
   **OK**를 클릭하세요.
3. **Installation succeeded**가 나오면 **Close and restart**를 클릭하세요.
   ![Close and restart를 클릭하세요.](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    Docker Desktop은 개인 용도로는 무료예요. 규모가 큰 기업에서 상업적으로 쓰려면 유료 구독이
    필요해요.

## X 서버 설치하기

X 서버는 지도 화면 같은 Linux 로봇 소프트웨어의 GUI를 Windows 바탕 화면에 보여 줘요. 영상에서는
VcXsrv를 써요.

1. [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/)로 가서
   **Download**를 클릭하세요.
   ![SourceForge에서 VcXsrv를 내려받으세요.](yt:IOQBNl0O_tI@5:34)
2. `vcxsrv` 설치 프로그램을 기본 구성 요소와 기본 폴더 그대로 실행하세요.

## Docker Desktop과 X 서버 실행하기

1. 바탕 화면 아이콘으로 **Docker Desktop**을 실행하세요. 계정은 필요 없어요. 로그인 화면과 설문에서
   **Skip**을 클릭하세요. Docker Engine이 시작되면 창을 닫으세요. 엔진은 계속 실행돼요.

![Docker Engine이 시작되는 중.](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. 바탕 화면에서 **XLaunch**를 실행하세요. **Display settings**에서 **Display number**를 `0`(영)으로
   설정하고 **Multiple windows**는 그대로 둔 채 **Next**를 클릭하세요. 나머지는 기본값 그대로 두고
   **Finish**를 클릭하세요.
   ![Display number를 0으로 설정하세요.](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    PC를 다시 시작할 때마다, 로봇 GUI를 시작하기 전에 X 서버를 실행하세요. RViz 같은 ROS2 GUI가
    `could not connect to display`를 보고하면 X 서버가 실행 중이 아닌 거예요.

## PowerShell 설치하기

로봇의 Docker 명령은 PowerShell에 입력해요.

1. [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell)로 가서
   **Releases**를 클릭하세요.
   ![PowerShell 릴리스를 여세요.](yt:IOQBNl0O_tI@6:22)
2. 최신 릴리스의 **Assets**에서 `PowerShell-<version>-win-x64.exe`를 내려받으세요(영상에서는
   `PowerShell-7.5.0-win-x64.exe`).
   ![win-x64.exe 파일을 내려받으세요.](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. 설치 프로그램을 실행하세요.
4. **Start**(시작)를 클릭하고 `powershell`을 입력한 다음 **PowerShell 7 (x64)**를 실행하세요. 작업 표시줄에 고정해 두세요.
   ![이전 버전인 Windows PowerShell이 아니라 PowerShell 7 (x64)예요.](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## 로봇 소프트웨어 이미지 내려받기

1. Docker Desktop이 실행 중인지 확인하세요.
2. PowerShell에 다음을 입력하세요.

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![PowerShell에서 docker pull 실행.](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. 이미지가 커요. 다 내려받으면 PowerShell에
   `Status: Downloaded newer image for kaiaai/kaiaai:iron`이 표시돼요.
   ![이미지를 다 내려받았어요.](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "`docker pull`이 `error during connect`로 실패할 때"
    다음과 같은 오류는

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    Docker 엔진이 실행 중이 아니라는 뜻이에요. Docker Desktop을 실행하고 엔진이 시작될 때까지
    기다린 다음 다시 시도하세요.

!!! update "영상 촬영 이후 바뀐 점"
    ROS2 Jazzy 이미지 `kaiaai/kaiaai:jazzy`도 있어요. 이 책은 Iron 이미지
    `kaiaai/kaiaai:iron`을 써요.

소프트웨어 설치가 끝났어요. 다음은 펌웨어를 업로드하고 로봇을 브링업할 차례예요.
