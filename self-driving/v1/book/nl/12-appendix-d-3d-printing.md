# Bijlage D. De robotonderdelen 3D-printen

De plastic onderdelen van de robot zijn open source. Heb je een 3D-printer, dan kun je ze printen in
plaats van ze te kopen. De elektronica, de motoren en het bevestigingsmateriaal komen nog steeds uit
het bouwpakket of uit je eigen bronnen.

## De bestanden downloaden

Download de bestanden uit de sectie "Download Files for 3D Printing" van de bouwhandleiding op
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Die pagina heeft
altijd de nieuwste versies:

- **3MF-bestanden** voor de basis, de LiDAR-ringen, de afstandsbussen van de LiDAR en van het board,
  de steunrol, de steunrolhouders en de aanslag van de 2S-accuhouder
- **3MF-bestanden** voor de wielen
- **3MF-bestanden** voor de motorklemmen
- Het volledige **Autodesk Fusion 360**-model (`.f3d`), als je het ontwerp wilt aanpassen

De basis is gemaakt voor de ESP32-E-devkitmodule van Maker's Pet.

## Filament

Print de onderdelen in **PETG**. PLA werkt ook, maar wordt al bij een veel lagere temperatuur zacht:
een PLA-robot die in de zon of in een hete auto blijft liggen, kan vervormen of smelten.

## Slicerinstellingen

Zet in je slicer **Seam Position** (naadpositie) op **Random** voor de **steunrol** en de
**wielen**. Met een uitgelijnde naad tikt de steunrol ritmisch tijdens het rollen en laten de wielen
de robot een beetje wiebelen.

## Onderdelen die je niet print

Uit de lijst van het bouwpakket in hoofdstuk 1 worden deze niet geprint:

- Driverboard BDC-30P en ESP32-E-devkitmodule met 30 pinnen van Maker's Pet
- LDROBOT LD14P LiDAR en de bijbehorende adapterkabel
- Twee N20-reductiemotoren met encoders, en twee motorkabels
- Twee banden en de metalen as van de rol
- Batterijhouder voor 6 AA-batterijen
- M3-schroeven: verzonken en bolkop met binnenzeskant

## Optioneel: ombouw naar 18650-accuhouder

De 2×18650-ombouw gebruikt twee geprinte onderdelen uit dezelfde set bestanden: de **aanslag van de
accuhouder** en de **bredere LiDAR-ring**. Hoofdstuk 1 laat zien hoe je hem monteert, met de
veiligheidswaarschuwingen voor oplaadbare cellen.
