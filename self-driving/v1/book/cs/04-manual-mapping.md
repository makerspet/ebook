# 4. Zmapujte okolí ručním řízením robota

Video (v angličtině): [Map your room Step by Step using Arduino/ROS2 self-driving robot](https://youtu.be/7uo4BGxWHCA)
{: .video-link }

V této kapitole budete robota řídit po domě z klávesnice PC, zatímco ROS2 z jeho skenů LiDARu staví
mapu. Mapu pak uložíte do PC. V další kapitole podle této mapy robot pojede sám.

Potřebujete sestavený, flashnutý a připojený robot (kapitoly 1–3) a na PC s Windows Docker Desktop,
VcXsrv a PowerShell. Zmapování jedné nebo dvou místností trvá asi 15–30 minut.

![Robot zmapuje místnosti LiDARem a pak podle této mapy jezdí sám.](yt:7uo4BGxWHCA@0:05)

## Připravte prostor

LiDAR vidí jen jeden tenký vodorovný řez ve výšce svého laseru, takže některé věci jsou pro něj
neviditelné.

!!! update "Od natočení videa"
    - Předměty, které LiDAR nedokáže zachytit, zakryjte, například kartonem: černé (neodrážející),
      průhledné, příliš nízké na to, aby zasáhly rovinu laseru, velmi tenké nebo řídké (jemné
      pletivo), silně osvětlené blízkým infračerveným světlem (slunce, žárovky) a také zrcadla
      a silně odrazivé předměty.
    - Robot nepřejede silný koberec ani prahy vyšší než asi 5 mm (1/5″).
    - Během mapování udržujte scénu beze změn; například neotevírejte ani nezavírejte dveře.
    - Ukliďte nepořádek a mezi překážkami nechte dost místa.
    - Zakryjte šikmé nájezdy. Nájezd nakloní rovinu laseru a mapu pokazí.

## Spusťte software robota

1. Ověřte, že běží Docker Desktop.

2. Spusťte X server, který RViz potřebuje k otevření svého okna: spusťte XLaunch, ponechte
   **Multiple windows**, nastavte **Display number** na `0`, ve zbytku průvodce klikejte na **Next**
   a nakonec na **Finish**. Jeho ikona se objeví v oznamovací oblasti.

    ![V XLaunch nastavte Display number na nulu.](yt:7uo4BGxWHCA@0:50#crop=0.05,0,0.9,0.62)

3. Spusťte Windows PowerShell.
4. Klikněte do okna PowerShellu a stiskem **Alt+Shift+-** ho rozdělte vodorovně. Opakujte, dokud
   nebudete mít tři panely: horní, prostřední a dolní.

5. V **horním** okně spusťte software robota:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Oproti kapitole 3 přibylo `-v c:\maps:/root/maps`, které sdílí složku `C:\maps` ve Windows
    se složkou `/root/maps` (`~/maps`) v kontejneru. Bez něj by `--rm` při ukončení kontejneru
    vaši mapu smazalo.

    ![Spusťte Docker image se sdílenou složkou map.](yt:7uo4BGxWHCA@1:23)

6. V **prostředním** a **dolním** okně otevřete shelly ve stejném kontejneru:

    ```
    docker exec -it makerspet bash
    ```

    V každém se objeví výzva `root@...:/ros_ws#`.

    ![Otevřete další dva shelly příkazem docker exec.](yt:7uo4BGxWHCA@1:30)

7. Klikněte na `https://github.com/kaiaai/kaiaai` v úvodní zprávě a sjeďte na
   **Command cheat sheets** › **Operate a physical robot**, odkud můžete příkazy kopírovat.

    ![Tahák pro fyzického robota.](yt:7uo4BGxWHCA@1:44#crop=0,0,0.42,1)

## Oživte robota

1. V **horním** okně spusťte ROS2 a agenta micro-ROS, ke kterému se robot připojuje:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

    ![Spusťte ROS2 a micro-ROS v horním okně.](yt:7uo4BGxWHCA@1:52)

2. Zapněte robota a postavte ho na podlahu.

    <div class="pair" markdown="1">
    ![Zapněte vypínač.](yt:7uo4BGxWHCA@1:58)
    ![Postavte robota na podlahu.](yt:7uo4BGxWHCA@2:02)
    </div>

3. Jakmile se robot připojí, horní okno vypisuje jeho zprávy včetně modelu LiDARu.

    ![Robot se připojil.](yt:7uo4BGxWHCA@2:07#crop=0.59,0,0.41,0.28)

!!! note
    Občasné řádky `message(s) lost` a `RESULT_CRC_ERROR` jsou přes WiFi normální. Aby byly vzácné,
    zajistěte robotovi silný signál WiFi a nezatěžujte síť, dokud robot běží: například
    nestreamujte video na jiném PC nebo telefonu ve stejné síti WiFi.

## Spusťte dálkové ovládání a mapování

1. V **dolním** okně spusťte dálkové ovládání z klávesnice:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

    ![Spusťte dálkové ovládání v dolním okně.](yt:7uo4BGxWHCA@2:15)

2. V **prostředním** okně spusťte Nav2 se SLAM (simultánní lokalizace a mapování) a RViz:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

    ![Spusťte mapování v prostředním okně.](yt:7uo4BGxWHCA@2:27)

3. Po několika sekundách se otevře RViz a ukáže, jak se začíná tvořit mapa.

    ![Kolem robota se začíná tvořit mapa.](yt:7uo4BGxWHCA@2:38)

!!! note
    Přehled příkazů uvádí v části „Create a map while driving manually“ také
    `ros2 launch kaiaai_bringup cartographer.launch.py`. Ve videu se používá
    `navigation.launch.py slam:=True`.

## Projeďte prostor a zmapujte ho

1. Klikněte do **dolního** okna, aby přijímalo stisky kláves.
2. Řiďte robota:

    | Klávesa | Akce |
    |---|---|
    | `w` / `x` | zvýšit / snížit lineární rychlost (vpřed) |
    | `a` / `d` | zvýšit / snížit úhlovou rychlost (otáčení) |
    | `s` | jet rovně |
    | `CAPS` | velký krok |
    | `Space` | okamžité zastavení |
    | `CTRL-C` | ukončit |

    Klávesy mění rychlost po krocích; robot jede dál, dokud ji nezměníte nebo nestisknete `Space`.

    ![Klávesy dálkového ovládání.](yt:7uo4BGxWHCA@2:30#crop=0.59,0.52,0.41,0.38)

3. Jezděte co nejpomaleji. Ve videu je to 0.05 m/s a 0.2 rad/s, tedy jeden nebo dva stisky klávesy
   z klidu.

    ![Pro lepší mapu jezděte pomalu.](yt:7uo4BGxWHCA@2:53)

4. Navštivte každou místnost, jeďte podél stěn a objeďte nábytek, dokud v mapě nebudou žádné mezery.

    ![Mapa roste, jak robot prozkoumává (16× zrychleno).](yt:7uo4BGxWHCA@3:10)

!!! update "Od natočení videa"
    **Mapa je zkosená nebo zkreslená?** Jezděte a otáčejte se pomalu; rychlý pohyb SLAM silně
    zkreslí. Zkontrolujte senzory příkazem `ros2 launch kaiaai_bringup monitor_robot.launch.py`
    a začněte jednoduchou místností (s jednou překážkou uprostřed).

    **Mapa se deformuje nebo robot z mapy ujíždí?** Rychlost kol nejspíš neodpovídá příkazu,
    obvykle kvůli špatnému PPR enkodéru (pulzy na otáčku) v `config.yaml`. Zjistíte ho příkazem
    `ros2 param get /pet motor.encoder.ppr`. Pro změření spočítejte tiky enkodéru za jednu otáčku
    kola a vydělte je 4 (firmware násobí PPR čtyřmi kvůli hranám kvadraturního signálu). Nastavte
    správné PPR a dosažitelné Max RPM a pak znovu nahrajte data sketche.

    **Sken při jízdě rovně ujíždí do strany?** Pokud otáčení vypadá správně a odometrie je
    zkalibrovaná, je LiDAR namontovaný pootočený vůči svému rámci v URDF. Přidejte úhel natočení
    (yaw) do rpy laserového kloubu; pro LiDAR otočený o 180° přidejte 3.14 rad.

## Uložte mapu a vše vypněte

1. Klikněte do **dolního** okna a stiskem **Ctrl+C** ukončete dálkové ovládání.

2. Ve stejném okně uložte mapu:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

    Tím se do `C:\maps` zapíšou soubory `map.pgm` (obrázek) a `map.yaml` (rozlišení a počátek).
    Počkejte na `Map saved successfully`.

    ![Uložte mapu.](yt:7uo4BGxWHCA@4:23.5)

    ![Mapa byla úspěšně uložena.](yt:7uo4BGxWHCA@4:25#crop=0.59,0.52,0.41,0.48)

3. Stiskněte **Ctrl+C** v prostředním a horním okně a počkejte, až procesy skončí.

    ![Ukončete všechny úlohy klávesami Ctrl+C.](yt:7uo4BGxWHCA@4:30)

4. V každém shellu napište `exit` a zavřete PowerShell.
5. Vypněte robota.

!!! update "Od natočení videa"
    `--rm` zahodí změny provedené uvnitř kontejneru (vaše mapa je v bezpečí v `C:\maps`). Chcete-li
    zachovat jiné změny, například upravené konfigurační soubory, uložte běžící kontejner do obrazu
    z jiného okna PowerShellu, a to *před* jeho ukončením:

    ```
    docker container commit makerspet kaiaai/kaiaai:iron
    ```

    Neukládejte ani nezveřejňujte obraz, který obsahuje tajné údaje, například přihlašovací údaje
    k WiFi.

## Prohlédněte si mapu

1. Otevřete Průzkumníka souborů a do adresního řádku napište `C:\maps`.

    ![Přejděte v Průzkumníkovi souborů do C:\maps.](yt:7uo4BGxWHCA@4:58#crop=0,0.33,1,0.67)

    ![map.pgm a map.yaml.](yt:7uo4BGxWHCA@5:03#crop=0,0.33,1,0.45)

2. Otevřete `map.pgm` v prohlížeči, který umí formát PGM: v GIMPu pro Windows
   (https://www.gimp.org/downloads/) jako ve videu, nebo v odlehčeném XnView. Bílá je volný
   prostor, černá překážky, šedá neprozkoumaná oblast.

    ![Mapa v GIMPu.](yt:7uo4BGxWHCA@5:12)

3. Pokud se mapa zobrazí otočená, použijte v GIMPu **View › Flip & Rotate › Rotate 90°
   counter-clockwise** (nebo jinou volbu, která sedí). Tím se otočí zobrazení, ne soubor.

    ![Otočte zobrazení v GIMPu.](yt:7uo4BGxWHCA@5:18)

!!! tip
    Soubor `map.pgm` neupravujte a znovu neukládejte. Robot ho spolu s `map.yaml` použije v další
    kapitole.

Čistá mapa má rovné stěny, uzavřené obrysy a jen málo zatoulaných teček. Pokud je ta vaše mnohem
neuspořádanější, ukliďte, jezděte pomaleji a zmapujte prostor znovu.

![Čistá mapa.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Dále: nechte robota jezdit samostatně podle této mapy.
