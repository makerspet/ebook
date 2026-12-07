# 付録 A. Windowsの仮想マシンでUbuntuを動かす

動画（英語）：[How to set up Ubuntu 22.04 on a Windows PC - using a virtual machine](https://youtu.be/q9uG86FcqVA)
{: .video-link }

!!! note "WSL2がインストールできない場合だけ使ってください"
    この方法はおすすめしません。私の経験では、仮想マシンではROS2の動作が遅くなります。できればWSL2を使ってください。

ここでは、個人利用なら無料のVMware Workstation Playerで仮想マシン（VM）を作り、そこにUbuntu 22.04をインストールします。そのあと第8章に進み、すべてのコマンドをVMの中で実行します。Arduino IDEはVMにインストールせず、Windows上のもの（第2章）を使い続けてもかまいません。

約50 GBの空きディスク容量と、VMに少なくとも4 GBを割り当てられるだけのメモリーが必要です。PCのメモリーが16 GBあれば余裕があります。

## VMware Workstation Playerをインストールする

1. Windows用のVMware Workstationのインストーラーをダウンロードします。現在は個人、教育、商用のいずれの用途でも無料で、ライセンスキーも不要です。動画ではVMware Player 17.6.3を使っています。

    !!! tip "ダウンロード先"
        私はTechSpotからダウンロードしてうまくいきました（「VMware Workstation TechSpot」で検索してください）。Broadcomから直接ダウンロードすることもできますが、Broadcomのアカウントが必要で、私の経験では手間がかかります。

2. インストーラーを実行し、使用許諾契約に同意して**Next**をクリックします。
3. **Custom Setup**では、既定のフォルダー（`C:\Program Files (x86)\VMware\VMware Player\`）と、**Add VMware Workstation console tools into system PATH**のチェックをそのままにします。**Next**をクリックします。

    ![Custom Setupのページ。](yt:q9uG86FcqVA@0:36#crop=0.33,0.26,0.34,0.47)

4. **User Experience Settings**で、更新とCustomer Experienceのオプションを選び、**Next**をクリックします。

5. ショートカットはそのままにして**Next**をクリックし、続けて**Install**をクリックします。

## Ubuntu 22.04をダウンロードする

1. VMwareのインストール中に「Ubuntu 22.04 download」で検索し、`releases.ubuntu.com/jammy/`を開きます（収録時点では22.04.5 LTS）。
2. **Desktop image**の下の**64-bit PC (AMD64) desktop image**をクリックします。`.iso`は数GBあります。

![64ビットのデスクトップイメージをダウンロードする。](yt:q9uG86FcqVA@0:59)

!!! tip
    最新のリリースではなく、22.04をダウンロードしてください。ロボットのROS2ソフトウェアは22.04向けに作られています。

## 仮想マシンを作成する

1. VMware Workstation Playerを起動し、**Create a New Virtual Machine**をクリックします。

2. **Installer disc image file (iso)**を選び、**Browse...**をクリックしてUbuntuの`.iso`を選びます。VMwareが「Ubuntu 64-bit 22.04.5」を検出し、Easy Installを使います。**Next**をクリックします。

    ![ダウンロードしたUbuntuのイメージを選ぶ。](yt:q9uG86FcqVA@1:16#crop=0.175,0.24,0.27,0.5)

3. フルネーム、Ubuntuのユーザー名、パスワードを入力します。**Next**をクリックします。

    ![Easy Install Information。](yt:q9uG86FcqVA@1:25#crop=0.175,0.24,0.27,0.5)

4. VMに名前を付け（たとえば`Ubuntu 22.04`）、**Location**をOneDrive以外の場所（たとえば`C:\Users\<you>\VM\Ubuntu 22.04`）にします。**Next**をクリックします。

    ![VMに名前を付け、OneDrive以外の場所に保存する。](yt:q9uG86FcqVA@1:40#crop=0.175,0.24,0.27,0.5)

    !!! warning "VMのファイルをOneDriveに置かない"
        既定の場所は`...\OneDrive\Documents\Virtual Machines\`です。OneDriveは巨大で絶えず変化するVMのファイルをバックアップし続け、PCとネットワークを遅くします。

5. **Specify Disk Capacity**では、私は**Maximum disk size**を推奨の20 GBではなく`50` GBにし、**Store virtual disk as a single file**を選びます。ファイルは必要に応じて大きくなります。**Next**をクリックします。

    ![50 GBのディスク、単一ファイル。](yt:q9uG86FcqVA@1:46#crop=0.175,0.24,0.27,0.5)

6. **Ready to Create Virtual Machine**で、**Customize Hardware...**をクリックします。
7. **Memory**と**Processors**を設定します。私のPCはメモリー16 GB、8コアなので、VMには8 GB（8192 MB）と4コアを割り当てます。少なくとも4 GBにしてください。**Close**をクリックします。

    ![メモリー8 GB、プロセッサー4コア。](yt:q9uG86FcqVA@1:58#crop=0.075,0.08,0.47,0.83)

8. **Power on this virtual machine after creation**にチェックを入れたまま、**Finish**をクリックします。

    ![概要：50 GBのディスク、8192 MBのメモリー、4 CPUコア。](yt:q9uG86FcqVA@2:01#crop=0.175,0.24,0.27,0.5)

## VMにUbuntuをインストールする

VMが起動し、Ubuntuのインストーラーが始まります。

1. キーボードレイアウトを選び、**Continue**をクリックします。
2. インストーラーの指示に従います。既定の設定で問題ありません。消去されるディスクはVMの仮想ディスクで、Windowsのドライブではありません。
3. **Installation Complete**と表示されたら、**Restart Now**をクリックし、ログインします。

!!! warning
    Ubuntuから24.04へのアップグレードを勧められても、断ってください。この本のロボットソフトウェアには22.04が必要です。

## 不要なハードウェアを削除してネットワークを設定する

1. VMをシャットダウンします。右上のシステムメニュー > **Power Off / Log Out** > **Power Off...**。
2. VMwareが**Removable Devices**のヒントを表示したら、**OK**をクリックします。各USBデバイスは、WindowsかVMのどちらか一方にだけ接続されます。

3. VMware Workstation Playerで、`Ubuntu 22.04`のVMを右クリックし、**Settings...**を選びます。

    ![VMの設定を開く。](yt:q9uG86FcqVA@4:30#crop=0.045,0.085,0.46,0.7)

4. Easy Installの残りを選択して**Remove**します。2つの**CD/DVD (SATA)**ドライブ（Ubuntuの`.iso`と`autoinst.iso`）と**Floppy**（`autoinst.flp`）です。

    ![CD/DVDドライブとフロッピーを削除する。](yt:q9uG86FcqVA@4:42#crop=0.04,0.01,0.48,0.85)

5. ローカルネットワークからVMに接続できるように、**Network Adapter**を選び、**Network connection**を**NAT**から**Bridged: Connected directly to the physical network**に変更します。**Replicate physical network connection state**のチェックはそのままにします。

    ![ネットワーク接続をBridgedにする。](yt:q9uG86FcqVA@4:52#crop=0.04,0.01,0.48,0.85)

    !!! tip "なぜブリッジ接続か"
        NATでは、VMはPCのIPアドレスの陰に隠れます。ブリッジ接続では、VMは別のコンピューターのように、ネットワーク上で自分のアドレスを持ちます。

6. **Configure Adapters**をクリックし、使っている物理アダプターだけにチェックを入れます。私のPCはWi-Fi接続なので、**Realtek 8822CE Wireless LAN 802.11ac PCI-E NIC**だけを残します。名前は環境によって異なります。**OK**をクリックします。

    ![Wi-Fiアダプターだけにブリッジする。](yt:q9uG86FcqVA@5:02#crop=0.045,0.045,0.2,0.29)

7. **OK**をクリックし、VMを起動します。

## ロボットソフトウェアをインストールしてUSBデバイスを接続する

第8章に進み、Arduino、Docker、ROS2をインストールします。コマンドはすべてVMの中で実行します。

ロボットのESP32ボードなどのUSBデバイスを接続すると、VMwareはそれをWindows（ホスト）とVMのどちらに接続するかを尋ねます。

![ESP32のCP2102 USB-UARTブリッジをホストまたはVMに接続する。](yt:q9uG86FcqVA@5:26#crop=0.355,0.365,0.29,0.28)

- Arduino IDEをWindowsで動かしている場合は、**Connect to the host**を選びます。
- Arduino IDEをVMで動かしている場合は、**Connect to a virtual machine**（`Ubuntu 22.04`）を選びます。

確信が持てるまでは、**Remember my choice and do not ask again**にチェックを入れないでください。
