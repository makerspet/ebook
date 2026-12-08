# 1. 로봇 조립하기

동영상(영어): [How to Create a Self-Driving LiDAR Robot with Arduino, ESP32, ROS2](https://youtu.be/6GtjAB19GP8)
{: .video-link }

모터를 BDC-30P 드라이버 보드에 배선하고, 섀시를 조립하고, ESP32, 배터리, LiDAR를 장착한 다음
ESP32를 컴퓨터에 연결해요. 아직 소프트웨어는 필요 없어요. 순서를 알면 조립에 1시간 정도 걸려요.
처음 만든다면 시간을 더 잡으세요.

![완성된 로봇: ESP32, N20 모터, LiDAR.](yt:6GtjAB19GP8@0:05)

!!! note
    영상은 2025년 2월 기준의 설명이에요. “영상 촬영 이후 바뀐 점” 상자에는 브링업 및 문제 해결
    가이드([makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/))에서
    가져온 이후의 수정 사항을 더했어요.

## 키트 구성품과 필요한 공구

시작하기 전에 모든 부품을 펼쳐 놓으세요.

- **베이스 플레이트**(둥글고 흰색).
- **보드 지지대**(4개)와 **LiDAR 지지대**(4개).
- **캐스터 마운트**(2개), **롤러**와 롤러의 **금속 축**.
- **모터 클램프**(2개)와 **엔코더가 달린 N20 기어드 모터** 2개.
- **바퀴**(2개)와 **타이어**(2개).
- **모터 케이블**(2개): 한쪽 끝은 플러그, 다른 쪽 끝은 피복을 벗긴 전선.
- **BDC-30P 드라이버 보드**(오픈소스).
- **Maker's Pet ESP32-E 30핀 개발 보드 모듈**, 오리지널 30핀 ESP32 DOIT DevKit v1과 호환.
- **LDROBOT LD14P LiDAR**와 **브레이크아웃 케이블**.
- **LiDAR 스커트**(LiDAR를 고정하는 흰색 링).
- AA 건전지 6개용 **배터리 케이스**.
- 두 종류의 **M3 나사**: *접시머리 나사*(머리가 평평함)는 베이스 아래쪽에,
  *육각 버튼헤드 나사*(머리가 둥긂)는 나머지 모든 곳에 써요.

공구:

- 접시머리 나사와 스크루 터미널용 십자 드라이버(전동 드라이버는 선택 사항).
- 육각 버튼헤드 나사용 육각 렌치 또는 육각 비트.
- 와이어 스트리퍼.
- ESP32용 USB 케이블.

![펼쳐 놓은 키트.](yt:6GtjAB19GP8@0:16)

!!! tip "부품을 직접 출력하기"
    플라스틱 부품은 오픈소스예요. 부록 D에 출력 파일과 꼭 맞춰야 하는 슬라이서 설정 하나를
    정리해 두었어요.

## 모터 전선을 보드에 연결하기

보드를 손에 들고 있을 때 스크루 터미널 배선부터 하세요.

1. 보드의 전선 터미널 나사를 모두 끝까지 푸세요.

![모든 터미널을 끝까지 여세요.](frames/open_up_all_terminals.jpg)

2. 모터 전선의 피복을 8–10 mm 벗기세요.
3. 드러난 심선을 피복 위로 접어 넘기세요. 끝이 두꺼워져 더 단단히 물려요.
4. 드러난 심선이 **위쪽**을 향하게 전선을 끼우고 나사를 조이세요.

<div class="pair" markdown="1">
![금속 부분이 위로 오게 전선을 끼우세요.](yt:6GtjAB19GP8@0:31)
![터미널 나사를 조이세요.](frames/tighten_the_terminal_screw.jpg)
</div>

5. 나머지도 같은 방법으로 연결하세요. 모터 터미널 블록 하나에 모터 케이블 하나씩이에요. 전선을 하나씩 살짝 당겨 잘 고정됐는지 확인하세요.

<div class="keep" markdown="1">
두 모터 터미널 블록의 순서는 같아요.

| 터미널 | M2 | M1 | GND | ENCA | ENCB | +Venc |
|---|---|---|---|---|---|---|
| 전선 색 | 빨강 | 흰색 | 파랑 | 초록 | 노랑 | 검정 |
</div>

!!! note
    지금 출고되는 케이블의 색이에요. 재입고된 케이블은 색이 다를 수 있어요. 그럴 때는 플러그의
    핀 순서와 보드의 터미널 표시를 기준으로 하세요.

![두 모터 케이블을 모두 배선한 모습.](frames/bdc-30p-with-motor-wires-attached-on-both-sides.jpg)

!!! warning
    모터가 “동작하지 않는” 가장 흔한 원인은 헐거운 스크루 터미널이고, 피복을 벗긴 부분이 너무
    짧은 경우가 많아요. 확실하지 않으면 8–10 mm보다 길게 벗기세요([문제 해결](#troubleshooting-tips)
    참고).

## 섀시 조립하기

### 지지대

1. 짧은 쪽인 **보드 지지대** 4개를 **M3 접시머리 나사**로 베이스 플레이트에 고정하세요. 각
   지지대의 탭 방향은 그림과 같이 맞추세요. 지지대와 탭을 손으로 잡고 조심스럽게 돌려 맞추면 돼요.

<div class="pair" markdown="1">
![보드 지지대를 고정하세요.](frames/attach_board_posts_process.jpg)
![보드 지지대 4개를 모두 고정한 모습.](frames/attach_board_posts_result.jpg)
</div>

2. 더 긴 **LiDAR 지지대** 4개도 같은 방법으로, 그림과 같은 방향으로 고정하세요.

<div class="pair" markdown="1">
![LiDAR 지지대를 고정하세요.](frames/attach_lidar_posts_process.jpg)
![그림과 같은 방향으로 고정한 보드 지지대와 LiDAR 지지대.](frames/attach_lidar_posts_result.jpg)
</div>

### 캐스터 롤러

1. **캐스터 마운트** 2개를 **M3 육각 버튼헤드 나사**로 베이스 뒤쪽에 고정하되, 약간 느슨하게 두세요.

<div class="pair" markdown="1">
![캐스터 마운트를 고정하세요.](frames/attach_caster_mounts_process.jpg)
![캐스터 마운트를 고정한 모습.](frames/attach_caster_mounts_result.jpg)
</div>

2. 금속 축을 롤러에 끼워 넣으세요.
3. 축의 양 끝을 캐스터 마운트 2개에 끼우세요.
4. 캐스터 마운트 나사를 조이세요.
5. 롤러를 책상에 누른 채 베이스를 앞뒤로 굴려 롤러가 자유롭게 돌게 하세요.

<div class="pair" markdown="1">
![축을 롤러에 끼워 넣으세요.](frames/insert_roller_shaft_process.jpg)
![축의 양 끝을 캐스터 마운트에 끼우세요.](frames/attach_roller_process.jpg)
</div>

<div class="pair" markdown="1">
![롤러를 장착한 모습, 아래에서 본 모습.](frames/base_with_pcb_lidar_posts_and_roller_view_from_bottom.jpg)
![캐스터 마운트 나사를 조이세요.](frames/tighten_caster_screws_process.jpg)
</div>

<div class="pair" markdown="1">
![베이스를 굴려 롤러를 풀어 주세요.](frames/loosen_the_roller_process.jpg)
![지지대와 롤러를 장착한 모습, 위에서 본 모습.](frames/base_with_pcb_lidar_posts_and_roller_view_from_top.jpg)
</div>

### 모터

1. 각 모터를 클램프에 끼우고, 모터 앞면을 클램프와 나란히 맞추세요.
2. 축이 바깥쪽을 향하게 해서 각 모터를 **M3 접시머리 나사 3개**로 베이스에 고정하세요.
3. 너무 세게 조이지 마세요. 플라스틱 베이스가 휠 수 있어요.

<div class="pair" markdown="1">
![모터를 모터 클램프에 끼우세요.](yt:6GtjAB19GP8@1:42)
![모터를 베이스에 나사로 고정하세요. 너무 세게 조이지 마세요.](yt:6GtjAB19GP8@2:05)
</div>

![두 모터를 장착한 모습, 축이 바깥쪽을 향해요.](yt:6GtjAB19GP8@2:08.5)

<div class="keep" markdown="1">
!!! update "영상 촬영 이후 바뀐 점"
    보드 지지대의 탭이 모터에 닿지 않는지 확인하세요. 지지대가 모터를 누르면 모터가 막힐 수 있고,
    막힌 모터에 전원이 들어가면 타 버릴 수 있어요. 닿는다면 지지대를 돌려 탭이 모터를 피하게 하세요.

![보드 지지대의 탭이 모터에 닿지 않는지 확인하세요.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)
</div>

!!! update "영상 촬영 이후 바뀐 점"
    베이스를 비롯한 플라스틱이 휘면 모터 기어나 엔코더 디스크에 닿아 모터가 멈추고 타 버릴 수
    있어요. 모터 나사는 딱 맞을 정도까지만 조이세요.

### 바퀴

1. 바퀴에 이물질이 없는지 확인하세요.
2. 타이어를 바퀴의 홈에 한 바퀴 빙 둘러 끝까지 눌러 끼우세요.

<div class="pair" markdown="1">
![타이어를 바퀴에 끼우세요.](frames/attach_tire_process.jpg)
![손가락으로 타이어를 홈에 눌러 넣으세요.](frames/press_tire_in_using_your_fingers.jpg)
</div>

3. 모터 축의 평평한 면과, 그에 맞는 바퀴 허브 안쪽의 평평한 면을 찾으세요.

<div class="pair" markdown="1">
![모터 축의 평평한 면.](frames/motor_shaft_flat_being_pointed_out.jpg)
![바퀴 허브 안쪽의 평평한 면.](frames/wheel_shaft_pocket_flat_being_pointed_out.jpg)
</div>

4. 평평한 면끼리 맞추고 양손으로 바퀴를 축에 끝까지 밀어 넣으세요.
5. 바퀴를 손으로 돌려 어디에 닿지 않는지 확인하세요.

![양손으로 바퀴를 축에 끝까지 밀어 넣으세요. 바퀴가 잘 도는지 확인하세요.](frames/press_wheel_onto_shaft_fully_with_both_hands.jpg)

!!! update "영상 촬영 이후 바뀐 점"
    기어박스에 모래나 플라스틱 부스러기가 들어가면 기어가 걸려 모터가 타 버릴 수 있어요. 그래서
    바퀴와 허브를 먼저 깨끗이 하는 거예요.

## 보드 장착하기

1. 각 모터 케이블의 플러그를 모터 뒤쪽의 커넥터에 맞추고 살짝 눌러 끼우세요. 들어가지 않으면 억지로 밀지 말고 방향을 확인하세요.

<div class="pair" markdown="1">
![플러그를 모터의 커넥터에 맞추세요.](frames/align_plug_with_the_motors_receptacle.jpg)
![플러그를 살짝 눌러 끼우세요.](frames/press_plug_into_motor_receptable_gently.jpg)
</div>

2. 케이블을 보드 아래로 지나가게 하고, 모터 플러그 쪽에서 전선을 아래로 살짝 구부리세요.

![케이블을 보드 아래로 지나가게 하세요. 모터 플러그 쪽에서 전선을 아래로 살짝 구부리세요.](yt:6GtjAB19GP8@2:50)

3. **M3 육각 버튼헤드 나사 4개**로 보드를 지지대에 고정하세요.

![보드를 지지대에 고정하세요.](frames/attach_board_to_posts_using_screws.jpg)

!!! tip
    케이블을 꽂기 전에 모터의 커넥터를 확인하세요. 플라스틱 하우징이 핀에서 위로 빠져 있을 수
    있어요. [문제 해결](#troubleshooting-tips)을 참고하세요.

## 배터리 연결하기

1. 배터리 케이스의 전선을 `+BAT`, `GND`, `ExtVmot` 스크루 터미널에 연결하세요. 빨간 선은 `+BAT`, 검은 선은 `GND`예요.
2. 전원을 켜기 **전에** 극성을 확인하세요. 극성이 반대면 보드가 타 버려요.
3. 이번에는 벗긴 심선을 접어 넘기지 **말고** 그대로 곧게 끼우세요.

![스크루 터미널에 연결한 배터리 전선: 빨간 선은 +BAT, 검은 선은 GND.](frames/positive_and_negative_battery_wires_attached_to_board_screw_terminals.jpg)


## ESP32 모듈 끼우기

**Maker's Pet ESP32-E 30핀 개발 보드 모듈**을 USB 커넥터가 **배터리 스크루 터미널** 쪽을
향하게 해서 보드의 소켓에 끼우세요. 끝까지 누르기 전에 확인하세요. 거꾸로 끼우면 엉뚱한 전원 핀에
전원이 들어가요.

![ESP32 모듈을 끼우세요. 방향을 확인하세요.](frames/check_the_module_orientation.jpg)

!!! note
    저는 오리지널 30핀 ESP32 DOIT DevKit v1과 호환되는 Maker's Pet ESP32-E로 키트를 테스트하고
    지원해요. 다른 제조사의 클론도 동작할 수 있지만 지원하지 않아요.

## LiDAR 준비하기

1. **M3 육각 버튼헤드 나사 3개**로 **LiDAR 스커트**를 LiDAR에 틈 없이 고정하세요.

<div class="pair" markdown="1">
![LiDAR 스커트를 고정하세요.](frames/attach_lidar_skirt.jpg)
![스커트와 LiDAR 사이에 틈이 없어야 해요.](yt:6GtjAB19GP8@3:40.5)
</div>

## 배터리

1. 보드의 전원 스위치가 **OFF**인지 확인하세요.
2. 케이스에 AA 건전지 6개를 넣고 그림과 같이 베이스에 올려놓으세요.

<div class="pair" markdown="1">
![전원 스위치가 OFF인지 확인하세요.](frames/make_sure_power_switch_is_off.jpg)
![배터리 케이스를 올려놓으세요.](frames/place_the_battery.jpg)
</div>

!!! update "영상 촬영 이후 바뀐 점: 18650 충전지 홀더 개조"
    BDC-30P는 **충전이 안 되는 알카라인** 건전지(AA 6개)용으로 설계됐고 충전지 보호 회로가 없어요.
    충전지는 잘못 다루면 위험할 수 있어요. **충전지 사용에 따른 책임은 사용자에게 있어요.**

    그래도 2셀 18650 홀더(120 mm 베이스에 맞아요)를 쓴다면:

    - **보호 회로가 있는** 배터리(단락, 과전류, 과충전, 과방전 보호)만 **직렬로** 연결해 쓰세요.
    - 배터리는 홀더에서 꺼내 별도의 충전기로 충전하세요.
    - 연속 3 A, 피크 5 A 정도를 견디는 배터리를 고르세요.
    - 뒤쪽 지지대는 베이스의 **바깥쪽 여분 구멍**에 장착하세요.
    - 배터리 홀더 스토퍼를 배터리 뒤쪽 여분 구멍 2개에 M3 접시머리 나사 2개로 장착하세요.
    - 바뀐 뒤쪽 지지대 위치에 맞는 **폭이 넓은 LiDAR 스커트**를 쓰세요.

![18650 배터리 홀더 개조.](https://makerspet.com/wp-content/uploads/2026/04/Mini_with_BDC_30P_18650_battery_holder.webp)

## LiDAR 연결하기

1. LiDAR 브레이크아웃 케이블의 전선을 보드의 `LIDAR` 헤더에 연결하세요.

    | 헤더 핀 | GND | TX | PWM | +5V |
    |---|---|---|---|---|
    | 전선 색 | 검정 | 노랑 | 빨강 | 초록 |

    재입고된 케이블은 색이 다를 수 있어요. 핀 표시를 기준으로 하세요.

![LiDAR 전선을 보드에 연결하세요.](frames/connect_lidar_wires.jpg)

2. 플러그를 LiDAR의 커넥터에 맞추고 딸깍 소리가 날 때까지 살짝 밀어 넣으세요.
3. 전선을 깔끔하게 접고 LiDAR를 로봇 위에 올려놓으세요.

<div class="pair" markdown="1">
![플러그를 맞추고 딸깍 소리가 날 때까지 살짝 밀어 넣으세요.](frames/align_plug_with_lidar_connector_and_push_plug_in_gently_until_click.jpg)
![전선을 접고 LiDAR를 올려놓으세요.](frames/fold_wires_and_place_lidar.jpg)
</div>

펌웨어를 업로드할 때까지는 LiDAR를 고정하지 마세요.


## 컴퓨터에 연결하기

ESP32-E의 USB 커넥터에 손이 닿도록, LiDAR를 보드에 연결한 채로 책상 옆에 조심스럽게 내려놓으세요.
USB 케이블로 ESP32를 컴퓨터에 연결하세요. 이제 펌웨어를 업로드할 준비가 됐어요.

![펌웨어 업로드 준비 완료!](yt:6GtjAB19GP8@4:32)

!!! tip
    컴퓨터가 ESP32를 인식하지 못하면 다른 USB 케이블을 써 보세요. 전원만 공급하는 케이블도 있어요.

## 문제 해결 팁 {: #troubleshooting-tips }

**스크루 터미널 연결이 불량해요.** 대개 피복을 벗긴 부분이 너무 짧아서예요. 영상보다 더 길게
벗기세요.

![영상보다 더 길게 피복을 벗기세요.](frames/even_longer_than_shown.jpg)

**나사가 플라스틱에 고정되지 않아요.** 너무 세게 조여 나사산이 망가진 거예요. 구멍에 작은 나무
조각을 밀어 넣고 나사를 다시 조이세요.

![나무 조각을 끼워 나사산을 살리세요.](frames/insert_a_splinter_to_fix_thread.jpg)

**모터 커넥터 하우징이 위로 빠졌어요.** 플라스틱 하우징이 커넥터 핀에서 위로 빠질 수 있어요.
케이블을 꽂기 전에 끝까지 다시 눌러 내리세요.

![커넥터 하우징이 위로 다 빠진 모습. 다시 눌러 내리세요.](frames/slide_connector_housing_up_fully.jpg)

**모터 하나는 돌고 다른 하나는 안 돌아요.** 두 모터의 연결을 서로 바꿔 보세요. 문제가 반대쪽으로
옮겨 가면 모터(또는 케이블)가 원인이고, 그대로면 그쪽 스크루 터미널을 확인하세요.

![두 모터의 연결을 서로 바꾸세요.](frames/swap_two_motors_connections.jpg)

**초록색 엔코더 불빛을 확인하세요.** 배터리를 켜면 각 모터의 엔코더 보드에 초록 불이 들어와야
해요. 하나가 꺼져 있으면 그 엔코더에 전원이 없는 거예요. 배터리, 스위치, 그리고 모터와 케이블,
케이블과 보드 사이의 연결을 확인하세요.

![모터 엔코더 불빛을 확인하세요.](frames/check_motor_encoder_lights.jpg)

!!! update "영상 촬영 이후 바뀐 점: 가이드의 추가 모터 점검 항목"
    - **보드 지지대의 탭이 모터에 닿지** 않을 것(*모터* 참고).
    - **전원 스위치가 ON**이고 배터리가 연결돼 있으며 방전되지 않았을 것. ESP32의 전원 LED가 켜져야 해요.
    - 모터 전선이 **올바른 스크루 터미널**에 연결돼 있고, 끊어지거나 헐거운 선이 없을 것.
    - **기어박스에 이물질이 없을 것.** 이물질은 기어를 꽉 물게 해 모터를 태울 수 있어요.
    - **모터 나사를 너무 세게 조이지 않았을 것.** 휜 플라스틱이 기어나 엔코더 디스크에 걸릴 수 있어요.
    - 자석을 살짝 돌려 모터의 중심 축을 돌려 보세요. 자유롭게 돌아야 해요. 돌지 않으면 모터나 기어박스가 걸렸을 수 있어요.
    - 엔코더 센서가 휘어 엔코더 휠에 닿을 수 있어요. 조심스럽게 다시 펴고 엔코더 자석이 자유롭게 도는지 확인하세요.
    - 모터의 엔코더 자석에 쓸리는 케이블이 없을 것.

    최대 속도로만 돌거나 한 방향으로만 도는 모터처럼 펌웨어와 ROS2가 실행 중이어야 하는 점검은
    브링업 장에 있어요.

!!! update "영상 촬영 이후 바뀐 점: 배터리를 연결했는데 전원이 들어오지 않을 때"
    - 보드의 ON/OFF 스위치를 확인하세요.
    - 배터리 전선이 올바른 터미널에 접촉이 잘되게 연결됐는지 확인하고, 보드의 전원 터미널에서 전압을 재 보세요.
    - **극성**을 확인하세요. 극성이 반대면 보드가 타 버려요.
    - 건전지가 홀더에 잘 접촉하는지 확인하고(빡빡한 건전지는 살짝 흔들어 주세요) 하나씩 전압을 재 보세요.

다음은 소프트웨어를 설치하고 펌웨어를 업로드할 차례예요.

![완성된 로봇. 즐겁게 만들어 보세요!](frames/the_finished_robot.jpg)
