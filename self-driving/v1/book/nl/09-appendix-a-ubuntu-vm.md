# Bijlage A. Ubuntu draaien in een virtuele machine op Windows

Video (in het Engels): [How to set up Ubuntu 22.04 on a Windows PC - using a virtual machine](https://youtu.be/q9uG86FcqVA)
{: .video-link }

!!! note "Gebruik dit alleen als WSL2 niet wil installeren"
    Ik raad deze aanpak niet aan: in mijn ervaring maakt een virtuele machine ROS2 traag. Gebruik
    WSL2 als dat kan.

Hier maak je een virtuele machine (VM) met VMware Workstation Player, gratis voor persoonlijk
gebruik, en installeer je er Ubuntu 22.04 in. Ga daarna verder met hoofdstuk 8 en voer elk commando
in de VM uit. Je kunt de Arduino IDE op Windows houden (hoofdstuk 2) in plaats van hem in de VM te
installeren.

Je hebt ongeveer 50 GB vrije schijfruimte nodig en genoeg RAM om de VM minstens 4 GB te geven; met
16 GB in de pc zit je ruim.

## VMware Workstation Player installeren

1. Download het installatieprogramma van VMware Workstation voor Windows. Het is nu gratis voor
   persoonlijk, educatief en commercieel gebruik, zonder licentiesleutel. De video gebruikt VMware
   Player 17.6.3.

    !!! tip "Waar je het downloadt"
        Ik heb goede ervaringen met downloaden via TechSpot (zoek op "VMware Workstation
        TechSpot"). Je kunt het ook rechtstreeks bij Broadcom downloaden, maar daarvoor heb je een
        Broadcom-account nodig en in mijn ervaring is dat een gedoe.

2. Start het installatieprogramma, accepteer de licentieovereenkomst en klik op **Next**.
3. Houd op **Custom Setup** de standaardmap
   (`C:\Program Files (x86)\VMware\VMware Player\`) en het vinkje bij **Add VMware Workstation
   console tools into system PATH**. Klik op **Next**.

    ![De pagina Custom Setup.](yt:q9uG86FcqVA@0:36#crop=0.33,0.26,0.34,0.47)

4. Kies op **User Experience Settings** je opties voor updates en Customer Experience en klik op
   **Next**.

5. Houd de snelkoppelingen, klik op **Next** en dan op **Install**.

## Ubuntu 22.04 downloaden

1. Zoek terwijl VMware installeert op "Ubuntu 22.04 download" om bij `releases.ubuntu.com/jammy/`
   uit te komen (22.04.5 LTS ten tijde van de opname).
2. Klik onder **Desktop image** op **64-bit PC (AMD64) desktop image**. De `.iso` is enkele
   gigabytes groot.

![Download de 64-bits desktop-image.](yt:q9uG86FcqVA@0:59)

!!! tip
    Download 22.04, niet de nieuwste release. De ROS2-software van de robot is ingesteld op 22.04.

## De virtuele machine maken

1. Start VMware Workstation Player en klik op **Create a New Virtual Machine**.

2. Kies **Installer disc image file (iso)**, klik op **Browse...** en selecteer de Ubuntu-`.iso`.
   VMware herkent "Ubuntu 64-bit 22.04.5" en gebruikt Easy Install. Klik op **Next**.

    ![Selecteer de gedownloade Ubuntu-image.](yt:q9uG86FcqVA@1:16#crop=0.175,0.24,0.27,0.5)

3. Vul je volledige naam, Ubuntu-gebruikersnaam en wachtwoord in. Klik op **Next**.

    ![Easy Install Information.](yt:q9uG86FcqVA@1:25#crop=0.175,0.24,0.27,0.5)

4. Geef de VM een naam, bijvoorbeeld `Ubuntu 22.04`, en zet **Location** buiten OneDrive,
   bijvoorbeeld `C:\Users\<you>\VM\Ubuntu 22.04`. Klik op **Next**.

    ![Geef de VM een naam en sla hem op buiten OneDrive.](yt:q9uG86FcqVA@1:40#crop=0.175,0.24,0.27,0.5)

    !!! warning "Houd VM-bestanden buiten OneDrive"
        De standaardlocatie is `...\OneDrive\Documents\Virtual Machines\`. OneDrive zou de enorme,
        voortdurend veranderende VM-bestanden steeds blijven back-uppen, wat je pc en netwerk
        vertraagt.

5. Op **Specify Disk Capacity** zet ik **Maximum disk size** op `50` GB in plaats van de
   aanbevolen 20 GB en kies ik **Store virtual disk as a single file**. Het bestand groeit mee als
   dat nodig is. Klik op **Next**.

    ![Schijf van 50 GB, één bestand.](yt:q9uG86FcqVA@1:46#crop=0.175,0.24,0.27,0.5)

6. Klik op **Ready to Create Virtual Machine** op **Customize Hardware...**.
7. Stel **Memory** en **Processors** in. Mijn pc heeft 16 GB en 8 cores, dus ik geef de VM 8 GB
   (8192 MB) en 4 cores. Gebruik minstens 4 GB. Klik op **Close**.

    ![8 GB geheugen en 4 processorcores.](yt:q9uG86FcqVA@1:58#crop=0.075,0.08,0.47,0.83)

8. Laat **Power on this virtual machine after creation** aangevinkt en klik op **Finish**.

    ![Overzicht: schijf van 50 GB, 8192 MB geheugen, 4 CPU-cores.](yt:q9uG86FcqVA@2:01#crop=0.175,0.24,0.27,0.5)

## Ubuntu in de VM installeren

De VM start op in het installatieprogramma van Ubuntu.

1. Kies je toetsenbordindeling en klik op **Continue**.
2. Volg de aanwijzingen van het installatieprogramma. De standaardinstellingen werken; de schijf
   die het wist, is de virtuele schijf van de VM, niet je Windows-schijf.
3. Verschijnt **Installation Complete**, klik dan op **Restart Now** en log in.

!!! warning
    Biedt Ubuntu aan om te upgraden naar 24.04, weiger dan. De robotsoftware in dit boek heeft 22.04
    nodig.

## Overbodige hardware verwijderen en het netwerk instellen

1. Sluit de VM af: systeemmenu (rechtsboven) > **Power Off / Log Out** > **Power Off...**.
2. Toont VMware een hint over **Removable Devices**, klik dan op **OK**. Elk USB-apparaat is
   verbonden met Windows of met de VM, niet met allebei.

3. Klik in VMware Workstation Player met de rechtermuisknop op je VM `Ubuntu 22.04` en kies
   **Settings...**.

    ![Open de instellingen van de VM.](yt:q9uG86FcqVA@4:30#crop=0.045,0.085,0.46,0.7)

4. Selecteer de restanten van Easy Install en klik op **Remove**: beide **CD/DVD (SATA)**-stations
   (de Ubuntu-`.iso` en `autoinst.iso`) en de **Floppy** (`autoinst.flp`).

    ![Verwijder de cd/dvd-stations en de diskette.](yt:q9uG86FcqVA@4:42#crop=0.04,0.01,0.48,0.85)

5. Om de VM bereikbaar te maken vanaf je lokale netwerk, selecteer je **Network Adapter** en zet je
   **Network connection** van **NAT** op **Bridged: Connected directly to the physical network**.
   Laat **Replicate physical network connection state** aangevinkt.

    ![Zet de netwerkverbinding op Bridged.](yt:q9uG86FcqVA@4:52#crop=0.04,0.01,0.48,0.85)

    !!! tip "Waarom bridged?"
        Met NAT verstopt de VM zich achter het IP-adres van je pc. Bridged geeft hem een eigen
        adres op je netwerk, als een aparte computer.

6. Klik op **Configure Adapters** en vink alleen de fysieke adapter aan die je gebruikt. Mijn pc zit
   op wifi, dus ik houd alleen **Realtek 8822CE Wireless LAN 802.11ac PCI-E NIC**. Bij jou zijn de
   namen anders. Klik op **OK**.

    ![Alleen bridgen naar de wifi-adapter.](yt:q9uG86FcqVA@5:02#crop=0.045,0.045,0.2,0.29)

7. Klik op **OK** en start de VM.

## De robotsoftware installeren en USB-apparaten verbinden

Ga verder met hoofdstuk 8 om Arduino, Docker en ROS2 te installeren, en voer elk commando in de VM
uit.

Sluit je een USB-apparaat aan, zoals het ESP32-board van de robot, dan vraagt VMware of het met
Windows (de host) of met de VM verbonden moet worden.

![Verbind de CP2102-USB-naar-UART-brug van de ESP32 met de host of met de VM.](yt:q9uG86FcqVA@5:26#crop=0.355,0.365,0.29,0.28)

- **Connect to the host** als de Arduino IDE op Windows draait.
- **Connect to a virtual machine** (`Ubuntu 22.04`) als de Arduino IDE in de VM draait.

Vink **Remember my choice and do not ask again** pas aan als je het zeker weet.
