# 6. Trénujte v simulaci (bez robota)

Video (v angličtině): [Simulate Arduino/ROS2 LiDAR robot using ROS2 Gazebo](https://youtu.be/7RVY4gUWgz4)
{: .video-link }

Doprovodný článek (v angličtině): [Tutorial: Map, Navigate ROS2 Robot in Simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
{: .video-link }

Tuto kapitolu můžete projít kdykoli po instalaci softwaru na PC, ještě než vám stavebnice dorazí.
Simulovaný robot Maker's Pet Mini jezdí po simulovaném obývacím pokoji v Gazebu, 3D simulátoru
robotů. „Vidí“ simulovaným LiDARem a běží na něm stejný software ROS2 pro mapování (SLAM)
a navigaci (Nav2) jako na skutečném robotovi. Postupně:

1. spustíte kontejner Dockeru a simulaci v Gazebu,
2. budete řídit robota z klávesnice,
3. spustíte SLAM a Nav2 a budete sledovat, jak v RVizu vzniká mapa,
4. budete posílat robota k cílům v mapě, dokud nebude místnost prozkoumaná,
5. uložíte mapu do svého PC.

S nainstalovaným softwarem to zabere asi 15 minut. Video je natočené ve Windows; uvádím i příkazy
pro Ubuntu z doprovodného článku.

!!! note "Co budete potřebovat"
    - **PC s Windows:** WSL2, Docker Desktop, X server VcXsrv (XLaunch), Windows PowerShell
      a obraz Dockeru `kaiaai/kaiaai:iron`, nainstalované podle kapitoly 2.
    - **PC s Ubuntu:** Docker Engine, Terminator a obraz `kaiaai/kaiaai:iron` podle kapitoly 8.
    - V obou případech přeskočte kroky s Arduinem a firmwarem.
    - Volitelně: [XnView](https://www.xnview.com/) (nebo jakýkoli prohlížeč `.pgm`) pro prohlédnutí
      uložené mapy.

## Spusťte Docker, X server a PowerShell (Windows)

1. Spusťte **Docker Desktop** a počkejte, až dokončí „Starting the Docker Engine…“.
2. Na kartě **Images** ověřte, že je v seznamu `kaiaai/kaiaai` s tagem `iron`. Pokud ne, stáhněte
   ho podle kapitoly 2.

![Docker Desktop běží s obrazem kaiaai/kaiaai:iron.](yt:7RVY4gUWgz4@0:32)

3. Spusťte **XLaunch**. Ponechte **Multiple windows**, nastavte **Display number** na `0` (ne na
   výchozí `-1`) a dokončete průvodce jako v kapitole 2. Okna Gazeba a RVizu se zobrazí na tomto
   X serveru.

![V XLaunch nastavte číslo displeje na 0.](yt:7RVY4gUWgz4@0:42#crop=0,0,0.36,0.45)

<div class="page-break"></div>

4. Spusťte **Windows PowerShell**.

!!! tip
    Níže uvedený příkaz `docker run` sdílí `C:\maps` s kontejnerem jako `/root/maps`, takže mapy
    uložené v Dockeru skončí na vašem PC.

## Spusťte kontejner Dockeru

1. V PowerShellu spusťte kontejner (abyste se vyhnuli překlepům, zkopírujte příkaz z doprovodného
   článku):

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   Výzva se změní na něco jako `root@655461ab2cde:/ros_ws#`. Díky `--name makerspet` můžete
   později otevřít další terminály ve stejném kontejneru.

![Kontejner běží; výzva začíná root@.](yt:7RVY4gUWgz4@1:36#crop=0.5,0,0.5,0.3)

2. Otevřete další dva terminály. Já si okno rozděluji na panely (ve Windows Terminalu stiskněte
   **Alt+Shift+-**); fungují i karty nebo samostatná okna.
3. V každém z nich vstupte do běžícího kontejneru:

    ```
    docker exec -it makerspet bash
    ```

![Druhý panel otevřený ve stejném kontejneru příkazem docker exec.](yt:7RVY4gUWgz4@1:58#crop=0.5,0,0.5,0.7)

!!! warning
    Nový panel nebo karta začíná v obyčejném PowerShellu (`PS C:\Users\...>`), kde příkazy ROS2
    nefungují. Nejprve spusťte `docker exec -it makerspet bash` a ověřte, že výzva začíná
    `root@`. Ve videu jsem tuhle chybu udělal.

![Jejda: tento příkaz ros2 je zadaný do PowerShellu. Nejprve spusťte docker exec.](yt:7RVY4gUWgz4@3:56#crop=0.5,0.25,0.5,0.25)

### Na PC s Ubuntu

Použijte místo toho tyto příkazy z doprovodného článku (Terminator rozdělte na tři terminály):

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

```
sudo docker exec -it makerspet bash
```

Mapy se ukládají do `~/maps`.

## Spusťte simulaci v Gazebu

1. V prvním terminálu kontejneru spusťte simulovaný svět:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Počkejte na okno Gazeba; první spuštění chvíli trvá. Terminál vypíše
   `Successfully spawned entity [makerspet_mini]`.

<div class="pair" markdown="1">
![Gazebo se spouští.](yt:7RVY4gUWgz4@2:08)
![Simulovaný obývací pokoj; robot je malý červený disk dole.](yt:7RVY4gUWgz4@2:24)
</div>

!!! note
    Chyby ALSA / `Could not open playback device` ignorujte: v Dockeru není zvuková karta.

!!! tip "Pohyb v Gazebu"
    Kolečko myši přibližuje, tažení posouvá pohled. Velký červený míč je jen předmět; robot je malý
    červený disk s černým LiDARem nahoře.

## Řiďte robota ručně

1. Ve druhém terminálu kontejneru spusťte dálkové ovládání z klávesnice:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

2. Vypíše své klávesy:

   - `w` / `x`: zvýšit / snížit lineární rychlost (vpřed)
   - `a` / `d`: zvýšit / snížit úhlovou rychlost (otáčení)
   - `s`: jet rovně (přestat zatáčet)
   - `Space`: okamžité zastavení
   - `CAPS`: velké kroky
   - `Ctrl-C`: ukončit

![teleop_keyboard vedle Gazeba; nápověda kláves vpravo dole.](yt:7RVY4gUWgz4@2:38)

3. Klikněte do terminálu s dálkovým ovládáním a jezděte. Každý stisk klávesy trochu změní rychlost.
   Robot si tuto rychlost drží, dokud ji nezměníte; zastavíte ho klávesou **Space**.

![Řízení robota; každý stisk klávesy vypíše novou rychlost.](yt:7RVY4gUWgz4@3:02)

## Spusťte SLAM a Nav2

Gazebo a dálkové ovládání nechte běžet.

1. Ve třetím terminálu kontejneru spusťte:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True
    ```

   `use_sim_time:=true` používá hodiny simulátoru; `slam:=True` staví novou mapu místo načtení
   uložené.

![Příkaz pro spuštění navigace.](yt:7RVY4gUWgz4@4:18#crop=0.5,0.35,0.5,0.15)

2. Otevře se RViz. Se SLAM ukazuje Localization `inactive`; to je v pořádku. V mapě je bílá volná
   podlaha, tmavé obrysy jsou stěny a nábytek, šedozelená je neprozkoumaná oblast.

![RViz s panely Displays a Navigation 2.](yt:7RVY4gUWgz4@4:32)

!!! tip "Uspořádání oken"
    Boční panely RVizu skrývám malou šipkou na levém okraji mapy a dávám Gazebo vlevo, RViz vpravo
    a terminály dolů. Když je RViz příliš úzký, tlačítko **Nav2 Goal** se schová za `»` v panelu
    nástrojů; okno rozšiřte.

3. Trochu se projeďte s dálkovým ovládáním a sledujte, jak mapa roste.

![Jízda s dálkovým ovládáním, zatímco SLAM staví mapu.](yt:7RVY4gUWgz4@5:34)

4. Než necháte robota jet samostatně, ukončete dálkové ovládání klávesami **Ctrl-C**, jinak se
   teleop a Nav2 budou přetahovat o příkazy rychlosti.

![Dálkové ovládání ukončené klávesami Ctrl-C.](yt:7RVY4gUWgz4@5:50#crop=0.5,0.8,0.5,0.2)

## Posílejte robota k cílům

1. Klikněte na **Nav2 Goal** v panelu nástrojů RVizu.

![Tlačítko Nav2 Goal.](yt:7RVY4gUWgz4@5:56#crop=0.43,0,0.57,0.25)

2. Klikněte levým tlačítkem tam, kam má robot dojet, a držte ho.
3. Táhněte směrem, kterým má být robot po příjezdu natočený. Cíl ukazuje zelená šipka.
4. Pusťte tlačítko.

![Klikněte, držte a táhněte; zelená šipka je cíl.](yt:7RVY4gUWgz4@6:12#crop=0.43,0,0.57,0.9)

5. Nav2 naplánuje cestu (tenká růžová čára) a robot po ní jede. Po příjezdu terminál navigace
   vypíše `Reached the goal!` / `Goal succeeded`.

![Nav2 naplánuje cestu a robot po ní jede.](yt:7RVY4gUWgz4@6:46)

6. Zadávejte další cíle, nejlépe na okraji prozkoumané (bílé) oblasti, aby LiDAR viděl nové části
   místnosti.

<div class="pair" markdown="1">
![Vzdálený cíl v neprozkoumaném rohu.](yt:7RVY4gUWgz4@7:28#crop=0.43,0,0.57,0.9)
![Nav2 plánuje cestu kolem nábytku.](yt:7RVY4gUWgz4@7:32#crop=0.43,0,0.57,0.9)
</div>

!!! tip "Když robot uvízne"
    Pokud počítadlo **Recoveries** v panelu Navigation 2 roste, zobrazte boční panel, klikněte na
    **Cancel** a zadejte bližší cíl.

![Zrušení cíle.](yt:7RVY4gUWgz4@7:58#crop=0.43,0,0.57,0.9)

7. Opakujte, dokud stěny nevytvoří uzavřený obrys, uvnitř kterého nezbude nic šedozeleného.

![Hotová mapa.](yt:7RVY4gUWgz4@9:24)

!!! note
    Celou místnost můžete zmapovat i ručně pomocí `teleop_keyboard`; SLAM funguje v obou případech.

## Uložte mapu

1. Ve volném terminálu kontejneru spusťte:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

![Příkaz pro uložení mapy.](yt:7RVY4gUWgz4@9:46#crop=0.5,0.8,0.5,0.2)

2. Počkejte na `Map saved successfully`. Soubory `map.pgm` (obrázek mapy) a `map.yaml` (velikost,
   rozlišení, počátek) se uloží do `/root/maps`, což je `C:\maps` ve Windows nebo `~/maps`
   v Ubuntu.

![Mapa uložena: /root/maps/map.pgm a map.yaml.](yt:7RVY4gUWgz4@9:50#crop=0.5,0.8,0.5,0.2)

3. Otevřete `map.pgm` v XnView a prohlédněte si mapu.

![Uložená mapa v XnView.](frames/living_room_map_viewed_in_xnview.jpg)

## Ukončete vše

1. Zavřete RViz. Když se zeptá na uložení `navigation.rviz`, klikněte na **Discard**, pokud jste
   rozložení nechtěli změnit.

![Zavření RVizu: klikněte na Discard.](yt:7RVY4gUWgz4@9:58#crop=0.43,0.3,0.4,0.2)

2. Stiskněte **Ctrl-C** v terminálu navigace a v terminálu Gazeba a počkejte, až skončí.
3. V každém terminálu kontejneru napište `exit`. Opuštěním terminálu s `docker run` se kontejner
   zastaví a `--rm` ho smaže. Vaše mapa je v bezpečí v `C:\maps` (nebo `~/maps`) na vašem PC.

![Opuštění kontejneru příkazem exit.](yt:7RVY4gUWgz4@10:06#crop=0.5,0.55,0.5,0.45)
