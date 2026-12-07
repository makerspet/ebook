# Annexe D. Imprimez en 3D les pièces du robot

Les pièces en plastique du robot sont open source. Si vous avez une imprimante 3D, vous pouvez les
imprimer au lieu de les acheter. L'électronique, les moteurs et la visserie proviennent toujours du
kit de montage ou de vos propres sources.

## Récupérez les fichiers

Téléchargez les fichiers depuis la section « Download Files for 3D Printing » du guide de montage sur
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Cette page propose
toujours les dernières versions :

- **Fichiers 3MF** de la base, des jupes du LiDAR, des entretoises du LiDAR, des entretoises de la
  carte, du rouleau, des supports du rouleau et de la butée du support d'accus 2S
- **Fichiers 3MF** des roues
- **Fichiers 3MF** des brides du moteur
- Le modèle **Autodesk Fusion 360** complet (`.f3d`), si vous voulez modifier la conception

La base accueille le module de développement Maker's Pet ESP32-E.

## Filament

Imprimez les pièces en **PETG**. Le PLA fonctionne aussi, mais il ramollit à une température bien
plus basse : un robot en PLA laissé au soleil, ou dans une voiture surchauffée, peut se déformer ou
fondre.

## Réglages du slicer

Dans votre slicer, réglez **Seam Position** (position de la jointure) sur **Random** pour le
**rouleau** et les **roues**. Avec une jointure alignée, le rouleau cogne en rythme en roulant et les
roues font légèrement osciller le robot.

## Pièces non imprimées

Dans la liste du kit de montage du chapitre 1, ces éléments ne sont pas imprimés :

- Carte de commande BDC-30P et module de développement Maker's Pet ESP32-E 30 broches
- LiDAR LDROBOT LD14P et son câble adaptateur
- Deux motoréducteurs N20 avec encodeurs, et deux câbles moteur
- Deux pneus et l'axe métallique du rouleau
- Boîtier pour 6 piles AA
- Vis M3 : à tête fraisée et à tête bombée six pans creux

## En option : modification pour accus 18650

La modification 2×18650 utilise deux pièces imprimées du même jeu de fichiers : la **butée du
support d'accus** et la **jupe du LiDAR élargie**. Le chapitre 1 montre comment l'assembler, avec
les avertissements de sécurité propres aux accus rechargeables.
