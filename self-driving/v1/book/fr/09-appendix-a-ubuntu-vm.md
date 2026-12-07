# Annexe A. Exécutez Ubuntu dans une machine virtuelle sous Windows

Vidéo (en anglais) : [How to set up Ubuntu 22.04 on a Windows PC - using a virtual machine](https://youtu.be/q9uG86FcqVA)
{: .video-link }

!!! note "À n'utiliser que si WSL2 refuse de s'installer"
    Je ne recommande pas cette approche : d'après mon expérience, une machine virtuelle rend ROS2
    lent. Utilisez WSL2 si vous le pouvez.

Vous allez créer ici une machine virtuelle (VM) avec VMware Workstation Player, gratuit pour un
usage personnel, et y installer Ubuntu 22.04. Continuez ensuite avec le chapitre 8, en exécutant
chaque commande dans la VM. Vous pouvez garder l'Arduino IDE sous Windows (chapitre 2) au lieu de
l'installer dans la VM.

Il vous faut environ 50 Go d'espace disque libre et assez de RAM pour donner au moins 4 Go à la VM ;
16 Go dans le PC, c'est confortable.

## Installez VMware Workstation Player

1. Téléchargez l'installateur de VMware Workstation pour Windows. Il est désormais gratuit pour un
   usage personnel, éducatif et commercial, sans clé de licence. La vidéo utilise VMware
   Player 17.6.3.

    !!! tip "Où le télécharger"
        J'ai eu une bonne expérience en le téléchargeant depuis TechSpot (cherchez « VMware
        Workstation TechSpot »). Vous pouvez aussi le télécharger directement chez Broadcom, mais il
        faut un compte Broadcom et, d'après mon expérience, c'est laborieux.

