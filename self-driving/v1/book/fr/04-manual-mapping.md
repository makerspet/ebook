# 4. Cartographiez votre intérieur en pilotant le robot

Vidéo (en anglais) : [Map your room Step by Step using Arduino/ROS2 self-driving robot](https://youtu.be/7uo4BGxWHCA)
{: .video-link }

Dans ce chapitre, vous pilotez le robot dans votre logement depuis le clavier du PC pendant que ROS2
construit une carte à partir de ses scans LiDAR, puis vous enregistrez la carte sur votre PC. Au
chapitre suivant, le robot se sert de cette carte pour rouler tout seul.

Il vous faut le robot assemblé, flashé et connecté (chapitres 1 à 3), ainsi que Docker Desktop,
VcXsrv et PowerShell sur votre PC Windows. Cartographier une ou deux pièces prend environ 15 à
30 minutes.

![Le robot cartographie les pièces avec son LiDAR, puis roule tout seul grâce à cette carte.](yt:7uo4BGxWHCA@0:05)

## Préparez votre intérieur

Un LiDAR ne voit qu'une fine tranche horizontale, à la hauteur de son laser : certaines choses lui
sont donc invisibles.

!!! update "Depuis l'enregistrement de la vidéo"
    - Masquez, par exemple avec du carton, les objets que le LiDAR ne peut pas détecter : noirs
      (non réfléchissants), transparents, trop bas pour atteindre le plan du laser, très fins ou
      clairsemés (grillage fin), fortement éclairés en proche infrarouge (soleil, ampoules à
      incandescence), ainsi que les miroirs et les objets très réfléchissants.
    - Le robot ne peut pas rouler sur une moquette épaisse ni franchir un seuil de plus de 5 mm
      environ (1/5″).
    - Gardez la scène immobile pendant la cartographie : par exemple, n'ouvrez ni ne fermez de
      portes.
    - Désencombrez et laissez beaucoup d'espace entre les obstacles.
    - Masquez les rampes inclinées. Une rampe incline le plan du laser et gâche la carte.

## Lancez le logiciel du robot

1. Vérifiez que Docker Desktop est lancé.

2. Démarrez le serveur X, dont RViz a besoin pour ouvrir sa fenêtre : lancez XLaunch, gardez
   **Multiple windows**, réglez **Display number** sur `0`, cliquez sur **Next** jusqu'au bout puis
   sur **Finish**. Son icône apparaît dans la zone de notification.

    ![Dans XLaunch, réglez Display number sur zéro.](yt:7uo4BGxWHCA@0:50#crop=0.05,0,0.9,0.62)

3. Lancez Windows PowerShell.
4. Cliquez dans la fenêtre PowerShell et appuyez sur **Alt+Shift+-** pour la diviser
   horizontalement. Recommencez jusqu'à obtenir trois panneaux : haut, milieu et bas.

5. Dans la fenêtre du **haut**, lancez le logiciel du robot :

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Par rapport au chapitre 3, cette commande ajoute `-v c:\maps:/root/maps`, qui partage `C:\maps`
    sous Windows avec `/root/maps` (`~/maps`) dans le conteneur. Sans cela, `--rm` supprimerait
    votre carte à la fermeture du conteneur.

    ![Démarrez l'image Docker avec le dossier des cartes partagé.](yt:7uo4BGxWHCA@1:23)

6. Dans les fenêtres du **milieu** et du **bas**, ouvrez des terminaux dans le même conteneur :

    ```
    docker exec -it makerspet bash
    ```

    Chacune affiche une invite `root@...:/ros_ws#`.

    ![Ouvrez deux autres terminaux avec docker exec.](yt:7uo4BGxWHCA@1:30)

7. Cliquez sur `https://github.com/kaiaai/kaiaai` dans le message de démarrage et faites défiler
   jusqu'à **Command cheat sheets** › **Operate a physical robot** pour copier-coller les
   commandes.

    ![L'aide-mémoire pour un robot physique.](yt:7uo4BGxWHCA@1:44#crop=0,0,0.42,1)

## Mettez le robot en service

1. Dans la fenêtre du **haut**, démarrez ROS2 et l'agent micro-ROS auquel le robot se connecte :

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

    ![Lancez ROS2 et micro-ROS dans la fenêtre du haut.](yt:7uo4BGxWHCA@1:52)

2. Allumez le robot et posez-le au sol.

    <div class="pair" markdown="1">
    ![Basculez l'interrupteur marche/arrêt.](yt:7uo4BGxWHCA@1:58)
    ![Posez le robot au sol.](yt:7uo4BGxWHCA@2:02)
    </div>

3. Une fois le robot connecté, la fenêtre du haut affiche ses messages, dont le modèle du LiDAR.

    ![Le robot est connecté.](yt:7uo4BGxWHCA@2:07#crop=0.59,0,0.41,0.28)

!!! note
    Des lignes `message(s) lost` et `RESULT_CRC_ERROR` occasionnelles sont normales en WiFi. Pour
    qu'elles restent rares, donnez au robot un signal WiFi fort et évitez de charger le réseau
    pendant que le robot tourne : par exemple, ne regardez pas de vidéo en streaming sur un autre
    PC ou un téléphone connecté au même WiFi.

## Lancez la téléopération et la cartographie

1. Dans la fenêtre du **bas**, lancez la téléopération au clavier :

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

    ![Lancez la téléopération dans la fenêtre du bas.](yt:7uo4BGxWHCA@2:15)

2. Dans la fenêtre du **milieu**, lancez Nav2 avec le SLAM (localisation et cartographie
   simultanées) et RViz :

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

    ![Lancez la cartographie dans la fenêtre du milieu.](yt:7uo4BGxWHCA@2:27)

3. RViz s'ouvre au bout de quelques secondes et montre la carte qui commence à se former.

    ![La carte commence à se former autour du robot.](yt:7uo4BGxWHCA@2:38)

!!! note
    La référence des commandes indique aussi `ros2 launch kaiaai_bringup cartographer.launch.py`
    sous « Create a map while driving manually ». La vidéo utilise `navigation.launch.py slam:=True`.

## Pilotez le robot et cartographiez votre intérieur

1. Cliquez dans la fenêtre du **bas** pour qu'elle reçoive vos frappes au clavier.
2. Pilotez le robot :

    | Touche | Action |
    |---|---|
    | `w` / `x` | augmente / diminue la vitesse linéaire (en avant) |
    | `a` / `d` | augmente / diminue la vitesse angulaire (en rotation) |
    | `s` | va tout droit |
    | `CAPS` | grand pas |
    | `Space` | arrêt forcé |
    | `CTRL-C` | quitter |

    Les touches changent la vitesse par paliers ; le robot continue d'avancer jusqu'à ce que vous
    la changiez ou appuyiez sur `Space`.

    ![Les touches de téléopération.](yt:7uo4BGxWHCA@2:30#crop=0.59,0.52,0.41,0.38)

3. Roulez le plus lentement possible. La vidéo utilise 0.05 m/s et 0.2 rad/s, soit une ou deux
   pressions de touche depuis l'arrêt.

    ![Roulez lentement pour obtenir une meilleure carte.](yt:7uo4BGxWHCA@2:53)

4. Passez dans chaque pièce, en longeant les murs et en faisant le tour des meubles, jusqu'à ce que
   la carte n'ait plus de trous.

    ![La carte s'agrandit à mesure que le robot explore (vitesse ×16).](yt:7uo4BGxWHCA@3:10)

!!! update "Depuis l'enregistrement de la vidéo"
    **Carte de travers ou déformée ?** Roulez et tournez lentement : les mouvements rapides
    faussent beaucoup le SLAM. Vérifiez les capteurs avec
    `ros2 launch kaiaai_bringup monitor_robot.launch.py`, et commencez par une pièce simple (un
    seul obstacle au centre).

    **La carte se déforme ou le robot s'en écarte ?** La vitesse des roues ne correspond
    probablement pas à la commande, le plus souvent à cause d'un PPR d'encodeur (impulsions par
    tour) erroné dans `config.yaml`. Lisez-le avec `ros2 param get /pet motor.encoder.ppr`. Pour le
    mesurer, comptez les ticks de l'encodeur sur un tour de roue et divisez par 4 (le firmware
    multiplie le PPR par 4 pour les fronts en quadrature). Réglez le bon PPR et un Max RPM
    atteignable, puis téléversez à nouveau les données du sketch.

    **Le scan glisse sur le côté quand le robot roule tout droit ?** Si la rotation semble correcte
    et que l'odométrie est étalonnée, le LiDAR est monté tourné par rapport à son repère URDF.
    Ajoutez le décalage de lacet (yaw) au rpy du joint du laser ; pour un LiDAR monté retourné de
    180°, ajoutez 3.14 rad.

## Enregistrez la carte et arrêtez tout

1. Cliquez dans la fenêtre du **bas** et appuyez sur **Ctrl+C** pour arrêter la téléopération.

2. Dans la même fenêtre, enregistrez la carte :

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

    Cela écrit `map.pgm` (l'image) et `map.yaml` (résolution et origine) dans `C:\maps`. Attendez
    le message `Map saved successfully`.

    ![Enregistrez la carte.](yt:7uo4BGxWHCA@4:23.5)

    ![Carte enregistrée avec succès.](yt:7uo4BGxWHCA@4:25#crop=0.59,0.52,0.41,0.48)

3. Appuyez sur **Ctrl+C** dans les fenêtres du milieu et du haut et attendez que les processus se
   terminent.

    ![Arrêtez toutes les tâches avec Ctrl+C.](yt:7uo4BGxWHCA@4:30)

4. Tapez `exit` dans chaque terminal et fermez PowerShell.
5. Éteignez le robot.

!!! update "Depuis l'enregistrement de la vidéo"
    `--rm` efface les modifications faites dans le conteneur (votre carte est à l'abri dans
    `C:\maps`). Pour conserver d'autres modifications, comme des fichiers de configuration édités,
    faites un commit du conteneur en cours d'exécution depuis une autre fenêtre PowerShell *avant*
    de le quitter :

    ```
    docker container commit makerspet kaiaai/kaiaai:iron
    ```

    Ne faites pas de commit et ne publiez pas d'image contenant des secrets, comme vos identifiants
    WiFi.

## Affichez votre carte

1. Ouvrez l'Explorateur de fichiers et tapez `C:\maps` dans la barre d'adresse.

    ![Allez dans C:\maps avec l'Explorateur de fichiers.](yt:7uo4BGxWHCA@4:58#crop=0,0.33,1,0.67)

    ![map.pgm et map.yaml.](yt:7uo4BGxWHCA@5:03#crop=0,0.33,1,0.45)

2. Ouvrez `map.pgm` dans une visionneuse qui gère le PGM : GIMP pour Windows
   (https://www.gimp.org/downloads/), comme dans la vidéo, ou XnView, plus léger. Le blanc est
   l'espace libre, le noir les obstacles, le gris les zones inexplorées.

    ![La carte dans GIMP.](yt:7uo4BGxWHCA@5:12)

3. Si la carte apparaît tournée, utilisez **View › Flip & Rotate › Rotate 90° counter-clockwise**
   (ou la rotation qui convient) dans GIMP.
   Cela fait pivoter l'affichage, pas le fichier.

    ![Faites pivoter l'affichage dans GIMP.](yt:7uo4BGxWHCA@5:18)

!!! tip
    Ne modifiez pas `map.pgm` et ne le réenregistrez pas. Le robot s'en sert, avec `map.yaml`, au
    chapitre suivant.

Une carte propre a des murs droits, des contours fermés et peu de points parasites. Si la vôtre est
beaucoup plus brouillonne, désencombrez, roulez plus lentement et recommencez la cartographie.

![Une carte propre.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Prochaine étape : laisser le robot rouler tout seul grâce à cette carte.
