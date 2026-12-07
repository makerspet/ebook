# 1. 组装机器人

视频（英文）：[How to Create a Self-Driving LiDAR Robot with Arduino, ESP32, ROS2](https://youtu.be/6GtjAB19GP8)
{: .video-link }

你将把电机接到 BDC-30P 驱动板上，组装底盘，装上 ESP32、电池和激光雷达，然后把 ESP32 连到电脑。这一步还不需要任何软件。熟悉步骤后，组装大约需要一小时；第一次做请多留些时间。

![做好的机器人：ESP32、N20 电机和激光雷达。](yt:6GtjAB19GP8@0:05)

!!! note
    视频展示的是 2025 年 2 月版的说明。“视频录制后的更新”方框补充了上电调试与故障排除指南（[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/)）中后来的修正。

## 套件清单和所需工具

开始前，先把所有零件摆出来：

- **底板**（圆形，白色）。
- **电路板支柱**（4 根）和**雷达支柱**（4 根）。
- **滚轮支架**（2 个）、**滚轮**及其**金属轴**。
- **电机压板**（2 个）和两个**带编码器的 N20 减速电机**。
- **车轮**（2 个）和**轮胎**（2 个）。
- **电机线**（2 根）：一端是插头，另一端是散线。
- **BDC-30P 驱动板**（开源）。
- **Maker's Pet ESP32-E 30 针开发板**，与原版 30 针 ESP32 DOIT DevKit v1 兼容。
- **LDROBOT LD14P 激光雷达**及其**转接线**。
- **雷达围圈**（固定激光雷达的白色圆环）。
- 装 6 节 5 号（AA）电池的**电池盒**。
- 两种 **M3 螺丝**：*沉头*（平头）螺丝用在底板下面；*内六角圆头*螺丝用在其他所有地方。

工具：

- 一把十字螺丝刀，用于沉头螺丝和螺丝接线端子（电动螺丝刀可选）。
- 一把内六角扳手或内六角批头，用于内六角圆头螺丝。
- 一把剥线钳。
- 一根连接 ESP32 的 USB 数据线。

![摆开的套件。](yt:6GtjAB19GP8@0:16)

!!! tip "自己打印零件"
    塑料件是开源的。附录 D 列出了打印文件和唯一需要注意的切片软件设置。

## 把电机线接到电路板上

先趁电路板还拿在手里，把螺丝接线端子接好。

1. 把板子上所有接线端子的螺丝完全拧开。

![把所有端子完全拧开。](frames/open_up_all_terminals.jpg)

2. 把电机线的绝缘层剥掉 8–10 mm。
3. 把裸露的铜丝向后折，贴在绝缘层上。末端变粗后夹得更牢。
4. 让裸露的铜丝朝**上**插入导线，拧紧螺丝。

<div class="pair" markdown="1">
![插入导线，金属部分朝上。](yt:6GtjAB19GP8@0:31)
![拧紧端子螺丝。](frames/tighten_the_terminal_screw.jpg)
</div>

5. 用同样的方法接好其余导线，每个电机端子排接一根电机线。轻轻拉一下每根线，确认接牢了。

<div class="keep" markdown="1">
两个电机端子排的顺序相同：

| 端子 | M2 | M1 | GND | ENCA | ENCB | +Venc |
|---|---|---|---|---|---|---|
| 线色 | 红 | 白 | 蓝 | 绿 | 黄 | 黑 |
</div>

!!! note
    这是目前发货的线的颜色。补货的线颜色可能不同；如果不同，以插头上的针脚顺序和板子上的端子标识为准。

![两根电机线都已接好。](frames/bdc-30p-with-motor-wires-attached-on-both-sides.jpg)

!!! warning
    螺丝接线端子松动是电机“不转”最常见的原因，往往是因为剥线太短。拿不准时，剥得比 8–10 mm 更长一些（见[故障排除](#troubleshooting-tips)）。

## 组装底盘

### 支柱

1. 用**M3 沉头螺丝**把四根较短的**电路板支柱**装到底板上。按图示调整每根支柱凸片的方向：用手捏住支柱和凸片，小心地拧到位。

<div class="pair" markdown="1">
![安装电路板支柱。](frames/attach_board_posts_process.jpg)
![四根电路板支柱都已装好。](frames/attach_board_posts_result.jpg)
</div>

2. 用同样的方法装上四根较长的**雷达支柱**，方向如图所示。

<div class="pair" markdown="1">
![安装雷达支柱。](frames/attach_lidar_posts_process.jpg)
![电路板支柱和雷达支柱已装好，方向如图所示。](frames/attach_lidar_posts_result.jpg)
</div>

### 万向滚轮

1. 用**M3 内六角圆头螺丝**把两个**滚轮支架**装到底板后部，先不要拧太紧。

<div class="pair" markdown="1">
![安装滚轮支架。](frames/attach_caster_mounts_process.jpg)
![滚轮支架已装好。](frames/attach_caster_mounts_result.jpg)
</div>

2. 把金属轴穿过滚轮。
3. 把轴的两端放进两个滚轮支架。
4. 拧紧滚轮支架的螺丝。
5. 把滚轮压在桌面上，来回推动底板，直到滚轮能自由转动。

<div class="pair" markdown="1">
![把轴穿过滚轮。](frames/insert_roller_shaft_process.jpg)
![把轴的两端放进滚轮支架。](frames/attach_roller_process.jpg)
</div>

<div class="pair" markdown="1">
![滚轮已装好，底部视图。](frames/base_with_pcb_lidar_posts_and_roller_view_from_bottom.jpg)
![拧紧滚轮支架的螺丝。](frames/tighten_caster_screws_process.jpg)
</div>

<div class="pair" markdown="1">
![推动底板，让滚轮转动顺滑。](frames/loosen_the_roller_process.jpg)
![支柱和滚轮已装好，顶部视图。](frames/base_with_pcb_lidar_posts_and_roller_view_from_top.jpg)
</div>

### 电机

1. 把每个电机装进电机压板，电机前端面与压板齐平。
2. 用**三颗 M3 沉头螺丝**把每个电机固定到底板上，电机轴朝外。
3. 不要拧得太紧，否则可能把塑料底板压弯。

<div class="pair" markdown="1">
![把电机装进电机压板。](yt:6GtjAB19GP8@1:42)
![把电机拧到底板上，不要拧太紧。](yt:6GtjAB19GP8@2:05)
</div>

![两个电机都已装好，轴朝外。](yt:6GtjAB19GP8@2:08.5)

<div class="keep" markdown="1">
!!! update "视频录制后的更新"
    检查电路板支柱的凸片没有碰到电机。支柱压住电机会卡住它，被卡住的电机通电后可能烧毁。如果碰到了，转动支柱，让凸片转开。

![确认电路板支柱的凸片没有碰到电机。](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)
</div>

!!! update "视频录制后的更新"
    塑料件（包括底板）变形后可能蹭到电机齿轮或编码器码盘，导致电机堵转并烧毁。电机螺丝拧到刚好贴紧即可。

### 车轮

1. 确认每个车轮上没有杂物。
2. 把轮胎沿一圈完全压进车轮的槽里。

<div class="pair" markdown="1">
![把轮胎套到车轮上。](frames/attach_tire_process.jpg)
![用手指把轮胎压进槽里。](frames/press_tire_in_using_your_fingers.jpg)
</div>

3. 找到电机轴上的平面，以及车轮轴孔里对应的平面。

<div class="pair" markdown="1">
![电机轴上的平面。](frames/motor_shaft_flat_being_pointed_out.jpg)
![车轮轴孔里的平面。](frames/wheel_shaft_pocket_flat_being_pointed_out.jpg)
</div>

4. 对准两个平面，用双手把车轮完全压到轴上。
5. 用手转动每个车轮，确认没有摩擦。

![用双手把车轮完全压到轴上。检查车轮转动。](frames/press_wheel_onto_shaft_fully_with_both_hands.jpg)

!!! update "视频录制后的更新"
    齿轮箱里的砂粒或塑料屑会卡住齿轮、烧毁电机。所以要先把车轮和轴孔清理干净。

## 安装电路板

1. 把每根电机线的插头对准电机背面的插座，轻轻插入。如果插不进去，检查是否对准，不要硬插。

<div class="pair" markdown="1">
![把插头对准电机的插座。](frames/align_plug_with_the_motors_receptacle.jpg)
![轻轻插入插头。](frames/press_plug_into_motor_receptable_gently.jpg)
</div>

2. 把线从电路板下面走，在电机插头处把导线轻轻向下弯。

![线从电路板下面走。在电机插头处把导线轻轻向下弯。](yt:6GtjAB19GP8@2:50)

3. 用**四颗 M3 内六角圆头螺丝**把电路板固定到支柱上。

![把电路板固定到支柱上。](frames/attach_board_to_posts_using_screws.jpg)

!!! tip
    插每根线之前，先检查电机的插座：它的塑料外壳可能会从针脚上滑出来。见[故障排除](#troubleshooting-tips)。

## 连接电池

1. 把电池盒的导线接到 `+BAT`、`GND`、`ExtVmot` 螺丝接线端子上：红线接 `+BAT`，黑线接 `GND`。
2. 打开电源**之前**检查极性。极性接反会烧毁电路板。
3. 这次**不要**把剥好的铜丝向后折，直接插入即可。

![电池线接在螺丝接线端子上：红线接 +BAT，黑线接 GND。](frames/positive_and_negative_battery_wires_attached_to_board_screw_terminals.jpg)


## 插入 ESP32 开发板

把 **Maker's Pet ESP32-E 30 针开发板**插进电路板的插座，USB 接口朝向**电池螺丝接线端子**。完全按下去之前先检查方向：插反了，电源针脚就接错了。

![插入 ESP32 开发板。检查方向。](frames/check_the_module_orientation.jpg)

!!! note
    我用 Maker's Pet ESP32-E 测试并支持这个套件，它与原版 30 针 ESP32 DOIT DevKit v1 兼容。其他厂家的仿制板也许能用，但不在支持范围内。

## 准备激光雷达

1. 用**三颗 M3 内六角圆头螺丝**把**雷达围圈**装到激光雷达上，不要留缝隙。

<div class="pair" markdown="1">
![安装雷达围圈。](frames/attach_lidar_skirt.jpg)
![围圈和激光雷达之间没有缝隙。](yt:6GtjAB19GP8@3:40.5)
</div>

## 电池

1. 确认电路板的电源开关处于 **OFF**（关）。
2. 把 6 节 5 号电池装进电池盒，按图示放到底板上。

<div class="pair" markdown="1">
![确认电源开关处于 OFF。](frames/make_sure_power_switch_is_off.jpg)
![放好电池盒。](frames/place_the_battery.jpg)
</div>

!!! update "视频录制后的更新：18650 充电电池盒改装"
    BDC-30P 是为**一次性碱性**电池（6 节 5 号）设计的，对充电电池没有任何保护，而充电电池使用不当可能有危险。**使用充电电池的风险由你自行承担。**

    如果你仍要使用两节 18650 电池盒（它能装在 120 mm 底板上）：

    - 只用**带保护板**的电池（短路、过流、过充和过放保护），**串联**连接。
    - 把电池从电池盒中取出，用你自己的充电器充电。
    - 选择持续放电约 3 A、峰值 5 A 的电池。
    - 把后部支柱装在底板的**外侧备用孔**上。
    - 用两颗 M3 沉头螺丝，把电池盒挡块装在电池后面的两个备用孔上。
    - 使用与新的后支柱位置相配的**加宽雷达围圈**。

![18650 电池盒改装。](https://makerspet.com/wp-content/uploads/2026/04/Mini_with_BDC_30P_18650_battery_holder.webp)

## 连接激光雷达

1. 把激光雷达转接线的导线接到电路板的 `LIDAR` 排针上：

    | 排针 | GND | TX | PWM | +5V |
    |---|---|---|---|---|
    | 线色 | 黑 | 黄 | 红 | 绿 |

    补货的线可能颜色不同；以针脚标识为准。

![把激光雷达的导线接到电路板上。](frames/connect_lidar_wires.jpg)

2. 把插头对准激光雷达的插座，轻轻推入，直到听到咔哒声。
3. 把导线整理好，把激光雷达放到机器人上。

<div class="pair" markdown="1">
![对准插头，轻轻推入，直到咔哒一声。](frames/align_plug_with_lidar_connector_and_push_plug_in_gently_until_click.jpg)
![整理好导线，放上激光雷达。](frames/fold_wires_and_place_lidar.jpg)
</div>

上传固件之后再固定激光雷达。


## 连接电脑

小心地把激光雷达放到桌上一旁（仍连着电路板），以便够到 ESP32-E 的 USB 接口。用 USB 数据线把 ESP32 连到电脑。机器人已经可以上传固件了。

![可以上传固件了！](yt:6GtjAB19GP8@4:32)

!!! tip
    如果电脑识别不到 ESP32，换一根 USB 数据线试试。有些线只能充电。

## 故障排除提示 {: #troubleshooting-tips }

**螺丝接线端子接触不良。**通常是剥线太短。剥得比视频里还要长。

![剥线比图示还要长。](frames/even_longer_than_shown.jpg)

**螺丝在塑料里拧不紧。**拧得太紧把螺纹拧滑了。往孔里塞一根小木签，再把螺丝拧回去。

![塞一根木签修复螺纹。](frames/insert_a_splinter_to_fix_thread.jpg)

**电机插座的外壳滑上来了。**塑料外壳可能会向上滑，脱离插座的针脚。插线前把它完全按回去。

![插座外壳完全滑上来了；把它按回去。](frames/slide_connector_housing_up_fully.jpg)

**一个电机能转，另一个不转。**把两个电机的接线对调。如果问题跟着换到另一边，是电机（或它的线）有问题；如果问题留在原来那边，检查那一侧的螺丝接线端子。

![对调两个电机的接线。](frames/swap_two_motors_connections.jpg)

**检查编码器的绿灯。**接通电池后，每个电机的编码器板上应该亮一盏绿灯。如果有一盏不亮，说明那个编码器没有供电：检查电池、开关，以及电机到线、线到电路板的连接。

![检查电机编码器的指示灯。](frames/check_motor_encoder_lights.jpg)

!!! update "视频录制后的更新：指南中的更多电机检查项"
    - **电路板支柱的凸片没有碰到电机**（见“电机”一节）。
    - **电源开关处于 ON**，电池已连接且电量不低。ESP32 的电源 LED 应该亮。
    - 电机线接在**正确的螺丝接线端子**上，没有断线或松动。
    - **齿轮箱里没有杂物**；杂物会卡死齿轮、烧毁电机。
    - **电机螺丝没有拧得太紧**；变形的塑料会卡住齿轮或编码器码盘。
    - 轻轻转动磁铁，带动电机的内轴。它应该能自由转动；如果转不动，电机或齿轮箱可能卡住了。
    - 编码器传感器可能被弄弯，碰到编码器磁环。小心地把它们掰回去，检查编码器磁铁能自由转动。
    - 没有线蹭到电机的编码器磁铁。

    需要运行固件和 ROS2 才能做的检查，例如电机只能全速转或只能朝一个方向转，放在上电调试那一章。

!!! update "视频录制后的更新：电池已连接但没有电"
    - 检查电路板的 ON/OFF 开关。
    - 检查电池线接在正确的端子上且接触良好；测量电路板电源端子上的电压。
    - 检查**极性**。极性接反会烧毁电路板。
    - 检查电池在电池盒里接触良好（晃一晃装得紧的电池），并逐节测量电压。

接下来，安装软件并上传固件。

![做好的机器人。祝你制作愉快！](frames/the_finished_robot.jpg)
