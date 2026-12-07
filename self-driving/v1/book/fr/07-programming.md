# 7. Programmez votre robot

Dans ce chapitre, vous écrivez et exécutez deux courts programmes Python :

- **Se tourner vers l'objet le plus proche.** Le robot pivote sur place vers tout ce qui se trouve
  à moins de 25 cm. Il est assez petit pour être essayé sur votre bureau.
- **Suis-moi.** Le robot suit l'objet le plus proche devant lui, en restant à 40 cm. Marchez
  lentement et il suivra vos pieds.

Vous essayez chaque programme d'abord en simulation (chapitre 6), puis sur le vrai robot. Aucune
théorie de robotique n'est nécessaire : vous copiez le code, l'exécutez et regardez le robot. Une
courte explication suit chaque programme.

## Comment un programme parle au robot

Le logiciel du robot repose sur ROS 2, où les programmes échangent des messages sur des *topics*
nommés. Vos programmes n'en utilisent que deux :

- `/scan` : les mesures de distance du LiDAR, un tour complet environ cinq fois par seconde.
- `/cmd_vel` : les commandes de déplacement, une vitesse d'avance et une vitesse de rotation.
  L'application de téléopération au clavier du chapitre 3 y envoie aussi ses commandes.

Chaque programme lit `/scan`, décide comment bouger et envoie une commande sur `/cmd_vel`. Le même
programme fonctionne en simulation et sur le vrai robot.

## Préparez un dossier pour votre code

Le logiciel du robot tourne dans un conteneur Docker, et tout ce que vous y enregistrez est perdu à
la fermeture du conteneur. Gardez plutôt vos programmes sur votre PC et partagez le dossier avec le
conteneur.

1. Créez le dossier `C:\robot_code`.
2. Démarrez le conteneur pour la simulation comme au chapitre 6, avec une option `-v` de plus pour
   le dossier du code :

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Dans le conteneur, `C:\robot_code` apparaît sous le nom `/root/code`.

<div class="page-break"></div>

3. Téléchargez-y les deux programmes :

    ```
    cd /root/code
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/fr/face_closest.py
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/fr/follow_me.py
    ```

    Vous pouvez aussi les recopier depuis ce chapitre : enregistrez chacun dans `C:\robot_code` avec
    n'importe quel éditeur de texte, par exemple le Bloc-notes (Notepad), en choisissant
    **All files** comme type de fichier.

!!! note "PC Ubuntu"
    Utilisez la commande `docker run` pour Ubuntu du chapitre 8 en y ajoutant
    `-v ~/robot_code:/root/code`, et gardez vos programmes dans `~/robot_code`.

## Programme 1 : se tourner vers l'objet le plus proche

### Essayez-le en simulation

1. Dans le premier terminal du conteneur, démarrez le monde simulé :

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Dans un deuxième terminal du conteneur, placez la boule rouge à 30 cm à droite du robot :

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -2.0 -y -0.8
    ```

    Le robot démarre en `x = -2.0`, `y = -0.5`, orienté selon l'axe `x`. Placez toujours les objets
    de façon qu'ils ne chevauchent pas le robot ; une boule qui apparaît sur lui l'éjecte.

3. Lancez le programme :

    ```
    cd /root/code
    python3 face_closest.py
    ```

4. Regardez le robot tourner à droite jusqu'à faire face à la boule. Le terminal affiche ce que
   voit le robot, `0` signifiant droit devant :

    ```
    le plus proche : 0.17 m à   -1 degrés
    ```

5. Dans la fenêtre de Gazebo, appuyez sur **T** (mode translation), faites glisser la boule à un
   autre endroit près du robot et regardez-le tourner à nouveau. Tout ce qui est à plus de 25 cm
   est ignoré.
6. Appuyez sur **Ctrl+C** pour arrêter le programme. Il arrête les roues avant de quitter.

### Le programme

```python
"""Tourne sur place pour faire face à l'objet le plus proche, à moins de 25 cm.

À lancer dans le conteneur du logiciel du robot :  python3 face_closest.py
Arrêt avec Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # mètres : ignore tout ce qui est plus loin
TURN_SPEED = 1.0     # radians par seconde, au maximum
ON_TARGET = math.radians(5)  # assez proche : arrête de tourner


def robot_angle(scan, i):
    """Angle du point i du scan vu par le robot : 0 = droit devant, + = gauche, - = droite.

    Le LiDAR du robot est monté à l'envers : ses angles tournent donc dans l'autre sens
    et partent de l'arrière. 180 degrés moins l'angle du scan corrige les deux.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # ramène entre -180 et 180 degrés


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Cherche le point valide le plus proche, à moins de MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'le plus proche : {closest:.2f} m à {math.degrees(angle):4.0f} degrés')
            if abs(angle) > ON_TARGET:
                # Tourne vers lui : à gauche pour un angle positif, à droite pour un négatif.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # un Twist vide signifie « stop »


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # on gère Ctrl+C nous-mêmes
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # arrête les roues avant de quitter
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Comment ça marche

