# 1. De robot in elkaar zetten

Video (in het Engels): [How to Create a Self-Driving LiDAR Robot with Arduino, ESP32, ROS2](https://youtu.be/6GtjAB19GP8)
{: .video-link }

Je sluit de motoren aan op het driverboard BDC-30P, zet het chassis in elkaar, plaatst de ESP32, de
batterij en de LiDAR, en verbindt de ESP32 met je computer. Software heb je nog niet nodig. Als je
de stappen kent, duurt het in elkaar zetten ongeveer een uur; trek voor je eerste bouw meer tijd uit.

![De afgebouwde robot: ESP32, N20-motoren en LiDAR.](yt:6GtjAB19GP8@0:05)

!!! note
    De video toont de instructies van februari 2025. De kaders "Sinds de video-opname" voegen latere
    correcties toe uit de handleiding voor ingebruikname en probleemoplossing
    ([makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/)).

## Wat er in de kit zit en welk gereedschap je nodig hebt

Leg alles klaar voordat je begint:

- **Grondplaat** (rond, wit).
- **Afstandsbussen van het board** (4) en **afstandsbussen van de LiDAR** (4).
- **Steunrolhouders** (2), de **steunrol** en zijn **metalen as**.
- **Motorklemmen** (2) en twee **N20-reductiemotoren met encoders**.
- **Wielen** (2) en **banden** (2).
- **Motorkabels** (2): aan het ene eind een stekker, aan het andere losse draden.
- **Driverboard BDC-30P** (open source).
- **Maker's Pet ESP32-E-devkitmodule met 30 pinnen**, compatibel met de originele ESP32 DOIT DevKit v1 met 30 pinnen.
- **LDROBOT LD14P LiDAR** en zijn **adapterkabel**.
- **LiDAR-ring** (de witte ring die de LiDAR draagt).
- **Batterijhouder** voor 6 AA-batterijen.
- **M3-schroeven** van twee soorten: *verzonken* schroeven (platte kop) gaan aan de onderkant van de
  basis; *bolkopschroeven met binnenzeskant* (ronde kop) gaan overal anders.

Gereedschap:

- Een kruiskopschroevendraaier voor de verzonken schroeven en de schroefklemmen (een elektrische is optioneel).
- Een inbussleutel of inbusbit voor de bolkopschroeven.
- Een striptang.
- Een USB-kabel voor de ESP32.

![De kit uitgestald.](yt:6GtjAB19GP8@0:16)

!!! tip "De onderdelen zelf printen"
    De plastic onderdelen zijn open source. Bijlage D noemt de printbestanden en de ene
    slicerinstelling die ertoe doet.

## De motordraden op het board aansluiten

Sluit eerst de schroefklemmen aan, terwijl je het board nog los in je hand hebt.

1. Draai alle draadklemmen van het board helemaal open.

![Draai alle klemmen helemaal open.](frames/open_up_all_terminals.jpg)

2. Strip 8–10 mm isolatie van een motordraad.
3. Buig de blanke draadjes terug over de isolatie. Het dikkere uiteinde klemt beter.
4. Steek de draad erin met de blanke draadjes naar **boven** en draai de schroef vast.

<div class="pair" markdown="1">
![Steek de draad erin met het metaal boven.](yt:6GtjAB19GP8@0:31)
![Draai de schroef van de klem vast.](frames/tighten_the_terminal_screw.jpg)
</div>

5. Sluit de rest op dezelfde manier aan, één motorkabel per motorklemblok. Trek zachtjes aan elke draad om te controleren of hij vastzit.

<div class="keep" markdown="1">
Beide motorklemblokken gebruiken dezelfde volgorde:

| Klem | M2 | M1 | GND | ENCA | ENCB | +Venc |
|---|---|---|---|---|---|---|
| Draadkleur | rood | wit | blauw | groen | geel | zwart |
</div>

!!! note
    Dit zijn de kleuren van de kabels die nu worden meegeleverd. Kabels uit een nieuwe voorraad
    kunnen afwijken; ga in dat geval uit van de pinvolgorde op de stekker en de klemopschriften op
    het board.

![Beide motorkabels aangesloten.](frames/bdc-30p-with-motor-wires-attached-on-both-sides.jpg)

!!! warning
    Een losse schroefklem is de meest voorkomende oorzaak van een motor die "het niet doet", vaak
    omdat het gestripte eind te kort is. Strip bij twijfel langer dan 8–10 mm (zie
    [Tips voor problemen oplossen](#troubleshooting-tips)).

## Het chassis bouwen

### Afstandsbussen

1. Bevestig de vier **afstandsbussen van het board**, de kortere bussen, met **verzonken M3-schroeven** aan de grondplaat. Richt
   het lipje van elke bus zoals afgebeeld: pak de bus en het lipje met de hand vast en draai hem voorzichtig op zijn plaats.

<div class="pair" markdown="1">
![Bevestig de afstandsbussen van het board.](frames/attach_board_posts_process.jpg)
![Alle vier de afstandsbussen van het board op hun plaats.](frames/attach_board_posts_result.jpg)
</div>

2. Bevestig de vier langere **afstandsbussen van de LiDAR** op dezelfde manier, gericht zoals afgebeeld.

<div class="pair" markdown="1">
![Bevestig de afstandsbussen van de LiDAR.](frames/attach_lidar_posts_process.jpg)
![Afstandsbussen van het board en de LiDAR op hun plaats, gericht zoals afgebeeld.](frames/attach_lidar_posts_result.jpg)
</div>

### Steunrol

1. Bevestig de twee **steunrolhouders** aan de achterkant van de basis met **M3-bolkopschroeven met binnenzeskant**, nog een beetje los.

<div class="pair" markdown="1">
![Bevestig de steunrolhouders.](frames/attach_caster_mounts_process.jpg)
![Steunrolhouders op hun plaats.](frames/attach_caster_mounts_result.jpg)
</div>

2. Duw de metalen as door de steunrol.
3. Leg de uiteinden van de as in de twee steunrolhouders.
4. Draai de schroeven van de steunrolhouders vast.
5. Druk de rol tegen de tafel en rol de basis heen en weer tot de rol vrij draait.

<div class="pair" markdown="1">
![Duw de as door de rol.](frames/insert_roller_shaft_process.jpg)
![Leg de uiteinden van de as in de steunrolhouders.](frames/attach_roller_process.jpg)
</div>

<div class="pair" markdown="1">
![Steunrol op zijn plaats, onderaanzicht.](frames/base_with_pcb_lidar_posts_and_roller_view_from_bottom.jpg)
![Draai de schroeven van de steunrolhouders vast.](frames/tighten_caster_screws_process.jpg)
</div>

<div class="pair" markdown="1">
![Rol de basis heen en weer zodat de rol losser draait.](frames/loosen_the_roller_process.jpg)
![Afstandsbussen en steunrol op hun plaats, bovenaanzicht.](frames/base_with_pcb_lidar_posts_and_roller_view_from_top.jpg)
</div>

### Motoren

1. Steek elke motor in zijn klem, met de voorkant gelijk met de klem.
2. Bevestig elke motor met **drie verzonken M3-schroeven** aan de basis, met de assen naar buiten.
3. Draai ze niet te vast; dat kan de plastic basis verbuigen.

<div class="pair" markdown="1">
![Steek de motor in de motorklem.](yt:6GtjAB19GP8@1:42)
![Schroef de motor op de basis; niet te vast.](yt:6GtjAB19GP8@2:05)
</div>

![Beide motoren gemonteerd, assen naar buiten.](yt:6GtjAB19GP8@2:08.5)

<div class="keep" markdown="1">
!!! update "Sinds de video-opname"
    Controleer dat geen enkel lipje van een afstandsbus een motor raakt. Een bus die op een motor
    drukt, kan hem blokkeren, en een geblokkeerde motor kan doorbranden als hij stroom krijgt. Is dat
    zo, draai de bus dan zodat het lipje van de motor af wijst.

![Zorg dat het lipje van de afstandsbus de motor niet raakt.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)
</div>

!!! update "Sinds de video-opname"
    Verbogen plastic, ook de basis, kan tegen de tandwielen of de encoderschijf van de motor
    schuren, de motor laten vastlopen en hem doen doorbranden. Draai de motorschroeven maar net
    stevig aan.

### Wielen

1. Zorg dat elk wiel vrij is van vuil.
2. Druk een band rondom in de groef van elk wiel.

<div class="pair" markdown="1">
![Leg de band om het wiel.](frames/attach_tire_process.jpg)
![Druk de band met je vingers in de groef.](frames/press_tire_in_using_your_fingers.jpg)
</div>

3. Zoek de platte kant op de motoras en de bijpassende platte kant in de naaf van het wiel.

<div class="pair" markdown="1">
![De platte kant op de motoras.](frames/motor_shaft_flat_being_pointed_out.jpg)
![De platte kant in de wielnaaf.](frames/wheel_shaft_pocket_flat_being_pointed_out.jpg)
</div>

4. Lijn de platte kanten uit en druk het wiel met beide handen helemaal op de as.
5. Draai elk wiel met de hand rond om te controleren dat het niet schuurt.

![Druk het wiel met beide handen helemaal op de as. Controleer of het wiel draait.](frames/press_wheel_onto_shaft_fully_with_both_hands.jpg)

!!! update "Sinds de video-opname"
    Gruis of plastic krullen in de tandwielkast kunnen de tandwielen blokkeren en de motor doen
    doorbranden. Daarom maak je de wielen en naven eerst schoon.

## Het board monteren

1. Lijn de stekker van elke motorkabel uit met de connector aan de achterkant van de motor en druk hem er voorzichtig in. Gaat hij er niet in, controleer dan de uitlijning in plaats van te forceren.

<div class="pair" markdown="1">
![Lijn de stekker uit met de aansluiting van de motor.](frames/align_plug_with_the_motors_receptacle.jpg)
![Druk de stekker er voorzichtig in.](frames/press_plug_into_motor_receptable_gently.jpg)
</div>

2. Leid de kabels onder het board door en buig de draden bij de motorstekkers voorzichtig naar beneden.

![Leid de kabels onder het board door. Buig de draden bij de motorstekkers voorzichtig naar beneden.](yt:6GtjAB19GP8@2:50)

3. Bevestig het board met **vier M3-bolkopschroeven met binnenzeskant** op de afstandsbussen.

![Bevestig het board op de afstandsbussen.](frames/attach_board_to_posts_using_screws.jpg)

!!! tip
    Controleer vóór het insteken van elke kabel de connector van de motor: de plastic behuizing kan
    omhoog van de pinnen schuiven. Zie [Tips voor problemen oplossen](#troubleshooting-tips).

## De batterij aansluiten

1. Sluit de draden van de batterijhouder aan op de schroefklem `+BAT`, `GND`, `ExtVmot`: rood op `+BAT`, zwart op `GND`.
2. Controleer de polariteit **voordat** je inschakelt. Verkeerde polariteit brandt het board door.
3. Buig de gestripte aders deze keer **niet** terug; steek ze er recht in.

![Batterijdraden in de schroefklem: rood op +BAT, zwart op GND.](frames/positive_and_negative_battery_wires_attached_to_board_screw_terminals.jpg)


## De ESP32-module plaatsen

Steek de **Maker's Pet ESP32-E-devkitmodule met 30 pinnen** in de voet op het board, met de
USB-connector naar de **schroefklemmen van de batterij**. Controleer dit voordat je hem er helemaal
in drukt: verkeerd om krijgt hij de verkeerde voedingspinnen.

![Plaats de ESP32-module. Controleer de richting.](frames/check_the_module_orientation.jpg)

!!! note
    Ik test en ondersteun de kit met de Maker's Pet ESP32-E, die compatibel is met de originele
    ESP32 DOIT DevKit v1 met 30 pinnen. Klonen van andere makers werken misschien, maar worden niet
    ondersteund.

## De LiDAR voorbereiden

1. Bevestig de **LiDAR-ring** aan de LiDAR met **drie M3-bolkopschroeven met binnenzeskant**, zonder kieren.

<div class="pair" markdown="1">
![Bevestig de LiDAR-ring.](frames/attach_lidar_skirt.jpg)
![Geen kieren tussen ring en LiDAR.](yt:6GtjAB19GP8@3:40.5)
</div>

## Batterijen

1. Zorg dat de aan/uit-schakelaar van het board op **OFF** staat.
2. Doe 6 × AA-batterijen in de houder en zet die op de basis zoals afgebeeld.

<div class="pair" markdown="1">
![Zorg dat de aan/uit-schakelaar op OFF staat.](frames/make_sure_power_switch_is_off.jpg)
![Plaats de batterijhouder.](frames/place_the_battery.jpg)
</div>

!!! update "Sinds de video-opname: ombouw naar 18650-accuhouder"
    De BDC-30P is ontworpen voor **niet-oplaadbare alkalinebatterijen** (6 × AA) en heeft geen
    beveiliging voor oplaadbare cellen, die gevaarlijk kunnen zijn als je er verkeerd mee omgaat.
    **Oplaadbare batterijen gebruik je op eigen risico.**

    Gebruik je toch een houder voor twee 18650-cellen (die past op de basis van 120 mm):

    - Gebruik alleen **beveiligde** cellen (beveiliging tegen kortsluiting, overstroom, overladen en diepontladen), **in serie** geschakeld.
    - Laad de cellen buiten de houder op in je eigen lader.
    - Kies cellen die geschikt zijn voor ongeveer 3 A continu en 5 A piek.
    - Monteer de achterste bussen in de **buitenste reservegaten** van de basis.
    - Monteer de aanslag van de accuhouder achter de accu in de twee reservegaten, met twee verzonken M3-schroeven.
    - Gebruik de **bredere LiDAR-ring** die past bij de nieuwe posities van de achterste bussen.

![De ombouw naar 18650-accuhouder.](https://makerspet.com/wp-content/uploads/2026/04/Mini_with_BDC_30P_18650_battery_holder.webp)

## De LiDAR aansluiten

1. Sluit de draden van de adapterkabel van de LiDAR aan op de `LIDAR`-header van het board:

    | Headerpin | GND | TX | PWM | +5V |
    |---|---|---|---|---|
    | Draadkleur | zwart | geel | rood | groen |

    Kabels uit een nieuwe voorraad kunnen andere kleuren hebben; ga uit van de pinopschriften.

![Sluit de LiDAR-draden aan op het board.](frames/connect_lidar_wires.jpg)

2. Lijn de stekker uit met de connector van de LiDAR en duw hem er voorzichtig in tot hij klikt.
3. Vouw de draden netjes en zet de LiDAR op de robot.

<div class="pair" markdown="1">
![Lijn de stekker uit en duw hem er voorzichtig in tot hij klikt.](frames/align_plug_with_lidar_connector_and_push_plug_in_gently_until_click.jpg)
![Vouw de draden en plaats de LiDAR.](frames/fold_wires_and_place_lidar.jpg)
</div>

Zet de LiDAR pas vast nadat je de firmware hebt geüpload.


## Op je computer aansluiten

Leg de LiDAR voorzichtig opzij op tafel, nog steeds aangesloten op het board, zodat je bij de
USB-connector van de ESP32-E kunt. Verbind de ESP32 met een USB-kabel met je computer. De robot is
klaar om de firmware te uploaden.

![Klaar om de firmware te uploaden!](yt:6GtjAB19GP8@4:32)

!!! tip
    Ziet je computer de ESP32 niet, probeer dan een andere USB-kabel. Sommige leveren alleen stroom.

## Tips voor problemen oplossen {: #troubleshooting-tips }

**Een verbinding in een schroefklem werkt niet.** Meestal is het gestripte eind te kort. Strip het
nog langer dan in de video.

![Strip de draden nog langer dan afgebeeld.](frames/even_longer_than_shown.jpg)

**Een schroef houdt niet in het plastic.** Door te vast aandraaien is de schroefdraad kapot. Duw een
klein houtsplintertje in het gat en draai de schroef er opnieuw in.

![Steek een houtsplintertje in het gat om de schroefdraad te herstellen.](frames/insert_a_splinter_to_fix_thread.jpg)

**De connectorbehuizing van de motor is omhoog geschoven.** De plastic behuizing kan omhoog, van de
pinnen van de connector af schuiven. Druk hem helemaal terug voordat je de kabel insteekt.

![De connectorbehuizing helemaal omhoog geschoven; druk hem terug.](frames/slide_connector_housing_up_fully.jpg)

**De ene motor werkt, de andere niet.** Verwissel de aansluitingen van de twee motoren. Verhuist het
probleem naar de andere kant, dan ligt het aan de motor (of zijn kabel); blijft het, controleer dan
de schroefklemmen aan die kant.

![Verwissel de aansluitingen van de twee motoren.](frames/swap_two_motors_connections.jpg)

**Controleer de groene encoderlampjes.** Met de batterij aan hoort het encoderboardje van elke motor
een groen lampje te tonen. Is er een uit, dan krijgt die encoder geen stroom: controleer de
batterij, de schakelaar en de verbindingen van motor naar kabel en van kabel naar board.

![Controleer de lampjes van de motorencoders.](frames/check_motor_encoder_lights.jpg)

!!! update "Sinds de video-opname: meer motorcontroles uit de handleiding"
    - Geen **lipje van een afstandsbus raakt een motor** (zie *Motoren*).
    - De **aan/uit-schakelaar staat aan**, de batterij is aangesloten en niet bijna leeg. De voedings-LED van de ESP32 hoort te branden.
    - De motordraden zitten in de **juiste schroefklemmen**, geen enkele is gebroken of los.
    - **Geen vuil in de tandwielkast**; dat kan de tandwielen laten vastlopen en de motor doen doorbranden.
    - **Motorschroeven niet te vast aangedraaid**; verbogen plastic kan de tandwielen of de encoderschijf raken.
    - Draai de magneet voorzichtig rond om de motoras te laten draaien. Die hoort vrij te draaien; doet hij dat niet, dan zitten de motor of de tandwielkast misschien vast.
    - Encodersensoren kunnen verbogen raken en het encoderwiel raken. Buig ze voorzichtig terug en controleer dat de encodermagneet vrij draait.
    - Geen kabel schuurt langs de encodermagneet van een motor.

    Controles waarvoor de firmware en ROS2 moeten draaien, zoals een motor die alleen op volle
    snelheid of maar in één richting draait, staan in het hoofdstuk over de ingebruikname.

!!! update "Sinds de video-opname: batterij aangesloten maar geen stroom"
    - Controleer de ON/OFF-schakelaar van het board.
    - Controleer of de batterijdraden in de juiste klemmen zitten en goed contact maken; meet de spanning op de voedingsklem van het board.
    - Controleer de **polariteit**. Verkeerde polariteit brandt het board door.
    - Controleer of de batterijen goed contact maken in de houder (wiebel aan strakke exemplaren) en meet ze elk apart.

Installeer nu de software en upload de firmware.

![De afgebouwde robot. Veel bouwplezier!](frames/the_finished_robot.jpg)
