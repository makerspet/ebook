# 5. Nechte robota prozkoumávat a jezdit samostatně

Video (v angličtině): [Arduino/ROS2 robot self-drives - operation instructions](https://youtu.be/81-9q7QfkHs)
{: .video-link }

Teď už robot jezdí sám. Nejprve prozkoumá váš prostor a vytvoří mapu. Pak mapu uložíte a kliknete
na libovolné místo v RVizu; robot naplánuje cestu, dojede tam a vyhne se překážkám.

Robot by měl být sestavený, oživený a připojený k WiFi a k vašemu PC. Pomůže kapitola 4: používá
stejný Docker image, terminály i RViz. Počítejte asi se 30 minutami, většinou budete jen sledovat,
jak robot prozkoumává.

![Robot sám projíždí pod židlí; RViz ukazuje mapu a naplánovanou cestu.](yt:RCPUQmvS37Q@0:14)

## Připravte prostor

LiDAR vidí překážky jen v jedné vodorovné rovině, ve výšce senzoru; cokoli nižšího je pro něj
neviditelné. Robot také uvízne na silném koberci a vysokých prazích.

1. Odstraňte nízké předměty, nebo je zakryjte kartonem, aby je LiDAR viděl.
2. Odstraňte nebo zakryjte silné koberce a vysoké prahy.

![Nízké překážky zakryjte kartonem, nebo je odstraňte.](yt:81-9q7QfkHs@0:44)

![Odstraňte silný koberec.](yt:81-9q7QfkHs@0:46)

!!! update "Od natočení videa"
    Připravte také následující:

    - Zakryjte (například kartonem) předměty, které LiDAR nedokáže zachytit: černé (neodrážející),
      průhledné, příliš nízké pro rovinu laseru, příliš malé (například jemné řídké pletivo),
      zrcadla a silně odrazivé předměty a předměty pod silným blízkým infračerveným světlem
      (slunce, žárovky).
    - Robot nepřejede silný koberec ani prahy vyšší než asi 5 mm (1/5″).
    - Během mapování udržujte scénu beze změn; například neotevírejte ani nezavírejte dveře.
    - Ukliďte nepořádek a mezi překážkami nechte dost místa.
    - Zakryjte šikmé nájezdy: naklánějí rovinu laseru LiDARu a kazí mapu.

## Spusťte software robota

Použijete tři příkazová okna: jedno pro kontejner Dockeru a spojení s robotem, jedno pro mapování
a navigaci a jedno pro průzkum a uložení mapy.

1. Otevřete Windows PowerShell, klikněte do jeho okna a stiskem **Alt+Shift+-** ho rozdělte
   vodorovně. Opakujte, dokud nebudete mít tři panely: horní, prostřední a dolní.

2. V horním okně spusťte Docker image:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   `-v c:\maps:/root/maps` sdílí složku `c:\maps` na vašem PC s kontejnerem, takže uložená mapa
   zůstane zachována i po zastavení kontejneru.

![Spusťte Docker image v horním okně.](yt:81-9q7QfkHs@1:16)

!!! tip
    Nejprve spusťte X server: spusťte **XLaunch** z plochy s číslem displeje `0` (kapitola 2).
    Bez něj RViz nemůže otevřít své okno.

!!! update "Od natočení videa"
    Vedle `kaiaai/kaiaai:iron` je k dispozici také obraz s ROS 2 Jazzy, `kaiaai/kaiaai:jazzy`.
    Chcete-li ho použít, změňte tag na konci příkazu.

3. Se stisknutou klávesou Ctrl klikněte na odkaz s nápovědou `https://github.com/kaiaai/kaiaai`,
   který kontejner vypíše. Všechny příkazy z této kapitoly tam najdete v části
   **Command cheat sheets**, připravené ke zkopírování.

![Se stisknutou klávesou Ctrl klikněte na odkaz s nápovědou a otevřete přehled příkazů.](yt:81-9q7QfkHs@1:24)

4. V každém ze zbývajících dvou oken otevřete shell Bash uvnitř kontejneru:

    ```
    docker exec -it makerspet bash
    ```

![Otevřete shell Bash v prostředním a dolním okně.](yt:81-9q7QfkHs@1:30)

## Připojte se k robotovi

1. V horním okně spusťte komunikaci s robotem:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

![Spusťte komunikaci s robotem v horním okně.](yt:81-9q7QfkHs@1:48)

2. Zapněte robota a postavte ho na podlahu. Jakmile se připojí k WiFi a k vašemu PC, horní okno
   začne vypisovat jeho zprávy.

![Robot je připojený: horní okno ukazuje jeho zprávy.](yt:81-9q7QfkHs@2:02)

## Nechte robota prozkoumat okolí a vytvořit mapu

1. V prostředním okně spusťte mapování, navigaci a vizualizaci. `slam:=True` staví během navigace
   novou mapu (SLAM: simultánní lokalizace a mapování):

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

![Spusťte mapování a navigaci v prostředním okně.](yt:81-9q7QfkHs@2:14)

2. Otevře se RViz se začátkem mapy a panelem **Navigation 2** vlevo.

![RViz se začátkem mapy a panelem Navigation 2.](yt:81-9q7QfkHs@2:24#crop=0.18,0,0.82,1)

3. V dolním okně spusťte průzkum:

    ```
    ros2 launch explore_lite explore.launch.py
    ```

![Spusťte průzkum v dolním okně.](yt:81-9q7QfkHs@2:34)

4. Sledujte, jak robot prozkoumává. Software ho stále posílá k *hranicím* (frontiers), tedy okrajům
   mezi zmapovanými a neznámými oblastmi, dokud nezbývá nic k prozkoumání.

![Mapa roste, jak robot prozkoumává.](yt:81-9q7QfkHs@2:52)

5. Když už nezbývají žádné hranice, robot se vrátí na start a dolní okno ohlásí
   `All frontiers traversed/tried out, stopping.`

![Průzkum skončil: mapa je hotová.](yt:81-9q7QfkHs@2:56)

## Uložte mapu

1. Stiskem Ctrl-C v dolním okně ukončete průzkum.

2. Ve stejném okně uložte mapu:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

3. Počkejte na `Map saved successfully`. Mapu tvoří dva soubory, `/root/maps/map.pgm` (obrázek)
   a `/root/maps/map.yaml` (její nastavení), které najdete i v `c:\maps` na vašem PC.

![Ukládání mapy ohlásí úspěch.](yt:81-9q7QfkHs@3:24#crop=0.615,0.52,0.385,0.48)

## Pošlete robota k cíli

Navigace s novou mapou stále běží, takže můžete robota rovnou posílat na různá místa.

1. Klikněte na **Nav2 Goal** v panelu nástrojů RVizu.

![Klikněte na Nav2 Goal.](yt:81-9q7QfkHs@3:24)

2. Klikněte do mapy tam, kam má robot dojet, a držte tlačítko myši.
3. Tažením nastavte směr, kterým má být robot po příjezdu natočený (zelená šipka).
4. Pusťte tlačítko a sledujte, jak robot jede sám.

<div class="pair" markdown="1">
![Klikněte na cíl a držte tlačítko.](yt:81-9q7QfkHs@3:26)
![Tažením nastavte natočení a pak pusťte.](yt:81-9q7QfkHs@3:28)
</div>

![Robot jede k cíli po naplánované cestě (tenká čára).](yt:81-9q7QfkHs@3:30)

5. Vyzkoušejte několik dalších cílů.

## Jízda podle uložené mapy

Příště průzkum vynechte a načtěte uloženou mapu.

1. Stiskem Ctrl-C v prostředním okně ukončete mapování a navigaci.

2. V prostředním okně spusťte navigaci s uloženou mapou:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml
    ```

![Spusťte navigaci s uloženou mapou.](yt:81-9q7QfkHs@4:06)

3. RViz ukáže uloženou mapu. Robot zatím neví, kde je, takže panel **Navigation 2** ukazuje
   `unknown`.

4. Klikněte na **2D Pose Estimate** v panelu nástrojů.

![Klikněte na 2D Pose Estimate.](yt:81-9q7QfkHs@4:20)

5. Klikněte do mapy na *současné* místo robota, držte tlačítko, táhněte ve směru, kterým je robot
   natočený, a pusťte.

![Klikněte na místo robota a tažením nastavte jeho natočení.](yt:81-9q7QfkHs@4:28)

6. Objeví se mrak zelených šipek: odhady polohy robota. Jak robot jede a porovnává data z LiDARu
   s mapou, mrak se zmenšuje. Robot je připravený.

![Zelený mrak částic ukazuje odhadovanou polohu.](yt:81-9q7QfkHs@4:32)

7. Nastavte cíl pomocí **Nav2 Goal** jako předtím.

8. Panel **Navigation 2** ukazuje, zda jsou navigace a lokalizace `active`, odhadovaný čas
   příjezdu (ETA), zbývající vzdálenost, uplynulý čas a počet zotavení (recoveries).

![Panel Navigation 2 ukazuje stav navigace.](yt:81-9q7QfkHs@4:50#crop=0,0.08,0.3,0.5)

<div class="page-break"></div>

## Ukončete vše

1. V každém okně stiskněte Ctrl-C.

2. V horním okně napište `exit` a zastavte tím kontejner Dockeru. Byl spuštěn s `--rm`, takže se
   odstraní; vaše mapa je v bezpečí v `c:\maps`.

3. Zavřete PowerShell.

## Když navigace selže: chyby „Goal Failed“

**Goal Failed** znamená, že robot nenašel bezpečnou cestu k cíli. Obvykle jsou překážky příliš
blízko u sebe. Robot chce kolem sebe hodně místa: pokud cesta vede příliš blízko překážky, byť by
se jí nedotkla, robot odmítne jet.

Jak to napravit:

- Vytvořte čistou mapu. Pokud je zkosená nebo neuspořádaná, zmapujte prostor znovu a jezděte
  pomalu.
- Odstraňte překážky.
- Mezi zbývajícími nechte dost místa.

![Pěkná, čistá mapa.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

!!! warning
    Navigace selže i tehdy, když je vaše PC příliš pomalé. Sledujte chyby jako
    `Transform data too old when converting from odom to map`: zpracování odometrie trvalo příliš
    dlouho. Zavřete jiné náročné programy, nebo použijte rychlejší PC.

## Ladění navigace

Mapování a navigaci vyladíte úpravou souboru `navigation.yaml`. V kontejneru je zde:

```
/ros_ws/src/makerspet_mini/config/navigation.yaml
```

Ladění vyžaduje experimentování; návody najdete pod heslem „ROS2 Nav2 tuning“. Nejspíš budete
měnit tato nastavení:

- **Rychlost.** Rychlost autonomní jízdy určuje controller Nav2, ne teleop. V `controller_server`
  v části `FollowPath`:
  - `max_vel_x`: nejvyšší rychlost vpřed v m/s (výchozí 0.22). Zvyšujte ji postupně, například
    na 0.30, a stejnou hodnotu nastavte i v `max_speed_xy`.
  - `max_vel_theta`: nejvyšší rychlost otáčení v rad/s (výchozí 1.0).
  - `acc_lim_x` a `acc_lim_theta`: volitelně pro rychlejší dosažení cílové rychlosti.
- **Poloměr nafouknutí překážek (inflation radius).** Jak daleko se robot drží od překážek. Větší
  je bezpečnější, ale v těsných prostorech způsobuje víc chyb „Goal Failed“.

!!! warning
    Držte `max_vel_x` s rezervou pod 0.4 m/s, mechanickým limitem pohonu (motor 200 RPM,
    snížený na 90 %). Vyšší rychlost také dává plánovači méně času na reakci, takže hodnoty
    zvyšujte po malých krocích a každou změnu otestujte.

Změny se projeví po restartu navigace (Ctrl-C a nové spuštění). Kontejner s `--rm` vaše úpravy
po zastavení ztratí; chcete-li je zachovat, uložte kontejner do obrazu z příkazového okna Windows
ještě před ukončením:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

!!! tip
    Našli jste lepší hodnoty než výchozí v `navigation.yaml`? Podělte se o ně prosím na fóru
    podpory Maker's Pet.

!!! note "Více robotů najednou"
    Pro každého robota spusťte jeden kontejner Dockeru, každý s jedinečným `--name` a portem UDP
    hostitele, a v konfiguraci WiFi každého robota nastavte jeho port. Například (ostatní volby
    jako výše):

    ```
    docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
    docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
    ```

    Pak otevřete shell příkazem `docker exec -it makerspet1 bash` nebo
    `docker exec -it makerspet2 bash`.