- `on_scan` s'exécute chaque fois qu'un nouveau scan LiDAR arrive sur `/scan`.
- La boucle parcourt toutes les mesures de distance et garde la plus proche sous 25 cm.
- `robot_angle` convertit la position de la mesure dans le scan en un angle autour du robot :
  `0` droit devant, positif à gauche, négatif à droite.
- Si l'objet est décalé de plus de 5 degrés, le robot tourne vers lui. La vitesse de rotation
  augmente avec l'angle : le robot ralentit donc à mesure qu'il s'aligne. `twist.angular.z` est la
  vitesse de rotation.
- Publier un `Twist` vide sur `/cmd_vel` arrête le robot.

### Essayez-le sur le robot

1. Mettez le robot en service comme au chapitre 3, en démarrant le conteneur avec le dossier du
   code en plus :

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Lancez ensuite `ros2 launch kaiaai_bringup physical.launch.py` et allumez le robot.

2. Posez le robot sur votre bureau, loin des murs et des autres objets.
3. Dans un deuxième terminal du conteneur, lancez `python3 /root/code/face_closest.py`.
4. Tenez votre main ou un petit objet, comme une tasse, à environ 15–20 cm du robot et déplacez-le.
   Le robot tourne pour lui faire face. Avec une tasse posée à l'avant gauche du robot, la sortie
   ressemble à ceci :

    ```
    le plus proche : 0.14 m à   52 degrés
    le plus proche : 0.14 m à   52 degrés
    ...
    le plus proche : 0.14 m à   -2 degrés
    ```

    La tasse est d'abord à 52 degrés sur la gauche ; une fois que le robot lui fait face, l'angle
    descend à environ 0 et le robot s'arrête.

    ![Le robot s'est tourné vers la tasse. L'ordinateur portable affiche le scan LiDAR en direct dans RViz.](frames/robot_faces_cup.jpg)



!!! tip "Où est l'avant ?"
    Avant de vous fier aux mouvements du robot, vérifiez ce qu'il affiche : un objet tenu devant
    le robot doit donner environ `0 degrés` ; à sa gauche, environ `90` ; à sa droite, environ
    `-90`.

## Programme 2 : suis-moi

### Essayez-le en simulation

1. Démarrez une nouvelle simulation (`Ctrl+C` puis relancez `world.launch.py`) pour que le robot
   revienne à son point de départ, orienté selon l'axe `x`.
2. Placez la boule à 70 cm devant le robot :

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -1.3 -y -0.5
    ```

3. Lancez le programme :

    ```
    python3 /root/code/follow_me.py
    ```

4. Le robot avance vers la boule et s'arrête à environ 40 cm d'elle :

    ```
    suivi : 0.40 m à    3 degrés
    ```

5. Dans Gazebo, faites glisser la boule (**T**) un peu plus loin ou sur le côté. Le robot la suit.
   Rapprochez-la et le robot recule.
6. Appuyez sur **Ctrl+C** pour arrêter.

### Le programme

```python
"""Suit l'objet le plus proche devant le robot, en restant à 40 cm.

À lancer dans le conteneur du logiciel du robot :  python3 follow_me.py
Arrêt avec Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # mètres : distance à garder derrière la cible
SEE_DISTANCE = 1.00    # mètres : ignore tout ce qui est plus loin
SEE_ANGLE = math.radians(30)  # regarde 30 degrés de chaque côté de l'axe
MAX_SPEED = 0.15       # mètres par seconde
MAX_TURN = 1.0         # radians par seconde


def robot_angle(scan, i):
    """Angle du point i du scan vu par le robot : 0 = droit devant, + = gauche, - = droite.

    Le LiDAR du robot est monté à l'envers : ses angles tournent donc dans l'autre sens
    et partent de l'arrière. 180 degrés moins l'angle du scan corrige les deux.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # ramène entre -180 et 180 degrés


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Cherche le point le plus proche dans le cône devant le robot.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'suivi : {closest:.2f} m à {math.degrees(angle):4.0f} degrés')
            # Avance pour réduire l'écart (recule si trop près) et braque vers la cible.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # rien en vue : stop


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # on gère Ctrl+C nous-mêmes
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # arrête les roues avant de quitter
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Comment ça marche

