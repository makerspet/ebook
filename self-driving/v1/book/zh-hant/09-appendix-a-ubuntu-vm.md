# 附錄 A. 在 Windows 的虛擬機器中執行 Ubuntu

影片（英文）：[How to set up Ubuntu 22.04 on a Windows PC - using a virtual machine](https://youtu.be/q9uG86FcqVA)
{: .video-link }

!!! note "只有在 WSL2 裝不起來時才用這個方法"
    我不建議這個做法：依我的經驗，虛擬機器會讓 ROS 2 變得遲緩。能用 WSL2 就用 WSL2。

這裡你要用個人使用免費的 VMware Workstation Player 建立一台虛擬機器（VM），並在裡面安裝 Ubuntu 22.04。接著繼續第 8 章，所有指令都在虛擬機器內執行。你也可以把 Arduino IDE 留在 Windows 上（第 2 章），不必裝進虛擬機器。

你需要大約 50 GB 的可用磁碟空間，以及足夠的記憶體，至少分給虛擬機器 4 GB；電腦有 16 GB 會比較從容。

## 安裝 VMware Workstation Player

1. 下載 Windows 版的 VMware Workstation 安裝程式。它現在對個人、教育和商業用途都免費，不需要授權金鑰。影片使用的是 VMware Player 17.6.3。

    !!! tip "去哪裡下載"
        我從 TechSpot 下載的經驗很好（搜尋「VMware Workstation TechSpot」）。也可以直接從 Broadcom 下載，但需要 Broadcom 帳號，而且依我的經驗很麻煩。

2. 執行安裝程式，接受授權合約，點選 **Next**。
3. 在 **Custom Setup** 頁面，保留預設資料夾（`C:\Program Files (x86)\VMware\VMware Player\`），並保持勾選 **Add VMware Workstation console tools into system PATH**。點選 **Next**。

    ![Custom Setup 頁面。](yt:q9uG86FcqVA@0:36#crop=0.33,0.26,0.34,0.47)

4. 在 **User Experience Settings** 頁面，依你的需要選擇更新和 Customer Experience 選項，點選 **Next**。

5. 保留捷徑設定，點選 **Next**，再點選 **Install**。

## 下載 Ubuntu 22.04

1. 在 VMware 安裝的同時，搜尋「Ubuntu 22.04 download」，進入 `releases.ubuntu.com/jammy/`（錄影時是 22.04.5 LTS）。
2. 在 **Desktop image** 下點選 **64-bit PC (AMD64) desktop image**。這個 `.iso` 檔有好幾 GB。

![下載 64 位元桌面版映像檔。](yt:q9uG86FcqVA@0:59)

!!! tip
    請下載 22.04，不要下載最新版。機器人的 ROS 2 軟體是針對 22.04 設定的。

## 建立虛擬機器

1. 啟動 VMware Workstation Player，點選 **Create a New Virtual Machine**。

2. 選擇 **Installer disc image file (iso)**，點選 **Browse...**，選取 Ubuntu 的 `.iso`。VMware 會偵測到「Ubuntu 64-bit 22.04.5」，並使用 Easy Install。點選 **Next**。

    ![選取下載的 Ubuntu 映像檔。](yt:q9uG86FcqVA@1:16#crop=0.175,0.24,0.27,0.5)

3. 輸入你的全名、Ubuntu 使用者名稱和密碼。點選 **Next**。

    ![Easy Install Information。](yt:q9uG86FcqVA@1:25#crop=0.175,0.24,0.27,0.5)

4. 為虛擬機器命名，例如 `Ubuntu 22.04`，並把 **Location** 設在 OneDrive 以外的位置，例如 `C:\Users\<you>\VM\Ubuntu 22.04`。點選 **Next**。

    ![為虛擬機器命名，並存放在 OneDrive 以外的位置。](yt:q9uG86FcqVA@1:40#crop=0.175,0.24,0.27,0.5)

    !!! warning "虛擬機器檔案不要放在 OneDrive"
        預設位置是 `...\OneDrive\Documents\Virtual Machines\`。OneDrive 會不斷備份這些龐大又持續變動的虛擬機器檔案，拖慢你的電腦和網路。

5. 在 **Specify Disk Capacity** 頁面，我把 **Maximum disk size** 設為 `50` GB，而不是建議的 20 GB，並選擇 **Store virtual disk as a single file**。檔案會依需要逐漸變大。點選 **Next**。

    ![50 GB 磁碟，單一檔案。](yt:q9uG86FcqVA@1:46#crop=0.175,0.24,0.27,0.5)

6. 在 **Ready to Create Virtual Machine** 頁面，點選 **Customize Hardware...**。
7. 設定 **Memory** 和 **Processors**。我的電腦有 16 GB 記憶體和 8 個核心，所以分給虛擬機器 8 GB（8192 MB）和 4 個核心。至少要給 4 GB。點選 **Close**。

    ![8 GB 記憶體和 4 個處理器核心。](yt:q9uG86FcqVA@1:58#crop=0.075,0.08,0.47,0.83)

8. 保持勾選 **Power on this virtual machine after creation**，點選 **Finish**。

    ![摘要：50 GB 磁碟、8192 MB 記憶體、4 個 CPU 核心。](yt:q9uG86FcqVA@2:01#crop=0.175,0.24,0.27,0.5)

## 在虛擬機器中安裝 Ubuntu

虛擬機器開機後會進入 Ubuntu 安裝程式。

1. 選擇你的鍵盤配置，點選 **Continue**。
2. 依照安裝程式的提示操作。預設值就可以；它清除的是虛擬機器的虛擬磁碟，不是你的 Windows 磁碟。
3. 出現 **Installation Complete** 時，點選 **Restart Now**，然後登入。

!!! warning
    如果 Ubuntu 提議升級到 24.04，請拒絕。本書的機器人軟體需要 22.04。

## 移除不需要的硬體並設定網路

1. 關閉虛擬機器：系統選單（右上角）> **Power Off / Log Out** > **Power Off...**。
2. 如果 VMware 顯示 **Removable Devices** 提示，點選 **OK**。每個 USB 裝置只能連到 Windows 或虛擬機器其中之一，不能同時連到兩邊。

3. 在 VMware Workstation Player 中，在你的 `Ubuntu 22.04` 虛擬機器上按右鍵，選擇 **Settings...**。

    ![開啟虛擬機器設定。](yt:q9uG86FcqVA@4:30#crop=0.045,0.085,0.46,0.7)

4. 選取並 **Remove**（移除）Easy Install 留下的項目：兩個 **CD/DVD (SATA)** 光碟機（Ubuntu 的 `.iso` 和 `autoinst.iso`），以及 **Floppy**（`autoinst.flp`）。

    ![移除 CD/DVD 光碟機和軟碟機。](yt:q9uG86FcqVA@4:42#crop=0.04,0.01,0.48,0.85)

5. 為了讓區域網路能連到虛擬機器，選取 **Network Adapter**，把 **Network connection** 從 **NAT** 改成 **Bridged: Connected directly to the physical network**。保持勾選 **Replicate physical network connection state**。

    ![把網路連線設為 Bridged。](yt:q9uG86FcqVA@4:52#crop=0.04,0.01,0.48,0.85)

    !!! tip "為什麼要用橋接（Bridged）？"
        使用 NAT 時，虛擬機器躲在你電腦的 IP 位址後面。橋接模式讓它在你的網路上有自己的位址，就像一台獨立的電腦。

6. 點選 **Configure Adapters**，只勾選你實際使用的實體網路卡。我的電腦用 Wi-Fi，所以只保留 **Realtek 8822CE Wireless LAN 802.11ac PCI-E NIC**。你的名稱會不一樣。點選 **OK**。

    ![只橋接到 Wi-Fi 網路卡。](yt:q9uG86FcqVA@5:02#crop=0.045,0.045,0.2,0.29)

7. 點選 **OK**，然後啟動虛擬機器。

## 安裝機器人軟體並連接 USB 裝置

繼續第 8 章，安裝 Arduino、Docker 和 ROS 2，所有指令都在虛擬機器內執行。

當你接上 USB 裝置（例如機器人的 ESP32 開發板）時，VMware 會詢問要把它連到 Windows（主機）還是虛擬機器。

![把 ESP32 的 CP2102 USB 轉 UART 橋接晶片連到主機或虛擬機器。](yt:q9uG86FcqVA@5:26#crop=0.355,0.365,0.29,0.28)

- 如果 Arduino IDE 在 Windows 上執行，選 **Connect to the host**。
- 如果 Arduino IDE 在虛擬機器中執行，選 **Connect to a virtual machine**（`Ubuntu 22.04`）。

在確定之前，不要勾選 **Remember my choice and do not ask again**。
