# 8. Εναλλακτικά: PC με Ubuntu

Βίντεο (στα αγγλικά): [Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

Αυτό το κεφάλαιο επαναλαμβάνει τα κεφάλαια 2 και 3 σε PC με **Ubuntu 22.04**. Οι διαφορές: δίνετε
στον χρήστη σας πρόσβαση στις σειριακές θύρες, εγκαθιστάτε δύο στοιχεία Python που χρειάζεται το
πρόγραμμα ανεβάσματος του ESP32, χρησιμοποιείτε το Docker Engine αντί για το Docker Desktop και
μοιράζεστε την οθόνη X11 σας με το κοντέινερ αντί να τρέχετε διακομιστή X. Τα βήματα που είναι ίδια
με τα Windows παρουσιάζονται σύντομα και παραπέμπουν στο κεφάλαιο 3.

Υπολογίστε περίπου μία ώρα, συν τον χρόνο λήψης του Docker image. Χρειάζεστε το συναρμολογημένο
ρομπότ, ένα καλώδιο USB για το ESP32 και ένα δίκτυο WiFi στα 2.4 GHz.

![Εγκατάσταση λογισμικού και θέση σε λειτουργία στο Ubuntu 22.04.](yt:fHPyjVdTNg4@0:21)

## Εγκαταστήστε το Arduino IDE 1.8.19

1. Στο arduino.cc, κάντε κλικ στο **Software**, κατεβείτε στο **Legacy IDE (1.8.X)** και κατεβάστε
   το **Arduino IDE 1.8.19** για **Linux 64 bits**. (Το **Just download** παραλείπει τη δωρεά.)

   ![Κατεβάστε το Legacy IDE 1.8.19 για Linux 64 bit.](yt:fHPyjVdTNg4@0:38)

2. Ανοίξτε ένα τερματικό: κάντε κλικ στο πλέγμα **Apps**, πληκτρολογήστε `terminal`, κάντε δεξί
   κλικ στο εικονίδιο Terminal και επιλέξτε **Add to Favorites**.
3. Αποσυμπιέστε το αρχείο (πατήστε **Tab** για συμπλήρωση των ονομάτων αρχείων):

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![Αποσυμπίεση του αρχείου του Arduino.](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. Τρέξτε το script εγκατάστασης. Ζητά τον κωδικό σας, επειδή κάνει εγκατάσταση για όλο το σύστημα:

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![Το script εγκατάστασης τελειώνει με «done!».](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. Στο **Apps**, προσθέστε το **Arduino IDE** στα Favorites και εκκινήστε το.

## Προσθέστε την εργαλειοθήκη του ESP32

Όπως στο κεφάλαιο 3.

1. Στο **File → Preferences**, επικολλήστε αυτό στο **Additional Boards Manager URLs**:

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![Προσθήκη του URL πλακετών της Espressif.](yt:fHPyjVdTNg4@1:58)

2. Στο **Tools → Board → Boards Manager**, ορίστε το **Type** σε **Contributed**, βρείτε το **esp32 by
   Espressif Systems**, επιλέξτε **2.0.17** και κάντε κλικ στο **Install**.

   ![Εγκαταστήστε την έκδοση 2.0.17 του esp32.](yt:fHPyjVdTNg4@2:12)

3. Επιλέξτε **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Επιλέξτε ESP32 Dev Module.](yt:fHPyjVdTNg4@2:25)

!!! update "Μετά την εγγραφή του βίντεο"
    Μείνετε στο πακέτο πλακέτας ESP32 **2.0.17**. Στην 2.0.15 το HardwareSerial δεν λειτουργεί: το
    firmware μεταγλωττίζεται, αλλά το LiDAR δεν στέλνει δεδομένα. Η 3.x αφαίρεσε τα
    `ledcAttachPin`/`ledcSetup`, που χρειάζεται το firmware.

## Δώστε στον εαυτό σας πρόσβαση στις σειριακές θύρες και εγκαταστήστε το pyserial

Στο Ubuntu, μόνο τα μέλη της ομάδας `dialout` μπορούν να ανοίξουν σειριακές θύρες, και το πρόγραμμα
ανεβάσματος του ESP32 (`esptool.py`) χρειάζεται δύο διορθώσεις στην Python.

1. Προσθέστε τον χρήστη σας στην ομάδα `dialout` (στο βίντεο, το `YOUR_USERNAME` είναι `ilia`):

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. **Επανεκκινήστε το PC σας** για να ισχύσει η συμμετοχή στην ομάδα.

3. Εγκαταστήστε το pip και τη σειριακή βιβλιοθήκη της Python:

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![Το pyserial εγκαταστάθηκε.](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   Αγνοήστε την προειδοποίηση ότι τα `pyserial-miniterm` και `pyserial-ports` δεν βρίσκονται στο
   PATH σας· το Arduino IDE δεν τα χρησιμοποιεί.

!!! tip "Το ανέβασμα αποτυγχάνει με «No module named 'serial'»"
    Χωρίς το pyserial, το ανέβασμα τελειώνει με `ModuleNotFoundError: No module named 'serial'` και
    `Error compiling for board ESP32 Dev Module.` Τρέξτε τις δύο παραπάνω εντολές και ανεβάστε ξανά.

## Κατεβάστε το firmware και αντιγράψτε το στο sketchbook

1. Στο [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware), κάντε κλικ στο **Releases**,
   ανοίξτε τα **Assets** κάτω από την τελευταία έκδοση και κατεβάστε το **Source code (tar.gz)**.

   ![Κατεβάστε την τελευταία έκδοση του firmware.](yt:fHPyjVdTNg4@3:21)

2. Αποσυμπιέστε το και αντιγράψτε τα περιεχόμενά του στο sketchbook σας, `~/Arduino`. Το βίντεο
   χρησιμοποιεί την έκδοση 0.8.4· χρησιμοποιήστε τον αριθμό έκδοσης του δικού σας αρχείου:

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   Το `ls` πρέπει να δείξει τα `kaiaai-esp32` (το sketch), `libraries`, `LICENSE`, `README.md` και
   `tools`. Το `tools` περιέχει το plugin **ESP32FS** για το **ESP32 Sketch Data Upload**, οπότε, σε
   αντίθεση με τα Windows, δεν εγκαθιστάτε ξεχωριστό plugin SPIFFS.

3. Τα εργαλεία ανεβάσματος του ESP32 καλούν την `python`, αλλά το Ubuntu 22.04 έχει μόνο την
   `python3`. Συνδέστε τες:

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![Το firmware αντιγράφηκε και ο σύνδεσμος της python δημιουργήθηκε.](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    Το `ln: failed to create symbolic link '/usr/bin/python': File exists` σημαίνει ότι ο σύνδεσμος
    υπάρχει ήδη (για παράδειγμα, από το `python-is-python3`)· παραλείψτε αυτό το βήμα.

## Ανεβάστε το firmware

1. Επανεκκινήστε το Arduino IDE για να φορτώσει τις νέες βιβλιοθήκες και το ESP32FS.
2. Ανοίξτε το `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino` (**File → Open**).
3. **Πριν** συνδέσετε το ρομπότ, σημειώστε τις θύρες στο **Tools → Port**. Στο PC μου υπάρχει μόνο
   η `/dev/ttyS0`, μια ενσωματωμένη σειριακή θύρα.

   ![Πριν από τη σύνδεση, εμφανίζεται μόνο η /dev/ttyS0.](yt:fHPyjVdTNg4@4:23)

4. Συνδέστε το ESP32 με τον διακόπτη τροφοδοσίας του ρομπότ στο **OFF**.
5. Στο **Tools → Port**, επιλέξτε τη νέα θύρα, συνήθως `/dev/ttyUSB0`.

   ![Επιλέξτε /dev/ttyUSB0.](yt:fHPyjVdTNg4@4:39)

    !!! tip
        Ή τρέξτε `ls /dev/ttyUSB*` πριν και μετά τη σύνδεση· η νέα εγγραφή είναι το ρομπότ σας.

6. Κάντε κλικ στο **Upload**. Όταν η έξοδος δείξει `Connecting....`, κρατήστε πατημένο το **BOOT**
   για 3–5 δευτερόλεπτα.

   ![Κρατήστε πατημένο το BOOT για 3–5 δευτερόλεπτα ενώ το IDE συνδέεται.](yt:fHPyjVdTNg4@4:50)

## Ανεβάστε τα δεδομένα ρυθμίσεων

Ο φάκελος `data` του sketch περιέχει αρχεία YAML που περιγράφουν τις ακίδες ESP32 της πλακέτας και
τα χαρακτηριστικά του ρομπότ (διάμετρος βάσης και τροχών, απόσταση τροχών, τύπος κινητήρα, παλμοί
του encoder και άλλα).

1. Πατήστε **Ctrl+K** (**Sketch → Show Sketch Folder**) και ανοίξτε τον φάκελο `data`.
2. Κρατήστε το αρχείο YAML για την πλακέτα και το ρομπότ σας και διαγράψτε τα άλλα αρχεία
   `config*.yaml`. Για το BLD-120MM-PACK (σώμα Mini, πλακέτα BDC-30P), κρατήστε το
   `config_mini_bdc_30p.yaml`.

   ![Κρατήστε το config_mini_bdc_30p.yaml.](yt:fHPyjVdTNg4@5:12)

3. Μετονομάστε το σε `config.yaml`.

   ![Μετονομάστε το σε config.yaml.](yt:fHPyjVdTNg4@5:22)

4. Αποσυνδέστε το ESP32 και συνδέστε το ξανά.
5. Επιλέξτε **Tools → ESP32 Sketch Data Upload** και κρατήστε πατημένο το **BOOT** για 3–5
   δευτερόλεπτα όσο συνδέεται.

   ![Tools → ESP32 Sketch Data Upload.](yt:fHPyjVdTNg4@5:41)

6. Όταν τελειώσει, αποσυνδέστε και συνδέστε ξανά το ESP32.

!!! update "Το ανέβασμα SPIFFS αποτυγχάνει στο Ubuntu"
    Το plugin SPIFFS του Ubuntu μερικές φορές δημιουργεί το image (`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`)
    και μετά εμφανίζει `SPIFFS Upload failed!` χωρίς να επιχειρήσει το ανέβασμα. Σε αυτή την
    περίπτωση, ανεβάστε τα δεδομένα μία φορά από PC με Windows (κεφάλαιο 3) και μετά συνεχίστε με
    το Ubuntu.

## Ρυθμίστε το WiFi του ρομπότ

1. Ανοίξτε το **Tools → Serial Monitor** (σειριακή οθόνη) στα **115200** baud. Πρέπει να δείτε την
   έκδοση του firmware, `SPIFFS mounted successfully`, `/config.yaml found; loaded OK` και
   `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`.
2. Αντιγράψτε τη διεύθυνση IP του PC σας (προσέξτε το κεφαλαίο `I`):

    ```bash
    hostname -I
    ```

   ![Η ρύθμιση WiFi είναι έτοιμη (πάνω)· η διεύθυνση IP του PC (κάτω).](yt:fHPyjVdTNg4@6:21)

    !!! note
        Αν εμφανίσει πολλές διευθύνσεις (μία μπορεί να είναι του Docker), χρησιμοποιήστε αυτή του
        οικιακού σας δικτύου, π.χ. `192.168.1.x`.

3. Συνδέστε το PC σας στο δίκτυο WiFi **KAIA.AI**.
4. Ανοίξτε στον browser το `http://192.168.4.1`, εισαγάγετε το **SSID 2.4GHz** και το **WiFi
   Password** του δικτύου σας στα 2.4 GHz, επικολλήστε την IP του PC σας στο **Local PC IPv4** και
   κάντε κλικ στο **Connect**.

   ![Η σελίδα Kaia.ai Robot Configurator.](yt:fHPyjVdTNg4@6:51)

5. Συνδέστε ξανά το PC σας στο τοπικό σας WiFi.
6. Στο Serial Monitor, το ρομπότ εμφανίζει `Connecting to WiFi ...`· αν κολλήσει εκεί, πατήστε το
   **EN** (επαναφορά). Μόλις συνδεθεί, φορτώνει το `/network.yaml`, εμφανίζει το μοντέλο της
   πλακέτας και του LiDAR και επαναλαμβάνει `Connecting to Micro-ROS agent 192.168.1.139 ...` με την
   IP του PC σας. Αυτό είναι αναμενόμενο: το ROS2 δεν τρέχει ακόμη.

   ![Το ρομπότ συνδέεται στο δίκτυο WiFi σας.](yt:fHPyjVdTNg4@7:28)

## Εγκαταστήστε το Docker Engine

1. Ανοίξτε τη σελίδα [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/) του Docker.
2. Στην ενότητα **Install using the apt repository**, αντιγράψτε το βήμα 1 (*Set up Docker's apt
   repository*) και τρέξτε το στο τερματικό σας. Αντιγράψτε το από τη σελίδα του Docker, γιατί την
   ενημερώνουν.

   ![Αντιγράψτε το βήμα 1 από τη σελίδα του Docker.](yt:fHPyjVdTNg4@7:51)

3. Τρέξτε το βήμα 2 (*Install the Docker packages*). Την εποχή του βίντεο ήταν:

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![Εγκατάσταση των πακέτων του Docker.](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. Δοκιμάστε το· πρέπει να δείτε **Hello from Docker!**:

    ```bash
    sudo docker run hello-world
    ```

   ![Το Docker εγκαταστάθηκε.](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    Κάθε εντολή `docker` εδώ ξεκινά με `sudo`. Για να το αποφύγετε, δείτε τα
    [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/) του Docker.

## Κατεβάστε το image του λογισμικού του ρομπότ

1. Κρατήστε ανοιχτό το [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) στην ενότητα
   **Launch ROS2/Kaia.ai (Docker only)**· οι γραμμές του `# Ubuntu` είναι οι παρακάτω εντολές.
2. Κατεβάστε το image (αρκετά gigabyte):

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![Λήψη του kaiaai/kaiaai:iron.](yt:fHPyjVdTNg4@8:54)

## Εγκαταστήστε το Terminator

Το **Terminator** χωρίζει ένα παράθυρο στα τρία ή τέσσερα κελύφη που θα χρειαστείτε.

1. Εγκαταστήστε το:

    ```bash
    sudo apt install terminator
    ```

   ![Εγκατάσταση του Terminator.](yt:fHPyjVdTNg4@9:13)

2. Προσθέστε το **Terminator** στα Favorites και εκκινήστε το.
3. Πατήστε **Ctrl+Shift+O** (ή δεξί κλικ, **Split Horizontally**) για να το χωρίσετε σε δύο
   πλαίσια.

   ![Το Ctrl+Shift+O χωρίζει το παράθυρο.](yt:fHPyjVdTNg4@9:37)

## Εκκινήστε το λογισμικό του ρομπότ

1. Στο **πάνω** πλαίσιο, ξεκινήστε το κοντέινερ (η έκδοση Ubuntu του `docker run` του κεφαλαίου 3):

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   Σε σύγκριση με τα Windows:

   - Το `-v ~/maps:/root/maps` αποθηκεύει τους χάρτες στο `~/maps` αντί για το `c:\maps`.
   - Το `-p 8888:8888/udp` είναι η θύρα του micro-ROS agent του ρομπότ· το `-p 4430:4430/tcp` είναι
     η ίδια επιπλέον θύρα όπως στα Windows.
   - Τα `-e DISPLAY`, `-e QT_X11_NO_MITSHM=1` και οι τόμοι `/tmp/.X11-unix` και `${XAUTHORITY}`
     επιτρέπουν στο RViz να σχεδιάζει στην επιφάνεια εργασίας σας, οπότε δεν χρειάζεται διακομιστής X.

2. Στο **κάτω** πλαίσιο, ανοίξτε ένα δεύτερο κέλυφος στο κοντέινερ:

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![Και τα δύο πλαίσια στη γραμμή εντολών του κοντέινερ, root@...:/ros_ws#.](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## Θέστε το ρομπότ σε λειτουργία

Από εδώ και πέρα, όλα λειτουργούν όπως στο κεφάλαιο 3.

1. Στο πάνω πλαίσιο, ξεκινήστε τη θέση σε λειτουργία:

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Ο micro-ROS agent ξεκινά στη θύρα 8888.](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. Αποσυνδέστε το καλώδιο USB, τοποθετήστε το LiDAR αν το είχατε αφαιρέσει και ανάψτε το ρομπότ
   (**ON**).

3. Το ρομπότ συνδέεται, το πάνω πλαίσιο εμφανίζει τηλεμετρία και το LiDAR περιστρέφεται.

   ![Το LiDAR περιστρέφεται μόλις συνδεθεί το ρομπότ.](yt:fHPyjVdTNg4@10:41)

    !!! note
        Οι περιστασιακές γραμμές `1 message(s) lost` και `RESULT_CRC_ERROR` είναι χαμένα πακέτα WiFi
        και δεν βλάπτουν. Αν κυλούν συνεχώς ή το RViz κολλάει, δείτε την ενότητα «Συχνά σφάλματα CRC
        ή message(s) lost» στο παράρτημα B.

4. Στο κάτω πλαίσιο, ξεκινήστε τον τηλεχειρισμό με το πληκτρολόγιο:

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   Το **w** κινεί προς τα εμπρός, το **x** κάνει όπισθεν, τα **a** και **d** στρίβουν αριστερά και
   δεξιά, το **space** σταματά.

   ![Ο τηλεχειρισμός στο κάτω πλαίσιο.](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## Οπτικοποιήστε το ρομπότ

1. Κάντε δεξί κλικ στο πάνω πλαίσιο, επιλέξτε **Split Horizontally** και ανοίξτε ένα ακόμη κέλυφος
   στο κοντέινερ:

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. Εκκινήστε την οπτικοποίηση:

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Τρία πλαίσια: θέση σε λειτουργία, παρακολούθηση και τηλεχειρισμός.](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. Το RViz δείχνει τη σάρωση του LiDAR και ένα κόκκινο βέλος κατεύθυνσης. Οδηγήστε από το πλαίσιο
   του τηλεχειρισμού και δείτε τη σάρωση να κινείται.

   ![Το RViz κατά την οδήγηση με d, a και space.](yt:fHPyjVdTNg4@11:44)

## Τερματισμός

1. Κλείστε το RViz.
2. Πατήστε **Ctrl+C** σε κάθε πλαίσιο.
3. Πληκτρολογήστε `exit` στο πάνω πλαίσιο. Το `--rm` αφαιρεί το κοντέινερ και τερματίζει τα άλλα
   κελύφη. Κλείστε το Terminator.

   ![Ctrl+C σε κάθε πλαίσιο και μετά exit στο πάνω πλαίσιο.](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

Την επόμενη φορά, απλώς ξεκινήστε το κοντέινερ, τρέξτε το `physical.launch.py` και ανάψτε το
ρομπότ. Στα επόμενα κεφάλαια, χρησιμοποιήστε το `sudo docker run` αυτού του κεφαλαίου όπου δείχνουν
αυτό των Windows.

!!! tip "Χαρτογράφηση στο Ubuntu"
    Οι χάρτες που αποθηκεύονται στο `/root/maps` του κοντέινερ καταλήγουν στο `~/maps` του PC σας. Για
    την προσομοίωση, παραλείψτε το `-p 4430:4430/tcp`:

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## Εναλλακτικές λύσεις

**ROS2 χωρίς Docker.** Στο Ubuntu 22.04, εγκαταστήστε το ROS2 Iron και τα πακέτα του Kaia.ai με δύο
scripts από το [github.com/kaiaai/install](https://github.com/kaiaai/install). Τρέξτε τα ως ο κανονικός
σας χρήστης· ζητούν τον κωδικό σας όταν χρειάζονται `sudo`:

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

Όπου αυτό το κεφάλαιο τρέχει `sudo docker exec -it makerspet bash`, ανοίξτε απλώς ένα κανονικό τερματικό.

**ROS2 Jazzy.** Το image του Jazzy, `kaiaai/kaiaai:jazzy`, ξεκινά στο Linux με το `start_jazzy.sh`:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

Χωρίς Docker, στο Ubuntu 24.04:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "Image του Jazzy: προσθέτετε --ipc=host όποτε χρησιμοποιείτε --net=host"
    Το image του Jazzy μεταφέρει τα μηνύματα του ROS2 μέσω κοινόχρηστης μνήμης, και το `start_jazzy.sh`
    χρησιμοποιεί `--net=host`. Στο δικό σας `docker run` με `--net=host`, προσθέστε `--ipc=host`.
    Χωρίς αυτό, οι κόμβοι ROS2 έξω από το κοντέινερ (στο PC σας ή σε άλλο κοντέινερ με `--net=host`)
    βλέπουν τα topics του αλλά δεν λαμβάνουν μηνύματα. Οι κόμβοι μέσα στο κοντέινερ, και το ρομπότ,
    λειτουργούν κανονικά και στις δύο περιπτώσεις.

**Raspberry Pi και άλλες πλακέτες ARM64.** Το Docker image υπάρχει μόνο για x86-64. Εγκαταστήστε το
Ubuntu 22.04 στο Pi και τρέξτε τα δύο scripts του Iron παραπάνω (ή ακολουθήστε τις επίσημες οδηγίες
.deb του ROS2 Iron για Ubuntu). Για το Jazzy, χρησιμοποιήστε το Ubuntu 24.04 και τα δύο scripts του
Jazzy.

**Ubuntu σε εικονική μηχανή στα Windows.** Αν το WSL2 δεν λειτουργεί, μπορείτε να ακολουθήσετε αυτό
το κεφάλαιο σε μια εικονική μηχανή (VM) με Ubuntu 22.04. Δεν το συνιστώ: κατά την εμπειρία μου, η VM
κάνει το ROS2 αργό. Μπορείτε επίσης να ανεβάσετε το firmware από τα Windows (κεφάλαιο 3) και να
τρέχετε μόνο το ROS2 στη VM.
