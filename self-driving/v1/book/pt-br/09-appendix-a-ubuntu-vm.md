# Apêndice A. Execute o Ubuntu em uma máquina virtual no Windows

Vídeo (em inglês): [How to set up Ubuntu 22.04 on a Windows PC - using a virtual machine](https://youtu.be/q9uG86FcqVA)
{: .video-link }

!!! note "Use isto só se o WSL2 não instalar"
    Não recomendo este caminho: na minha experiência, uma máquina virtual deixa o ROS2 lento. Use o
    WSL2 se puder.

Aqui você vai criar uma máquina virtual (VM) com o VMware Workstation Player, gratuito para uso
pessoal, e instalar nela o Ubuntu 22.04. Depois, siga o capítulo 8, rodando todos os comandos dentro
da VM. Você pode manter o Arduino IDE no Windows (capítulo 2) em vez de instalá-lo na VM.

Você precisa de cerca de 50 GB de espaço livre em disco e de RAM suficiente para dar pelo menos 4 GB
à VM; 16 GB no PC é confortável.

## Instale o VMware Workstation Player

1. Baixe o instalador do VMware Workstation para Windows. Agora ele é gratuito para uso pessoal,
   educacional e comercial, sem chave de licença. O vídeo usa o VMware Player 17.6.3.

    !!! tip "Onde baixar"
        Tive uma boa experiência baixando-o do TechSpot (pesquise "VMware Workstation TechSpot").
        Você também pode baixá-lo direto da Broadcom, mas isso exige uma conta Broadcom e, na minha
        experiência, dá trabalho.

2. Rode o instalador, aceite o contrato de licença e clique em **Next**.
3. Em **Custom Setup**, mantenha a pasta padrão
   (`C:\Program Files (x86)\VMware\VMware Player\`) e a caixa **Add VMware Workstation console tools
   into system PATH** marcada. Clique em **Next**.

    ![A página Custom Setup.](yt:q9uG86FcqVA@0:36#crop=0.33,0.26,0.34,0.47)

4. Em **User Experience Settings**, escolha suas opções de atualização e de Customer Experience e
   clique em **Next**.

5. Mantenha os atalhos, clique em **Next** e depois em **Install**.

## Baixe o Ubuntu 22.04

1. Enquanto o VMware instala, pesquise "Ubuntu 22.04 download" para chegar a
   `releases.ubuntu.com/jammy/` (22.04.5 LTS na época da gravação).
2. Em **Desktop image**, clique em **64-bit PC (AMD64) desktop image**. O `.iso` tem vários gigabytes.

![Baixe a imagem desktop de 64 bits.](yt:q9uG86FcqVA@0:59)

!!! tip
    Baixe a 22.04, não a versão mais recente. O software ROS2 do robô está preparado para a 22.04.

## Crie a máquina virtual

1. Abra o VMware Workstation Player e clique em **Create a New Virtual Machine**.

2. Selecione **Installer disc image file (iso)**, clique em **Browse...** e escolha o `.iso` do
   Ubuntu. O VMware detecta "Ubuntu 64-bit 22.04.5" e vai usar o Easy Install. Clique em **Next**.

    ![Selecione a imagem do Ubuntu baixada.](yt:q9uG86FcqVA@1:16#crop=0.175,0.24,0.27,0.5)

3. Digite seu nome completo, o nome de usuário do Ubuntu e a senha. Clique em **Next**.

    ![Easy Install Information.](yt:q9uG86FcqVA@1:25#crop=0.175,0.24,0.27,0.5)

4. Dê um nome à VM, por exemplo `Ubuntu 22.04`, e defina **Location** fora do OneDrive, por exemplo
   `C:\Users\<you>\VM\Ubuntu 22.04`. Clique em **Next**.

    ![Dê um nome à VM e guarde-a fora do OneDrive.](yt:q9uG86FcqVA@1:40#crop=0.175,0.24,0.27,0.5)

    !!! warning "Mantenha os arquivos da VM fora do OneDrive"
        O local padrão é `...\OneDrive\Documents\Virtual Machines\`. O OneDrive ficaria fazendo
        backup dos arquivos enormes da VM, que mudam o tempo todo, deixando seu PC e sua rede lentos.

5. Em **Specify Disk Capacity**, eu defino **Maximum disk size** como `50` GB em vez dos 20 GB
   recomendados e escolho **Store virtual disk as a single file**. O arquivo cresce conforme a
   necessidade. Clique em **Next**.

    ![Disco de 50 GB, arquivo único.](yt:q9uG86FcqVA@1:46#crop=0.175,0.24,0.27,0.5)

6. Em **Ready to Create Virtual Machine**, clique em **Customize Hardware...**.
7. Defina **Memory** e **Processors**. Meu PC tem 16 GB e 8 núcleos, então dou à VM 8 GB (8192 MB)
   e 4 núcleos. Use pelo menos 4 GB. Clique em **Close**.

    ![8 GB de memória e 4 núcleos de processador.](yt:q9uG86FcqVA@1:58#crop=0.075,0.08,0.47,0.83)

8. Deixe **Power on this virtual machine after creation** marcado e clique em **Finish**.

    ![Resumo: disco de 50 GB, 8192 MB de memória, 4 núcleos de CPU.](yt:q9uG86FcqVA@2:01#crop=0.175,0.24,0.27,0.5)

## Instale o Ubuntu na VM

A VM inicia no instalador do Ubuntu.

1. Escolha o layout do seu teclado e clique em **Continue**.
2. Siga as instruções do instalador. Os padrões funcionam; o disco que ele apaga é o disco virtual
   da VM, não o seu drive do Windows.
3. Quando aparecer **Installation Complete**, clique em **Restart Now** e faça login.

!!! warning
    Se o Ubuntu oferecer a atualização para a 24.04, recuse. O software do robô deste livro precisa
    da 22.04.

## Remova o hardware desnecessário e configure a rede

1. Desligue a VM: menu do sistema (canto superior direito) > **Power Off / Log Out** >
   **Power Off...**.
2. Se o VMware mostrar um aviso de **Removable Devices**, clique em **OK**. Cada dispositivo USB se
   conecta ao Windows ou à VM, não aos dois.

3. No VMware Workstation Player, clique com o botão direito na sua VM `Ubuntu 22.04` e escolha
   **Settings...**.

    ![Abra as configurações da VM.](yt:q9uG86FcqVA@4:30#crop=0.045,0.085,0.46,0.7)

4. Selecione e remova (**Remove**) as sobras do Easy Install: as duas unidades **CD/DVD (SATA)** (o
   `.iso` do Ubuntu e o `autoinst.iso`) e o **Floppy** (`autoinst.flp`).

    ![Remova as unidades de CD/DVD e o disquete.](yt:q9uG86FcqVA@4:42#crop=0.04,0.01,0.48,0.85)

5. Para que a VM seja acessível pela sua rede local, selecione **Network Adapter** e mude
   **Network connection** de **NAT** para **Bridged: Connected directly to the physical network**.
   Mantenha **Replicate physical network connection state** marcado.

    ![Defina a conexão de rede como Bridged.](yt:q9uG86FcqVA@4:52#crop=0.04,0.01,0.48,0.85)

    !!! tip "Por que bridged?"
        Com NAT, a VM fica escondida atrás do endereço IP do seu PC. O modo bridged dá a ela um
        endereço próprio na sua rede, como um computador separado.

6. Clique em **Configure Adapters** e marque só o adaptador físico que você usa. Meu PC está no
   WiFi, então mantenho só **Realtek 8822CE Wireless LAN 802.11ac PCI-E NIC**. Os nomes no seu PC
   serão outros. Clique em **OK**.

    ![Bridge só com o adaptador WiFi.](yt:q9uG86FcqVA@5:02#crop=0.045,0.045,0.2,0.29)

7. Clique em **OK** e inicie a VM.

## Instale o software do robô e conecte os dispositivos USB

Siga o capítulo 8 para instalar o Arduino, o Docker e o ROS2, rodando todos os comandos dentro da VM.

Quando você conecta um dispositivo USB, como a placa ESP32 do robô, o VMware pergunta se deve
conectá-lo ao Windows (o host) ou à VM.

![Conecte a ponte USB-UART CP2102 do ESP32 ao host ou à VM.](yt:q9uG86FcqVA@5:26#crop=0.355,0.365,0.29,0.28)

- **Connect to the host** se o Arduino IDE roda no Windows.
- **Connect to a virtual machine** (`Ubuntu 22.04`) se o Arduino IDE roda na VM.

Não marque **Remember my choice and do not ask again** até ter certeza.
