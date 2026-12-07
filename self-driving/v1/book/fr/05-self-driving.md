# 5. Laissez le robot explorer et rouler en autonomie

Vidéo (en anglais) : [Arduino/ROS2 robot self-drives - operation instructions](https://youtu.be/81-9q7QfkHs)
{: .video-link }

Votre robot roule maintenant tout seul. D'abord, il explore votre intérieur et construit une carte.
Ensuite, vous enregistrez la carte et cliquez sur n'importe quel point dans RViz ; le robot planifie
un chemin, s'y rend et contourne les obstacles.

Votre robot doit être assemblé, mis en service et connecté au WiFi et à votre PC. Le chapitre 4
aide : il utilise la même image Docker, les mêmes terminaux et RViz. Comptez environ 30 minutes,
passées surtout à regarder le robot explorer.

![Le robot roule seul sous une chaise ; RViz affiche la carte et le chemin planifié.](yt:RCPUQmvS37Q@0:14)

## Préparez votre intérieur

Le LiDAR ne voit les obstacles que dans un seul plan horizontal, à la hauteur du capteur : tout ce
qui est plus bas est invisible. Le robot reste aussi coincé sur une moquette épaisse et sur les
seuils élevés.

1. Enlevez les objets bas, ou masquez-les avec du carton pour que le LiDAR puisse les voir.
2. Enlevez ou bloquez l'accès aux moquettes épaisses et aux seuils élevés.

![Masquez les obstacles bas avec du carton, ou enlevez-les.](yt:81-9q7QfkHs@0:44)

![Enlevez les tapis épais.](yt:81-9q7QfkHs@0:46)

!!! update "Depuis l'enregistrement de la vidéo"
    Préparez aussi ce qui suit :

    - Masquez (par exemple avec du carton) les objets que le LiDAR ne peut pas détecter : noirs
      (non réfléchissants), transparents, trop bas pour le plan du laser, trop petits (comme un
      grillage fin et clairsemé), les miroirs et objets très réfléchissants, et les objets sous une
      forte lumière proche infrarouge (soleil, ampoules à incandescence).
    - Le robot ne peut pas rouler sur une moquette épaisse ni franchir un seuil de plus de 5 mm
      environ (1/5″).
    - Gardez la scène immobile pendant la cartographie : par exemple, n'ouvrez ni ne fermez de
      portes.
    - Désencombrez et laissez beaucoup d'espace entre les obstacles.
    - Masquez les rampes inclinées : elles inclinent le plan du laser du LiDAR et faussent la carte.

## Lancez le logiciel du robot

Vous utiliserez trois fenêtres de commande : une pour le conteneur Docker et la liaison avec le
robot, une pour la cartographie et la navigation, et une pour l'exploration et l'enregistrement de
la carte.

1. Ouvrez Windows PowerShell, cliquez dans sa fenêtre et appuyez sur **Alt+Shift+-** pour la
   diviser horizontalement. Recommencez jusqu'à obtenir trois panneaux : haut, milieu et bas.

2. Dans la fenêtre du haut, lancez l'image Docker :

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   `-v c:\maps:/root/maps` partage `c:\maps` de votre PC avec le conteneur : votre carte
   enregistrée survit ainsi à l'arrêt du conteneur.

![Lancez l'image Docker dans la fenêtre du haut.](yt:81-9q7QfkHs@1:16)

!!! tip
    Démarrez d'abord le serveur X : lancez **XLaunch** depuis votre bureau avec le numéro d'écran
    `0` (chapitre 2). Sans lui, RViz ne peut pas ouvrir sa fenêtre.

!!! update "Depuis l'enregistrement de la vidéo"
    Une image ROS 2 Jazzy, `kaiaai/kaiaai:jazzy`, est également disponible à côté de
    `kaiaai/kaiaai:iron`. Pour l'utiliser, changez le tag à la fin de la commande.

3. Faites Ctrl+clic sur le lien d'aide `https://github.com/kaiaai/kaiaai` qu'affiche le conteneur.
   Toutes les commandes de ce chapitre s'y trouvent, sous **Command cheat sheets**, prêtes à
   copier-coller.

![Faites Ctrl+clic sur le lien d'aide pour ouvrir la référence des commandes.](yt:81-9q7QfkHs@1:24)

4. Dans chacune des deux autres fenêtres, ouvrez un terminal Bash dans le conteneur :

    ```
    docker exec -it makerspet bash
    ```

![Ouvrez un terminal Bash dans les fenêtres du milieu et du bas.](yt:81-9q7QfkHs@1:30)

## Connectez-vous à votre robot

1. Dans la fenêtre du haut, lancez la communication avec votre robot :

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

![Lancez la communication avec le robot dans la fenêtre du haut.](yt:81-9q7QfkHs@1:48)

2. Allumez votre robot et posez-le au sol. Dès qu'il se connecte au WiFi et à votre PC, la fenêtre
   du haut affiche ses messages.

![Le robot est connecté : la fenêtre du haut affiche ses messages.](yt:81-9q7QfkHs@2:02)

## Laissez le robot explorer et créer une carte

1. Dans la fenêtre du milieu, lancez la cartographie, la navigation et la visualisation.
   `slam:=True` construit une nouvelle carte pendant la navigation (SLAM : localisation et
   cartographie simultanées) :

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

![Lancez la cartographie et la navigation dans la fenêtre du milieu.](yt:81-9q7QfkHs@2:14)

2. RViz s'ouvre avec le début de la carte et le panneau **Navigation 2** à gauche.

![RViz avec le début de la carte et le panneau Navigation 2.](yt:81-9q7QfkHs@2:24#crop=0.18,0,0.82,1)

3. Dans la fenêtre du bas, lancez l'exploration :

    ```
    ros2 launch explore_lite explore.launch.py
    ```

![Lancez l'exploration dans la fenêtre du bas.](yt:81-9q7QfkHs@2:34)

4. Regardez votre robot explorer. Le logiciel l'envoie sans cesse vers des *frontières*, les
   limites entre les zones cartographiées et inconnues, jusqu'à ce qu'il ne reste plus rien à
   explorer.

![La carte s'agrandit à mesure que le robot explore.](yt:81-9q7QfkHs@2:52)

5. Quand il ne reste plus de frontières, le robot revient à son point de départ et la fenêtre du
   bas affiche `All frontiers traversed/tried out, stopping.`

![Exploration terminée : la carte est complète.](yt:81-9q7QfkHs@2:56)

## Enregistrez la carte

1. Appuyez sur Ctrl+C dans la fenêtre du bas pour arrêter l'exploration.

2. Dans la même fenêtre, enregistrez la carte :

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

3. Attendez le message `Map saved successfully`. La carte tient en deux fichiers,
   `/root/maps/map.pgm` (l'image) et `/root/maps/map.yaml` (ses paramètres), qui se trouvent aussi
   dans `c:\maps` sur votre PC.

![L'outil d'enregistrement de carte signale la réussite.](yt:81-9q7QfkHs@3:24#crop=0.615,0.52,0.385,0.48)

## Envoyez le robot vers une destination

La navigation tourne toujours avec votre nouvelle carte : vous pouvez donc envoyer le robot
quelque part tout de suite.

1. Cliquez sur **Nav2 Goal** dans la barre d'outils de RViz.

![Cliquez sur Nav2 Goal.](yt:81-9q7QfkHs@3:24)

2. Cliquez sur la carte, à l'endroit où le robot doit aller, et maintenez le bouton enfoncé.
3. Faites glisser pour indiquer la direction qu'il doit avoir à l'arrivée (la flèche verte).
4. Relâchez et regardez votre robot rouler tout seul.

<div class="pair" markdown="1">
![Cliquez sur la destination et maintenez.](yt:81-9q7QfkHs@3:26)
![Faites glisser pour régler l'orientation, puis relâchez.](yt:81-9q7QfkHs@3:28)
</div>

![Le robot suit le chemin planifié (la ligne fine) jusqu'à l'objectif.](yt:81-9q7QfkHs@3:30)

5. Essayez quelques autres destinations.

## Roulez en autonomie avec la carte enregistrée

La prochaine fois, sautez l'exploration et chargez la carte enregistrée.

1. Appuyez sur Ctrl+C dans la fenêtre du milieu pour arrêter la cartographie et la navigation.

2. Dans la fenêtre du milieu, lancez la navigation avec votre carte enregistrée :

    ```
    ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml
    ```

![Lancez la navigation avec la carte enregistrée.](yt:81-9q7QfkHs@4:06)

3. RViz affiche la carte enregistrée. Le robot ne sait pas encore où il se trouve : le panneau
   **Navigation 2** indique donc `unknown`.

4. Cliquez sur **2D Pose Estimate** dans la barre d'outils.

![Cliquez sur 2D Pose Estimate.](yt:81-9q7QfkHs@4:20)

5. Cliquez sur la carte à l'emplacement *actuel* du robot et maintenez, faites glisser dans la
   direction vers laquelle il est tourné, puis relâchez.

![Cliquez à l'emplacement du robot et faites glisser selon son orientation.](yt:81-9q7QfkHs@4:28)

6. Un nuage de flèches vertes apparaît : ce sont les hypothèses du robot sur sa position. Il se
   resserre à mesure que le robot roule et fait correspondre les mesures du LiDAR à la carte. Le
   robot est prêt.

![Le nuage de particules vertes montre la position estimée.](yt:81-9q7QfkHs@4:32)

7. Fixez une destination avec **Nav2 Goal**, comme avant.

8. Le panneau **Navigation 2** indique si la navigation et la localisation sont `active`, ainsi que
   l'heure d'arrivée estimée, la distance restante, le temps écoulé et le nombre de récupérations
   (recoveries).

![Le panneau Navigation 2 affiche l'état de la navigation.](yt:81-9q7QfkHs@4:50#crop=0,0.08,0.3,0.5)

<div class="page-break"></div>

## Arrêtez tout

1. Appuyez sur Ctrl+C dans chaque fenêtre.

2. Tapez `exit` dans la fenêtre du haut pour arrêter le conteneur Docker. Comme il a été démarré
   avec `--rm`, il est supprimé ; votre carte est à l'abri dans `c:\maps`.

3. Fermez PowerShell.

## Si la navigation échoue : erreurs « Goal Failed »

**Goal Failed** signifie que le robot n'a trouvé aucun chemin sûr jusqu'à votre objectif. En
général, les obstacles sont trop rapprochés. Le robot veut beaucoup d'espace autour de lui : si le
chemin passe trop près d'un obstacle, même sans le toucher, le robot refuse de rouler.

Pour y remédier :

- Faites une carte propre. Si elle est de travers ou brouillonne, recommencez la cartographie en
  roulant lentement.
- Enlevez des obstacles.
- Laissez beaucoup d'espace entre ceux qui restent.

![Une belle carte propre.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

!!! warning
    La navigation échoue aussi si votre PC est trop lent. Surveillez les erreurs comme
    `Transform data too old when converting from odom to map` : le traitement de l'odométrie a pris
    trop de temps. Fermez les autres programmes gourmands, ou utilisez un PC plus rapide.

## Réglez la navigation

Pour régler la cartographie et la navigation, modifiez `navigation.yaml`. Dans le conteneur, il se
trouve ici :

```
/ros_ws/src/makerspet_mini/config/navigation.yaml
```

Le réglage demande des essais ; cherchez « ROS2 Nav2 tuning » pour trouver des tutoriels. Les
paramètres que vous changerez le plus probablement :

- **Vitesse.** C'est le contrôleur de Nav2, et non la téléopération, qui fixe la vitesse en
  autonomie. Dans `controller_server`, sous `FollowPath` :
  - `max_vel_x` : vitesse maximale en avant, en m/s (0.22 par défaut). Augmentez-la
    progressivement, par exemple à 0.30, et réglez `max_speed_xy` sur la même valeur.
  - `max_vel_theta` : vitesse de rotation maximale, en rad/s (1.0 par défaut).
  - `acc_lim_x` et `acc_lim_theta` : facultatifs, pour atteindre plus vite la vitesse visée.
- **Rayon d'inflation.** La distance que le robot garde par rapport aux obstacles. Plus grand, c'est
  plus sûr, mais cela provoque davantage d'erreurs « Goal Failed » dans les passages étroits.

!!! warning
    Gardez `max_vel_x` nettement sous 0.4 m/s, la limite mécanique de la transmission (moteur de
    200 RPM, ramenée à 90 %). Une vitesse plus élevée laisse aussi moins de temps au
    planificateur pour réagir : augmentez les valeurs par petits pas et testez chaque modification.

Relancez la navigation (Ctrl+C, puis relancez) pour appliquer les modifications. Le conteneur
`--rm` perd vos modifications à son arrêt ; pour les conserver, faites un commit dans votre image
depuis une fenêtre de commande Windows avant de quitter :

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

!!! tip
    Vous avez trouvé de meilleures valeurs que celles par défaut de `navigation.yaml` ? Partagez-les
    sur le forum d'assistance de Maker's Pet.

!!! note "Faire rouler plusieurs robots"
    Démarrez un conteneur Docker par robot, chacun avec un `--name` et un port UDP hôte uniques, et
    indiquez à chaque robot son port dans sa configuration WiFi. Par exemple (autres options comme
    ci-dessus) :

    ```
    docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
    docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
    ```

    Ouvrez ensuite un terminal avec `docker exec -it makerspet1 bash` ou
    `docker exec -it makerspet2 bash`.
