# Приложение B. Отстраняване на проблеми и често задавани въпроси

Най-честите проблеми, подредени по симптом. Най-новата версия е на
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Търсете следи на две места:

- **ESP32.** Свържете го по USB, отворете Serial Monitor (сериен монитор) на Arduino на 115200 бода
  и натиснете EN (рестарт). Фърмуерът извежда конфигурацията си, хода на свързването и телеметрия
  (вижте B.9).
- **ROS 2.** Прочетете изхода в командния ред, от който сте го стартирали.

## B.1 Къде да потърсите помощ

Ако това приложение не покрива проблема ви, попитайте:

- Във форума за поддръжка: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions).
- В [Discord сървъра на Maker's Pet](https://discord.gg/3y2JKz5T25).

Приложете изхода от Serial Monitor, пълния изход на ROS 2, точната команда `docker run`, системата
(Windows с WSL, Ubuntu, виртуална машина) и снимки на свързването. При проблеми с навигацията
добавете запис на екрана с RViz и терминала, както и видео на робота, заснето с телефон.

## B.2 Захранване и батерии

### Батерията е свързана, но няма захранване

- Проверете ключа ON/OFF на платката.
- Проверете дали проводниците на батерията са в правилните винтови клеми и имат добър контакт.
  Измерете напрежението на захранващите клеми на платката.
- Проверете поляритета. **Обърнатият поляритет ще изгори платката.**
- Раздвижете батериите в държача. Измерете всяка батерия, както и напрежението на клемите на
  държача.
- Проверете дали светодиодът за захранване на ESP32 светва, когато ключът е на ON.

### Мога ли да използвам Li-Ion акумулатори 18650 вместо 6×AA?

Платката BDC-30P е проектирана за алкални батерии и **няма вградена защита** за акумулаторни
батерии. Ако все пак ги използвате, в основата от 120 mm се побира държач за два акумулатора 18650:

- Използвайте **защитени** акумулатори, свързани последователно (защита от късо съединение,
  свръхток, презареждане, дълбоко разреждане и т.н.).
- Изваждайте акумулаторите, за да ги зареждате в собственото си зарядно.
- Роботът консумира до около 3 A продължително и около 5 A пиково; обичайната консумация е много
  по-ниска (вижте [Консумация на енергия](#power-consumption)).

Монтирайте задните дистанционни в крайните резервни отвори на основата, поставете ограничителя на
държача зад батерията с два винта M3 с потъваща глава и използвайте по-широкия пръстен на LiDAR-а,
който съответства на позициите на задните дистанционни.

!!! warning
    Използването на акумулаторни батерии е на ваш собствен риск.

!!! tip
    Ако държачът за 18650 опира в дистанционните за LiDAR-а, сравнете сглобката със снимката на
    модификацията с 18650 в глава 1: задните дистанционни влизат в крайните резервни отвори на
    основата.

### Какво напрежение на батерията задвижва моторите? (Vbat, Vmot, JP2)

Платката **повишава** напрежението на батерията (Vbat) до напрежението на моторите (Vmot), с
резерв от около 2 V:

- За Vmot 12 V (JP2 затворен, по подразбиране) Vbat трябва да е около 6–10 V. Батерия LiPo 3S
  (11.1 V) няма да работи надеждно; използвайте пакет 2S (около 7.4 V).
- За Vmot 24 V (JP2 отворен) Vbat може да е около 6–21 V.

JP2 избира изходното напрежение Vmot; той не подава суровото напрежение на батерията към моторите.

### Консумация на енергия {: #power-consumption }

Измерено с батерия 9 V, ESP32, свързан с компютъра с ROS 2 по WiFi (USB е изключен), работещ
LiDAR LDROBOT LD14P и два мотора N20 за 12 V, фърмуер 0.8.0-iron:

| Условие | Ток от батерията |
|---|---|
| И двата мотора са спрени | около 240 mA |
| И двата мотора на пълна мощност, въртят се свободно | около 430–450 mA |

## B.3 Мотори и енкодери

### Мотор не се върти или се държи странно

Започнете с механиката и свързването:

- Уверете се, че езичето на дистанционното за платката не допира мотор (вижте фигурата).
  Блокиран мотор може да изгори.
- Проверете дали ключът е на ON и дали батериите са свързани и нови.
- **Проверете още веднъж връзките на моторите** – най-честият проблем:
    - Корпусът на конектора на мотора може да се плъзне нагоре и да излезе от пиновете. Натиснете
      го обратно докрай.
    - Уверете се, че проводниците на моторите отиват в правилните винтови клеми.
    - Проводник във винтова клема може да се откъсне или да няма контакт. Следвайте глава 1 за
      надеждни връзки.
- Проверете зеления светодиод на всеки мотор. Ако не свети, енкодерът няма захранване: проверете
  батерията, ключа и връзките на кабела в двата края.
- Пазете редуктора от боклуци; те могат да заклинят зъбните колела и да изгорят мотора.
- Не затягайте прекалено винтовете на моторите. Огъната пластмаса (включително основата) може да
  закачи зъбните колела или диска на енкодера и да изгори мотора.
- Завъртете внимателно магнита, за да завъртите вала на мотора. Той трябва да се върти свободно; ако не, моторът или редукторът му може да е заклинен.
- Огънати сензори на енкодера могат да допират колелото на енкодера. Изправете ги и проверете
  дали магнитът се върти свободно.

![Езичето на дистанционното не бива да допира мотора, както е тук.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

След това тествайте: стартирайте дистанционното управление в ROS 2 и натиснете **W**, за да
завъртите моторите напред.

### Мотор изобщо не се движи

- Проверете дали кабели не пречат на магнита на енкодера.
- Проверете дали някой от моторите не е механично блокиран.
- Проверете дали проводниците M1 и M2 са здраво свързани към платката.
- Проверете дали батериите са нови.

### Единият мотор работи, а другият – не

Разменете двата мотора (вижте глава 1). Ако проблемът се премести с мотора, виновен е моторът или
кабелът му; ако остане от същата страна, проверете връзките на платката от тази страна.

### Мотор се върти на пълна скорост в една посока, каквато и команда да дадете

Напред, назад и спиране дават един и същ резултат.

- Разменете проводниците ENCA и ENCB на енкодера на мотора.
- Проверете дали двата проводника на енкодера са свързани надеждно.

### Мотор се върти само на пълна скорост, но сменя посоката

Вероятно проводник на енкодера има лош контакт – на платката или на мотора.

### Двата мотора се въртят с една фиксирана скорост и многократното натискане на клавиш не я променя

Обикновено е от свързването на моторите. Опитайте да размените M+ и M− и/или ENCA и ENCB
([форум #63](https://github.com/makerspet/support/discussions/63)).

### Мотор се върти в грешна посока, но иначе реагира правилно

Разменете проводниците ENCA и ENCB на мотора, след това разменете проводниците му M1 и M2.

### Мотор се върти неравномерно

- Проверете за нестабилни връзки на проводниците.
- С мотори на други производители (не от Maker's Pet) може да се наложи да настроите PID
  коефициентите на моторите в `config.yaml`.

### Моторът рязко променя скоростта си

Проверете запояването на платката на енкодера на мотора и запоете отново разхлабените компоненти.

![Лошо запоен сензор на Хол на платката на енкодера на N20.](yt:jNF1pKFe9b8@0:02)

### Мотор се върти на пълна скорост при включване, преди WiFi да се свърже

Някои GPIO на ESP32 за драйвера на моторите са плаващи или минават в HIGH по време на зареждане
или рестарт и въртят мотора на пълна скорост, докато фърмуерът не поеме контрола. Това не е грешка
в свързването. Задайте тези пинове на LOW с `digitalWrite(pin, LOW);` в самото начало на `setup()`.

### Моторът ми не се върти, не сменя скоростта си или не спира (външен драйвер за мотори)

С отделна платка драйвер за мотори фърмуерът подава PWM на входовете IN1/IN2 на драйвера.
TB6612FNG, DRV8871, DRV8833, DRV8835 и L298N работят. Нужни са две неща:

1. **Дръжте пиновете за разрешаване (enable) на драйвера на HIGH**, иначе моторът няма да тръгне.
   При TB6612FNG свържете PWMA, PWMB и STBY към високо ниво; при L298N – ENA и ENB (с джъмперите на
   платката или към 5 V). Или ги свържете към високо ниво с проводници, или добавете
   `digitalWrite(PWMA, HIGH);` (и т.н.) в началото на `setup()`.
2. **Задайте типа на драйвера в `config.yaml`** (`IN1_IN2` за тези драйвери) и задайте GPIO на
   всеки мотор. Ако колело се върти в грешна посока или не спира, разменете `in1`/`in2` на този
   мотор или `a`/`b` на енкодера му.

Вижте [примера с TB6612FNG](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/),
схемата по-долу ([форум #24](https://github.com/makerspet/support/discussions/24)) и
[справочника за конфигурационния файл](https://blog.kaia.ai/kaiaai-configuration-file). Изберете
произволни GPIO в рамките на ограниченията на ESP32
([ESP32](https://makerspet.com/blog/esp32-gpio-limitations/),
[ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/)).
L298N, свързан по този начин, работи с непроменения фърмуер и `config.yaml`
([форум #77](https://github.com/makerspet/support/discussions/77)).

![Свързване на TB6612FNG към 30-пинов ESP32; номерата на GPIO са пример. От форум #24.](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### Използване на BLDC мотор с вграден контролер (тип ESC, изход FG)

Петпроводните BLDC мотори „тип ESC“ имат вграден драйвер, така че не е нужен външен ESC. В
`config.yaml` задайте `motor.driver.type: PWM_CW` и `motor.encoder.type: FG`, след това задайте
GPIO за FG, PWM и CW за всяка страна.

- FG съобщава само скоростта, не и посоката; посоката следва входа CW/CCW.
- PID регулаторът се нуждае от около 1000 PPR. Сигнал FG с малко PPR прави управлението при ниска
  скорост нервно.

!!! warning
    Входовете PWM и CW на BLDC мотора може да са изтеглени вътрешно към 12 V или 24 V, което ще
    повреди ESP32. Използвайте преобразувател на логически нива.

### Мога ли да използвам IMU (BNO055, MPU6050) вместо енкодери на колелата?

Не. Няма вградена поддръжка на IMU, а PID регулаторът на моторите се нуждае от енкодери, за да
управлява оборотите. Можете да картографирате и навигирате без одометрия (опция в
`navigation.yaml`), но не и без енкодери. Предаването на данни от IMU е възможно, но не е
тривиално: връзката WiFi/UDP губи част от пакетите на IMU при висока честота.

## B.4 Arduino IDE: компилиране и качване

### Компилирането спира с „This code runs on ESP32“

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

Изберете платката си в **Tools → Board → ESP32 Arduino** (обикновено ESP32 Dev Module). Ако ESP32
Arduino го няма в списъка, добавете пакета за платки ESP32 на Espressif (глави 2 и 8).

### Коя версия на пакета за платки ESP32 да използвам?

Използвайте **2.0.17**.

- Не 2.0.15: в нея HardwareSerial не работи, така че LiDAR-ът не връща данни. Използвайте 2.0.16
  или по-нова.
- Не 3.x: в нея са премахнати `ledcAttachPin` и `ledcSetup`, така че фърмуерът не се компилира.

### „use of deleted function MotorController()“ или „ledcAttachPin was not declared“

Library Manager на Arduino IDE 2.x може тихомълком да замени библиотеките MotorController и PID на
фърмуера с едноименни. Копирайте отново библиотеките на фърмуера в папката с библиотеки на Arduino
и ги преименувайте (например `MotorController_kaia`).

Редовете `#include` в скеча не е нужно да се променят: Arduino намира библиотеките по заглавните
им файлове, а не по имената на папките. Друга възможност е да инсталирате Arduino IDE наново и да
не инсталирате библиотеки от трети страни; използвайте само тези, които идват с фърмуера.

### Качването спира с „Failed to connect to ESP32: No serial data received“

Качването спира на `Connecting......`:

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

Опитайте отново и щом се появи `Connecting...`, задръжте бутона **BOOT** на ESP32 за 3–5 секунди,
след което го отпуснете. Същото важи и за качването на данните на скеча (SPIFFS). Някои платки
изобщо не се нуждаят от BOOT.

### Качването под Ubuntu спира: „No module named 'serial'“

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

Инсталирайте pyserial (глава 8):

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### Arduino IDE не открива COM порта на ESP32

- Уверете се, че ESP32 е захранен и светодиодът му за захранване свети.
- Опитайте с друг USB кабел. Някои са **само за зареждане**, без проводници за данни.
- Чипът USB-сериен порт на ESP32 може да се повреди. Опитайте ESP32 на друг компютър и друг ESP32
  на вашия.

### Качването на SPIFFS спира: „No port specified“ или „Could not open COM3“

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

Рестартирайте Arduino IDE и опитайте отново.

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- **Затворете Serial Monitor** – това е най-честата причина; той държи порта зает.
- Уверете се, че ESP32 е свързан и USB серийният му порт работи.
- Опитайте с друг компютър или с друг ESP32.

### Качването на SPIFFS спира: „SPIFFS_write error(-10010)“

```
SPIFFS_write error(-10010): unknown
error adding file!
```

Име на файл в папката `data` на скеча е твърде дълго. Имената трябва да са до 30 знака.

### Качването на SPIFFS спира: „This chip is ESP32-S3 not ESP32“

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

Изберете правилната платка в Arduino IDE.

### Командата за качване на SPIFFS не се появява в Arduino IDE 2.x

Arduino IDE 2.x се нуждае от отделна добавка за качване на SPIFFS (глава 2): копирайте цялото
съдържание на папката `.arduinoIDE` на добавката в `C:\Users\<your user name>\.arduinoIDE\plugins\`
и рестартирайте IDE. Ако командата пак не се появи, инсталирайте Arduino IDE 1.8.19 с неговата
добавка за SPIFFS наред с 2.x ([форум #87](https://github.com/makerspet/support/discussions/87)).

### Качването на SPIFFS под Ubuntu спира без причина

Добавката създава образа, като че ли не опитва да го качи и спира с грешка:

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

Качете данните на скеча от компютър с Windows. При един от сглобилите робота това се случваше
всеки път с Arduino IDE 1.8.19 под Ubuntu 24.04; Arduino IDE 2.x под Windows работеше
([форум #70](https://github.com/makerspet/support/discussions/70)).

### Serial Monitor извежда безсмислени символи

- Задайте Serial Monitor на 115200 бода.
- Натиснете бутона EN (рестарт) на ESP32. Безсмислени символи често се появяват веднага след
  качване на фърмуера.

### Кои платки ESP32 се поддържат?

ESP32, ESP32-S3 и ESP32-E. За всяка има съответен конфигурационен файл в
[папката data](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data) на фърмуера.
Платката от комплекта използва [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
по подразбиране.

!!! warning
    Конфигурация за ESP32-S3 на обикновен ESP32 (или обратното) може да кара платката да зарежда
    отново и отново в режим за настройка на WiFi (AP): конфигурациите използват различен GPIO за
    бутона за рестарт, така че бутонът изглежда постоянно натиснат.

## B.5 WiFi и свързване с компютъра с ROS 2

### Какво ви казва светодиодът за активност на ESP32

| Светодиод | Значение |
|---|---|
| Свети постоянно | Режим AP: ESP32 поддържа собствена WiFi точка за достъп `KAIA.AI` за настройка |
| Мига бавно, веднъж в секунда | Свързва се с вашата WiFi мрежа |
| Мига много бавно, веднъж на 20 секунди | Свързан е с WiFi, свързва се с компютъра с ROS 2 |
| Мига бързо | Свързан е с компютъра с ROS 2 |

### Как да нулирате настройките на WiFi

За да въведете отново името и паролата на WiFi мрежата или IP адреса на компютъра си:

1. Захранете ESP32 (по USB или от батерията).
2. Натиснете бутона за рестарт (EN) на ESP32.
3. До една секунда натиснете и задръжте BOOT. Светодиодът мига много бързо.
4. Задръжте BOOT, докато светодиодът не започне да свети постоянно.
5. Отпуснете BOOT. ESP32 се рестартира в режим AP (настройка на WiFi).
6. Свържете телефона или компютъра си към WiFi мрежата `KAIA.AI`, отворете `http://192.168.4.1`,
   въведете настройките си и щракнете върху **Connect**. Connect записва настройките и рестартира
   ESP32; бутон Save няма.

!!! tip
    Докато сте свързани с `KAIA.AI`, можете да проверите какво е записал ESP32 на
    `http://192.168.4.1/network.yaml` (настройки на WiFi) и `http://192.168.4.1/config.yaml`
    (конфигурация на платката) ([форум #93](https://github.com/makerspet/support/discussions/93)).

### ESP32 не се свързва с WiFi

- Проверете въведените име и парола на WiFi мрежата.
- WiFi мрежата ви трябва да е на **2.4 GHz**; ESP32 не поддържа 5 GHz.
- Натиснете бутона за рестарт (EN) на ESP32. Това често помага, ако WiFi е настроен правилно.
- Уверете се, че сте качили правилния `config.yaml` за своята платка (вижте следващата точка).
- Нулирайте настройките на WiFi (по-горе) и въведете настройките си отново.

### ESP32 винаги стартира настройката на WiFi: „BOOT button pressed“

ESP32 никога не се присъединява към вашата WiFi мрежа. Вместо това при всяко стартиране Serial
Monitor показва бутона BOOT като натиснат и ESP32 пуска своята точка за достъп за настройка
`KAIA.AI`, въпреки че не докосвате бутона:

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

Бутонът BOOT почти сигурно е изправен. Данните на скеча съдържат грешен `config.yaml` за вашата
платка. Платките, които фърмуерът поддържа, използват различни GPIO пинове за бутона BOOT.
Конфигурация, написана за друга платка, сочи към пин, който вашата платка не използва, и фърмуерът
чете този пин като задържан бутон.

За да го поправите, качете като данни на скеча конфигурацията, която съответства на платката ви
(глава 3). За драйверната платка Maker's Pet BDC-30P от комплекта с 30-пиновия модул Maker's Pet
ESP32-E това е [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
по подразбиране.

### ESP32 се свързва с WiFi, но не и с компютъра с ROS 2

Serial Monitor непрекъснато извежда `Connecting to Micro-ROS agent ...` без `success`.

- Уверете се, че контейнерът `kaiaai/kaiaai:iron` работи и че в него сте стартирали
  `ros2 launch kaiaai_bringup physical.launch.py`.
- Уверете се, че роботът и компютърът са в една и съща локална WiFi мрежа.
- WiFi мрежите в кафенета, ресторанти и университети често не позволяват на устройствата да
  комуникират помежду си (изолация на клиентите, „client isolation“). Тествайте с мобилна точка
  за достъп (hotspot) от телефон
  ([форум #69](https://github.com/makerspet/support/discussions/69)).
- Уверете се, че защитната стена на компютъра ви приема входящи локални връзки.
- Опитайте да изключите антивирусната програма. (Avast започна да блокира тези портове през
  декември 2025 г.)
- Проверете дали IP адресът на компютъра ви не се е сменил. Ако е, нулирайте настройките на WiFi
  и въведете новия адрес.

- Като последна мярка обвържете публикуваните портове с IPv4 адреса на компютъра си в командата
  `docker run`. Това помогна на потребител на Windows, който можеше да пингне робота
  ([форум #93](https://github.com/makerspet/support/discussions/93)):

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### Чести грешки CRC или „message(s) lost“

Честите редове `RESULT_CRC_ERROR` и `N message(s) lost` в изхода на ROS 2 (и блокирания „queue
full“ в RViz) почти винаги означават изгубени WiFi пакети, а не повреда в LiDAR-а.

- Дръжте робота и компютъра близо до WiFi рутера.
- Използвайте отделна мрежа на 2.4 GHz и избягвайте натоварване на WiFi, докато роботът работи:
  стрийминг на видео, големи изтегляния, синхронизиране с облака (например OneDrive).
- Проверете дали компютърът не е натоварен до краен предел откъм процесор или памет и дали
  батерията не е изтощена.
- Дръжте антената на платката на ESP32 на няколко сантиметра от мед и други платки, отгоре и
  отдолу, с края с антената и USB насочен навън. Не слагайте ESP32 като сандвич между LiDAR-а и
  основната платка. Предпочитайте модул, чиято антена стърчи извън ръба на платката.
- Ако се случва само при един робот, опитайте с ESP32, за който знаете, че работи. Някои модули
  предават зле ([форум #47](https://github.com/makerspet/support/discussions/47)).

### Грешки на Micro-ROS в Serial Monitor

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

Натиснете бутона за рестарт (EN) на ESP32.

## B.6 Docker и ROS 2 на компютъра

### `docker run` или `docker pull` спира: „error during connect“

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

Docker engine не работи. Стартирайте Docker Desktop и опитайте отново.

### `docker run` спира: „Ports are not available“

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

Рестартирайте компютъра с Windows.

### `docker run` спира: името на контейнера „/makerspet“ вече се използва

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

Контейнерът `makerspet` от предишния път още работи. Спрете го и изпълнете `docker run` отново:

```
docker container stop makerspet
```

За да избегнете това, когато приключите, излизайте от всички командни редове на контейнера,
вместо просто да затваряте прозореца на PowerShell.

### RViz или друг графичен интерфейс не стартира: „could not connect to display“

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

Под Windows стартирайте X сървъра, преди да пускате графичен интерфейс. Под Ubuntu проверете дали
сте използвали командата `docker run` за Ubuntu (глава 8), а не тази за Windows.

### Не успявам да накарам X11 да работи: гледайте графичните интерфейси през VNC

Използвайте VNC (например вместо XQuartz на Mac); TigerVNC и Xfce са в образа. Стартирайте
контейнера и VNC сървъра, след това насочете VNC клиент към `localhost:5901`:

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### Команда на ROS 2 не завършва дори след Ctrl-C

От друг прозорец на Bash в контейнера изведете процесите с `ps -al` и прекратете с `kill`
блокиралите процеси `ros2` и `python3` по PID (тук 334 и 272):

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### Инсталирането на WSL2 под Windows не успява

Следвайте [инструкциите за инсталиране на WSL](https://learn.microsoft.com/en-us/windows/wsl/install)
и [страницата за отстраняване на проблеми с WSL](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting)
на Microsoft. Като последна мярка стартирайте Ubuntu във виртуална машина (приложение A); ROS 2 ще
работи със забавяне.

### Как да запазя промените си, когато рестартирам контейнера?

Нов контейнер от образа губи промените, направени в стария. Запазете работещия контейнер в образа
с commit; за да направите резервно копие извън компютъра си, качете го (push) в своето хранилище в
Docker Hub:

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

За образа с Jazzy използвайте `kaiaai/kaiaai:jazzy`.

!!! warning
    Не запазвайте и не публикувайте образ, който съдържа тайни данни, например данните за вход в
    WiFi мрежата ви.


### Управление на повече от един робот от един компютър

Най-просто: по един контейнер на Docker за всеки робот, всеки със собствено `--name` и UDP порт на
хоста. Насочете настройките на WiFi на всеки робот към неговия порт:

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

За истинско разделяне на темите по пространства от имена (namespaces) редактирайте YAML файловете
в `/ros_ws/src/makerspet_mini/config` (например
[`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml)) по
подобие на Turtlebot3. С образа с Jazzy всеки контейнер получава собствена мрежа, така че не е
нужно `--ipc=host`.

### Стартиране на частта с ROS 2 на Raspberry Pi (ARM64)

Образът на Docker е само за x86-64, затова на платка ARM64 като Raspberry Pi инсталирайте ROS 2
директно:

1. Инсталирайте Ubuntu 22.04 на Pi.
2. Инсталирайте ROS 2 Iron с
   [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh)
   (или по официалните инструкции за ROS 2 Iron за Ubuntu).
3. Инсталирайте добавките на Kaia.ai с
   [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh).

За ROS 2 Jazzy използвайте Ubuntu 24.04 с
[`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh)
и [`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh).

!!! note
    Роботът от комплекта няма Raspberry Pi на борда; Pi само замества компютъра.

## B.7 LiDAR

Проверете по ред: LiDAR-ът се върти, ESP32 получава данните му, данните стигат до ROS 2.

### LiDAR-ът не се върти

LiDAR-ът трябва да започне да се върти, щом роботът се свърже с компютъра с ROS 2. Ако не стане:

- Проверете свързването на LiDAR-а.
- Проверете дали моделът ви е в [списъка с поддържани модели LiDAR](https://github.com/kaiaai/kaiaai).
- Уверете се, че и фърмуерът, и ROS 2 са настроени за вашия модел (вижте по-долу). И двата са
  настроени по подразбиране за LDROBOT LD14P.

### Проверете дали ESP32 получава данните от LiDAR-а

Докато LiDAR-ът се върти, следете телеметрията в Serial Monitor. **LiDAR RPM не бива да е нула:**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

`LiDAR RPM 0.00` означава, че ESP32 не получава данни от LiDAR-а. Проверете свързването и
настройката на модела.

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    Подобно изглеждащите модели не са непременно съвместими. Един от сглобилите робота с LDROBOT
    LD14 (не LD14P) виждаше `LiDAR RPM 0.00` и никакво сканиране в RViz; с LD14P проблемът изчезна
    ([форум #62](https://github.com/makerspet/support/discussions/62)).

### Проверете дали данните от LiDAR-а стигат до ROS 2

Стартирайте RViz:

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

Трябва да видите точките от LiDAR-а на живо. Ако не, прочетете изхода на ROS 2 в терминала:

- Проверете изведения модел на LiDAR-а (`LDS model ...`). Ако не е вашият, частта с ROS 2 е
  настроена погрешно (вижте по-долу).
- Търсете грешки CRC и редове „message(s) lost“. Причинява ги ненадежден WiFi (B.5), но също и
  грешен модел LiDAR в настройките на ROS 2.

![Изведен е очакваният модел LiDAR; „message(s) lost“ означава изгубени WiFi пакети. От форум #25.](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### Използване на LiDAR, различен от LD14P

Сменете модела на **две** места:

1. **Във фърмуера.** В раздела `lidar:` на `config.yaml` коментирайте всички редове `model:` освен
   вашия, след което качете отново данните на скеча. При зареждане Serial Monitor трябва да изведе
   `LIDAR model` и вашия модел.
2. **В ROS 2.** В контейнера задайте `lidar_model` в `/ros_ws/src/makerspet_mini/config/telem.yaml`
   (например `3IROBOTIX-DELTA-2G`). Запазете контейнера с commit, за да запазите промяната (B.6).

([Форум #25](https://github.com/makerspet/support/discussions/25).) Ръководства за свързване (на
английски):

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![Delta-2G, свързан към порта за LiDAR на BDC-30P. От форум #25.](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![Разположение на изводите на конектора на LDS02RR. От форум #45.](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    Изходът TX на Delta-2G е 5 V, а не 3.3 V. Можете да поставите резистор (от 100 Ω до 10 kΩ)
    последователно на TX ([форум #25](https://github.com/makerspet/support/discussions/25)).

### По-евтин самоделен адаптер за LDS02RR

Ако доставката на официалния адаптер за LDS02RR е твърде скъпа, задвижете мотора на LiDAR-а с
TB6612FNG, свързан по [схемата на LDS02RR-ADPT-V030](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf).
Мястото на конектора се вижда на снимките на продукта (и в разположението на изводите по-горе, от
[форум #45](https://github.com/makerspet/support/discussions/45)), така че не е нужно да отваряте
корпуса. Производствените файлове (CAM/CPL) на адаптера вече не се публикуват.

### Кои пинове на ESP32 за UART на LiDAR-а? (ESP32-S3, WROVER)

- **ESP32-S3:** хардуерен сериен порт 1 на GPIO17 (TX) и GPIO18 (RX).
- **ESP32-WROVER:** GPIO16 и GPIO17 са запазени за PSRAM. Преместете TX/RX на LiDAR-а на GPIO32/33.

Ако LiDAR-ът се изключва, преди да достигне скорост (грешка в оборотите на мотора), увеличете
`scan_rpm_err_thresh`, за да му дадете време да се завърти.

## B.8 Картографиране и навигация

### Първо подгответе помещението

- Закрийте (например с картон) обектите, които LiDAR-ът не може да засече: черни (неотразяващи) и
  прозрачни обекти, обекти под равнината на лазера, много тънки обекти като фина рядка мрежа,
  огледала и силно отразяващи обекти, както и обекти, осветени със светлина с много близка
  инфрачервена компонента (слънчева светлина, крушки с нажежаема жичка).
- Роботът не може да минава през дебел килим или прагове, по-високи от около 5 mm (1/5″).
- Не променяйте нищо по време на картографирането; не отваряйте и не затваряйте врати.
- Разчистете и оставете достатъчно място между препятствията.
- Преградете рампите. Наклоненият под накланя равнината на лазера на LiDAR-а и разваля картата.

### Грешки „Goal Failed“

Роботът не може да намери безопасен път, обикновено защото препятствията са твърде близо едно до
друго. Той отказва път, който минава твърде близо до препятствие, дори без да го докосва.

- Уверете се, че имате чиста карта.
- Махнете препятствия и оставете достатъчно място между останалите.

![Чиста карта.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Бавен компютър също може да провали навигацията. Грешки като
`Transform data too old when converting from odom to map` означават, че обработката на одометрията
е отнела твърде много време. Затворете тежките програми или използвайте по-бърз компютър.

Скоростта, радиусът на разширение на препятствията (inflation radius – колко далеч от препятствията
се държи роботът) и други настройки са в `/ros_ws/src/makerspet_mini/config/navigation.yaml` в
контейнера ([в GitHub](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml)).
За настройката потърсете „ROS2 Nav2 tuning“; ако намерите по-добри стойности, моля, споделете ги
във форума.

!!! note
    Ако сте променили размера на робота (собствена конструкция), обновете го във `config.yaml` на
    фърмуера, в URDF и евентуално в `navigation.yaml`
    ([форум #60](https://github.com/makerspet/support/discussions/60)).

### Картата е изкривена или деформирана

Картографирайте бавно – както при движение направо, така и при завиване; бързото движение кара SLAM
силно да изкриви картата. Първо проверете сензорите с
`ros2 launch kaiaai_bringup monitor_robot.launch.py`, после картографирайте, като управлявате с
дистанционното управление. Започнете с проста стая (едно препятствие в средата).

Ако картата се изкривява именно докато роботът се движи, проверете и калибрирането на енкодерите
(следващата точка).

### Картата се изкривява или роботът излиза извън картата (калибриране на енкодерите)

Реалната скорост на колелата вероятно не съвпада със зададената, обикновено защото PPR на
енкодера (импулси на оборот) в `config.yaml` е грешен.

1. Прочетете текущите стойности:

        ros2 param get /pet motor.encoder.ppr

    Полезни са също: `motor.left.encoder.now`, `motor.right.encoder.now`, `motor.left.rpm.now`,
    `motor.right.rpm.now`, `base.wheel.diameter` и `base.wheel.track`.

2. Пребройте импулсите на енкодера за един пълен оборот на колелото и разделете на 4. Фърмуерът
   умножава зададения PPR по 4 заради фронтовете на квадратурния сигнал, затова въведете
   стойността за 1×.
3. Задайте правилния PPR и Max RPM, които моторът реално може да достигне, след което качете
   отново данните на скеча.


### Сканирането или картата се плъзга встрани, когато роботът се движи направо

Ако сканирането или картата се плъзга заедно с робота при движение направо, но завиването изглежда
правилно (и одометрията е калибрирана), LiDAR-ът е монтиран завъртян спрямо своята система
координати в URDF. Добавете съответното отместване по ъгъла на завъртане (yaw) в `rpy` на ставата
на лазера; за LiDAR, монтиран завъртян на 180 градуса, добавете 3.14 rad.

### Роботът се движи твърде бавно по време на навигация

Скоростта при навигация се задава от контролера на Nav2, а не от дистанционното управление. Във
`navigation.yaml`, раздел `controller_server`, под `FollowPath`:

- `max_vel_x`: максимална скорост напред в m/s (по подразбиране 0.22) – основната настройка.
  Увеличавайте я постепенно, например до 0.30, и задайте `max_speed_xy` на същата стойност.
- `max_vel_theta`: максимална скорост на завиване в rad/s (по подразбиране 1.0).
- `acc_lim_x` и `acc_lim_theta`: по желание ги увеличете, за да достига роботът целевата скорост
  по-бързо.

[`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml)
посочва границите на задвижването като `max_lin_vel: 0.4` m/s и `max_ang_vel: 7.72` rad/s (за
мотора с 200 RPM, намалени до 90%), така че дръжте `max_vel_x` доста под 0.4. При по-висока
скорост планировчикът има по-малко време да реагира, затова увеличавайте стойностите на малки
стъпки и тествайте.

След редактиране рестартирайте навигацията. За да запазите промяната, запазете контейнера с commit
с етикета на образа, който използвате:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### Роботът издава чукащ звук

Ако сте отпечатали частите на 3D принтер, задайте в слайсера **Seam Position** на **Random** за
опорната ролка, иначе шевът може да я кара да чука. Направете същото и за колелата, иначе роботът
може леко да се клатушка (приложение D).

## B.9 Примерен изход в Serial Monitor

### Нормално стартиране: свързан с WiFi и с компютъра с ROS 2

Работещ робот след рестарт (редовете на boot ROM са пропуснати):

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

Това е записано при захранване по USB с изключена батерия, затова напрежението е около 1 V, а
оборотите на LiDAR-а са нула. С включена батерия очаквайте напрежението на батерията си и ненулеви
обороти на LiDAR-а (B.7).

Мястото, където спира, ви казва къде да търсите:

- Спира на `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`: режим за настройка на WiFi.
  Свържете се с `KAIA.AI` и го настройте (B.5).
- Повтаря `Connecting to WiFi ...`: вижте „ESP32 не се свързва с WiFi“ (B.5).
- Повтаря `Connecting to Micro-ROS agent ...`: вижте „ESP32 се свързва с WiFi, но не и с компютъра
  с ROS 2“ (B.5).

### Фърмуерът е качен, но няма данни на скеча

ESP32-E от комплекта извежда:

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

Качете данните на скеча (глава 3).