2. Lancez l'installateur, acceptez le contrat de licence et cliquez sur **Next**.
3. Sur la page **Custom Setup**, gardez le dossier par défaut
   (`C:\Program Files (x86)\VMware\VMware Player\`) et la case **Add VMware Workstation console
   tools into system PATH**. Cliquez sur **Next**.

    ![La page Custom Setup.](yt:q9uG86FcqVA@0:36#crop=0.33,0.26,0.34,0.47)

4. Sur la page **User Experience Settings**, choisissez vos options de mise à jour et de Customer
   Experience, puis cliquez sur **Next**.

5. Gardez les raccourcis, cliquez sur **Next**, puis sur **Install**.

## Téléchargez Ubuntu 22.04

1. Pendant l'installation de VMware, cherchez « Ubuntu 22.04 download » pour arriver sur
   `releases.ubuntu.com/jammy/` (22.04.5 LTS au moment de l'enregistrement).
2. Sous **Desktop image**, cliquez sur **64-bit PC (AMD64) desktop image**. Le fichier `.iso` pèse
   plusieurs gigaoctets.

![Téléchargez l'image desktop 64 bits.](yt:q9uG86FcqVA@0:59)

!!! tip
    Téléchargez la 22.04, pas la version la plus récente. Le logiciel ROS2 du robot est prévu pour
    la 22.04.

## Créez la machine virtuelle

1. Lancez VMware Workstation Player et cliquez sur **Create a New Virtual Machine**.

2. Sélectionnez **Installer disc image file (iso)**, cliquez sur **Browse...** et choisissez le
   fichier `.iso` d'Ubuntu. VMware détecte « Ubuntu 64-bit 22.04.5 » et utilisera Easy Install.
   Cliquez sur **Next**.

    ![Sélectionnez l'image Ubuntu téléchargée.](yt:q9uG86FcqVA@1:16#crop=0.175,0.24,0.27,0.5)

3. Saisissez votre nom complet, votre nom d'utilisateur Ubuntu et votre mot de passe. Cliquez sur
   **Next**.

    ![Easy Install Information.](yt:q9uG86FcqVA@1:25#crop=0.175,0.24,0.27,0.5)

4. Nommez la VM, par exemple `Ubuntu 22.04`, et placez **Location** hors de OneDrive, par exemple
   `C:\Users\<you>\VM\Ubuntu 22.04`. Cliquez sur **Next**.

    ![Nommez la VM et stockez-la hors de OneDrive.](yt:q9uG86FcqVA@1:40#crop=0.175,0.24,0.27,0.5)

    !!! warning "Gardez les fichiers de la VM hors de OneDrive"
        L'emplacement par défaut est `...\OneDrive\Documents\Virtual Machines\`. OneDrive
        sauvegarderait sans arrêt les énormes fichiers de la VM, qui changent en permanence, et
        ralentirait votre PC et votre réseau.

5. Sur la page **Specify Disk Capacity**, je règle **Maximum disk size** sur `50` Go au lieu des
   20 Go recommandés et je choisis **Store virtual disk as a single file**. Le fichier grossit selon
   les besoins. Cliquez sur **Next**.

    ![Disque de 50 Go, fichier unique.](yt:q9uG86FcqVA@1:46#crop=0.175,0.24,0.27,0.5)

6. Sur la page **Ready to Create Virtual Machine**, cliquez sur **Customize Hardware...**.
7. Réglez **Memory** et **Processors**. Mon PC a 16 Go et 8 cœurs, je donne donc à la VM 8 Go
   (8192 Mo) et 4 cœurs. Prévoyez au moins 4 Go. Cliquez sur **Close**.

    ![8 Go de mémoire et 4 cœurs de processeur.](yt:q9uG86FcqVA@1:58#crop=0.075,0.08,0.47,0.83)

8. Laissez **Power on this virtual machine after creation** coché et cliquez sur **Finish**.

    ![Récapitulatif : disque de 50 Go, 8192 Mo de mémoire, 4 cœurs.](yt:q9uG86FcqVA@2:01#crop=0.175,0.24,0.27,0.5)

## Installez Ubuntu dans la VM

La VM démarre sur l'installateur d'Ubuntu.

1. Choisissez la disposition de votre clavier et cliquez sur **Continue**.
2. Suivez les instructions de l'installateur. Ses valeurs par défaut conviennent ; le disque qu'il
   efface est le disque virtuel de la VM, pas votre disque Windows.
3. Quand **Installation Complete** apparaît, cliquez sur **Restart Now**, puis connectez-vous.

!!! warning
    Si Ubuntu propose de passer à la 24.04, refusez. Le logiciel du robot décrit dans ce livre a
    besoin de la 22.04.

## Retirez le matériel inutile et configurez le réseau

1. Éteignez la VM : menu système (en haut à droite) > **Power Off / Log Out** > **Power Off...**.
2. Si VMware affiche un message **Removable Devices**, cliquez sur **OK**. Chaque périphérique USB
   se connecte soit à Windows, soit à la VM, pas aux deux.

3. Dans VMware Workstation Player, faites un clic droit sur votre VM `Ubuntu 22.04` et choisissez
   **Settings...**.

    ![Ouvrez les paramètres de la VM.](yt:q9uG86FcqVA@4:30#crop=0.045,0.085,0.46,0.7)

4. Sélectionnez et retirez (**Remove**) les restes d'Easy Install : les deux lecteurs
   **CD/DVD (SATA)** (le fichier `.iso` d'Ubuntu et `autoinst.iso`) et la disquette **Floppy**
   (`autoinst.flp`).

    ![Retirez les lecteurs CD/DVD et la disquette.](yt:q9uG86FcqVA@4:42#crop=0.04,0.01,0.48,0.85)

5. Pour rendre la VM accessible depuis votre réseau local, sélectionnez **Network Adapter** et
   passez **Network connection** de **NAT** à **Bridged: Connected directly to the physical
   network**. Laissez **Replicate physical network connection state** coché.

    ![Réglez la connexion réseau sur Bridged.](yt:q9uG86FcqVA@4:52#crop=0.04,0.01,0.48,0.85)

    !!! tip "Pourquoi le mode Bridged ?"
        En NAT, la VM se cache derrière l'adresse IP de votre PC. Le mode Bridged lui donne sa propre
        adresse sur votre réseau, comme un ordinateur distinct.

6. Cliquez sur **Configure Adapters** et ne cochez que l'adaptateur physique que vous utilisez. Mon
   PC est en Wi-Fi, je ne garde donc que **Realtek 8822CE Wireless LAN 802.11ac PCI-E NIC**. Vos
   noms seront différents. Cliquez sur **OK**.

    ![Pont vers l'adaptateur Wi-Fi uniquement.](yt:q9uG86FcqVA@5:02#crop=0.045,0.045,0.2,0.29)

7. Cliquez sur **OK** et lancez la VM.

## Installez le logiciel du robot et connectez les périphériques USB

Continuez avec le chapitre 8 pour installer Arduino, Docker et ROS2, en exécutant chaque commande
dans la VM.

Quand vous branchez un périphérique USB, comme la carte ESP32 du robot, VMware vous demande s'il
faut le connecter à Windows (l'hôte) ou à la VM.

![Connectez le pont USB-UART CP2102 de l'ESP32 à l'hôte ou à la VM.](yt:q9uG86FcqVA@5:26#crop=0.355,0.365,0.29,0.28)

- **Connect to the host** si l'Arduino IDE tourne sous Windows.
- **Connect to a virtual machine** (`Ubuntu 22.04`) si l'Arduino IDE tourne dans la VM.

Ne cochez pas **Remember my choice and do not ask again** tant que vous n'êtes pas sûr de vous.
