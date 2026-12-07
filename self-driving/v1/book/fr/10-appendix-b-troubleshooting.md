# Annexe B. Dépannage et FAQ

Les problèmes les plus courants, classés par symptôme. La version la plus récente se trouve sur
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Cherchez des indices à deux endroits :

- **L'ESP32.** Branchez-le en USB, ouvrez le Serial Monitor de l'Arduino IDE à 115200 bauds et
  appuyez sur EN (réinitialisation). Le firmware affiche sa configuration, la progression de la
  connexion et la télémétrie (voir B.9).
- **ROS2.** Lisez la sortie dans le terminal où vous l'avez lancé.

## B.1 Où trouver de l'aide

Si cette annexe ne couvre pas votre problème, posez votre question :

- Sur le forum d'assistance : [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions).
- Sur le [serveur Discord de Maker's Pet](https://discord.gg/3y2JKz5T25).

Joignez la sortie du Serial Monitor, la sortie complète de ROS2, votre commande `docker run` exacte,
votre système (Windows avec WSL, Ubuntu, une machine virtuelle) et des photos du câblage. Pour les
problèmes de navigation, ajoutez un enregistrement d'écran de RViz et du terminal, ainsi qu'une
vidéo du robot prise au téléphone.

## B.2 Alimentation et piles

### Piles branchées, mais pas d'alimentation

- Vérifiez l'interrupteur ON/OFF de la carte.
- Vérifiez que les fils des piles sont dans les bons borniers à vis et font bon contact. Mesurez la
  tension aux bornes d'alimentation de la carte.
- Vérifiez la polarité. **Une inversion de polarité grille la carte.**
- Faites bouger les piles dans le boîtier. Mesurez chaque pile, ainsi que la tension aux bornes du
  boîtier.
- Vérifiez que la LED d'alimentation de l'ESP32 s'allume quand l'interrupteur est sur ON.

### Puis-je utiliser des accus Li-Ion 18650 au lieu de 6 piles AA ?

La carte BDC-30P est conçue pour des piles alcalines et n'a **aucune protection intégrée** pour les
accus rechargeables. Si vous les utilisez malgré tout, la base de 120 mm accueille un support de
deux accus 18650 :

- Utilisez des accus **protégés** en série (court-circuit, surintensité, surcharge, décharge
  profonde, etc.).
- Retirez les accus pour les recharger dans votre propre chargeur.
- Le robot consomme jusqu'à environ 3 A en continu et environ 5 A en pointe ; la consommation
  typique est bien plus faible (voir [Consommation électrique](#power-consumption)).

Montez les entretoises arrière dans les trous de réserve extérieurs de la base, fixez la butée du
support d'accus derrière les accus avec deux vis M3 à tête fraisée, et utilisez la jupe du LiDAR
plus large, adaptée à la position des entretoises arrière.

!!! warning
    L'utilisation d'accus rechargeables se fait à vos risques et périls.

!!! tip
    Si le support 18650 touche les entretoises du LiDAR, comparez votre montage avec la photo de la
    modification 18650 au chapitre 1 : les entretoises arrière vont dans les trous de réserve
    extérieurs de la base.

### Quelle tension de piles alimente les moteurs ? (Vbat, Vmot, JP2)

La carte **élève** la tension des piles (Vbat) jusqu'à la tension des moteurs (Vmot), avec une
marge d'environ 2 V :

- Pour une Vmot de 12 V (JP2 fermé, par défaut), Vbat doit être d'environ 6 à 10 V. Une LiPo 3S
  (11.1 V) ne fonctionnera pas de façon fiable ; utilisez un pack 2S (environ 7.4 V).
- Pour une Vmot de 24 V (JP2 ouvert), Vbat peut aller d'environ 6 à 21 V.

JP2 sélectionne la sortie Vmot ; il ne fait pas passer la tension brute des piles aux moteurs.

### Consommation électrique {: #power-consumption }

Mesurée avec une pile 9 V, l'ESP32 connecté au PC ROS2 en WiFi (USB débranché), un LiDAR LDROBOT
LD14P en marche et deux moteurs N20 12 V, firmware 0.8.0-iron :

| Condition | Courant des piles |
|---|---|
| Les deux moteurs à l'arrêt | environ 240 mA |
| Les deux moteurs à fond, tournant à vide | environ 430–450 mA |

## B.3 Moteurs et encodeurs

### Un moteur ne tourne pas ou se comporte bizarrement

Commencez par la mécanique et le câblage :

- Assurez-vous que la patte d'entretoise de la carte ne touche pas un moteur (voir la figure). Un
  moteur bloqué peut griller.
- Vérifiez que l'interrupteur est sur ON et que les piles sont branchées et neuves.
- **Revérifiez les connexions des moteurs**, le problème le plus courant :
    - Le boîtier du connecteur du moteur peut remonter et sortir de ses broches. Renfoncez-le à fond.
    - Assurez-vous que les fils du moteur vont dans les bons borniers à vis.
    - Un fil de bornier à vis peut casser ou mal faire contact. Suivez le chapitre 1 pour des
      connexions fiables.
- Vérifiez la LED verte de chaque moteur. Éteinte, elle signifie que l'encodeur n'est pas alimenté :
  vérifiez les piles, l'interrupteur et les connexions du câble aux deux extrémités.
- Gardez la boîte de vitesses à l'abri des débris ; ils peuvent bloquer les engrenages et griller
  le moteur.
- Ne serrez pas trop les vis des moteurs. Du plastique déformé (y compris la base) peut accrocher
  les engrenages ou le disque de l'encodeur et griller le moteur.
- Faites tourner doucement l'aimant pour entraîner l'axe du moteur. Il doit tourner librement ;
  sinon, le moteur ou sa boîte de vitesses est peut-être bloqué.
- Des capteurs d'encodeur tordus peuvent toucher la roue de l'encodeur. Redressez-les et vérifiez
  que l'aimant tourne librement.

![La patte d'entretoise ne doit pas toucher le moteur, comme c'est le cas ici.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

Testez ensuite : lancez la téléopération dans ROS2 et appuyez sur **W** pour faire tourner les
moteurs vers l'avant.

### Un moteur ne bouge pas du tout

- Vérifiez qu'aucun câble ne bloque l'aimant de l'encodeur.
- Vérifiez qu'aucun moteur n'est bloqué mécaniquement.
- Vérifiez que les fils M1 et M2 sont bien connectés à la carte.
- Vérifiez que les piles sont neuves.

### Un moteur fonctionne, l'autre non

Intervertissez les deux moteurs (voir le chapitre 1). Si le problème suit le moteur, c'est le moteur
ou son câble qui est en cause ; s'il reste du même côté, vérifiez les connexions de ce côté de la
carte.

### Un moteur tourne à pleine vitesse dans un sens, quelle que soit la commande

Avancer, reculer et s'arrêter donnent tous le même résultat.

- Intervertissez les fils d'encodeur ENCA et ENCB du moteur.
- Vérifiez que les deux fils d'encodeur sont connectés de façon fiable.

### Un moteur ne tourne qu'à pleine vitesse, mais change bien de sens

Un fil d'encodeur fait probablement un mauvais contact, côté carte ou côté moteur.

### Les deux moteurs tournent à une vitesse fixe et appuyer plusieurs fois sur une touche n'y change rien

Généralement le câblage des moteurs. Essayez d'intervertir M+ et M−, et/ou ENCA et ENCB
([forum #63](https://github.com/makerspet/support/discussions/63)).

### Un moteur tourne dans le mauvais sens mais répond correctement par ailleurs

Intervertissez les fils ENCA et ENCB du moteur, puis ses fils M1 et M2.

### Un moteur tourne de façon irrégulière

- Recherchez des connexions de fils capricieuses.
- Avec des moteurs tiers (pas de Maker's Pet), vous devrez peut-être régler les coefficients PID des
  moteurs dans `config.yaml`.

### Le moteur change brusquement de vitesse

Vérifiez les soudures de la carte d'encodeur du moteur et ressoudez les composants mal fixés.

![Un capteur à effet Hall mal soudé sur la carte d'encodeur du N20.](yt:jNF1pKFe9b8@0:02)

### Un moteur tourne à pleine vitesse à la mise sous tension, avant la connexion WiFi

Certaines GPIO de commande des moteurs de l'ESP32 flottent ou passent à l'état HIGH pendant le
démarrage ou la réinitialisation, ce qui fait tourner un moteur à pleine vitesse jusqu'à ce que le
firmware prenne la main. Ce n'est pas un défaut de câblage. Forcez ces broches à LOW avec
`digitalWrite(pin, LOW);` tout au début de `setup()`.

### Mon moteur ne tourne pas, ne change pas de vitesse ou ne s'arrête pas (driver de moteur externe)

Avec une carte driver de moteur séparée, le firmware envoie du PWM sur les entrées IN1/IN2 du
driver. TB6612FNG, DRV8871, DRV8833, DRV8835 et L298N fonctionnent tous. Deux choses sont
indispensables :

1. **Maintenez les broches d'activation du driver à HIGH**, sinon le moteur ne bougera pas. Sur un
   TB6612FNG, reliez PWMA, PWMB et STBY à l'état haut ; sur un L298N, ENA et ENB (avec les cavaliers
   de la carte ou au 5 V). Câblez-les à l'état haut, ou ajoutez `digitalWrite(PWMA, HIGH);` (et
   ainsi de suite) au début de `setup()`.
2. **Indiquez le type de driver dans `config.yaml`** (`IN1_IN2` pour ces drivers) et attribuez les
   GPIO de chaque moteur. Si une roue tourne dans le mauvais sens ou ne s'arrête pas, intervertissez
   `in1`/`in2` de ce moteur, ou `a`/`b` de son encodeur.

Voir l'[exemple complet avec le TB6612FNG](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/),
le schéma ci-dessous ([forum #24](https://github.com/makerspet/support/discussions/24)) et la
[référence du fichier de configuration](https://blog.kaia.ai/kaiaai-configuration-file). Choisissez
n'importe quelles GPIO dans le respect des limitations de l'ESP32
([ESP32](https://makerspet.com/blog/esp32-gpio-limitations/),
[ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/)).
Un L298N câblé de cette façon fonctionne avec le firmware et le `config.yaml` non modifiés
([forum #77](https://github.com/makerspet/support/discussions/77)).

![Câblage d'un TB6612FNG à un ESP32 30 broches ; les numéros de GPIO sont un exemple. Tiré du forum #24.](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### Utiliser un moteur BLDC à contrôleur intégré (type ESC, sortie FG)

Les moteurs BLDC à cinq fils « de type ESC » ont un driver intégré : aucun ESC externe n'est
nécessaire. Dans `config.yaml`, réglez `motor.driver.type: PWM_CW` et `motor.encoder.type: FG`,
puis attribuez les GPIO FG, PWM et CW de chaque côté.

- FG ne renvoie que la vitesse, pas le sens ; le sens suit l'entrée CW/CCW.
- Le PID a besoin d'environ 1000 PPR. Un signal FG à faible PPR rend la commande à basse vitesse
  saccadée.

!!! warning
    Les entrées PWM et CW d'un moteur BLDC peuvent être tirées en interne à 12 V ou 24 V, ce qui
    endommagera l'ESP32. Utilisez un convertisseur de niveaux logiques.

### Puis-je utiliser une IMU (BNO055, MPU6050) au lieu des encodeurs des roues ?

Non. Il n'y a pas de prise en charge intégrée des IMU, et le PID des moteurs a besoin des encodeurs
pour réguler le régime (RPM). Vous pouvez cartographier et naviguer sans odométrie (une option de
`navigation.yaml`), mais pas sans encodeurs. Diffuser les données d'une IMU est possible, mais pas
trivial : la liaison WiFi/UDP perd une partie des paquets IMU à haute fréquence.

## B.4 Arduino IDE : compilation et téléversement

### La compilation échoue avec « This code runs on ESP32 »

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

Sélectionnez votre carte dans **Tools → Board → ESP32 Arduino** (en général ESP32 Dev Module). Si
ESP32 Arduino n'apparaît pas, ajoutez le paquet de cartes ESP32 d'Espressif (chapitres 2 et 8).

### Quelle version du paquet de cartes ESP32 utiliser ?

Utilisez la **2.0.17**.

- Pas la 2.0.15 : son HardwareSerial est défectueux, donc le LiDAR ne renvoie aucune donnée.
  Utilisez la 2.0.16 ou plus récente.
- Pas la 3.x : elle a supprimé `ledcAttachPin` et `ledcSetup`, donc le firmware ne compile pas.

### « use of deleted function MotorController() » ou « ledcAttachPin was not declared »

Le Library Manager de l'Arduino IDE 2.x peut remplacer sans prévenir les bibliothèques
MotorController et PID du firmware par d'autres portant le même nom. Recopiez les bibliothèques du
firmware dans votre dossier de bibliothèques Arduino et renommez-les (par exemple
`MotorController_kaia`).

Les lignes `#include` du sketch n'ont pas besoin de changer : Arduino trouve les bibliothèques par
leurs fichiers d'en-tête, pas par le nom de leur dossier. Vous pouvez aussi réinstaller l'Arduino
IDE de zéro sans installer aucune bibliothèque tierce, en n'utilisant que celles fournies avec le
firmware.

### Le téléversement échoue avec « Failed to connect to ESP32: No serial data received »

Le téléversement s'arrête à `Connecting......` :

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

Réessayez et, dès que `Connecting...` apparaît, maintenez le bouton **BOOT** de l'ESP32 enfoncé
pendant 3 à 5 secondes, puis relâchez-le. Il en va de même pour les téléversements des données du
sketch (SPIFFS). Certaines cartes n'ont pas du tout besoin de BOOT.

### Le téléversement échoue sous Ubuntu : « No module named 'serial' »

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

Installez pyserial (chapitre 8) :

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### L'Arduino IDE ne détecte pas le port COM de l'ESP32

- Assurez-vous que l'ESP32 est alimenté et que sa LED d'alimentation est allumée.
- Essayez un autre câble USB. Certains sont **uniquement de charge**, sans fils de données.
- La puce USB-série de l'ESP32 peut tomber en panne. Essayez l'ESP32 sur un autre PC, et un autre
  ESP32 sur le vôtre.

### Le téléversement SPIFFS échoue : « No port specified » ou « Could not open COM3 »

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

Redémarrez l'Arduino IDE et réessayez.

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- **Fermez le Serial Monitor**, la cause la plus fréquente : il monopolise le port.
- Assurez-vous que l'ESP32 est connecté et que son port série USB fonctionne.
- Essayez un autre PC, ou un autre ESP32.

### Le téléversement SPIFFS échoue : « SPIFFS_write error(-10010) »

```
SPIFFS_write error(-10010): unknown
error adding file!
```

Un nom de fichier du dossier `data` du sketch est trop long. Limitez les noms à 30 caractères.

### Le téléversement SPIFFS échoue : « This chip is ESP32-S3 not ESP32 »

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

Sélectionnez la bonne carte dans l'Arduino IDE.

### La commande de téléversement SPIFFS n'apparaît pas dans l'Arduino IDE 2.x

L'Arduino IDE 2.x a besoin d'un plugin de téléversement SPIFFS séparé (chapitre 2) : copiez tout le
contenu du dossier `.arduinoIDE` du plugin dans `C:\Users\<your user name>\.arduinoIDE\plugins\`
et redémarrez l'IDE. Si la commande n'apparaît toujours pas, installez l'Arduino IDE 1.8.19 avec
son plugin SPIFFS à côté de la 2.x ([forum #87](https://github.com/makerspet/support/discussions/87)).

### Le téléversement SPIFFS échoue sous Ubuntu sans raison

Le plugin construit l'image, ne semble pas tenter le téléversement, et échoue :

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

Téléversez plutôt les données du sketch depuis un PC Windows. Un constructeur a eu ce problème à
chaque fois avec l'Arduino IDE 1.8.19 sous Ubuntu 24.04 ; l'Arduino IDE 2.x sous Windows a
fonctionné ([forum #70](https://github.com/makerspet/support/discussions/70)).

### Le Serial Monitor affiche des caractères illisibles

- Réglez le Serial Monitor sur 115200 bauds.
- Appuyez sur le bouton EN (réinitialisation) de l'ESP32. Des caractères illisibles apparaissent
  souvent juste après le téléversement du firmware.

### Quelles cartes ESP32 sont prises en charge ?

ESP32, ESP32-S3 et ESP32-E. Chacune a un fichier de configuration correspondant dans le
[dossier data](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data) du firmware. La carte
du kit utilise le [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
par défaut.

!!! warning
    Une configuration ESP32-S3 sur un ESP32 classique (ou l'inverse) peut faire redémarrer la carte
    sans cesse en mode de configuration WiFi (AP) : les configurations utilisent une GPIO différente
    pour le bouton de réinitialisation, si bien que le bouton semble enfoncé en permanence.

## B.5 WiFi et connexion au PC ROS2

### Ce que vous indique la LED d'activité de l'ESP32

| LED | Signification |
|---|---|
| Allumée fixe | Mode AP : l'ESP32 crée son propre point d'accès WiFi `KAIA.AI` pour la configuration |
| Clignotement lent, une fois par seconde | Connexion à votre WiFi |
| Clignotement très lent, une fois toutes les 20 secondes | Connecté au WiFi, connexion au PC ROS2 |
| Clignotement rapide | Connecté au PC ROS2 |

### Réinitialiser la configuration WiFi

Pour saisir de nouveau le nom et le mot de passe de votre WiFi ou l'adresse IP de votre PC :

1. Mettez l'ESP32 sous tension (USB ou piles).
2. Appuyez sur le bouton de réinitialisation (EN) de l'ESP32.
3. Dans la seconde qui suit, appuyez sur BOOT et maintenez-le enfoncé. La LED clignote très vite.
4. Maintenez BOOT jusqu'à ce que la LED reste allumée fixe.
5. Relâchez BOOT. L'ESP32 redémarre en mode AP (configuration WiFi).
6. Connectez votre téléphone ou votre PC au WiFi `KAIA.AI`, ouvrez `http://192.168.4.1`, saisissez
   vos paramètres et cliquez sur **Connect**. Connect enregistre les paramètres et redémarre
   l'ESP32 ; il n'y a pas de bouton Save.

!!! tip
    Une fois connecté à `KAIA.AI`, vous pouvez vérifier ce que l'ESP32 a enregistré à
    `http://192.168.4.1/network.yaml` (paramètres WiFi) et `http://192.168.4.1/config.yaml`
    (configuration de la carte) ([forum #93](https://github.com/makerspet/support/discussions/93)).

### L'ESP32 ne se connecte pas au WiFi

- Vérifiez le nom et le mot de passe WiFi que vous avez saisis.
- Votre WiFi doit être en **2.4 GHz** ; l'ESP32 ne prend pas en charge le 5 GHz.
- Appuyez sur le bouton de réinitialisation (EN) de l'ESP32. Cela aide souvent si le WiFi est
  correctement configuré.
- Assurez-vous d'avoir téléversé le bon `config.yaml` pour votre carte (voir l'entrée suivante).
- Réinitialisez la configuration WiFi (ci-dessus) et saisissez de nouveau vos paramètres.

### L'ESP32 démarre toujours la configuration WiFi : « BOOT button pressed »

L'ESP32 ne rejoint jamais votre WiFi. À chaque démarrage, le Serial Monitor indique au contraire que
le bouton BOOT est enfoncé et l'ESP32 lance son point d'accès de configuration `KAIA.AI`, alors que
vous ne touchez pas au bouton :

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

Le bouton BOOT n'y est très probablement pour rien. Les données du sketch contiennent un
`config.yaml` qui ne correspond pas à votre carte. Les cartes prises en charge par le firmware
utilisent des broches GPIO différentes pour le bouton BOOT. Une configuration écrite pour une autre
carte désigne une broche que votre carte n'utilise pas, et le firmware lit cette broche comme un
bouton maintenu enfoncé.

Pour corriger, téléversez comme données du sketch la configuration qui correspond à votre carte
(chapitre 3). Pour la carte de commande Maker's Pet BDC-30P du kit avec le module Maker's Pet
ESP32-E 30 broches, c'est le [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
par défaut.

### L'ESP32 se connecte au WiFi, mais pas au PC ROS2

Le Serial Monitor affiche sans cesse `Connecting to Micro-ROS agent ...` sans `success`.

- Assurez-vous que le conteneur `kaiaai/kaiaai:iron` tourne et que vous y avez lancé
  `ros2 launch kaiaai_bringup physical.launch.py`.
- Assurez-vous que le robot et le PC sont sur le même réseau WiFi local.
- Le WiFi des cafés, des restaurants et des universités empêche souvent les appareils de
  communiquer entre eux (« isolation des clients »). Testez avec le point d'accès d'un téléphone
  ([forum #69](https://github.com/makerspet/support/discussions/69)).
- Assurez-vous que le pare-feu de votre PC accepte les connexions locales entrantes.
- Essayez de désactiver votre antivirus. (Avast a commencé à bloquer ces ports en décembre 2025.)
- Vérifiez si l'adresse IP de votre PC a changé. Si c'est le cas, réinitialisez la configuration
  WiFi et saisissez la nouvelle adresse.

- En dernier recours, liez les ports publiés à l'adresse IPv4 de votre PC dans la commande
  `docker run`. Cela a résolu le problème d'un utilisateur Windows qui pouvait faire un ping vers le
  robot ([forum #93](https://github.com/makerspet/support/discussions/93)) :

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### Erreurs CRC fréquentes ou « message(s) lost »

Des lignes `RESULT_CRC_ERROR` et `N message(s) lost` fréquentes dans la sortie de ROS2 (et des
blocages « queue full » dans RViz) signifient presque toujours des paquets WiFi perdus, pas un
défaut du LiDAR.

- Gardez le robot et le PC près du routeur WiFi.
- Utilisez un réseau 2.4 GHz dédié et évitez les usages intensifs du WiFi pendant que le robot
  tourne : streaming vidéo, gros téléchargements, synchronisation cloud (OneDrive, par exemple).
- Vérifiez que le PC ne manque ni de CPU ni de mémoire, et que les piles ne sont pas faibles.
- Gardez l'antenne PCB de l'ESP32 à quelques centimètres du cuivre et des autres cartes, au-dessus
  comme en dessous, avec l'extrémité antenne/USB tournée vers l'extérieur. Ne prenez pas l'ESP32 en
  sandwich entre le LiDAR et la carte principale. Préférez un module dont l'antenne dépasse du bord
  de la carte.
- Si cela n'arrive que sur un robot, essayez un ESP32 dont vous savez qu'il fonctionne. Certains
  modules émettent mal ([forum #47](https://github.com/makerspet/support/discussions/47)).

### Erreurs micro-ROS dans le Serial Monitor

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

Appuyez sur le bouton de réinitialisation (EN) de l'ESP32.

## B.6 Docker et ROS2 sur le PC

### `docker run` ou `docker pull` échoue : « error during connect »

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

Le moteur Docker ne tourne pas. Démarrez Docker Desktop et réessayez.

### `docker run` échoue : « Ports are not available »

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

Redémarrez votre PC Windows.

### `docker run` échoue : le nom de conteneur « /makerspet » est déjà utilisé

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

Un conteneur `makerspet` tourne encore depuis la dernière fois. Arrêtez-le et relancez `docker run` :

```
docker container stop makerspet
```

Pour éviter cela, quittez tous les terminaux du conteneur quand vous avez fini, au lieu de
simplement fermer la fenêtre PowerShell.

### RViz ou une autre interface graphique ne démarre pas : « could not connect to display »

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

Sous Windows, démarrez le serveur X avant de lancer toute interface graphique. Sous Ubuntu, vérifiez
que vous avez utilisé la commande `docker run` d'Ubuntu (chapitre 8), et non celle de Windows.

### Je n'arrive pas à faire marcher X11 : affichez les interfaces graphiques par VNC

Utilisez VNC (par exemple à la place de XQuartz sur un Mac) ; TigerVNC et Xfce sont dans l'image.
Démarrez le conteneur et le serveur VNC, puis pointez un client VNC vers `localhost:5901` :

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### Une commande ROS2 ne se termine pas, même après Ctrl-C

Depuis une autre fenêtre Bash dans le conteneur, listez les processus avec `ps -al` et tuez avec
`kill` les processus `ros2` et `python3` bloqués par leur PID (ici 334 et 272) :

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### L'installation de WSL2 sous Windows échoue

Suivez les [instructions d'installation de WSL](https://learn.microsoft.com/en-us/windows/wsl/install)
et la [page de dépannage de WSL](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting) de
Microsoft. En dernier recours, faites tourner Ubuntu dans une machine virtuelle (annexe A) ; ROS2
sera lent.

### Comment garder mes modifications quand je redémarre le conteneur ?

Un nouveau conteneur créé à partir de l'image perd les modifications faites dans l'ancien. Faites un
commit du conteneur en cours d'exécution vers l'image ; pour le sauvegarder hors de votre PC,
poussez-le vers votre propre dépôt Docker Hub :

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

Pour l'image Jazzy, utilisez `kaiaai/kaiaai:jazzy`.

!!! warning
    Ne faites pas de commit et ne publiez pas une image qui contient des secrets, comme vos
    identifiants WiFi.


### Piloter plusieurs robots depuis un seul PC

Le plus simple : un conteneur Docker par robot, chacun avec son propre `--name` et son propre port
UDP sur l'hôte. Pointez la configuration WiFi de chaque robot vers son port :

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

Pour de vrais espaces de noms de topics, modifiez les fichiers YAML de
`/ros_ws/src/makerspet_mini/config` (par exemple
[`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml)), à la
manière de Turtlebot3. Avec l'image Jazzy, chaque conteneur a son propre réseau : `--ipc=host`
n'est donc pas nécessaire.

### Faire tourner la partie ROS2 sur un Raspberry Pi (ARM64)

L'image Docker est uniquement x86-64 ; sur une carte ARM64 comme un Raspberry Pi, installez donc
ROS2 nativement :

1. Installez Ubuntu 22.04 sur le Pi.
2. Installez ROS2 Iron avec
   [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh)
   (ou les instructions officielles de ROS2 Iron pour Ubuntu).
3. Installez les modules complémentaires Kaia.ai avec
   [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh).

Pour ROS2 Jazzy, utilisez Ubuntu 24.04 avec
[`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh)
et [`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh).

!!! note
    Le robot du kit n'embarque pas de Raspberry Pi ; le Pi remplace seulement le PC.

## B.7 LiDAR

Vérifiez dans l'ordre : le LiDAR tourne, l'ESP32 capte ses données, les données arrivent dans ROS2.

### Le LiDAR ne tourne pas

Le LiDAR devrait se mettre à tourner dès que le robot se connecte au PC ROS2. Sinon :

- Vérifiez le câblage du LiDAR.
- Vérifiez que votre modèle figure dans la [liste des modèles de LiDAR pris en charge](https://github.com/kaiaai/kaiaai).
- Assurez-vous que le firmware et ROS2 sont tous deux configurés pour votre modèle (voir plus bas).
  Par défaut, tous deux utilisent le LDROBOT LD14P.

### Vérifiez que l'ESP32 capte les données du LiDAR

Avec le LiDAR en rotation, observez la télémétrie dans le Serial Monitor. **Le LiDAR RPM ne doit pas
être nul :**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

`LiDAR RPM 0.00` signifie que l'ESP32 ne reçoit aucune donnée du LiDAR. Vérifiez le câblage et la
configuration du modèle.

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    Des modèles qui se ressemblent ne sont pas forcément compatibles. Un constructeur équipé d'un
    LDROBOT LD14 (pas LD14P) voyait `LiDAR RPM 0.00` et aucun balayage dans RViz ; un LD14P a réglé
    le problème ([forum #62](https://github.com/makerspet/support/discussions/62)).

### Vérifiez que les données du LiDAR arrivent dans ROS2

Lancez RViz :

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

Vous devriez voir les points du LiDAR en direct. Sinon, lisez la sortie du terminal ROS2 :

- Vérifiez le modèle de LiDAR affiché (`LDS model ...`). Si ce n'est pas le vôtre, la partie ROS2
  est mal configurée (voir plus bas).
- Cherchez les erreurs CRC et les lignes « message(s) lost ». Un WiFi peu fiable les provoque (B.5),
  tout comme un mauvais modèle de LiDAR dans la configuration ROS2.

![Le modèle de LiDAR attendu est affiché ; « message(s) lost » signifie des paquets WiFi perdus. Tiré du forum #25.](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### Utiliser un autre LiDAR que le LD14P

Changez le modèle à **deux** endroits :

1. **Le firmware.** Dans la section `lidar:` de `config.yaml`, commentez toutes les lignes `model:`
   sauf la vôtre, puis téléversez de nouveau les données du sketch. Au démarrage, le Serial Monitor
   doit afficher `LIDAR model` suivi de votre modèle.
2. **ROS2.** Dans le conteneur, réglez `lidar_model` dans `/ros_ws/src/makerspet_mini/config/telem.yaml`
   (par exemple `3IROBOTIX-DELTA-2G`). Faites un commit du conteneur pour conserver la modification
   (B.6).

([forum #25](https://github.com/makerspet/support/discussions/25).) Guides de câblage (en anglais) :

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![Delta-2G câblé au port LiDAR de la BDC-30P. Tiré du forum #25.](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![Brochage du connecteur du LDS02RR. Tiré du forum #45.](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    La sortie TX du Delta-2G est en 5 V, pas en 3.3 V. Vous pouvez placer une résistance (100 Ω à
    10 kΩ) en série sur TX ([forum #25](https://github.com/makerspet/support/discussions/25)).

### Adaptateur DIY moins cher pour le LDS02RR

Si l'expédition de l'adaptateur LDS02RR officiel coûte trop cher, pilotez le moteur du LiDAR avec un
TB6612FNG câblé selon le [schéma LDS02RR-ADPT-V030](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf).
L'emplacement du connecteur est visible sur les photos du produit (ainsi que sur le brochage
ci-dessus, tiré du [forum #45](https://github.com/makerspet/support/discussions/45)) : inutile
d'ouvrir le boîtier. Les fichiers de fabrication de l'adaptateur (CAM/CPL) ne sont plus publiés.

### Quelles broches de l'ESP32 pour l'UART du LiDAR ? (ESP32-S3, WROVER)

- **ESP32-S3 :** port série matériel 1 sur GPIO17 (TX) et GPIO18 (RX).
- **ESP32-WROVER :** GPIO16 et GPIO17 sont réservées à la PSRAM. Déplacez le TX/RX du LiDAR sur
  GPIO32/33.

Si le LiDAR s'arrête avant d'atteindre sa vitesse (une erreur de RPM du moteur), augmentez
`scan_rpm_err_thresh` pour lui laisser le temps de monter en régime.

## B.8 Cartographie et navigation

### Préparez d'abord votre intérieur

- Masquez (avec du carton, par exemple) les objets que le LiDAR ne détecte pas : les objets noirs
  (non réfléchissants) et transparents, les objets situés sous le plan du laser, les objets très
  fins comme un grillage fin et clairsemé, les miroirs et les objets très réfléchissants, et les
  objets éclairés par une lumière riche en proche infrarouge (soleil, ampoules à incandescence).
- Le robot ne peut pas rouler sur un tapis épais ni franchir des seuils de plus d'environ 5 mm
  (1/5″).
- Gardez la scène immobile pendant la cartographie ; n'ouvrez ni ne fermez de portes.
- Désencombrez et laissez beaucoup d'espace entre les obstacles.
- Bloquez l'accès aux rampes. Un sol en pente incline le plan du laser du LiDAR et fausse la carte.

### Erreurs « Goal Failed »

Le robot ne trouve pas de chemin sûr, en général parce que les obstacles sont trop rapprochés. Il
refuse un chemin qui passe trop près d'un obstacle, même sans le toucher.

- Assurez-vous d'avoir une carte propre.
- Retirez des obstacles et laissez beaucoup de place entre ceux qui restent.

![Une carte propre.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Un PC lent peut aussi faire échouer la navigation. Des erreurs comme
`Transform data too old when converting from odom to map` signifient que le traitement de
l'odométrie a pris trop de temps. Fermez les programmes gourmands, ou utilisez un PC plus rapide.

La vitesse, le rayon d'inflation (la distance que le robot garde avec les obstacles) et d'autres
réglages se trouvent dans `/ros_ws/src/makerspet_mini/config/navigation.yaml` dans le conteneur
([sur GitHub](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml)). Pour
le réglage fin, cherchez « ROS2 Nav2 tuning » ; si vous trouvez de meilleures valeurs, partagez-les
sur le forum.

!!! note
    Si vous avez changé la taille du robot (votre propre construction), mettez-la à jour dans le
    `config.yaml` du firmware, dans l'URDF et éventuellement dans `navigation.yaml`
    ([forum #60](https://github.com/makerspet/support/discussions/60)).

### La carte est déformée ou de travers

Cartographiez lentement, aussi bien en ligne droite qu'en virage ; un mouvement rapide fait que le
SLAM déforme fortement la carte. Vérifiez d'abord les capteurs avec
`ros2 launch kaiaai_bringup monitor_robot.launch.py`, puis cartographiez en pilotant en
téléopération. Commencez par une pièce simple (un seul obstacle central).

Si la carte se déforme précisément quand le robot bouge, vérifiez aussi l'étalonnage des encodeurs
(voir ci-dessous).

### La carte se déforme, ou le robot sort de la carte (étalonnage des encodeurs)

La vitesse réelle des roues ne correspond probablement pas à la vitesse commandée, en général parce
que le PPR (impulsions par tour) de l'encodeur dans `config.yaml` est faux.

1. Lisez les valeurs en direct :

        ros2 param get /pet motor.encoder.ppr

    Également utiles : `motor.left.encoder.now`, `motor.right.encoder.now`, `motor.left.rpm.now`,
    `motor.right.rpm.now`, `base.wheel.diameter` et `base.wheel.track`.

2. Comptez les ticks de l'encodeur sur un tour complet de roue et divisez par 4. Le firmware
   multiplie le PPR configuré par 4 pour les fronts de quadrature : saisissez donc la valeur 1×.
3. Réglez le bon PPR et un Max RPM que le moteur peut réellement atteindre, puis téléversez de
   nouveau les données du sketch.


### Le balayage ou la carte glisse latéralement quand le robot roule tout droit

Si le balayage ou la carte glisse avec le robot quand il roule tout droit, mais que les virages
semblent corrects (et que l'odométrie est étalonnée), le LiDAR est monté tourné par rapport à son
repère URDF. Ajoutez le décalage en lacet (yaw) correspondant au `rpy` de l'articulation du laser ;
pour un LiDAR monté à 180 degrés, ajoutez 3.14 rad.

### Le robot avance trop lentement pendant la navigation

C'est le contrôleur de Nav2, et non la téléopération, qui fixe la vitesse de navigation. Dans
`navigation.yaml`, section `controller_server`, sous `FollowPath` :

- `max_vel_x` : vitesse maximale en marche avant en m/s (0.22 par défaut), le réglage principal.
  Augmentez-la progressivement, par exemple à 0.30, et réglez `max_speed_xy` sur la même valeur.
- `max_vel_theta` : vitesse de rotation maximale en rad/s (1.0 par défaut).
- `acc_lim_x` et `acc_lim_theta` : augmentez-les si vous le souhaitez pour atteindre plus vite la
  vitesse cible.

[`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml)
indique comme limites de la transmission `max_lin_vel: 0.4` m/s et `max_ang_vel: 7.72` rad/s (pour
le moteur de 200 RPM, réduites à 90 %) : gardez donc `max_vel_x` nettement en dessous de 0.4. Une
vitesse plus élevée laisse moins de temps au planificateur pour réagir : augmentez les valeurs par
petits pas et testez.

Relancez la navigation après la modification. Pour conserver la modification, faites un commit du
conteneur avec le tag de l'image que vous utilisez :

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### Le robot fait un bruit de cognement

Si vous avez imprimé les pièces en 3D, réglez **Seam Position** sur **Random** dans votre slicer
pour le rouleau, sinon la jointure peut le faire cogner. Faites de même pour les roues, sinon le
robot risque d'osciller légèrement (annexe D).

## B.9 Sortie de référence du Serial Monitor

### Démarrage normal : connecté au WiFi et au PC ROS2

Un robot qui fonctionne, après une réinitialisation (lignes de la ROM de démarrage omises) :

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

Cette sortie a été capturée sur alimentation USB, piles coupées, d'où environ 1 V et un LiDAR RPM
nul. Avec les piles en marche, attendez-vous à la tension de vos piles et à un LiDAR RPM non nul
(B.7).

L'endroit où elle s'arrête vous indique où chercher :

- S'arrête à `Setting up WiFi KAIA.AI; browse to http://192.168.4.1` : mode de configuration WiFi.
  Connectez-vous à `KAIA.AI` et configurez-le (B.5).
- Répète `Connecting to WiFi ...` : voir « L'ESP32 ne se connecte pas au WiFi » (B.5).
- Répète `Connecting to Micro-ROS agent ...` : voir « L'ESP32 se connecte au WiFi, mais pas au PC
  ROS2 » (B.5).

### Firmware téléversé, mais pas de données du sketch

L'ESP32-E du kit affiche :

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

Téléversez les données du sketch (chapitre 3).
