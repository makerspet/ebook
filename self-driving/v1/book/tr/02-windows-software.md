# 2. Windows PC'ye yazılımı kurun

Video (İngilizce): [Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

Bu bölüm iki kısımdan oluşur. Önce Arduino IDE'yi ESP32 araç zinciri ve robot firmware'iyle
birlikte kurun ve firmware'in derlendiğini kontrol edin. Sonra robotu kontrol eden PC tarafını
kurun: ROS2 Linux'ta çalışır, bu yüzden WSL2'yi, Docker Desktop'ı, bir X sunucusunu (Linux grafik
arayüzlü programları görmek için) ve PowerShell'i ekler, ardından robot yazılımı imajını
indirirsiniz.

En az 8 GB RAM'li ve internet bağlantılı bir Windows 10 (veya daha yeni) PC gerekir; robot
gerekmez. Büyük indirmeler ve birkaç yeniden başlatma bekleyin.

!!! note
    Ubuntu Linux kullanıyorsanız bunun yerine Bölüm 8'e geçin. Yalnızca simülasyon için (Bölüm 6)
    Arduino kısmını atlayın: WSL2'yi, Docker Desktop'ı, X sunucusunu ve PowerShell'i kurun ve Docker
    imajını indirin.

!!! tip "Hangi Arduino IDE?"
    Hem Arduino IDE 2.x hem de 1.8.19 çalışır. Ben **1.8.19**'u öneririm: denenmiş ve sağlamdır,
    ayrıca dondurulmuştur, yani ayağınızın altında değişmez; 2.x ise bana biraz baş ağrısı yaşattı.
    Bu bölüm önce 2.x'i, ardından [1.8.19](#if-you-prefer-arduino-ide-1-8-19)'u anlatır.

## Arduino IDE 2'yi kurun

