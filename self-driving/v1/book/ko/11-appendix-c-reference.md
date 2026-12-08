# 부록 C. 빠른 참조

## 로봇 소프트웨어 시작하기

**Windows(PowerShell).** 먼저 Docker Desktop과 X 서버(XLaunch, 디스플레이 번호 0)를 시작하세요.

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu(터미널).**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**실행 중인 컨테이너에서 셸 하나 더 열기**(Ubuntu에서는 앞에 `sudo`를 붙이세요):

```
docker exec -it makerspet bash
```

**아직 실행 중인 컨테이너 중지하기**(예: `exit` 없이 창을 닫은 경우):

```
docker container stop makerspet
```

**컨테이너 안에서 바꾼 내용 유지하기:**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## ROS 2 명령어(컨테이너 안에서)

| 작업 | 명령어 |
|---|---|
| 실제 로봇에 연결 | `ros2 launch kaiaai_bringup physical.launch.py` |
| 키보드로 조종 | `ros2 run kaiaai_teleop teleop_keyboard` |
| RViz에서 LiDAR 스캔 보기 | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| 조종하면서 지도 작성(SLAM + Nav2) | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| 자동 탐색 | `ros2 launch explore_lite explore.launch.py` |
| 지도 저장 | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| 저장된 지도에서 내비게이션 | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| 시뮬레이션 시작(Gazebo) | `ros2 launch kaiaai_gazebo world.launch.py` |
| 시뮬레이션에서 지도 작성 | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| 로봇 파라미터 읽기 | `ros2 param get /pet motor.encoder.ppr` |

더 많은 명령어는 [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)의 명령어 치트 시트에
있어요. 컨테이너가 시작할 때 이 링크를 출력해요.

## 텔레옵 키

| 키 | 동작 |
|---|---|
| `w` / `x` | 전진 속도 높이기 / 낮추기(`x`를 계속 누르면 후진) |
| `a` / `d` | 왼쪽 / 오른쪽으로 더 빠르게 회전 |
| `s` | 회전을 멈추고 직진 유지 |
| `Space` | 정지 |
| `Ctrl-C` | 종료 |

## ESP32 상태 LED

| LED | 의미 |
|---|---|
| 계속 켜짐 | WiFi 설정(AP) 모드: `KAIA.AI` 네트워크에 접속한 뒤 브라우저에서 http://192.168.4.1 열기 |
| 1초에 한 번씩 느리게 깜박임 | WiFi에 연결하는 중 |
| 20초에 한 번씩 아주 느리게 깜박임 | WiFi에 연결됨, ROS 2 PC에 연결하는 중 |
| 빠르게 깜박임 | ROS 2 PC에 연결됨 |

**WiFi 설정 초기화:** ESP32의 리셋(EN) 버튼을 눌렀다 떼고, 1초 안에 BOOT 버튼을 LED가 계속 켜질
때까지 길게 누르세요. BOOT를 떼면 ESP32가 WiFi 설정 모드로 다시 시작해요.

## 이 책에서 사용한 버전

| 항목 | 버전 |
|---|---|
| Arduino IDE | 1.8.19(권장) 또는 2.x |
| ESP32 보드 패키지(esp32 by Espressif) | 2.0.17. 2.0.15와 3.x는 피하세요 |
| 로봇 펌웨어 | Kaia.ai 0.8.x(`-iron`) |
| ROS 2 | Iron, Docker 이미지 `kaiaai/kaiaai:iron`(Jazzy: `kaiaai/kaiaai:jazzy`) |
| PC 운영체제 | WSL2를 사용하는 Windows 10/11 또는 Ubuntu 22.04 |

## 링크

**안내와 도움말**

- 동영상 강좌 재생목록: [youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- 최신 조립 가이드와 FAQ: [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- 시뮬레이션 튜토리얼: [makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- 지원 포럼: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord: [discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**소프트웨어와 설정**

- 로봇 펌웨어: [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- ROS 2 패키지와 명령어 치트 시트: [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- 로봇 모델, 내비게이션, 텔레옵 설정: [github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- 기본 `config.yaml`(BDC-30P): [github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- 설정 파일 레퍼런스: [blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- 네이티브 설치 스크립트(Docker 없이): [github.com/kaiaai/install](https://github.com/kaiaai/install)

**다른 LiDAR**

- [YDLIDAR X3, X3PRO, X2, X2L, X4, SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A, 2B, 2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**3D 프린팅**

출력 파일과 Fusion 360 모델: [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)의
“Download Files for 3D Printing” 섹션. 부록 D를 참고하세요.
