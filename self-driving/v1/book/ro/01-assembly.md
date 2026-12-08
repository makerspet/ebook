# 1. Asamblați robotul

Videoclip (în engleză): [How to Create a Self-Driving LiDAR Robot with Arduino, ESP32, ROS2](https://youtu.be/6GtjAB19GP8)
{: .video-link }

Veți lega motoarele la placa de comandă BDC-30P, veți asambla șasiul, veți monta ESP32-ul, bateriile
și LiDAR-ul și veți conecta ESP32-ul la calculator. Deocamdată nu aveți nevoie de niciun software.
Asamblarea durează cam o oră după ce știți pașii; pentru prima construcție, rezervați mai mult timp.

![Robotul terminat: ESP32, motoare N20 și LiDAR.](yt:6GtjAB19GP8@0:05)

!!! note
    Videoclipul prezintă instrucțiunile din februarie 2025. Casetele „De la înregistrarea
    videoclipului” adaugă corecturile ulterioare din ghidul de punere în funcțiune și depanare
    ([makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/)).

## Ce conține kitul și ce unelte vă trebuie

Așezați toate piesele pe masă înainte de a începe:

- **Baza** (rotundă, albă).
- **Distanțierele plăcii** (4) și **distanțierele LiDAR-ului** (4).
- **Suporturile rolei** (2), **rola** și **axul ei metalic**.
- **Bridele de motor** (2) și două **motoreductoare N20 cu encodere**.
- **Roți** (2) și **anvelope** (2).
- **Cabluri de motor** (2): cu o mufă la un capăt și fire libere la celălalt.
- **Placa de comandă BDC-30P** (open source).
- **Modulul de dezvoltare Maker's Pet ESP32-E cu 30 de pini**, compatibil cu originalul ESP32 DOIT DevKit v1 cu 30 de pini.
- **LiDAR-ul LDROBOT LD14P** și **cablul adaptor** al acestuia.
- **Inelul LiDAR-ului** (inelul alb care ține LiDAR-ul).
- **Suportul de baterii** pentru 6 baterii AA.
- **Șuruburi M3** de două feluri: șuruburile *cu cap înecat* (cap plat) se pun pe partea de jos a
  bazei; șuruburile *cu cap semirotund și locaș hexagonal* (cap rotunjit) se pun în rest.

Unelte:

- O șurubelniță Phillips (în cruce) pentru șuruburile cu cap înecat și clemele cu șurub (una electrică este opțională).
- O cheie imbus sau un bit imbus pentru șuruburile cu cap semirotund.
- Un clește de dezizolat.
- Un cablu USB pentru ESP32.

![Kitul, cu piesele așezate pe masă.](yt:6GtjAB19GP8@0:16)

!!! tip "Imprimați singuri piesele"
    Piesele din plastic sunt open source. Anexa D enumeră fișierele de imprimare și singura setare
    de slicer care contează.

## Conectați firele motoarelor la placă

Legați mai întâi clemele cu șurub, cât timp placa e încă liberă în mână.

1. Deșurubați complet toate clemele plăcii.

![Deschideți complet toate clemele.](frames/open_up_all_terminals.jpg)

2. Dezizolați 8–10 mm dintr-un fir al motorului.
3. Îndoiți firele de cupru goale înapoi peste izolație. Capătul mai gros se prinde mai bine.
4. Introduceți firul cu cuprul gol orientat **în sus** și strângeți șurubul.

<div class="pair" markdown="1">
![Introduceți firul cu metalul deasupra.](yt:6GtjAB19GP8@0:31)
![Strângeți șurubul clemei.](frames/tighten_the_terminal_screw.jpg)
</div>

5. Conectați restul firelor la fel, câte un cablu de motor pentru fiecare bloc de cleme al unui motor. Trageți ușor de fiecare fir ca să verificați că ține.

<div class="keep" markdown="1">
Ambele blocuri de cleme ale motoarelor folosesc aceeași ordine:

| Clemă | M2 | M1 | GND | ENCA | ENCB | +Venc |
|---|---|---|---|---|---|---|
| Culoarea firului | roșu | alb | albastru | verde | galben | negru |
</div>

!!! note
    Acestea sunt culorile cablurilor livrate acum. Cablurile din loturile noi pot avea alte culori;
    în acest caz, luați-vă după ordinea pinilor de pe mufă și după marcajele clemelor de pe placă.

![Ambele cabluri de motor conectate.](frames/bdc-30p-with-motor-wires-attached-on-both-sides.jpg)

!!! warning
    O clemă cu șurub slăbită este cea mai frecventă cauză a unui motor care „nu merge”, adesea
    pentru că porțiunea dezizolată e prea scurtă. Dacă aveți dubii, dezizolați mai mult de 8–10 mm
    (vezi [Depanare](#troubleshooting-tips)).

## Asamblați șasiul

### Distanțierele

1. Prindeți de bază cele patru **distanțiere ale plăcii**, cele mai scurte, cu **șuruburi M3 cu cap înecat**. Orientați
   lamela fiecărui distanțier ca în imagine: apucați cu mâna distanțierul și lamela lui și rotiți-l cu grijă în poziție.

<div class="pair" markdown="1">
![Prindeți distanțierele plăcii.](frames/attach_board_posts_process.jpg)
![Toate cele patru distanțiere ale plăcii la locul lor.](frames/attach_board_posts_result.jpg)
</div>

2. Prindeți la fel cele patru **distanțiere ale LiDAR-ului**, mai lungi, orientate ca în imagine.

<div class="pair" markdown="1">
![Prindeți distanțierele LiDAR-ului.](frames/attach_lidar_posts_process.jpg)
![Distanțierele plăcii și ale LiDAR-ului la locul lor, orientate ca în imagine.](frames/attach_lidar_posts_result.jpg)
</div>

### Rola

1. Prindeți cele două **suporturi ale rolei** în spatele bazei cu **șuruburi M3 cu cap semirotund și locaș hexagonal**, lăsate ușor slăbite.

<div class="pair" markdown="1">
![Prindeți suporturile rolei.](frames/attach_caster_mounts_process.jpg)
![Suporturile rolei la locul lor.](frames/attach_caster_mounts_result.jpg)
</div>

2. Treceți axul metalic prin rolă.
3. Așezați capetele axului în cele două suporturi ale rolei.
4. Strângeți șuruburile suporturilor rolei.
5. Apăsați rola pe masă și rulați baza înainte și înapoi până când rola se învârte liber.

<div class="pair" markdown="1">
![Treceți axul prin rolă.](frames/insert_roller_shaft_process.jpg)
![Așezați capetele axului în suporturile rolei.](frames/attach_roller_process.jpg)
</div>

<div class="pair" markdown="1">
![Rola la locul ei, văzută de jos.](frames/base_with_pcb_lidar_posts_and_roller_view_from_bottom.jpg)
![Strângeți șuruburile suporturilor rolei.](frames/tighten_caster_screws_process.jpg)
</div>

<div class="pair" markdown="1">
![Rulați baza ca să se miște rola liber.](frames/loosen_the_roller_process.jpg)
![Distanțierele și rola la locul lor, văzute de sus.](frames/base_with_pcb_lidar_posts_and_roller_view_from_top.jpg)
</div>

### Motoarele

1. Introduceți fiecare motor în brida lui, cu fața din față la nivel cu brida.
2. Prindeți fiecare motor de bază cu **trei șuruburi M3 cu cap înecat**, cu axele spre exterior.
3. Nu strângeți prea tare; baza de plastic se poate îndoi.

<div class="pair" markdown="1">
![Introduceți motorul în bridă.](yt:6GtjAB19GP8@1:42)
![Înșurubați motorul pe bază; nu strângeți prea tare.](yt:6GtjAB19GP8@2:05)
</div>

![Ambele motoare montate, cu axele spre exterior.](yt:6GtjAB19GP8@2:08.5)

<div class="keep" markdown="1">
!!! update "De la înregistrarea videoclipului"
    Verificați ca nicio lamelă a distanțierelor plăcii să nu atingă un motor. Un distanțier care
    apasă pe un motor îl poate bloca, iar un motor blocat se poate arde când este alimentat. Dacă se
    întâmplă, rotiți distanțierul ca să-i îndepărtați lamela.

![Asigurați-vă că lamela distanțierului plăcii nu atinge motorul.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)
</div>

!!! update "De la înregistrarea videoclipului"
    Plasticul îndoit, inclusiv baza, poate freca de angrenajele motorului sau de discul encoderului,
    poate bloca motorul și îl poate arde. Strângeți șuruburile motorului doar până stau ferm.

### Roțile

1. Asigurați-vă că roțile nu au impurități.
2. Apăsați câte o anvelopă în canalul fiecărei roți, de jur împrejur.

<div class="pair" markdown="1">
![Puneți anvelopa pe roată.](frames/attach_tire_process.jpg)
![Apăsați anvelopa în canal cu degetele.](frames/press_tire_in_using_your_fingers.jpg)
</div>

3. Găsiți porțiunea plată de pe axul motorului și porțiunea plată corespunzătoare din butucul roții.

<div class="pair" markdown="1">
![Porțiunea plată de pe axul motorului.](frames/motor_shaft_flat_being_pointed_out.jpg)
![Porțiunea plată din butucul roții.](frames/wheel_shaft_pocket_flat_being_pointed_out.jpg)
</div>

4. Aliniați porțiunile plate și apăsați roata complet pe ax, cu ambele mâini.
5. Învârtiți fiecare roată cu mâna ca să verificați că nu freacă.

![Apăsați roata complet pe ax cu ambele mâini. Verificați că roata se învârte.](frames/press_wheel_onto_shaft_fully_with_both_hands.jpg)

!!! update "De la înregistrarea videoclipului"
    Nisipul sau așchiile de plastic din reductor pot bloca angrenajele și pot arde motorul. De aceea
    curățați mai întâi roțile și butucii.

## Montați placa

1. Aliniați mufa fiecărui cablu de motor cu conectorul din spatele motorului și apăsați-o ușor. Dacă nu intră, verificați alinierea în loc să forțați.

<div class="pair" markdown="1">
![Aliniați mufa cu conectorul motorului.](frames/align_plug_with_the_motors_receptacle.jpg)
![Apăsați ușor mufa.](frames/press_plug_into_motor_receptable_gently.jpg)
</div>

2. Treceți cablurile pe sub placă și îndoiți ușor firele în jos lângă mufele motoarelor.

![Treceți cablurile pe sub placă. Îndoiți ușor firele în jos lângă mufele motoarelor.](yt:6GtjAB19GP8@2:50)

3. Prindeți placa de distanțiere cu **patru șuruburi M3 cu cap semirotund și locaș hexagonal**.

![Prindeți placa de distanțiere.](frames/attach_board_to_posts_using_screws.jpg)

!!! tip
    Înainte de a conecta fiecare cablu, verificați conectorul motorului: carcasa lui de plastic poate
    aluneca în sus de pe pini. Vezi [Depanare](#troubleshooting-tips).

## Conectați bateriile

1. Conectați firele suportului de baterii la clema cu șurub `+BAT`, `GND`, `ExtVmot`: roșu la `+BAT`, negru la `GND`.
2. Verificați polaritatea **înainte** de pornire. Polaritatea inversată arde placa.
3. De data aceasta, **nu** îndoiți înapoi firele dezizolate; introduceți-le drept.

![Firele bateriilor în clema cu șurub: roșu la +BAT, negru la GND.](frames/positive_and_negative_battery_wires_attached_to_board_screw_terminals.jpg)


## Introduceți modulul ESP32

Introduceți **modulul de dezvoltare Maker's Pet ESP32-E cu 30 de pini** în soclul plăcii, cu
conectorul USB spre **clemele cu șurub ale bateriilor**. Verificați înainte de a-l apăsa complet:
montat invers, primește alimentarea pe pinii greșiți.

![Introduceți modulul ESP32. Verificați orientarea.](frames/check_the_module_orientation.jpg)

!!! note
    Testez kitul și ofer suport pentru el cu Maker's Pet ESP32-E, compatibil cu originalul ESP32
    DOIT DevKit v1 cu 30 de pini. Clonele altor producători ar putea funcționa, dar nu le ofer suport.

## Pregătiți LiDAR-ul

1. Prindeți **inelul LiDAR-ului** de LiDAR cu **trei șuruburi M3 cu cap semirotund și locaș hexagonal**, fără să lăsați spații.

<div class="pair" markdown="1">
![Prindeți inelul LiDAR-ului.](frames/attach_lidar_skirt.jpg)
![Fără spații între inel și LiDAR.](yt:6GtjAB19GP8@3:40.5)
</div>

## Bateriile

1. Asigurați-vă că întrerupătorul de alimentare al plăcii este pe **OFF**.
2. Puneți 6 baterii AA în suport și așezați-l pe bază ca în imagine.

<div class="pair" markdown="1">
![Asigurați-vă că întrerupătorul de alimentare este pe OFF.](frames/make_sure_power_switch_is_off.jpg)
![Așezați suportul de baterii.](frames/place_the_battery.jpg)
</div>

!!! update "De la înregistrarea videoclipului: modificare cu suport de acumulatori 18650"
    BDC-30P este proiectată pentru baterii **alcaline nereîncărcabile** (6 × AA) și nu are
    protecție pentru celulele reîncărcabile, care pot fi periculoase dacă sunt manevrate greșit.
    **Folosirea acumulatorilor se face pe propriul risc.**

    Dacă totuși folosiți un suport pentru 2 acumulatori 18650 (încape pe baza de 120 mm):

    - Folosiți numai acumulatori **protejați** (protecție la scurtcircuit, supracurent, supraîncărcare și descărcare excesivă), conectați **în serie**.
    - Încărcați acumulatorii scoși din suport, în propriul încărcător.
    - Alegeți acumulatori de aproximativ 3 A în regim continuu și 5 A de vârf.
    - Montați distanțierele din spate în **găurile libere exterioare** ale bazei.
    - Montați opritorul suportului de acumulatori în spatele acestora, în cele două găuri libere, cu două șuruburi M3 cu cap înecat.
    - Folosiți **inelul LiDAR-ului mai lat**, potrivit noilor poziții ale distanțierelor din spate.

![Modificarea cu suport de acumulatori 18650.](https://makerspet.com/wp-content/uploads/2026/04/Mini_with_BDC_30P_18650_battery_holder.webp)

## Conectați LiDAR-ul

1. Conectați firele cablului adaptor al LiDAR-ului la conectorul cu pini `LIDAR` al plăcii:

    | Pin | GND | TX | PWM | +5V |
    |---|---|---|---|---|
    | Culoarea firului | negru | galben | roșu | verde |

    Cablurile din loturile noi pot avea alte culori; luați-vă după marcajele pinilor.

![Conectați firele LiDAR-ului la placă.](frames/connect_lidar_wires.jpg)

2. Aliniați mufa cu conectorul LiDAR-ului și împingeți-o ușor până face clic.
3. Strângeți frumos firele și așezați LiDAR-ul pe robot.

<div class="pair" markdown="1">
![Aliniați mufa și împingeți-o ușor până face clic.](frames/align_plug_with_lidar_connector_and_push_plug_in_gently_until_click.jpg)
![Strângeți firele și așezați LiDAR-ul.](frames/fold_wires_and_place_lidar.jpg)
</div>

Nu fixați LiDAR-ul decât după încărcarea firmware-ului.


## Conectați robotul la calculator

Puneți LiDAR-ul cu grijă deoparte pe masă, tot conectat la placă, ca să ajungeți la conectorul USB
al ESP32-E-ului. Conectați ESP32-ul la calculator cu un cablu USB. Robotul este gata pentru
încărcarea firmware-ului.

![Gata pentru încărcarea firmware-ului!](yt:6GtjAB19GP8@4:32)

!!! tip
    Dacă calculatorul nu vede ESP32-ul, încercați alt cablu USB. Unele transmit doar alimentarea.

## Sfaturi de depanare {: #troubleshooting-tips }

**O conexiune la clema cu șurub nu ține.** De obicei porțiunea dezizolată e prea scurtă.
Dezizolați-o chiar mai mult decât în videoclip.

![Dezizolați firele chiar mai mult decât în imagine.](frames/even_longer_than_shown.jpg)

**Un șurub nu se mai prinde în plastic.** Strângerea prea tare a stricat filetul. Introduceți o
așchie mică de lemn în gaură și înșurubați din nou șurubul.

![Introduceți o așchie de lemn ca să refaceți filetul.](frames/insert_a_splinter_to_fix_thread.jpg)

**Carcasa conectorului motorului a alunecat în sus.** Carcasa de plastic poate aluneca în sus, de
pe pinii conectorului. Apăsați-o complet la loc înainte de a conecta cablul.

![Carcasa conectorului a alunecat complet în sus; apăsați-o la loc.](frames/slide_connector_housing_up_fully.jpg)

**Un motor merge, celălalt nu.** Inversați conexiunile celor două motoare. Dacă problema trece pe
cealaltă parte, de vină e motorul (sau cablul lui); dacă rămâne pe aceeași parte, verificați
clemele cu șurub de pe partea respectivă.

![Inversați conexiunile celor două motoare.](frames/swap_two_motors_connections.jpg)

**Verificați LED-urile verzi ale encoderelor.** Cu bateriile pornite, placa encoderului fiecărui
motor trebuie să aibă un LED verde aprins. Dacă unul e stins, encoderul respectiv nu are
alimentare: verificați bateriile, întrerupătorul și conexiunile motor–cablu și cablu–placă.

![Verificați LED-urile encoderelor motoarelor.](frames/check_motor_encoder_lights.jpg)

!!! update "De la înregistrarea videoclipului: alte verificări ale motoarelor din ghid"
    - Nicio **lamelă a distanțierelor plăcii nu atinge un motor** (vezi *Motoarele*).
    - **Întrerupătorul de alimentare este pe ON**, bateriile sunt conectate și nu sunt descărcate. LED-ul de alimentare al ESP32-ului trebuie să fie aprins.
    - Firele motoarelor sunt în **clemele cu șurub corecte**, niciunul rupt sau slăbit.
    - **Fără impurități în reductor**; pot bloca angrenajele și pot arde motorul.
    - **Șuruburile motoarelor nu sunt strânse prea tare**; plasticul îndoit poate atinge angrenajele sau discul encoderului.
    - Rotiți ușor magnetul ca să învârtiți axul interior al motorului. Trebuie să se învârtă liber; dacă nu, motorul sau reductorul lui poate fi blocat.
    - Senzorii encoderului se pot îndoi și pot atinge roata encoderului. Îndoiți-i la loc cu grijă și verificați că magnetul encoderului se învârte liber.
    - Niciun cablu nu freacă de magnetul encoderului unui motor.

    Verificările care necesită firmware-ul și ROS2 pornite, de exemplu un motor care se învârte
    doar la viteză maximă sau doar într-o direcție, sunt în capitolul despre punerea în funcțiune.

!!! update "De la înregistrarea videoclipului: bateriile sunt conectate, dar nu există alimentare"
    - Verificați întrerupătorul ON/OFF al plăcii.
    - Verificați că firele bateriilor sunt în clemele corecte și fac contact bun; măsurați tensiunea la clema de alimentare a plăcii.
    - Verificați **polaritatea**. Polaritatea inversată arde placa.
    - Verificați că bateriile fac contact bun în suport (mișcați-le pe cele strânse) și măsurați-le pe fiecare.

În continuare, instalați software-ul și încărcați firmware-ul.

![Robotul terminat. Spor la construit!](frames/the_finished_robot.jpg)
