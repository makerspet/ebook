# Korean edition: glossary

Every translator of the Korean edition (`book/ko/`) reads this first, together with
`book/i18n/TRANSLATION.md`, and uses these terms consistently.

## Voice

- Polite 해요체 throughout. Steps are short -세요 imperatives: "연결하세요", "열어 주세요" only where
  the English stresses a request. Explanations end in -해요/-예요/-돼요 ("ESP32는 5 GHz를 사용할 수
  없어요"). No 합니다체 in the chapters (the colophon in `template.html` may use it).
- The author speaks in the first person, humble form: 저/제 ("제 Maker's Pet 동영상 강좌").
- Concise, the way a Korean maker or teacher writes a lab handout. Don't add explanations; keep every
  fact, number and warning.
- Bullet items that are noun phrases in English stay noun phrases ("PC 키보드로 수동 조종");
  sentences stay sentences.

## Typography

- Korean uses spaces, so text may be hard-wrapped, but only at a space (never inside a word or
  between a word and its particle).
- ASCII punctuation: . , : ? ! ( ). No space before `(`: "Serial Monitor(시리얼 모니터)",
  "설치한 다음(2장 또는 8장)". Colon: no space before, one after.
- Quote prose and English on-screen text with “ ”: “Download Files for 3D Printing” 섹션.
- Particles attach directly to Latin words, numbers and inline code, chosen by the Korean
  pronunciation: ESP32를, LiDAR를(라이다), ROS 2를, PC를/PC가, Docker를, WiFi에, Ubuntu를,
  Arduino IDE를, `ros2`로, Maker's Pet은(펫). Bold labels too: **Upload**를 클릭하세요.
- A space between a number and a measurement unit, as in the English (120 mm, 2.4 GHz, 0.25 m);
  versions and decimals unchanged (2.0.17). Counts use Korean counters: "AA 건전지 6개",
  "N20 기어드 모터 2개", "30핀". Durations in prose and in the preface video column: 5분, 1시간.
- Never put a particle right after a bare URL (it would glue to the link); rephrase or use a
  Markdown link.
- Callouts without a title (`!!! tip`, `!!! note`, `!!! warning`) stay untitled.

## Recurring lines

| English | 한국어 |
|---|---|
| `Video: [title](url)` | `동영상(영어): [title](url)` |
| `Companion article: [title](url)` | `관련 글(영어): [title](url)` |
| `!!! update "Since the video was recorded"` | `!!! update "영상 촬영 이후 바뀐 점"` |
| `!!! update "Since the video was recorded: X"` | `!!! update "영상 촬영 이후 바뀐 점: X"` |
| `!!! draft "Question for Ilia"` | `!!! draft "Ilia에게 질문"` |
| Chapter 3 / Chapters 6 and 7 | 3장 / 6장과 7장 (no 제, no space) |
| Appendix B | 부록 B (space before the letter) |
| Chapters 1 → 2 → 3 | 1장 → 2장 → 3장 |
| tip / note / warning (callout words, `edition.txt`) | 팁 / 참고 / 경고 |
| Happy building! | 즐겁게 만들어 보세요! |

## Chapter and appendix titles

Use these exactly as the `# ` heading of each file, in the preface table and in cross references.

| File | English | 한국어 heading |
|---|---|---|
| 00-preface.md | About This Book | `# 이 책에 대하여` |
| 01-assembly.md | 1. Assemble the Robot | `# 1. 로봇 조립하기` |
| 02-windows-software.md | 2. Set Up the Software on a Windows PC | `# 2. Windows PC에 소프트웨어 설치하기` |
| 03-bring-up.md | 3. Upload the Firmware and Bring Up the Robot | `# 3. 펌웨어를 업로드하고 로봇 브링업하기` |
| 04-manual-mapping.md | 4. Map Your Place by Driving the Robot | `# 4. 로봇을 조종해 지도 만들기` |
| 05-self-driving.md | 5. Let the Robot Explore and Self-Drive | `# 5. 로봇이 스스로 탐색하고 주행하게 하기` |
| 06-simulation.md | 6. Practice in Simulation (No Robot Needed) | `# 6. 시뮬레이션으로 연습하기(로봇 없이)` |
| 07-programming.md | 7. Program Your Robot | `# 7. 로봇 프로그래밍하기` |
| 08-ubuntu.md | 8. Using an Ubuntu PC Instead | `# 8. Ubuntu PC를 사용하는 경우` |
| 09-appendix-a-ubuntu-vm.md | Appendix A. Run Ubuntu in a Virtual Machine on Windows | `# 부록 A. Windows 가상 머신에서 Ubuntu 실행하기` |
| 10-appendix-b-troubleshooting.md | Appendix B. Troubleshooting and FAQ | `# 부록 B. 문제 해결과 FAQ` |
| 11-appendix-c-reference.md | Appendix C. Quick Reference | `# 부록 C. 빠른 참조` |
| 12-appendix-d-3d-printing.md | Appendix D. 3D Print the Robot Parts | `# 부록 D. 로봇 부품 3D 프린팅하기` |

The preface table, like the English, shortens chapter 6 to "6. 시뮬레이션으로 연습하기".

## Terms (use consistently)

| English | 한국어 |
|---|---|
| Build, Program a Self-Driving Robot (book) | 자율주행 로봇 만들기와 프로그래밍 |
| self-driving robot / self-drive | 자율주행 로봇 / 스스로 주행하다, 자율주행 |
| build pack / kit | 조립 키트 / 키트 |
| builder (someone who built the kit) | 키트를 만든 분들 |
| board (PCB) / driver board | 보드 / 드라이버 보드 |
| dev kit module (ESP32) | 개발 보드 (모듈); "30-pin dev kit module" → 30핀 개발 보드 모듈 |
| microcontroller | 마이크로컨트롤러 |
| screw terminal | 스크루 터미널 |
| connector / header (pins) | 커넥터 / 헤더 (핀 헤더); "`LIDAR` header" → `LIDAR` 헤더 |
| breakout cable / motor cable | 브레이크아웃 케이블 / 모터 케이블 |
| base plate / base | 베이스 플레이트 / 베이스 |
| board posts / LiDAR posts | 보드 지지대 / LiDAR 지지대 |
| caster roller / caster mounts | 캐스터 롤러 / 캐스터 마운트 |
| motor clamp | 모터 클램프 |
| wheel / tire | 바퀴 / 타이어 |
| LiDAR skirt / wider LiDAR skirt | LiDAR 스커트 / 폭이 넓은 LiDAR 스커트 |
| battery case / AA batteries / alkaline | 배터리 케이스 / AA 건전지 / 알카라인 건전지 |
| 18650 cells / rechargeable cells | 18650 배터리 / 충전지 |
| battery holder / backstop | 배터리 홀더 / 스토퍼 (배터리 홀더 스토퍼) |
| power switch | 전원 스위치 |
| countersunk / hex button screws | 접시머리 나사 / 육각 버튼헤드 나사 |
| hex key / hex bit | 육각 렌치 / 육각 비트 |
| screwdriver | 드라이버 (screwdriver; "작은 드라이버") |
| wire stripper | 와이어 스트리퍼 |
| gear motor / gearbox / shaft | 기어드 모터 / 기어박스 / 축 |
| encoder | 엔코더 |
| firmware / sketch / sketch data | 펌웨어 / 스케치 / 스케치 데이터 |
| upload (to the ESP32) | 업로드하다 (업로드) |
| flash (the ESP32) | 펌웨어를 업로드하다; "flash" alone → 플래시하다 only where upload doesn't fit |
| compile | 컴파일하다 |
| Serial Monitor | Serial Monitor(시리얼 모니터) on first use, then Serial Monitor |
| COM port / serial port | COM 포트 / 시리얼 포트 |
| board package (Arduino, "esp32 by Espressif") | 보드 패키지 |
| library | 라이브러리 |
| container (Docker) / image | 컨테이너 / 이미지 |
| commit a container | 컨테이너를 커밋하다 (바뀐 내용을 이미지에 저장) |
| shell / terminal / pane | 셸 / 터미널 / 분할 창 |
| X server | X 서버 |
| virtual machine (VM) | 가상 머신(VM) |
| install / set up | 설치하다 / 설정하다 |
| teleoperation / teleop | 원격 조종 / 텔레옵 (`teleop_keyboard`, "Teleop keys" → 텔레옵 키) |
| drive (the robot by keyboard) | 조종하다 |
| map / mapping / to map | 지도 / 지도 작성(매핑) / 지도를 만들다 |
| SLAM, Nav2, ROS 2, RViz, Gazebo, LiDAR, WiFi, PC, Docker, WSL2, Arduino IDE, PowerShell | unchanged |
| frontier exploration | 프런티어 탐색 |
| navigation / navigate | 내비게이션 / 이동하다(내비게이션하다) |
| localization / pose / odometry | 위치 추정 / 포즈 / 오도메트리 |
| obstacle / path planning | 장애물 / 경로 계획 |
| costmap / inflation radius | 코스트맵 / 인플레이션 반경(inflation radius) |
| goal (Nav2) | 목표 지점 (on-screen **Nav2 Goal** unchanged) |
| node / topic / service / message | 노드 / 토픽 / 서비스 / 메시지 |
| parameter / launch file / package | 파라미터 / launch 파일 / 패키지 |
| scan (LiDAR) | 스캔 |
| simulation / simulated robot / simulator | 시뮬레이션 / 시뮬레이션 로봇 / 시뮬레이터 |
| troubleshooting / FAQ | 문제 해결 / FAQ |
| bring-up / bring up the robot | 브링업 / 로봇을 브링업하다 |
| AP mode / hotspot | AP 모드 / 핫스팟 |
| client isolation | 클라이언트 격리 ("client isolation") |
| WiFi settings / WiFi configuration mode | WiFi 설정 / WiFi 설정 모드 |
| activity LED / solid on / blink | 상태 LED / 계속 켜짐 / 깜박임 |
| LED codes | LED 표시 |
| reset (EN) button / BOOT button | 리셋(EN) 버튼 / BOOT 버튼 |
| press and hold / press and release | 길게 누르다 / 눌렀다 떼다 |
| command cheat sheet | 명령어 치트 시트 |
| quick reference | 빠른 참조 |
| open source / fork (a repo) | 오픈소스 / 포크하다 |
| support forum | 지원 포럼 |
| build guide / build notes | 조립 가이드 / 조립 노트 |
| video course / playlist | 동영상 강좌 / 재생목록 |
| AI assistant / AI coding assistant | AI 어시스턴트 / AI 코딩 어시스턴트 |
| program "Face the closest object" | 가장 가까운 물체 바라보기 |
| program "Follow me" | 따라오기 |
| 3D print / print files | 3D 프린팅(출력) / 출력 파일 |
| slicer / seam / Seam Position | 슬라이서 / 심(seam) / **Seam Position** (on-screen) |
| filament, PLA, PETG, 3MF | 필라멘트; PLA, PETG, 3MF unchanged |
| workbench | 작업대 |
| "Since the video was recorded" (callout title) | "영상 촬영 이후 바뀐 점" |
| "Question for Ilia" (draft title) | "Ilia에게 질문" |
