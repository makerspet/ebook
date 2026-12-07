# 2. Instale o software em um PC com Windows

Vídeo (em inglês): [Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

Este capítulo tem duas metades. Primeiro, instale o Arduino IDE com a toolchain do ESP32 e o firmware
do robô, e verifique se o firmware compila. Depois, instale a parte do PC que controla o robô: o ROS2
roda no Linux, então você adiciona o WSL2, o Docker Desktop, um servidor X (para ver os programas
gráficos do Linux) e o PowerShell, e em seguida baixa a imagem do software do robô.

Você precisa de um PC com Windows 10 (ou mais recente), com pelo menos 8 GB de RAM e conexão com a
internet, mas não do robô. Conte com downloads grandes e algumas reinicializações.

!!! note
    No Ubuntu Linux, pule para o capítulo 8. Só para a simulação (capítulo 6), pule a parte do
    Arduino: instale o WSL2, o Docker Desktop, o servidor X e o PowerShell, e baixe a imagem Docker.

!!! tip "Qual Arduino IDE?"
    Tanto o Arduino IDE 2.x quanto o 1.8.19 funcionam. Eu recomendo o **1.8.19**: é testado e
    confiável, e está congelado, então não vai mudar de repente, enquanto o 2.x já me deu algumas dores
    de cabeça. Este capítulo cobre primeiro o 2.x e depois o [1.8.19](#if-you-prefer-arduino-ide-1-8-19).

## Instale o Arduino IDE 2

1. No arduino.cc, abra **Software** e, em **Arduino IDE 2.x**, baixe a primeira opção **Windows**
   (Win 10 and newer, 64 bits). O vídeo usou o Arduino IDE 2.3.4.
   ![Opções de download do Arduino IDE 2.](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. Execute o instalador, aceite as opções padrão e abra o IDE. Se o Firewall do Windows perguntar,
   clique em **Allow** (permitir).

## Adicione a toolchain ESP32 da Espressif

O cérebro do robô é um ESP32, então o IDE precisa do compilador e do SDK ESP32 da Espressif.

1. Vá em **File → Preferences**. Em **Additional boards manager URLs**, cole esta URL e clique em
   **OK**:

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences: cole a URL da Espressif e clique em OK.](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. Vá em **Tools → Board → Boards Manager**.
3. Procure `Espressif`. Em **esp32 by Espressif Systems**, selecione a versão **2.0.17**, não a mais
   recente, e clique em **INSTALL**. Depois feche o IDE.
   ![Selecione a versão 2.0.17.](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "Desde a gravação do vídeo"
    Fique no pacote de placas ESP32 **2.0.17**:

    - Não a **2.0.15**: o HardwareSerial dela está com defeito, então o firmware compila, mas o LiDAR
      não retorna dados. A 2.0.16 ou mais recente funciona; a 2.0.17 é a recomendada.
    - Não a **3.x**: ela removeu `ledcAttachPin`/`ledcSetup`, que o firmware usa.

## Baixe o projeto do firmware do robô {: #download-the-robot-firmware-project }

1. Acesse [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) e clique em
   **Releases**.
   ![O repositório kaiaai/firmware; Releases fica à direita.](yt:IOQBNl0O_tI@1:34)
2. Na release mais recente, expanda **Assets** e baixe **Source code (zip)**.
   ![Baixe o Source code (zip).](yt:IOQBNl0O_tI@1:38)
3. Abra o ZIP (`firmware-0.8.6.zip` no momento em que escrevo) e entre na pasta `firmware-*`. Ela
   contém `.arduinoIDE`, `kaiaai-esp32`, `libraries`, `tools` e alguns arquivos.
   ![Dentro da pasta firmware-*.](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. Copie **tudo** o que está nessa pasta para a sua pasta de sketches do Arduino, normalmente
   `Documents\Arduino`. Isso instala o projeto do firmware e as versões testadas das bibliotecas de
   que ele precisa.
   ![Copie tudo para a sua pasta de sketches.](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    Sua pasta de sketches aparece como **Sketchbook location** em **File → Preferences**. Com o
    OneDrive, ela pode estar dentro do OneDrive, como no vídeo.

## Instale o plugin do Arduino IDE

O plugin `arduino-spiffs-upload` carrega mais tarde os arquivos de configuração do robô no ESP32.

1. No ZIP, entre em `.arduinoIDE` e depois em `plugins`.
2. Copie tudo o que está nela para a pasta de plugins do Arduino IDE, criando-a se for preciso:

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    Substitua `YourUserName` pelo seu nome de usuário do Windows.

    ![Copie arduino-spiffs-upload-1.1.5.vsix para a sua pasta .arduinoIDE\plugins.](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## Compile o firmware

1. Abra o Arduino IDE. Se ele oferecer atualizações de bibliotecas ou placas, clique em **LATER**.
   Versões mais novas podem quebrar a compilação.
   ![Clique em LATER nas ofertas de atualização.](yt:IOQBNl0O_tI@2:20)
2. Vá em **File → Open** e abra o sketch `kaiaai-esp32` da sua pasta de sketches.
3. Clique no seletor de placas, escolha **Select other board and port**, procure `doit`, selecione
   **DOIT ESP32 DEVKIT V1** e clique em **OK**. Não é preciso porta para compilar.
   ![Selecione DOIT ESP32 DEVKIT V1.](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. Clique em **Verify** (o ícone de visto). A compilação pode levar alguns minutos e deve terminar
   sem erros, com um resumo do uso de memória.
   ![O firmware compilado.](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "Desde a gravação do vídeo"
    O Library Manager do Arduino IDE 2.x pode substituir sem avisar as bibliotecas `MotorController`
    e `PID` incluídas por bibliotecas de mesmo nome de outros autores, causando erros como
    `use of deleted function MotorController()` ou `ledcAttachPin was not declared`. Evite isso
    renomeando as bibliotecas do kaiaai em `Documents\Arduino\libraries` (por exemplo, para
    `MotorController_kaia`).

!!! tip "Erro de compilação: `#error This code runs on ESP32`"
    Nenhuma placa ESP32 está selecionada. Selecione-a como no passo 3. Se nenhuma placa ESP32
    aparecer na lista, adicione primeiro a toolchain da Espressif.

## Se você prefere o Arduino IDE 1.8.19 {: #if-you-prefer-arduino-ide-1-8-19 }

Use isto no lugar do IDE 2; caso contrário, pule para [Instale o WSL2 do Windows](#install-windows-wsl2).

1. Em **Software** no arduino.cc, na seção **Legacy IDE (1.8.X)**, baixe o **Arduino IDE 1.8.19**
   para Windows (Win 7 and newer). Instale e abra.
   ![O Arduino IDE 1.8.19 na seção Legacy IDE.](yt:IOQBNl0O_tI@2:56)
2. Em **File → Preferences**, cole a mesma URL da Espressif em **Additional Boards Manager URLs**.
   Em **Tools → Board → Boards Manager**, procure `esp32`, selecione a versão **2.0.17** de
   **esp32 by Espressif Systems** e clique em **Install**.

<div class="pair" markdown="1">
![File → Preferences no IDE 1.8.19.](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager: esp32 2.0.17.](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. Copie o projeto do firmware para `Documents\Arduino` como em
   [Baixe o projeto do firmware do robô](#download-the-robot-firmware-project). Com o IDE 1.8.19,
   a pasta `tools` copiada adiciona **Tools → ESP32 Sketch Data Upload**; pule o passo do plugin.
4. Vá em **File → Open** e abra `Documents\Arduino\kaiaai-esp32`.
5. Vá em **Tools → Board → ESP32 Arduino** e selecione **ESP32 Dev Module**.
   ![Selecione ESP32 Dev Module.](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. Clique em **Verify**. Pode levar alguns minutos e deve terminar sem erros.
   ![Compilando no Arduino IDE 1.8.19.](yt:IOQBNl0O_tI@4:16)

## Instale o WSL2 do Windows {: #install-windows-wsl2 }

O ROS2, o software que controla o robô, roda no Linux. O WSL2 (Windows Subsystem for Linux) roda o
Linux no seu PC com Windows.

1. Clique em **Start** (Iniciar), digite `cmd` e, em **Command Prompt** (Prompt de Comando), escolha
   **Run as administrator** (executar como administrador).
   ![Execute o Prompt de Comando como administrador.](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. Execute este comando e espere até ele informar que deu certo:

    ```
    wsl --install --no-distribution
    ```

    ![WSL2 instalado; reinicie para concluir.](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. Reinicie o PC.

!!! update "Desde a gravação do vídeo"
    Se o WSL2 não instalar, siga as instruções de instalação e solução de problemas do WSL da
    Microsoft em learn.microsoft.com. Como último recurso, rode o Ubuntu em uma máquina virtual
    (apêndice A), embora, na minha experiência, isso deixe o ROS2 lento.

## Instale o Docker Desktop

O Docker instala e roda de uma vez uma grande coleção de software de robótica.

1. Acesse docs.docker.com/desktop/install/windows-install/ e baixe o
   **Docker Desktop for Windows - x86_64** (para um PC comum com Intel ou AMD).
   ![Baixe o instalador x86_64.](yt:IOQBNl0O_tI@4:54)
2. Execute `Docker Desktop Installer.exe`, deixe **Add shortcut to desktop** marcado e clique em **OK**.
3. Em **Installation succeeded**, clique em **Close and restart**.
   ![Clique em Close and restart.](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    O Docker Desktop é gratuito para uso pessoal; o uso comercial em empresas maiores exige uma
    assinatura paga.

## Instale o servidor X

O servidor X mostra na sua área de trabalho do Windows a interface gráfica do software do robô, que
roda no Linux, como a visualização do mapa. O vídeo usa o VcXsrv.

1. Acesse [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/) e clique em
   **Download**.
   ![Baixe o VcXsrv do SourceForge.](yt:IOQBNl0O_tI@5:34)
2. Execute o instalador do `vcxsrv` com os componentes e a pasta padrão.

## Inicie o Docker Desktop e o servidor X

1. Abra o **Docker Desktop** pelo ícone na área de trabalho. Não é preciso criar conta: clique em
   **Skip** na tela de login e na pesquisa. Depois que o Docker Engine iniciar, feche a janela; o
   engine continua rodando.

![Iniciando o Docker Engine.](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. Abra o **XLaunch** pela área de trabalho. Em **Display settings**, defina **Display number** como
   `0` (zero), mantenha **Multiple windows** e clique em **Next**. Aceite as demais opções padrão e
   clique em **Finish**.
   ![Defina Display number como 0.](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    Inicie o servidor X depois de cada reinicialização do PC, antes de abrir qualquer interface
    gráfica do robô. Se o RViz ou outra interface do ROS2 informar `could not connect to display`, o
    servidor X não está rodando.

## Instale o PowerShell

Você vai digitar os comandos Docker do robô no PowerShell.

1. Acesse [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell) e clique em
   **Releases**.
   ![Abra as releases do PowerShell.](yt:IOQBNl0O_tI@6:22)
2. Em **Assets** da release mais recente, baixe `PowerShell-<version>-win-x64.exe` (no vídeo,
   `PowerShell-7.5.0-win-x64.exe`).
   ![Baixe o arquivo win-x64.exe.](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. Execute o instalador.
4. Clique em **Start**, digite `powershell` e abra o **PowerShell 7 (x64)**. Fixe-o na barra de
   tarefas.
   ![PowerShell 7 (x64), não o antigo Windows PowerShell.](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## Baixe a imagem do software do robô

1. Verifique se o Docker Desktop está rodando.
2. No PowerShell, digite:

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![docker pull no PowerShell.](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. A imagem é grande. Ao terminar, o PowerShell mostra
   `Status: Downloaded newer image for kaiaai/kaiaai:iron`.
   ![A imagem foi baixada.](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "`docker pull` falha com `error during connect`"
    Um erro como este:

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    significa que o engine do Docker não está rodando. Abra o Docker Desktop, espere o engine
    iniciar e tente de novo.

!!! update "Desde a gravação do vídeo"
    Também existe uma imagem do ROS2 Jazzy, `kaiaai/kaiaai:jazzy`. Este livro usa a imagem Iron,
    `kaiaai/kaiaai:iron`.

O software está instalado. Em seguida, você vai carregar o firmware e inicializar o robô.