- Le robot ne regarde qu'un cône de 60 degrés droit devant lui (`SEE_ANGLE`, 30 degrés de chaque
  côté), jusqu'à 1 m (`SEE_DISTANCE`). C'est ce qu'il y a de plus proche dans ce cône qu'il suit.
- La vitesse d'avance dépend de l'écart : trop loin, il avance ; trop près, il recule ; à 40 cm
  (`KEEP_DISTANCE`), il reste immobile. `twist.linear.x` est la vitesse d'avance.
- La vitesse de rotation l'oriente vers l'objet, comme dans le programme 1.
- S'il n'y a rien dans le cône, le robot s'arrête.

### Essayez-le sur le robot

1. Mettez le robot en service comme pour le programme 1 et posez-le au sol, dans un espace dégagé.
2. Placez-vous à environ 60 cm devant lui et lancez `python3 /root/code/follow_me.py`.
3. Reculez lentement. Le robot suit vos pieds. Avancez vers lui et il recule.
   Voici la sortie avec mon pied devant le robot, que je déplace dans tous les sens :

    ```
    suivi : 0.66 m à   25 degrés
    suivi : 0.55 m à   -2 degrés
    suivi : 0.57 m à   30 degrés
    suivi : 0.37 m à   -4 degrés
    suivi : 0.29 m à    0 degrés
    ```

    ![Le robot suit mon pied.](frames/robot_follows_foot.jpg)

4. Appuyez sur **Ctrl+C** pour arrêter.

!!! warning
    Dégagez la zone, commencez lentement et gardez une main près de **Ctrl+C**. Le robot suit ce qui
    est le plus proche devant lui, qui peut être un pied de chaise plutôt que vous.

## Personnalisez-le

Chaque réglage est une valeur nommée en haut de chaque programme. Modifiez-en une, enregistrez le
fichier et relancez le programme :

- **Se tourner vers l'objet le plus proche :** réglez `MAX_DISTANCE = 0.5` pour réagir aux objets
  jusqu'à 50 cm.
- **Suis-moi :** réglez `KEEP_DISTANCE = 0.6` pour rester plus en retrait, ou
  `SEE_ANGLE = math.radians(15)` pour un champ de vision plus étroit, qui risque moins de
  s'accrocher à un pied de chaise.
- **Vitesse :** baissez `TURN_SPEED`, `MAX_SPEED` ou `MAX_TURN` pour des mouvements plus doux.

Gardez `MAX_SPEED` bien en dessous de la vitesse maximale du robot, environ 0.4 m/s.

## Laissez un assistant IA piloter votre robot

Un assistant IA de programmation capable d'exécuter des commandes sur votre PC, comme Claude Code,
peut commander le robot par le même conteneur : regarder le scan LiDAR, lancer vos programmes et
envoyer des commandes de déplacement, le tout à partir de demandes en langage courant. C'est ainsi
que les programmes de ce chapitre ont été testés sur un vrai robot.

1. Installez un assistant IA de programmation capable d'exécuter des commandes de terminal sur
   votre PC.
2. Mettez le robot en service comme au chapitre 3, pour que le conteneur `makerspet` tourne et que
   le robot soit connecté.
3. Dans votre premier message, donnez à l'assistant les informations dont il a besoin et vos règles
   de sécurité :

    ```
    Le logiciel de mon robot tourne dans un conteneur Docker nommé makerspet, et le robot est connecté.
    Exécute des commandes dedans avec : docker exec makerspet bash -lc "<commande>"
    Le scan LiDAR est sur /scan ; les commandes de déplacement vont sur /cmd_vel (geometry_msgs/Twist).
    Les angles du scan sont inversés : l'angle autour du robot vaut 180 degrés moins l'angle du scan.
    Règles : regarde avant de bouger, reste sous 0.15 m/s, limite chaque mouvement à 15 secondes,
    et termine toujours en publiant un Twist nul sur /cmd_vel.
    D'abord, dis-moi ce que le robot voit à moins de 50 cm.
    ```

4. Demandez ensuite ce que vous voulez, par exemple :
    - « J'ai posé une tasse à côté du robot. Où est-elle ? »
    - « Copie face_closest.py dans le conteneur et lance-le pendant 15 secondes. »
    - « J'ai mis mon pied devant le robot. Fais-lui suivre mon pied pendant 10 secondes. »

!!! warning
    Les assistants IA font des erreurs. Vérifiez chaque commande avant de l'approuver, gardez le
    robot au sol et loin des bords, et gardez une main près de l'interrupteur marche/arrêt.
