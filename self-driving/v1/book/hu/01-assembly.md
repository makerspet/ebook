# 1. Szereld össze a robotot

Videó (angolul): [How to Create a Self-Driving LiDAR Robot with Arduino, ESP32, ROS2](https://youtu.be/6GtjAB19GP8)
{: .video-link }

A motorokat bekötöd a BDC-30P meghajtópanelbe, összeszereled az alvázat, felszereled az ESP32-t,
az elemeket és a LiDAR-t, végül az ESP32-t a számítógépedhez csatlakoztatod. Ehhez még nem kell
szoftver. Ha már ismered a lépéseket, az összeszerelés körülbelül egy óra; az első építésre szánj
több időt.

![A kész robot: ESP32, N20-as motorok és LiDAR.](yt:6GtjAB19GP8@0:05)

!!! note
    A videó a 2025. februári útmutatót mutatja be. „A videó felvétele óta” keretek az üzembe
    helyezési és hibaelhárítási útmutató későbbi javításait teszik hozzá
    ([makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/)).

## A készlet tartalma és a szükséges szerszámok

Kezdés előtt rakj ki mindent az asztalra:

- **Alaplemez** (kerek, fehér).
- **A panel távtartói** (4) és **a LiDAR távtartói** (4).
- **Görgőtartók** (2), a **támasztógörgő** és a **fém tengelye**.
- **Motorbilincsek** (2) és két **enkóderes N20-as hajtóműves motor**.
- **Kerekek** (2) és **gumiabroncsok** (2).
- **Motorkábelek** (2): az egyik végükön dugó, a másikon szabad vezetékek.
- **BDC-30P meghajtópanel** (nyílt forráskódú).
- **Maker's Pet ESP32-E 30 tűs fejlesztőmodul**, amely kompatibilis az eredeti 30 tűs ESP32 DOIT DevKit v1-gyel.
- **LDROBOT LD14P LiDAR** és az **adapterkábele**.
- **LiDAR-gyűrű** (a fehér gyűrű, amely a LiDAR-t tartja).
- **Elemtartó** 6 db AA elemhez.
- Kétféle **M3-as csavar**: a *süllyesztett fejű* (lapos fejű) csavarok az alaplemez aljára
  kerülnek, a *lencsefejű imbuszcsavarok* (domború fejűek) minden máshová.

Szerszámok:

- Egy csillagcsavarhúzó a süllyesztett fejű csavarokhoz és a csavaros sorkapcsokhoz (elektromos is lehet, de nem kötelező).
- Egy imbuszkulcs vagy imbuszbit a lencsefejű imbuszcsavarokhoz.
- Egy blankolófogó.
- Egy USB-kábel az ESP32-höz.

![A készlet kirakva.](yt:6GtjAB19GP8@0:16)

!!! tip "Ha magad nyomtatod ki az alkatrészeket"
    A műanyag alkatrészek nyílt forráskódúak. A D függelék felsorolja a nyomtatási fájlokat és azt
    az egy szeletelőprogram-beállítást, amelyen múlik a siker.

## Kösd be a motorvezetékeket a panelbe

Először a csavaros sorkapcsokat kösd be, amíg a panel még szabadon a kezedben van.

1. Csavard ki teljesen a panel összes sorkapcsát.

![Nyisd ki teljesen az összes sorkapcsot.](frames/open_up_all_terminals.jpg)

2. Blankolj le 8–10 mm szigetelést egy motorvezeték végéről.
3. Hajtsd vissza a csupasz ereket a szigetelésre. A vastagabb vég jobban fog.
4. Dugd be a vezetéket úgy, hogy a csupasz erek **felfelé** nézzenek, és húzd meg a csavart.

<div class="pair" markdown="1">
![Dugd be a vezetéket, a fém legyen felül.](yt:6GtjAB19GP8@0:31)
![Húzd meg a sorkapocs csavarját.](frames/tighten_the_terminal_screw.jpg)
</div>

5. A többit ugyanígy kösd be, motoronként egy kábelt egy-egy motorsorkapocsba. Mindegyik vezetéket húzd meg óvatosan, hogy lásd, tart-e.

<div class="keep" markdown="1">
Mindkét motorsorkapocs sorrendje ugyanaz:

| Sorkapocs | M2 | M1 | GND | ENCA | ENCB | +Venc |
|---|---|---|---|---|---|---|
| Vezeték színe | piros | fehér | kék | zöld | sárga | fekete |
</div>

!!! note
    Ezek a jelenleg szállított kábelek színei. Az utánpótlásból érkező kábelek eltérhetnek; ilyenkor
    a dugó érintkezősorrendje és a panelen lévő sorkapocsfeliratok szerint haladj.

![Mindkét motorkábel bekötve.](frames/bdc-30p-with-motor-wires-attached-on-both-sides.jpg)

!!! warning
    A laza csavaros sorkapocs a leggyakoribb oka annak, hogy egy motor „nem működik”, gyakran azért,
    mert túl rövid a lecsupaszított vég. Ha bizonytalan vagy, blankold le 8–10 mm-nél hosszabban
    (lásd: [Hibaelhárítás](#troubleshooting-tips)).

## Szereld össze az alvázat

### Távtartók

1. Rögzítsd a négy **panel-távtartót**, vagyis a rövidebbeket, az alaplemezhez **süllyesztett fejű M3-as csavarokkal**. Mindegyik
   távtartó fülét az ábra szerint állítsd be: fogd meg kézzel a távtartót a fülével együtt, és óvatosan fordítsd a helyére.

<div class="pair" markdown="1">
![Rögzítsd a panel távtartóit.](frames/attach_board_posts_process.jpg)
![Mind a négy panel-távtartó a helyén.](frames/attach_board_posts_result.jpg)
</div>

2. Ugyanígy rögzítsd a négy hosszabb **LiDAR-távtartót** is, az ábra szerinti állásban.

<div class="pair" markdown="1">
![Rögzítsd a LiDAR távtartóit.](frames/attach_lidar_posts_process.jpg)
![A panel és a LiDAR távtartói a helyükön, az ábra szerinti állásban.](frames/attach_lidar_posts_result.jpg)
</div>

### Támasztógörgő

1. Rögzítsd a két **görgőtartót** az alaplemez hátuljához **lencsefejű M3-as imbuszcsavarokkal**, egy kicsit lazán hagyva.

<div class="pair" markdown="1">
![Rögzítsd a görgőtartókat.](frames/attach_caster_mounts_process.jpg)
![A görgőtartók a helyükön.](frames/attach_caster_mounts_result.jpg)
</div>

2. Told át a fém tengelyt a görgőn.
3. Illeszd a tengely végeit a két görgőtartóba.
4. Húzd meg a görgőtartók csavarjait.
5. Nyomd a görgőt az asztalhoz, és gurítsd az alaplemezt előre-hátra, amíg a görgő szabadon nem forog.

<div class="pair" markdown="1">
![Told át a tengelyt a görgőn.](frames/insert_roller_shaft_process.jpg)
![Illeszd a tengely végeit a görgőtartókba.](frames/attach_roller_process.jpg)
</div>

<div class="pair" markdown="1">
![A görgő a helyén, alulnézet.](frames/base_with_pcb_lidar_posts_and_roller_view_from_bottom.jpg)
![Húzd meg a görgőtartók csavarjait.](frames/tighten_caster_screws_process.jpg)
</div>

<div class="pair" markdown="1">
![Gurítsd az alaplemezt, hogy a görgő szabadon forogjon.](frames/loosen_the_roller_process.jpg)
![A távtartók és a görgő a helyükön, felülnézet.](frames/base_with_pcb_lidar_posts_and_roller_view_from_top.jpg)
</div>

### Motorok

1. Mindegyik motort tedd a bilincsébe úgy, hogy az elülső lapja egy síkban legyen a bilinccsel.
2. Mindegyik motort **három süllyesztett fejű M3-as csavarral** rögzítsd az alaplemezhez, a tengelyek kifelé nézzenek.
3. Ne húzd túl a csavarokat, mert meghajlíthatják a műanyag alaplemezt.

<div class="pair" markdown="1">
![Tedd a motort a motorbilincsbe.](yt:6GtjAB19GP8@1:42)
![Csavarozd a motort az alaplemezhez; ne húzd túl.](yt:6GtjAB19GP8@2:05)
</div>

![Mindkét motor a helyén, a tengelyek kifelé néznek.](yt:6GtjAB19GP8@2:08.5)

<div class="keep" markdown="1">
!!! update "A videó felvétele óta"
    Ellenőrizd, hogy egyik panel-távtartó füle se érjen hozzá a motorhoz. A motornak nyomódó
    távtartó megakaszthatja a motort, a beszorult motor pedig bekapcsoláskor leéghet. Ha mégis
    hozzáér, fordítsd el a távtartót, hogy a füle elforduljon a motortól.

![Ügyelj rá, hogy a panel-távtartó füle ne érjen a motorhoz.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)
</div>

!!! update "A videó felvétele óta"
    A meghajlott műanyag, az alaplemezt is beleértve, hozzáérhet a motor fogaskerekeihez vagy
    enkódertárcsájához, megállíthatja a motort, és leégetheti. A motorcsavarokat csak addig húzd
    meg, amíg éppen feszesek.

### Kerekek

1. Ellenőrizd, hogy egyik keréken se legyen szennyeződés.
2. Nyomd bele a gumiabroncsot körbe a kerék hornyába.

<div class="pair" markdown="1">
![Húzd fel az abroncsot a kerékre.](frames/attach_tire_process.jpg)
![Ujjaiddal nyomd bele az abroncsot a horonyba.](frames/press_tire_in_using_your_fingers.jpg)
</div>

3. Keresd meg a motortengely lapolt részét és a kerékagyban a hozzá illő lapos felületet.

<div class="pair" markdown="1">
![A motortengely lapolt része.](frames/motor_shaft_flat_being_pointed_out.jpg)
![A lapos felület a kerékagyban.](frames/wheel_shaft_pocket_flat_being_pointed_out.jpg)
</div>

4. Illeszd egymáshoz a két lapos felületet, és két kézzel nyomd a kereket teljesen a tengelyre.
5. Pörgesd meg kézzel mindkét kereket, és ellenőrizd, hogy nem súrlódnak-e.

![Két kézzel nyomd a kereket teljesen a tengelyre. Ellenőrizd, hogy a kerék szabadon forog-e.](frames/press_wheel_onto_shaft_fully_with_both_hands.jpg)

!!! update "A videó felvétele óta"
    A hajtóműbe került por vagy műanyagforgács beakaszthatja a fogaskerekeket, és leégetheti a
    motort. Ezért kell előbb megtisztítani a kerekeket és a kerékagyakat.

## Szereld fel a panelt

1. Illeszd mindegyik motorkábel dugóját a motor hátulján lévő csatlakozóhoz, és óvatosan nyomd be. Ha nem megy be, ne erőltesd, hanem ellenőrizd az illesztést.

<div class="pair" markdown="1">
![Illeszd a dugót a motor csatlakozójához.](frames/align_plug_with_the_motors_receptacle.jpg)
![Óvatosan nyomd be a dugót.](frames/press_plug_into_motor_receptable_gently.jpg)
</div>

2. Vezesd a kábeleket a panel alatt, és a motordugóknál óvatosan hajlítsd lefelé a vezetékeket.

![Vezesd a kábeleket a panel alatt. A motordugóknál óvatosan hajlítsd lefelé a vezetékeket.](yt:6GtjAB19GP8@2:50)

3. Rögzítsd a panelt a távtartókhoz **négy lencsefejű M3-as imbuszcsavarral**.

![Rögzítsd a panelt a távtartókhoz.](frames/attach_board_to_posts_using_screws.jpg)

!!! tip
    Mielőtt bedugod a kábeleket, nézd meg a motor csatlakozóját: a műanyag csatlakozóháza
    felcsúszhat a tüskékről. Lásd: [Hibaelhárítás](#troubleshooting-tips).

## Kösd be az elemtartót

1. Kösd az elemtartó vezetékeit a `+BAT`, `GND`, `ExtVmot` csavaros sorkapocsba: a pirosat a `+BAT`, a feketét a `GND` kapocsba.
2. **Bekapcsolás előtt** ellenőrizd a polaritást. Fordított polaritásnál leég a panel.
3. Ezúttal **ne** hajtsd vissza a lecsupaszított ereket; dugd be őket egyenesen.

![Az elemtartó vezetékei a csavaros sorkapocsban: piros a +BAT, fekete a GND kapocsba.](frames/positive_and_negative_battery_wires_attached_to_board_screw_terminals.jpg)


## Helyezd be az ESP32 modult

Dugd a **Maker's Pet ESP32-E 30 tűs fejlesztőmodult** a panel foglalatába úgy, hogy az
USB-csatlakozója az **elemtartó csavaros sorkapcsai** felé nézzen. Mielőtt teljesen benyomod,
ellenőrizd: fordítva rossz tápérintkezőkre kerül.

![Helyezd be az ESP32 modult. Ellenőrizd az irányát.](frames/check_the_module_orientation.jpg)

!!! note
    A készletet a Maker's Pet ESP32-E-vel tesztelem és támogatom, amely kompatibilis az eredeti
    30 tűs ESP32 DOIT DevKit v1-gyel. Más gyártók klónjai is működhetnek, de ezeket nem támogatom.

## Készítsd elő a LiDAR-t

1. Rögzítsd a **LiDAR-gyűrűt** a LiDAR-hoz **három lencsefejű M3-as imbuszcsavarral**, hézag nélkül.

<div class="pair" markdown="1">
![Rögzítsd a LiDAR-gyűrűt.](frames/attach_lidar_skirt.jpg)
![Ne maradjon hézag a gyűrű és a LiDAR között.](yt:6GtjAB19GP8@3:40.5)
</div>

## Elemek

1. Ellenőrizd, hogy a panel főkapcsolója **OFF** (kikapcsolt) állásban van.
2. Tegyél 6 db AA elemet a tartóba, és helyezd az alaplemezre az ábra szerint.

<div class="pair" markdown="1">
![Ellenőrizd, hogy a főkapcsoló OFF állásban van.](frames/make_sure_power_switch_is_off.jpg)
![Helyezd fel az elemtartót.](frames/place_the_battery.jpg)
</div>

!!! update "A videó felvétele óta: 18650-es akkutartós átalakítás"
    A BDC-30P **nem tölthető alkáli** elemekhez (6 db AA) készült, és nincs benne védelem az
    akkumulátorcellákhoz, amelyek helytelen kezelés esetén veszélyesek lehetnek. **Akkumulátort
    csak saját felelősségedre használj.**

    Ha mégis 2 cellás 18650-es akkutartót használsz (elfér a 120 mm-es alaplemezen):

    - Csak **védett** cellákat használj (rövidzár-, túláram-, túltöltés- és mélykisülés-védelemmel), **sorba** kötve.
    - A cellákat a tartón kívül, a saját töltődben töltsd.
    - Olyan cellákat válassz, amelyek körülbelül 3 A folyamatos és 5 A csúcsáramra készültek.
    - A hátsó távtartókat az alaplemez **külső tartalék furataiba** szereld.
    - Az akkutartó-ütközőt az akku mögé, a két tartalék furatba szereld két süllyesztett fejű M3-as csavarral.
    - Az új hátsó távtartó-pozíciókhoz illő **szélesebb LiDAR-gyűrűt** használd.

![A 18650-es akkutartós átalakítás.](https://makerspet.com/wp-content/uploads/2026/04/Mini_with_BDC_30P_18650_battery_holder.webp)

## Csatlakoztasd a LiDAR-t

1. Kösd a LiDAR adapterkábelének vezetékeit a panel `LIDAR` tüskesorára:

    | Tüske | GND | TX | PWM | +5V |
    |---|---|---|---|---|
    | Vezeték színe | fekete | sárga | piros | zöld |

    Az utánpótlásból érkező kábelek színe eltérhet; a tüskék feliratai szerint haladj.

![Kösd a LiDAR vezetékeit a panelre.](frames/connect_lidar_wires.jpg)

2. Illeszd a dugót a LiDAR csatlakozójához, és óvatosan nyomd be, amíg be nem kattan.
3. Hajtsd el rendezetten a vezetékeket, és tedd a LiDAR-t a robotra.

<div class="pair" markdown="1">
![Illeszd a dugót, és óvatosan nyomd be, amíg be nem kattan.](frames/align_plug_with_lidar_connector_and_push_plug_in_gently_until_click.jpg)
![Hajtsd el a vezetékeket, és tedd fel a LiDAR-t.](frames/fold_wires_and_place_lidar.jpg)
</div>

A LiDAR-t csak a firmware feltöltése után rögzítsd.


## Csatlakoztasd a számítógépedhez

Óvatosan tedd félre a LiDAR-t az asztalra úgy, hogy továbbra is csatlakozzon a panelhez, így
hozzáférsz az ESP32-E USB-csatlakozójához. Csatlakoztasd az ESP32-t USB-kábellel a számítógépedhez.
A robot készen áll a firmware feltöltésére.

![Készen áll a firmware feltöltésére!](yt:6GtjAB19GP8@4:32)

!!! tip
    Ha a számítógéped nem látja az ESP32-t, próbálj ki egy másik USB-kábelt. Egyes kábelek csak
    tápellátásra alkalmasak.

## Hibaelhárítási tippek {: #troubleshooting-tips }

**Nem jó a csavaros sorkapocs érintkezése.** Általában túl rövid a lecsupaszított vég. Blankold le
még hosszabban, mint a videóban.

![Blankold le a vezetékeket még hosszabban, mint az ábrán.](frames/even_longer_than_shown.jpg)

**Nem tart a csavar a műanyagban.** A túlhúzás kitépte a menetet. Nyomj egy kis faszilánkot a
furatba, és csavard vissza a csavart.

![A menet javításához dugj be egy faszilánkot.](frames/insert_a_splinter_to_fix_thread.jpg)

**Felcsúszott a motor csatlakozóháza.** A műanyag ház felcsúszhat, le a csatlakozó tüskéiről.
Mielőtt bedugod a kábelt, nyomd vissza teljesen.

![A csatlakozóház teljesen felcsúszott; nyomd vissza.](frames/slide_connector_housing_up_fully.jpg)

**Az egyik motor működik, a másik nem.** Cseréld fel a két motor bekötését. Ha a hiba átkerül a
másik oldalra, a motor (vagy a kábele) a hibás; ha marad, az adott oldal csavaros sorkapcsait
ellenőrizd.

![Cseréld fel a két motor bekötését.](frames/swap_two_motors_connections.jpg)

**Nézd meg a zöld enkóder-LED-eket.** Bekapcsolt elemekkel mindkét motor enkóderpanelén zöld
fénynek kell világítania. Ha az egyik nem világít, az az enkóder nem kap tápot: ellenőrizd az
elemeket, a kapcsolót, valamint a motor–kábel és a kábel–panel csatlakozást.

![Nézd meg a motorok enkóder-LED-jeit.](frames/check_motor_encoder_lights.jpg)

!!! update "A videó felvétele óta: további motorellenőrzések az útmutatóból"
    - Egyik **panel-távtartó füle se érjen a motorhoz** (lásd: *Motorok*).
    - A **főkapcsoló ON állásban van**, az elemtartó be van kötve, és az elemek nem merültek le. Az ESP32 táp-LED-jének világítania kell.
    - A motorvezetékek a **megfelelő csavaros sorkapcsokban** vannak, egyik sem szakadt vagy laza.
    - **Nincs szennyeződés a hajtóműben**; beakaszthatja a fogaskerekeket, és leégetheti a motort.
    - **A motorcsavarok nincsenek túlhúzva**; a meghajlott műanyag beakadhat a fogaskerekekbe vagy az enkódertárcsába.
    - Óvatosan forgasd meg a mágnest, hogy a motor belső tengelye forduljon. Szabadon kell forognia; ha nem, a motor vagy a hajtóműve beszorulhatott.
    - Az enkóder érzékelői elhajolhatnak, és hozzáérhetnek az enkóderkerékhez. Óvatosan hajlítsd vissza őket, és ellenőrizd, hogy az enkódermágnes szabadon forog-e.
    - Egyik kábel se súrolja a motor enkódermágnesét.

    Azokat az ellenőrzéseket, amelyekhez futó firmware és ROS2 kell (például ha a motor csak teljes
    sebességgel vagy csak egy irányba forog), az üzembe helyezésről szóló fejezet tartalmazza.

!!! update "A videó felvétele óta: az elemtartó be van kötve, mégsincs táp"
    - Ellenőrizd a panel ON/OFF kapcsolóját.
    - Ellenőrizd, hogy az elemtartó vezetékei a megfelelő sorkapcsokban vannak-e, és jól érintkeznek-e; mérd meg a feszültséget a panel tápsorkapcsán.
    - Ellenőrizd a **polaritást**. Fordított polaritásnál leég a panel.
    - Ellenőrizd, hogy az elemek jól érintkeznek-e a tartóban (a szorosan ülőket mozgasd meg), és mérd meg mindegyiket.

Következik a szoftverek telepítése és a firmware feltöltése.

![A kész robot. Jó építést!](frames/the_finished_robot.jpg)
