# 1. Sestavte robota

Video (v angličtině): [How to Create a Self-Driving LiDAR Robot with Arduino, ESP32, ROS2](https://youtu.be/6GtjAB19GP8)
{: .video-link }

Připojíte motory k řídicí desce BDC-30P, sestavíte podvozek, osadíte ESP32, baterie a LiDAR
a připojíte ESP32 k počítači. Zatím nepotřebujete žádný software. Když už postup znáte, zabere
sestavení asi hodinu; na první stavbu si vyhraďte víc času.

![Hotový robot: ESP32, motory N20 a LiDAR.](yt:6GtjAB19GP8@0:05)

!!! note
    Video ukazuje návod z února 2025. Rámečky „Od natočení videa“ doplňují pozdější opravy
    z návodu k oživení a řešení problémů
    ([makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/)).

## Co je ve stavebnici a jaké nářadí potřebujete

Než začnete, rozložte si všechno před sebe:

- **Základna** (kulatá, bílá).
- **Distanční sloupky desky** (4) a **sloupky LiDARu** (4).
- **Držáky válečku** (2), **opěrný váleček** a jeho **kovová osička**.
- **Příchytky motorů** (2) a dva **motory N20 s převodovkou a enkodéry**.
- **Kola** (2) a **pneumatiky** (2).
- **Kabely motorů** (2): na jednom konci konektor, na druhém volné vodiče.
- **Řídicí deska BDC-30P** (open source).
- **Vývojový modul Maker's Pet ESP32-E se 30 piny**, kompatibilní s původním 30pinovým ESP32 DOIT DevKit v1.
- **LiDAR LDROBOT LD14P** a jeho **propojovací kabel**.
- **Límec LiDARu** (bílý kroužek, který LiDAR drží).
- **Bateriové pouzdro** na 6 baterií AA.
- **Šrouby M3** dvou druhů: šrouby *se zápustnou hlavou* (plochou) patří na spodní stranu
  základny; šrouby *s půlkulatou hlavou s vnitřním šestihranem* (zaoblenou) všude jinam.

Nářadí:

- Křížový šroubovák na šrouby se zápustnou hlavou a na šroubové svorkovnice (elektrický je volitelný).
- Imbusový klíč nebo imbusový bit na šrouby s půlkulatou hlavou.
- Odizolovací kleště.
- Kabel USB pro ESP32.

![Rozložená stavebnice.](yt:6GtjAB19GP8@0:16)

!!! tip "Tisk dílů vlastními silami"
    Plastové díly jsou open source. V příloze D najdete soubory pro tisk a jediné nastavení
    sliceru, na kterém záleží.

## Připojte vodiče motorů k desce

Nejprve zapojte šroubové svorkovnice, dokud držíte volnou desku v ruce.

1. Povolte všechny svorky na desce úplně.

![Povolte všechny svorky úplně.](frames/open_up_all_terminals.jpg)

2. Odizolujte 8–10 mm z vodiče motoru.
3. Ohněte holé drátky zpět přes izolaci. Silnější konec drží lépe.
4. Zasuňte vodič holými drátky **nahoru** a utáhněte šroub.

<div class="pair" markdown="1">
![Zasuňte vodič kovem nahoru.](yt:6GtjAB19GP8@0:31)
![Utáhněte šroub svorky.](frames/tighten_the_terminal_screw.jpg)
</div>

5. Stejně připojte i ostatní vodiče, jeden kabel motoru do každé svorkovnice motoru. Za každý vodič jemně zatáhněte, abyste ověřili, že drží.

<div class="keep" markdown="1">
Obě svorkovnice motorů mají stejné pořadí:

| Svorka | M2 | M1 | GND | ENCA | ENCB | +Venc |
|---|---|---|---|---|---|---|
| Barva vodiče | červená | bílá | modrá | zelená | žlutá | černá |
</div>

!!! note
    Takové barvy mají kabely, které se dodávají teď. Kabely z nových dodávek se mohou lišit; pak se
    řiďte pořadím pinů na konektoru a popisky svorek na desce.

![Oba kabely motorů zapojené.](frames/bdc-30p-with-motor-wires-attached-on-both-sides.jpg)

!!! warning
    Uvolněná šroubová svorka je nejčastější příčinou motoru, který „nefunguje“, často proto, že je
    odizolovaný konec příliš krátký. V případě pochybností odizolujte víc než 8–10 mm (viz
    [Tipy pro řešení problémů](#troubleshooting-tips)).

## Sestavte podvozek

### Sloupky

1. Přišroubujte čtyři **distanční sloupky desky**, ty kratší, k základně **šrouby M3 se zápustnou hlavou**. Natočte
   výstupek každého sloupku podle obrázku: uchopte sloupek i s výstupkem rukou a opatrně ho otočte na místo.

<div class="pair" markdown="1">
![Přišroubujte distanční sloupky desky.](frames/attach_board_posts_process.jpg)
![Všechny čtyři sloupky desky na místě.](frames/attach_board_posts_result.jpg)
</div>

2. Stejně přišroubujte čtyři delší **sloupky LiDARu**, natočené podle obrázku.

<div class="pair" markdown="1">
![Přišroubujte sloupky LiDARu.](frames/attach_lidar_posts_process.jpg)
![Sloupky desky a LiDARu na místě, natočené podle obrázku.](frames/attach_lidar_posts_result.jpg)
</div>

### Opěrný váleček

1. Přišroubujte dva **držáky válečku** k zadní části základny **šrouby M3 s půlkulatou hlavou**, zatím mírně povolené.

<div class="pair" markdown="1">
![Přišroubujte držáky válečku.](frames/attach_caster_mounts_process.jpg)
![Držáky válečku na místě.](frames/attach_caster_mounts_result.jpg)
</div>

2. Prostrčte kovovou osičku válečkem.
3. Vložte konce osičky do obou držáků.
4. Utáhněte šrouby držáků.
5. Přitiskněte váleček ke stolu a posouvejte základnou sem a tam, dokud se volně neotáčí.

<div class="pair" markdown="1">
![Prostrčte osičku válečkem.](frames/insert_roller_shaft_process.jpg)
![Vložte konce osičky do držáků.](frames/attach_roller_process.jpg)
</div>

<div class="pair" markdown="1">
![Váleček na místě, pohled zespodu.](frames/base_with_pcb_lidar_posts_and_roller_view_from_bottom.jpg)
![Utáhněte šrouby držáků válečku.](frames/tighten_caster_screws_process.jpg)
</div>

<div class="pair" markdown="1">
![Posouváním základny váleček uvolněte.](frames/loosen_the_roller_process.jpg)
![Sloupky a váleček na místě, pohled shora.](frames/base_with_pcb_lidar_posts_and_roller_view_from_top.jpg)
</div>

### Motory

1. Vložte každý motor do jeho příchytky tak, aby byla přední strana zarovnaná s příchytkou.
2. Přišroubujte každý motor k základně **třemi šrouby M3 se zápustnou hlavou**, hřídelí ven.
3. Nepřetahujte je; plastová základna se může prohnout.

<div class="pair" markdown="1">
![Vložte motor do příchytky.](yt:6GtjAB19GP8@1:42)
![Přišroubujte motor k základně; nepřetahujte.](yt:6GtjAB19GP8@2:05)
</div>

![Oba motory namontované, hřídele směřují ven.](yt:6GtjAB19GP8@2:08.5)

<div class="keep" markdown="1">
!!! update "Od natočení videa"
    Zkontrolujte, že se žádný výstupek sloupku desky nedotýká motoru. Sloupek, který tlačí na motor,
    ho může zablokovat a zablokovaný motor může po zapnutí shořet. Pokud se dotýká, pootočte
    sloupkem, aby výstupek směřoval jinam.

![Zkontrolujte, že se výstupek sloupku desky nedotýká motoru.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)
</div>

!!! update "Od natočení videa"
    Prohnutý plast, včetně základny, může drhnout o ozubená kola motoru nebo o disk enkodéru,
    zastavit motor a spálit ho. Šrouby motoru utáhněte jen tak, aby držely.

### Kola

1. Zkontrolujte, že na kolech nejsou nečistoty.
2. Natlačte pneumatiku do drážky každého kola po celém obvodu.

<div class="pair" markdown="1">
![Nasaďte pneumatiku na kolo.](frames/attach_tire_process.jpg)
![Prsty natlačte pneumatiku do drážky.](frames/press_tire_in_using_your_fingers.jpg)
</div>

3. Najděte zploštění na hřídeli motoru a odpovídající zploštění v náboji kola.

<div class="pair" markdown="1">
![Zploštění na hřídeli motoru.](frames/motor_shaft_flat_being_pointed_out.jpg)
![Zploštění v náboji kola.](frames/wheel_shaft_pocket_flat_being_pointed_out.jpg)
</div>

4. Srovnejte zploštění proti sobě a oběma rukama nasaďte kolo na hřídel až na doraz.
5. Protočte každé kolo rukou a zkontrolujte, že nedrhne.

![Oběma rukama nasaďte kolo na hřídel až na doraz. Zkontrolujte, jak se kolo otáčí.](frames/press_wheel_onto_shaft_fully_with_both_hands.jpg)

!!! update "Od natočení videa"
    Písek nebo plastové třísky v převodovce mohou zablokovat ozubená kola a spálit motor. Proto
    kola a náboje nejdřív očistěte.

## Namontujte desku

1. Srovnejte konektor každého kabelu motoru s konektorem na zadní straně motoru a jemně ho zasuňte. Pokud nejde dovnitř, místo tlačení silou zkontrolujte, zda jsou správně proti sobě.

<div class="pair" markdown="1">
![Srovnejte konektor s protikusem na motoru.](frames/align_plug_with_the_motors_receptacle.jpg)
![Jemně konektor zasuňte.](frames/press_plug_into_motor_receptable_gently.jpg)
</div>

2. Veďte kabely pod deskou a u konektorů motorů vodiče jemně ohněte dolů.

![Veďte kabely pod deskou. U konektorů motorů vodiče jemně ohněte dolů.](yt:6GtjAB19GP8@2:50)

3. Přišroubujte desku ke sloupkům **čtyřmi šrouby M3 s půlkulatou hlavou**.

![Přišroubujte desku ke sloupkům.](frames/attach_board_to_posts_using_screws.jpg)

!!! tip
    Před zapojením každého kabelu zkontrolujte konektor motoru: jeho plastové pouzdro může
    vyjet nahoru z pinů. Viz [Tipy pro řešení problémů](#troubleshooting-tips).

## Připojte baterii

1. Připojte vodiče bateriového pouzdra ke šroubové svorkovnici `+BAT`, `GND`, `ExtVmot`: červený do `+BAT`, černý do `GND`.
2. Polaritu zkontrolujte **před** zapnutím. Přepólování desku spálí.
3. Tentokrát odizolované vodiče **neohýbejte** zpět; zasuňte je rovně.

![Vodiče baterie ve šroubové svorkovnici: červený do +BAT, černý do GND.](frames/positive_and_negative_battery_wires_attached_to_board_screw_terminals.jpg)


## Zasuňte modul ESP32

Zasuňte **vývojový modul Maker's Pet ESP32-E se 30 piny** do patice na desce konektorem USB směrem
ke **šroubovým svorkám baterie**. Než ho zatlačíte úplně, zkontrolujte to: obráceně by dostal
napájení na špatné piny.

![Zasuňte modul ESP32. Zkontrolujte orientaci.](frames/check_the_module_orientation.jpg)

!!! note
    Stavebnici testuji a podporuji s modulem Maker's Pet ESP32-E, který je kompatibilní s původním
    30pinovým ESP32 DOIT DevKit v1. Klony od jiných výrobců mohou fungovat, ale nepodporuji je.

## Připravte LiDAR

1. Přišroubujte **límec LiDARu** k LiDARu **třemi šrouby M3 s půlkulatou hlavou** tak, aby mezi nimi nezůstaly mezery.

<div class="pair" markdown="1">
![Přišroubujte límec LiDARu.](frames/attach_lidar_skirt.jpg)
![Mezi límcem a LiDARem nejsou mezery.](yt:6GtjAB19GP8@3:40.5)
</div>

## Baterie

1. Zkontrolujte, že je vypínač na desce **vypnutý** (OFF).
2. Vložte 6 baterií AA do pouzdra a položte ho na základnu podle obrázku.

<div class="pair" markdown="1">
![Zkontrolujte, že je vypínač vypnutý (OFF).](frames/make_sure_power_switch_is_off.jpg)
![Položte bateriové pouzdro.](frames/place_the_battery.jpg)
</div>

!!! update "Od natočení videa: úprava na držák nabíjecích článků 18650"
    Deska BDC-30P je navržena pro **nenabíjecí alkalické** baterie (6 × AA) a nemá žádnou ochranu
    pro nabíjecí články, které mohou být při nesprávném zacházení nebezpečné. **Nabíjecí
    akumulátory používáte na vlastní riziko.**

    Pokud přesto použijete držák na 2 články 18650 (na základnu 120 mm se vejde):

    - Používejte jen **chráněné** články (ochrana proti zkratu, nadproudu, přebití a hlubokému vybití), zapojené **do série**.
    - Články nabíjejte mimo držák ve vlastní nabíječce.
    - Vyberte články dimenzované zhruba na 3 A trvale a 5 A ve špičce.
    - Zadní sloupky namontujte do **vnějších volných otvorů** základny.
    - Zarážku držáku článků namontujte za baterii do dvou volných otvorů, dvěma šrouby M3 se zápustnou hlavou.
    - Použijte **širší límec LiDARu**, který odpovídá novým polohám zadních sloupků.

![Úprava na držák článků 18650.](https://makerspet.com/wp-content/uploads/2026/04/Mini_with_BDC_30P_18650_battery_holder.webp)

## Připojte LiDAR

1. Připojte vodiče propojovacího kabelu LiDARu ke kolíkové liště `LIDAR` na desce:

    | Pin lišty | GND | TX | PWM | +5V |
    |---|---|---|---|---|
    | Barva vodiče | černá | žlutá | červená | zelená |

    Kabely z nových dodávek mohou mít jiné barvy; řiďte se popisky pinů.

![Připojte vodiče LiDARu k desce.](frames/connect_lidar_wires.jpg)

2. Srovnejte zástrčku s konektorem LiDARu a jemně ji zasuňte, až cvakne.
3. Úhledně složte vodiče a položte LiDAR na robota.

<div class="pair" markdown="1">
![Srovnejte zástrčku a jemně ji zasuňte, až cvakne.](frames/align_plug_with_lidar_connector_and_push_plug_in_gently_until_click.jpg)
![Složte vodiče a položte LiDAR.](frames/fold_wires_and_place_lidar.jpg)
</div>

LiDAR připevněte až po nahrání firmwaru.


## Připojte robota k počítači

Opatrně odložte LiDAR stranou na stůl, stále připojený k desce, abyste se dostali ke konektoru
USB modulu ESP32-E. Připojte ESP32 kabelem USB k počítači. Robot je připravený na nahrání
firmwaru.

![Připraveno k nahrání firmwaru!](yt:6GtjAB19GP8@4:32)

!!! tip
    Pokud počítač ESP32 nevidí, zkuste jiný kabel USB. Některé vedou jen napájení.

## Tipy pro řešení problémů {: #troubleshooting-tips }

**Spoj ve šroubové svorce nedrží.** Obvykle je odizolovaný konec příliš krátký. Odizolujte ho ještě
delší než ve videu.

![Odizolujte vodiče ještě delší, než je ukázáno.](frames/even_longer_than_shown.jpg)

**Šroub v plastu nedrží.** Přetažením se strhl závit. Zasuňte do otvoru malou dřevěnou třísku
a šroub znovu zašroubujte.

![Závit opravíte vložením dřevěné třísky.](frames/insert_a_splinter_to_fix_thread.jpg)

**Pouzdro konektoru motoru vyjelo nahoru.** Plastové pouzdro může vyjet nahoru z pinů konektoru.
Než zapojíte kabel, zatlačte ho zpět úplně dolů.

![Pouzdro konektoru vyjelo úplně nahoru; zatlačte ho zpět dolů.](frames/slide_connector_housing_up_fully.jpg)

**Jeden motor funguje, druhý ne.** Prohoďte zapojení obou motorů. Pokud se problém přesune na druhou
stranu, je vadný motor (nebo jeho kabel); pokud zůstane, zkontrolujte šroubové svorky na této straně.

![Prohoďte zapojení obou motorů.](frames/swap_two_motors_connections.jpg)

**Zkontrolujte zelená světla enkodérů.** Se zapnutou baterií by na destičce enkodéru každého motoru
měla svítit zelená LED. Pokud jedna nesvítí, enkodér nemá napájení: zkontrolujte baterii, vypínač
a spoje motor–kabel a kabel–deska.

![Zkontrolujte světla enkodérů motorů.](frames/check_motor_encoder_lights.jpg)

!!! update "Od natočení videa: další kontroly motorů z návodu"
    - Žádný **výstupek sloupku desky se nedotýká motoru** (viz *Motory*).
    - **Vypínač je zapnutý** (ON), baterie je připojená a není vybitá. LED napájení na ESP32 by měla svítit.
    - Vodiče motorů jsou ve **správných šroubových svorkách**, žádný není přerušený ani uvolněný.
    - **V převodovce nejsou nečistoty**; mohou zablokovat ozubená kola a spálit motor.
    - **Šrouby motorů nejsou přetažené**; prohnutý plast může zachytávat ozubená kola nebo disk enkodéru.
    - Jemně otočte magnetem, aby se otočila vnitřní hřídel motoru. Měla by se otáčet volně; pokud ne, motor nebo jeho převodovka může být zablokovaná.
    - Senzory enkodéru se mohou ohnout a dotýkat se kotouče enkodéru. Opatrně je ohněte zpět a zkontrolujte, že se magnet enkodéru volně otáčí.
    - O magnet enkodéru motoru nedrhne žádný kabel.

    Kontroly, které vyžadují spuštěný firmware a ROS2, například když se motor točí jen plnou
    rychlostí nebo jen jedním směrem, najdete v kapitole o oživení.

!!! update "Od natočení videa: baterie je připojená, ale deska nemá napájení"
    - Zkontrolujte vypínač ON/OFF na desce.
    - Zkontrolujte, že vodiče baterie jsou ve správných svorkách a mají dobrý kontakt; změřte napětí na napájecí svorce desky.
    - Zkontrolujte **polaritu**. Přepólování desku spálí.
    - Zkontrolujte, že baterie v pouzdře dobře dosedají (těsnými zavrťte) a každou změřte.

Dále nainstalujete software a nahrajete firmware.

![Hotový robot. Hodně zdaru při stavbě!](frames/the_finished_robot.jpg)
