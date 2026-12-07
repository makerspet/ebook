# À propos de ce livre

Ce guide pas à pas vous mène d'un sachet de pièces à votre propre robot LiDAR, qui cartographie
votre logement et se rend tout seul à n'importe quel point sur lequel vous cliquez dans la carte.
Vous allez l'assembler, cartographier votre intérieur, le programmer et laisser un assistant IA le
piloter. Le livre suit mon cours vidéo Maker's Pet, ajoute les corrections et les astuces que j'ai
recueillies auprès des constructeurs après l'enregistrement des vidéos, et réunit le tout en un seul
endroit, à lire sur votre établi.


## Ce que vous allez construire

Le robot mesure environ 120 mm de diamètre. Un microcontrôleur ESP32, programmé avec l'Arduino IDE,
commande deux motoréducteurs N20 avec encodeurs et lit un capteur de distance LiDAR rotatif. Par
WiFi, l'ESP32 communique avec ROS 2, le Robot Operating System (système d'exploitation pour robots),
qui tourne sur votre PC. ROS 2 fait le gros du travail : construire les cartes, déterminer où se
trouve le robot et planifier un chemin qui contourne les obstacles.

Une fois construit, votre robot peut :

- **Cartographier votre intérieur entièrement seul**, grâce au SLAM et à l'exploration des frontières
- **Se rendre seul** à n'importe quel endroit choisi sur la carte, en évitant les obstacles en chemin
- **Être piloté à la main** depuis le clavier de votre PC
- **Afficher ses mesures LiDAR** en direct sur votre écran
- **Tourner dans une simulation 3D**, en cartographiant un monde virtuel et en y naviguant
- **Être reprogrammé** en Python ou en C++ pour changer son comportement ou traiter les données de ses capteurs

![Le robot terminé navigue tout seul, à côté de la carte qu'il construit en direct.](frames/finished_robot_navigating_on_its_own.jpg)

## Ce qu'il vous faut

- **Les pièces du robot.** Le kit de montage Maker's Pet *Arduino/ROS2 Self-Driving Robot 120mm Build Pack*
  (BLD-120MM-PACK) contient tout, y compris la carte de commande BDC-30P, un module de développement
  Maker's Pet ESP32-E et un LiDAR LDROBOT LD14P. Si vous avez une imprimante 3D, vous pouvez imprimer
  vous-même les pièces en plastique ; les fichiers d'impression sont listés en annexe D.
- **Six piles alcalines AA.**
- **Un PC** sous Windows 10/11 ou Ubuntu 22.04. Le PC fait tourner le « cerveau » du robot : plus il
  est rapide, plus la cartographie et la navigation sont fluides.
- **Un réseau WiFi 2.4 GHz** auquel le robot et le PC peuvent tous deux se connecter. L'ESP32 ne
  peut pas utiliser le 5 GHz.
- **Un câble USB de données** pour l'ESP32. Certains câbles ne transportent que l'alimentation et ne
  fonctionneront pas.
- **Un petit tournevis et une pince à dénuder.**

Aucune expérience en robotique n'est nécessaire.

**Le matériel est facultatif.** Vous pouvez apprendre sans robot physique. Le chapitre 6 fait
tourner un robot simulé dans un monde 3D sur votre PC : vous le pilotez, cartographiez une pièce et
l'envoyez vers des objectifs. Les programmes du chapitre 7 fonctionnent aussi sur le robot simulé.
Il vous suffit d'un PC.

**Combien de temps cela prend.** Si vous avez déjà monté un kit de ce genre, comptez environ une
heure pour chaque étape : l'installation des logiciels, l'assemblage et la mise en service. Pour un
premier montage, prévoyez une journée.

## Organisation du livre

| Chapitre | Ce que vous faites | Vidéo |
|---|---|---|
| 1. Assemblez le robot | Assemblez les pièces mécaniques et électriques | 5 min |
| 2. Installez les logiciels sur un PC Windows | Installez l'Arduino IDE, le firmware, WSL2, Docker et un serveur X | 7 min |
| 3. Téléversez le firmware et mettez le robot en service | Flashez l'ESP32, connectez-le au WiFi et testez les moteurs et le LiDAR | 9 min |
| 4. Cartographiez votre intérieur en pilotant le robot | Pilotez le robot au clavier pour créer votre première carte | 6 min |
| 5. Laissez le robot explorer et rouler en autonomie | Exploration autonome et navigation vers des objectifs | 6 min |
| 6. Entraînez-vous en simulation | La même cartographie et la même navigation dans un simulateur 3D, sans matériel | 10 min |
| 7. Programmez votre robot | Deux programmes Python (se tourner vers l'objet le plus proche, me suivre), puis laissez un assistant IA piloter | |
| 8. Utilisez plutôt un PC Ubuntu | Les chapitres 2 et 3, version Linux | 13 min |
| Annexe A | Ubuntu dans une machine virtuelle sous Windows | 6 min |
| Annexe B | Dépannage et FAQ | |
| Annexe C | Aide-mémoire : commandes, codes de la LED et liens | |
| Annexe D | Impression 3D des pièces en plastique du robot | |

<div class="keep" markdown="1">
Choisissez votre parcours :

- **PC Windows :** chapitres 1 → 2 → 3 → 4 → 5.
- **PC Ubuntu :** chapitres 1 → 8 → 4 → 5.
- **Pas encore de robot ?** Installez les logiciels du PC (chapitre 2 ou 8, sans les parties
  Arduino), puis passez directement aux chapitres 6 et 7.
</div>

Chaque chapitre commence par un lien vers sa vidéo. Les illustrations sont des images tirées de
cette vidéo : si une étape n'est pas claire sur une image, vous pouvez regarder ce passage de la
vidéo.

<div class="page-break"></div>

## Conventions

Les commandes à taper sont présentées ainsi :

```
docker container stop makerspet
```

Les commandes qui commencent par `docker` s'exécutent dans une fenêtre Windows PowerShell (ou un
terminal Ubuntu) ; celles qui commencent par `ros2` s'exécutent dans le terminal Linux du logiciel
du robot, que le chapitre 3 vous apprend à ouvrir.

!!! update "Depuis l'enregistrement de la vidéo"
    Les encadrés comme celui-ci signalent les corrections et les ajouts faits après la publication
    des vidéos. Si le livre et une vidéo ne concordent pas, suivez le livre.

!!! tip
    Les astuces facilitent une étape ou vous évitent une erreur courante.

!!! warning
    Les avertissements protègent votre robot, vos piles ou votre PC. Ne les sautez pas.

## Versions des logiciels

Cette édition a été écrite pour le firmware Kaia.ai 0.8.0 (ROS 2 Iron), le paquet de cartes ESP32
pour Arduino 2.0.17 et l'image Docker `kaiaai/kaiaai:iron`. Une image ROS 2 Jazzy,
`kaiaai/kaiaai:jazzy`, est également disponible ; voir le chapitre 8.

<div class="page-break"></div>

## Open source, et où trouver de l'aide

Tout ce projet est open source. Le logiciel du robot est sous licence Apache 2.0 : n'hésitez pas à
le forker et à le modifier, en conservant simplement une mention de l'origine.

Si vous êtes bloqué, consultez d'abord l'annexe B. Si elle ne couvre pas votre problème, posez votre
question sur le forum d'assistance
[github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions) ou sur le
[serveur Discord de Maker's Pet](https://discord.gg/3y2JKz5T25). Les notes de montage à jour se
trouvent toujours sur
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Bon montage !
