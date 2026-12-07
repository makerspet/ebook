# 6. Entraînez-vous en simulation (sans robot)

Vidéo (en anglais) : [Simulate Arduino/ROS2 LiDAR robot using ROS2 Gazebo](https://youtu.be/7RVY4gUWgz4)
{: .video-link }

Article associé (en anglais) : [Tutorial: Map, Navigate ROS2 Robot in Simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
{: .video-link }

Vous pouvez faire ce chapitre à tout moment après avoir installé les logiciels du PC, avant même
l'arrivée de votre kit. Un robot Maker's Pet Mini simulé se déplace dans un salon simulé dans
Gazebo, un simulateur de robots en 3D. Il « voit » avec un LiDAR simulé et exécute les mêmes
logiciels ROS2 de cartographie (SLAM) et de navigation (Nav2) que le vrai robot. Vous allez :

1. démarrer le conteneur Docker et la simulation Gazebo,
2. piloter le robot au clavier,
3. lancer le SLAM et Nav2 et regarder la carte se construire dans RViz,
4. envoyer le robot vers des objectifs sur la carte jusqu'à ce que la pièce soit explorée,
5. enregistrer la carte sur votre PC.

Cela prend environ 15 minutes une fois les logiciels installés. La vidéo est enregistrée sous
Windows ; les commandes Ubuntu de l'article associé sont aussi incluses.

!!! note "Ce qu'il vous faut d'abord"
    - **PC Windows :** WSL2, Docker Desktop, le serveur X VcXsrv (XLaunch), Windows PowerShell et
      l'image Docker `kaiaai/kaiaai:iron`, installés comme au chapitre 2.
    - **PC Ubuntu :** Docker Engine, Terminator et l'image `kaiaai/kaiaai:iron`, comme au chapitre 8.
    - Dans les deux cas, sautez les étapes Arduino et firmware.
    - Facultatif : [XnView](https://www.xnview.com/) (ou toute visionneuse `.pgm`) pour regarder la
      carte enregistrée.

## Démarrez Docker, le serveur X et PowerShell (Windows)

1. Démarrez **Docker Desktop** et attendez qu'il ait fini « Starting the Docker Engine… ».
2. Dans l'onglet **Images**, vérifiez que `kaiaai/kaiaai` avec le tag `iron` figure dans la liste.
   Sinon, téléchargez-la comme au chapitre 2.

![Docker Desktop tourne avec l'image kaiaai/kaiaai:iron.](yt:7RVY4gUWgz4@0:32)

3. Démarrez **XLaunch**. Gardez **Multiple windows**, réglez **Display number** sur `0` (et non sur
   la valeur par défaut `-1`) et terminez l'assistant comme au chapitre 2. Les fenêtres de Gazebo
   et de RViz s'affichent sur ce serveur X.

![Dans XLaunch, réglez le numéro d'écran sur 0.](yt:7RVY4gUWgz4@0:42#crop=0,0,0.36,0.45)

<div class="page-break"></div>

4. Démarrez **Windows PowerShell**.

!!! tip
    La commande `docker run` ci-dessous partage `C:\maps` avec le conteneur sous le nom
    `/root/maps` : les cartes que vous enregistrez dans Docker arrivent ainsi sur votre PC.

## Lancez le conteneur Docker

1. Dans PowerShell, démarrez le conteneur (copiez la commande depuis l'article associé pour éviter les fautes de frappe) :

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   L'invite devient quelque chose comme `root@655461ab2cde:/ros_ws#`. `--name makerspet` vous
   permet d'ouvrir plus tard d'autres terminaux dans le même conteneur.

![Le conteneur tourne ; l'invite commence par root@.](yt:7RVY4gUWgz4@1:36#crop=0.5,0,0.5,0.3)

2. Ouvrez deux autres terminaux. Je divise la fenêtre en panneaux (dans Windows Terminal, appuyez
   sur **Alt+Shift+-**) ; des onglets ou des fenêtres conviennent aussi.
3. Dans chacun des nouveaux terminaux, entrez dans le conteneur en cours d'exécution :

    ```
    docker exec -it makerspet bash
    ```

![Un deuxième panneau ouvert dans le même conteneur avec docker exec.](yt:7RVY4gUWgz4@1:58#crop=0.5,0,0.5,0.7)

!!! warning
    Un nouveau panneau ou onglet démarre dans un simple PowerShell (`PS C:\Users\...>`), où les
    commandes ROS2 ne fonctionnent pas. Lancez d'abord `docker exec -it makerspet bash` et vérifiez
    que l'invite commence par `root@`. J'ai fait cette erreur dans la vidéo.

![Oups : cette commande ros2 est tapée dans PowerShell. Lancez d'abord docker exec.](yt:7RVY4gUWgz4@3:56#crop=0.5,0.25,0.5,0.25)

### Sur un PC Ubuntu

Utilisez plutôt ces commandes de l'article associé (divisez Terminator en trois terminaux) :

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

```
sudo docker exec -it makerspet bash
```

Les cartes sont enregistrées dans `~/maps`.

## Lancez la simulation Gazebo

1. Dans le premier terminal du conteneur, démarrez le monde simulé :

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Attendez la fenêtre de Gazebo ; le premier démarrage prend un moment. Le terminal affiche
   `Successfully spawned entity [makerspet_mini]`.

<div class="pair" markdown="1">
![Gazebo démarre.](yt:7RVY4gUWgz4@2:08)
![Le salon simulé ; le robot est le petit disque rouge près du bas.](yt:7RVY4gUWgz4@2:24)
</div>

!!! note
    Ignorez les erreurs ALSA / `Could not open playback device` : il n'y a pas de carte son dans
    Docker.

!!! tip "Se déplacer dans Gazebo"
    La molette de la souris zoome, le glisser déplace la vue. La grosse boule rouge n'est qu'un
    objet ; le robot est le petit disque rouge surmonté du LiDAR noir.

## Pilotez le robot à la main

1. Dans le deuxième terminal du conteneur, lancez la téléopération au clavier :

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

2. Elle affiche la liste de ses touches :

   - `w` / `x` : augmente / diminue la vitesse linéaire (en avant)
   - `a` / `d` : augmente / diminue la vitesse angulaire (en rotation)
   - `s` : va tout droit (arrête de tourner)
   - `Space` : arrêt forcé
   - `CAPS` : grands pas
   - `Ctrl-C` : quitter

![teleop_keyboard à côté de Gazebo ; l'aide des touches en bas à droite.](yt:7RVY4gUWgz4@2:38)

3. Cliquez dans le terminal de téléopération et pilotez. Chaque pression de touche change un peu
   la vitesse. Le robot garde cette vitesse jusqu'à ce que vous la changiez ; appuyez sur
   **Space** pour l'arrêter.

![Pilotage du robot ; chaque pression de touche affiche une nouvelle vitesse.](yt:7RVY4gUWgz4@3:02)

## Lancez le SLAM et Nav2

Laissez Gazebo et la téléopération tourner.

1. Dans le troisième terminal du conteneur, exécutez :

    ```
    ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True
    ```

   `use_sim_time:=true` utilise l'horloge du simulateur ; `slam:=True` construit une nouvelle carte
   au lieu d'en charger une enregistrée.

![La commande de lancement de la navigation.](yt:7RVY4gUWgz4@4:18#crop=0.5,0.35,0.5,0.15)

2. RViz s'ouvre. Avec le SLAM, Localization indique `inactive` ; c'est normal. Sur la carte, le
   blanc est le sol libre, les contours sombres sont les murs et les meubles, le gris-vert est
   inexploré.

![RViz avec les panneaux Displays et Navigation 2.](yt:7RVY4gUWgz4@4:32)

!!! tip "Disposer les fenêtres"
    Je masque les panneaux latéraux de RViz avec la petite flèche sur le bord gauche de la carte,
    et je place Gazebo à gauche, RViz à droite et les terminaux en dessous. Si RViz est trop étroit,
    le bouton **Nav2 Goal** se cache derrière un `»` dans la barre d'outils ; élargissez la fenêtre.

3. Promenez un peu le robot avec la téléopération et regardez la carte s'agrandir.

![Pilotage en téléopération pendant que le SLAM construit la carte.](yt:7RVY4gUWgz4@5:34)

4. Avant de laisser le robot rouler seul, arrêtez la téléopération avec **Ctrl-C**, sinon la
   téléopération et Nav2 se disputeront les commandes de vitesse.

![Téléopération arrêtée avec Ctrl-C.](yt:7RVY4gUWgz4@5:50#crop=0.5,0.8,0.5,0.2)

## Envoyez le robot vers des objectifs

1. Cliquez sur **Nav2 Goal** dans la barre d'outils de RViz.

![Le bouton Nav2 Goal.](yt:7RVY4gUWgz4@5:56#crop=0.43,0,0.57,0.25)

2. Faites un clic gauche maintenu à l'endroit où le robot doit aller.
3. Faites glisser vers la direction qu'il doit avoir à l'arrivée. Une flèche verte indique
   l'objectif.
4. Relâchez.

![Cliquez, maintenez et faites glisser ; la flèche verte est l'objectif.](yt:7RVY4gUWgz4@6:12#crop=0.43,0,0.57,0.9)

5. Nav2 planifie un chemin (fine ligne rose) et le robot le suit. À l'arrivée, le terminal de
   navigation affiche `Reached the goal!` / `Goal succeeded`.

![Nav2 planifie un chemin et le robot le suit.](yt:7RVY4gUWgz4@6:46)

6. Continuez à fixer des objectifs, de préférence au bord de la zone explorée (blanche), pour que
   le LiDAR voie de nouvelles parties de la pièce.

<div class="pair" markdown="1">
![Un objectif lointain dans un coin inexploré.](yt:7RVY4gUWgz4@7:28#crop=0.43,0,0.57,0.9)
![Nav2 planifie un chemin qui contourne les meubles.](yt:7RVY4gUWgz4@7:32#crop=0.43,0,0.57,0.9)
</div>

!!! tip "Si le robot reste coincé"
    Si le compteur **Recoveries** du panneau Navigation 2 augmente, affichez le panneau latéral,
    cliquez sur **Cancel** et donnez un objectif plus proche.

![Annulation d'un objectif.](yt:7RVY4gUWgz4@7:58#crop=0.43,0,0.57,0.9)

7. Recommencez jusqu'à ce que les murs forment un contour fermé sans gris-vert à l'intérieur.

![La carte terminée.](yt:7RVY4gUWgz4@9:24)

!!! note
    Vous pouvez aussi cartographier toute la pièce à la main avec `teleop_keyboard` ; le SLAM
    fonctionne dans les deux cas.

## Enregistrez la carte

1. Dans un terminal libre du conteneur, exécutez :

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

![La commande d'enregistrement de la carte.](yt:7RVY4gUWgz4@9:46#crop=0.5,0.8,0.5,0.2)

2. Attendez `Map saved successfully`. `map.pgm` (l'image de la carte) et `map.yaml` (taille,
   résolution, origine) sont écrits dans `/root/maps`, c'est-à-dire `C:\maps` sous Windows ou
   `~/maps` sous Ubuntu.

![Carte enregistrée : /root/maps/map.pgm et map.yaml.](yt:7RVY4gUWgz4@9:50#crop=0.5,0.8,0.5,0.2)

3. Ouvrez `map.pgm` dans XnView pour l'afficher.

![La carte enregistrée dans XnView.](frames/living_room_map_viewed_in_xnview.jpg)

## Arrêtez tout

1. Fermez RViz. Quand il vous propose d'enregistrer `navigation.rviz`, cliquez sur **Discard**,
   sauf si vous vouliez changer la disposition.

![Fermeture de RViz : cliquez sur Discard.](yt:7RVY4gUWgz4@9:58#crop=0.43,0.3,0.4,0.2)

2. Appuyez sur **Ctrl-C** dans les terminaux de navigation et de Gazebo et attendez qu'ils se
   terminent.
3. Tapez `exit` dans chaque terminal du conteneur. Quitter celui du `docker run` arrête le
   conteneur, et `--rm` le supprime. Votre carte est à l'abri dans `C:\maps` (ou `~/maps`) sur
   votre PC.

![Sortie du conteneur avec exit.](yt:7RVY4gUWgz4@10:06#crop=0.5,0.55,0.5,0.45)
