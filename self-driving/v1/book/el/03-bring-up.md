# 3. Ανεβάστε το firmware και θέστε το ρομπότ σε λειτουργία

Βίντεο (στα αγγλικά): [Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

Ανεβάζετε στο ESP32 το firmware και τις ρυθμίσεις του («δεδομένα του sketch»), συνδέετε το ρομπότ
στο WiFi σας και ξεκινάτε το λογισμικό ROS2 στο PC σας. Στο τέλος οδηγείτε τους τροχούς από το
πληκτρολόγιο και βλέπετε ζωντανά τα δεδομένα του LiDAR.

Χρειάζεστε το συναρμολογημένο ρομπότ (κεφάλαιο 1) και το λογισμικό του PC από το κεφάλαιο 2.
Υπολογίστε περίπου 30 λεπτά.

## Ανεβάστε το firmware

Αυτά τα βήματα χρησιμοποιούν το Arduino IDE 2.x. Με το IDE 1.8.19, δείτε παρακάτω το
[Αν χρησιμοποιείτε το Arduino IDE 1.8.19](#ide1-upload)· διαφέρουν μόνο τα μενού.

1. Ανοίξτε το sketch `kaiaai-esp32`. Αν το IDE προτείνει ενημερώσεις βιβλιοθηκών ή πλακετών, κάντε κλικ στο **LATER**.

   ![Κλείστε τα αναδυόμενα παράθυρα ενημέρωσης. Μην κάνετε ενημέρωση.](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. Συνδέστε το ESP32 στο PC σας μέσω USB, με τον διακόπτη τροφοδοσίας της πλακέτας στο **off**.

   ![Συνδέστε το καλώδιο USB στο ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Στον επιλογέα πλακέτας, επιλέξτε **DOIT ESP32 DEVKIT V1** και τη θύρα COM σας (`COM3` στο βίντεο).

   ![Επιλέξτε την πλακέτα και τη θύρα COM.](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. Κάντε κλικ στο **Upload** (το δεξί βέλος). Η πρώτη μεταγλώττιση αργεί λίγο.
5. Όταν η έξοδος δείξει `Connecting....`, πατήστε και κρατήστε το **BOOT** για 3 έως 5 δευτερόλεπτα,
   ώστε το ESP32 να μπει σε λειτουργία λήψης (download mode).

   <div class="pair" markdown="1">
   ![Το ανέβασμα αρχίζει να συνδέεται…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…πατήστε τώρα το BOOT για 3–5 δευτερόλεπτα.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "Μετά την εγγραφή του βίντεο"
    Ορισμένες πλακέτες ESP32 δεν χρειάζονται πάτημα του BOOT· αν το ανέβασμα πετύχει χωρίς αυτό,
    όλα καλά. Αν αποτύχει με `Failed to connect to ESP32: No serial data received`, δοκιμάστε ξανά
    και πατήστε το BOOT μόλις εμφανιστεί το `Connecting...`.

6. Επιβεβαιώστε ότι το ανέβασμα πέτυχε: η έξοδος τελειώνει με `Hash of data verified.` και
   `Hard resetting via RTS pin...`.

   ![Επιτυχές ανέβασμα του firmware.](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. Ανοίξτε το **Tools → Serial Monitor** (σειριακή οθόνη) στα **115200 baud** και πατήστε το κουμπί **EN** (επαναφορά) του ESP32.

   ![Πατήστε το κουμπί επαναφοράς (EN) του ESP32.](frames/press_esp32_reset.jpg)

8. Το ESP32 εκκινεί και ζητά τα δεδομένα του sketch, όπως αναμένεται:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![Το ESP32 ζητά τα δεδομένα του sketch.](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## Ανεβάστε τα δεδομένα του sketch

Τα δεδομένα του sketch είναι το αρχείο ρυθμίσεων του ρομπότ, `config.yaml`, και η ιστοσελίδα
ρύθμισης του WiFi. Βρίσκονται σε ξεχωριστή περιοχή της μνήμης flash (SPIFFS), γι' αυτό ανεβαίνουν
χωριστά.

1. **Κλείστε το Serial Monitor**· κρατά δεσμευμένη τη θύρα COM και το ανέβασμα θα αποτύχει.
2. Ανοίξτε το **Sketch → Show Sketch Folder** και μπείτε στον φάκελο `data`. Περιέχει το
   `config.yaml`, που φορτώνει το firmware κατά την εκκίνηση, αρχεία ρυθμίσεων για άλλο υλικό, το
   `favicon.png` και το `index.html`.

   ![Ο φάκελος data.](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. Διαγράψτε όλα τα αρχεία `.yaml` **εκτός από** το `config_mini_bdc_30p.yaml`, τις ρυθμίσεις για το
   BLD-120MM-PACK με την πλακέτα BDC-30P. Κρατήστε τα `favicon.png` και `index.html`.
4. Μετονομάστε το `config_mini_bdc_30p.yaml` σε `config.yaml`. Ορίζει τις ακίδες του ESP32, τους κινητήρες και το μοντέλο του LiDAR.

   <div class="pair" markdown="1">
   ![Κρατήστε μόνο τις ρυθμίσεις της BDC-30P…](yt:tKfVU1n5TjA@1:44)
   ![…και μετονομάστε το σε config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. Κάντε κλικ μέσα στο παράθυρο του κώδικα, πατήστε **Ctrl+Shift+P**, πληκτρολογήστε `Upload` και κάντε κλικ στο
   **Upload SPIFFS to Pico/ESP8266/ESP32**. Στο `Connecting....`, κρατήστε πατημένο το **BOOT** για 3 έως 5 δευτερόλεπτα.

   ![Επιλέξτε Upload SPIFFS to Pico/ESP8266/ESP32.](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   Επιβεβαιώστε ότι το ανέβασμα πέτυχε: το IDE δείχνει **SPIFFS upload completed!**

   ![Το ανέβασμα των δεδομένων του sketch ολοκληρώθηκε.](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. Αν αποτύχει αμέσως με `ERROR: No port specified, check IDE menus.`, κάντε επανεκκίνηση του IDE και
   δοκιμάστε ξανά. Συμβαίνει συχνά.

   ![Ένα συνηθισμένο σφάλμα στο ανέβασμα SPIFFS.](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "Αν το ανέβασμα των δεδομένων του sketch εξακολουθεί να αποτυγχάνει"
    - `Could not open COM3, the port doesn't exist`: κλείστε το Serial Monitor, ελέγξτε το καλώδιο USB,
      δοκιμάστε ξανά.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: ένα όνομα αρχείου στο `data` ξεπερνά
      τους 30 χαρακτήρες.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: έχει επιλεγεί λάθος πλακέτα στο IDE.

    Δείτε το παράρτημα B για περισσότερα.

7. Κλείστε την καρτέλα εξόδου SPIFFS Upload, ανοίξτε ξανά το Serial Monitor και πατήστε **EN**. Το ESP32 φορτώνει
   το `config.yaml` και μπαίνει σε λειτουργία ρύθμισης WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![Οι ρυθμίσεις φορτώθηκαν· έτοιμο για τη ρύθμιση του WiFi.](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## Αν χρησιμοποιείτε το Arduino IDE 1.8.19 {: #ide1-upload }

Παραλείψτε αυτή την ενότητα αν χρησιμοποιείτε το IDE 2.x. Με το IDE 1.8.19, ακολουθήστε αυτά τα
βήματα αντί για τις δύο παραπάνω ενότητες.

### Ανεβάστε το firmware

1. Ανοίξτε το sketch `kaiaai-esp32`. Αν το IDE προτείνει ενημερώσεις βιβλιοθηκών ή πλακετών, απορρίψτε τες.
2. Συνδέστε το ESP32 στο PC σας μέσω USB, με τον διακόπτη τροφοδοσίας της πλακέτας στο **off**.

   ![Συνδέστε το καλώδιο USB στο ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Επιλέξτε **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Επιλέξτε ESP32 Dev Module.](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. Επιλέξτε τη θύρα COM σας στο **Tools → Port**.
5. Κάντε κλικ στο **Upload** (το δεξί βέλος). Η πρώτη μεταγλώττιση αργεί λίγο.
6. Όταν η έξοδος δείξει `Connecting....`, πατήστε και κρατήστε το **BOOT** για 3 έως 5 δευτερόλεπτα.

   ![Πατήστε τώρα το BOOT για 3–5 δευτερόλεπτα.](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "Μετά την εγγραφή του βίντεο"
    Ορισμένες πλακέτες ESP32 δεν χρειάζονται πάτημα του BOOT· αν το ανέβασμα πετύχει χωρίς αυτό,
    όλα καλά. Αν αποτύχει με `Failed to connect to ESP32: No serial data received`, δοκιμάστε ξανά
    και πατήστε το BOOT μόλις εμφανιστεί το `Connecting...`.

7. Περιμένετε να τελειώσει το ανέβασμα και επιβεβαιώστε ότι πέτυχε: η έξοδος τελειώνει με
   `Hash of data verified.` και `Hard resetting via RTS pin...`.

   ![Ανέβασμα του firmware στο IDE 1.8.19.](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. Ανοίξτε το **Tools → Serial Monitor** (σειριακή οθόνη) και ορίστε τον ρυθμό baud σε **115200**.
9. Πατήστε το κουμπί **EN** (επαναφορά) του ESP32.

   ![Πατήστε το κουμπί επαναφοράς (EN) του ESP32.](frames/press_esp32_reset.jpg)

10. Επιβεβαιώστε ότι το ESP32 εκκινεί με το νέο firmware και ζητά τα δεδομένα του sketch:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![Το ESP32 εκκινεί με το νέο firmware.](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### Ανεβάστε τα δεδομένα του sketch

1. **Κλείστε το Serial Monitor.** Όσο είναι ανοιχτό, κρατά δεσμευμένη τη θύρα COM και το ανέβασμα
   των δεδομένων του sketch αποτυγχάνει.
2. Ανοίξτε το **Sketch → Show Sketch Folder** και μπείτε στον φάκελο `data`.
3. Διαγράψτε όλα τα αρχεία `.yaml` **εκτός από** το `config_mini_bdc_30p.yaml`. Κρατήστε τα `favicon.png` και
   `index.html`.
4. Μετονομάστε το `config_mini_bdc_30p.yaml` σε `config.yaml`.

   ![Μετονομάστε το σε config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. Εκτελέστε το **Tools → ESP32 Sketch Data Upload**.

   ![Tools → ESP32 Sketch Data Upload.](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. Όταν η έξοδος δείξει `Connecting....`, πατήστε και κρατήστε το **BOOT** για 3 έως 5 δευτερόλεπτα.

   <div class="pair" markdown="1">
   ![Η έξοδος δείχνει Connecting….](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…πατήστε τώρα το BOOT για 3–5 δευτερόλεπτα.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. Επιβεβαιώστε ότι το ανέβασμα πέτυχε: η γραμμή κατάστασης δείχνει **SPIFFS Image Uploaded** και η
   έξοδος τελειώνει με `Hash of data verified.` και `Hard resetting via RTS pin...`.

   ![Το ανέβασμα των δεδομένων του sketch πέτυχε.](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "Αν το ανέβασμα των δεδομένων του sketch αποτύχει"
    - `Could not open COM3, the port doesn't exist`: κλείστε το Serial Monitor, ελέγξτε το καλώδιο USB,
      δοκιμάστε ξανά.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: ένα όνομα αρχείου στο `data` ξεπερνά
      τους 30 χαρακτήρες.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: έχει επιλεγεί λάθος πλακέτα στο IDE.

    Δείτε το παράρτημα B για περισσότερα.

8. Ανοίξτε ξανά το **Tools → Serial Monitor**.
9. Πατήστε το κουμπί **EN** (επαναφορά) του ESP32.
10. Επιβεβαιώστε ότι το ESP32 φορτώνει το `config.yaml` και μπαίνει σε λειτουργία ρύθμισης WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![Το ESP32 εκκινεί και φορτώνει το config.yaml.](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## Ρυθμίστε το WiFi του ρομπότ

Σε λειτουργία ρύθμισης (λειτουργία AP) το ESP32 δημιουργεί το δικό του σημείο πρόσβασης (hotspot),
`KAIA.AI`. Συνδεθείτε σε αυτό και, μέσα από μια ιστοσελίδα, δώστε στο ρομπότ το όνομα και τον κωδικό
του WiFi σας και τη διεύθυνση IP του PC σας, όπου τρέχει το λογισμικό ROS2.

1. Το μπλε LED δραστηριότητας του ESP32 είναι **σταθερά αναμμένο** σε λειτουργία AP.

   ![LED δραστηριότητας σταθερά αναμμένο: λειτουργία AP.](yt:tKfVU1n5TjA@4:04)

   | LED δραστηριότητας | Τι κάνει το ρομπότ |
   |---|---|
   | Σταθερά αναμμένο | Λειτουργία AP, περιμένει τη ρύθμιση του WiFi |
   | Αργό αναβόσβημα, μία φορά το δευτερόλεπτο | Συνδέεται στο WiFi σας |
   | Πολύ αργό αναβόσβημα, μία φορά κάθε 20 δευτερόλεπτα | Συνδεδεμένο στο WiFi, συνδέεται στο PC του ROS2 |
   | Γρήγορο αναβόσβημα | Συνδεδεμένο στο PC του ROS2 |

2. Στο PC σας, σε PowerShell ή `cmd.exe`, τρέξτε:

    ```
    ipconfig
    ```

3. Σημειώστε το **IPv4 Address** κάτω από το **Wireless LAN adapter Wi-Fi** (`192.168.1.113` στο βίντεο),
   όχι κάποιου VMware ή άλλου εικονικού προσαρμογέα.

   ![Σημειώστε το IPv4 Address του προσαρμογέα Wi-Fi.](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. Συνδέστε το PC σας στο ανοιχτό δίκτυο **KAIA.AI**.

   ![Συνδεθείτε στο KAIA.AI.](yt:tKfVU1n5TjA@4:34)

5. Ανοίξτε τη διεύθυνση `http://192.168.4.1` για να εμφανιστεί το **Kaia.ai Robot Configurator**.

   ![Το Kaia.ai Robot Configurator.](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. Γράψτε το όνομα του WiFi σας στο **SSID 2.4GHz** και τον κωδικό του στο **WiFi Password**.
7. Γράψτε τη διεύθυνση IPv4 του PC σας από το βήμα 3 στο **Local PC IPv4** και κάντε κλικ στο **Connect**.

   ![Συμπληρώστε το WiFi και την IP του PC και κάντε κλικ στο Connect.](yt:tKfVU1n5TjA@5:06)

!!! warning "Μόνο WiFi στα 2.4 GHz"
    Το ESP32 δεν μπορεί να χρησιμοποιήσει τα 5 GHz. Αν ο router σας έχει ξεχωριστά ονόματα δικτύων,
    δώστε αυτό των 2.4 GHz (`NETGEAR48`, όχι `NETGEAR48_5G`, στο βίντεο).

8. Η σελίδα δείχνει **Connecting to WiFi...** με τις αποθηκευμένες ρυθμίσεις (το `dest_port 8888` είναι η θύρα που
   χρησιμοποιεί το ρομπότ για να φτάσει στο PC σας). Το ρομπότ τις αποθηκεύει στο `/network.yaml`, κάνει επανεκκίνηση και
   συνδέεται στο WiFi σας:

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![Το ρομπότ έκανε επανεκκίνηση και συνδέθηκε στο WiFi σας.](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. Βεβαιωθείτε ότι το PC σας έχει συνδεθεί ξανά στο WiFi σας πριν συνεχίσετε.

!!! note "Αν αλλάξει η διεύθυνση IP του PC σας"
    Για παράδειγμα μετά από επανεκκίνηση του router, το ρομπότ συνδέεται στο WiFi αλλά δεν βρίσκει
    το PC. Επαναφέρετε τις ρυθμίσεις WiFi του ρομπότ (στο τέλος αυτού του κεφαλαίου) και δώστε τη
    νέα διεύθυνση.

## Ξεκινήστε το λογισμικό του ρομπότ στο PC σας

1. Βεβαιωθείτε ότι το Docker Desktop τρέχει.

   ![Το Docker Desktop πρέπει να τρέχει.](yt:tKfVU1n5TjA@5:30)

2. Βεβαιωθείτε ότι ο διακομιστής X τρέχει· εμφανίζει τα παράθυρα του λογισμικού του ρομπότ (RViz)
   στην επιφάνεια εργασίας σας. Στο βίντεο είναι το VcXsrv, που ξεκινά με το XLaunch: ορίστε το
   **Display number** σε `0` και μετά κάντε κλικ στο **Next** μέχρι το **Finish**.

   ![Στο XLaunch, ορίστε το Display number σε 0.](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. Ανοίξτε το Windows PowerShell και ξεκινήστε το κοντέινερ του λογισμικού του ρομπότ:

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![Ξεκινήστε το κοντέινερ kaiaai/kaiaai:iron.](yt:tKfVU1n5TjA@5:54)

   Η γραμμή εντολών αλλάζει σε κάτι σαν `root@6028bbee19de:/ros_ws#`: ένα κέλυφος Linux μέσα στο
   κοντέινερ. Το ρομπότ επικοινωνεί με το PC στη θύρα 8888/udp, γι' αυτό το `dest_port 8888`.

!!! tip "Αν το docker run αποτύχει"
    - `error during connect: ... dockerDesktopLinuxEngine ...`: ξεκινήστε το Docker Desktop.
    - `Conflict. The container name "/makerspet" is already in use`: το κοντέινερ της προηγούμενης
      συνεδρίας σας τρέχει ακόμη. Τρέξτε `docker container stop makerspet` και δοκιμάστε ξανά. Την
      επόμενη φορά, βγείτε από κάθε κέλυφος με `exit` αντί να κλείσετε το παράθυρο.
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`: κάντε επανεκκίνηση του PC σας.

## Θέστε το ρομπότ σε λειτουργία και δοκιμάστε τους κινητήρες

1. Ανοίξτε το Serial Monitor του Arduino για να παρακολουθείτε τα μηνύματα του ρομπότ.
2. Βάλτε το ρομπότ πάνω σε ένα βάθρο, για παράδειγμα ένα μικρό κουτί, ώστε οι τροχοί να γυρίζουν ελεύθερα.

   ![Οι τροχοί στον αέρα.](yt:tKfVU1n5TjA@6:10)

3. Γυρίστε τον διακόπτη τροφοδοσίας στο **on** και πατήστε **EN**. Το ρομπότ συνδέεται στο WiFi σας και προσπαθεί να φτάσει στο
   PC σας (`Connecting to Micro-ROS agent 192.168.1.113 ...`). Αν το WiFi αποτύχει, πατήστε ξανά **EN**.
4. Στο κέλυφος του κοντέινερ, τρέξτε:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Τρέξτε το launch του φυσικού ρομπότ.](yt:tKfVU1n5TjA@6:26)

5. Το ρομπότ συνδέεται και το Serial Monitor τυπώνει περιοδικά την κατάστασή του:

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![Το ρομπότ αναφέρει την κατάστασή του στο Serial Monitor.](frames/telem_robot_status.jpg)

6. Το LED δραστηριότητας τώρα αναβοσβήνει γρήγορα.

!!! tip "Διαβάστε τη γραμμή κατάστασης"
    Το `Telem` δείχνει την ταχύτητα του LiDAR, τις ταχύτητες των τροχών, την τάση της μπαταρίας και
    την ισχύ του σήματος WiFi (RSSI). **Το LiDAR RPM δεν πρέπει να είναι μηδέν.** Αν μένει `0.00`,
    ελέγξτε τα καλώδια του LiDAR και ότι το `config.yaml` ταιριάζει με το LiDAR σας (LD14P από
    προεπιλογή).

!!! update "Μετά την εγγραφή του βίντεο: antivirus"
    Το antivirus μπορεί να μπλοκάρει τη σύνδεση του ρομπότ με το PC σας. Το δικό μου Avast άρχισε να
    μπλοκάρει αυτές τις θύρες τον Δεκέμβριο του 2025. Αν το ρομπότ συνδέεται στο WiFi αλλά ποτέ στο
    PC, δοκιμάστε να απενεργοποιήσετε το antivirus σας.

!!! tip "Συνδεδεμένο στο WiFi, αλλά όχι στο PC;"
    Αν το `Connecting to Micro-ROS agent ...` επαναλαμβάνεται χωρίς `success`:

    - Ελέγξτε ότι το `physical.launch.py` τρέχει στο κοντέινερ.
    - Ελέγξτε ότι το ρομπότ και το PC είναι στο ίδιο δίκτυο και ότι αυτό δεν εμποδίζει τις συσκευές
      να επικοινωνούν μεταξύ τους (απομόνωση πελατών, «client isolation»), όπως κάνουν συχνά τα
      δίκτυα σε καφέ, εστιατόρια και πανεπιστήμια.
    - Ελέγξτε ότι η διεύθυνση IP του PC σας δεν έχει αλλάξει.
    - Βεβαιωθείτε ότι το PC σας δέχεται εισερχόμενες τοπικές συνδέσεις και ότι το antivirus σας δεν
      τις μπλοκάρει (δείτε το παραπάνω πλαίσιο).

    Δείτε το παράρτημα B για περισσότερα.

7. Στο Windows Terminal, πατήστε **Alt+Shift+-** για να χωρίσετε το παράθυρο οριζόντια και να
   ανοίξετε ένα δεύτερο πλαίσιο PowerShell.
8. Κάντε κλικ μέσα του και ανοίξτε ένα ακόμη κέλυφος στο κοντέινερ που τρέχει:

    ```
    docker exec -it makerspet bash
    ```

9. Τρέξτε την εφαρμογή τηλεχειρισμού:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![Ένα δεύτερο κέλυφος στο κοντέινερ τρέχει το teleop_keyboard.](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "Για προχωρημένους: ιστορικό εντολών"
    Σε ένα κέλυφος του κοντέινερ, πατήστε τα βελάκια **πάνω** και **κάτω** για να περάσετε από
    συνηθισμένες εντολές του ρομπότ. Φορτώθηκαν στο ιστορικό του bash όταν φτιάχτηκε το Docker image.

10. Με επιλεγμένο το πλαίσιο του τηλεχειρισμού, οδηγήστε τους τροχούς:
    - Πατήστε **w** επανειλημμένα για να επιταχύνετε προς τα εμπρός μέχρι το μέγιστο. Δείτε τις
      στροφές (RPM) των τροχών να ανεβαίνουν στο Serial Monitor.
    - Πατήστε **x** μερικές φορές για να επιβραδύνετε και να κάνετε όπισθεν.
    - Πατήστε **space** για να σταματήσετε και μετά **d** για να περιστραφεί δεξιά.
    - Πατήστε **space** για να σταματήσετε και μετά **a** για να περιστραφεί αριστερά.
    - Πατήστε **space** για να σταματήσετε.

    ![Οι τροχοί στη μέγιστη ταχύτητα.](yt:tKfVU1n5TjA@7:12)

Αν και οι δύο τροχοί γυρίζουν προς τη σωστή κατεύθυνση, οι κινητήρες λειτουργούν. Αν ένας τροχός
δεν γυρίζει, γυρίζει ανάποδα ή δουλεύει μόνο στη μέγιστη ταχύτητα, δείτε το παράρτημα B.

## Ελέγξτε το LiDAR

1. Κλείστε την τροφοδοσία και αποσυνδέστε το καλώδιο USB.
2. Στερεώστε ξανά το LiDAR στους αποστάτες του LiDAR με **βίδες άλεν M3 με στρογγυλή κεφαλή**.

   ![Στερεώστε ξανά το LiDAR.](yt:tKfVU1n5TjA@7:48)

3. Κάντε κλικ μέσα σε ένα πλαίσιο PowerShell και πατήστε **Alt+Shift+-** για να το χωρίσετε. Αν ένα πλαίσιο ανοίξει
   σε λάθος σημείο, πληκτρολογήστε `exit` μέσα του και δοκιμάστε ξανά.
4. Ανοίξτε ένα ακόμη κέλυφος στο κοντέινερ και ξεκινήστε την οπτικοποίηση του LiDAR:

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Ένα τρίτο κέλυφος ανοίγει το RViz.](yt:tKfVU1n5TjA@8:14)

   Ανοίγει ένα άδειο παράθυρο RViz.

5. Ανάψτε το ρομπότ. Οι λευκές κουκκίδες στο RViz είναι ό,τι βλέπει το LiDAR· το κόκκινο βέλος δείχνει
   προς τα πού κοιτάζει το ρομπότ.

   ![Ζωντανή σάρωση του LiDAR στο RViz.](yt:tKfVU1n5TjA@8:41)

!!! warning "Δεν ανοίγει το RViz;"
    Το `could not connect to display host.docker.internal:0.0` σημαίνει ότι ο διακομιστής X δεν
    τρέχει. Ξεκινήστε τον (display number 0) και τρέξτε ξανά την εντολή.

!!! note
    Περιστασιακές γραμμές `message(s) lost` και `RESULT_CRC_ERROR` είναι φυσιολογικές μέσω WiFi. Για
    να είναι σπάνιες, δώστε στο ρομπότ ισχυρό σήμα WiFi και κρατήστε το δίκτυο ήσυχο όσο τρέχει το
    ρομπότ: για παράδειγμα, μη βλέπετε βίντεο σε άλλο PC ή κινητό στο ίδιο WiFi.

## Τερματισμός

1. Σβήστε το ρομπότ.
2. Πατήστε **Ctrl+C** σε κάθε κέλυφος.
3. Πληκτρολογήστε `exit` σε κάθε κέλυφος. Η έξοδος από το κέλυφος του `docker run` σταματά το
   κοντέινερ, και το `--rm` το διαγράφει, ώστε το όνομα να είναι ελεύθερο την επόμενη φορά.

Στη συνέχεια, θα χαρτογραφήσετε τον χώρο σας και θα κάνετε το ρομπότ να κινείται αυτόνομα γύρω από
τα εμπόδια.

## Επαναφέρετε τις ρυθμίσεις WiFi του ρομπότ

Για να αλλάξετε το δίκτυο WiFi ή τη διεύθυνση IP του PC σας:

1. Τροφοδοτήστε το ESP32 (από USB ή μπαταρίες).
2. Πατήστε **EN** και μέσα σε 1 δευτερόλεπτο πατήστε και κρατήστε το **BOOT**. Το LED αναβοσβήνει πολύ γρήγορα.
3. Κρατήστε το πατημένο μέχρι το LED να ανάψει σταθερά.
4. Αφήστε το **BOOT**. Το ESP32 επανεκκινεί σε λειτουργία AP· ρυθμίστε ξανά το WiFi όπως παραπάνω.

<div class="pair" markdown="1">
![Πατήστε EN και μετά κρατήστε το BOOT.](yt:tKfVU1n5TjA@9:16)
![Αφήστε το BOOT: λειτουργία ρύθμισης WiFi.](yt:tKfVU1n5TjA@9:24)
</div>

Πλήρης τεκμηρίωση και αντιμετώπιση προβλημάτων:
[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/) και παράρτημα B.
