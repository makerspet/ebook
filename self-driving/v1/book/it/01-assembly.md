# 1. Assembla il robot

Video (in inglese): [How to Create a Self-Driving LiDAR Robot with Arduino, ESP32, ROS2](https://youtu.be/6GtjAB19GP8)
{: .video-link }

Collegherai i motori alla scheda driver BDC-30P, monterai il telaio, sistemerai l'ESP32, le pile e
il LiDAR, e collegherai l'ESP32 al computer. Per ora non serve alcun software. Il montaggio richiede
circa un'ora quando conosci i passaggi; per la prima volta calcola più tempo.

![Il robot finito: ESP32, motori N20 e LiDAR.](yt:6GtjAB19GP8@0:05)

!!! note
    Il video mostra le istruzioni di febbraio 2025. I riquadri "Dopo la registrazione del video"
    aggiungono le correzioni successive tratte dalla guida alla messa in funzione e alla risoluzione
    dei problemi ([makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/)).

## Contenuto del kit e attrezzi necessari

Disponi tutto sul tavolo prima di iniziare:

- **Base** (rotonda, bianca).
- **Distanziali della scheda** (4) e **distanziali del LiDAR** (4).
- **Supporti del rullo** (2), il **rullo** e il suo **asse metallico**.
- **Staffe del motore** (2) e due **motoriduttori N20 con encoder**.
- **Ruote** (2) e **pneumatici** (2).
- **Cavi dei motori** (2): un connettore da un lato, fili liberi dall'altro.
- **Scheda driver BDC-30P** (open source).
- **Modulo di sviluppo Maker's Pet ESP32-E a 30 pin**, compatibile con l'originale ESP32 DOIT DevKit v1 a 30 pin.
- **LiDAR LDROBOT LD14P** e il suo **cavo adattatore**.
- **Anello del LiDAR** (l'anello bianco che regge il LiDAR).
- **Portabatterie** per 6 pile AA.
- **Viti M3** di due tipi: le viti *a testa svasata* (testa piatta) vanno sotto la base; le viti *a
  testa bombata con esagono incassato* (testa arrotondata) vanno ovunque altrove.

Attrezzi:

- Un cacciavite a croce per le viti a testa svasata e i morsetti a vite (uno elettrico è facoltativo).
- Una chiave a brugola o un inserto esagonale per le viti a testa bombata.
- Uno spelafili.
- Un cavo USB per l'ESP32.

![Il kit disposto sul tavolo.](yt:6GtjAB19GP8@0:16)

!!! tip "Stampare le parti da solo"
    Le parti in plastica sono open source. L'appendice D elenca i file di stampa e l'unica
    impostazione dello slicer che conta.

## Collega i fili dei motori alla scheda

Cabla prima i morsetti a vite, mentre hai la scheda libera in mano.

1. Svita completamente tutti i morsetti della scheda.

![Apri completamente tutti i morsetti.](frames/open_up_all_terminals.jpg)

2. Spela 8–10 mm di isolante da un filo del motore.
3. Ripiega i trefoli scoperti all'indietro sopra l'isolante. L'estremità più spessa fa più presa.
4. Inserisci il filo con i trefoli scoperti rivolti **verso l'alto** e stringi la vite.

<div class="pair" markdown="1">
![Inserisci il filo con il metallo sopra.](yt:6GtjAB19GP8@0:31)
![Stringi la vite del morsetto.](frames/tighten_the_terminal_screw.jpg)
</div>

5. Collega gli altri allo stesso modo, un cavo motore per ogni morsettiera motore. Tira leggermente ogni filo per verificare che tenga.

<div class="keep" markdown="1">
Entrambe le morsettiere dei motori seguono lo stesso ordine:

| Morsetto | M2 | M1 | GND | ENCA | ENCB | +Venc |
|---|---|---|---|---|---|---|
| Colore del filo | rosso | bianco | blu | verde | giallo | nero |
</div>

!!! note
    Questi sono i colori dei cavi spediti attualmente. I cavi dei nuovi lotti possono essere
    diversi; in tal caso, segui l'ordine dei pin sul connettore e le etichette dei morsetti sulla
    scheda.

![Entrambi i cavi dei motori collegati.](frames/bdc-30p-with-motor-wires-attached-on-both-sides.jpg)

!!! warning
    Un morsetto a vite allentato è la causa più comune di un motore che "non funziona", spesso perché
    la parte spelata è troppo corta. Nel dubbio, spela più di 8–10 mm (vedi
    [Risoluzione dei problemi](#troubleshooting-tips)).

## Monta il telaio

### Distanziali

1. Fissa alla base i quattro **distanziali della scheda**, quelli più corti, con **viti M3 a testa svasata**. Orienta la
   linguetta di ogni distanziale come in figura: afferra a mano il distanziale e la sua linguetta e ruotalo con cura in posizione.

<div class="pair" markdown="1">
![Fissa i distanziali della scheda.](frames/attach_board_posts_process.jpg)
![Tutti e quattro i distanziali della scheda in posizione.](frames/attach_board_posts_result.jpg)
</div>

2. Fissa allo stesso modo i quattro **distanziali del LiDAR**, più lunghi, orientati come in figura.

<div class="pair" markdown="1">
![Fissa i distanziali del LiDAR.](frames/attach_lidar_posts_process.jpg)
![Distanziali della scheda e del LiDAR in posizione, orientati come in figura.](frames/attach_lidar_posts_result.jpg)
</div>

### Rullo

1. Fissa i due **supporti del rullo** sul retro della base con **viti M3 a testa bombata**, lasciandoli leggermente lenti.

<div class="pair" markdown="1">
![Fissa i supporti del rullo.](frames/attach_caster_mounts_process.jpg)
![Supporti del rullo in posizione.](frames/attach_caster_mounts_result.jpg)
</div>

2. Infila l'asse metallico nel rullo.
3. Inserisci le estremità dell'asse nei due supporti del rullo.
4. Stringi le viti dei supporti del rullo.
5. Premi il rullo contro il tavolo e fai scorrere la base avanti e indietro finché non gira liberamente.

<div class="pair" markdown="1">
![Infila l'asse nel rullo.](frames/insert_roller_shaft_process.jpg)
![Inserisci le estremità dell'asse nei supporti del rullo.](frames/attach_roller_process.jpg)
</div>

<div class="pair" markdown="1">
![Rullo in posizione, vista dal basso.](frames/base_with_pcb_lidar_posts_and_roller_view_from_bottom.jpg)
![Stringi le viti dei supporti del rullo.](frames/tighten_caster_screws_process.jpg)
</div>

<div class="pair" markdown="1">
![Fai scorrere la base per sbloccare il rullo.](frames/loosen_the_roller_process.jpg)
![Distanziali e rullo in posizione, vista dall'alto.](frames/base_with_pcb_lidar_posts_and_roller_view_from_top.jpg)
</div>

### Motori

1. Inserisci ogni motore nella sua staffa, con la faccia anteriore a filo della staffa.
2. Fissa ogni motore alla base con **tre viti M3 a testa svasata**, con gli alberi rivolti verso l'esterno.
3. Non stringere troppo: puoi piegare la base di plastica.

<div class="pair" markdown="1">
![Inserisci il motore nella staffa del motore.](yt:6GtjAB19GP8@1:42)
![Avvita il motore alla base senza stringere troppo.](yt:6GtjAB19GP8@2:05)
</div>

![Entrambi i motori montati, alberi rivolti verso l'esterno.](yt:6GtjAB19GP8@2:08.5)

<div class="keep" markdown="1">
!!! update "Dopo la registrazione del video"
    Controlla che nessuna linguetta dei distanziali della scheda tocchi un motore. Un distanziale
    che preme su un motore può bloccarlo, e un motore bloccato può bruciarsi quando viene
    alimentato. Se succede, ruota il distanziale per allontanarne la linguetta.

![Assicurati che la linguetta del distanziale della scheda non tocchi il motore.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)
</div>

!!! update "Dopo la registrazione del video"
    La plastica piegata, compresa la base, può sfregare contro gli ingranaggi o il disco
    dell'encoder, bloccare il motore e bruciarlo. Stringi le viti dei motori solo quanto basta.

### Ruote

1. Assicurati che ogni ruota sia pulita da residui.
2. Inserisci un pneumatico nella scanalatura di ogni ruota, lungo tutta la circonferenza.

<div class="pair" markdown="1">
![Monta il pneumatico sulla ruota.](frames/attach_tire_process.jpg)
![Spingi il pneumatico nella scanalatura con le dita.](frames/press_tire_in_using_your_fingers.jpg)
</div>

3. Individua la parte piatta sull'albero del motore e quella corrispondente nel mozzo della ruota.

<div class="pair" markdown="1">
![La parte piatta sull'albero del motore.](frames/motor_shaft_flat_being_pointed_out.jpg)
![La parte piatta nel mozzo della ruota.](frames/wheel_shaft_pocket_flat_being_pointed_out.jpg)
</div>

4. Allinea le parti piatte e spingi la ruota fino in fondo sull'albero con entrambe le mani.
5. Gira ogni ruota a mano per verificare che non sfreghi.

![Spingi la ruota fino in fondo sull'albero con entrambe le mani. Controlla che giri.](frames/press_wheel_onto_shaft_fully_with_both_hands.jpg)

!!! update "Dopo la registrazione del video"
    Sporcizia o trucioli di plastica nel riduttore possono bloccare gli ingranaggi e bruciare il
    motore. Per questo pulisci prima le ruote e i mozzi.

## Monta la scheda

1. Allinea il connettore di ogni cavo motore con la presa sul retro del motore e inseriscilo delicatamente. Se non entra, controlla l'allineamento invece di forzare.

<div class="pair" markdown="1">
![Allinea il connettore con la presa del motore.](frames/align_plug_with_the_motors_receptacle.jpg)
![Inserisci delicatamente il connettore.](frames/press_plug_into_motor_receptable_gently.jpg)
</div>

2. Fai passare i cavi sotto la scheda e piega delicatamente i fili verso il basso all'altezza dei connettori dei motori.

![Fai passare i cavi sotto la scheda. Piega delicatamente i fili verso il basso ai connettori dei motori.](yt:6GtjAB19GP8@2:50)

3. Fissa la scheda ai distanziali con **quattro viti M3 a testa bombata**.

![Fissa la scheda ai distanziali.](frames/attach_board_to_posts_using_screws.jpg)

!!! tip
    Prima di collegare ogni cavo, controlla il connettore del motore: il suo involucro di plastica
    può scivolare verso l'alto e sfilarsi dai pin. Vedi [Risoluzione dei problemi](#troubleshooting-tips).

## Collega la batteria

1. Collega i fili del portabatterie al morsetto a vite `+BAT`, `GND`, `ExtVmot`: rosso su `+BAT`, nero su `GND`.
2. Controlla la polarità **prima** di accendere. La polarità invertita brucia la scheda.
3. Questa volta **non** ripiegare i conduttori spelati; inseriscili diritti.

![Fili del portabatterie nel morsetto a vite: rosso su +BAT, nero su GND.](frames/positive_and_negative_battery_wires_attached_to_board_screw_terminals.jpg)


## Inserisci il modulo ESP32

Inserisci il **modulo di sviluppo Maker's Pet ESP32-E a 30 pin** nello zoccolo della scheda, con il
connettore USB rivolto verso i **morsetti a vite della batteria**. Controlla prima di spingerlo fino
in fondo: al contrario, riceve l'alimentazione sui pin sbagliati.

![Inserisci il modulo ESP32. Controlla l'orientamento.](frames/check_the_module_orientation.jpg)

!!! note
    Collaudo e supporto il kit con il Maker's Pet ESP32-E, compatibile con l'originale ESP32 DOIT
    DevKit v1 a 30 pin. I cloni di altri produttori potrebbero funzionare, ma non sono supportati.

## Prepara il LiDAR

1. Fissa l'**anello del LiDAR** al LiDAR con **tre viti M3 a testa bombata**, senza lasciare spazi.

<div class="pair" markdown="1">
![Fissa l'anello del LiDAR.](frames/attach_lidar_skirt.jpg)
![Nessuno spazio tra anello e LiDAR.](yt:6GtjAB19GP8@3:40.5)
</div>

## Pile

1. Assicurati che l'interruttore di accensione della scheda sia su **OFF**.
2. Inserisci 6 pile AA nel portabatterie e posizionalo sulla base come in figura.

<div class="pair" markdown="1">
![Assicurati che l'interruttore di accensione sia su OFF.](frames/make_sure_power_switch_is_off.jpg)
![Posiziona il portabatterie.](frames/place_the_battery.jpg)
</div>

!!! update "Dopo la registrazione del video: modifica con portabatterie per 18650 ricaricabili"
    La BDC-30P è progettata per pile **alcaline non ricaricabili** (6 × AA) e non ha protezioni per
    le celle ricaricabili, che possono essere pericolose se maneggiate male. **Usare batterie
    ricaricabili è a tuo rischio.**

    Se usi comunque un portabatterie per due celle 18650 (entra nella base da 120 mm):

    - Usa solo celle **protette** (protezione da cortocircuito, sovracorrente, sovraccarica e scarica eccessiva), collegate **in serie**.
    - Ricarica le celle fuori dal portabatterie, con un tuo caricabatterie.
    - Scegli celle da circa 3 A continui e 5 A di picco.
    - Monta i distanziali posteriori nei **fori di riserva esterni** della base.
    - Monta il fermo del portabatterie dietro la batteria nei due fori di riserva, con due viti M3 a testa svasata.
    - Usa l'**anello del LiDAR più largo**, adatto alle nuove posizioni dei distanziali posteriori.

![La modifica con portabatterie per 18650.](https://makerspet.com/wp-content/uploads/2026/04/Mini_with_BDC_30P_18650_battery_holder.webp)

## Collega il LiDAR

1. Collega i fili del cavo adattatore del LiDAR al connettore `LIDAR` della scheda:

    | Pin del connettore | GND | TX | PWM | +5V |
    |---|---|---|---|---|
    | Colore del filo | nero | giallo | rosso | verde |

    I cavi dei nuovi lotti possono avere altri colori; segui le etichette dei pin.

![Collega i fili del LiDAR alla scheda.](frames/connect_lidar_wires.jpg)

2. Allinea il connettore con la presa del LiDAR e spingilo delicatamente finché non scatta.
3. Ripiega ordinatamente i fili e posiziona il LiDAR sul robot.

<div class="pair" markdown="1">
![Allinea il connettore e spingilo delicatamente finché non scatta.](frames/align_plug_with_lidar_connector_and_push_plug_in_gently_until_click.jpg)
![Ripiega i fili e posiziona il LiDAR.](frames/fold_wires_and_place_lidar.jpg)
</div>

Non fissare il LiDAR finché non hai caricato il firmware.


## Collega il robot al computer

Appoggia con cura il LiDAR di lato sul tavolo, sempre collegato alla scheda, per raggiungere il
connettore USB dell'ESP32-E. Collega l'ESP32 al computer con un cavo USB. Il robot è pronto per il
caricamento del firmware.

![Pronto per caricare il firmware!](yt:6GtjAB19GP8@4:32)

!!! tip
    Se il computer non vede l'ESP32, prova un altro cavo USB. Alcuni portano solo l'alimentazione.

## Consigli per la risoluzione dei problemi {: #troubleshooting-tips }

**Un collegamento a morsetto non funziona.** Di solito la parte spelata è troppo corta. Spelala
ancora più lunga che nel video.

![Spela i fili ancora più lunghi di quanto mostrato.](frames/even_longer_than_shown.jpg)

**Una vite non tiene nella plastica.** Stringendo troppo hai spanato il filetto. Infila una piccola
scheggia di legno nel foro e riavvita la vite.

![Inserisci una scheggia di legno per ripristinare il filetto.](frames/insert_a_splinter_to_fix_thread.jpg)

**L'involucro del connettore del motore è scivolato verso l'alto.** L'involucro di plastica può
scivolare verso l'alto e sfilarsi dai pin del connettore. Rispingilo giù fino in fondo prima di
collegare il cavo.

![L'involucro del connettore è scivolato completamente in alto; rispingilo giù.](frames/slide_connector_housing_up_fully.jpg)

**Un motore funziona, l'altro no.** Scambia i collegamenti dei due motori. Se il problema cambia
lato, la colpa è del motore (o del suo cavo); se resta sullo stesso lato, controlla i morsetti a
vite di quel lato.

![Scambia i collegamenti dei due motori.](frames/swap_two_motors_connections.jpg)

**Controlla le luci verdi degli encoder.** Con la batteria accesa, la scheda dell'encoder di ogni
motore dovrebbe mostrare una luce verde. Se una è spenta, quell'encoder non è alimentato: controlla
la batteria, l'interruttore e i collegamenti motore-cavo e cavo-scheda.

![Controlla le luci degli encoder dei motori.](frames/check_motor_encoder_lights.jpg)

!!! update "Dopo la registrazione del video: altri controlli sui motori tratti dalla guida"
    - Nessuna **linguetta dei distanziali della scheda tocca un motore** (vedi *Motori*).
    - L'**interruttore di accensione è su ON**, la batteria è collegata e non è scarica. Il LED di alimentazione dell'ESP32 dovrebbe accendersi.
    - I fili dei motori sono nei **morsetti a vite giusti**, nessuno rotto o allentato.
    - **Nessun residuo nel riduttore**: può bloccare gli ingranaggi e bruciare il motore.
    - **Viti dei motori non troppo strette**: la plastica piegata può impigliarsi negli ingranaggi o nel disco dell'encoder.
    - Gira delicatamente il magnete per far ruotare l'albero interno del motore. Dovrebbe girare liberamente; se non lo fa, il motore o il suo riduttore potrebbero essere bloccati.
    - I sensori dell'encoder possono piegarsi e toccare la ruota dell'encoder. Raddrizzali con cura e controlla che il magnete dell'encoder giri liberamente.
    - Nessun cavo sfrega sul magnete dell'encoder di un motore.

    I controlli che richiedono il firmware e ROS2 in funzione, come un motore che gira solo alla
    massima velocità o in un solo senso, sono nel capitolo sulla messa in funzione.

!!! update "Dopo la registrazione del video: batteria collegata ma nessuna alimentazione"
    - Controlla l'interruttore ON/OFF della scheda.
    - Controlla che i fili della batteria siano nei morsetti giusti e facciano un buon contatto; misura la tensione sul morsetto di alimentazione della scheda.
    - Controlla la **polarità**. La polarità invertita brucia la scheda.
    - Controlla che le pile facciano un buon contatto nel portabatterie (muovi quelle troppo strette) e misurale una per una.

Ora installa il software e carica il firmware.

![Il robot finito. Buona costruzione!](frames/the_finished_robot.jpg)
