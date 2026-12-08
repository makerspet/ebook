# 4. Je huis in kaart brengen door de robot te besturen

Video (in het Engels): [Map your room Step by Step using Arduino/ROS2 self-driving robot](https://youtu.be/7uo4BGxWHCA)
{: .video-link }

In dit hoofdstuk bestuur je de robot vanaf het toetsenbord van je pc door je huis, terwijl ROS2 uit
de LiDAR-scans een kaart opbouwt. Daarna sla je de kaart op je pc op. In het volgende hoofdstuk
gebruikt de robot deze kaart om zelf te rijden.

Je hebt de robot nodig, in elkaar gezet, geflasht en verbonden (hoofdstukken 1–3), plus Docker
Desktop, VcXsrv en PowerShell op je Windows-pc. Een of twee kamers in kaart brengen duurt ongeveer
15–30 minuten.

![De robot brengt kamers in kaart met zijn LiDAR en rijdt daarna zelf met die kaart.](yt:7uo4BGxWHCA@0:05)

## Je ruimte voorbereiden

Een LiDAR ziet één dun horizontaal plakje op de hoogte van zijn laser, dus sommige dingen zijn voor
hem onzichtbaar.

!!! update "Sinds de video-opname"
    - Scherm objecten die de LiDAR niet kan detecteren af, bijvoorbeeld met karton: zwarte
      (niet-reflecterende), doorzichtige, te lage objecten die het laservlak niet halen, heel dunne
      of open objecten (fijn gaas), objecten die fel door nabij-infrarood licht worden beschenen
      (zonlicht, gloeilampen), en spiegels of sterk reflecterende objecten.
    - De robot kan niet over dik tapijt of drempels hoger dan ongeveer 5 mm (1/5″) rijden.
    - Houd de omgeving tijdens het in kaart brengen onveranderd; open of sluit bijvoorbeeld geen
      deuren.
    - Ruim op en laat genoeg ruimte tussen obstakels.
    - Scherm schuine hellingen af. Een helling kantelt het laservlak en bederft de kaart.

## De robotsoftware starten

1. Controleer of Docker Desktop draait.

2. Start de X-server, die RViz nodig heeft om zijn venster te openen: start XLaunch, laat
   **Multiple windows** staan, zet **Display number** op `0`, klik bij de rest op **Next** en
   daarna op **Finish**. Het pictogram verschijnt in het systeemvak.

    ![Zet in XLaunch het Display number op nul.](yt:7uo4BGxWHCA@0:50#crop=0.05,0,0.9,0.62)

3. Start Windows PowerShell.
4. Klik in het PowerShell-venster en druk op **Alt+Shift+-** om het horizontaal te splitsen. Herhaal
   tot je drie deelvensters hebt: boven, midden en onder.

5. Start in het **bovenste** venster de robotsoftware:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Vergeleken met hoofdstuk 3 komt er `-v c:\maps:/root/maps` bij, dat `C:\maps` op Windows deelt
    met `/root/maps` (`~/maps`) in de container. Zonder deze optie zou `--rm` je kaart wissen
    wanneer de container stopt.

    ![Start de Docker-image met de gedeelde maps-map.](yt:7uo4BGxWHCA@1:23)

6. Open in het **middelste** en **onderste** venster shells in dezelfde container:

    ```
    docker exec -it makerspet bash
    ```

    Elk venster toont een prompt `root@...:/ros_ws#`.

    ![Open nog twee shells met docker exec.](yt:7uo4BGxWHCA@1:30)

7. Klik op `https://github.com/kaiaai/kaiaai` in het opstartbericht en scrol naar
   **Command cheat sheets** › **Operate a physical robot** om commando's te kopiëren en te plakken.

    ![Het spiekbriefje voor een fysieke robot.](yt:7uo4BGxWHCA@1:44#crop=0,0,0.42,1)

## De robot in gebruik nemen

1. Start in het **bovenste** venster ROS2 en de micro-ROS-agent waarmee de robot verbinding maakt:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

    ![Start ROS2 en micro-ROS in het bovenste venster.](yt:7uo4BGxWHCA@1:52)

2. Zet de robot aan en zet hem op de vloer.

    <div class="pair" markdown="1">
    ![Zet de aan/uit-schakelaar aan.](yt:7uo4BGxWHCA@1:58)
    ![Zet de robot op de vloer.](yt:7uo4BGxWHCA@2:02)
    </div>

3. Zodra de robot verbinding maakt, toont het bovenste venster zijn berichten, waaronder het
   LiDAR-model.

    ![De robot is verbonden.](yt:7uo4BGxWHCA@2:07#crop=0.59,0,0.41,0.28)

!!! note
    Af en toe een regel `message(s) lost` of `RESULT_CRC_ERROR` is normaal via wifi. Houd ze
    zeldzaam door de robot een sterk wifisignaal te geven en het netwerk rustig te houden zolang de
    robot draait: stream bijvoorbeeld geen video op een andere pc of telefoon op hetzelfde
    wifinetwerk.

## Teleoperatie en kartering starten

1. Start in het **onderste** venster de besturing op afstand met het toetsenbord:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

    ![Start de teleoperatie in het onderste venster.](yt:7uo4BGxWHCA@2:15)

2. Start in het **middelste** venster Nav2 met SLAM (simultaneous localization and mapping:
   gelijktijdig lokaliseren en in kaart brengen) en RViz:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

    ![Start de kartering in het middelste venster.](yt:7uo4BGxWHCA@2:27)

3. Na een paar seconden opent RViz en zie je de kaart ontstaan.

    ![De kaart begint zich rond de robot te vormen.](yt:7uo4BGxWHCA@2:38)

!!! note
    De commandoreferentie noemt onder "Create a map while driving manually" ook
    `ros2 launch kaiaai_bringup cartographer.launch.py`. De video gebruikt
    `navigation.launch.py slam:=True`.

## Rondrijden en je ruimte in kaart brengen

1. Klik in het **onderste** venster, zodat dat je toetsaanslagen ontvangt.
2. Bestuur de robot:

    | Toets | Actie |
    |---|---|
    | `w` / `x` | lineaire snelheid (vooruit) verhogen / verlagen |
    | `a` / `d` | hoeksnelheid (draaien) verhogen / verlagen |
    | `s` | rechtdoor blijven rijden |
    | `CAPS` | grote stap |
    | `Space` | noodstop |
    | `CTRL-C` | afsluiten |

    De toetsen veranderen de snelheid in stappen; de robot blijft rijden tot je die verandert of op
    `Space` drukt.

    ![De toetsen voor de besturing op afstand.](yt:7uo4BGxWHCA@2:30#crop=0.59,0.52,0.41,0.38)

3. Rijd zo langzaam mogelijk. De video gebruikt 0.05 m/s en 0.2 rad/s, een of twee toetsaanslagen
   vanuit stilstand.

    ![Rijd langzaam voor een betere kaart.](yt:7uo4BGxWHCA@2:53)

4. Bezoek elke kamer, volg de muren en rijd om meubels heen, tot de kaart geen gaten meer heeft.

    ![De kaart groeit terwijl de robot verkent (16× versneld).](yt:7uo4BGxWHCA@3:10)

!!! update "Sinds de video-opname"
    **Kaart scheef of vervormd?** Rijd en draai langzaam; snelle bewegingen maken SLAM flink scheef.
    Controleer de sensoren met `ros2 launch kaiaai_bringup monitor_robot.launch.py` en begin met een
    eenvoudige kamer (één obstakel in het midden).

    **Vervormt de kaart of drijft de robot ervan af?** Waarschijnlijk komt de wielsnelheid niet
    overeen met het commando, meestal door een verkeerde encoder-PPR (pulsen per omwenteling) in
    `config.yaml`. Lees die uit met `ros2 param get /pet motor.encoder.ppr`. Om hem te meten tel je
    de encoderticks over één wielomwenteling en deel je door 4 (de firmware vermenigvuldigt de PPR
    met 4 voor de kwadratuurflanken). Stel de juiste PPR en een haalbaar Max RPM in en upload daarna
    de sketchdata opnieuw.

    **Schuift de scan zijwaarts als je rechtdoor rijdt?** Als draaien er goed uitziet en de
    odometrie gekalibreerd is, is de LiDAR gedraaid gemonteerd ten opzichte van zijn URDF-frame.
    Tel de yaw-afwijking op bij de rpy van de laser joint; voor een LiDAR die 180° gedraaid zit,
    tel je 3.14 rad op.

## Je kaart opslaan en alles stoppen

1. Klik in het **onderste** venster en druk op **Ctrl+C** om de teleoperatie te stoppen.

2. Sla in hetzelfde venster de kaart op:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

    Dit schrijft `map.pgm` (de afbeelding) en `map.yaml` (resolutie en oorsprong) naar `C:\maps`.
    Wacht op `Map saved successfully`.

    ![Sla de kaart op.](yt:7uo4BGxWHCA@4:23.5)

    ![Kaart opgeslagen.](yt:7uo4BGxWHCA@4:25#crop=0.59,0.52,0.41,0.48)

3. Druk op **Ctrl+C** in het middelste en bovenste venster en wacht tot de processen zijn gestopt.

    ![Stop alle taken met Ctrl+C.](yt:7uo4BGxWHCA@4:30)

4. Typ `exit` in elke shell en sluit PowerShell.
5. Zet de robot uit.

!!! update "Sinds de video-opname"
    `--rm` gooit wijzigingen in de container weg (je kaart staat veilig in `C:\maps`). Wil je
    andere wijzigingen bewaren, zoals bewerkte configuratiebestanden, commit de draaiende container
    dan vanuit een ander PowerShell-venster *voordat* je hem afsluit:

    ```
    docker container commit makerspet kaiaai/kaiaai:iron
    ```

    Commit of publiceer geen image met geheimen zoals je wifi-inloggegevens.

## Je kaart bekijken

1. Open Verkenner en typ `C:\maps` in de adresbalk.

    ![Ga in Verkenner naar C:\maps.](yt:7uo4BGxWHCA@4:58#crop=0,0.33,1,0.67)

    ![map.pgm en map.yaml.](yt:7uo4BGxWHCA@5:03#crop=0,0.33,1,0.45)

2. Open `map.pgm` in een viewer die PGM aankan: GIMP voor Windows (https://www.gimp.org/downloads/),
   zoals in de video, of het lichtere XnView. Wit is vrije ruimte, zwart zijn obstakels, grijs is
   onverkend.

    ![De kaart in GIMP.](yt:7uo4BGxWHCA@5:12)

3. Staat de kaart gedraaid, gebruik dan in GIMP **View › Flip & Rotate › Rotate 90°
   counter-clockwise** (of wat past).
   Dit draait de weergave, niet het bestand.

    ![Draai de weergave in GIMP.](yt:7uo4BGxWHCA@5:18)

!!! tip
    Bewerk `map.pgm` niet en sla hem niet opnieuw op. De robot gebruikt hem, samen met `map.yaml`,
    in het volgende hoofdstuk.

Een schone kaart heeft rechte muren, gesloten contouren en weinig losse puntjes. Is die van jou veel
rommeliger, ruim dan op, rijd langzamer en breng de ruimte opnieuw in kaart.

![Een schone kaart.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Volgende stap: laat de robot zelf rijden met deze kaart.
