# Appendice A. Esegui Ubuntu in una macchina virtuale su Windows

Video (in inglese): [How to set up Ubuntu 22.04 on a Windows PC - using a virtual machine](https://youtu.be/q9uG86FcqVA)
{: .video-link }

!!! note "Usala solo se WSL2 non si installa"
    Non consiglio questa strada: per la mia esperienza, una macchina virtuale rende ROS2 lento. Usa
    WSL2 se puoi.

Qui crei una macchina virtuale (VM) con VMware Workstation Player, gratuito per uso personale, e ci
installi Ubuntu 22.04. Poi prosegui con il capitolo 8, eseguendo ogni comando dentro la VM. Puoi
tenere l'Arduino IDE su Windows (capitolo 2) invece di installarlo nella VM.

Ti servono circa 50 GB di spazio libero su disco e abbastanza RAM da dare alla VM almeno 4 GB; con
16 GB nel PC stai comodo.

## Installa VMware Workstation Player

1. Scarica l'installer di VMware Workstation per Windows. Ora è gratuito per uso personale,
   didattico e commerciale, senza chiave di licenza. Il video usa VMware Player 17.6.3.

    !!! tip "Dove scaricarlo"
        Mi sono trovato bene scaricandolo da TechSpot (cerca "VMware Workstation TechSpot"). Puoi
        anche scaricarlo direttamente da Broadcom, ma serve un account Broadcom e, per la mia
        esperienza, è una seccatura.

2. Avvia l'installer, accetta il contratto di licenza e fai clic su **Next**.
3. Nella pagina **Custom Setup**, lascia la cartella predefinita
   (`C:\Program Files (x86)\VMware\VMware Player\`) e la casella **Add VMware Workstation console tools
   into system PATH**. Fai clic su **Next**.

    ![La pagina Custom Setup.](yt:q9uG86FcqVA@0:36#crop=0.33,0.26,0.34,0.47)

4. Nella pagina **User Experience Settings**, scegli le opzioni per gli aggiornamenti e per il
   Customer Experience e fai clic su **Next**.

5. Lascia i collegamenti, fai clic su **Next**, poi su **Install**.

## Scarica Ubuntu 22.04

1. Mentre VMware si installa, cerca "Ubuntu 22.04 download" per arrivare a `releases.ubuntu.com/jammy/`
   (22.04.5 LTS al momento della registrazione).
2. Sotto **Desktop image**, fai clic su **64-bit PC (AMD64) desktop image**. Il file `.iso` pesa
   diversi gigabyte.

![Scarica l'immagine desktop a 64 bit.](yt:q9uG86FcqVA@0:59)

!!! tip
    Scarica la 22.04, non l'ultima versione. Il software ROS2 del robot è predisposto per la 22.04.

## Crea la macchina virtuale

1. Avvia VMware Workstation Player e fai clic su **Create a New Virtual Machine**.

2. Seleziona **Installer disc image file (iso)**, fai clic su **Browse...** e scegli il file `.iso`
   di Ubuntu. VMware rileva "Ubuntu 64-bit 22.04.5" e userà Easy Install. Fai clic su **Next**.

    ![Seleziona l'immagine di Ubuntu scaricata.](yt:q9uG86FcqVA@1:16#crop=0.175,0.24,0.27,0.5)

3. Inserisci nome e cognome, nome utente Ubuntu e password. Fai clic su **Next**.

    ![Easy Install Information.](yt:q9uG86FcqVA@1:25#crop=0.175,0.24,0.27,0.5)

4. Dai un nome alla VM, per esempio `Ubuntu 22.04`, e imposta **Location** fuori da OneDrive, per
   esempio `C:\Users\<you>\VM\Ubuntu 22.04`. Fai clic su **Next**.

    ![Dai un nome alla VM e salvala fuori da OneDrive.](yt:q9uG86FcqVA@1:40#crop=0.175,0.24,0.27,0.5)

    !!! warning "Tieni i file della VM fuori da OneDrive"
        La posizione predefinita è `...\OneDrive\Documents\Virtual Machines\`. OneDrive continuerebbe
        a fare il backup degli enormi file della VM, che cambiano di continuo, rallentando il PC e
        la rete.

5. Nella pagina **Specify Disk Capacity**, imposto **Maximum disk size** a `50` GB invece dei 20 GB
   consigliati e scelgo **Store virtual disk as a single file**. Il file cresce secondo necessità.
   Fai clic su **Next**.

    ![Disco da 50 GB, file unico.](yt:q9uG86FcqVA@1:46#crop=0.175,0.24,0.27,0.5)

6. Nella pagina **Ready to Create Virtual Machine**, fai clic su **Customize Hardware...**.
7. Imposta **Memory** e **Processors**. Il mio PC ha 16 GB e 8 core, quindi do alla VM 8 GB
   (8192 MB) e 4 core. Usa almeno 4 GB. Fai clic su **Close**.

    ![8 GB di memoria e 4 core del processore.](yt:q9uG86FcqVA@1:58#crop=0.075,0.08,0.47,0.83)

8. Lascia selezionata **Power on this virtual machine after creation** e fai clic su **Finish**.

    ![Riepilogo: disco da 50 GB, 8192 MB di memoria, 4 core della CPU.](yt:q9uG86FcqVA@2:01#crop=0.175,0.24,0.27,0.5)

## Installa Ubuntu nella VM

La VM si avvia nell'installer di Ubuntu.

1. Scegli il layout della tastiera e fai clic su **Continue**.
2. Segui le richieste dell'installer. Le impostazioni predefinite vanno bene; il disco che cancella è
   il disco virtuale della VM, non l'unità di Windows.
3. Quando compare **Installation Complete**, fai clic su **Restart Now**, poi accedi.

!!! warning
    Se Ubuntu propone l'aggiornamento alla 24.04, rifiuta. Il software del robot in questo libro
    richiede la 22.04.

## Rimuovi l'hardware inutile e configura la rete

1. Spegni la VM: menu di sistema (in alto a destra) > **Power Off / Log Out** > **Power Off...**.
2. Se VMware mostra un suggerimento **Removable Devices**, fai clic su **OK**. Ogni dispositivo USB si
   collega a Windows oppure alla VM, non a entrambi.

3. In VMware Workstation Player, fai clic destro sulla VM `Ubuntu 22.04` e scegli **Settings...**.

    ![Apri le impostazioni della VM.](yt:q9uG86FcqVA@4:30#crop=0.045,0.085,0.46,0.7)

4. Seleziona e rimuovi (**Remove**) gli avanzi di Easy Install: entrambe le unità **CD/DVD (SATA)**
   (il file `.iso` di Ubuntu e `autoinst.iso`) e il **Floppy** (`autoinst.flp`).

    ![Rimuovi le unità CD/DVD e il floppy.](yt:q9uG86FcqVA@4:42#crop=0.04,0.01,0.48,0.85)

5. Per rendere la VM raggiungibile dalla rete locale, seleziona **Network Adapter** e cambia
   **Network connection** da **NAT** a **Bridged: Connected directly to the physical network**.
   Lascia selezionata **Replicate physical network connection state**.

    ![Imposta la connessione di rete su Bridged.](yt:q9uG86FcqVA@4:52#crop=0.04,0.01,0.48,0.85)

    !!! tip "Perché bridged?"
        Con il NAT la VM si nasconde dietro l'indirizzo IP del PC. Bridged le dà un indirizzo
        proprio sulla rete, come un computer separato.

6. Fai clic su **Configure Adapters** e seleziona solo la scheda di rete fisica che usi. Il mio PC è
   in Wi-Fi, quindi tengo solo **Realtek 8822CE Wireless LAN 802.11ac PCI-E NIC**. I tuoi nomi
   saranno diversi. Fai clic su **OK**.

    ![Bridge solo verso la scheda Wi-Fi.](yt:q9uG86FcqVA@5:02#crop=0.045,0.045,0.2,0.29)

7. Fai clic su **OK** e avvia la VM.

## Installa il software del robot e collega i dispositivi USB

Prosegui con il capitolo 8 per installare Arduino, Docker e ROS2, eseguendo ogni comando dentro la VM.

Quando colleghi un dispositivo USB, come la scheda ESP32 del robot, VMware ti chiede se collegarlo a
Windows (l'host) o alla VM.

![Collega il bridge USB-UART CP2102 dell'ESP32 all'host o alla VM.](yt:q9uG86FcqVA@5:26#crop=0.355,0.365,0.29,0.28)

- **Connect to the host** se l'Arduino IDE gira su Windows.
- **Connect to a virtual machine** (`Ubuntu 22.04`) se l'Arduino IDE gira nella VM.

Non selezionare **Remember my choice and do not ask again** finché non ne sei sicuro.
