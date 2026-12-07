# 1. Assemblez le robot

Vidéo (en anglais) : [How to Create a Self-Driving LiDAR Robot with Arduino, ESP32, ROS2](https://youtu.be/6GtjAB19GP8)
{: .video-link }

Vous allez câbler les moteurs sur la carte de commande BDC-30P, assembler le châssis, installer
l'ESP32, les piles et le LiDAR, puis relier l'ESP32 à votre ordinateur. Aucun logiciel n'est encore
nécessaire. Une fois les étapes connues, l'assemblage prend environ une heure ; prévoyez plus pour
un premier montage.

![Le robot terminé : ESP32, moteurs N20 et LiDAR.](yt:6GtjAB19GP8@0:05)

!!! note
    La vidéo montre les instructions de février 2025. Les encadrés « Depuis l'enregistrement de la
    vidéo » ajoutent les corrections apportées ensuite par le guide de mise en service et de
    dépannage ([makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/)).

## Contenu du kit et outils nécessaires

Étalez toutes les pièces avant de commencer :

- **Base** (ronde, blanche).
- **Entretoises de la carte** (4) et **entretoises du LiDAR** (4).
- **Supports du rouleau** (2), le **rouleau** et son **axe métallique**.
- **Brides du moteur** (2) et deux **motoréducteurs N20 avec encodeurs**.
- **Roues** (2) et **pneus** (2).
- **Câbles moteur** (2) : une fiche à un bout, des fils libres à l'autre.
- **Carte de commande BDC-30P** (open source).
- **Module de développement Maker's Pet ESP32-E 30 broches**, compatible avec l'ESP32 DOIT DevKit v1 30 broches d'origine.
- **LiDAR LDROBOT LD14P** et son **câble adaptateur**.
- **Jupe du LiDAR** (l'anneau blanc qui maintient le LiDAR).
- **Boîtier à piles** pour 6 piles AA.
- **Vis M3** de deux sortes : les vis *à tête fraisée* (tête plate) vont sous la base ; les vis
  *à tête bombée six pans creux* (tête arrondie) vont partout ailleurs.

Outils :

- Un tournevis cruciforme pour les vis à tête fraisée et les borniers à vis (un tournevis électrique est facultatif).
- Une clé ou un embout six pans pour les vis à tête bombée.
- Une pince à dénuder.
- Un câble USB pour l'ESP32.

![Le contenu du kit étalé.](yt:6GtjAB19GP8@0:16)

!!! tip "Imprimer les pièces vous-même"
    Les pièces en plastique sont open source. L'annexe D liste les fichiers d'impression et le seul
    réglage du slicer qui compte.

## Branchez les fils des moteurs sur la carte

Câblez d'abord les borniers à vis, pendant que la carte est encore libre dans votre main.

1. Desserrez complètement toutes les vis des borniers de la carte.

![Ouvrez complètement tous les borniers.](frames/open_up_all_terminals.jpg)

2. Dénudez 8 à 10 mm d'isolant sur un fil du moteur.
3. Repliez les brins nus sur l'isolant. Une extrémité plus épaisse tient mieux.
4. Insérez le fil, brins nus vers le **haut**, et serrez la vis.

<div class="pair" markdown="1">
![Insérez le fil, partie métallique au-dessus.](yt:6GtjAB19GP8@0:31)
![Serrez la vis du bornier.](frames/tighten_the_terminal_screw.jpg)
</div>

5. Branchez les autres fils de la même façon, un câble moteur par bornier moteur. Tirez doucement sur chaque fil pour vérifier qu'il tient.

<div class="keep" markdown="1">
Les deux borniers moteur suivent le même ordre :

| Borne | M2 | M1 | GND | ENCA | ENCB | +Venc |
|---|---|---|---|---|---|---|
| Couleur du fil | rouge | blanc | bleu | vert | jaune | noir |
</div>

!!! note
    Ce sont les couleurs des câbles livrés actuellement. Celles des câbles réapprovisionnés peuvent
    différer ; dans ce cas, fiez-vous à l'ordre des broches sur la fiche et aux repères des bornes
    sur la carte.

![Les deux câbles moteur câblés.](frames/bdc-30p-with-motor-wires-attached-on-both-sides.jpg)

!!! warning
    Un bornier à vis mal serré est la cause la plus fréquente d'un moteur qui « ne marche pas »,
    souvent parce que la partie dénudée est trop courte. En cas de doute, dénudez plus de 8 à 10 mm
    (voir [Dépannage](#troubleshooting-tips)).

## Montez le châssis

### Entretoises

1. Fixez les quatre **entretoises de la carte**, les plus courtes, sur la base avec des **vis M3 à tête fraisée**. Orientez
   l'ergot de chaque entretoise comme sur l'image : tenez l'entretoise et son ergot à la main et tournez-la
   délicatement pour la mettre en place.

<div class="pair" markdown="1">
![Fixez les entretoises de la carte.](frames/attach_board_posts_process.jpg)
![Les quatre entretoises de la carte en place.](frames/attach_board_posts_result.jpg)
</div>

2. Fixez de la même façon les quatre **entretoises du LiDAR**, plus longues, orientées comme sur l'image.

<div class="pair" markdown="1">
![Fixez les entretoises du LiDAR.](frames/attach_lidar_posts_process.jpg)
![Entretoises de la carte et du LiDAR en place, orientées comme sur l'image.](frames/attach_lidar_posts_result.jpg)
</div>

### Rouleau

1. Fixez les deux **supports du rouleau** à l'arrière de la base avec des **vis M3 à tête bombée six pans creux**, sans les serrer à fond.

<div class="pair" markdown="1">
![Fixez les supports du rouleau.](frames/attach_caster_mounts_process.jpg)
![Supports du rouleau en place.](frames/attach_caster_mounts_result.jpg)
</div>

2. Enfilez l'axe métallique dans le rouleau.
3. Placez les extrémités de l'axe dans les deux supports.
4. Serrez les vis des supports du rouleau.
5. Appuyez le rouleau sur la table et faites rouler la base d'avant en arrière jusqu'à ce qu'il tourne librement.

<div class="pair" markdown="1">
![Enfilez l'axe dans le rouleau.](frames/insert_roller_shaft_process.jpg)
![Placez les extrémités de l'axe dans les supports du rouleau.](frames/attach_roller_process.jpg)
</div>

<div class="pair" markdown="1">
![Rouleau en place, vue de dessous.](frames/base_with_pcb_lidar_posts_and_roller_view_from_bottom.jpg)
![Serrez les vis des supports du rouleau.](frames/tighten_caster_screws_process.jpg)
</div>

<div class="pair" markdown="1">
![Faites rouler la base pour libérer le rouleau.](frames/loosen_the_roller_process.jpg)
![Entretoises et rouleau en place, vue de dessus.](frames/base_with_pcb_lidar_posts_and_roller_view_from_top.jpg)
</div>

### Moteurs

1. Insérez chaque moteur dans sa bride, face avant au ras de la bride.
2. Fixez chaque moteur sur la base avec **trois vis M3 à tête fraisée**, axes vers l'extérieur.
3. Ne serrez pas trop : cela peut déformer la base en plastique.

<div class="pair" markdown="1">
![Insérez le moteur dans la bride du moteur.](yt:6GtjAB19GP8@1:42)
![Vissez le moteur sur la base, sans trop serrer.](yt:6GtjAB19GP8@2:05)
</div>

![Les deux moteurs montés, axes vers l'extérieur.](yt:6GtjAB19GP8@2:08.5)

<div class="keep" markdown="1">
!!! update "Depuis l'enregistrement de la vidéo"
    Vérifiez qu'aucun ergot d'entretoise de la carte ne touche un moteur. Une entretoise qui appuie
    sur un moteur peut le bloquer, et un moteur bloqué peut griller une fois alimenté. Si c'est le
    cas, tournez l'entretoise pour écarter son ergot.

![Vérifiez que l'ergot de l'entretoise de la carte ne touche pas le moteur.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)
</div>

!!! update "Depuis l'enregistrement de la vidéo"
    Un plastique déformé, y compris la base, peut frotter contre les engrenages ou le disque de
    l'encodeur, bloquer le moteur et le faire griller. Serrez les vis du moteur juste au contact.

### Roues

1. Vérifiez que chaque roue est exempte de débris.
2. Enfoncez un pneu dans la gorge de chaque roue, sur tout le tour.

<div class="pair" markdown="1">
![Mettez le pneu sur la roue.](frames/attach_tire_process.jpg)
![Enfoncez le pneu dans la gorge avec les doigts.](frames/press_tire_in_using_your_fingers.jpg)
</div>

3. Repérez le méplat de l'axe du moteur et le méplat correspondant dans le moyeu de la roue.

<div class="pair" markdown="1">
![Le méplat de l'axe du moteur.](frames/motor_shaft_flat_being_pointed_out.jpg)
![Le méplat dans le moyeu de la roue.](frames/wheel_shaft_pocket_flat_being_pointed_out.jpg)
</div>

4. Alignez les méplats et enfoncez complètement la roue sur l'axe, à deux mains.
5. Faites tourner chaque roue à la main pour vérifier qu'elle ne frotte pas.

![Enfoncez complètement la roue sur l'axe à deux mains. Vérifiez que la roue tourne.](frames/press_wheel_onto_shaft_fully_with_both_hands.jpg)

!!! update "Depuis l'enregistrement de la vidéo"
    Du sable ou des copeaux de plastique dans le réducteur peuvent bloquer les engrenages et faire
    griller le moteur. C'est pourquoi on nettoie d'abord les roues et les moyeux.

## Montez la carte

1. Alignez la fiche de chaque câble moteur avec le connecteur à l'arrière du moteur et enfoncez-la doucement. Si elle ne rentre pas, vérifiez l'alignement au lieu de forcer.

<div class="pair" markdown="1">
![Alignez la fiche avec le connecteur du moteur.](frames/align_plug_with_the_motors_receptacle.jpg)
![Enfoncez doucement la fiche.](frames/press_plug_into_motor_receptable_gently.jpg)
</div>

2. Faites passer les câbles sous la carte et pliez doucement les fils vers le bas au niveau des fiches des moteurs.

![Faites passer les câbles sous la carte. Pliez doucement les fils vers le bas au niveau des fiches des moteurs.](yt:6GtjAB19GP8@2:50)

3. Fixez la carte sur les entretoises avec **quatre vis M3 à tête bombée six pans creux**.

![Fixez la carte sur les entretoises.](frames/attach_board_to_posts_using_screws.jpg)

!!! tip
    Avant de brancher chaque câble, vérifiez le connecteur du moteur : son boîtier en plastique peut
    remonter et sortir de ses broches. Voir [Dépannage](#troubleshooting-tips).

## Branchez le boîtier à piles

1. Branchez les fils du boîtier à piles sur le bornier à vis `+BAT`, `GND`, `ExtVmot` : le rouge sur `+BAT`, le noir sur `GND`.
2. Vérifiez la polarité **avant** la mise sous tension. Une inversion de polarité grillera la carte.
3. Cette fois, **ne** repliez **pas** les conducteurs dénudés ; insérez-les tout droit.

![Fils du boîtier à piles dans le bornier à vis : rouge sur +BAT, noir sur GND.](frames/positive_and_negative_battery_wires_attached_to_board_screw_terminals.jpg)


## Insérez le module ESP32

Enfichez le **module de développement Maker's Pet ESP32-E 30 broches** dans le support de la carte,
son connecteur USB tourné vers les **borniers à vis de la batterie**. Vérifiez avant de l'enfoncer
complètement : à l'envers, il reçoit l'alimentation sur les mauvaises broches.

![Insérez le module ESP32. Vérifiez l'orientation.](frames/check_the_module_orientation.jpg)

!!! note
    Je teste et prends en charge le kit avec le Maker's Pet ESP32-E, compatible avec l'ESP32 DOIT
    DevKit v1 30 broches d'origine. Les clones d'autres fabricants peuvent fonctionner, mais ne sont
    pas pris en charge.

## Préparez le LiDAR

1. Fixez la **jupe du LiDAR** sur le LiDAR avec **trois vis M3 à tête bombée six pans creux**, sans laisser de jeu.

<div class="pair" markdown="1">
![Fixez la jupe du LiDAR.](frames/attach_lidar_skirt.jpg)
![Aucun jeu entre la jupe et le LiDAR.](yt:6GtjAB19GP8@3:40.5)
</div>

## Piles

1. Vérifiez que l'interrupteur marche/arrêt de la carte est sur **OFF**.
2. Placez 6 piles AA dans le boîtier et posez-le sur la base comme sur l'image.

<div class="pair" markdown="1">
![Vérifiez que l'interrupteur marche/arrêt est sur OFF.](frames/make_sure_power_switch_is_off.jpg)
![Posez le boîtier à piles.](frames/place_the_battery.jpg)
</div>

!!! update "Depuis l'enregistrement de la vidéo : support d'accus 18650 rechargeables"
    La BDC-30P est conçue pour des piles **alcalines non rechargeables** (6 × AA) et n'a aucune
    protection pour des accus rechargeables, qui peuvent être dangereux s'ils sont mal manipulés.
    **L'utilisation d'accus rechargeables est à vos risques et périls.**

    Si vous utilisez malgré tout un support d'accus 18650 à 2 éléments (il tient sur la base de 120 mm) :

    - N'utilisez que des accus **protégés** (protection contre les courts-circuits, les surintensités, la surcharge et la décharge profonde), montés **en série**.
    - Chargez les accus hors du support, dans votre propre chargeur.
    - Choisissez des accus prévus pour environ 3 A en continu et 5 A en pointe.
    - Montez les entretoises arrière dans les **trous libres extérieurs** de la base.
    - Montez la butée du support d'accus derrière la batterie, dans les deux trous libres, avec deux vis M3 à tête fraisée.
    - Utilisez la **jupe du LiDAR plus large**, adaptée aux nouvelles positions des entretoises arrière.

![Le support d'accus 18650.](https://makerspet.com/wp-content/uploads/2026/04/Mini_with_BDC_30P_18650_battery_holder.webp)

## Branchez le LiDAR

1. Branchez les fils du câble adaptateur du LiDAR sur le connecteur `LIDAR` de la carte :

    | Broche du connecteur | GND | TX | PWM | +5V |
    |---|---|---|---|---|
    | Couleur du fil | noir | jaune | rouge | vert |

    Les câbles réapprovisionnés peuvent avoir d'autres couleurs ; fiez-vous aux repères des broches.

![Branchez les fils du LiDAR sur la carte.](frames/connect_lidar_wires.jpg)

2. Alignez la fiche avec le connecteur du LiDAR et enfoncez-la doucement jusqu'au clic.
3. Rangez soigneusement les fils et posez le LiDAR sur le robot.

<div class="pair" markdown="1">
![Alignez la fiche et enfoncez-la doucement jusqu'au clic.](frames/align_plug_with_lidar_connector_and_push_plug_in_gently_until_click.jpg)
![Rangez les fils et posez le LiDAR.](frames/fold_wires_and_place_lidar.jpg)
</div>

Ne fixez pas le LiDAR avant d'avoir téléversé le firmware.


## Reliez le robot à votre ordinateur

Posez délicatement le LiDAR à côté, sur la table, toujours branché à la carte, pour accéder au
connecteur USB de l'ESP32-E. Reliez l'ESP32 à votre ordinateur avec un câble USB. Le robot est prêt
pour le téléversement du firmware.

![Prêt pour le téléversement du firmware !](yt:6GtjAB19GP8@4:32)

!!! tip
    Si votre ordinateur ne détecte pas l'ESP32, essayez un autre câble USB. Certains ne transportent
    que l'alimentation.

## Conseils de dépannage {: #troubleshooting-tips }

**Une connexion du bornier à vis ne tient pas.** En général, la partie dénudée est trop courte.
Dénudez encore plus long que dans la vidéo.

![Dénudez les fils encore plus long que sur l'image.](frames/even_longer_than_shown.jpg)

**Une vis ne tient plus dans le plastique.** Un serrage excessif a abîmé le filetage. Enfoncez un
petit éclat de bois dans le trou et revissez la vis.

![Insérez un éclat de bois pour réparer le filetage.](frames/insert_a_splinter_to_fix_thread.jpg)

**Le boîtier du connecteur moteur est remonté.** Le boîtier en plastique peut remonter et sortir des
broches du connecteur. Renfoncez-le complètement avant de brancher le câble.

![Le boîtier du connecteur est complètement remonté ; renfoncez-le.](frames/slide_connector_housing_up_fully.jpg)

**Un moteur fonctionne, l'autre non.** Intervertissez les branchements des deux moteurs. Si le
problème change de côté, c'est le moteur (ou son câble) qui est en cause ; s'il reste du même côté,
vérifiez les borniers à vis de ce côté.

![Intervertissez les branchements des deux moteurs.](frames/swap_two_motors_connections.jpg)

**Vérifiez les voyants verts des encodeurs.** Piles branchées, la carte d'encodeur de chaque moteur
doit afficher un voyant vert. S'il est éteint, cet encodeur n'est pas alimenté : vérifiez les piles,
l'interrupteur et les connexions moteur-câble et câble-carte.

![Vérifiez les voyants des encodeurs des moteurs.](frames/check_motor_encoder_lights.jpg)

!!! update "Depuis l'enregistrement de la vidéo : autres vérifications des moteurs, tirées du guide"
    - Aucun **ergot d'entretoise de la carte ne touche un moteur** (voir *Moteurs*).
    - L'**interrupteur marche/arrêt est sur ON**, les piles sont branchées et pas épuisées. La LED d'alimentation de l'ESP32 doit s'allumer.
    - Les fils des moteurs sont dans les **bons borniers à vis**, aucun n'est cassé ni desserré.
    - **Aucun débris dans le réducteur** ; il peut gripper les engrenages et faire griller le moteur.
    - **Vis des moteurs pas trop serrées** ; un plastique déformé peut accrocher les engrenages ou le disque de l'encodeur.
    - Faites tourner doucement l'aimant pour entraîner l'axe central du moteur. Il doit tourner librement ; sinon, le moteur ou son réducteur est peut-être bloqué.
    - Les capteurs de l'encodeur peuvent se tordre et toucher la roue de l'encodeur. Redressez-les délicatement et vérifiez que l'aimant de l'encodeur tourne librement.
    - Aucun câble ne frotte sur l'aimant de l'encodeur d'un moteur.

    Les vérifications qui nécessitent le firmware et ROS2 en marche, comme un moteur qui ne tourne
    qu'à pleine vitesse ou dans un seul sens, se trouvent au chapitre sur la mise en service.

!!! update "Depuis l'enregistrement de la vidéo : piles branchées mais pas d'alimentation"
    - Vérifiez l'interrupteur ON/OFF de la carte.
    - Vérifiez que les fils des piles sont dans les bonnes bornes et font bon contact ; mesurez la tension au bornier d'alimentation de la carte.
    - Vérifiez la **polarité**. Une inversion de polarité grillera la carte.
    - Vérifiez que les piles font bon contact dans le boîtier (bougez celles qui sont serrées) et mesurez chacune d'elles.

Ensuite, installez les logiciels et téléversez le firmware.

![Le robot terminé. Bon montage !](frames/the_finished_robot.jpg)
