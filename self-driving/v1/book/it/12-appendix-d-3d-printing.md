# Appendice D. Stampa in 3D le parti del robot

Le parti in plastica del robot sono open source. Se hai una stampante 3D, puoi stamparle invece di
comprarle. L'elettronica, i motori e la minuteria arrivano comunque dal kit di montaggio o da altre
fonti a tua scelta.

## Scarica i file

Scarica i file dalla sezione "Download Files for 3D Printing" della guida di montaggio su
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Quella pagina ha
sempre le versioni più recenti:

- **File 3MF** per la base, gli anelli del LiDAR, i distanziali del LiDAR, i distanziali della
  scheda, il rullo, i supporti del rullo e il fermo del portabatterie 2S
- **File 3MF** per le ruote
- **File 3MF** per le staffe dei motori
- Il modello completo di **Autodesk Fusion 360** (`.f3d`), se vuoi modificare il progetto

La base accoglie il modulo di sviluppo Maker's Pet ESP32-E.

## Filamento

Stampa le parti in **PETG**. Va bene anche il PLA, ma si ammorbidisce a una temperatura molto più
bassa: un robot in PLA lasciato al sole, o in un'auto rovente, può deformarsi o fondere.

## Impostazioni dello slicer

Nello slicer imposta **Seam Position** (posizione della giunzione) su **Random** per il **rullo** e
le **ruote**. Con la giunzione allineata, il rullo batte a ritmo mentre rotola e le ruote fanno
oscillare leggermente il robot.

## Parti che non si stampano

Dall'elenco del kit di montaggio nel capitolo 1, queste non si stampano:

- Scheda driver BDC-30P e modulo di sviluppo Maker's Pet ESP32-E a 30 pin
- LiDAR LDROBOT LD14P e il suo cavo adattatore
- Due motoriduttori N20 con encoder e due cavi per i motori
- Due pneumatici e l'asse metallico del rullo
- Portabatterie per 6 pile AA
- Viti M3: a testa svasata e a testa bombata con esagono incassato

## Opzionale: modifica con portabatterie 18650

La modifica 2×18650 usa due parti stampate dello stesso set di file: il **fermo del portabatterie**
e l'**anello del LiDAR più largo**. Il capitolo 1 mostra come montarla, con le avvertenze di
sicurezza per le celle ricaricabili.
