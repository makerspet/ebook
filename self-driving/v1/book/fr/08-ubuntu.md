# 8. Utilisez plutôt un PC Ubuntu

Vidéo (en anglais) : [Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

Ce chapitre reprend les chapitres 2 et 3 sur un PC sous **Ubuntu 22.04**. Les différences : vous
donnez à votre utilisateur l'accès aux ports série, vous installez deux éléments Python dont l'outil
de téléversement de l'ESP32 a besoin, vous utilisez Docker Engine au lieu de Docker Desktop, et vous
partagez votre affichage X11 avec le conteneur au lieu de lancer un serveur X. Les étapes identiques
à celles de Windows restent courtes et renvoient au chapitre 3.

Comptez environ une heure, plus le temps de téléchargement de l'image Docker. Il vous faut le robot
assemblé, un câble USB pour l'ESP32 et un réseau WiFi 2.4 GHz.

![Installation des logiciels et mise en service sous Ubuntu 22.04.](yt:fHPyjVdTNg4@0:21)

## Installez l'Arduino IDE 1.8.19

1. Sur arduino.cc, cliquez sur **Software**, descendez jusqu'à **Legacy IDE (1.8.X)** et téléchargez
   **Arduino IDE 1.8.19** pour **Linux 64 bits**. (**Just download** permet de sauter le don.)

   ![Téléchargez le Legacy IDE 1.8.19 pour Linux 64 bits.](yt:fHPyjVdTNg4@0:38)

2. Ouvrez un terminal : cliquez sur la grille **Apps**, tapez `terminal`, faites un clic droit sur
   l'icône Terminal et choisissez **Add to Favorites**.
3. Décompressez l'archive (appuyez sur **Tab** pour compléter les noms de fichiers) :

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![Décompression de l'archive Arduino.](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. Lancez le script d'installation. Il demande votre mot de passe, car il installe pour tout le
   système :

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![Le script d'installation se termine par « done! ».](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. Dans **Apps**, ajoutez **Arduino IDE** aux favoris et lancez-le.

## Ajoutez la chaîne d'outils ESP32

Comme au chapitre 3.

1. Dans **File → Preferences**, collez ceci dans **Additional Boards Manager URLs** :

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![Ajout de l'URL des cartes Espressif.](yt:fHPyjVdTNg4@1:58)

2. Dans **Tools → Board → Boards Manager**, réglez **Type** sur **Contributed**, trouvez **esp32 by
   Espressif Systems**, sélectionnez **2.0.17** et cliquez sur **Install**.

   ![Installez esp32 version 2.0.17.](yt:fHPyjVdTNg4@2:12)

3. Sélectionnez **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Choisissez ESP32 Dev Module.](yt:fHPyjVdTNg4@2:25)

!!! update "Depuis l'enregistrement de la vidéo"
    Restez sur le paquet de cartes ESP32 **2.0.17**. Dans la 2.0.15, HardwareSerial est défectueux :
    le firmware compile, mais le LiDAR ne renvoie aucune donnée. La 3.x a supprimé
    `ledcAttachPin`/`ledcSetup`, dont le firmware a besoin.

## Donnez-vous accès aux ports série et installez pyserial

Sous Ubuntu, seuls les membres du groupe `dialout` peuvent ouvrir les ports série, et l'outil de
téléversement de l'ESP32 (`esptool.py`) a besoin de deux corrections côté Python.

1. Ajoutez votre utilisateur à `dialout` (dans la vidéo, `YOUR_USERNAME` est `ilia`) :

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. **Redémarrez votre PC** pour que l'appartenance au groupe prenne effet.

3. Installez pip et la bibliothèque série de Python :

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![pyserial installé.](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   Ignorez l'avertissement indiquant que `pyserial-miniterm` et `pyserial-ports` ne sont pas dans
   votre PATH ; l'Arduino IDE ne les utilise pas.

!!! tip "Le téléversement échoue avec « No module named 'serial' »"
    Sans pyserial, le téléversement se termine par `ModuleNotFoundError: No module named 'serial'`
    et `Error compiling for board ESP32 Dev Module.` Exécutez les deux commandes ci-dessus et
    téléversez de nouveau.

## Téléchargez le firmware et copiez-le dans le carnet de croquis

1. Sur [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware), cliquez sur **Releases**,
   dépliez **Assets** sous la dernière version et téléchargez **Source code (tar.gz)**.

   ![Téléchargez la dernière version du firmware.](yt:fHPyjVdTNg4@3:21)

2. Décompressez-la et copiez son contenu dans votre carnet de croquis, `~/Arduino`. La vidéo utilise
   la version 0.8.4 ; utilisez le numéro de version de votre fichier :

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   `ls` doit afficher `kaiaai-esp32` (le sketch), `libraries`, `LICENSE`, `README.md` et `tools`.
   `tools` contient le plugin **ESP32FS** pour **ESP32 Sketch Data Upload** : contrairement à
   Windows, vous n'installez donc pas de plugin SPIFFS séparé.

3. Les outils de téléversement de l'ESP32 appellent `python`, mais Ubuntu 22.04 n'a que `python3`.
   Créez un lien :

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![Firmware copié et lien python créé.](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    `ln: failed to create symbolic link '/usr/bin/python': File exists` signifie que le lien existe
    déjà (par exemple grâce à `python-is-python3`) ; sautez cette étape.

## Téléversez le firmware

1. Redémarrez l'Arduino IDE pour qu'il prenne en compte les nouvelles bibliothèques et ESP32FS.
2. Ouvrez `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino` (**File → Open**).
3. **Avant** de brancher le robot, notez les ports listés dans **Tools → Port**. Sur mon PC, il n'y
   a que `/dev/ttyS0`, un port série intégré.

   ![Avant le branchement, seul /dev/ttyS0 est listé.](yt:fHPyjVdTNg4@4:23)

4. Branchez l'ESP32, avec l'interrupteur marche/arrêt du robot sur **OFF**.
5. Dans **Tools → Port**, sélectionnez le nouveau port, en général `/dev/ttyUSB0`.

   ![Sélectionnez /dev/ttyUSB0.](yt:fHPyjVdTNg4@4:39)

    !!! tip
        Vous pouvez aussi lancer `ls /dev/ttyUSB*` avant et après le branchement ; la nouvelle entrée
        est votre robot.

6. Cliquez sur **Upload**. Quand la sortie affiche `Connecting....`, maintenez **BOOT** enfoncé
   pendant 3 à 5 secondes.

   ![Maintenez BOOT pendant 3 à 5 secondes pendant que l'IDE se connecte.](yt:fHPyjVdTNg4@4:50)

## Téléversez les données de configuration

Le dossier `data` du sketch contient des fichiers YAML qui décrivent les broches ESP32 de la carte
et les caractéristiques du robot (diamètre de la base et des roues, écartement des roues, type de
moteur, impulsions de l'encodeur, etc.).

1. Appuyez sur **Ctrl+K** (**Sketch → Show Sketch Folder**) et ouvrez le dossier `data`.
2. Gardez le fichier YAML correspondant à votre carte et à votre robot, et supprimez les autres
   fichiers `config*.yaml`. Pour le BLD-120MM-PACK (châssis Mini, carte BDC-30P), gardez
   `config_mini_bdc_30p.yaml`.

   ![Gardez config_mini_bdc_30p.yaml.](yt:fHPyjVdTNg4@5:12)

3. Renommez-le en `config.yaml`.

   ![Renommez-le en config.yaml.](yt:fHPyjVdTNg4@5:22)

4. Débranchez l'ESP32 et rebranchez-le.
5. Choisissez **Tools → ESP32 Sketch Data Upload** et maintenez **BOOT** enfoncé pendant 3 à
   5 secondes pendant la connexion.

   ![Tools → ESP32 Sketch Data Upload.](yt:fHPyjVdTNg4@5:41)

6. Une fois terminé, débranchez et rebranchez l'ESP32.

!!! update "Le téléversement SPIFFS échoue sous Ubuntu"
    Le plugin SPIFFS d'Ubuntu construit parfois l'image (`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`)
    puis affiche `SPIFFS Upload failed!` sans tenter le téléversement. Dans ce cas, téléversez les
    données une fois depuis un PC Windows (chapitre 3), puis continuez sous Ubuntu.

## Configurez le WiFi du robot

1. Ouvrez **Tools → Serial Monitor** à **115200** bauds. Vous devriez voir la version du firmware,
   `SPIFFS mounted successfully`, `/config.yaml found; loaded OK` et
   `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`.
2. Copiez l'adresse IP de votre PC (notez le `I` majuscule) :

    ```bash
    hostname -I
    ```

   ![Configuration WiFi prête (en haut) ; l'adresse IP du PC (en bas).](yt:fHPyjVdTNg4@6:21)

    !!! note
        Si plusieurs adresses s'affichent (l'une peut être celle de Docker), utilisez celle de votre
        réseau domestique, par exemple `192.168.1.x`.

3. Connectez votre PC au réseau WiFi **KAIA.AI**.
4. Allez sur `http://192.168.4.1`, saisissez votre **SSID 2.4GHz** et votre **WiFi Password** en
   2.4 GHz, collez l'IP de votre PC dans **Local PC IPv4** et cliquez sur **Connect**.

   ![La page Kaia.ai Robot Configurator.](yt:fHPyjVdTNg4@6:51)

5. Reconnectez votre PC à votre WiFi local.
6. Dans le Serial Monitor, le robot affiche `Connecting to WiFi ...` ; s'il reste bloqué, appuyez
   sur **EN** (réinitialisation). Une fois connecté, il charge `/network.yaml`, affiche le modèle de
   la carte et du LiDAR, et répète `Connecting to Micro-ROS agent 192.168.1.139 ...` avec l'IP de
   votre PC. C'est normal : ROS2 ne tourne pas encore.

   ![Le robot rejoint votre réseau WiFi.](yt:fHPyjVdTNg4@7:28)

## Installez Docker Engine

1. Ouvrez la page Docker [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/).
2. Sous **Install using the apt repository**, copiez l'étape 1 (*Set up Docker's apt repository*)
   et exécutez-la dans votre terminal. Copiez-la depuis la page de Docker, car elle est mise à jour.

   ![Copiez l'étape 1 depuis la page de Docker.](yt:fHPyjVdTNg4@7:51)

3. Exécutez l'étape 2 (*Install the Docker packages*). Au moment de la vidéo, c'était :

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![Installation des paquets Docker.](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. Testez ; vous devriez voir **Hello from Docker!** :

    ```bash
    sudo docker run hello-world
    ```

   ![Docker installé.](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    Ici, chaque commande `docker` commence par `sudo`. Pour vous en passer, voir les
    [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/) de Docker.

## Téléchargez l'image du logiciel du robot

1. Gardez [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) ouvert à la section
   **Launch ROS2/Kaia.ai (Docker only)** ; ses lignes `# Ubuntu` sont les commandes ci-dessous.
2. Téléchargez l'image (plusieurs gigaoctets) :

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![Téléchargement de kaiaai/kaiaai:iron.](yt:fHPyjVdTNg4@8:54)

## Installez Terminator

**Terminator** divise une fenêtre en trois ou quatre terminaux, ceux dont vous aurez besoin.

1. Installez-le :

    ```bash
    sudo apt install terminator
    ```

   ![Installation de Terminator.](yt:fHPyjVdTNg4@9:13)

2. Ajoutez **Terminator** aux favoris et lancez-le.
3. Appuyez sur **Ctrl+Shift+O** (ou clic droit, **Split Horizontally**) pour le diviser en deux
   panneaux.

   ![Ctrl+Shift+O divise la fenêtre.](yt:fHPyjVdTNg4@9:37)

## Lancez le logiciel du robot

1. Dans le panneau **du haut**, démarrez le conteneur (la version Ubuntu du `docker run` du
   chapitre 3) :

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   Par rapport à Windows :

   - `-v ~/maps:/root/maps` enregistre les cartes dans `~/maps` au lieu de `c:\maps`.
   - `-p 8888:8888/udp` est le port de l'agent micro-ROS du robot ; `-p 4430:4430/tcp` est le même
     port supplémentaire que sous Windows.
   - `-e DISPLAY`, `-e QT_X11_NO_MITSHM=1` et les volumes `/tmp/.X11-unix` et `${XAUTHORITY}`
     permettent à RViz de s'afficher sur votre bureau : pas besoin de serveur X.

2. Dans le panneau **du bas**, ouvrez un second terminal dans le conteneur :

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![Les deux panneaux à l'invite du conteneur, root@...:/ros_ws#.](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## Mettez le robot en service

À partir d'ici, tout fonctionne comme au chapitre 3.

1. Dans le panneau du haut, lancez la mise en service :

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![L'agent micro-ROS démarre sur le port 8888.](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. Débranchez le câble USB, remontez le LiDAR si vous l'aviez retiré et mettez le robot sur **ON**.

3. Le robot se connecte, le panneau du haut affiche la télémétrie et le LiDAR tourne.

   ![Le LiDAR tourne dès que le robot se connecte.](yt:fHPyjVdTNg4@10:41)

    !!! note
        Des lignes `1 message(s) lost` et `RESULT_CRC_ERROR` occasionnelles correspondent à des
        paquets WiFi perdus et sont sans gravité. Si elles défilent sans arrêt ou si RViz se fige,
        voir « Erreurs CRC fréquentes » en annexe B.

4. Dans le panneau du bas, lancez la téléopération au clavier :

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   **w** fait avancer, **x** fait reculer, **a** et **d** font tourner à gauche et à droite,
   **espace** arrête.

   ![La téléopération dans le panneau du bas.](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## Visualisez le robot

1. Faites un clic droit sur le panneau du haut, choisissez **Split Horizontally** et ouvrez un autre
   terminal dans le conteneur :

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. Lancez la visualisation :

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Trois panneaux : mise en service, visualisation et téléopération.](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. RViz affiche le balayage du LiDAR et une flèche rouge indiquant le cap. Pilotez depuis le panneau
   de téléopération et regardez le balayage bouger.

   ![RViz pendant le pilotage avec d, a et espace.](yt:fHPyjVdTNg4@11:44)

## Arrêtez tout

1. Fermez RViz.
2. Appuyez sur **Ctrl+C** dans chaque panneau.
3. Tapez `exit` dans le panneau du haut. `--rm` supprime le conteneur et ferme les autres terminaux.
   Fermez Terminator.

   ![Ctrl+C dans chaque panneau, puis exit dans le panneau du haut.](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

La prochaine fois, il suffit de démarrer le conteneur, de lancer `physical.launch.py` et d'allumer le
robot. Dans les chapitres suivants, utilisez le `sudo docker run` de ce chapitre partout où ils
montrent celui de Windows.

!!! tip "Cartographie sous Ubuntu"
    Les cartes enregistrées dans `/root/maps` dans le conteneur arrivent dans `~/maps` sur votre PC.
    Pour la simulation, retirez `-p 4430:4430/tcp` :

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## Autres options

**ROS2 sans Docker.** Sous Ubuntu 22.04, installez ROS2 Iron et les paquets Kaia.ai avec deux
scripts de [github.com/kaiaai/install](https://github.com/kaiaai/install). Exécutez-les avec votre
utilisateur habituel ; ils demandent votre mot de passe quand ils ont besoin de `sudo` :

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

Partout où ce chapitre exécute `sudo docker exec -it makerspet bash`, ouvrez plutôt un terminal
ordinaire.

**ROS2 Jazzy.** L'image Jazzy, `kaiaai/kaiaai:jazzy`, se lance sous Linux avec `start_jazzy.sh` :

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

Sans Docker, sous Ubuntu 24.04 :

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "Image Jazzy : ajoutez --ipc=host dès que vous utilisez --net=host"
    L'image Jazzy fait passer les messages ROS2 par la mémoire partagée, et `start_jazzy.sh` utilise
    `--net=host`. Dans votre propre `docker run` avec `--net=host`, ajoutez `--ipc=host`. Sans lui,
    les nœuds ROS2 hors du conteneur (sur votre PC ou dans un autre conteneur `--net=host`) voient
    ses topics mais ne reçoivent aucun message. Les nœuds à l'intérieur du conteneur, ainsi que le
    robot, fonctionnent dans les deux cas.

**Raspberry Pi et autres cartes ARM64.** L'image Docker est uniquement x86-64. Installez Ubuntu
22.04 sur le Pi et lancez les deux scripts Iron ci-dessus (ou suivez les instructions officielles
d'installation de ROS2 Iron par paquets .deb sous Ubuntu). Pour Jazzy, utilisez Ubuntu 24.04 et les
deux scripts Jazzy.

**Ubuntu dans une machine virtuelle sous Windows.** Si WSL2 ne fonctionne pas, vous pouvez suivre
ce chapitre dans une VM Ubuntu 22.04. Je ne le recommande pas : d'après mon expérience, la VM rend
ROS2 lent. Vous pouvez aussi téléverser le firmware depuis Windows (chapitre 3) et ne faire tourner
que ROS2 dans la VM.
