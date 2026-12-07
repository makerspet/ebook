# A proposito di questo libro

Questa guida passo passo ti porta da un sacchetto di componenti al tuo robot con LiDAR, che crea la
mappa di casa tua e va da solo in qualsiasi punto su cui fai clic sulla mappa. Lo monterai, mapperai
casa tua, lo programmerai e lascerai che un assistente IA lo guidi. Il libro segue il mio corso video
di Maker's Pet, aggiunge le correzioni e i consigli che ho raccolto da chi ha costruito il robot dopo
la registrazione dei video, e mette tutto in un unico posto da leggere al banco di lavoro.


## Che cosa costruirai

Il robot misura circa 120 mm di diametro. Un microcontrollore ESP32, programmato con l'Arduino IDE,
aziona due motoriduttori N20 con encoder e legge un sensore di distanza LiDAR rotante. Via WiFi,
l'ESP32 comunica con ROS 2, il Robot Operating System, che gira sul tuo PC. ROS 2 fa il lavoro
pesante: costruisce le mappe, calcola dove si trova il robot e pianifica un percorso che aggira gli
ostacoli.

Una volta costruito, il tuo robot può:

- **Mappare casa tua in completa autonomia**, con SLAM ed esplorazione delle frontiere
- **Andare da solo** in qualsiasi punto che scegli sulla mappa, evitando gli ostacoli lungo il percorso
- **Essere guidato a mano** dalla tastiera del PC
- **Mostrare le letture del LiDAR** in tempo reale sullo schermo
- **Funzionare in una simulazione 3D**, mappando e navigando in un mondo virtuale
- **Essere riprogrammato** in Python o C++ per cambiarne il comportamento o elaborare i dati dei sensori

![Il robot finito che naviga da solo, accanto alla mappa che costruisce in tempo reale.](frames/finished_robot_navigating_on_its_own.jpg)

## Che cosa ti serve

- **I componenti del robot.** Il kit di montaggio Maker's Pet *Arduino/ROS2 Self-Driving Robot 120mm Build Pack*
  (BLD-120MM-PACK) contiene tutto, compresi la scheda driver BDC-30P, un modulo di sviluppo Maker's
  Pet ESP32-E e un LiDAR LDROBOT LD14P. Se hai una stampante 3D, puoi stampare da solo le parti in
  plastica; i file di stampa sono elencati nell'appendice D.
- **Sei pile AA alcaline.**
- **Un PC** con Windows 10/11 o Ubuntu 22.04. Il PC fa girare il "cervello" del robot, quindi un PC
  più veloce rende mappatura e navigazione più fluide.
- **Una rete WiFi a 2.4 GHz** a cui possano collegarsi sia il robot sia il PC. L'ESP32 non può usare
  i 5 GHz.
- **Un cavo USB dati** per l'ESP32. Alcuni cavi portano solo l'alimentazione e non funzionano.
- **Un piccolo cacciavite e uno spelafili.**

Non serve alcuna esperienza di robotica.

**L'hardware è facoltativo.** Puoi imparare anche senza un robot fisico. Il capitolo 6 fa girare un
robot simulato in un mondo 3D sul tuo PC, dove lo guidi, mappi una stanza e lo mandi verso degli
obiettivi. Anche i programmi del capitolo 7 funzionano con il robot simulato. Ti basta il PC.

**Quanto tempo ci vuole.** Se hai già costruito un kit come questo, calcola circa un'ora ciascuno per
l'installazione del software, il montaggio e la messa in funzione. Se è la tua prima volta, tieniti
libera una giornata.

## Come è organizzato questo libro

| Capitolo | Che cosa fai | Video |
|---|---|---|
| 1. Assembla il robot | Monta le parti meccaniche ed elettriche | 5 min |
| 2. Installa il software su un PC Windows | Installa l'Arduino IDE, il firmware, WSL2, Docker e un server X | 7 min |
| 3. Carica il firmware e metti in funzione il robot | Flasha l'ESP32, collegalo al WiFi e prova i motori e il LiDAR | 9 min |
| 4. Mappa casa tua guidando il robot | Guida il robot con la tastiera per creare la tua prima mappa | 6 min |
| 5. Lascia che il robot esplori e navighi da solo | Esplorazione autonoma e navigazione verso gli obiettivi | 6 min |
| 6. Esercitati in simulazione (senza robot) | La stessa mappatura e navigazione in un simulatore 3D, senza hardware | 10 min |
| 7. Programma il tuo robot | Due programmi Python (girarsi verso l'oggetto più vicino, seguimi), poi lascia guidare un assistente IA | |
| 8. Usa un PC con Ubuntu | I capitoli 2 e 3, alla maniera di Linux | 13 min |
| Appendice A | Ubuntu in una macchina virtuale su Windows | 6 min |
| Appendice B | Risoluzione dei problemi e domande frequenti | |
| Appendice C | Riferimento rapido: comandi, codici dei LED e link | |
| Appendice D | Stampa 3D delle parti in plastica del robot | |

<div class="keep" markdown="1">
Scegli il tuo percorso:

- **PC Windows:** capitoli 1 → 2 → 3 → 4 → 5.
- **PC Ubuntu:** capitoli 1 → 8 → 4 → 5.
- **Non hai ancora il robot?** Installa il software sul PC (capitolo 2 o 8, saltando le parti su
  Arduino), poi passa direttamente ai capitoli 6 e 7.
</div>

Ogni capitolo inizia con un link al suo video. Le illustrazioni sono fotogrammi di quel video, quindi
se un passaggio non è chiaro da un'immagine, puoi guardare quella parte del video.

<div class="page-break"></div>

## Convenzioni

I comandi da digitare sono mostrati così:

```
docker container stop makerspet
```

I comandi che iniziano con `docker` si eseguono in una finestra di Windows PowerShell (o in un
terminale Ubuntu); quelli che iniziano con `ros2` si eseguono nella shell Linux del software del
robot, che il capitolo 3 ti mostra come aprire.

!!! update "Dopo la registrazione del video"
    I riquadri come questo segnalano correzioni e aggiunte fatte dopo la pubblicazione dei video.
    Se il libro e un video non coincidono, segui il libro.

!!! tip
    I consigli rendono un passaggio più facile o ti evitano un errore comune.

!!! warning
    Le avvertenze proteggono il robot, le pile o il PC. Non saltarle.

## Versioni del software

Questa edizione è stata scritta per il firmware Kaia.ai 0.8.0 (ROS 2 Iron), il pacchetto delle schede
ESP32 per Arduino 2.0.17 e l'immagine Docker `kaiaai/kaiaai:iron`. È disponibile anche un'immagine
ROS 2 Jazzy, `kaiaai/kaiaai:jazzy`; vedi il capitolo 8.

<div class="page-break"></div>

## Open source, e dove trovare aiuto

Tutto in questo progetto è open source. Il software del robot è rilasciato sotto licenza Apache 2.0,
quindi sentiti libero di fare un fork e modificarlo; per favore, mantieni un riconoscimento.

Se ti blocchi, guarda prima l'appendice B. Se non copre il tuo problema, chiedi sul forum di supporto
su [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions) o sul
[server Discord di Maker's Pet](https://discord.gg/3y2JKz5T25). Le note di montaggio aggiornate sono
sempre su [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Buona costruzione!
