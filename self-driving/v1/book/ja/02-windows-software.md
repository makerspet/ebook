# 2. Windows PCにソフトウェアをセットアップする

動画（英語）：[Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

この章は2つに分かれます。前半では、ESP32のツールチェーンとロボットのファームウェアを含めてArduino IDEをインストールし、ファームウェアがコンパイルできることを確認します。後半では、ロボットを制御するPC側をインストールします。ROS 2はLinux上で動くので、WSL2、Docker Desktop、Xサーバー（LinuxのGUIプログラムを表示するため）、PowerShellを追加し、ロボットソフトウェアのイメージをダウンロードします。

必要なのは、8 GB以上のRAMを搭載しインターネットに接続できるWindows 10（以降）のPCです。ロボットはまだ必要ありません。大きなダウンロードと数回の再起動があります。

!!! note
    Ubuntu Linuxの場合は、代わりに第8章へ進んでください。シミュレーションだけ（第6章）なら、Arduinoの部分は飛ばします。WSL2、Docker Desktop、Xサーバー、PowerShellをインストールし、Dockerイメージをダウンロードしてください。

!!! tip "どのArduino IDEを使うか"
    Arduino IDE 2.xと1.8.19のどちらでも動きます。私のおすすめは**1.8.19**です。実績があり、開発が止まっているので勝手に変わることがありません。一方、2.xでは何度か悩まされました。この章では先に2.xを説明し、そのあと[1.8.19](#if-you-prefer-arduino-ide-1-8-19)を説明します。

## Arduino IDE 2をインストールする

1. arduino.ccで**Software**を開き、**Arduino IDE 2.x**の下にある最初の**Windows**の選択肢（Win 10 and newer, 64 bits）をダウンロードします。動画ではArduino IDE 2.3.4を使っています。
   ![Arduino IDE 2のダウンロードの選択肢。](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. インストーラーを実行し、既定の設定のまま進めて、IDEを起動します。Windowsファイアウォールの確認が出たら、**Allow**（許可）をクリックします。

## EspressifのESP32ツールチェーンを追加する

ロボットの頭脳はESP32なので、IDEにはEspressifのESP32用コンパイラーとSDKが必要です。

1. **File → Preferences**を開きます。**Additional boards manager URLs**に次のURLを貼り付け、**OK**をクリックします。

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences：EspressifのURLを貼り付けてOKをクリックする。](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. **Tools → Board → Boards Manager**を開きます。
3. `Espressif`を検索します。**esp32 by Espressif Systems**で、最新版ではなくバージョン**2.0.17**を選び、**INSTALL**をクリックします。終わったらIDEを閉じます。
   ![バージョン2.0.17を選ぶ。](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "動画の収録後に変わった点"
    ESP32ボードパッケージは**2.0.17**のままにしてください。

    - **2.0.15**は不可：HardwareSerialに不具合があり、ファームウェアはコンパイルできてもLiDARからデータが届きません。2.0.16以降なら動きます。推奨は2.0.17です。
    - **3.x**は不可：ファームウェアが使う`ledcAttachPin`/`ledcSetup`が削除されています。

## ロボットのファームウェアプロジェクトをダウンロードする {: #download-the-robot-firmware-project }

1. [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)を開き、**Releases**をクリックします。
   ![kaiaai/firmwareリポジトリ。Releasesは右側にある。](yt:IOQBNl0O_tI@1:34)
2. 最新のリリースで**Assets**を展開し、**Source code (zip)**をダウンロードします。
   ![Source code (zip)をダウンロードする。](yt:IOQBNl0O_tI@1:38)
3. ZIP（執筆時点では`firmware-0.8.6.zip`）を開き、中の`firmware-*`フォルダーに入ります。`.arduinoIDE`、`kaiaai-esp32`、`libraries`、`tools`といくつかのファイルが入っています。
   ![firmware-*フォルダーの中身。](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. そのフォルダーの中身を**すべて**Arduinoのスケッチフォルダー（通常は`Documents\Arduino`）にコピーします。これで、ファームウェアのプロジェクトと、それに必要なライブラリーのテスト済みバージョンがインストールされます。
   ![すべてをスケッチフォルダーにコピーする。](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    スケッチフォルダーの場所は、**File → Preferences**の**Sketchbook location**に表示されます。OneDriveを使っている場合は、動画のようにOneDriveの下にあることがあります。

## Arduino IDEのプラグインをインストールする

`arduino-spiffs-upload`プラグインは、あとでロボットの設定ファイルをESP32に書き込むのに使います。

1. ZIPの中の`.arduinoIDE`、続いて`plugins`に入ります。
2. その中身をすべて、Arduino IDEのpluginsフォルダーにコピーします。フォルダーがなければ作成します。

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    `YourUserName`は、ご自分のWindowsのユーザー名に置き換えてください。

    ![arduino-spiffs-upload-1.1.5.vsixを.arduinoIDE\pluginsフォルダーにコピーする。](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## ファームウェアをコンパイルする

1. Arduino IDEを起動します。ライブラリーやボードの更新を勧められたら、**LATER**をクリックします。新しいバージョンではコンパイルできなくなることがあります。
   ![更新の案内ではLATERをクリックする。](yt:IOQBNl0O_tI@2:20)
2. **File → Open**を開き、スケッチフォルダーから`kaiaai-esp32`スケッチを開きます。
3. ボードの選択欄をクリックし、**Select other board and port**を選び、`doit`を検索して**DOIT ESP32 DEVKIT V1**を選び、**OK**をクリックします。コンパイルだけならポートは不要です。
   ![DOIT ESP32 DEVKIT V1を選ぶ。](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. **Verify**（チェックマーク）をクリックします。コンパイルには数分かかることがあり、エラーなしでメモリーの使用状況が表示されれば完了です。
   ![ファームウェアのコンパイルが完了した。](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "動画の収録後に変わった点"
    Arduino IDE 2.xのLibrary Managerは、同梱の`MotorController`ライブラリーと`PID`ライブラリーを、ほかの作者による同名のライブラリーに黙って置き換えることがあります。すると`use of deleted function MotorController()`や`ledcAttachPin was not declared`のようなエラーが出ます。これを防ぐには、`Documents\Arduino\libraries`にあるkaiaaiのライブラリーの名前を変更します（たとえば`MotorController_kaia`に）。

!!! tip "コンパイルエラー：`#error This code runs on ESP32`"
    ESP32ボードが選ばれていません。手順3のとおりに選んでください。ESP32ボードが一覧にない場合は、先にEspressifのツールチェーンを追加します。

## Arduino IDE 1.8.19を使いたい場合 {: #if-you-prefer-arduino-ide-1-8-19 }

IDE 2の代わりにこちらを使います。使わない場合は[Windows WSL2をインストールする](#install-windows-wsl2)へ進んでください。

1. arduino.ccの**Software**で、**Legacy IDE (1.8.X)**の下からWindows用（Win 7 and newer）の**Arduino IDE 1.8.19**をダウンロードします。インストールして起動します。
   ![Legacy IDEセクションにあるArduino IDE 1.8.19。](yt:IOQBNl0O_tI@2:56)
2. **File → Preferences**で、同じEspressifのURLを**Additional Boards Manager URLs**に貼り付けます。**Tools → Board → Boards Manager**で`esp32`を検索し、**esp32 by Espressif Systems**のバージョン**2.0.17**を選んで**Install**をクリックします。

<div class="pair" markdown="1">
![IDE 1.8.19のFile → Preferences。](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager：esp32 2.0.17。](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. [ロボットのファームウェアプロジェクトをダウンロードする](#download-the-robot-firmware-project)と同じように、ファームウェアのプロジェクトを`Documents\Arduino`にコピーします。IDE 1.8.19では、コピーした`tools`フォルダーによって**Tools → ESP32 Sketch Data Upload**が追加されるので、プラグインの手順は飛ばします。
4. **File → Open**を開き、`Documents\Arduino\kaiaai-esp32`を開きます。
5. **Tools → Board → ESP32 Arduino**を開き、**ESP32 Dev Module**を選びます。
   ![ESP32 Dev Moduleを選ぶ。](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. **Verify**をクリックします。数分かかることがあり、エラーなしで終われば完了です。
   ![Arduino IDE 1.8.19でコンパイルしているところ。](yt:IOQBNl0O_tI@4:16)

## Windows WSL2をインストールする {: #install-windows-wsl2 }

ロボットを制御するソフトウェアであるROS 2は、Linux上で動きます。WSL2（Windows Subsystem for Linux）を使うと、Windows PC上でLinuxを動かせます。

1. **Start**をクリックし、`cmd`と入力して、**Command Prompt**で**Run as administrator**（管理者として実行）を選びます。
   ![コマンドプロンプトを管理者として実行する。](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. 次のコマンドを実行し、成功のメッセージが出るまで待ちます。

    ```
    wsl --install --no-distribution
    ```

    ![WSL2がインストールされた。再起動して完了する。](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. PCを再起動します。

!!! update "動画の収録後に変わった点"
    WSL2のインストールに失敗する場合は、learn.microsoft.comにあるMicrosoftのWSLのインストール手順とトラブルシューティングに従ってください。最後の手段として、仮想マシンでUbuntuを動かす方法もあります（付録A）。ただし私の経験では、ROS 2の動作が重くなります。

## Docker Desktopをインストールする

Dockerを使うと、ロボット関連の大量のソフトウェアをまとめてインストールし、実行できます。

1. docs.docker.com/desktop/install/windows-install/を開き、**Docker Desktop for Windows - x86_64**（一般的なIntelまたはAMDのPC用）をダウンロードします。
   ![x86_64版のインストーラーをダウンロードする。](yt:IOQBNl0O_tI@4:54)
2. `Docker Desktop Installer.exe`を実行し、**Add shortcut to desktop**にチェックを入れたまま**OK**をクリックします。
3. **Installation succeeded**と表示されたら、**Close and restart**をクリックします。
   ![Close and restartをクリックする。](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    Docker Desktopは個人利用なら無料です。大企業での商用利用には有料のサブスクリプションが必要です。

## Xサーバーをインストールする

Xサーバーは、地図の表示画面など、LinuxのロボットソフトウェアのGUIをWindowsのデスクトップに表示します。動画ではVcXsrvを使っています。

1. [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/)を開き、**Download**をクリックします。
   ![SourceForgeからVcXsrvをダウンロードする。](yt:IOQBNl0O_tI@5:34)
2. `vcxsrv`のインストーラーを、既定のコンポーネントとフォルダーのまま実行します。

## Docker DesktopとXサーバーを起動する

1. デスクトップのアイコンから**Docker Desktop**を起動します。アカウントは不要です。サインイン画面とアンケートでは**Skip**をクリックします。Docker Engineが起動したら、ウィンドウを閉じてかまいません。エンジンは動き続けます。

![Docker Engineの起動中。](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. デスクトップから**XLaunch**を起動します。**Display settings**で**Display number**を`0`（ゼロ）にし、**Multiple windows**のまま**Next**をクリックします。残りは既定のまま進み、**Finish**をクリックします。
   ![Display numberを0にする。](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    PCを再起動するたびに、ロボットのGUIを開く前にXサーバーを起動してください。RVizなどのROS 2のGUIが`could not connect to display`と表示する場合は、Xサーバーが動いていません。

## PowerShellをインストールする

ロボットのDockerコマンドはPowerShellで入力します。

1. [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell)を開き、**Releases**をクリックします。
   ![PowerShellのリリースを開く。](yt:IOQBNl0O_tI@6:22)
2. 最新リリースの**Assets**から、`PowerShell-<version>-win-x64.exe`（動画では`PowerShell-7.5.0-win-x64.exe`）をダウンロードします。
   ![win-x64.exeのファイルをダウンロードする。](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. インストーラーを実行します。
4. **Start**をクリックし、`powershell`と入力して**PowerShell 7 (x64)**を起動します。タスクバーにピン留めしておきます。
   ![古いWindows PowerShellではなく、PowerShell 7 (x64)を使う。](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## ロボットソフトウェアのイメージをダウンロードする

1. Docker Desktopが動いていることを確認します。
2. PowerShellで次のように入力します。

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![PowerShellでdocker pullを実行する。](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. イメージは大きなサイズです。完了すると、PowerShellに`Status: Downloaded newer image for kaiaai/kaiaai:iron`と表示されます。
   ![イメージのダウンロードが完了した。](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "`docker pull`が`error during connect`で失敗する"
    次のようなエラーは、

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    Dockerエンジンが動いていないことを意味します。Docker Desktopを起動し、エンジンの起動を待ってから、もう一度実行してください。

!!! update "動画の収録後に変わった点"
    ROS 2 Jazzyのイメージ`kaiaai/kaiaai:jazzy`もあります。この本ではIronのイメージ`kaiaai/kaiaai:iron`を使います。

これでソフトウェアのインストールは完了です。次は、ファームウェアを書き込んでロボットを立ち上げます。
