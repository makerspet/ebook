# 5. 로봇이 스스로 탐색하고 주행하게 하기

동영상(영어): [Arduino/ROS2 robot self-drives - operation instructions](https://youtu.be/81-9q7QfkHs)
{: .video-link }

이제 로봇이 스스로 주행해요. 먼저 로봇이 공간을 탐색하며 지도를 만들어요. 그런 다음 지도를 저장하고
RViz에서 아무 곳이나 클릭하면, 로봇이 경로를 계획해 그곳까지 주행하면서 장애물을 피해 가요.

로봇을 조립하고 브링업해서 WiFi와 PC에 연결해 두어야 해요. 4장을 해 봤다면 도움이 돼요. 같은 Docker
이미지, 터미널, RViz를 사용하거든요. 30분 정도 잡으세요. 대부분은 로봇이 탐색하는 모습을 지켜보는
시간이에요.

![로봇이 의자 밑으로 스스로 주행하고, RViz에 지도와 계획된 경로가 표시돼요.](yt:RCPUQmvS37Q@0:14)

## 공간 준비하기

LiDAR는 센서 높이의 수평면 하나에서만 장애물을 봐요. 그보다 낮은 물체는 보이지 않아요. 로봇은
두꺼운 카펫과 높은 문턱에도 걸려요.

1. 낮은 물체를 치우거나, LiDAR가 볼 수 있도록 골판지로 막아 주세요.
2. 두꺼운 카펫과 높은 문턱은 치우거나 막아 주세요.

![낮은 장애물은 골판지로 막거나 치워요.](yt:81-9q7QfkHs@0:44)

![두꺼운 카펫을 치워요.](yt:81-9q7QfkHs@0:46)

!!! update "영상 촬영 이후 바뀐 점"
    다음 사항도 준비하세요.

    - LiDAR가 감지하지 못하는 물체는 (예를 들어 골판지로) 막아 주세요. 검은색(반사하지 않는) 물체,
      투명한 물체, 레이저 평면보다 낮은 물체, 너무 작은 물체(성긴 그물망 등), 거울이나 반사가 아주
      강한 물체, 근적외선 빛(햇빛, 백열전구)을 강하게 받는 물체가 여기에 해당해요.
    - 로봇은 두꺼운 카펫이나 높이가 약 5 mm(1/5″)를 넘는 문턱을 넘지 못해요.
    - 지도를 만드는 동안에는 주변을 그대로 두세요. 예를 들어 문을 열거나 닫지 마세요.
    - 물건을 치우고 장애물 사이에 공간을 넉넉히 두세요.
    - 경사로는 막아 두세요. 경사로는 LiDAR의 레이저 평면을 기울여 지도를 엉망으로 만들어요.

## 로봇 소프트웨어 실행하기

명령 창 3개를 사용해요. 하나는 Docker 컨테이너와 로봇 연결용, 하나는 지도 작성과 내비게이션용,
하나는 탐색과 지도 저장용이에요.

1. Windows PowerShell을 열고, 창을 클릭한 다음 **Alt+Shift+-**를 눌러 가로로 분할하세요. 위, 가운데,
   아래 분할 창 3개가 될 때까지 반복하세요.

2. 위 창에서 Docker 이미지를 실행하세요.

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   `-v c:\maps:/root/maps`는 PC의 `c:\maps`를 컨테이너와 공유해요. 그래서 컨테이너가 멈춰도 저장한
   지도가 남아 있어요.

![위 창에서 Docker 이미지를 실행해요.](yt:81-9q7QfkHs@1:16)

!!! tip
    X 서버를 먼저 시작하세요. 바탕 화면에서 **XLaunch**를 디스플레이 번호 `0`으로 실행하세요
    (2장). X 서버가 없으면 RViz가 창을 열지 못해요.

!!! update "영상 촬영 이후 바뀐 점"
    `kaiaai/kaiaai:iron` 외에 ROS 2 Jazzy 이미지 `kaiaai/kaiaai:jazzy`도 있어요. 이 이미지를
    사용하려면 명령 끝의 태그를 바꾸세요.

3. 컨테이너가 출력하는 도움말 링크 `https://github.com/kaiaai/kaiaai`를 Ctrl 키를 누른 채
   클릭하세요. 이 장의 모든 명령어가 그곳의 **Command cheat sheets**에 있어서 복사해 붙여 넣기만
   하면 돼요.

![도움말 링크를 Ctrl+클릭해 명령어 참조를 열어요.](yt:81-9q7QfkHs@1:24)

4. 나머지 두 창에서 각각 컨테이너 안의 Bash 셸을 여세요.

    ```
    docker exec -it makerspet bash
    ```

![가운데 창과 아래 창에서 Bash 셸을 열어요.](yt:81-9q7QfkHs@1:30)

## 로봇에 연결하기

1. 위 창에서 로봇과의 통신을 시작하세요.

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

![위 창에서 로봇 통신을 시작해요.](yt:81-9q7QfkHs@1:48)

2. 로봇의 전원을 켜고 바닥에 놓으세요. 로봇이 WiFi와 PC에 연결되면 위 창에 로봇의 메시지가
   출력돼요.

![로봇이 연결됐어요. 위 창에 로봇의 메시지가 표시돼요.](yt:81-9q7QfkHs@2:02)

## 로봇이 탐색하며 지도를 만들게 하기

1. 가운데 창에서 지도 작성, 내비게이션, 시각화를 실행하세요. `slam:=True`는 내비게이션하면서 새
   지도를 만들어요(SLAM: 동시적 위치 추정 및 지도 작성).

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

![가운데 창에서 지도 작성과 내비게이션을 실행해요.](yt:81-9q7QfkHs@2:14)

2. RViz가 열리고 지도의 시작 부분과 왼쪽의 **Navigation 2** 패널이 보여요.

![지도의 시작 부분과 Navigation 2 패널이 보이는 RViz.](yt:81-9q7QfkHs@2:24#crop=0.18,0,0.82,1)

3. 아래 창에서 탐색을 실행하세요.

    ```
    ros2 launch explore_lite explore.launch.py
    ```

![아래 창에서 탐색을 실행해요.](yt:81-9q7QfkHs@2:34)

4. 로봇이 탐색하는 모습을 지켜보세요. 소프트웨어는 더 탐색할 곳이 없을 때까지 로봇을 계속
   *프런티어*, 즉 지도에 나온 영역과 알 수 없는 영역의 경계로 보내요.

![로봇이 탐색할수록 지도가 커져요.](yt:81-9q7QfkHs@2:52)

5. 남은 프런티어가 없으면 로봇은 출발점으로 돌아오고, 아래 창에
   `All frontiers traversed/tried out, stopping.`이 출력돼요.

![탐색이 끝났어요. 지도가 완성됐어요.](yt:81-9q7QfkHs@2:56)

## 지도 저장하기

1. 아래 창에서 Ctrl-C를 눌러 탐색을 멈추세요.

2. 같은 창에서 지도를 저장하세요.

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

3. `Map saved successfully`가 나오는지 확인하세요. 지도는 `/root/maps/map.pgm`(이미지)과
   `/root/maps/map.yaml`(설정) 두 파일이며, PC의 `c:\maps`에도 있어요.

![지도 저장 도구가 성공을 알려요.](yt:81-9q7QfkHs@3:24#crop=0.615,0.52,0.385,0.48)

## 로봇을 목적지로 보내기

새 지도로 내비게이션이 계속 실행 중이므로, 바로 로봇을 여러 곳으로 보낼 수 있어요.

1. RViz 도구 모음에서 **Nav2 Goal**을 클릭하세요.

![Nav2 Goal을 클릭해요.](yt:81-9q7QfkHs@3:24)

2. 지도에서 로봇을 보내고 싶은 곳을 클릭한 채로 누르고 있으세요.
3. 드래그해서 도착했을 때 로봇이 향할 방향(녹색 화살표)을 정하세요.
4. 마우스 버튼을 놓고 로봇이 스스로 주행하는 모습을 지켜보세요.

<div class="pair" markdown="1">
![목적지를 클릭한 채로 누르고 있어요.](yt:81-9q7QfkHs@3:26)
![드래그해서 방향을 정한 다음 버튼을 놓아요.](yt:81-9q7QfkHs@3:28)
</div>

![로봇이 계획된 경로(가는 선)를 따라 목표 지점까지 가요.](yt:81-9q7QfkHs@3:30)

5. 목적지를 몇 군데 더 정해 보세요.

## 저장한 지도로 자율주행하기

다음부터는 탐색을 건너뛰고 저장한 지도를 불러오세요.

1. 가운데 창에서 Ctrl-C를 눌러 지도 작성과 내비게이션을 멈추세요.

2. 가운데 창에서 저장한 지도로 내비게이션을 실행하세요.

    ```
    ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml
    ```

![저장한 지도로 내비게이션을 실행해요.](yt:81-9q7QfkHs@4:06)

3. RViz에 저장한 지도가 표시돼요. 로봇은 아직 자기가 어디 있는지 모르므로 **Navigation 2** 패널에
   `unknown`이 표시돼요.

4. 도구 모음에서 **2D Pose Estimate**를 클릭하세요.

![2D Pose Estimate를 클릭해요.](yt:81-9q7QfkHs@4:20)

5. 지도에서 로봇의 *현재* 위치를 클릭한 채로 누르고, 로봇이 향한 방향으로 드래그한 다음 버튼을
   놓으세요.

![로봇의 위치를 클릭하고 로봇이 향한 방향으로 드래그해요.](yt:81-9q7QfkHs@4:28)

6. 녹색 화살표 구름이 나타나요. 로봇이 추측한 자기 위치들이에요. 로봇이 주행하며 LiDAR 측정값을
   지도와 맞춰 볼수록 구름이 좁아져요. 이제 로봇이 준비됐어요.

![녹색 파티클 구름이 추정 위치를 보여 줘요.](yt:81-9q7QfkHs@4:32)

7. 앞에서처럼 **Nav2 Goal**로 목적지를 정하세요.

8. **Navigation 2** 패널에는 내비게이션과 위치 추정이 `active`인지, 도착 예정 시간(ETA), 남은 거리,
   걸린 시간, 복구 횟수가 표시돼요.

![Navigation 2 패널에 내비게이션 상태가 표시돼요.](yt:81-9q7QfkHs@4:50#crop=0,0.08,0.3,0.5)

<div class="page-break"></div>

## 종료하기

1. 각 창에서 Ctrl-C를 누르세요.

2. 위 창에서 `exit`를 입력해 Docker 컨테이너를 멈추세요. `--rm`으로 시작했으므로 컨테이너는
   삭제돼요. 지도는 `c:\maps`에 안전하게 남아 있어요.

3. PowerShell을 닫으세요.

## 내비게이션이 실패할 때: “Goal Failed” 오류

**Goal Failed**는 로봇이 목표 지점까지 가는 안전한 경로를 찾지 못했다는 뜻이에요. 보통은 장애물이
서로 너무 가까이 있어서 그래요. 로봇은 주변에 공간이 넉넉하길 원해요. 경로가 장애물에 너무 가깝게
지나가면, 닿지 않더라도 로봇은 주행을 거부해요.

해결 방법은 다음과 같아요.

- 깨끗한 지도를 만드세요. 지도가 비뚤어지거나 지저분하면 천천히 조종하며 다시 만드세요.
- 장애물을 치우세요.
- 남은 장애물 사이에 공간을 넉넉히 두세요.

![잘 만든 깨끗한 지도.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

!!! warning
    PC가 너무 느려도 내비게이션이 실패해요.
    `Transform data too old when converting from odom to map` 같은 오류가 나오는지 확인하세요.
    오도메트리 처리에 시간이 너무 오래 걸렸다는 뜻이에요. 다른 무거운 프로그램을 닫거나 더 빠른
    PC를 사용하세요.

## 내비게이션 튜닝하기

지도 작성과 내비게이션을 튜닝하려면 `navigation.yaml`을 편집하세요. 컨테이너 안에서 이 파일의
위치는 다음과 같아요.

```
/ros_ws/src/makerspet_mini/config/navigation.yaml
```

튜닝에는 실험이 필요해요. 튜토리얼은 “ROS2 Nav2 tuning”으로 검색해 보세요. 가장 자주 바꾸게 될
설정은 다음과 같아요.

- **속도.** 자율주행 속도는 텔레옵이 아니라 Nav2 컨트롤러가 정해요. `controller_server`의
  `FollowPath` 아래에서:
  - `max_vel_x`: 최고 전진 속도, m/s 단위(기본값 0.22). 예를 들어 0.30까지 조금씩 올리고,
    `max_speed_xy`도 같은 값으로 설정하세요.
  - `max_vel_theta`: 최고 회전 속도, rad/s 단위(기본값 1.0).
  - `acc_lim_x`와 `acc_lim_theta`: 필요하면 목표 속도에 더 빨리 도달하게 해요.
- **인플레이션 반경(inflation radius).** 로봇이 장애물과 유지하는 거리예요. 크게 하면 더 안전하지만
  좁은 공간에서 “Goal Failed” 오류가 더 많이 나요.

!!! warning
    `max_vel_x`는 구동계의 기계적 한계인 0.4 m/s보다 충분히 낮게 유지하세요(200 RPM 모터, 90%로
    디레이팅). 속도가 높을수록 플래너가 반응할 시간도 줄어들므로, 값은 조금씩 올리고 바꿀 때마다
    테스트하세요.

바꾼 내용을 적용하려면 내비게이션 launch를 다시 시작하세요(Ctrl-C를 누른 다음 다시 실행). `--rm`
컨테이너는 멈출 때 편집한 내용을 잃어버려요. 편집한 내용을 남기려면 종료하기 전에 Windows 명령 창에서
컨테이너를 이미지에 커밋하세요.

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

!!! tip
    `navigation.yaml` 기본값보다 더 좋은 값을 찾았나요? Maker's Pet 지원 포럼에 공유해 주세요.

!!! note "로봇 여러 대 실행하기"
    로봇마다 Docker 컨테이너를 하나씩 시작하고, 각각 고유한 `--name`과 호스트 UDP 포트를 지정한
    다음, 각 로봇의 WiFi 설정에서 해당 포트를 지정하세요. 예를 들면 다음과 같아요(다른 옵션은 위와
    같아요).

    ```
    docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
    docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
    ```

    그런 다음 `docker exec -it makerspet1 bash` 또는 `docker exec -it makerspet2 bash`로 셸을
    여세요.
