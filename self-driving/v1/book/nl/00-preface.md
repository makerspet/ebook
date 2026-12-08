# Over dit boek

Deze stapsgewijze handleiding brengt je van een zakje onderdelen naar je eigen LiDAR-robot die je
huis in kaart brengt en zelf naar elk punt rijdt waarop je in de kaart klikt. Je zet hem in elkaar,
brengt je huis in kaart, programmeert hem en laat een AI-assistent hem besturen. Het boek volgt
mijn videocursus van Maker's Pet, voegt de correcties en tips toe die ik na de opnames van bouwers
heb verzameld, en zet alles op één plek die je aan je werkbank kunt lezen.


## Wat je gaat bouwen

De robot is ongeveer 120 mm breed. Een ESP32-microcontroller, geprogrammeerd met de Arduino IDE,
stuurt twee N20-reductiemotoren met encoders aan en leest een draaiende LiDAR-afstandssensor uit.
Via wifi praat de ESP32 met ROS 2, het Robot Operating System, dat op je pc draait. ROS 2 doet het
zware werk: kaarten maken, uitzoeken waar de robot is en een route om obstakels heen plannen.

Als hij klaar is, kan je robot:

- **Je huis helemaal zelf in kaart brengen**, met SLAM en frontier-exploratie
- **Zelf rijden** naar elke plek die je op de kaart kiest, en onderweg obstakels ontwijken
- **Met de hand bestuurd worden** vanaf het toetsenbord van je pc
- **Zijn LiDAR-metingen live tonen** op je scherm
- **In een 3D-simulatie draaien**, waarin hij een virtuele wereld in kaart brengt en erin navigeert
- **Opnieuw geprogrammeerd worden** in Python of C++ om zijn gedrag te veranderen of zijn sensordata te verwerken

![De afgebouwde robot navigeert zelfstandig, naast de live kaart die hij opbouwt.](frames/finished_robot_navigating_on_its_own.jpg)

## Wat je nodig hebt

- **De onderdelen van de robot.** Het bouwpakket *Arduino/ROS2 Self-Driving Robot 120mm Build Pack*
  van Maker's Pet (BLD-120MM-PACK) bevat alles, inclusief het driverboard BDC-30P, een Maker's Pet
  ESP32-E-devkitmodule en een LDROBOT LD14P LiDAR. Heb je een 3D-printer, dan kun je de plastic onderdelen
  zelf printen; de printbestanden staan in bijlage D.
- **Zes AA-alkalinebatterijen.**
- **Een pc** met Windows 10/11 of Ubuntu 22.04. De pc draait het "brein" van de robot, dus hoe
  sneller de pc, hoe soepeler het in kaart brengen en navigeren.
- **Een wifinetwerk op 2.4 GHz** waarmee zowel de robot als de pc verbinding kan maken. De ESP32
  kan geen 5 GHz gebruiken.
- **Een USB-datakabel** voor de ESP32. Sommige kabels leveren alleen stroom en werken niet.
- **Een kleine schroevendraaier en een striptang.**

Ervaring met robotica is niet nodig.

**De hardware is optioneel.** Je kunt ook leren zonder fysieke robot. In hoofdstuk 6 draait een
gesimuleerde robot in een 3D-wereld op je pc: je bestuurt hem, brengt een kamer in kaart en stuurt
hem naar doelen. De programma's uit hoofdstuk 7 werken ook op de gesimuleerde robot. Je hebt alleen
de pc nodig.

**Hoeveel tijd het kost.** Heb je al eens zo'n kit gebouwd, reken dan op ongeveer een uur elk voor
de software-installatie, het in elkaar zetten en de ingebruikname. Trek voor een eerste bouw een
dag uit.

## Hoe dit boek is opgebouwd

| Hoofdstuk | Wat je doet | Video |
|---|---|---|
| 1. De robot in elkaar zetten | De mechanische en elektrische onderdelen samenbouwen | 5 min |
| 2. De software installeren op een Windows-pc | De Arduino IDE, de firmware, WSL2, Docker en een X-server installeren | 7 min |
| 3. De firmware uploaden en de robot in gebruik nemen | De ESP32 flashen, met wifi verbinden en de motoren en de LiDAR testen | 9 min |
| 4. Je huis in kaart brengen door de robot te besturen | De robot met het toetsenbord besturen om je eerste kaart te maken | 6 min |
| 5. De robot zelf laten verkennen en rijden | Autonoom verkennen en naar doelen navigeren | 6 min |
| 6. Oefenen in simulatie | Hetzelfde in kaart brengen en navigeren in een 3D-simulator, zonder hardware | 10 min |
| 7. Je robot programmeren | Twee Python-programma's (draai naar het dichtstbijzijnde object, volg mij), daarna een AI-assistent laten rijden | |
| 8. In plaats daarvan een Ubuntu-pc gebruiken | Hoofdstuk 2 en 3, op de Linux-manier | 13 min |
| Bijlage A | Ubuntu draaien in een virtuele machine op Windows | 6 min |
| Bijlage B | Problemen oplossen en veelgestelde vragen | |
| Bijlage C | Beknopt naslagwerk: commando's, LED-codes en links | |
| Bijlage D | De plastic onderdelen van de robot 3D-printen | |

<div class="keep" markdown="1">
Kies je route:

- **Windows-pc:** hoofdstuk 1 → 2 → 3 → 4 → 5.
- **Ubuntu-pc:** hoofdstuk 1 → 8 → 4 → 5.
- **Nog geen robot?** Installeer de pc-software (hoofdstuk 2 of 8, zonder de Arduino-delen) en ga
  dan meteen door naar hoofdstuk 6 en 7.
</div>

Elk hoofdstuk begint met een link naar de bijbehorende video. De afbeeldingen zijn beelden uit die
video, dus als een stap op een afbeelding niet duidelijk is, kun je dat stuk van de video bekijken.

<div class="page-break"></div>

## Conventies

Commando's die je typt, zien er zo uit:

```
docker container stop makerspet
```

Commando's die met `docker` beginnen, voer je uit in een Windows PowerShell-venster (of een
Ubuntu-terminal); commando's die met `ros2` beginnen, draaien in de Linux-shell van de
robotsoftware. Hoe je die opent, zie je in hoofdstuk 3.

!!! update "Sinds de video-opname"
    Kaders zoals dit markeren correcties en aanvullingen die na het publiceren van de video's zijn
    gemaakt. Als het boek en een video niet overeenkomen, volg dan het boek.

!!! tip
    Tips maken een stap makkelijker of behoeden je voor een veelgemaakte fout.

!!! warning
    Waarschuwingen beschermen je robot, je batterijen of je pc. Sla ze alsjeblieft niet over.

## Softwareversies

Deze editie is geschreven voor Kaia.ai-firmware 0.8.0 (ROS 2 Iron), het ESP32-boardpakket voor
Arduino 2.0.17 en de Docker-image `kaiaai/kaiaai:iron`. Er is ook een ROS 2 Jazzy-image,
`kaiaai/kaiaai:jazzy`; zie hoofdstuk 8.

<div class="page-break"></div>

## Open source, en waar je hulp vindt

Alles in dit project is open source. De robotsoftware valt onder de Apache 2.0-licentie, dus je mag
hem gerust forken en aanpassen; vermeld wel de herkomst.

Kom je vast te zitten, kijk dan eerst in bijlage B. Staat je probleem daar niet in, stel je vraag
dan op het supportforum op
[github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions) of op de
[Discord-server van Maker's Pet](https://discord.gg/3y2JKz5T25). Actuele bouwnotities staan altijd op
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Veel bouwplezier!
