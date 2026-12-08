# 6. Oefenen in simulatie (geen robot nodig)

Video (in het Engels): [Simulate Arduino/ROS2 LiDAR robot using ROS2 Gazebo](https://youtu.be/7RVY4gUWgz4)
{: .video-link }

Begeleidend artikel (in het Engels): [Tutorial: Map, Navigate ROS2 Robot in Simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
{: .video-link }

Dit hoofdstuk kun je op elk moment doen nadat je de pc-software hebt geïnstalleerd, zelfs voordat
je kit binnen is. Een gesimuleerde Maker's Pet Mini-robot rijdt rond in een gesimuleerde woonkamer
in Gazebo, een 3D-robotsimulator. Hij "ziet" met een gesimuleerde LiDAR en draait dezelfde
ROS2-software voor kartering (SLAM) en navigatie (Nav2) als de echte robot. Je gaat:

1. de Docker-container en de Gazebo-simulatie starten,
2. de robot met het toetsenbord besturen,
3. SLAM en Nav2 starten en in RViz zien hoe de kaart ontstaat,
4. de robot naar doelen op de kaart sturen tot de kamer verkend is,
5. de kaart op je pc opslaan.

Als de software geïnstalleerd is, duurt het ongeveer 15 minuten. De video is opgenomen op Windows;
de Ubuntu-commando's uit het begeleidende artikel staan er ook in.

!!! note "Wat je eerst nodig hebt"
    - **Windows-pc:** WSL2, Docker Desktop, de X-server VcXsrv (XLaunch), Windows PowerShell en de
      Docker-image `kaiaai/kaiaai:iron`, geïnstalleerd zoals in hoofdstuk 2.
    - **Ubuntu-pc:** Docker Engine, Terminator en de image `kaiaai/kaiaai:iron`, zoals in
      hoofdstuk 8.
    - Sla in beide gevallen de stappen voor Arduino en de firmware over.
    - Optioneel: [XnView](https://www.xnview.com/) (of een andere viewer voor `.pgm`) om de
      opgeslagen kaart te bekijken.

## Docker, de X-server en PowerShell starten (Windows)

1. Start **Docker Desktop** en wacht tot "Starting the Docker Engine…" klaar is.
2. Controleer op het tabblad **Images** dat `kaiaai/kaiaai` met de tag `iron` in de lijst staat. Zo
   niet, haal hem dan op (pull) zoals in hoofdstuk 2.

![Docker Desktop draait met de image kaiaai/kaiaai:iron.](yt:7RVY4gUWgz4@0:32)

3. Start **XLaunch**. Laat **Multiple windows** staan, zet **Display number** op `0` (niet de
   standaardwaarde `-1`) en rond de wizard af zoals in hoofdstuk 2. De vensters van Gazebo en RViz
   verschijnen op deze X-server.

![Zet in XLaunch het display number op 0.](yt:7RVY4gUWgz4@0:42#crop=0,0,0.36,0.45)

<div class="page-break"></div>

4. Start **Windows PowerShell**.

!!! tip
    Het commando `docker run` hieronder deelt `C:\maps` met de container als `/root/maps`, zodat
    kaarten die je in Docker opslaat op je pc terechtkomen.

## De Docker-container starten

1. Start in PowerShell de container (kopieer het commando uit het begeleidende artikel om typfouten te voorkomen):

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   De prompt verandert in iets als `root@655461ab2cde:/ros_ws#`. Dankzij `--name makerspet` kun je
   later meer terminals in dezelfde container openen.

![De container draait; de prompt begint met root@.](yt:7RVY4gUWgz4@1:36#crop=0.5,0,0.5,0.3)

2. Open nog twee terminals. Ik splits het venster in deelvensters (in Windows Terminal druk je op
   **Alt+Shift+-**); tabbladen of losse vensters werken ook.
3. Ga in elke nieuwe terminal de draaiende container in:

    ```
    docker exec -it makerspet bash
    ```

![Een tweede deelvenster, geopend in dezelfde container met docker exec.](yt:7RVY4gUWgz4@1:58#crop=0.5,0,0.5,0.7)

!!! warning
    Een nieuw deelvenster of tabblad begint in gewone PowerShell (`PS C:\Users\...>`), waar
    ROS2-commando's niet werken. Voer eerst `docker exec -it makerspet bash` uit en controleer dat de
    prompt met `root@` begint. In de video maakte ik die fout zelf.

![Oeps: dit ros2-commando is in PowerShell getypt. Voer eerst docker exec uit.](yt:7RVY4gUWgz4@3:56#crop=0.5,0.25,0.5,0.25)

### Op een Ubuntu-pc

Gebruik in plaats daarvan deze commando's uit het begeleidende artikel (splits Terminator in drie
terminals):

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

```
sudo docker exec -it makerspet bash
```

Kaarten worden opgeslagen in `~/maps`.

## De Gazebo-simulatie starten

1. Start in de eerste containerterminal de gesimuleerde wereld:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Wacht op het Gazebo-venster; de eerste keer starten duurt even. De terminal toont
   `Successfully spawned entity [makerspet_mini]`.

<div class="pair" markdown="1">
![Gazebo start op.](yt:7RVY4gUWgz4@2:08)
![De gesimuleerde woonkamer; de robot is het kleine rode schijfje onderaan.](yt:7RVY4gUWgz4@2:24)
</div>

!!! note
    Negeer de fouten van ALSA / `Could not open playback device`: in Docker is geen geluidskaart.

!!! tip "Rondkijken in Gazebo"
    Met het muiswiel zoom je, met slepen verschuif je het beeld. De grote rode bal is gewoon een
    object; de robot is het kleine rode schijfje met de zwarte LiDAR erop.

## De robot met de hand besturen

1. Start in de tweede containerterminal de besturing op afstand met het toetsenbord:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

2. Het programma toont zijn toetsen:

   - `w` / `x`: lineaire snelheid (vooruit) verhogen / verlagen
   - `a` / `d`: hoeksnelheid (draaien) verhogen / verlagen
   - `s`: rechtdoor blijven rijden (stoppen met draaien)
   - `Space`: noodstop
   - `CAPS`: grote stappen
   - `Ctrl-C`: afsluiten

![teleop_keyboard naast Gazebo; de toetsenhulp rechtsonder.](yt:7RVY4gUWgz4@2:38)

3. Klik in de teleop-terminal en rijd. Elke toetsaanslag verandert de snelheid een beetje. De robot
   houdt die snelheid aan tot je hem verandert; druk op **Space** om te stoppen.

![De robot besturen; elke toetsaanslag toont een nieuwe snelheid.](yt:7RVY4gUWgz4@3:02)

## SLAM en Nav2 starten

Laat Gazebo en teleop draaien.

1. Voer in de derde containerterminal uit:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True
    ```

   `use_sim_time:=true` gebruikt de klok van de simulator; `slam:=True` bouwt een nieuwe kaart op in
   plaats van een opgeslagen kaart te laden.

![Het commando om de navigatie te starten.](yt:7RVY4gUWgz4@4:18#crop=0.5,0.35,0.5,0.15)

2. RViz opent. Met SLAM toont Localization `inactive`; dat is de bedoeling. Op de kaart is wit vrije
   vloer, donkere contouren zijn muren en meubels, grijsgroen is onverkend.

![RViz met de panelen Displays en Navigation 2.](yt:7RVY4gUWgz4@4:32)

!!! tip "De vensters schikken"
    Ik verberg de zijpanelen van RViz met het pijltje aan de linkerrand van de kaart en zet Gazebo
    links, RViz rechts en de terminals eronder. Is RViz te smal, dan verstopt de knop **Nav2 Goal**
    zich achter een `»` op de werkbalk; maak het venster dan breder.

3. Rijd met teleop een stukje rond en zie de kaart groeien.

![Rijden met teleop terwijl SLAM de kaart opbouwt.](yt:7RVY4gUWgz4@5:34)

4. Stop teleop met **Ctrl-C** voordat je de robot zelf laat rijden, anders vechten teleop en Nav2
   om de snelheidscommando's.

![Teleop gestopt met Ctrl-C.](yt:7RVY4gUWgz4@5:50#crop=0.5,0.8,0.5,0.2)

## De robot naar doelen sturen

1. Klik op **Nav2 Goal** in de werkbalk van RViz.

![De knop Nav2 Goal.](yt:7RVY4gUWgz4@5:56#crop=0.43,0,0.57,0.25)

2. Klik met links op de plek waar de robot heen moet en houd ingedrukt.
3. Sleep in de richting waarin hij bij aankomst moet staan. Een groene pijl toont het doel.
4. Laat los.

![Klikken, ingedrukt houden en slepen; de groene pijl is het doel.](yt:7RVY4gUWgz4@6:12#crop=0.43,0,0.57,0.9)

5. Nav2 plant een route (dunne roze lijn) en de robot volgt die. Bij aankomst toont de
   navigatieterminal `Reached the goal!` / `Goal succeeded`.

![Nav2 plant een route en de robot volgt die.](yt:7RVY4gUWgz4@6:46)

6. Blijf doelen instellen, het liefst aan de rand van het verkende (witte) gebied, zodat de LiDAR
   nieuwe delen van de kamer ziet.

<div class="pair" markdown="1">
![Een ver doel in een onverkende hoek.](yt:7RVY4gUWgz4@7:28#crop=0.43,0,0.57,0.9)
![Nav2 plant een route om de meubels heen.](yt:7RVY4gUWgz4@7:32#crop=0.43,0,0.57,0.9)
</div>

!!! tip "Als de robot vastloopt"
    Loopt de teller **Recoveries** in het paneel Navigation 2 op, toon dan het zijpaneel, klik op
    **Cancel** en geef een doel dat dichterbij ligt.

![Een doel annuleren.](yt:7RVY4gUWgz4@7:58#crop=0.43,0,0.57,0.9)

7. Herhaal tot de muren een gesloten contour vormen zonder grijsgroen erbinnen.

![De voltooide kaart.](yt:7RVY4gUWgz4@9:24)

!!! note
    Je kunt de hele kamer ook met de hand in kaart brengen met `teleop_keyboard`; SLAM werkt op
    beide manieren.

## De kaart opslaan

1. Voer in een vrije containerterminal uit:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

![Het commando van de map saver.](yt:7RVY4gUWgz4@9:46#crop=0.5,0.8,0.5,0.2)

2. Wacht op `Map saved successfully`. `map.pgm` (de kaartafbeelding) en `map.yaml` (afmetingen,
   resolutie, oorsprong) komen in `/root/maps`, dat is `C:\maps` op Windows of `~/maps` op Ubuntu.

![Kaart opgeslagen: /root/maps/map.pgm en map.yaml.](yt:7RVY4gUWgz4@9:50#crop=0.5,0.8,0.5,0.2)

3. Open `map.pgm` in XnView om hem te bekijken.

![De opgeslagen kaart in XnView.](frames/living_room_map_viewed_in_xnview.jpg)

## Alles stoppen

1. Sluit RViz. Wordt gevraagd of je `navigation.rviz` wilt opslaan, klik dan op **Discard**, tenzij
   je de indeling bewust wilde veranderen.

![RViz sluiten: klik op Discard.](yt:7RVY4gUWgz4@9:58#crop=0.43,0.3,0.4,0.2)

2. Druk op **Ctrl-C** in de navigatie- en Gazebo-terminal en wacht tot ze gestopt zijn.
3. Typ `exit` in elke containerterminal. Als je de terminal met `docker run` verlaat, stopt de
   container en verwijdert `--rm` hem. Je kaart staat veilig in `C:\maps` (of `~/maps`) op je pc.

![De container verlaten met exit.](yt:7RVY4gUWgz4@10:06#crop=0.5,0.55,0.5,0.45)