1. arduino.cc'de **Software**'i açın ve **Arduino IDE 2.x** altında ilk **Windows** seçeneğini
   (Win 10 and newer, 64 bits) indirin. Videoda Arduino IDE 2.3.4 kullanıldı.
   ![Arduino IDE 2 indirme seçenekleri.](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. Kurulum programını çalıştırın, varsayılanları kabul edin ve IDE'yi başlatın. Windows Güvenlik
   Duvarı sorarsa **Allow**'a (izin ver) tıklayın.

## Espressif ESP32 araç zincirini ekleyin

Robotun beyni bir ESP32'dir; bu yüzden IDE'nin Espressif'in ESP32 derleyicisine ve SDK'sına
ihtiyacı var.

1. **File → Preferences**'a gidin. **Additional boards manager URLs** alanına bu URL'yi yapıştırın
   ve **OK**'e tıklayın:

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences: Espressif URL'sini yapıştırın ve OK'e tıklayın.](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. **Tools → Board → Boards Manager**'a (kart yöneticisi) gidin.
3. `Espressif` diye arayın. **esp32 by Espressif Systems** için en yenisini değil, **2.0.17**
   sürümünü seçin ve **INSTALL**'a tıklayın. Ardından IDE'yi kapatın.
   ![2.0.17 sürümünü seçin.](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "Video çekildiğinden beri"
    ESP32 kart paketi **2.0.17**'de kalın:

    - **2.0.15** olmaz: HardwareSerial'ı bozuktur; firmware derlenir ama LiDAR veri göndermez.
      2.0.16 veya daha yenisi çalışır; 2.0.17 önerilir.
    - **3.x** olmaz: firmware'in kullandığı `ledcAttachPin`/`ledcSetup` fonksiyonlarını kaldırdı.

## Robot firmware projesini indirin {: #download-the-robot-firmware-project }

1. [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) adresine gidin ve
   **Releases**'e tıklayın.
   ![kaiaai/firmware deposu; Releases sağda.](yt:IOQBNl0O_tI@1:34)
2. En son sürümde **Assets**'i açın ve **Source code (zip)**'i indirin.
   ![Source code (zip)'i indirin.](yt:IOQBNl0O_tI@1:38)
3. ZIP'i açın (bu yazı yazılırken `firmware-0.8.6.zip`) ve içindeki `firmware-*` klasörüne girin.
   Bu klasörde `.arduinoIDE`, `kaiaai-esp32`, `libraries`, `tools` ve birkaç dosya bulunur.
   ![firmware-* klasörünün içi.](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. O klasördeki **her şeyi** Arduino sketch klasörünüze, genellikle `Documents\Arduino`'ya,
   kopyalayın. Bu, firmware projesini ve ihtiyaç duyduğu kütüphanelerin test edilmiş sürümlerini
   kurar.
   ![Her şeyi sketch klasörünüze kopyalayın.](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    Sketch klasörünüz **File → Preferences**'ta **Sketchbook location** olarak gösterilir. OneDrive
    kullanıyorsanız, videodaki gibi OneDrive altında olabilir.

## Arduino IDE eklentisini kurun

`arduino-spiffs-upload` eklentisi, robotun yapılandırma dosyalarını daha sonra ESP32'ye yükler.

1. ZIP'te `.arduinoIDE`, ardından `plugins` klasörüne girin.
2. İçindeki her şeyi Arduino IDE eklenti klasörünüze kopyalayın; klasör yoksa oluşturun:

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    `YourUserName` yerine Windows kullanıcı adınızı yazın.

    ![arduino-spiffs-upload-1.1.5.vsix dosyasını .arduinoIDE\plugins klasörünüze kopyalayın.](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## Firmware'i derleyin

1. Arduino IDE'yi başlatın. Kütüphane veya kart güncellemeleri önerirse **LATER**'a (sonra)
   tıklayın. Yeni sürümler derlemeyi bozabilir.
   ![Güncelleme önerilerinde LATER'a tıklayın.](yt:IOQBNl0O_tI@2:20)
2. **File → Open**'a gidin ve sketch klasörünüzden `kaiaai-esp32` sketch'ini açın.
3. Kart seçiciye tıklayın, **Select other board and port**'u seçin, `doit` diye arayın,
   **DOIT ESP32 DEVKIT V1**'i seçin ve **OK**'e tıklayın. Derlemek için port gerekmez.
   ![DOIT ESP32 DEVKIT V1'i seçin.](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. **Verify**'a (onay işareti) tıklayın. Derleme birkaç dakika sürebilir; hatasız ve bir bellek
   özetiyle bitmelidir.
   ![Firmware derlendi.](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "Video çekildiğinden beri"
    Arduino IDE 2.x'in Library Manager'ı, birlikte gelen `MotorController` ve `PID` kütüphanelerini
    sessizce başka yazarların aynı adlı kütüphaneleriyle değiştirebilir ve
    `use of deleted function MotorController()` veya `ledcAttachPin was not declared` gibi hatalara
    yol açabilir. Bunu önlemek için `Documents\Arduino\libraries` içindeki kaiaai kütüphanelerinin
    adını değiştirin (örneğin `MotorController_kaia`).

!!! tip "Derleme hatası: `#error This code runs on ESP32`"
    Hiçbir ESP32 kartı seçili değil. 3. adımdaki gibi seçin. Listede ESP32 kartı yoksa önce
    Espressif araç zincirini ekleyin.

## Arduino IDE 1.8.19'u tercih ediyorsanız {: #if-you-prefer-arduino-ide-1-8-19 }

Bunu IDE 2 yerine kullanın; aksi halde [Windows WSL2'yi kurun](#install-windows-wsl2) kısmına geçin.

1. arduino.cc **Software** sayfasında, **Legacy IDE (1.8.X)** altında Windows için
   (Win 7 and newer) **Arduino IDE 1.8.19**'u indirin. Kurun ve başlatın.
   ![Legacy IDE bölümünde Arduino IDE 1.8.19.](yt:IOQBNl0O_tI@2:56)
2. **File → Preferences**'ta aynı Espressif URL'sini **Additional Boards Manager URLs** alanına
   yapıştırın. **Tools → Board → Boards Manager**'da `esp32` diye arayın, **esp32 by Espressif
   Systems**'in **2.0.17** sürümünü seçin ve **Install**'a tıklayın.

<div class="pair" markdown="1">
![IDE 1.8.19'da File → Preferences.](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager: esp32 2.0.17.](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. Firmware projesini [Robot firmware projesini indirin](#download-the-robot-firmware-project)
   kısmındaki gibi `Documents\Arduino`'ya kopyalayın. IDE 1.8.19'da kopyalanan `tools` klasörü
   **Tools → ESP32 Sketch Data Upload** menüsünü ekler; eklenti adımını atlayın.
4. **File → Open**'a gidin ve `Documents\Arduino\kaiaai-esp32`'yi açın.
5. **Tools → Board → ESP32 Arduino**'ya gidin ve **ESP32 Dev Module**'ü seçin.
   ![ESP32 Dev Module'ü seçin.](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. **Verify**'a tıklayın. Birkaç dakika sürebilir ve hatasız bitmelidir.
   ![Arduino IDE 1.8.19'da derleme.](yt:IOQBNl0O_tI@4:16)

## Windows WSL2'yi kurun {: #install-windows-wsl2 }

Robotu kontrol eden yazılım olan ROS2, Linux'ta çalışır. WSL2 (Windows Subsystem for Linux),
Windows PC'nizde Linux çalıştırır.

1. **Start**'a tıklayın, `cmd` yazın ve **Command Prompt** üzerinde **Run as administrator**'ı
   (yönetici olarak çalıştır) seçin.
   ![Command Prompt'u yönetici olarak çalıştırın.](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. Bu komutu çalıştırın ve başarılı olduğunu bildirene kadar bekleyin:

    ```
    wsl --install --no-distribution
    ```

    ![WSL2 kuruldu; bitirmek için yeniden başlatın.](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. PC'nizi yeniden başlatın.

!!! update "Video çekildiğinden beri"
    WSL2 kurulamazsa learn.microsoft.com'daki Microsoft WSL kurulum ve sorun giderme talimatlarını
    izleyin. Son çare olarak Ubuntu'yu sanal makinede çalıştırın (Ek A); ancak benim deneyimime
    göre bu, ROS2'yi ağırlaştırır.

## Docker Desktop'ı kurun

Docker, büyük bir robotik yazılım koleksiyonunu tek seferde kurar ve çalıştırır.

1. docs.docker.com/desktop/install/windows-install/ adresine gidin ve
   **Docker Desktop for Windows - x86_64**'ü (tipik bir Intel veya AMD PC için) indirin.
   ![x86_64 kurulum programını indirin.](yt:IOQBNl0O_tI@4:54)
2. `Docker Desktop Installer.exe`'yi çalıştırın, **Add shortcut to desktop** işaretli kalsın ve
   **OK**'e tıklayın.
3. **Installation succeeded** ekranında **Close and restart**'a tıklayın.
   ![Close and restart'a tıklayın.](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    Docker Desktop kişisel kullanım için ücretsizdir; büyük şirketlerde ticari kullanım ücretli
    abonelik gerektirir.

## X sunucusunu kurun

X sunucusu, Linux robot yazılımının harita görünümü gibi grafik arayüzlerini Windows masaüstünüzde
gösterir. Videoda VcXsrv kullanılıyor.

1. [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/) adresine gidin ve
   **Download**'a tıklayın.
   ![VcXsrv'yi SourceForge'dan indirin.](yt:IOQBNl0O_tI@5:34)
2. `vcxsrv` kurulum programını varsayılan bileşenler ve klasörle çalıştırın.

## Docker Desktop'ı ve X sunucusunu başlatın

1. **Docker Desktop**'ı masaüstü simgesinden başlatın. Hesap gerekmez: giriş ekranında ve ankette
   **Skip**'e (atla) tıklayın. Docker Engine başladıktan sonra pencereyi kapatın; motor çalışmaya
   devam eder.

![Docker Engine başlatılıyor.](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. Masaüstünüzden **XLaunch**'ı başlatın. **Display settings** ekranında **Display number**'ı `0`
   (sıfır) yapın, **Multiple windows** seçili kalsın ve **Next**'e tıklayın. Kalan varsayılanları
   kabul edin ve **Finish**'e tıklayın.
   ![Display number'ı 0 yapın.](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    X sunucusunu her PC yeniden başlatmasından sonra, herhangi bir robot grafik arayüzünü açmadan
    önce başlatın. RViz veya başka bir ROS2 grafik arayüzü `could not connect to display`
    bildiriyorsa X sunucusu çalışmıyordur.

## PowerShell'i kurun

Robotun Docker komutlarını PowerShell'de yazacaksınız.

1. [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell) adresine gidin ve
   **Releases**'e tıklayın.
   ![PowerShell sürümlerini açın.](yt:IOQBNl0O_tI@6:22)
2. En son sürümün **Assets** kısmından `PowerShell-<version>-win-x64.exe`'yi indirin (videoda
   `PowerShell-7.5.0-win-x64.exe`).
   ![win-x64.exe dosyasını indirin.](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. Kurulum programını çalıştırın.
4. **Start**'a tıklayın, `powershell` yazın ve **PowerShell 7 (x64)**'ü başlatın. Görev çubuğuna
   sabitleyin.
   ![Eski Windows PowerShell değil, PowerShell 7 (x64).](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## Robot yazılımı imajını indirin

1. Docker Desktop'ın çalıştığından emin olun.
2. PowerShell'de şunu yazın:

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![PowerShell'de docker pull.](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. İmaj büyüktür. İndirme bitince PowerShell
   `Status: Downloaded newer image for kaiaai/kaiaai:iron` gösterir.
   ![İmaj indirildi.](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "`docker pull`, `error during connect` ile başarısız oluyor"
    Şuna benzer bir hata:

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    Docker motorunun çalışmadığı anlamına gelir. Docker Desktop'ı başlatın, motoru bekleyin ve
    tekrar deneyin.

!!! update "Video çekildiğinden beri"
    Bir ROS2 Jazzy imajı, `kaiaai/kaiaai:jazzy`, de mevcut. Bu kitap Iron imajını,
    `kaiaai/kaiaai:iron`'ı kullanır.

Yazılım kuruldu. Sırada firmware'i yüklemek ve robotu ilk kez çalıştırmak var.
