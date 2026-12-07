# 3. Téléversez le firmware et mettez le robot en service

Vidéo (en anglais) : [Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

Vous téléversez le firmware et sa configuration (les « données du sketch ») sur l'ESP32, connectez
le robot à votre WiFi et démarrez le logiciel ROS2 sur votre PC. À la fin, vous pilotez les roues
depuis votre clavier et voyez les données LiDAR en direct.

Il vous faut le robot assemblé (chapitre 1) et les logiciels du PC installés au chapitre 2. Comptez
environ 30 minutes.

## Téléversez le firmware

Ces étapes utilisent l'Arduino IDE 2.x. Avec l'IDE 1.8.19, voir
[Si vous utilisez l'Arduino IDE 1.8.19](#ide1-upload) plus bas ; seuls les menus diffèrent.

1. Ouvrez le sketch `kaiaai-esp32`. Si l'IDE propose des mises à jour de bibliothèques ou de cartes, cliquez sur **LATER**.

   ![Fermez les fenêtres de mise à jour. Ne mettez rien à jour.](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. Reliez l'ESP32 à votre PC en USB, l'interrupteur marche/arrêt de la carte sur **arrêt**.

   ![Branchez le câble USB sur l'ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Dans le sélecteur de carte, choisissez **DOIT ESP32 DEVKIT V1** et votre port COM (`COM3` dans la vidéo).

   ![Sélectionnez la carte et le port COM.](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. Cliquez sur **Upload** (la flèche vers la droite). La première compilation prend un moment.
5. Quand la sortie affiche `Connecting....`, maintenez **BOOT** enfoncé 3 à 5 secondes pour passer
   l'ESP32 en mode téléchargement.

   <div class="pair" markdown="1">
   ![Le téléversement commence à se connecter…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![… appuyez maintenant sur BOOT pendant 3 à 5 secondes.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "Depuis l'enregistrement de la vidéo"
    Certaines cartes ESP32 n'ont pas besoin qu'on appuie sur BOOT ; si le téléversement réussit sans,
    tant mieux. S'il échoue avec `Failed to connect to ESP32: No serial data received`, réessayez et
    appuyez sur BOOT dès que `Connecting...` apparaît.

6. Vérifiez que le téléversement a réussi : la sortie se termine par `Hash of data verified.` et
   `Hard resetting via RTS pin...`.

   ![Téléversement du firmware réussi.](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. Ouvrez **Tools → Serial Monitor** à **115200 bauds** et appuyez sur le bouton **EN**
   (réinitialisation) de l'ESP32.

   ![Appuyez sur le bouton de réinitialisation (EN) de l'ESP32.](frames/press_esp32_reset.jpg)

8. L'ESP32 démarre et réclame les données du sketch, comme prévu :

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![L'ESP32 réclame les données du sketch.](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## Téléversez les données du sketch

Les données du sketch sont le fichier de configuration du robot, `config.yaml`, plus la page web de
configuration du WiFi. Elles se trouvent dans une zone de flash séparée (SPIFFS) et se téléversent
donc séparément.

1. **Fermez le Serial Monitor** ; il occupe le port COM et le téléversement échouerait.
2. Ouvrez **Sketch → Show Sketch Folder** et entrez dans le dossier `data`. Il contient
   `config.yaml`, que le firmware charge à la mise sous tension, des fichiers de configuration pour
   d'autres matériels, `favicon.png` et `index.html`.

   ![Le dossier data.](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. Supprimez tous les fichiers `.yaml` **sauf** `config_mini_bdc_30p.yaml`, la configuration du
   BLD-120MM-PACK avec la carte BDC-30P. Gardez `favicon.png` et `index.html`.
4. Renommez `config_mini_bdc_30p.yaml` en `config.yaml`. Il définit les broches de l'ESP32, les
   moteurs et le modèle de LiDAR.

   <div class="pair" markdown="1">
   ![Ne gardez que la configuration BDC-30P…](yt:tKfVU1n5TjA@1:44)
   ![… et renommez-la en config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. Cliquez dans la fenêtre de code, appuyez sur **Ctrl+Shift+P**, tapez `Upload` et cliquez sur
   **Upload SPIFFS to Pico/ESP8266/ESP32**. À `Connecting....`, maintenez **BOOT** enfoncé 3 à
   5 secondes.

   ![Choisissez Upload SPIFFS to Pico/ESP8266/ESP32.](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   Vérifiez que le téléversement a réussi : l'IDE affiche **SPIFFS upload completed!**

   ![Téléversement des données du sketch terminé.](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. S'il échoue immédiatement avec `ERROR: No port specified, check IDE menus.`, redémarrez l'IDE
   et réessayez. Cela arrive souvent.

   ![Une erreur fréquente lors du téléversement SPIFFS.](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "Si le téléversement des données du sketch échoue toujours"
    - `Could not open COM3, the port doesn't exist` : fermez le Serial Monitor, vérifiez le câble
      USB, réessayez.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!` : un nom de fichier dans `data`
      dépasse 30 caractères.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?` : la mauvaise carte est
      sélectionnée dans l'IDE.

    Pour en savoir plus, voir l'annexe B.

7. Fermez l'onglet de sortie SPIFFS Upload, rouvrez le Serial Monitor et appuyez sur **EN**.
   L'ESP32 charge `config.yaml` et passe en mode de configuration du WiFi :

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![Configuration chargée ; prêt pour la configuration du WiFi.](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## Si vous utilisez l'Arduino IDE 1.8.19 {: #ide1-upload }

Sautez cette section si vous utilisez l'IDE 2.x. Avec l'IDE 1.8.19, suivez ces étapes à la place
des deux sections précédentes.

### Téléversez le firmware

1. Ouvrez le sketch `kaiaai-esp32`. Si l'IDE propose des mises à jour de bibliothèques ou de cartes, refusez-les.
2. Reliez l'ESP32 à votre PC en USB, l'interrupteur marche/arrêt de la carte sur **arrêt**.

   ![Branchez le câble USB sur l'ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Sélectionnez **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Choisissez ESP32 Dev Module.](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. Sélectionnez votre port COM dans **Tools → Port**.
5. Cliquez sur **Upload** (la flèche vers la droite). La première compilation prend un moment.
6. Quand la sortie affiche `Connecting....`, maintenez **BOOT** enfoncé 3 à 5 secondes.

   ![Appuyez maintenant sur BOOT pendant 3 à 5 secondes.](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "Depuis l'enregistrement de la vidéo"
    Certaines cartes ESP32 n'ont pas besoin qu'on appuie sur BOOT ; si le téléversement réussit sans,
    tant mieux. S'il échoue avec `Failed to connect to ESP32: No serial data received`, réessayez et
    appuyez sur BOOT dès que `Connecting...` apparaît.

7. Attendez la fin du téléversement et vérifiez qu'il a réussi : la sortie se termine par
   `Hash of data verified.` et `Hard resetting via RTS pin...`.

   ![Téléversement du firmware dans l'IDE 1.8.19.](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. Ouvrez **Tools → Serial Monitor** et réglez la vitesse sur **115200** bauds.
9. Appuyez sur le bouton **EN** (réinitialisation) de l'ESP32.

   ![Appuyez sur le bouton de réinitialisation (EN) de l'ESP32.](frames/press_esp32_reset.jpg)

10. Vérifiez que l'ESP32 démarre avec le nouveau firmware et réclame les données du sketch :

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![L'ESP32 démarre avec le nouveau firmware.](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### Téléversez les données du sketch

1. **Fermez le Serial Monitor.** Tant qu'il est ouvert, il occupe le port COM et le téléversement
   des données du sketch échoue.
2. Ouvrez **Sketch → Show Sketch Folder** et entrez dans le dossier `data`.
3. Supprimez tous les fichiers `.yaml` **sauf** `config_mini_bdc_30p.yaml`. Gardez `favicon.png` et
   `index.html`.
4. Renommez `config_mini_bdc_30p.yaml` en `config.yaml`.

   ![Renommez-le en config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. Lancez **Tools → ESP32 Sketch Data Upload**.

   ![Tools → ESP32 Sketch Data Upload.](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. Quand la sortie affiche `Connecting....`, maintenez **BOOT** enfoncé 3 à 5 secondes.

   <div class="pair" markdown="1">
   ![La sortie affiche Connecting…](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![… appuyez maintenant sur BOOT pendant 3 à 5 secondes.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. Vérifiez que le téléversement a réussi : la barre d'état affiche **SPIFFS Image Uploaded** et la
   sortie se termine par `Hash of data verified.` et `Hard resetting via RTS pin...`.

   ![Téléversement des données du sketch réussi.](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "Si le téléversement des données du sketch échoue"
    - `Could not open COM3, the port doesn't exist` : fermez le Serial Monitor, vérifiez le câble
      USB, réessayez.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!` : un nom de fichier dans `data`
      dépasse 30 caractères.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?` : la mauvaise carte est
      sélectionnée dans l'IDE.

    Pour en savoir plus, voir l'annexe B.

8. Rouvrez **Tools → Serial Monitor**.
9. Appuyez sur le bouton **EN** (réinitialisation) de l'ESP32.
10. Vérifiez que l'ESP32 charge `config.yaml` et passe en mode de configuration du WiFi :

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![L'ESP32 démarre et charge config.yaml.](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## Configurez le WiFi du robot

En mode de configuration (mode AP), l'ESP32 crée son propre point d'accès, `KAIA.AI`. Connectez-vous
à celui-ci et, dans une page web, indiquez au robot le nom et le mot de passe de votre WiFi ainsi
que l'adresse IP de votre PC, où tourne le logiciel ROS2.

1. En mode AP, la LED d'activité bleue de l'ESP32 est **allumée fixe**.

   ![LED d'activité allumée fixe : mode AP.](yt:tKfVU1n5TjA@4:04)

   | LED d'activité | Ce que fait le robot |
   |---|---|
   | Allumée fixe | Mode AP, en attente de la configuration du WiFi |
   | Clignotement lent, une fois par seconde | Connexion à votre WiFi |
   | Clignotement très lent, une fois toutes les 20 secondes | Connecté au WiFi, connexion au PC ROS2 |
   | Clignotement rapide | Connecté au PC ROS2 |

2. Sur votre PC, dans PowerShell ou `cmd.exe`, exécutez :

    ```
    ipconfig
    ```

3. Notez l'**IPv4 Address** sous **Wireless LAN adapter Wi-Fi** (`192.168.1.113` dans la vidéo),
   et non celle d'un adaptateur VMware ou autre adaptateur virtuel.

   ![Notez l'IPv4 Address de l'adaptateur Wi-Fi.](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. Connectez votre PC au réseau ouvert **KAIA.AI**.

   ![Connectez-vous à KAIA.AI.](yt:tKfVU1n5TjA@4:34)

5. Ouvrez `http://192.168.4.1` dans le navigateur pour afficher le **Kaia.ai Robot Configurator**.

   ![Le Kaia.ai Robot Configurator.](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. Saisissez le nom de votre WiFi dans **SSID 2.4GHz** et son mot de passe dans **WiFi Password**.
7. Saisissez l'adresse IPv4 de votre PC, notée à l'étape 3, dans **Local PC IPv4** et cliquez sur
   **Connect**.

   ![Renseignez le WiFi et l'IP du PC, puis cliquez sur Connect.](yt:tKfVU1n5TjA@5:06)

!!! warning "WiFi 2.4 GHz uniquement"
    L'ESP32 ne peut pas utiliser le 5 GHz. Si votre box ou votre routeur a des noms de réseau
    séparés, saisissez celui du 2.4 GHz (`NETGEAR48` et non `NETGEAR48_5G` dans la vidéo).

8. La page affiche **Connecting to WiFi...** avec les réglages enregistrés (`dest_port 8888` est le
   port que le robot utilise pour joindre votre PC). Le robot les enregistre dans `/network.yaml`,
   redémarre et rejoint votre WiFi :

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![Le robot a redémarré et rejoint votre WiFi.](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. Vérifiez que votre PC s'est reconnecté à votre WiFi avant de continuer.

!!! note "Si l'adresse IP de votre PC change"
    Par exemple après un redémarrage du routeur, le robot rejoint le WiFi mais ne trouve pas le PC.
    Réinitialisez les réglages WiFi du robot (fin de ce chapitre) et saisissez la nouvelle adresse.

## Lancez le logiciel du robot sur votre PC

1. Vérifiez que Docker Desktop tourne.

   ![Docker Desktop doit tourner.](yt:tKfVU1n5TjA@5:30)

2. Vérifiez que votre serveur X tourne ; il affiche les fenêtres du logiciel du robot (RViz) sur
   votre bureau. Dans la vidéo, il s'agit de VcXsrv, lancé avec XLaunch : réglez **Display number**
   sur `0`, puis cliquez sur **Next** jusqu'à **Finish**.

   ![Dans XLaunch, réglez Display number sur 0.](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. Ouvrez Windows PowerShell et démarrez le conteneur du logiciel du robot :

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![Démarrez le conteneur kaiaai/kaiaai:iron.](yt:tKfVU1n5TjA@5:54)

   L'invite devient quelque chose comme `root@6028bbee19de:/ros_ws#` : un terminal Linux dans le
   conteneur. Le robot communique avec le PC sur le port 8888/udp, d'où `dest_port 8888`.

!!! tip "Si docker run échoue"
    - `error during connect: ... dockerDesktopLinuxEngine ...` : lancez Docker Desktop.
    - `Conflict. The container name "/makerspet" is already in use` : le conteneur de votre
      dernière session tourne encore. Exécutez `docker container stop makerspet` et réessayez. La
      prochaine fois, quittez chaque terminal avec `exit` au lieu de fermer la fenêtre.
    - `Ports are not available: exposing port TCP 0.0.0.0:4430` : redémarrez votre PC.

## Mettez le robot en service et testez les moteurs

1. Ouvrez le Serial Monitor de l'Arduino IDE pour suivre les messages du robot.
2. Posez le robot sur un support, par exemple une petite boîte, pour que les roues tournent
   librement.

   ![Roues en l'air.](yt:tKfVU1n5TjA@6:10)

3. Mettez l'interrupteur sur **marche** et appuyez sur **EN**. Le robot rejoint votre WiFi et tente
   de joindre votre PC (`Connecting to Micro-ROS agent 192.168.1.113 ...`). Si la connexion WiFi
   échoue, appuyez de nouveau sur **EN**.
4. Dans le terminal du conteneur, exécutez :

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Lancez le robot physique.](yt:tKfVU1n5TjA@6:26)

5. Le robot se connecte et le Serial Monitor affiche régulièrement son état :

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![Le robot indique son état dans le Serial Monitor.](frames/telem_robot_status.jpg)

6. La LED d'activité clignote maintenant rapidement.

!!! tip "Lisez la ligne d'état"
    `Telem` indique la vitesse du LiDAR, celle des roues, la tension des piles et la force du signal
    WiFi (RSSI). **LiDAR RPM ne doit pas être à zéro.** S'il reste à `0.00`, vérifiez les fils du
    LiDAR et que `config.yaml` correspond à votre LiDAR (LD14P par défaut).

!!! update "Depuis l'enregistrement de la vidéo : antivirus"
    Un antivirus peut bloquer la connexion du robot à votre PC. Mon Avast a commencé à bloquer ces
    ports en décembre 2025. Si le robot rejoint le WiFi mais ne se connecte jamais au PC, essayez de
    désactiver votre antivirus.

!!! tip "Connecté au WiFi, mais pas au PC ?"
    Si `Connecting to Micro-ROS agent ...` se répète sans `success` :

    - Vérifiez que `physical.launch.py` tourne dans le conteneur.
    - Vérifiez que le robot et le PC sont sur le même réseau et que celui-ci n'empêche pas les
      appareils de communiquer entre eux (« isolation des clients »), comme c'est souvent le cas
      dans les cafés, les restaurants et les universités.
    - Vérifiez que l'adresse IP de votre PC n'a pas changé.
    - Vérifiez que votre PC accepte les connexions locales entrantes et que votre antivirus ne les
      bloque pas (voir l'encadré ci-dessus).

    Pour en savoir plus, voir l'annexe B.

7. Dans Windows Terminal, appuyez sur **Alt+Shift+-** pour diviser la fenêtre horizontalement et
   ouvrir un second panneau PowerShell.
8. Cliquez dedans et ouvrez un autre terminal dans le conteneur en cours d'exécution :

    ```
    docker exec -it makerspet bash
    ```

9. Lancez l'application de téléopération :

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![Un second terminal dans le conteneur exécute teleop_keyboard.](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "Pour aller plus loin : l'historique des commandes"
    Dans un terminal du conteneur, appuyez sur les flèches **haut** et **bas** pour parcourir les
    commandes courantes du robot. Elles ont été préchargées dans l'historique de bash lors de la
    construction de l'image Docker.

10. Le panneau de téléopération sélectionné, pilotez les roues :
    - Appuyez plusieurs fois sur **w** pour accélérer en marche avant jusqu'au maximum. Regardez
      le RPM des roues augmenter dans le Serial Monitor.
    - Appuyez plusieurs fois sur **x** pour ralentir puis passer en marche arrière.
    - Appuyez sur **espace** pour arrêter, puis sur **d** pour tourner sur place vers la droite.
    - Appuyez sur **espace** pour arrêter, puis sur **a** pour tourner sur place vers la gauche.
    - Appuyez sur **espace** pour arrêter.

    ![Les roues à vitesse maximale.](yt:tKfVU1n5TjA@7:12)

Si les deux roues tournent dans le bon sens, les moteurs fonctionnent. Si une roue ne tourne pas,
tourne dans le mauvais sens ou ne tourne qu'à pleine vitesse, voir l'annexe B.

## Vérifiez le LiDAR

1. Coupez l'alimentation et débranchez le câble USB.
2. Refixez le LiDAR sur les entretoises du LiDAR avec des **vis M3 à tête bombée six pans creux**.

   ![Refixez le LiDAR.](yt:tKfVU1n5TjA@7:48)

3. Cliquez dans un panneau PowerShell et appuyez sur **Alt+Shift+-** pour le diviser. Si un panneau
   s'ouvre au mauvais endroit, tapez `exit` dedans et réessayez.
4. Ouvrez un autre terminal dans le conteneur et lancez la visualisation du LiDAR :

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Un troisième terminal ouvre RViz.](yt:tKfVU1n5TjA@8:14)

   Une fenêtre RViz vide s'ouvre.

5. Allumez le robot. Les points blancs dans RViz sont ce que voit le LiDAR ; la flèche rouge indique
   la direction dans laquelle le robot est tourné.

   ![Balayage LiDAR en direct dans RViz.](yt:tKfVU1n5TjA@8:41)

!!! warning "RViz ne s'ouvre pas ?"
    `could not connect to display host.docker.internal:0.0` signifie que votre serveur X ne tourne
    pas. Démarrez-le (display number 0) et relancez la commande.

!!! note
    Des lignes `message(s) lost` et `RESULT_CRC_ERROR` occasionnelles sont normales en WiFi. Pour
    qu'elles restent rares, assurez au robot un bon signal WiFi et évitez de charger le réseau
    pendant qu'il tourne : par exemple, ne regardez pas de vidéo en streaming sur un autre PC ou un
    téléphone connecté au même WiFi.

## Arrêt

1. Éteignez le robot.
2. Appuyez sur **Ctrl+C** dans chaque terminal.
3. Tapez `exit` dans chaque terminal. Quitter le terminal du `docker run` arrête le conteneur, et
   `--rm` le supprime pour que le nom soit libre la prochaine fois.

Ensuite, vous allez cartographier votre intérieur et faire rouler le robot en autonomie en évitant
les obstacles.

## Réinitialisez les réglages WiFi du robot

Pour changer de réseau WiFi ou d'adresse IP du PC :

1. Alimentez l'ESP32 (par USB ou par les piles).
2. Appuyez sur **EN**, puis, dans la seconde qui suit, maintenez **BOOT** enfoncé. La LED clignote
   très vite.
3. Maintenez jusqu'à ce que la LED reste allumée fixe.
4. Relâchez **BOOT**. L'ESP32 redémarre en mode AP ; configurez de nouveau le WiFi comme ci-dessus.

<div class="pair" markdown="1">
![Appuyez sur EN, puis maintenez BOOT.](yt:tKfVU1n5TjA@9:16)
![Relâchez BOOT : mode de configuration du WiFi.](yt:tKfVU1n5TjA@9:24)
</div>

Documentation complète et dépannage :
[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/) et annexe B.
