# Appendice B. Risoluzione dei problemi e domande frequenti

I problemi più comuni, ordinati per sintomo. La versione più recente è su
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Cerca indizi in due posti:

- **L'ESP32.** Collegalo via USB, apri il Serial Monitor (monitor seriale) di Arduino a 115200 baud
  e premi EN (reset). Il firmware stampa la configurazione, l'avanzamento della connessione e la
  telemetria (vedi B.9).
- **ROS2.** Leggi l'output nella shell in cui l'hai avviato.

## B.1 Dove trovare aiuto

Se questa appendice non copre il tuo problema, chiedi:

- Sul forum di supporto: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions).
- Sul [server Discord di Maker's Pet](https://discord.gg/3y2JKz5T25).

Allega l'output del Serial Monitor, l'output completo di ROS2, il comando `docker run` esatto, il
sistema (Windows con WSL, Ubuntu, una macchina virtuale) e foto del cablaggio. Per i problemi di
navigazione, aggiungi una registrazione dello schermo con RViz e il terminale e un video del robot
fatto con il telefono.

## B.2 Alimentazione e pile

### Pile collegate, ma niente alimentazione

- Controlla l'interruttore ON/OFF della scheda.
- Controlla che i fili delle pile siano nei morsetti a vite giusti e facciano un buon contatto.
  Misura la tensione ai morsetti di alimentazione della scheda.
- Controlla la polarità. **La polarità invertita brucia la scheda.**
- Muovi un po' le pile nel portabatterie. Misura ogni pila e la tensione ai morsetti del
  portabatterie.
- Controlla che il LED di alimentazione dell'ESP32 si accenda con l'interruttore su ON.

### Posso usare batterie Li-Ion 18650 al posto di 6 pile AA?

La scheda BDC-30P è progettata per pile alcaline e **non ha alcuna protezione integrata** per le
celle ricaricabili. Se vuoi usarle comunque, nella base da 120 mm entra un portabatterie 18650 da
2 celle:

- Usa celle **protette** in serie (cortocircuito, sovracorrente, sovraccarica, scarica eccessiva e
  così via).
- Togli le celle per caricarle con un tuo caricabatterie.
- Il robot assorbe fino a circa 3 A continui e circa 5 A di picco; il consumo tipico è molto più
  basso (vedi [Consumo](#power-consumption)).

Monta i distanziali posteriori nei fori liberi esterni della base, fissa il fermo del portabatterie
dietro la batteria con due viti M3 a testa svasata e usa l'anello del LiDAR più largo, adatto alla
posizione dei distanziali posteriori.

!!! warning
    Usi le batterie ricaricabili a tuo rischio.

!!! tip
    Se il portabatterie 18650 urta i distanziali del LiDAR, confronta il montaggio con la foto della
    modifica 18650 nel capitolo 1: i distanziali posteriori vanno nei fori liberi esterni della base.

### Quale tensione della batteria aziona i motori? (Vbat, Vmot, JP2)

La scheda **alza** la tensione della batteria (Vbat) alla tensione dei motori (Vmot), con circa 2 V
di margine:

- Per Vmot a 12 V (JP2 chiuso, l'impostazione predefinita), Vbat deve essere di circa 6–10 V. Una
  LiPo 3S (11.1 V) non funziona in modo affidabile; usa un pacco 2S (circa 7.4 V).
- Per Vmot a 24 V (JP2 aperto), Vbat può essere di circa 6–21 V.

JP2 seleziona l'uscita Vmot; non porta ai motori la tensione grezza della batteria.

### Consumo {: #power-consumption }

Misurato con una batteria da 9 V, l'ESP32 collegato al PC con ROS2 via WiFi (USB scollegato), un
LiDAR LDROBOT LD14P in funzione e due motori N20 da 12 V, firmware 0.8.0-iron:

| Condizione | Corrente della batteria |
|---|---|
| Entrambi i motori fermi | circa 240 mA |
| Entrambi i motori al massimo, a vuoto | circa 430–450 mA |

## B.3 Motori ed encoder

### Un motore non gira, o si comporta in modo strano

Parti dalla meccanica e dal cablaggio:

- Assicurati che la linguetta del distanziale della scheda non tocchi un motore (vedi la figura). Un
  motore bloccato può bruciarsi.
- Controlla che l'interruttore sia su ON e che le pile siano collegate e cariche.
- **Ricontrolla i collegamenti dei motori**, il problema più comune:
    - Il connettore del motore può scivolare verso l'alto e sfilarsi dai pin. Premilo di nuovo fino
      in fondo.
    - Assicurati che i fili dei motori vadano nei morsetti a vite giusti.
    - Un filo in un morsetto a vite può spezzarsi o non fare contatto. Segui il capitolo 1 per
      collegamenti affidabili.
- Controlla il LED verde su ogni motore. Spento significa che l'encoder non è alimentato: controlla
  la batteria, l'interruttore e i collegamenti dei cavi a entrambe le estremità.
- Tieni lo sporco fuori dal riduttore; può bloccare gli ingranaggi e bruciare il motore.
- Non stringere troppo le viti dei motori. La plastica piegata (base compresa) può toccare gli
  ingranaggi o il disco dell'encoder e bruciare il motore.
- Fai girare piano il magnete per ruotare l'albero interno del motore. Deve girare liberamente; se non lo fa, il motore o il suo riduttore potrebbero essere bloccati.
- I sensori dell'encoder piegati possono toccare la ruota dell'encoder. Raddrizzali e controlla che
  il magnete giri liberamente.

![La linguetta del distanziale non deve toccare il motore, come invece succede qui.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

Poi prova: avvia la teleoperazione in ROS2 e premi **W** per far girare i motori in avanti.

### Un motore non si muove per niente

- Controlla che nessun cavo blocchi il magnete dell'encoder.
- Controlla che nessuno dei due motori sia bloccato meccanicamente.
- Controlla che i fili M1 e M2 siano ben collegati alla scheda.
- Controlla che le pile siano cariche.

### Un motore funziona, l'altro no

Scambia i due motori (vedi il capitolo 1). Se il problema segue il motore, la colpa è del motore o
del suo cavo; se resta dallo stesso lato, controlla i collegamenti della scheda su quel lato.

### Un motore gira al massimo in una direzione qualunque comando dai

Avanti, indietro e stop danno tutti lo stesso risultato.

- Scambia i fili ENCA ed ENCB dell'encoder del motore.
- Controlla che entrambi i fili dell'encoder siano collegati in modo affidabile.

### Un motore gira solo al massimo, ma cambia direzione

Probabilmente un filo dell'encoder fa un cattivo contatto, sulla scheda o sul motore.

### Entrambi i motori girano a una velocità fissa e premere più volte un tasto non la cambia

Di solito è il cablaggio dei motori. Prova a scambiare M+ e M−, e/o ENCA ed ENCB
([forum #63](https://github.com/makerspet/support/discussions/63)).

### Un motore gira al contrario ma per il resto risponde correttamente

Scambia i fili ENCA ed ENCB del motore, poi scambia i suoi fili M1 e M2.

### Un motore gira in modo irregolare

- Controlla che non ci siano collegamenti ballerini.
- Con motori di terze parti (non di Maker's Pet), potresti dover regolare i coefficienti PID dei
  motori in `config.yaml`.

### Il motore cambia velocità di colpo

Controlla le saldature sulla scheda dell'encoder del motore e risalda i componenti allentati.

![Un sensore Hall saldato male sulla scheda dell'encoder dell'N20.](yt:jNF1pKFe9b8@0:02)

### Un motore gira al massimo all'accensione, prima che il WiFi si connetta

Alcuni GPIO dell'ESP32 per il driver dei motori restano flottanti o vanno a livello HIGH durante
l'avvio o il reset, facendo girare un motore al massimo finché il firmware non prende il controllo.
Non è un errore di cablaggio. Porta quei pin a LOW con `digitalWrite(pin, LOW);` all'inizio di
`setup()`.

### Il motore non gira, non cambia velocità o non si ferma (driver dei motori esterno)

Con una scheda driver dei motori separata, il firmware pilota in PWM gli ingressi IN1/IN2 del
driver. TB6612FNG, DRV8871, DRV8833, DRV8835 e L298N funzionano tutti. Servono due cose:

1. **Tieni a HIGH i pin di abilitazione del driver**, altrimenti il motore non si muove. Su un
   TB6612FNG, porta a livello alto PWMA, PWMB e STBY; su un L298N, ENA ed ENB (con i jumper sulla
   scheda o a 5 V). Collegali a livello alto, oppure aggiungi `digitalWrite(PWMA, HIGH);` (e così
   via) all'inizio di `setup()`.
2. **Imposta il tipo di driver in `config.yaml`** (`IN1_IN2` per questi driver) e assegna i GPIO di
   ogni motore. Se una ruota gira al contrario o non si ferma, scambia `in1`/`in2` di quel motore,
   oppure `a`/`b` del suo encoder.

Vedi l'[esempio completo con il TB6612FNG](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/),
lo schema qui sotto ([forum #24](https://github.com/makerspet/support/discussions/24)) e il
[riferimento del file di configurazione](https://blog.kaia.ai/kaiaai-configuration-file). Scegli
qualsiasi GPIO compatibile con le limitazioni dell'ESP32
([ESP32](https://makerspet.com/blog/esp32-gpio-limitations/),
[ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/)).
Un L298N collegato in questo modo funziona con il firmware e il `config.yaml` non modificati
([forum #77](https://github.com/makerspet/support/discussions/77)).

![Collegamento del TB6612FNG a un ESP32 a 30 pin; i numeri dei GPIO sono un esempio. Dal forum #24.](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### Usare un motore BLDC con controller integrato (tipo ESC, uscita FG)

I motori BLDC "tipo ESC" a cinque fili hanno un driver integrato, quindi non serve un ESC esterno.
In `config.yaml`, imposta `motor.driver.type: PWM_CW` e `motor.encoder.type: FG`, poi assegna i GPIO
FG, PWM e CW di ogni lato.

- FG riporta solo la velocità, non la direzione; la direzione segue l'ingresso CW/CCW.
- Il PID ha bisogno di circa 1000 PPR. Un segnale FG con pochi PPR rende nervoso il controllo a bassa
  velocità.

!!! warning
    Gli ingressi PWM e CW di un motore BLDC possono avere un pull-up interno a 12 V o 24 V, che
    danneggia l'ESP32. Usa un convertitore di livello logico.

### Posso usare un'IMU (BNO055, MPU6050) al posto degli encoder delle ruote?

No. Non c'è supporto integrato per le IMU, e il PID dei motori ha bisogno degli encoder per
controllare gli RPM. Puoi mappare e navigare senza odometria (un'opzione in `navigation.yaml`), ma
non senza encoder. Lo streaming dei dati IMU è possibile ma non banale: il collegamento WiFi/UDP
perde parte dei pacchetti IMU ad alta frequenza.

## B.4 Arduino IDE: compilazione e caricamento

### La compilazione fallisce con "This code runs on ESP32"

```
aiaai-esp32:16:4: error: #error This code runs on ESP32
   #error This code runs on ESP32
    ^~~~~
In file included from /home/ilia/Arduino/kaiaai-esp32/kaiaai-esp32.ino:19:0:
robot_config.h:16:10: fatal error: SPIFFS.h: No such file or directory
 #include <SPIFFS.h>
          ^~~~~~~~~~
compilation terminated.
exit status 1
#error This code runs on ESP32
```

Seleziona la tua scheda in **Tools → Board → ESP32 Arduino** (di solito ESP32 Dev Module). Se ESP32
Arduino non compare, aggiungi il pacchetto delle schede ESP32 di Espressif (capitoli 2 e 8).

### Quale versione del pacchetto delle schede ESP32 devo usare?

Usa la **2.0.17**.

- Non la 2.0.15: il suo HardwareSerial non funziona, quindi il LiDAR non restituisce dati. Usa la
  2.0.16 o successive.
- Non la 3.x: ha rimosso `ledcAttachPin` e `ledcSetup`, quindi il firmware non si compila.

### "use of deleted function MotorController()" o "ledcAttachPin was not declared"

Il Library Manager dell'Arduino IDE 2.x può sostituire senza avvisare le librerie MotorController e
PID del firmware con altre omonime. Ricopia le librerie del firmware nella cartella delle librerie
di Arduino e rinominale (per esempio `MotorController_kaia`).

Le righe `#include` dello sketch non vanno cambiate: Arduino trova le librerie dai file header, non
dal nome della cartella. In alternativa, reinstalla da zero l'Arduino IDE e non installare librerie
di terze parti; usa solo quelle incluse nel firmware.

### Il caricamento fallisce con "Failed to connect to ESP32: No serial data received"

Il caricamento si ferma a `Connecting......`:

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

Riprova e, appena compare `Connecting...`, tieni premuto il pulsante **BOOT** dell'ESP32 per 3–5
secondi, poi rilascialo. Lo stesso vale per il caricamento dei dati dello sketch (SPIFFS). Alcune
schede non hanno affatto bisogno di BOOT.

### Il caricamento fallisce su Ubuntu: "No module named 'serial'"

```
Traceback (most recent call last):
  File "/home/ilia/.arduino15/packages/esp32/tools/esptool_py/4.5.1/esptool.py", line 31, in <module>
    import esptool
  ...
  File "/home/ilia/.arduino15/packages/esp32/tools/esptool_py/4.5.1/esptool/loader.py", line 30, in <module>
    import serial
ModuleNotFoundError: No module named 'serial'
exit status 1
Error compiling for board ESP32 Dev Module.
```

Installa pyserial (capitolo 8):

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### L'Arduino IDE non rileva la porta COM dell'ESP32

- Assicurati che l'ESP32 sia alimentato e che il suo LED di alimentazione sia acceso.
- Prova un altro cavo USB. Alcuni sono **solo di ricarica**, senza fili dati.
- Il chip USB-seriale dell'ESP32 può guastarsi. Prova l'ESP32 su un altro PC, e un altro ESP32 sul
  tuo.

### Il caricamento SPIFFS fallisce: "No port specified" o "Could not open COM3"

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

Riavvia l'Arduino IDE e riprova.

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- **Chiudi il Serial Monitor**, la causa più comune: tiene occupata la porta.
- Assicurati che l'ESP32 sia collegato e che la sua porta seriale USB funzioni.
- Prova un altro PC, o un altro ESP32.

### Il caricamento SPIFFS fallisce: "SPIFFS_write error(-10010)"

```
SPIFFS_write error(-10010): unknown
error adding file!
```

Un nome di file nella cartella `data` dello sketch è troppo lungo. Usa nomi di 30 caratteri al massimo.

### Il caricamento SPIFFS fallisce: "This chip is ESP32-S3 not ESP32"

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

Seleziona la scheda giusta nell'Arduino IDE.

### Il comando di caricamento SPIFFS non compare nell'Arduino IDE 2.x

L'Arduino IDE 2.x ha bisogno di un plugin separato per il caricamento SPIFFS (capitolo 2): copia
tutto il contenuto della cartella `.arduinoIDE` del plugin in
`C:\Users\<your user name>\.arduinoIDE\plugins\` e riavvia l'IDE. Se il comando non compare ancora,
installa l'Arduino IDE 1.8.19 con il suo plugin SPIFFS accanto alla 2.x
([forum #87](https://github.com/makerspet/support/discussions/87)).

### Il caricamento SPIFFS fallisce su Ubuntu senza un motivo

Il plugin crea l'immagine, non sembra nemmeno tentare il caricamento e fallisce:

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

Carica invece i dati dello sketch da un PC Windows. Un utente che ha costruito il robot lo vedeva
ogni volta con l'Arduino IDE 1.8.19 su Ubuntu 24.04; l'Arduino IDE 2.x su Windows funzionava
([forum #70](https://github.com/makerspet/support/discussions/70)).

### Il Serial Monitor stampa caratteri senza senso

- Imposta il Serial Monitor a 115200 baud.
- Premi il pulsante EN (reset) dell'ESP32. I caratteri senza senso compaiono spesso subito dopo il
  caricamento del firmware.

### Quali schede ESP32 sono supportate?

ESP32, ESP32-S3 ed ESP32-E. Ognuna ha il suo file di configurazione nella
[cartella data](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data) del firmware. La
scheda del kit usa il [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
predefinito.

!!! warning
    Una configurazione per ESP32-S3 su un ESP32 normale (o viceversa) può far sì che la scheda si
    avvii sempre in modalità di configurazione WiFi (AP): le configurazioni usano un GPIO diverso per
    il pulsante di reset, quindi il pulsante risulta sempre premuto.

## B.5 WiFi e connessione al PC con ROS2

### Che cosa ti dice il LED di attività dell'ESP32

| LED | Significato |
|---|---|
| Acceso fisso | Modalità AP: l'ESP32 crea il proprio hotspot WiFi `KAIA.AI` per la configurazione |
| Lampeggio lento, una volta al secondo | Connessione al tuo WiFi in corso |
| Lampeggio molto lento, una volta ogni 20 secondi | Connesso al WiFi, connessione al PC con ROS2 in corso |
| Lampeggio veloce | Connesso al PC con ROS2 |

### Come reimpostare la configurazione WiFi

Per inserire di nuovo il nome e la password del WiFi o l'indirizzo IP del PC:

1. Alimenta l'ESP32 (USB o batteria).
2. Premi il pulsante di reset (EN) dell'ESP32.
3. Entro un secondo, tieni premuto BOOT. Il LED lampeggia molto velocemente.
4. Continua a tenere premuto BOOT finché il LED non resta acceso fisso.
5. Rilascia BOOT. L'ESP32 si riavvia in modalità AP (configurazione WiFi).
6. Collega il telefono o il PC al WiFi `KAIA.AI`, apri `http://192.168.4.1`, inserisci le
   impostazioni e fai clic su **Connect**. Connect salva le impostazioni e riavvia l'ESP32; non c'è
   un pulsante Save.

!!! tip
    Mentre sei connesso a `KAIA.AI`, puoi controllare che cosa ha salvato l'ESP32 su
    `http://192.168.4.1/network.yaml` (impostazioni WiFi) e `http://192.168.4.1/config.yaml`
    (configurazione della scheda) ([forum #93](https://github.com/makerspet/support/discussions/93)).

### L'ESP32 non si connette al WiFi

- Controlla il nome e la password del WiFi che hai inserito.
- Il tuo WiFi deve essere a **2.4 GHz**; l'ESP32 non supporta i 5 GHz.
- Premi il pulsante di reset (EN) dell'ESP32. Spesso aiuta, se il WiFi è configurato correttamente.
- Assicurati di aver caricato il `config.yaml` giusto per la tua scheda (vedi la voce successiva).
- Reimposta la configurazione WiFi (sopra) e inserisci di nuovo le impostazioni.

### L'ESP32 avvia sempre la configurazione WiFi: "BOOT button pressed"

L'ESP32 non si collega mai al tuo WiFi. A ogni avvio, invece, il Serial Monitor mostra il pulsante
BOOT come premuto e l'ESP32 avvia il suo hotspot di configurazione `KAIA.AI`, anche se non stai
toccando il pulsante:

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

Il pulsante BOOT quasi certamente è a posto. I dati dello sketch contengono il `config.yaml`
sbagliato per la tua scheda. Le schede supportate dal firmware usano pin GPIO diversi per il
pulsante BOOT. Una configurazione scritta per un'altra scheda punta a un pin che la tua scheda non
usa, e il firmware legge quel pin come un pulsante tenuto premuto.

Per risolvere, carica come dati dello sketch la configurazione adatta alla tua scheda (capitolo 3).
Per la scheda driver Maker's Pet BDC-30P del kit con il modulo Maker's Pet ESP32-E a 30 pin, è il
[`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
predefinito.

### L'ESP32 si connette al WiFi, ma non al PC con ROS2

Il Serial Monitor continua a stampare `Connecting to Micro-ROS agent ...` senza `success`.

- Assicurati che il container `kaiaai/kaiaai:iron` sia in esecuzione e che al suo interno tu abbia
  avviato `ros2 launch kaiaai_bringup physical.launch.py`.
- Assicurati che il robot e il PC siano sulla stessa rete WiFi locale.
- Il WiFi di bar, ristoranti e università spesso impedisce ai dispositivi di comunicare tra loro
  ("client isolation"). Prova con l'hotspot di un telefono
  ([forum #69](https://github.com/makerspet/support/discussions/69)).
- Assicurati che il firewall del PC accetti le connessioni locali in ingresso.
- Prova a disattivare l'antivirus. (Avast ha iniziato a bloccare queste porte a dicembre 2025.)
- Controlla se l'indirizzo IP del PC è cambiato. In tal caso, reimposta la configurazione WiFi e
  inserisci il nuovo indirizzo.

- Come ultima risorsa, associa le porte pubblicate all'indirizzo IPv4 del PC nel comando
  `docker run`. Questo ha risolto il problema a un utente Windows che riusciva a fare il ping del
  robot ([forum #93](https://github.com/makerspet/support/discussions/93)):

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### Errori CRC frequenti o "message(s) lost"

Righe frequenti `RESULT_CRC_ERROR` e `N message(s) lost` nell'output di ROS2 (e blocchi "queue full"
in RViz) significano quasi sempre pacchetti WiFi persi, non un guasto del LiDAR.

- Tieni il robot e il PC vicini al router WiFi.
- Usa una rete a 2.4 GHz dedicata ed evita un uso intenso del WiFi mentre il robot è in funzione:
  streaming video, download grandi, sincronizzazione cloud (OneDrive, per esempio).
- Controlla che il PC non sia a corto di CPU o memoria e che la batteria non sia scarica.
- Tieni l'antenna sul PCB dell'ESP32 a qualche centimetro da rame e altre schede, sopra e sotto,
  con il lato antenna/USB rivolto verso l'esterno. Non mettere l'ESP32 a sandwich tra il LiDAR e la
  scheda principale. Meglio un modulo con l'antenna che sporge oltre il bordo della scheda.
- Se succede con un solo robot, prova un ESP32 sicuramente funzionante. Alcuni moduli trasmettono
  male ([forum #47](https://github.com/makerspet/support/discussions/47)).

### Errori micro-ROS nel Serial Monitor

```
rmw_uros_sync_session() error 1
OK
UTC time Thu Jan  1 00:00:06 1970
rclc_node_init_default(pet) error 1
addROSParams() error 1
...
rclc_executor_spin_some() error 1
rcl_publish(telem_msg) error 300
rclc_executor_spin_some() error 1
...
```

Premi il pulsante di reset (EN) dell'ESP32.

## B.6 Docker e ROS2 sul PC

### `docker run` o `docker pull` fallisce: "error during connect"

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

Il motore Docker non è in esecuzione. Avvia Docker Desktop e riprova.

### `docker run` fallisce: "Ports are not available"

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

Riavvia il PC Windows.

### `docker run` fallisce: il nome del container "/makerspet" è già in uso

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

Un container `makerspet` dell'ultima volta è ancora in esecuzione. Fermalo ed esegui di nuovo
`docker run`:

```
docker container stop makerspet
```

Per evitarlo, quando hai finito esci da tutte le shell del container invece di chiudere soltanto la
finestra di PowerShell.

### RViz o un'altra GUI non si avvia: "could not connect to display"

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

Su Windows, avvia il server X prima di lanciare qualsiasi GUI. Su Ubuntu, controlla di aver usato il
comando `docker run` per Ubuntu (capitolo 8), non quello per Windows.

### Non riesco a far funzionare X11: guarda le GUI via VNC

Usa VNC (per esempio al posto di XQuartz su un Mac); TigerVNC e Xfce sono nell'immagine. Avvia il
container e il server VNC, poi punta un client VNC su `localhost:5901`:

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### Un comando ROS2 non termina nemmeno dopo Ctrl-C

Da un'altra finestra Bash nel container, elenca i processi con `ps -al` e chiudi con `kill` i
processi `ros2` e `python3` bloccati, indicandone il PID (qui 334 e 272):

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### L'installazione di WSL2 su Windows fallisce

Segui le [istruzioni di installazione di WSL](https://learn.microsoft.com/en-us/windows/wsl/install)
e la [pagina di risoluzione dei problemi di WSL](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting)
di Microsoft. Come ultima risorsa, esegui Ubuntu in una macchina virtuale (appendice A); ROS2 sarà
lento.

### Come conservo le modifiche quando riavvio il container?

Un nuovo container creato dall'immagine perde le modifiche fatte dentro quello vecchio. Fai il
commit del container in esecuzione nell'immagine; per farne un backup fuori dal PC, caricalo con
push nel tuo repository Docker Hub:

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

Per l'immagine Jazzy, usa `kaiaai/kaiaai:jazzy`.

!!! warning
    Non fare il commit né pubblicare un'immagine che contiene dati riservati, come le credenziali
    del WiFi.


### Gestire più di un robot da un solo PC

La soluzione più semplice: un container Docker per robot, ognuno con il proprio `--name` e la propria
porta UDP sull'host. Fai puntare la configurazione WiFi di ogni robot alla sua porta:

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

Per un vero namespacing dei topic, modifica i file YAML in `/ros_ws/src/makerspet_mini/config` (per
esempio [`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml)),
come in Turtlebot3. Con l'immagine Jazzy, ogni container ha la propria rete, quindi `--ipc=host` non
serve.

### Far girare la parte ROS2 su un Raspberry Pi (ARM64)

L'immagine Docker è solo x86-64, quindi su una scheda ARM64 come un Raspberry Pi installa ROS2
direttamente sul sistema:

1. Installa Ubuntu 22.04 sul Pi.
2. Installa ROS2 Iron con
   [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh)
   (oppure con le istruzioni ufficiali di ROS2 Iron per Ubuntu).
3. Installa i componenti aggiuntivi Kaia.ai con
   [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh).

Per ROS2 Jazzy, usa Ubuntu 24.04 con
[`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh)
e [`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh).

!!! note
    Il robot del kit non ha un Raspberry Pi a bordo; il Pi sostituisce solo il PC.

## B.7 LiDAR

Controlla nell'ordine: il LiDAR gira, l'ESP32 ne acquisisce i dati, i dati arrivano a ROS2.

### Il LiDAR non gira

Il LiDAR dovrebbe iniziare a girare appena il robot si connette al PC con ROS2. Se non succede:

- Controlla il cablaggio del LiDAR.
- Controlla che il tuo modello sia nell'[elenco dei modelli di LiDAR supportati](https://github.com/kaiaai/kaiaai).
- Assicurati che il firmware e ROS2 siano entrambi configurati per il tuo modello (vedi sotto).
  Entrambi usano come predefinito l'LDROBOT LD14P.

### Controlla che l'ESP32 acquisisca i dati del LiDAR

Con il LiDAR in rotazione, guarda la telemetria nel Serial Monitor. **LiDAR RPM non deve essere zero:**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

`LiDAR RPM 0.00` significa che l'ESP32 non riceve dati dal LiDAR. Controlla il cablaggio e la
configurazione del modello.

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    Modelli simili non sono per forza compatibili. Chi ha costruito il robot con un LDROBOT LD14 (non
    LD14P) vedeva `LiDAR RPM 0.00` e nessuna scansione in RViz; un LD14P ha risolto
    ([forum #62](https://github.com/makerspet/support/discussions/62)).

### Controlla che i dati del LiDAR arrivino a ROS2

Avvia RViz:

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

Dovresti vedere i punti del LiDAR in tempo reale. Se non li vedi, leggi l'output del terminale ROS2:

- Controlla il modello di LiDAR stampato (`LDS model ...`). Se non è il tuo, la parte ROS2 è
  configurata male (vedi sotto).
- Cerca errori CRC e righe "message(s) lost". Li causa un WiFi poco affidabile (B.5), ma anche un
  modello di LiDAR sbagliato nella configurazione di ROS2.

![Viene stampato il modello di LiDAR atteso; "message(s) lost" indica pacchetti WiFi persi. Dal forum #25.](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### Usare un LiDAR diverso dall'LD14P

Cambia il modello in **due** posti:

1. **Il firmware.** Nella sezione `lidar:` di `config.yaml`, commenta tutte le righe `model:` tranne
   la tua, poi carica di nuovo i dati dello sketch. All'avvio, il Serial Monitor dovrebbe stampare
   `LIDAR model` e il tuo modello.
2. **ROS2.** Nel container, imposta `lidar_model` in `/ros_ws/src/makerspet_mini/config/telem.yaml`
   (per esempio `3IROBOTIX-DELTA-2G`). Fai il commit del container per conservare la modifica (B.6).

([forum #25](https://github.com/makerspet/support/discussions/25).) Guide al cablaggio:

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![Delta-2G collegato alla porta LiDAR della BDC-30P. Dal forum #25.](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![Piedinatura del connettore dell'LDS02RR. Dal forum #45.](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    Il TX del Delta-2G esce a 5 V, non a 3.3 V. Puoi mettere una resistenza (da 100 Ω a 10 kΩ) in
    serie al TX ([forum #25](https://github.com/makerspet/support/discussions/25)).

### Adattatore fai da te più economico per l'LDS02RR

Se la spedizione dell'adattatore ufficiale per l'LDS02RR costa troppo, pilota il motore del LiDAR
con un TB6612FNG collegato secondo lo [schema LDS02RR-ADPT-V030](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf).
La posizione del connettore è nelle foto del prodotto (e nella piedinatura qui sopra, dal
[forum #45](https://github.com/makerspet/support/discussions/45)), quindi non devi aprire
l'involucro. I file di produzione (CAM/CPL) dell'adattatore non vengono più pubblicati.

### Quali pin dell'ESP32 per l'UART del LiDAR? (ESP32-S3, WROVER)

- **ESP32-S3:** porta seriale hardware 1 su GPIO17 (TX) e GPIO18 (RX).
- **ESP32-WROVER:** GPIO16 e GPIO17 sono riservati alla PSRAM. Sposta TX/RX del LiDAR su GPIO32/33.

Se il LiDAR si spegne prima di arrivare a velocità (un errore di RPM del motore), alza
`scan_rpm_err_thresh` per dargli il tempo di prendere giri.

## B.8 Mappatura e navigazione

### Prepara prima l'ambiente

- Copri (con del cartone, per esempio) gli oggetti che il LiDAR non riesce a rilevare: oggetti neri
  (non riflettenti) e trasparenti, oggetti sotto il piano del laser, oggetti molto sottili come reti
  fini e rade, specchi e oggetti molto riflettenti, e oggetti illuminati da luce ricca di
  infrarosso vicino (luce del sole, lampadine a incandescenza).
- Il robot non riesce a superare tappeti spessi o soglie più alte di circa 5 mm (1/5″).
- Durante la mappatura tieni la scena ferma; non aprire né chiudere porte.
- Fai ordine e lascia molto spazio tra gli ostacoli.
- Blocca le rampe. Un pavimento inclinato inclina il piano del laser del LiDAR e rovina la mappa.

### Errori "Goal Failed"

Il robot non trova un percorso sicuro, di solito perché gli ostacoli sono troppo vicini tra loro.
Rifiuta un percorso che passa troppo vicino a un ostacolo, anche senza toccarlo.

- Assicurati di avere una mappa pulita.
- Togli gli ostacoli e lascia molto spazio tra quelli che restano.

![Una mappa pulita.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Anche un PC lento può far fallire la navigazione. Errori come
`Transform data too old when converting from odom to map` significano che l'elaborazione
dell'odometria ha richiesto troppo tempo. Chiudi i programmi pesanti o usa un PC più veloce.

Velocità, raggio di inflazione (quanto il robot si tiene lontano dagli ostacoli) e altre
impostazioni sono in `/ros_ws/src/makerspet_mini/config/navigation.yaml` nel container
([su GitHub](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml)). Per la
messa a punto, cerca "ROS2 Nav2 tuning"; se trovi valori migliori, condividili sul forum.

!!! note
    Se hai cambiato le dimensioni del robot (una tua costruzione), aggiornale nel `config.yaml` del
    firmware, nell'URDF e forse in `navigation.yaml`
    ([forum #60](https://github.com/makerspet/support/discussions/60)).

### La mappa è storta o deformata

Mappa lentamente, sia andando dritto sia girando; i movimenti veloci fanno storcere molto la mappa
allo SLAM. Controlla prima i sensori con `ros2 launch kaiaai_bringup monitor_robot.launch.py`, poi
mappa guidando con la teleoperazione. Inizia con una stanza semplice (un solo ostacolo al centro).

Se la mappa si deforma proprio mentre il robot si muove, controlla anche la calibrazione degli
encoder (voce successiva).

### La mappa si deforma, o il robot esce dalla mappa (calibrazione degli encoder)

Probabilmente la velocità reale delle ruote non corrisponde a quella comandata, di solito perché il
PPR (impulsi per giro) dell'encoder in `config.yaml` è sbagliato.

1. Leggi i valori in tempo reale:

        ros2 param get /pet motor.encoder.ppr

    Sono utili anche: `motor.left.encoder.now`, `motor.right.encoder.now`, `motor.left.rpm.now`,
    `motor.right.rpm.now`, `base.wheel.diameter` e `base.wheel.track`.

2. Conta i tick dell'encoder in un giro completo della ruota e dividi per 4. Il firmware moltiplica
   per 4 il PPR configurato per i fronti in quadratura, quindi inserisci il valore 1×.
3. Imposta il PPR corretto e un Max RPM che il motore possa davvero raggiungere, poi carica di nuovo
   i dati dello sketch.


### La scansione o la mappa scivola di lato quando il robot va dritto

Se la scansione o la mappa scivola insieme al robot quando va dritto, ma le rotazioni sembrano
corrette (e l'odometria è calibrata), il LiDAR è montato ruotato rispetto al suo frame nell'URDF.
Aggiungi lo sfasamento di yaw corrispondente al `rpy` del giunto del laser; per un LiDAR montato
girato di 180 gradi, aggiungi 3.14 rad.

### Il robot si muove troppo lentamente durante la navigazione

È il controller di Nav2, non la teleoperazione, a impostare la velocità di navigazione. In
`navigation.yaml`, sezione `controller_server`, sotto `FollowPath`:

- `max_vel_x`: velocità massima in avanti in m/s (predefinita 0.22), il parametro principale.
  Alzala gradualmente, per esempio a 0.30, e imposta `max_speed_xy` allo stesso valore.
- `max_vel_theta`: velocità massima di rotazione in rad/s (predefinita 1.0).
- `acc_lim_x` e `acc_lim_theta`: se vuoi, alzali per raggiungere prima la velocità obiettivo.

[`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml)
indica come limite della trasmissione `max_lin_vel: 0.4` m/s e `max_ang_vel: 7.72` rad/s (per il
motore da 200 RPM, ridotto al 90%), quindi tieni `max_vel_x` ben sotto 0.4. Una velocità più alta
lascia al planner meno tempo per reagire, quindi alza i valori a piccoli passi e prova.

Dopo la modifica, riavvia il launch della navigazione. Per conservare la modifica, fai il commit del
container con il tag dell'immagine che usi:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### Il robot fa un rumore di colpi

Se hai stampato in 3D le parti, nello slicer imposta **Seam Position** (posizione della giunzione)
su **Random** per il rullo, altrimenti la giunzione può farlo battere. Fai lo stesso per le ruote,
altrimenti il robot può oscillare leggermente (appendice D).

## B.9 Output di riferimento del Serial Monitor

### Avvio corretto: connesso al WiFi e al PC con ROS2

Un robot funzionante dopo un reset (righe della ROM di avvio omesse):

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
Board model BDC-30P, version v1.1.0, manufacturer makerspet.com
LIDAR model LDROBOT LD14P
LIDAR RX buffer size 1024, baud rate 230400
Battery ADC attenuation 7.00, voltage 0.99V
Motor driver type IN1_IN2; motor encoder type AB_QUAD
Motor Max RPM 180.00; encoder PPR 1035.00 TPR 4140.00

Connecting to WiFi NETGEAR48 ... connected, IP 192.168.1.5
Connecting to Micro-ROS agent 192.168.1.113 ... success
Syncing time ... OK
UTC time Tue Feb 11 23:02:53 2025
micro-ROS client key 0xDD9181CC; ROS2 node /pet
Micro-ROS initialized
LiDAR info Model: LDROBOT LD14P
startLIDAR() result: OK

Telem avg 106 max 5667ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

Questo output è stato catturato con alimentazione USB e batteria spenta, da qui circa 1 V e zero RPM
del LiDAR. Con la batteria accesa, aspettati la tensione della tua batteria e un RPM del LiDAR
diverso da zero (B.7).

Il punto in cui si ferma ti dice dove guardare:

- Si ferma a `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`: modalità di configurazione
  WiFi. Collegati a `KAIA.AI` e configuralo (B.5).
- Ripete `Connecting to WiFi ...`: vedi "L'ESP32 non si connette al WiFi" (B.5).
- Ripete `Connecting to Micro-ROS agent ...`: vedi "L'ESP32 si connette al WiFi, ma non al PC con
  ROS2" (B.5).

### Firmware caricato, ma nessun dato dello sketch

L'ESP32-E del kit stampa:

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

Carica i dati dello sketch (capitolo 3).
