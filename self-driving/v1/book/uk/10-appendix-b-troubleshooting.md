# Додаток B. Усунення несправностей і часті запитання

Найпоширеніші проблеми, згруповані за симптомами. Найновіша версія — на
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Підказки шукайте у двох місцях:

- **ESP32.** Під’єднайте її через USB, відкрийте Serial Monitor (монітор послідовного порту) в
  Arduino на швидкості 115200 бод і натисніть EN (скидання). Прошивка виводить свою конфігурацію,
  хід під’єднання й телеметрію (див. B.9).
- **ROS2.** Читайте вивід в оболонці, де ви його запустили.

## B.1 Де отримати допомогу

Якщо вашої проблеми в цьому додатку немає, запитайте:

- На форумі підтримки: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions).
- На [Discord-сервері Maker's Pet](https://discord.gg/3y2JKz5T25).

Додайте вивід Serial Monitor, повний вивід ROS2, точну команду `docker run`, систему (Windows із
WSL, Ubuntu, віртуальна машина) і фото з’єднань. Для проблем із навігацією додайте запис екрана з
RViz і терміналом, а також відео робота, зняте на телефон.

## B.2 Живлення й батарейки

### Батарейки під’єднано, але живлення немає

- Перевірте вимикач ON/OFF на платі.
- Перевірте, що дроти від батарейок у правильних гвинтових клемах і мають добрий контакт. Виміряйте
  напругу на клемах живлення плати.
- Перевірте полярність. **Зворотна полярність спалить плату.**
- Поворушіть батарейки в тримачі. Виміряйте кожну батарейку, а також напругу на клемах тримача.
- Перевірте, чи світиться світлодіод живлення ESP32, коли вимикач у положенні ON.

### Чи можна використовувати Li-Ion акумулятори 18650 замість 6×AA?

Плату BDC-30P розроблено для лужних батарейок, і вона **не має вбудованого захисту** для
акумуляторів. Якщо ви все ж їх використовуєте, на основу 120 mm поміщається тримач на два
акумулятори 18650:

- Використовуйте **захищені** акумулятори, з’єднані послідовно (від короткого замикання,
  перевантаження струмом, перезаряду, глибокого розряду тощо).
- Для заряджання виймайте акумулятори й заряджайте їх у власному зарядному пристрої.
- Робот споживає до приблизно 3 A тривало й до приблизно 5 A у піку; типове споживання значно
  нижче (див. [Споживання енергії](#power-consumption)).

Встановіть задні стійки в зовнішні запасні отвори основи, закріпіть упор тримача акумуляторів за
акумулятором двома гвинтами M3 з потайною головкою й використайте ширше кільце LiDAR, що відповідає
положенню задніх стійок.

!!! warning
    Використовуйте акумулятори на власний ризик.

!!! tip
    Якщо тримач 18650 упирається в стійки LiDAR, звірте збирання з фото доробки з тримачем
    акумуляторів 18650 у розділі 1: задні стійки встановлюються в зовнішні запасні отвори основи.

### Яка напруга батареї живить двигуни? (Vbat, Vmot, JP2)

Плата **підвищує** напругу батареї (Vbat) до напруги двигунів (Vmot) із запасом близько 2 V:

- Для Vmot 12 V (JP2 замкнено, за замовчуванням) Vbat має бути приблизно 6–10 V. Батарея LiPo 3S
  (11.1 V) не працюватиме надійно; використовуйте 2S (приблизно 7.4 V).
- Для Vmot 24 V (JP2 розімкнено) Vbat може бути приблизно 6–21 V.

JP2 вибирає вихідну напругу Vmot; він не подає на двигуни напругу батареї напряму.

### Споживання енергії {: #power-consumption }

Виміряно з батареєю 9 V, ESP32 під’єднана до ПК з ROS2 через WiFi (USB від’єднано), працює LiDAR
LDROBOT LD14P і два двигуни N20 на 12 V, прошивка 0.8.0-iron:

| Умова | Струм батареї |
|---|---|
| Обидва двигуни вимкнено | близько 240 mA |
| Обидва двигуни на повній потужності, обертаються вільно | близько 430–450 mA |

## B.3 Двигуни й енкодери

### Двигун не обертається або поводиться дивно

Почніть із механіки й з’єднань:

- Переконайтеся, що виступ стійки плати не торкається двигуна (див. малюнок). Заблокований двигун
  може згоріти.
- Перевірте, що вимикач у положенні ON, а батарейки під’єднано й вони свіжі.
- **Ще раз перевірте під’єднання двигунів** — це найпоширеніша проблема:
    - Корпус роз’єму двигуна може зісковзнути вгору з контактів. Натисніть на нього до упору.
    - Переконайтеся, що дроти двигуна йдуть у правильні гвинтові клеми.
    - Дріт у гвинтовій клемі може відламатися або не мати контакту. Для надійних з’єднань
      дотримуйтеся розділу 1.
- Перевірте зелений світлодіод на кожному двигуні. Якщо він не світиться, енкодер не отримує
  живлення: перевірте батарейки, вимикач і з’єднання кабелю з обох кінців.
- Не допускайте сміття в редуктор: воно може заклинити шестерні й спалити двигун.
- Не перетягуйте гвинти двигуна. Вигнутий пластик (зокрема основа) може зачіпати шестерні або диск
  енкодера й спалити двигун.
- Обережно покрутіть магніт, щоб повернути центральний вал двигуна. Він має обертатися вільно; якщо ні, двигун або його редуктор, можливо, заклинило.
- Вигнуті датчики енкодера можуть торкатися колеса енкодера. Відігніть їх назад і перевірте, що
  магніт обертається вільно.

![Виступ стійки не повинен торкатися двигуна, як тут.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

Потім перевірте: запустіть teleop у ROS2 і натисніть **W**, щоб двигуни оберталися вперед.

### Двигун зовсім не рухається

- Перевірте, чи не заважають кабелі магніту енкодера.
- Перевірте, що жоден двигун не застопорений механічно.
- Перевірте, що дроти M1 і M2 надійно під’єднано до плати.
- Перевірте, що батарейки свіжі.

### Один двигун працює, інший — ні

Поміняйте двигуни місцями (див. розділ 1). Якщо проблема переходить разом із двигуном, винен
двигун або його кабель; якщо вона лишається на тому самому боці, перевірте з’єднання на платі з
цього боку.

### Двигун обертається на повній швидкості в один бік, що б ви не командували

Рух уперед, назад і зупинка дають той самий результат.

- Поміняйте місцями дроти енкодера ENCA і ENCB цього двигуна.
- Перевірте, що обидва дроти енкодера під’єднано надійно.

### Двигун обертається лише на повній швидкості, але напрямок змінює

Імовірно, один із дротів енкодера має поганий контакт — на платі або на двигуні.

### Обидва двигуни обертаються з однією фіксованою швидкістю, і повторні натискання клавіші її не змінюють

Зазвичай причина в під’єднанні двигунів. Спробуйте поміняти місцями M+ і M−, та/або ENCA і ENCB
([форум #63](https://github.com/makerspet/support/discussions/63)).

### Двигун обертається не в той бік, але в іншому реагує правильно

Поміняйте місцями дроти ENCA і ENCB цього двигуна, потім його дроти M1 і M2.

### Двигун обертається нерівномірно

- Перевірте, чи немає ненадійних з’єднань дротів.
- Зі сторонніми двигунами (не від Maker's Pet) може знадобитися налаштувати коефіцієнти PID
  двигуна в `config.yaml`.

### Двигун різко змінює швидкість

Перевірте пайку на платі енкодера двигуна й перепаяйте компоненти, що погано тримаються.

![Погано припаяний датчик Холла на платі енкодера N20.](yt:jNF1pKFe9b8@0:02)

### Двигун на повній швидкості під час увімкнення, ще до під’єднання до WiFi

Деякі GPIO драйвера двигунів на ESP32 під час завантаження чи скидання «плавають» або переходять у
HIGH, і двигун крутиться на повній швидкості, доки прошивка не візьме керування. Це не помилка
з’єднань. Встановіть ці контакти в LOW командою `digitalWrite(pin, LOW);` на самому початку
`setup()`.

### Мій двигун не обертається, не змінює швидкість або не зупиняється (зовнішній драйвер двигунів)

З окремою платою драйвера двигунів прошивка подає ШІМ (PWM) на входи IN1/IN2 драйвера. Підходять
TB6612FNG, DRV8871, DRV8833, DRV8835 і L298N. Потрібні дві речі:

1. **Утримуйте контакти enable драйвера в HIGH**, інакше двигун не рухатиметься. На TB6612FNG
   підтягніть до HIGH PWMA, PWMB і STBY; на L298N — ENA і ENB (перемичками на платі або до 5 V).
   Або під’єднайте їх до високого рівня дротами, або додайте `digitalWrite(PWMA, HIGH);` (і так
   далі) на початку `setup()`.
2. **Вкажіть тип драйвера в `config.yaml`** (`IN1_IN2` для цих драйверів) і призначте GPIO для
   кожного двигуна. Якщо колесо обертається не в той бік або не зупиняється, поміняйте місцями
   `in1`/`in2` цього двигуна або `a`/`b` його енкодера.

Див. [приклад із TB6612FNG](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/),
схему нижче ([форум #24](https://github.com/makerspet/support/discussions/24)) і
[довідку з файлу конфігурації](https://blog.kaia.ai/kaiaai-configuration-file). Вибирайте будь-які
GPIO з урахуванням обмежень ESP32
([ESP32](https://makerspet.com/blog/esp32-gpio-limitations/),
[ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/)).
L298N, під’єднаний таким чином, працює з незміненими прошивкою і `config.yaml`
([форум #77](https://github.com/makerspet/support/discussions/77)).

![Під’єднання TB6612FNG до 30-контактної ESP32; номери GPIO наведено для прикладу. З форуму #24.](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### Використання BLDC-двигуна з вбудованим контролером (типу ESC, вихід FG)

П’ятидротові BLDC-двигуни «типу ESC» мають вбудований драйвер, тож зовнішній ESC не потрібен. У
`config.yaml` встановіть `motor.driver.type: PWM_CW` і `motor.encoder.type: FG`, потім призначте
GPIO для FG, PWM і CW кожного боку.

- FG повідомляє лише швидкість, без напрямку; напрямок задає вхід CW/CCW.
- PID потрібно приблизно 1000 PPR. Сигнал FG з низьким PPR робить керування на малих швидкостях
  смиканим.

!!! warning
    Входи PWM і CW BLDC-двигуна можуть бути внутрішньо підтягнуті до 12 V або 24 V, що пошкодить
    ESP32. Використовуйте перетворювач логічних рівнів.

### Чи можна використати IMU (BNO055, MPU6050) замість енкодерів коліс?

Ні. Вбудованої підтримки IMU немає, а PID двигуна потребує енкодерів, щоб керувати обертами. Будувати
карту й навігувати можна без одометрії (це опція в `navigation.yaml`), але не без енкодерів.
Потокова передача даних IMU можлива, але непроста: канал WiFi/UDP губить частину пакетів IMU з
високою частотою.

## B.4 Arduino IDE: компіляція й завантаження

### Компіляція не вдається з повідомленням «This code runs on ESP32»

```
aiaai-esp32:16:4: error: #error This code runs on ESP32
   #error This code runs on ESP32
    ^~~~~
In file included from /home/ilia/Arduino/kaiaai-esp32/kaiaai-esp32.ino:19:0:
robot_config.h:16:10: fatal error: SPIFFS.h: No such file or directory
 #include <SPIFFS.h>
          ^~~~~~~~~~
compilation terminated.
exit status 1
#error This code runs on ESP32
```

Виберіть свою плату в **Tools → Board → ESP32 Arduino** (зазвичай ESP32 Dev Module). Якщо ESP32
Arduino в списку немає, додайте пакет плат Espressif ESP32 (розділи 2 і 8).

### Яку версію пакета плат ESP32 використовувати?

Використовуйте **2.0.17**.

- Не 2.0.15: у ній зламано HardwareSerial, тож LiDAR не повертає даних. Використовуйте 2.0.16 або новішу.
- Не 3.x: у ній прибрали `ledcAttachPin` і `ledcSetup`, тож прошивка не скомпілюється.

### «use of deleted function MotorController()» або «ledcAttachPin was not declared»

Library Manager в Arduino IDE 2.x може непомітно замінити бібліотеки MotorController і PID з
прошивки однойменними бібліотеками. Скопіюйте бібліотеки з прошивки назад у папку бібліотек Arduino
і перейменуйте їх (наприклад, `MotorController_kaia`).

Рядки `#include` у скетчі змінювати не потрібно: Arduino знаходить бібліотеки за їхніми
заголовковими файлами, а не за назвами папок. Інший варіант — перевстановити Arduino IDE з нуля й
не встановлювати жодних сторонніх бібліотек, лише ті, що йдуть разом із прошивкою.

### Завантаження не вдається: «Failed to connect to ESP32: No serial data received»

Завантаження зупиняється на `Connecting......`:

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

Спробуйте ще раз і, щойно з’явиться `Connecting...`, утримуйте кнопку **BOOT** на ESP32 3–5 секунд,
потім відпустіть. Те саме стосується завантаження даних скетчу (SPIFFS). Деяким платам BOOT
взагалі не потрібна.

### Завантаження не вдається в Ubuntu: «No module named 'serial'»

```
Traceback (most recent call last):
  File "/home/ilia/.arduino15/packages/esp32/tools/esptool_py/4.5.1/esptool.py", line 31, in <module>
    import esptool
  ...
  File "/home/ilia/.arduino15/packages/esp32/tools/esptool_py/4.5.1/esptool/loader.py", line 30, in <module>
    import serial
ModuleNotFoundError: No module named 'serial'
exit status 1
Error compiling for board ESP32 Dev Module.
```

Встановіть pyserial (розділ 8):

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### Arduino IDE не бачить COM-порт ESP32

- Переконайтеся, що ESP32 отримує живлення і її світлодіод живлення світиться.
- Спробуйте інший USB-кабель. Деякі кабелі **лише для заряджання**, без дротів для даних.
- Мікросхема USB-UART на ESP32 може вийти з ладу. Спробуйте цю ESP32 на іншому ПК, а іншу ESP32 —
  на своєму.

### Завантаження SPIFFS не вдається: «No port specified» або «Could not open COM3»

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

Перезапустіть Arduino IDE і спробуйте ще раз.

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- **Закрийте Serial Monitor** — це найчастіша причина: він займає порт.
- Переконайтеся, що ESP32 під’єднано і її послідовний порт USB працює.
- Спробуйте інший ПК або іншу ESP32.

### Завантаження SPIFFS не вдається: «SPIFFS_write error(-10010)»

```
SPIFFS_write error(-10010): unknown
error adding file!
```

Ім’я файлу в папці `data` скетчу задовге. Обмежте імена 30 символами.

### Завантаження SPIFFS не вдається: «This chip is ESP32-S3 not ESP32»

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

Виберіть правильну плату в Arduino IDE.

### Команди завантаження SPIFFS немає в Arduino IDE 2.x

Arduino IDE 2.x потребує окремого плагіна для завантаження SPIFFS (розділ 2): скопіюйте весь вміст
папки `.arduinoIDE` плагіна в `C:\Users\<your user name>\.arduinoIDE\plugins\` і перезапустіть
IDE. Якщо команда все одно не з’являється, встановіть поруч із 2.x Arduino IDE 1.8.19 з її плагіном
SPIFFS ([форум #87](https://github.com/makerspet/support/discussions/87)).

### Завантаження SPIFFS в Ubuntu не вдається без пояснення причини

Плагін збирає образ, начебто навіть не намагається його завантажити й завершується з помилкою:

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

Завантажте дані скетчу з ПК з Windows. В одного з користувачів так було щоразу з Arduino IDE
1.8.19 в Ubuntu 24.04, а Arduino IDE 2.x у Windows спрацювала
([форум #70](https://github.com/makerspet/support/discussions/70)).

### Serial Monitor виводить сміття

- Встановіть у Serial Monitor швидкість 115200 бод.
- Натисніть кнопку EN (скидання) на ESP32. Сміття часто з’являється відразу після завантаження
  прошивки.

### Які плати ESP32 підтримуються?

ESP32, ESP32-S3 і ESP32-E. Для кожної є відповідний файл конфігурації в
[папці data](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data) прошивки. Плата з
набору використовує стандартний [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml).

!!! warning
    Конфігурація для ESP32-S3 на звичайній ESP32 (або навпаки) може змушувати плату щоразу
    завантажуватися в режим налаштування WiFi (AP): у конфігураціях кнопка скидання висить на різних
    GPIO, тож кнопка здається постійно натиснутою.

## B.5 WiFi і під’єднання до ПК з ROS2

### Що означає світлодіод активності ESP32

| Світлодіод | Значення |
|---|---|
| Світиться постійно | Режим AP: ESP32 створює власну точку доступу WiFi `KAIA.AI` для налаштування |
| Повільно блимає, раз на секунду | Під’єднується до вашої мережі WiFi |
| Дуже повільно блимає, раз на 20 секунд | Під’єднана до WiFi, під’єднується до ПК з ROS2 |
| Швидко блимає | Під’єднана до ПК з ROS2 |

### Як скинути налаштування WiFi

Щоб заново ввести назву й пароль мережі WiFi або IP-адресу ПК:

1. Увімкніть живлення ESP32 (від USB або батарейок).
2. Натисніть кнопку скидання (EN) на ESP32.
3. Протягом однієї секунди натисніть і утримуйте BOOT. Світлодіод дуже швидко блимає.
4. Утримуйте BOOT, доки світлодіод не почне світитися постійно.
5. Відпустіть BOOT. ESP32 перезапускається в режимі AP (налаштування WiFi).
6. Під’єднайте телефон або ПК до мережі WiFi `KAIA.AI`, відкрийте `http://192.168.4.1`, введіть
   налаштування й клацніть **Connect**. Connect зберігає налаштування й перезапускає ESP32; окремої
   кнопки Save немає.

!!! tip
    Під’єднавшись до `KAIA.AI`, ви можете переглянути, що зберегла ESP32, за адресами
    `http://192.168.4.1/network.yaml` (налаштування WiFi) і `http://192.168.4.1/config.yaml`
    (конфігурація плати) ([форум #93](https://github.com/makerspet/support/discussions/93)).

### ESP32 не під’єднується до WiFi

- Перевірте введені назву мережі WiFi й пароль.
- Ваша мережа WiFi має працювати на **2.4 GHz**; ESP32 не підтримує 5 GHz.
- Натисніть кнопку скидання (EN) на ESP32. Це часто допомагає, якщо WiFi налаштовано правильно.
- Переконайтеся, що ви завантажили правильний `config.yaml` для своєї плати (див. наступний пункт).
- Скиньте налаштування WiFi (див. вище) і введіть їх ще раз.

### ESP32 завжди запускає налаштування WiFi: «BOOT button pressed»

ESP32 ніколи не під’єднується до вашої мережі WiFi. Натомість під час кожного запуску Serial Monitor
показує, що кнопку BOOT натиснуто, і ESP32 вмикає точку доступу `KAIA.AI` для налаштування, хоча ви
кнопки не торкаєтеся:

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

З кнопкою BOOT майже напевно все гаразд. У даних скетчу записано не той `config.yaml` для вашої
плати. Плати, які підтримує прошивка, використовують для кнопки BOOT різні контакти GPIO.
Конфігурація, написана для іншої плати, вказує на контакт, якого ваша плата не використовує, і
прошивка сприймає цей контакт як затиснуту кнопку.

Щоб виправити це, завантажте як дані скетчу конфігурацію, що відповідає вашій платі (розділ 3). Для
плати драйвера Maker's Pet BDC-30P з набору з 30-контактною платою Maker's Pet ESP32-E це
стандартний [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml).

### ESP32 під’єднується до WiFi, але не до ПК з ROS2

Serial Monitor раз у раз виводить `Connecting to Micro-ROS agent ...` без `success`.

- Переконайтеся, що контейнер `kaiaai/kaiaai:iron` запущено і що всередині нього ви виконали
  `ros2 launch kaiaai_bringup physical.launch.py`.
- Переконайтеся, що робот і ПК в одній локальній мережі WiFi.
- WiFi у кафе, ресторанах і університетах часто не дає пристроям обмінюватися даними між собою
  (ізоляція клієнтів, client isolation). Перевірте з точкою доступу на телефоні
  ([форум #69](https://github.com/makerspet/support/discussions/69)).
- Переконайтеся, що брандмауер ПК приймає вхідні локальні з’єднання.
- Спробуйте вимкнути антивірус. (Avast почав блокувати ці порти в грудні 2025 року.)
- Перевірте, чи не змінилася IP-адреса ПК. Якщо змінилася, скиньте налаштування WiFi і введіть
  нову адресу.

- В останню чергу прив’яжіть опубліковані порти до IPv4-адреси ПК у команді `docker run`. Це
  допомогло користувачеві Windows, у якого робот відповідав на ping
  ([форум #93](https://github.com/makerspet/support/discussions/93)):

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### Часті помилки CRC або «message(s) lost»

Часті рядки `RESULT_CRC_ERROR` і `N message(s) lost` у виводі ROS2 (і зависання «queue full» у
RViz) майже завжди означають втрачені пакети WiFi, а не несправність LiDAR.

- Тримайте робота й ПК ближче до WiFi-роутера.
- Використовуйте окрему мережу 2.4 GHz і уникайте інтенсивного використання WiFi, поки робот
  працює: потокового відео, великих завантажень, хмарної синхронізації (наприклад, OneDrive).
- Перевірте, що ПК вистачає процесорного часу й пам’яті і що батарейки не розряджені.
- Тримайте друковану антену ESP32 на кілька сантиметрів від міді й інших плат, зверху і знизу, а
  край з антеною й USB спрямуйте назовні. Не затискайте ESP32 між LiDAR і основною платою. Краще
  вибрати модуль, антена якого виступає за край плати.
- Якщо це трапляється лише з одним роботом, спробуйте ESP32, яка точно справна. Деякі модулі
  погано передають сигнал ([форум #47](https://github.com/makerspet/support/discussions/47)).

### Помилки micro-ROS у Serial Monitor

```
rmw_uros_sync_session() error 1
OK
UTC time Thu Jan  1 00:00:06 1970
rclc_node_init_default(pet) error 1
addROSParams() error 1
...
rclc_executor_spin_some() error 1
rcl_publish(telem_msg) error 300
rclc_executor_spin_some() error 1
...
```

Натисніть кнопку скидання (EN) на ESP32.

## B.6 Docker і ROS2 на ПК

### `docker run` або `docker pull` не вдається: «error during connect»

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

Рушій Docker не запущено. Запустіть Docker Desktop і спробуйте ще раз.

### `docker run` не вдається: «Ports are not available»

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

Перезавантажте ПК з Windows.

### `docker run` не вдається: container name "/makerspet" is already in use

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

Контейнер `makerspet` досі працює з минулого разу. Зупиніть його й знову виконайте `docker run`:

```
docker container stop makerspet
```

Щоб цього уникнути, після роботи виходьте з усіх оболонок контейнера, а не просто закривайте вікно
PowerShell.

### RViz або інший графічний інтерфейс не запускається: «could not connect to display»

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

У Windows запускайте X-сервер перед запуском будь-якого графічного інтерфейсу. В Ubuntu перевірте,
що ви використали команду `docker run` для Ubuntu (розділ 8), а не для Windows.

### X11 не вдається налаштувати: переглядайте графічні інтерфейси через VNC

Використовуйте VNC (наприклад, замість XQuartz на Mac); TigerVNC і Xfce уже є в образі. Запустіть
контейнер і сервер VNC, потім під’єднайте VNC-клієнт до `localhost:5901`:

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### Команда ROS2 не завершується навіть після Ctrl-C

З іншого вікна Bash у контейнері виведіть список процесів командою `ps -al` і завершіть командою
`kill` завислі процеси `ros2` і `python3` за їхнім PID (тут 334 і 272):

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### Не вдається встановити Windows WSL2

Дотримуйтеся [інструкцій зі встановлення WSL](https://learn.microsoft.com/en-us/windows/wsl/install)
від Microsoft і [сторінки з усунення несправностей WSL](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting).
В останню чергу запустіть Ubuntu у віртуальній машині (додаток A); ROS2 працюватиме з затримками.

### Як зберегти зміни після перезапуску контейнера?

Новий контейнер з образу втрачає зміни, зроблені всередині старого. Збережіть запущений контейнер в
образ (commit); щоб мати резервну копію поза ПК, надішліть його у власний репозиторій на Docker Hub:

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

Для образу Jazzy використовуйте `kaiaai/kaiaai:jazzy`.

!!! warning
    Не зберігайте й не публікуйте образ, що містить секрети, наприклад ваші облікові дані WiFi.


### Кілька роботів з одного ПК

Найпростіше: окремий контейнер Docker для кожного робота, кожен зі своїм `--name` і UDP-портом на
хості. У налаштуваннях WiFi кожного робота вкажіть його порт:

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

Для справжніх просторів імен топіків відредагуйте YAML-файли в `/ros_ws/src/makerspet_mini/config`
(наприклад, [`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml))
у стилі Turtlebot3. З образом Jazzy кожен контейнер отримує власну мережу, тож `--ipc=host` не потрібен.

### ROS2 на Raspberry Pi (ARM64)

Образ Docker існує лише для x86-64, тож на платі ARM64, як-от Raspberry Pi, встановіть ROS2 напряму:

1. Встановіть Ubuntu 22.04 на Pi.
2. Встановіть ROS2 Iron скриптом
   [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh)
   (або за офіційними інструкціями ROS2 Iron для Ubuntu).
3. Встановіть доповнення Kaia.ai скриптом
   [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh).

Для ROS2 Jazzy використовуйте Ubuntu 24.04 зі скриптами
[`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh)
і [`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh).

!!! note
    На роботі з набору немає Raspberry Pi; Pi лише замінює ПК.

## B.7 LiDAR

Перевіряйте по черзі: LiDAR обертається, ESP32 отримує його дані, дані доходять до ROS2.

### LiDAR не обертається

LiDAR має почати обертатися, щойно робот під’єднається до ПК з ROS2. Якщо цього не відбувається:

- Перевірте під’єднання LiDAR.
- Перевірте, чи є ваша модель у [списку підтримуваних моделей LiDAR](https://github.com/kaiaai/kaiaai).
- Переконайтеся, що і прошивку, і ROS2 налаштовано на вашу модель (див. нижче). За замовчуванням
  обидві налаштовані на LDROBOT LD14P.

### Перевірте, чи ESP32 отримує дані LiDAR

Коли LiDAR обертається, стежте за телеметрією в Serial Monitor. **LiDAR RPM не має дорівнювати нулю:**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

`LiDAR RPM 0.00` означає, що ESP32 не отримує даних від LiDAR. Перевірте під’єднання і налаштування
моделі.

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    Схожі на вигляд моделі не обов’язково сумісні. Користувач з LDROBOT LD14 (не LD14P) бачив
    `LiDAR RPM 0.00` і жодного скану в RViz; LD14P розв’язав проблему
    ([форум #62](https://github.com/makerspet/support/discussions/62)).

### Перевірте, чи дані LiDAR доходять до ROS2

Запустіть RViz:

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

Ви маєте бачити точки LiDAR наживо. Якщо ні, прочитайте вивід у терміналі ROS2:

- Перевірте виведену модель LiDAR (`LDS model ...`). Якщо це не ваша модель, сторону ROS2
  налаштовано неправильно (див. нижче).
- Пошукайте помилки CRC і рядки «message(s) lost». Їх спричиняє ненадійний WiFi (B.5), а також
  неправильна модель LiDAR у конфігурації ROS2.

![Виведено очікувану модель LiDAR; «message(s) lost» означає втрачені пакети WiFi. З форуму #25.](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### Використання іншого LiDAR, ніж LD14P

Змініть модель у **двох** місцях:

1. **Прошивка.** У розділі `lidar:` файлу `config.yaml` закоментуйте всі рядки `model:`, крім
   вашого, а потім знову завантажте дані скетчу. Під час запуску Serial Monitor має вивести
   `LIDAR model` і вашу модель.
2. **ROS2.** У контейнері задайте `lidar_model` у `/ros_ws/src/makerspet_mini/config/telem.yaml`
   (наприклад, `3IROBOTIX-DELTA-2G`). Щоб зберегти зміну, збережіть контейнер в образ (B.6).

([форум #25](https://github.com/makerspet/support/discussions/25).) Посібники з під’єднання (англійською):

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![Delta-2G, під’єднаний до порту LiDAR на BDC-30P. З форуму #25.](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![Розпіновка роз’єму LDS02RR. З форуму #45.](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    Вихід TX у Delta-2G видає 5 V, а не 3.3 V. Можна ввімкнути послідовно з TX резистор (від 100 Ω
    до 10 kΩ) ([форум #25](https://github.com/makerspet/support/discussions/25)).

### Дешевший саморобний адаптер для LDS02RR

Якщо доставка офіційного адаптера LDS02RR надто дорога, керуйте двигуном LiDAR через TB6612FNG,
під’єднаний за [схемою LDS02RR-ADPT-V030](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf).
Розташування роз’єму видно на фото товару (і на розпіновці вище, з
[форуму #45](https://github.com/makerspet/support/discussions/45)), тож відкривати корпус не
потрібно. Виробничі файли адаптера (CAM/CPL) більше не публікуються.

### Які контакти ESP32 використовувати для UART LiDAR? (ESP32-S3, WROVER)

- **ESP32-S3:** апаратний послідовний порт 1 на GPIO17 (TX) і GPIO18 (RX).
- **ESP32-WROVER:** GPIO16 і GPIO17 зарезервовано для PSRAM. Перенесіть TX/RX LiDAR на GPIO32/33.

Якщо LiDAR вимикається, не встигнувши набрати швидкість (помилка обертів двигуна), збільште
`scan_rpm_err_thresh`, щоб дати йому час розкрутитися.

## B.8 Картографування й навігація

### Спершу підготуйте приміщення

- Закрийте (наприклад, картоном) об’єкти, яких LiDAR не бачить: чорні (що не відбивають) і прозорі
  об’єкти, об’єкти нижче площини лазера, дуже тонкі об’єкти, як-от дрібна рідка сітка, дзеркала й
  сильно відбивні об’єкти, а також об’єкти, освітлені світлом із великою часткою ближнього
  інфрачервоного (сонячне світло, лампи розжарювання).
- Робот не може проїхати по товстому килиму або через пороги, вищі за приблизно 5 mm (1/5″).
- Під час картографування нічого не змінюйте в сцені; не відчиняйте й не зачиняйте двері.
- Приберіть зайве й залиште достатньо місця між перешкодами.
- Перегородіть пандуси. Похила підлога нахиляє площину лазера LiDAR і псує карту.

### Помилки «Goal Failed»

Робот не може знайти безпечний шлях, зазвичай тому, що перешкоди стоять надто близько одна до
одної. Він відмовляється від шляху, що проходить надто близько до перешкоди, навіть якщо не
торкається її.

- Переконайтеся, що у вас чиста карта.
- Приберіть перешкоди, а між рештою залиште достатньо місця.

![Чиста карта.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Повільний ПК теж може зривати навігацію. Помилки на зразок
`Transform data too old when converting from odom to map` означають, що обробка одометрії тривала
надто довго. Закрийте важкі програми або використайте швидший ПК.

Швидкість, радіус розширення перешкод (inflation radius — наскільки далеко робот тримається від
перешкод) та інші налаштування є у файлі `/ros_ws/src/makerspet_mini/config/navigation.yaml` у
контейнері ([на GitHub](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml)).
Щодо налаштування шукайте «ROS2 Nav2 tuning»; якщо знайдете кращі значення, будь ласка,
поділіться ними на форумі.

!!! note
    Якщо ви змінили розміри робота (власна конструкція), оновіть їх у `config.yaml` прошивки, в URDF
    і, можливо, у `navigation.yaml`
    ([форум #60](https://github.com/makerspet/support/discussions/60)).

### Карта перекошена або спотворена

Будуйте карту повільно, і рухаючись прямо, і повертаючи; через швидкий рух SLAM сильно перекошує
карту. Спершу перевірте датчики командою `ros2 launch kaiaai_bringup monitor_robot.launch.py`, а
потім будуйте карту, керуючи роботом через teleop. Почніть із простої кімнати (одна перешкода в
центрі).

Якщо карта спотворюється саме під час руху робота, перевірте також калібрування енкодерів (далі).

### Карта спотворюється або робот виїжджає за межі карти (калібрування енкодерів)

Імовірно, реальна швидкість коліс не збігається із заданою, зазвичай тому, що PPR енкодера
(імпульсів на оберт) у `config.yaml` вказано неправильно.

1. Прочитайте поточні значення:

        ros2 param get /pet motor.encoder.ppr

    Також корисні: `motor.left.encoder.now`, `motor.right.encoder.now`, `motor.left.rpm.now`,
    `motor.right.rpm.now`, `base.wheel.diameter` і `base.wheel.track`.

2. Порахуйте імпульси енкодера за один повний оберт колеса й поділіть на 4. Прошивка множить
   налаштоване значення PPR на 4 через квадратурні фронти, тож вводьте значення 1×.
3. Задайте правильний PPR і Max RPM, якого двигун справді може досягти, а потім знову завантажте
   дані скетчу.


### Скан або карта зсувається вбік, коли робот їде прямо

Якщо скан або карта зсувається разом із роботом, коли він їде прямо, а повороти виглядають
правильно (і одометрію відкалібровано), LiDAR встановлено повернутим відносно його системи
координат в URDF. Додайте відповідне зміщення yaw до `rpy` лазерного з’єднання (joint); для LiDAR,
повернутого на 180 градусів, додайте 3.14 rad.

### Робот рухається надто повільно під час навігації

Швидкість під час навігації задає контролер Nav2, а не teleop. У `navigation.yaml`, у розділі
`controller_server`, під `FollowPath`:

- `max_vel_x`: найбільша швидкість уперед у m/s (за замовчуванням 0.22), головний параметр.
  Збільшуйте його поступово, наприклад до 0.30, і встановіть `max_speed_xy` на те саме значення.
- `max_vel_theta`: найбільша швидкість повороту в rad/s (за замовчуванням 1.0).
- `acc_lim_x` і `acc_lim_theta`: за бажання збільште їх, щоб швидше набирати цільову швидкість.

[`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml)
вказує межі приводу `max_lin_vel: 0.4` m/s і `max_ang_vel: 7.72` rad/s (для двигуна на 200 RPM,
зі зниженням до 90%), тож тримайте `max_vel_x` із запасом нижче 0.4. Що вища швидкість, то менше
часу планувальник має на реакцію, тож збільшуйте значення невеликими кроками й перевіряйте.

Після редагування перезапустіть launch-файл навігації. Щоб зберегти зміну, збережіть контейнер в
образ із тегом образу, який ви запускаєте:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### Робот стукає

Якщо ви друкували деталі на 3D-принтері, встановіть у слайсері **Seam Position** на **Random** для
ролика, інакше шов може змушувати його стукати. Зробіть те саме для коліс, інакше робот може трохи
хитатися (додаток D).

## B.9 Еталонний вивід Serial Monitor

### Нормальний запуск: під’єднано до WiFi і ПК з ROS2

Справний робот після скидання (рядки boot ROM пропущено):

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
Board model BDC-30P, version v1.1.0, manufacturer makerspet.com
LIDAR model LDROBOT LD14P
LIDAR RX buffer size 1024, baud rate 230400
Battery ADC attenuation 7.00, voltage 0.99V
Motor driver type IN1_IN2; motor encoder type AB_QUAD
Motor Max RPM 180.00; encoder PPR 1035.00 TPR 4140.00

Connecting to WiFi NETGEAR48 ... connected, IP 192.168.1.5
Connecting to Micro-ROS agent 192.168.1.113 ... success
Syncing time ... OK
UTC time Tue Feb 11 23:02:53 2025
micro-ROS client key 0xDD9181CC; ROS2 node /pet
Micro-ROS initialized
LiDAR info Model: LDROBOT LD14P
startLIDAR() result: OK

Telem avg 106 max 5667ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

Цей вивід записано з живленням від USB і вимкненими батарейками, тому напруга близько 1 V і
нульові оберти LiDAR. З увімкненими батарейками очікуйте напругу ваших батарейок і ненульове
значення LiDAR RPM (B.7).

Місце, де вивід зупиняється, підказує, куди дивитися:

- Зупиняється на `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`: режим налаштування WiFi.
  Під’єднайтеся до `KAIA.AI` і налаштуйте його (B.5).
- Повторює `Connecting to WiFi ...`: див. «ESP32 не під’єднується до WiFi» (B.5).
- Повторює `Connecting to Micro-ROS agent ...`: див. «ESP32 під’єднується до WiFi, але не до ПК з
  ROS2» (B.5).

### Прошивку завантажено, але даних скетчу немає

ESP32-E з набору виводить:

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

Завантажте дані скетчу (розділ 3).
