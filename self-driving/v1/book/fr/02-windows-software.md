# 2. Installez les logiciels sur un PC Windows

Vidéo (en anglais) : [Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

Ce chapitre comporte deux parties. D'abord, installez l'Arduino IDE avec la chaîne de compilation
ESP32 et le firmware du robot, et vérifiez que le firmware compile. Ensuite, installez la partie PC
qui commande le robot : ROS2 tourne sous Linux, vous ajoutez donc WSL2, Docker Desktop, un serveur X
(pour afficher les programmes Linux à interface graphique) et PowerShell, puis vous téléchargez
l'image du logiciel du robot.

Il vous faut un PC sous Windows 10 (ou plus récent) avec au moins 8 Go de RAM et une connexion
Internet, mais pas le robot. Attendez-vous à de gros téléchargements et à quelques redémarrages.

!!! note
    Sous Ubuntu Linux, passez plutôt au chapitre 8. Pour la simulation seule (chapitre 6), sautez la
    partie Arduino : installez WSL2, Docker Desktop, le serveur X et PowerShell, puis téléchargez
    l'image Docker.

!!! tip "Quel Arduino IDE ?"
    L'Arduino IDE 2.x comme le 1.8.19 fonctionnent. Je recommande le **1.8.19** : il a fait ses
    preuves et il est figé, il ne changera donc pas sous vos pieds, alors que le 2.x m'a causé
    quelques soucis. Ce chapitre traite d'abord du 2.x, puis du
    [1.8.19](#if-you-prefer-arduino-ide-1-8-19).

## Installez l'Arduino IDE 2

1. Sur arduino.cc, ouvrez **Software** et, sous **Arduino IDE 2.x**, téléchargez la première option
   **Windows** (Win 10 and newer, 64 bits). La vidéo utilise l'Arduino IDE 2.3.4.
   ![Options de téléchargement de l'Arduino IDE 2.](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. Lancez l'installateur, acceptez les options par défaut et lancez l'IDE. Si le pare-feu Windows
   le demande, cliquez sur **Allow** (Autoriser).

## Ajoutez la chaîne de compilation ESP32 d'Espressif

Le cerveau du robot est un ESP32 : l'IDE a donc besoin du compilateur et du SDK ESP32 d'Espressif.

1. Allez dans **File → Preferences**. Dans **Additional boards manager URLs**, collez cette URL et
   cliquez sur **OK** :

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences : collez l'URL d'Espressif et cliquez sur OK.](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. Allez dans **Tools → Board → Boards Manager**.
3. Recherchez `Espressif`. Pour **esp32 by Espressif Systems**, sélectionnez la version **2.0.17**,
   pas la plus récente, et cliquez sur **INSTALL**. Puis fermez l'IDE.
   ![Sélectionnez la version 2.0.17.](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "Depuis l'enregistrement de la vidéo"
    Restez sur le paquet de cartes ESP32 **2.0.17** :

    - Pas la **2.0.15** : son HardwareSerial est défaillant, le firmware compile mais le LiDAR ne
      renvoie aucune donnée. La 2.0.16 ou plus récente fonctionne ; la 2.0.17 est recommandée.
    - Pas la **3.x** : elle a supprimé `ledcAttachPin`/`ledcSetup`, que le firmware utilise.

## Téléchargez le projet du firmware du robot {: #download-the-robot-firmware-project }

1. Rendez-vous sur [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) et cliquez sur
   **Releases**.
   ![Le dépôt kaiaai/firmware ; Releases se trouve à droite.](yt:IOQBNl0O_tI@1:34)
2. Dans la dernière version, dépliez **Assets** et téléchargez **Source code (zip)**.
   ![Téléchargez Source code (zip).](yt:IOQBNl0O_tI@1:38)
3. Ouvrez le ZIP (`firmware-0.8.6.zip` au moment où j'écris) et entrez dans son dossier `firmware-*`.
   Il contient `.arduinoIDE`, `kaiaai-esp32`, `libraries`, `tools` et quelques fichiers.
   ![Dans le dossier firmware-*.](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. Copiez **tout** le contenu de ce dossier dans votre dossier de sketchs Arduino, en général
   `Documents\Arduino`. Cela installe le projet du firmware et les versions testées des
   bibliothèques dont il a besoin.
   ![Copiez tout dans votre dossier de sketchs.](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    Votre dossier de sketchs est indiqué sous **Sketchbook location** dans **File → Preferences**.
    Avec OneDrive, il peut se trouver dans OneDrive, comme dans la vidéo.

## Installez le plugin de l'Arduino IDE

Le plugin `arduino-spiffs-upload` servira plus tard à téléverser les fichiers de configuration du
robot sur l'ESP32.

1. Dans le ZIP, ouvrez `.arduinoIDE`, puis `plugins`.
2. Copiez tout son contenu dans le dossier des plugins de votre Arduino IDE, en le créant si
   nécessaire :

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    Remplacez `YourUserName` par votre nom d'utilisateur Windows.

    ![Copiez arduino-spiffs-upload-1.1.5.vsix dans votre dossier .arduinoIDE\plugins.](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## Compilez le firmware

1. Lancez l'Arduino IDE. S'il propose des mises à jour de bibliothèques ou de cartes, cliquez sur
   **LATER**. Les versions plus récentes peuvent empêcher la compilation.
   ![Cliquez sur LATER quand des mises à jour sont proposées.](yt:IOQBNl0O_tI@2:20)
2. Allez dans **File → Open** et ouvrez le sketch `kaiaai-esp32` depuis votre dossier de sketchs.
3. Cliquez sur le sélecteur de carte, choisissez **Select other board and port**, recherchez `doit`,
   sélectionnez **DOIT ESP32 DEVKIT V1** et cliquez sur **OK**. Aucun port n'est nécessaire pour
   compiler.
   ![Sélectionnez DOIT ESP32 DEVKIT V1.](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. Cliquez sur **Verify** (la coche). La compilation peut prendre quelques minutes et doit se
   terminer sans erreur, avec un résumé de la mémoire utilisée.
   ![Le firmware a compilé.](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "Depuis l'enregistrement de la vidéo"
    Le Library Manager de l'Arduino IDE 2.x peut remplacer sans prévenir les bibliothèques
    `MotorController` et `PID` fournies par des bibliothèques du même nom d'autres auteurs, ce qui
    provoque des erreurs comme `use of deleted function MotorController()` ou
    `ledcAttachPin was not declared`. Pour l'éviter, renommez les bibliothèques kaiaai dans
    `Documents\Arduino\libraries` (par exemple en `MotorController_kaia`).

!!! tip "Erreur de compilation : `#error This code runs on ESP32`"
    Aucune carte ESP32 n'est sélectionnée. Sélectionnez-la comme à l'étape 3. Si aucune carte ESP32
    n'est listée, ajoutez d'abord la chaîne de compilation d'Espressif.

## Si vous préférez l'Arduino IDE 1.8.19 {: #if-you-prefer-arduino-ide-1-8-19 }

Suivez cette section à la place de l'IDE 2 ; sinon, passez à
[Installez WSL2 sous Windows](#install-windows-wsl2).

1. Sur la page **Software** d'arduino.cc, sous **Legacy IDE (1.8.X)**, téléchargez
   **Arduino IDE 1.8.19** pour Windows (Win 7 and newer). Installez-le et lancez-le.
   ![L'Arduino IDE 1.8.19 dans la section Legacy IDE.](yt:IOQBNl0O_tI@2:56)
2. Dans **File → Preferences**, collez la même URL d'Espressif dans
   **Additional Boards Manager URLs**. Dans **Tools → Board → Boards Manager**, recherchez `esp32`,
   sélectionnez la version **2.0.17** de **esp32 by Espressif Systems** et cliquez sur **Install**.

<div class="pair" markdown="1">
![File → Preferences dans l'IDE 1.8.19.](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager : esp32 2.0.17.](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. Copiez le projet du firmware dans `Documents\Arduino` comme dans
   [Téléchargez le projet du firmware du robot](#download-the-robot-firmware-project). Avec
   l'IDE 1.8.19, le dossier `tools` copié ajoute **Tools → ESP32 Sketch Data Upload** ; sautez
   l'étape du plugin.
4. Allez dans **File → Open** et ouvrez `Documents\Arduino\kaiaai-esp32`.
5. Allez dans **Tools → Board → ESP32 Arduino** et sélectionnez **ESP32 Dev Module**.
   ![Sélectionnez ESP32 Dev Module.](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. Cliquez sur **Verify**. Cela peut prendre quelques minutes et doit se terminer sans erreur.
   ![Compilation dans l'Arduino IDE 1.8.19.](yt:IOQBNl0O_tI@4:16)

## Installez WSL2 sous Windows {: #install-windows-wsl2 }

ROS2, le logiciel qui commande le robot, tourne sous Linux. WSL2 (Windows Subsystem for Linux) fait
tourner Linux sur votre PC Windows.

1. Cliquez sur **Start** (Démarrer), tapez `cmd` et, sur **Command Prompt** (Invite de commandes),
   choisissez **Run as administrator** (Exécuter en tant qu'administrateur).
   ![Exécutez l'invite de commandes en tant qu'administrateur.](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. Exécutez cette commande et attendez qu'elle signale la réussite :

    ```
    wsl --install --no-distribution
    ```

    ![WSL2 installé ; redémarrez pour terminer.](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. Redémarrez votre PC.

!!! update "Depuis l'enregistrement de la vidéo"
    Si l'installation de WSL2 échoue, suivez les instructions d'installation et de dépannage de WSL
    de Microsoft sur learn.microsoft.com. En dernier recours, faites tourner Ubuntu dans une machine
    virtuelle (annexe A), même si, d'après mon expérience, ROS2 y devient lent.

## Installez Docker Desktop

Docker installe et fait tourner d'un seul coup un vaste ensemble de logiciels de robotique.

1. Rendez-vous sur docs.docker.com/desktop/install/windows-install/ et téléchargez
   **Docker Desktop for Windows - x86_64** (pour un PC Intel ou AMD classique).
   ![Téléchargez l'installateur x86_64.](yt:IOQBNl0O_tI@4:54)
2. Lancez `Docker Desktop Installer.exe`, laissez **Add shortcut to desktop** coché et cliquez sur
   **OK**.
3. À l'écran **Installation succeeded**, cliquez sur **Close and restart**.
   ![Cliquez sur Close and restart.](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    Docker Desktop est gratuit pour un usage personnel ; l'usage commercial dans les grandes
    entreprises nécessite un abonnement payant.

## Installez le serveur X

Le serveur X affiche l'interface graphique du logiciel Linux du robot, comme la vue de la carte, sur
votre bureau Windows. La vidéo utilise VcXsrv.

1. Rendez-vous sur [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/) et
   cliquez sur **Download**.
   ![Téléchargez VcXsrv depuis SourceForge.](yt:IOQBNl0O_tI@5:34)
2. Lancez l'installateur `vcxsrv` avec les composants et le dossier par défaut.

## Lancez Docker Desktop et le serveur X

1. Lancez **Docker Desktop** depuis son icône sur le bureau. Aucun compte n'est nécessaire : cliquez
   sur **Skip** à l'écran de connexion et au questionnaire. Une fois le Docker Engine démarré,
   fermez la fenêtre ; le moteur continue de tourner.

![Démarrage du Docker Engine.](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. Lancez **XLaunch** depuis votre bureau. Dans **Display settings**, réglez **Display number** sur
   `0` (zéro), gardez **Multiple windows** et cliquez sur **Next**. Acceptez les autres options par
   défaut et cliquez sur **Finish**.
   ![Réglez Display number sur 0.](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    Lancez le serveur X après chaque redémarrage du PC, avant d'ouvrir toute interface graphique du
    robot. Si RViz ou une autre interface ROS2 affiche `could not connect to display`, le serveur X
    ne tourne pas.

## Installez PowerShell

Vous taperez les commandes Docker du robot dans PowerShell.

1. Rendez-vous sur [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell) et
   cliquez sur **Releases**.
   ![Ouvrez les versions de PowerShell.](yt:IOQBNl0O_tI@6:22)
2. Dans les **Assets** de la dernière version, téléchargez `PowerShell-<version>-win-x64.exe` (dans
   la vidéo, `PowerShell-7.5.0-win-x64.exe`).
   ![Téléchargez le fichier win-x64.exe.](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. Lancez l'installateur.
4. Cliquez sur **Start**, tapez `powershell` et lancez **PowerShell 7 (x64)**. Épinglez-le à la
   barre des tâches.
   ![PowerShell 7 (x64), et non l'ancien Windows PowerShell.](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## Téléchargez l'image du logiciel du robot

1. Vérifiez que Docker Desktop tourne.
2. Dans PowerShell, tapez :

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![docker pull dans PowerShell.](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. L'image est volumineuse. Une fois le téléchargement terminé, PowerShell affiche
   `Status: Downloaded newer image for kaiaai/kaiaai:iron`.
   ![L'image est téléchargée.](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "`docker pull` échoue avec `error during connect`"
    Une erreur comme celle-ci :

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    signifie que le moteur Docker ne tourne pas. Lancez Docker Desktop, attendez que le moteur
    démarre et réessayez.

!!! update "Depuis l'enregistrement de la vidéo"
    Une image ROS2 Jazzy, `kaiaai/kaiaai:jazzy`, est également disponible. Ce livre utilise l'image
    Iron, `kaiaai/kaiaai:iron`.

Les logiciels sont installés. Ensuite, vous allez téléverser le firmware et mettre le robot en
service.
