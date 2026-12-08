# Додаток C. Короткий довідник

## Запуск програмного забезпечення робота

**Windows (PowerShell).** Спершу запустіть Docker Desktop і X-сервер (XLaunch, номер дисплея 0).

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu (термінал).**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**Відкрити ще одну оболонку в запущеному контейнері** (в Ubuntu додайте на початку `sudo`):

```
docker exec -it makerspet bash
```

**Зупинити контейнер, який досі працює** (наприклад, після закриття вікна без `exit`):

```
docker container stop makerspet
```

**Зберегти зміни, зроблені всередині контейнера:**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## Команди ROS 2 (всередині контейнера)

| Завдання | Команда |
|---|---|
| Під’єднатися до фізичного робота | `ros2 launch kaiaai_bringup physical.launch.py` |
| Керувати з клавіатури | `ros2 run kaiaai_teleop teleop_keyboard` |
| Переглянути скан LiDAR у RViz | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| Будувати карту під час руху (SLAM + Nav2) | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| Автоматичне дослідження | `ros2 launch explore_lite explore.launch.py` |
| Зберегти карту | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| Навігація за збереженою картою | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| Запустити симуляцію (Gazebo) | `ros2 launch kaiaai_gazebo world.launch.py` |
| Побудувати карту в симуляції | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| Прочитати параметр робота | `ros2 param get /pet motor.encoder.ppr` |

Більше команд — у шпаргалках із командами на
[github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai); контейнер виводить це посилання під час запуску.

## Клавіші teleop

| Клавіша | Дія |
|---|---|
| `w` / `x` | Збільшити / зменшити швидкість руху вперед (продовжуйте натискати `x`, щоб їхати назад) |
| `a` / `d` | Швидше повертати ліворуч / праворуч |
| `s` | Припинити поворот, їхати прямо |
| `Space` | Зупинитися |
| `Ctrl-C` | Вийти |

## Світлодіод активності ESP32

| Світлодіод | Значення |
|---|---|
| Світиться постійно | Режим налаштування WiFi (AP): під’єднайтеся до мережі `KAIA.AI` і відкрийте в браузері http://192.168.4.1 |
| Повільно блимає, раз на секунду | Під’єднання до WiFi |
| Дуже повільно блимає, раз на 20 секунд | Під’єднано до WiFi, триває під’єднання до ПК з ROS 2 |
| Швидко блимає | Під’єднано до ПК з ROS 2 |

**Скидання налаштувань WiFi:** натисніть і відпустіть кнопку скидання (EN) на ESP32, потім протягом
однієї секунди натисніть і утримуйте BOOT, доки світлодіод не почне світитися постійно. Відпустіть
BOOT; ESP32 перезапуститься в режимі налаштування WiFi.

## Версії, використані в цій книзі

| Компонент | Версія |
|---|---|
| Arduino IDE | 1.8.19 (рекомендовано) або 2.x |
| Пакет плат ESP32 (esp32 by Espressif) | 2.0.17; уникайте 2.0.15 і 3.x |
| Прошивка робота | Kaia.ai 0.8.x (`-iron`) |
| ROS 2 | Iron, образ Docker `kaiaai/kaiaai:iron` (Jazzy: `kaiaai/kaiaai:jazzy`) |
| Операційна система ПК | Windows 10/11 з WSL2 або Ubuntu 22.04 |

## Посилання

**Інструкції та допомога**

- Плейлист відеокурсу: [youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- Актуальний посібник зі збирання і часті запитання: [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- Посібник із симуляції: [makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- Форум підтримки: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord: [discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**Програмне забезпечення й конфігурація**

- Прошивка робота: [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- Пакети ROS 2 і шпаргалки з командами: [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- Модель робота, налаштування навігації й teleop: [github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- Типовий `config.yaml` (BDC-30P): [github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- Довідка з файлу конфігурації: [blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- Скрипти нативного встановлення (без Docker): [github.com/kaiaai/install](https://github.com/kaiaai/install)

**Інші LiDAR**

- [YDLIDAR X3, X3PRO, X2, X2L, X4 і SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A, 2B і 2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**3D-друк**

Файли для друку і модель Fusion 360: блок «Download Files for 3D Printing» на сторінці
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Див. додаток D.
