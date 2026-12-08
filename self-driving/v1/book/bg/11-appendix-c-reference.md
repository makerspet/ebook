# Приложение C. Кратък справочник

## Стартирайте софтуера на робота

**Windows (PowerShell).** Първо стартирайте Docker Desktop и X сървъра (XLaunch, номер на дисплея 0).

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu (терминал).**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**Отворете още един команден ред в работещия контейнер** (в Ubuntu добавете `sudo` отпред):

```
docker exec -it makerspet bash
```

**Спрете контейнер, който все още работи** (например след като сте затворили прозорец без `exit`):

```
docker container stop makerspet
```

**Запазете промените, направени в контейнера:**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## Команди на ROS 2 (в контейнера)

| Задача | Команда |
|---|---|
| Свързване с истинския робот | `ros2 launch kaiaai_bringup physical.launch.py` |
| Управление с клавиатурата | `ros2 run kaiaai_teleop teleop_keyboard` |
| Преглед на сканирането на LiDAR-а в RViz | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| Картографиране по време на управление (SLAM + Nav2) | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| Автоматично изследване | `ros2 launch explore_lite explore.launch.py` |
| Запис на картата | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| Навигация по записана карта | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| Стартиране на симулацията (Gazebo) | `ros2 launch kaiaai_gazebo world.launch.py` |
| Картографиране в симулация | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| Четене на параметър на робота | `ros2 param get /pet motor.encoder.ppr` |

Още команди има в справочниците с команди на
[github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai); контейнерът показва тази връзка при стартиране.

## Клавиши за управление

| Клавиш | Действие |
|---|---|
| `w` / `x` | Увеличава / намалява скоростта напред (натискайте `x` още, за да тръгне назад) |
| `a` / `d` | Завива по-бързо наляво / надясно |
| `s` | Спира завиването, продължава направо |
| `Space` | Спиране |
| `Ctrl-C` | Изход |

## Светодиод за активност на ESP32

| Светодиод | Значение |
|---|---|
| Свети постоянно | Режим за настройка на WiFi (AP): свържете се с мрежата `KAIA.AI` и отворете в браузъра http://192.168.4.1 |
| Мига бавно, веднъж в секунда | Свързва се с WiFi |
| Мига много бавно, веднъж на 20 секунди | Свързан е с WiFi, свързва се с компютъра с ROS 2 |
| Мига бързо | Свързан е с компютъра с ROS 2 |

**Нулиране на настройките на WiFi:** натиснете и отпуснете бутона за рестарт (EN) на ESP32, след
което до една секунда натиснете и задръжте BOOT, докато светодиодът светне постоянно. Отпуснете
BOOT; ESP32 се рестартира в режим за настройка на WiFi.

## Версии, използвани в тази книга

| Компонент | Версия |
|---|---|
| Arduino IDE | 1.8.19 (препоръчително) или 2.x |
| Пакет за платки ESP32 (esp32 by Espressif) | 2.0.17; избягвайте 2.0.15 и 3.x |
| Фърмуер на робота | Kaia.ai 0.8.x (`-iron`) |
| ROS 2 | Iron, образ на Docker `kaiaai/kaiaai:iron` (Jazzy: `kaiaai/kaiaai:jazzy`) |
| Операционна система на компютъра | Windows 10/11 с WSL2 или Ubuntu 22.04 |

## Връзки

**Инструкции и помощ**

- Плейлист на видеокурса: [youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- Актуално ръководство за сглобяване и често задавани въпроси: [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- Урок за симулацията: [makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- Форум за поддръжка: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord: [discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**Софтуер и конфигурация**

- Фърмуер на робота: [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- Пакети за ROS 2 и справочници с команди: [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- Модел на робота, настройки за навигация и управление: [github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- `config.yaml` по подразбиране (BDC-30P): [github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- Описание на конфигурационния файл: [blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- Скриптове за директна инсталация (без Docker): [github.com/kaiaai/install](https://github.com/kaiaai/install)

**Други LiDAR-и**

- [YDLIDAR X3, X3PRO, X2, X2L, X4 и SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A, 2B и 2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**3D печат**

Файлове за печат и моделът във Fusion 360: разделът „Download Files for 3D Printing“ на
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Вижте приложение D.
