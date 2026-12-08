# 5. De robot zelf laten verkennen en rijden

Video (in het Engels): [Arduino/ROS2 robot self-drives - operation instructions](https://youtu.be/81-9q7QfkHs)
{: .video-link }

Nu rijdt je robot zelf. Eerst verkent hij je huis en bouwt hij een kaart op. Daarna sla je de kaart
op en klik je op een willekeurige plek in RViz; de robot plant een route, rijdt erheen en stuurt om
obstakels heen.

Je robot moet in elkaar gezet en in gebruik genomen zijn, en verbonden met wifi en je pc.
Hoofdstuk 4 helpt: het gebruikt dezelfde Docker-image, terminals en RViz. Trek er ongeveer 30
minuten voor uit, waarvan je het grootste deel de robot ziet verkennen.

![De robot rijdt zelf onder een stoel door; RViz toont de kaart en de geplande route.](yt:RCPUQmvS37Q@0:14)

## Je ruimte voorbereiden

De LiDAR ziet obstakels alleen in één horizontaal vlak, op de hoogte van de sensor; alles wat lager
is, is onzichtbaar. De robot blijft ook steken op dik tapijt en hoge drempels.

1. Haal lage objecten weg, of scherm ze af met karton zodat de LiDAR ze kan zien.
2. Haal dik tapijt en hoge drempels weg of scherm ze af.

![Scherm lage obstakels af met karton, of haal ze weg.](yt:81-9q7QfkHs@0:44)

![Haal dik tapijt weg.](yt:81-9q7QfkHs@0:46)

!!! update "Sinds de video-opname"
    Bereid ook het volgende voor:

    - Scherm objecten die de LiDAR niet kan detecteren af (bijvoorbeeld met karton): zwarte
      (niet-reflecterende), doorzichtige, te lage objecten voor het laservlak, te kleine (zoals
      fijn, open gaas), spiegels en sterk reflecterende objecten, en objecten in fel nabij-infrarood
      licht (zonlicht, gloeilampen).
    - De robot kan niet over dik tapijt of drempels hoger dan ongeveer 5 mm (1/5″) rijden.
    - Houd de omgeving tijdens het in kaart brengen onveranderd; open of sluit bijvoorbeeld geen
      deuren.
    - Ruim op en laat genoeg ruimte tussen obstakels.
    - Scherm schuine hellingen af: die kantelen het laservlak van de LiDAR en verpesten de kaart.

## De robotsoftware starten

Je gebruikt drie commandovensters: een voor de Docker-container en de verbinding met de robot, een
voor kartering en navigatie, en een voor de verkenning en het opslaan van de kaart.

1. Open Windows PowerShell, klik in het venster en druk op **Alt+Shift+-** om het horizontaal te
   splitsen. Herhaal tot je drie deelvensters hebt: boven, midden en onder.

2. Start in het bovenste venster de Docker-image:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   `-v c:\maps:/root/maps` deelt `c:\maps` op je pc met de container, zodat je opgeslagen kaart
   bewaard blijft wanneer de container stopt.

![Start de Docker-image in het bovenste venster.](yt:81-9q7QfkHs@1:16)

!!! tip
    Start eerst de X-server: start **XLaunch** vanaf je bureaublad met display number `0`
    (hoofdstuk 2). Zonder X-server kan RViz zijn venster niet openen.

!!! update "Sinds de video-opname"
    Naast `kaiaai/kaiaai:iron` is er ook een ROS 2 Jazzy-image, `kaiaai/kaiaai:jazzy`. Om die te
    gebruiken, verander je de tag aan het eind van het commando.

3. Ctrl-klik op de hulplink `https://github.com/kaiaai/kaiaai` die de container toont. Elk commando
   uit dit hoofdstuk staat daar onder **Command cheat sheets**, klaar om te kopiëren en te plakken.

![Ctrl-klik op de hulplink om de commandoreferentie te openen.](yt:81-9q7QfkHs@1:24)

4. Open in elk van de andere twee vensters een Bash-shell in de container:

    ```
    docker exec -it makerspet bash
    ```

![Open een Bash-shell in het middelste en onderste venster.](yt:81-9q7QfkHs@1:30)

## Verbinding maken met je robot

1. Start in het bovenste venster de communicatie met je robot:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

![Start de communicatie met de robot in het bovenste venster.](yt:81-9q7QfkHs@1:48)

2. Zet je robot aan en zet hem op de vloer. Zodra hij verbinding heeft met wifi en je pc, toont het
   bovenste venster zijn berichten.

![De robot is verbonden: het bovenste venster toont zijn berichten.](yt:81-9q7QfkHs@2:02)

## De robot laten verkennen en een kaart laten maken

1. Start in het middelste venster kartering, navigatie en visualisatie. `slam:=True` bouwt tijdens
   het navigeren een nieuwe kaart op (SLAM: simultaneous localization and mapping, gelijktijdig
   lokaliseren en in kaart brengen):

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

![Start kartering en navigatie in het middelste venster.](yt:81-9q7QfkHs@2:14)

2. RViz opent met het begin van de kaart en links het paneel **Navigation 2**.

![RViz met het begin van de kaart en het paneel Navigation 2.](yt:81-9q7QfkHs@2:24#crop=0.18,0,0.82,1)

3. Start in het onderste venster de verkenning:

    ```
    ros2 launch explore_lite explore.launch.py
    ```

![Start de verkenning in het onderste venster.](yt:81-9q7QfkHs@2:34)

4. Kijk hoe je robot verkent. De software stuurt hem steeds naar *frontiers*, de grenzen tussen
   bekende en onbekende gebieden, tot er niets meer te verkennen is.

![De kaart groeit terwijl de robot verkent.](yt:81-9q7QfkHs@2:52)

5. Als er geen frontiers meer over zijn, keert de robot terug naar zijn startpunt en meldt het
   onderste venster `All frontiers traversed/tried out, stopping.`

![Verkenning klaar: de kaart is compleet.](yt:81-9q7QfkHs@2:56)

## De kaart opslaan

1. Druk op Ctrl-C in het onderste venster om de verkenning te stoppen.

2. Sla in hetzelfde venster de kaart op:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

3. Zoek naar `Map saved successfully`. De kaart bestaat uit twee bestanden, `/root/maps/map.pgm`
   (de afbeelding) en `/root/maps/map.yaml` (de instellingen), die ook in `c:\maps` op je pc staan.

![De map saver meldt dat het opslaan gelukt is.](yt:81-9q7QfkHs@3:24#crop=0.615,0.52,0.385,0.48)

## De robot naar een bestemming sturen

De navigatie draait nog met je nieuwe kaart, dus je kunt de robot meteen op pad sturen.

1. Klik op **Nav2 Goal** in de werkbalk van RViz.

![Klik op Nav2 Goal.](yt:81-9q7QfkHs@3:24)

2. Klik op de kaart waar de robot heen moet en houd de muisknop ingedrukt.
3. Sleep om de richting in te stellen waarin hij bij aankomst moet staan (de groene pijl).
4. Laat los en kijk hoe je robot zelf rijdt.

<div class="pair" markdown="1">
![Klik op de bestemming en houd ingedrukt.](yt:81-9q7QfkHs@3:26)
![Sleep om de richting in te stellen en laat los.](yt:81-9q7QfkHs@3:28)
</div>

![De robot volgt de geplande route (de dunne lijn) naar het doel.](yt:81-9q7QfkHs@3:30)

5. Probeer nog een paar bestemmingen.

## Zelf rijden met de opgeslagen kaart

De volgende keer sla je het verkennen over en laad je de opgeslagen kaart.

1. Druk op Ctrl-C in het middelste venster om kartering en navigatie te stoppen.

2. Start in het middelste venster de navigatie met je opgeslagen kaart:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml
    ```

![Start de navigatie met de opgeslagen kaart.](yt:81-9q7QfkHs@4:06)

3. RViz toont de opgeslagen kaart. De robot weet nog niet waar hij is, dus het paneel
   **Navigation 2** toont `unknown`.

4. Klik op **2D Pose Estimate** in de werkbalk.

![Klik op 2D Pose Estimate.](yt:81-9q7QfkHs@4:20)

5. Klik op de *huidige* plek van de robot op de kaart, houd ingedrukt, sleep in de richting waarin
   hij staat en laat los.

![Klik op de plek van de robot en sleep zodat de richting overeenkomt.](yt:81-9q7QfkHs@4:28)

6. Er verschijnt een wolk groene pijlen: de schattingen van de robot over zijn positie. De wolk
   wordt kleiner terwijl de robot rijdt en LiDAR-metingen met de kaart vergelijkt. De robot is
   klaar.

![De groene deeltjeswolk toont de geschatte positie.](yt:81-9q7QfkHs@4:32)

7. Stel een bestemming in met **Nav2 Goal**, zoals eerder.

8. Het paneel **Navigation 2** toont of navigatie en lokalisatie `active` zijn, de verwachte
   aankomsttijd (ETA), de resterende afstand, de verstreken tijd en het aantal recoveries.

![Het paneel Navigation 2 toont de navigatiestatus.](yt:81-9q7QfkHs@4:50#crop=0,0.08,0.3,0.5)

<div class="page-break"></div>

## Alles stoppen

1. Druk op Ctrl-C in elk venster.

2. Typ `exit` in het bovenste venster om de Docker-container te stoppen. Die is gestart met `--rm`,
   dus hij wordt verwijderd; je kaart staat veilig in `c:\maps`.

3. Sluit PowerShell.

## Als navigeren mislukt: foutmeldingen "Goal Failed"

**Goal Failed** betekent dat de robot geen veilige route naar je doel vond. Meestal staan obstakels
te dicht op elkaar. De robot wil veel ruimte om zich heen: loopt de route te dicht langs een
obstakel, zelfs zonder het te raken, dan weigert de robot te rijden.

Zo los je het op:

- Maak een schone kaart. Is hij scheef of rommelig, breng de ruimte dan opnieuw in kaart en rijd
  langzaam.
- Haal obstakels weg.
- Laat genoeg ruimte tussen de obstakels die overblijven.

![Een mooie, schone kaart.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

!!! warning
    Navigeren mislukt ook als je pc te traag is. Let op fouten zoals
    `Transform data too old when converting from odom to map`: het verwerken van de odometrie duurde
    te lang. Sluit andere zware programma's of gebruik een snellere pc.

## Navigatie afstellen

Om kartering en navigatie af te stellen, bewerk je `navigation.yaml`. In de container staat het hier:

```
/ros_ws/src/makerspet_mini/config/navigation.yaml
```

Afstellen vraagt om experimenteren; zoek naar "ROS2 Nav2 tuning" voor tutorials. De instellingen
die je het vaakst zult aanpassen:

- **Snelheid.** De Nav2-controller, niet teleop, bepaalt de autonome snelheid. In
  `controller_server`, onder `FollowPath`:
  - `max_vel_x`: hoogste snelheid vooruit in m/s (standaard 0.22). Verhoog hem geleidelijk,
    bijvoorbeeld naar 0.30, en zet `max_speed_xy` op dezelfde waarde.
  - `max_vel_theta`: hoogste draaisnelheid in rad/s (standaard 1.0).
  - `acc_lim_x` en `acc_lim_theta`: optioneel, om sneller op doelsnelheid te komen.
- **Inflation radius.** Hoe ver de robot van obstakels blijft. Groter is veiliger, maar geeft in
  krappe ruimtes vaker "Goal Failed"-fouten.

!!! warning
    Houd `max_vel_x` ruim onder 0.4 m/s, de mechanische grens van de aandrijving (motor van 200 RPM,
    teruggeschaald naar 90%). Een hogere snelheid geeft de planner ook minder tijd om te reageren,
    dus verhoog waarden in kleine stappen en test elke wijziging.

Start de navigatie opnieuw (Ctrl-C en dan opnieuw starten) om wijzigingen toe te passen. De
`--rm`-container verliest je aanpassingen als hij stopt; wil je ze bewaren, commit hem dan naar je
image vanuit een Windows-commandovenster voordat je afsluit:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

!!! tip
    Betere waarden gevonden dan de standaardwaarden in `navigation.yaml`? Deel ze alsjeblieft op het
    supportforum van Maker's Pet.

!!! note "Meer dan één robot gebruiken"
    Start per robot één Docker-container, elk met een eigen `--name` en een eigen UDP-poort op de
    host, en laat de wifi-configuratie van elke robot naar zijn eigen poort wijzen. Bijvoorbeeld
    (overige opties zoals hierboven):

    ```
    docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
    docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
    ```

    Open daarna een shell met `docker exec -it makerspet1 bash` of `docker exec -it makerspet2 bash`.
