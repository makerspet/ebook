# 6. 시뮬레이션으로 연습하기(로봇 없이)

동영상(영어): [Simulate Arduino/ROS2 LiDAR robot using ROS2 Gazebo](https://youtu.be/7RVY4gUWgz4)
{: .video-link }

관련 글(영어): [Tutorial: Map, Navigate ROS2 Robot in Simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
{: .video-link }

이 장은 PC 소프트웨어를 설치한 뒤라면 언제든, 키트가 도착하기 전에도 할 수 있어요. 시뮬레이션된
Maker's Pet Mini 로봇이 3D 로봇 시뮬레이터인 Gazebo 안의 가상 거실을 돌아다녀요. 로봇은 가상 LiDAR로
“보고”, 실제 로봇과 똑같은 ROS2 지도 작성(SLAM)과 내비게이션(Nav2) 소프트웨어를 실행해요. 할 일은
다음과 같아요.

1. Docker 컨테이너와 Gazebo 시뮬레이션 시작하기
2. 키보드로 로봇 조종하기
3. SLAM과 Nav2를 실행하고 RViz에서 지도가 만들어지는 모습 지켜보기
4. 방을 다 탐색할 때까지 지도 위의 목표 지점으로 로봇 보내기
5. 지도를 PC에 저장하기

소프트웨어를 설치한 뒤라면 15분 정도 걸려요. 영상은 Windows에서 녹화했지만, 관련 글에 나온 Ubuntu
명령어도 함께 실었어요.

!!! note "먼저 필요한 것"
    - **Windows PC:** 2장에서처럼 설치한 WSL2, Docker Desktop, VcXsrv X 서버(XLaunch), Windows
      PowerShell, `kaiaai/kaiaai:iron` Docker 이미지.
    - **Ubuntu PC:** 8장에서처럼 설치한 Docker Engine, Terminator, `kaiaai/kaiaai:iron` 이미지.
    - 어느 쪽이든 Arduino와 펌웨어 단계는 건너뛰세요.
    - 선택 사항: 저장한 지도를 볼 [XnView](https://www.xnview.com/)(또는 `.pgm` 뷰어 아무거나).

## Docker, X 서버, PowerShell 시작하기(Windows)

1. **Docker Desktop**을 시작하고 “Starting the Docker Engine…”이 끝날 때까지 기다리세요.
2. **Images** 탭에 `iron` 태그가 붙은 `kaiaai/kaiaai`가 있는지 확인하세요. 없으면 2장에서처럼
   내려받으세요.

![Docker Desktop이 kaiaai/kaiaai:iron 이미지와 함께 실행 중이에요.](yt:7RVY4gUWgz4@0:32)

3. **XLaunch**를 시작하세요. **Multiple windows**를 그대로 두고, **Display number**를 `0`(기본값
   `-1`이 아니라)으로 설정한 다음, 2장에서처럼 마법사를 끝내세요. Gazebo와 RViz 창은 이 X 서버에
   나타나요.

![XLaunch에서 디스플레이 번호를 0으로 설정해요.](yt:7RVY4gUWgz4@0:42#crop=0,0,0.36,0.45)

<div class="page-break"></div>

4. **Windows PowerShell**을 시작하세요.

!!! tip
    아래 `docker run` 명령은 `C:\maps`를 컨테이너의 `/root/maps`로 공유해요. 그래서 Docker에서
    저장한 지도가 PC에 남아요.

## Docker 컨테이너 실행하기

1. PowerShell에서 컨테이너를 시작하세요(오타를 피하려면 관련 글에서 명령을 복사하세요).

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   프롬프트가 `root@655461ab2cde:/ros_ws#`처럼 바뀌어요. `--name makerspet`을 붙여 두면 나중에 같은
   컨테이너에서 터미널을 더 열 수 있어요.

![컨테이너가 실행 중이에요. 프롬프트가 root@로 시작해요.](yt:7RVY4gUWgz4@1:36#crop=0.5,0,0.5,0.3)

2. 터미널을 2개 더 여세요. 저는 창을 분할 창으로 나눠요(Windows Terminal에서 **Alt+Shift+-**).
   탭이나 새 창을 써도 돼요.
3. 새로 연 각 터미널에서 실행 중인 컨테이너에 들어가세요.

    ```
    docker exec -it makerspet bash
    ```

![docker exec로 같은 컨테이너에 두 번째 분할 창을 열었어요.](yt:7RVY4gUWgz4@1:58#crop=0.5,0,0.5,0.7)

!!! warning
    새 분할 창이나 탭은 일반 PowerShell(`PS C:\Users\...>`)에서 시작하는데, 여기서는 ROS2 명령어가
    동작하지 않아요. 먼저 `docker exec -it makerspet bash`를 실행하고 프롬프트가 `root@`로
    시작하는지 확인하세요. 저도 영상에서 이 실수를 했어요.

![이런, 이 ros2 명령을 PowerShell에 입력했어요. docker exec를 먼저 실행하세요.](yt:7RVY4gUWgz4@3:56#crop=0.5,0.25,0.5,0.25)

### Ubuntu PC에서

대신 관련 글에 나온 다음 명령어를 사용하세요(Terminator를 터미널 3개로 분할하세요).

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

```
sudo docker exec -it makerspet bash
```

지도는 `~/maps`에 저장돼요.

## Gazebo 시뮬레이션 실행하기

1. 첫 번째 컨테이너 터미널에서 가상 세계를 시작하세요.

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Gazebo 창이 뜰 때까지 기다리세요. 처음 시작할 때는 시간이 좀 걸려요. 터미널에
   `Successfully spawned entity [makerspet_mini]`가 출력돼요.

<div class="pair" markdown="1">
![Gazebo가 시작되고 있어요.](yt:7RVY4gUWgz4@2:08)
![가상 거실. 아래쪽 가까이에 있는 작은 빨간 원반이 로봇이에요.](yt:7RVY4gUWgz4@2:24)
</div>

!!! note
    ALSA / `Could not open playback device` 오류는 무시하세요. Docker에는 사운드 카드가 없어요.

!!! tip "Gazebo에서 화면 움직이기"
    마우스 휠로 확대/축소하고, 드래그해서 화면을 이동해요. 큰 빨간 공은 그냥 물체예요. 로봇은 위에
    검은 LiDAR가 달린 작은 빨간 원반이에요.

## 직접 로봇 조종하기

1. 두 번째 컨테이너 터미널에서 키보드 텔레옵을 시작하세요.

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

2. 사용할 수 있는 키가 표시돼요.

   - `w` / `x`: 선속도(전진) 증가 / 감소
   - `a` / `d`: 각속도(회전) 증가 / 감소
   - `s`: 직진 유지(회전 멈춤)
   - `Space`: 강제 정지
   - `CAPS`: 큰 단계
   - `Ctrl-C`: 종료

![Gazebo 옆의 teleop_keyboard. 오른쪽 아래에 키 도움말이 있어요.](yt:7RVY4gUWgz4@2:38)

3. 텔레옵 터미널을 클릭하고 조종하세요. 키를 누를 때마다 속도가 조금씩 바뀌어요. 로봇은 속도를
   바꿀 때까지 그 속도를 유지해요. 멈추려면 **Space**를 누르세요.

![로봇 조종하기. 키를 누를 때마다 새 속도가 출력돼요.](yt:7RVY4gUWgz4@3:02)

## SLAM과 Nav2 실행하기

Gazebo와 텔레옵은 계속 실행해 두세요.

1. 세 번째 컨테이너 터미널에서 다음을 실행하세요.

    ```
    ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True
    ```

   `use_sim_time:=true`는 시뮬레이터의 시계를 사용해요. `slam:=True`는 저장한 지도를 불러오는 대신
   새 지도를 만들어요.

![내비게이션 launch 명령.](yt:7RVY4gUWgz4@4:18#crop=0.5,0.35,0.5,0.15)

2. RViz가 열려요. SLAM을 사용하면 Localization에 `inactive`가 표시되는데, 정상이에요. 지도에서
   흰색은 빈 바닥, 어두운 윤곽선은 벽과 가구, 회녹색은 아직 탐색하지 않은 곳이에요.

![Displays 패널과 Navigation 2 패널이 있는 RViz.](yt:7RVY4gUWgz4@4:32)

!!! tip "창 배치하기"
    저는 지도 왼쪽 가장자리의 작은 화살표로 RViz 사이드 패널을 숨기고, Gazebo를 왼쪽에, RViz를
    오른쪽에, 터미널을 아래에 둬요. RViz 창이 너무 좁으면 **Nav2 Goal** 버튼이 도구 모음의 `»` 뒤에
    숨어요. 창을 넓히세요.

3. 텔레옵으로 조금 돌아다니며 지도가 커지는 모습을 지켜보세요.

![SLAM이 지도를 만드는 동안 텔레옵으로 조종해요.](yt:7RVY4gUWgz4@5:34)

4. 로봇이 스스로 주행하게 하기 전에 **Ctrl-C**로 텔레옵을 멈추세요. 그러지 않으면 텔레옵과 Nav2가
   속도 명령을 두고 다퉈요.

![Ctrl-C로 텔레옵을 멈췄어요.](yt:7RVY4gUWgz4@5:50#crop=0.5,0.8,0.5,0.2)

## 목표 지점으로 로봇 보내기

1. RViz 도구 모음에서 **Nav2 Goal**을 클릭하세요.

![Nav2 Goal 버튼.](yt:7RVY4gUWgz4@5:56#crop=0.43,0,0.57,0.25)

2. 로봇을 보내고 싶은 곳을 마우스 왼쪽 버튼으로 클릭한 채로 누르고 있으세요.
3. 도착했을 때 로봇이 향할 방향으로 드래그하세요. 녹색 화살표가 목표 지점을 보여 줘요.
4. 버튼을 놓으세요.

![클릭한 채로 드래그해요. 녹색 화살표가 목표 지점이에요.](yt:7RVY4gUWgz4@6:12#crop=0.43,0,0.57,0.9)

5. Nav2가 경로(가는 분홍색 선)를 계획하고 로봇이 그 경로를 따라가요. 도착하면 내비게이션 터미널에
   `Reached the goal!` / `Goal succeeded`가 출력돼요.

![Nav2가 경로를 계획하고 로봇이 그 경로를 따라가요.](yt:7RVY4gUWgz4@6:46)

6. 계속 목표 지점을 정하세요. LiDAR가 방의 새로운 부분을 볼 수 있도록, 탐색한(흰색) 영역의
   가장자리에 정하는 것이 좋아요.

<div class="pair" markdown="1">
![탐색하지 않은 구석으로 먼 목표 지점을 정해요.](yt:7RVY4gUWgz4@7:28#crop=0.43,0,0.57,0.9)
![Nav2가 가구를 피해 경로를 계획해요.](yt:7RVY4gUWgz4@7:32#crop=0.43,0,0.57,0.9)
</div>

!!! tip "로봇이 갇히면"
    Navigation 2 패널의 **Recoveries** 카운터가 올라가면, 사이드 패널을 열고 **Cancel**을 클릭한
    다음 더 가까운 목표 지점을 정하세요.

![목표 지점 취소하기.](yt:7RVY4gUWgz4@7:58#crop=0.43,0,0.57,0.9)

7. 벽이 닫힌 윤곽을 이루고 그 안에 회녹색이 남지 않을 때까지 반복하세요.

![완성된 지도.](yt:7RVY4gUWgz4@9:24)

!!! note
    `teleop_keyboard`로 방 전체의 지도를 직접 만들 수도 있어요. SLAM은 어느 쪽이든 동작해요.

## 지도 저장하기

1. 비어 있는 컨테이너 터미널에서 다음을 실행하세요.

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

![지도 저장 명령.](yt:7RVY4gUWgz4@9:46#crop=0.5,0.8,0.5,0.2)

2. `Map saved successfully`가 나올 때까지 기다리세요. `map.pgm`(지도 이미지)과 `map.yaml`(크기,
   해상도, 원점)이 `/root/maps`에 저장돼요. Windows에서는 `C:\maps`, Ubuntu에서는 `~/maps`예요.

![지도가 저장됐어요. /root/maps/map.pgm과 map.yaml.](yt:7RVY4gUWgz4@9:50#crop=0.5,0.8,0.5,0.2)

3. XnView에서 `map.pgm`을 열어 보세요.

![XnView에서 본 저장된 지도.](frames/living_room_map_viewed_in_xnview.jpg)

## 모두 종료하기

1. RViz를 닫으세요. `navigation.rviz`를 저장할지 물으면, 레이아웃을 바꾸려던 게 아니라면
   **Discard**를 클릭하세요.

![RViz를 닫을 때 Discard를 클릭해요.](yt:7RVY4gUWgz4@9:58#crop=0.43,0.3,0.4,0.2)

2. 내비게이션 터미널과 Gazebo 터미널에서 **Ctrl-C**를 누르고 종료될 때까지 기다리세요.
3. 각 컨테이너 터미널에서 `exit`를 입력하세요. `docker run`을 실행한 터미널에서 나가면 컨테이너가
   멈추고, `--rm` 때문에 삭제돼요. 지도는 PC의 `C:\maps`(또는 `~/maps`)에 안전하게 남아 있어요.

![exit로 컨테이너에서 나와요.](yt:7RVY4gUWgz4@10:06#crop=0.5,0.55,0.5,0.45)
