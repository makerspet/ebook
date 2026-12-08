# 4. 로봇을 조종해 지도 만들기

동영상(영어): [Map your room Step by Step using Arduino/ROS2 self-driving robot](https://youtu.be/7uo4BGxWHCA)
{: .video-link }

이 장에서는 PC 키보드로 로봇을 조종해 집 안을 돌아다니게 하고, 그동안 ROS2가 LiDAR 스캔으로 지도를
만들어요. 그런 다음 지도를 PC에 저장해요. 다음 장에서 로봇은 이 지도를 이용해 스스로 주행해요.

로봇을 조립하고 펌웨어를 업로드해 연결해 두어야 해요(1장–3장). Windows PC에는 Docker Desktop,
VcXsrv, PowerShell이 필요해요. 방 한두 개의 지도를 만드는 데 15–30분 정도 걸려요.

![로봇은 LiDAR로 방의 지도를 만든 다음, 그 지도를 이용해 스스로 주행해요.](yt:7uo4BGxWHCA@0:05)

## 공간 준비하기

LiDAR는 레이저 높이에서 얇은 수평 단면 하나만 보기 때문에, 보이지 않는 물체도 있어요.

!!! update "영상 촬영 이후 바뀐 점"
    - LiDAR가 감지하지 못하는 물체는 골판지 등으로 가려 주세요. 검은색(반사하지 않는) 물체, 투명한
      물체, 레이저 평면에 닿지 않을 만큼 낮은 물체, 아주 가늘거나 성긴 물체(가는 그물망), 근적외선
      빛(햇빛, 백열전구)을 강하게 받는 물체, 거울이나 반사가 아주 강한 물체가 여기에 해당해요.
    - 로봇은 두꺼운 카펫이나 높이가 약 5 mm(1/5″)를 넘는 문턱을 넘지 못해요.
    - 지도를 만드는 동안에는 주변을 그대로 두세요. 예를 들어 문을 열거나 닫지 마세요.
    - 물건을 치우고 장애물 사이에 공간을 넉넉히 두세요.
    - 경사로는 막아 두세요. 경사로는 레이저 평면을 기울여 지도를 망가뜨려요.

## 로봇 소프트웨어 실행하기

1. Docker Desktop이 실행 중인지 확인하세요.

2. RViz가 창을 열 때 필요한 X 서버를 시작하세요. XLaunch를 실행하고, **Multiple
   windows**를 그대로 두고, **Display number**를 `0`으로 설정한 다음, 나머지는 **Next**를 눌러
   넘기고 **Finish**를 클릭하세요. 시스템 트레이에 아이콘이 나타나요.

    ![XLaunch에서 Display number를 0으로 설정해요.](yt:7uo4BGxWHCA@0:50#crop=0.05,0,0.9,0.62)

3. Windows PowerShell을 실행하세요.
4. PowerShell 창을 클릭하고 **Alt+Shift+-**를 눌러 창을 가로로 분할하세요. 위, 가운데, 아래 분할 창
   3개가 될 때까지 반복하세요.

5. **위** 창에서 로봇 소프트웨어를 실행하세요.

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    3장과 비교하면 `-v c:\maps:/root/maps`가 추가됐어요. 이 옵션은 Windows의 `C:\maps`를 컨테이너의
    `/root/maps`(`~/maps`)와 공유해요. 이 옵션이 없으면 컨테이너가 종료될 때 `--rm` 때문에 지도가
    삭제돼요.

    ![maps 폴더를 공유한 채 Docker 이미지를 시작해요.](yt:7uo4BGxWHCA@1:23)

6. **가운데** 창과 **아래** 창에서 같은 컨테이너의 셸을 여세요.

    ```
    docker exec -it makerspet bash
    ```

    각 창에 `root@...:/ros_ws#` 프롬프트가 나타나요.

    ![docker exec로 셸 2개를 더 열어요.](yt:7uo4BGxWHCA@1:30)

7. 시작 메시지에 있는 `https://github.com/kaiaai/kaiaai`를 클릭하고 **Command cheat sheets** ›
   **Operate a physical robot**까지 스크롤해서 명령어를 복사해 붙여 넣으세요.

    ![실제 로봇용 치트 시트.](yt:7uo4BGxWHCA@1:44#crop=0,0,0.42,1)

## 로봇 브링업하기

1. **위** 창에서 ROS2와, 로봇이 접속할 micro-ROS 에이전트를 시작하세요.

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

    ![위 창에서 ROS2와 micro-ROS를 실행해요.](yt:7uo4BGxWHCA@1:52)

2. 로봇의 전원을 켜고 바닥에 놓으세요.

    <div class="pair" markdown="1">
    ![전원 스위치를 켜요.](yt:7uo4BGxWHCA@1:58)
    ![로봇을 바닥에 놓아요.](yt:7uo4BGxWHCA@2:02)
    </div>

3. 로봇이 연결되면 위 창에 LiDAR 모델을 비롯한 로봇의 메시지가 출력돼요.

    ![로봇이 연결됐어요.](yt:7uo4BGxWHCA@2:07#crop=0.59,0,0.41,0.28)

!!! note
    WiFi에서는 `message(s) lost`와 `RESULT_CRC_ERROR` 줄이 가끔 나오는 것이 정상이에요. 이런 줄을
    줄이려면 로봇이 WiFi 신호를 강하게 받게 하고, 로봇이 동작하는 동안에는 네트워크를 한가하게
    유지하세요. 예를 들어 같은 WiFi에 연결된 다른 PC나 휴대폰으로 동영상을 스트리밍하지 마세요.

## 원격 조종과 지도 작성 시작하기

1. **아래** 창에서 키보드 원격 조종을 실행하세요.

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

    ![아래 창에서 원격 조종을 실행해요.](yt:7uo4BGxWHCA@2:15)

2. **가운데** 창에서 SLAM(동시적 위치 추정 및 지도 작성)과 RViz를 포함해 Nav2를
   실행하세요.

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

    ![가운데 창에서 지도 작성을 실행해요.](yt:7uo4BGxWHCA@2:27)

3. 몇 초 뒤에 RViz가 열리고 지도가 만들어지기 시작하는 모습이 보여요.

    ![로봇 주변에서 지도가 만들어지기 시작해요.](yt:7uo4BGxWHCA@2:38)

!!! note
    명령어 참조에는 “Create a map while driving manually” 아래에
    `ros2 launch kaiaai_bringup cartographer.launch.py`도 나와 있어요. 영상에서는
    `navigation.launch.py slam:=True`를 사용해요.

## 돌아다니며 공간의 지도 만들기

1. **아래** 창을 클릭해 키 입력을 받게 하세요.
2. 로봇을 조종하세요.

    | 키 | 동작 |
    |---|---|
    | `w` / `x` | 선속도(전진) 증가 / 감소 |
    | `a` / `d` | 각속도(회전) 증가 / 감소 |
    | `s` | 직진 유지 |
    | `CAPS` | 큰 단계 |
    | `Space` | 강제 정지 |
    | `CTRL-C` | 종료 |

    키를 누를 때마다 속도가 한 단계씩 바뀌어요. 로봇은 속도를 바꾸거나 `Space`를 누를 때까지 계속
    움직여요.

    ![원격 조종 키.](yt:7uo4BGxWHCA@2:30#crop=0.59,0.52,0.41,0.38)

3. 최대한 천천히 조종하세요. 영상에서는 정지 상태에서 키를 한두 번 눌러 0.05 m/s와 0.2 rad/s로
   움직여요.

    ![지도를 잘 만들려면 천천히 조종하세요.](yt:7uo4BGxWHCA@2:53)

4. 벽을 따라가고 가구 주위를 돌면서 모든 방을 다니며, 지도에 빈틈이 없어질 때까지 계속하세요.

    ![로봇이 탐색할수록 지도가 커져요(16배속).](yt:7uo4BGxWHCA@3:10)

!!! update "영상 촬영 이후 바뀐 점"
    **지도가 비뚤어지거나 일그러지나요?** 천천히 주행하고 천천히 회전하세요. 빠르게 움직이면 SLAM이
    심하게 비뚤어져요. `ros2 launch kaiaai_bringup monitor_robot.launch.py`로 센서를 확인하고,
    단순한 방(가운데에 장애물 하나)부터 시작하세요.

    **지도가 일그러지거나 로봇이 지도에서 벗어나나요?** 아마 바퀴 속도가 명령과 맞지 않아서일
    거예요. 보통 `config.yaml`의 엔코더 PPR(회전당 펄스 수)이 잘못된 경우예요.
    `ros2 param get /pet motor.encoder.ppr`로 값을 읽으세요. 측정하려면 바퀴가 한 바퀴 도는 동안의
    엔코더 틱을 세고 4로 나누세요(펌웨어가 쿼드러처 에지 때문에 PPR에 4를 곱해요). 올바른 PPR과
    도달할 수 있는 Max RPM을 설정한 다음, 스케치 데이터를 다시 업로드하세요.

    **직진할 때 스캔이 옆으로 미끄러지나요?** 회전이 제대로 보이고 오도메트리도 보정돼 있다면,
    LiDAR가 URDF 프레임에 대해 회전된 채로 장착된 거예요. 레이저 조인트의 rpy에 yaw 오프셋을
    더하세요. LiDAR를 180° 돌려서 장착했다면 3.14 rad를 더하세요.

## 지도 저장하고 종료하기

1. **아래** 창을 클릭하고 **Ctrl+C**를 눌러 원격 조종을 멈추세요.

2. 같은 창에서 지도를 저장하세요.

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

    이 명령은 `map.pgm`(이미지)과 `map.yaml`(해상도와 원점)을 `C:\maps`에 저장해요.
    `Map saved successfully`가 나올 때까지 기다리세요.

    ![지도를 저장해요.](yt:7uo4BGxWHCA@4:23.5)

    ![지도가 저장됐어요.](yt:7uo4BGxWHCA@4:25#crop=0.59,0.52,0.41,0.48)

3. 가운데 창과 위 창에서 **Ctrl+C**를 누르고 프로세스가 끝날 때까지 기다리세요.

    ![Ctrl+C로 모든 작업을 종료해요.](yt:7uo4BGxWHCA@4:30)

4. 각 셸에서 `exit`를 입력하고 PowerShell을 닫으세요.
5. 로봇의 전원을 끄세요.

!!! update "영상 촬영 이후 바뀐 점"
    `--rm`은 컨테이너 안에서 바꾼 내용을 버려요(지도는 `C:\maps`에 안전하게 남아 있어요). 수정한
    설정 파일 같은 다른 변경 사항을 남기려면, 컨테이너를 종료하기 *전에* 다른 PowerShell 창에서
    실행 중인 컨테이너를 커밋하세요.

    ```
    docker container commit makerspet kaiaai/kaiaai:iron
    ```

    WiFi 접속 정보 같은 비밀 정보가 들어 있는 이미지는 커밋하거나 공개하지 마세요.

## 지도 보기

1. 파일 탐색기를 열고 주소 표시줄에 `C:\maps`를 입력하세요.

    ![파일 탐색기에서 C:\maps로 이동해요.](yt:7uo4BGxWHCA@4:58#crop=0,0.33,1,0.67)

    ![map.pgm과 map.yaml.](yt:7uo4BGxWHCA@5:03#crop=0,0.33,1,0.45)

2. PGM을 열 수 있는 뷰어로 `map.pgm`을 여세요. 영상처럼 Windows용 GIMP를 쓰거나, 더 가벼운
   XnView를 써도 돼요(GIMP: https://www.gimp.org/downloads/). 흰색은 빈 공간, 검은색은 장애물,
   회색은 아직 탐색하지 않은 곳이에요.

    ![GIMP에서 본 지도.](yt:7uo4BGxWHCA@5:12)

3. 지도가 회전돼 보이면 GIMP에서 **View › Flip & Rotate › Rotate 90° counter-clockwise**(또는 맞는
   다른 항목)를 사용하세요. 이렇게 하면 파일이 아니라 보기만 회전해요.

    ![GIMP에서 보기를 회전해요.](yt:7uo4BGxWHCA@5:18)

!!! tip
    `map.pgm`을 편집해서 다시 저장하지 마세요. 다음 장에서 로봇이 `map.yaml`과 함께 이 파일을
    사용해요.

깨끗한 지도는 벽이 곧고, 윤곽이 닫혀 있고, 흩어진 점이 거의 없어요. 지도가 훨씬 지저분하다면 물건을
치우고 더 천천히 조종해서 지도를 다시 만드세요.

![깨끗한 지도.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

다음: 이 지도를 이용해 로봇이 스스로 주행하게 해 봐요.
