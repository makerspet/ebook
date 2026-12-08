# 2. Εγκαταστήστε το λογισμικό σε PC με Windows

Βίντεο (στα αγγλικά): [Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

Το κεφάλαιο έχει δύο μέρη. Πρώτα εγκαθιστάτε το Arduino IDE με τα εργαλεία μεταγλώττισης για το
ESP32 και το firmware του ρομπότ, και ελέγχετε ότι το firmware μεταγλωττίζεται. Μετά εγκαθιστάτε
το λογισμικό του PC που ελέγχει το ρομπότ: το ROS2 τρέχει σε Linux, οπότε προσθέτετε το WSL2, το
Docker Desktop, έναν διακομιστή X (X server, για να βλέπετε τα γραφικά προγράμματα του Linux) και
το PowerShell, και στη συνέχεια κατεβάζετε το image του λογισμικού του ρομπότ.

Χρειάζεστε ένα PC με Windows 10 (ή νεότερα) με τουλάχιστον 8 GB RAM και σύνδεση στο διαδίκτυο,
αλλά όχι το ρομπότ. Περιμένετε μεγάλες λήψεις και μερικές επανεκκινήσεις.

!!! note
    Σε Ubuntu Linux, πηγαίνετε κατευθείαν στο κεφάλαιο 8. Μόνο για προσομοίωση (κεφάλαιο 6),
    παραλείψτε το τμήμα για το Arduino: εγκαταστήστε το WSL2, το Docker Desktop, τον διακομιστή X
    και το PowerShell, και κατεβάστε το Docker image.

!!! tip "Ποιο Arduino IDE;"
    Λειτουργούν και το Arduino IDE 2.x και το 1.8.19. Προτείνω το **1.8.19**: είναι δοκιμασμένο και
    «παγωμένο», οπότε δεν θα αλλάξει ξαφνικά, ενώ το 2.x μού έχει δημιουργήσει κάποιους πονοκεφάλους.
    Αυτό το κεφάλαιο καλύπτει πρώτα το 2.x και μετά το [1.8.19](#if-you-prefer-arduino-ide-1-8-19).

## Εγκαταστήστε το Arduino IDE 2

1. Στο arduino.cc, ανοίξτε το **Software** και στο **Arduino IDE 2.x** κατεβάστε την πρώτη επιλογή
   **Windows** (Win 10 and newer, 64 bits). Στο βίντεο χρησιμοποιήθηκε το Arduino IDE 2.3.4.
   ![Οι επιλογές λήψης του Arduino IDE 2.](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. Τρέξτε το πρόγραμμα εγκατάστασης, αποδεχτείτε τις προεπιλογές και ανοίξτε το IDE. Αν το Windows
   Firewall ρωτήσει, κάντε κλικ στο **Allow**.

## Προσθέστε τα εργαλεία της Espressif για το ESP32

Ο εγκέφαλος του ρομπότ είναι ένα ESP32, οπότε το IDE χρειάζεται τον μεταγλωττιστή και το SDK της
Espressif για το ESP32.

1. Πηγαίνετε στο **File → Preferences**. Στο **Additional boards manager URLs**, επικολλήστε αυτό το
   URL και κάντε κλικ στο **OK**:

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences: επικολλήστε το URL της Espressif και κάντε κλικ στο OK.](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. Πηγαίνετε στο **Tools → Board → Boards Manager**.
3. Αναζητήστε `Espressif`. Για το **esp32 by Espressif Systems**, επιλέξτε την έκδοση **2.0.17**, όχι
   τη νεότερη, και κάντε κλικ στο **INSTALL**. Μετά κλείστε το IDE.
   ![Επιλέξτε την έκδοση 2.0.17.](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "Μετά την εγγραφή του βίντεο"
    Μείνετε στο πακέτο πλακέτας ESP32 **2.0.17**:

    - Όχι στο **2.0.15**: το HardwareSerial του είναι χαλασμένο, οπότε το firmware μεταγλωττίζεται
      αλλά το LiDAR δεν επιστρέφει δεδομένα. Το 2.0.16 ή νεότερο λειτουργεί· προτείνεται το 2.0.17.
    - Όχι στο **3.x**: αφαίρεσε τις `ledcAttachPin`/`ledcSetup`, που χρησιμοποιεί το firmware.

## Κατεβάστε το project του firmware του ρομπότ {: #download-the-robot-firmware-project }

1. Ανοίξτε το [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) και κάντε κλικ στο
   **Releases**.
   ![Το αποθετήριο kaiaai/firmware· το Releases είναι στα δεξιά.](yt:IOQBNl0O_tI@1:34)
2. Στην τελευταία έκδοση, αναπτύξτε το **Assets** και κατεβάστε το **Source code (zip)**.
   ![Κατεβάστε το Source code (zip).](yt:IOQBNl0O_tI@1:38)
3. Ανοίξτε το ZIP (`firmware-0.8.6.zip` τη στιγμή που γράφονται αυτές οι γραμμές) και μπείτε στον φάκελο `firmware-*`. Περιέχει
   τα `.arduinoIDE`, `kaiaai-esp32`, `libraries`, `tools` και μερικά αρχεία.
   ![Μέσα στον φάκελο firmware-*.](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. Αντιγράψτε **όλο** το περιεχόμενο αυτού του φακέλου στον φάκελο των sketches του Arduino,
   συνήθως `Documents\Arduino`. Έτσι εγκαθίσταται το project του firmware και οι δοκιμασμένες
   εκδόσεις των βιβλιοθηκών που χρειάζεται.
   ![Αντιγράψτε τα πάντα στον φάκελο των sketches.](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    Ο φάκελος των sketches εμφανίζεται ως **Sketchbook location** στο **File → Preferences**. Με το
    OneDrive, μπορεί να βρίσκεται μέσα στο OneDrive, όπως στο βίντεο.

## Εγκαταστήστε το πρόσθετο του Arduino IDE

Το πρόσθετο `arduino-spiffs-upload` ανεβάζει αργότερα τα αρχεία ρυθμίσεων του ρομπότ στο ESP32.

1. Στο ZIP, μπείτε στο `.arduinoIDE` και μετά στο `plugins`.
2. Αντιγράψτε όλο το περιεχόμενό του στον φάκελο πρόσθετων του Arduino IDE, και δημιουργήστε τον αν
   χρειάζεται:

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    Αντικαταστήστε το `YourUserName` με το όνομα χρήστη σας στα Windows.

    ![Αντιγράψτε το arduino-spiffs-upload-1.1.5.vsix στον φάκελο .arduinoIDE\plugins.](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## Μεταγλωττίστε το firmware

1. Ανοίξτε το Arduino IDE. Αν προτείνει ενημερώσεις βιβλιοθηκών ή πλακετών, κάντε κλικ στο
   **LATER**. Οι νεότερες εκδόσεις μπορεί να χαλάσουν τη μεταγλώττιση.
   ![Κάντε κλικ στο LATER στις προτάσεις ενημέρωσης.](yt:IOQBNl0O_tI@2:20)
2. Πηγαίνετε στο **File → Open** και ανοίξτε το sketch `kaiaai-esp32` από τον φάκελο των sketches.
3. Κάντε κλικ στον επιλογέα πλακέτας, επιλέξτε **Select other board and port**, αναζητήστε `doit`,
   επιλέξτε **DOIT ESP32 DEVKIT V1** και κάντε κλικ στο **OK**. Για τη μεταγλώττιση δεν χρειάζεται θύρα.
   ![Επιλέξτε DOIT ESP32 DEVKIT V1.](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. Κάντε κλικ στο **Verify** (το σημάδι ελέγχου). Η μεταγλώττιση μπορεί να κρατήσει λίγα λεπτά και
   πρέπει να τελειώσει χωρίς σφάλματα, με μια σύνοψη της μνήμης.
   ![Το firmware μεταγλωττίστηκε.](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "Μετά την εγγραφή του βίντεο"
    Το Library Manager του Arduino IDE 2.x μπορεί να αντικαταστήσει σιωπηλά τις ενσωματωμένες
    βιβλιοθήκες `MotorController` και `PID` με ομώνυμες βιβλιοθήκες άλλων δημιουργών, προκαλώντας
    σφάλματα όπως `use of deleted function MotorController()` ή `ledcAttachPin was not declared`.
    Για να το αποφύγετε, μετονομάστε τις βιβλιοθήκες του kaiaai στο `Documents\Arduino\libraries`
    (για παράδειγμα σε `MotorController_kaia`).

!!! tip "Σφάλμα μεταγλώττισης: `#error This code runs on ESP32`"
    Δεν έχει επιλεγεί πλακέτα ESP32. Επιλέξτε την όπως στο βήμα 3. Αν δεν εμφανίζονται πλακέτες
    ESP32, προσθέστε πρώτα τα εργαλεία της Espressif.

## Αν προτιμάτε το Arduino IDE 1.8.19 {: #if-you-prefer-arduino-ide-1-8-19 }

Χρησιμοποιήστε αυτή την ενότητα αντί για το IDE 2· αλλιώς πηγαίνετε στο
[Εγκαταστήστε το WSL2 στα Windows](#install-windows-wsl2).

1. Στο **Software** του arduino.cc, στο **Legacy IDE (1.8.X)**, κατεβάστε το **Arduino IDE 1.8.19**
   για Windows (Win 7 and newer). Εγκαταστήστε το και ανοίξτε το.
   ![Το Arduino IDE 1.8.19 στην ενότητα Legacy IDE.](yt:IOQBNl0O_tI@2:56)
2. Στο **File → Preferences**, επικολλήστε το ίδιο URL της Espressif στο **Additional Boards Manager URLs**.
   Στο **Tools → Board → Boards Manager**, αναζητήστε `esp32`, επιλέξτε την έκδοση **2.0.17** του
   **esp32 by Espressif Systems** και κάντε κλικ στο **Install**.

<div class="pair" markdown="1">
![File → Preferences στο IDE 1.8.19.](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager: esp32 2.0.17.](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. Αντιγράψτε το project του firmware στο `Documents\Arduino` όπως στο
   [Κατεβάστε το project του firmware του ρομπότ](#download-the-robot-firmware-project). Με το IDE 1.8.19,
   ο φάκελος `tools` που αντιγράψατε προσθέτει το **Tools → ESP32 Sketch Data Upload**· παραλείψτε το βήμα του πρόσθετου.
4. Πηγαίνετε στο **File → Open** και ανοίξτε το `Documents\Arduino\kaiaai-esp32`.
5. Πηγαίνετε στο **Tools → Board → ESP32 Arduino** και επιλέξτε **ESP32 Dev Module**.
   ![Επιλέξτε ESP32 Dev Module.](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. Κάντε κλικ στο **Verify**. Μπορεί να κρατήσει λίγα λεπτά και πρέπει να τελειώσει χωρίς σφάλματα.
   ![Μεταγλώττιση στο Arduino IDE 1.8.19.](yt:IOQBNl0O_tI@4:16)

## Εγκαταστήστε το WSL2 στα Windows {: #install-windows-wsl2 }

Το ROS2, το λογισμικό που ελέγχει το ρομπότ, τρέχει σε Linux. Το WSL2 (Windows Subsystem for Linux)
τρέχει Linux στο PC σας με Windows.

1. Κάντε κλικ στο **Start**, πληκτρολογήστε `cmd` και, στο **Command Prompt**, επιλέξτε **Run as administrator**.
   ![Τρέξτε το Command Prompt ως διαχειριστής.](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. Τρέξτε αυτή την εντολή και περιμένετε μέχρι να αναφέρει επιτυχία:

    ```
    wsl --install --no-distribution
    ```

    ![Το WSL2 εγκαταστάθηκε· κάντε επανεκκίνηση για να ολοκληρωθεί.](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. Κάντε επανεκκίνηση του PC.

!!! update "Μετά την εγγραφή του βίντεο"
    Αν η εγκατάσταση του WSL2 αποτύχει, ακολουθήστε τις οδηγίες εγκατάστασης και αντιμετώπισης
    προβλημάτων του WSL της Microsoft στο learn.microsoft.com. Ως έσχατη λύση, τρέξτε το Ubuntu σε
    εικονική μηχανή (παράρτημα A), αν και κατά την εμπειρία μου το ROS2 γίνεται έτσι αργό.

## Εγκαταστήστε το Docker Desktop

Το Docker εγκαθιστά και τρέχει μια μεγάλη συλλογή λογισμικού ρομποτικής με μία κίνηση.

1. Πηγαίνετε στο docs.docker.com/desktop/install/windows-install/ και κατεβάστε το
   **Docker Desktop for Windows - x86_64** (για ένα τυπικό PC με Intel ή AMD).
   ![Κατεβάστε το πρόγραμμα εγκατάστασης x86_64.](yt:IOQBNl0O_tI@4:54)
2. Τρέξτε το `Docker Desktop Installer.exe`, αφήστε επιλεγμένο το **Add shortcut to desktop** και κάντε κλικ στο **OK**.
3. Στο **Installation succeeded**, κάντε κλικ στο **Close and restart**.
   ![Κάντε κλικ στο Close and restart.](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    Το Docker Desktop είναι δωρεάν για προσωπική χρήση· η εμπορική χρήση σε μεγαλύτερες επιχειρήσεις
    απαιτεί συνδρομή επί πληρωμή.

## Εγκαταστήστε τον διακομιστή X

Ο διακομιστής X εμφανίζει τα γραφικά του λογισμικού Linux του ρομπότ, όπως την προβολή του χάρτη,
στην επιφάνεια εργασίας των Windows. Στο βίντεο χρησιμοποιείται το VcXsrv.

1. Ανοίξτε το [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/) και κάντε
   κλικ στο **Download**.
   ![Κατεβάστε το VcXsrv από το SourceForge.](yt:IOQBNl0O_tI@5:34)
2. Τρέξτε το πρόγραμμα εγκατάστασης `vcxsrv` με τα προεπιλεγμένα στοιχεία και τον προεπιλεγμένο φάκελο.

## Ξεκινήστε το Docker Desktop και τον διακομιστή X

1. Ξεκινήστε το **Docker Desktop** από το εικονίδιό του στην επιφάνεια εργασίας. Δεν χρειάζεται
   λογαριασμός: κάντε κλικ στο **Skip** στην οθόνη σύνδεσης και στην έρευνα. Μόλις ξεκινήσει το
   Docker Engine, κλείστε το παράθυρο· η μηχανή συνεχίζει να τρέχει.

![Το Docker Engine ξεκινά.](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. Ξεκινήστε το **XLaunch** από την επιφάνεια εργασίας. Στο **Display settings**, ορίστε το
   **Display number** σε `0` (μηδέν), αφήστε το **Multiple windows** και κάντε κλικ στο **Next**.
   Αποδεχτείτε τις υπόλοιπες προεπιλογές και κάντε κλικ στο **Finish**.
   ![Ορίστε το Display number σε 0.](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    Ξεκινάτε τον διακομιστή X μετά από κάθε επανεκκίνηση του PC, πριν ανοίξετε οποιοδήποτε γραφικό
    πρόγραμμα του ρομπότ. Αν το RViz ή άλλο γραφικό πρόγραμμα του ROS2 αναφέρει
    `could not connect to display`, ο διακομιστής X δεν τρέχει.

## Εγκαταστήστε το PowerShell

Θα πληκτρολογείτε τις εντολές Docker του ρομπότ στο PowerShell.

1. Ανοίξτε το [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell) και κάντε
   κλικ στο **Releases**.
   ![Ανοίξτε τις εκδόσεις του PowerShell.](yt:IOQBNl0O_tI@6:22)
2. Στο **Assets** της τελευταίας έκδοσης, κατεβάστε το `PowerShell-<version>-win-x64.exe` (στο βίντεο,
   `PowerShell-7.5.0-win-x64.exe`).
   ![Κατεβάστε το αρχείο win-x64.exe.](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. Τρέξτε το πρόγραμμα εγκατάστασης.
4. Κάντε κλικ στο **Start**, πληκτρολογήστε `powershell` και ανοίξτε το **PowerShell 7 (x64)**. Καρφιτσώστε το στη γραμμή εργασιών.
   ![Το PowerShell 7 (x64), όχι το παλαιότερο Windows PowerShell.](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## Κατεβάστε το image του λογισμικού του ρομπότ

1. Βεβαιωθείτε ότι το Docker Desktop τρέχει.
2. Στο PowerShell, πληκτρολογήστε:

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![Το docker pull στο PowerShell.](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. Το image είναι μεγάλο. Όταν τελειώσει, το PowerShell εμφανίζει
   `Status: Downloaded newer image for kaiaai/kaiaai:iron`.
   ![Το image κατέβηκε.](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "Το `docker pull` αποτυγχάνει με `error during connect`"
    Ένα σφάλμα σαν αυτό:

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    σημαίνει ότι η μηχανή του Docker δεν τρέχει. Ξεκινήστε το Docker Desktop, περιμένετε να
    ξεκινήσει η μηχανή και δοκιμάστε ξανά.

!!! update "Μετά την εγγραφή του βίντεο"
    Διατίθεται επίσης ένα image για ROS2 Jazzy, το `kaiaai/kaiaai:jazzy`. Αυτό το βιβλίο χρησιμοποιεί
    το image Iron, το `kaiaai/kaiaai:iron`.

Το λογισμικό εγκαταστάθηκε. Στη συνέχεια, θα ανεβάσετε το firmware και θα θέσετε το ρομπότ σε
λειτουργία.
