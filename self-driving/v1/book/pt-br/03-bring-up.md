# 3. Carregue o firmware e inicialize o robô

Vídeo (em inglês): [Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

Você carrega o firmware e sua configuração ("dados do sketch") no ESP32, conecta o robô ao seu WiFi e
inicia o software ROS2 no seu PC. No fim, você move as rodas pelo teclado e vê os dados do LiDAR ao
vivo.

Você precisa do robô montado (capítulo 1) e do software do PC do capítulo 2. Reserve cerca de
30 minutos.

## Carregue o firmware

Estes passos usam o Arduino IDE 2.x. Com o IDE 1.8.19, veja
[Se você usa o Arduino IDE 1.8.19](#ide1-upload) mais abaixo; só os menus mudam.

1. Abra o sketch `kaiaai-esp32`. Se o IDE oferecer atualizações de bibliotecas ou placas, clique em **LATER**.

   ![Feche os pop-ups de atualização. Não atualize.](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. Conecte o ESP32 ao PC via USB, com a chave liga/desliga da placa **desligada**.

   ![Ligue o cabo USB no ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. No seletor de placas, escolha **DOIT ESP32 DEVKIT V1** e a sua porta COM (`COM3` no vídeo).

   ![Selecione a placa e a porta COM.](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. Clique em **Upload** (a seta para a direita). A primeira compilação demora um pouco.
5. Quando a saída mostrar `Connecting....`, pressione e segure **BOOT** por 3 a 5 segundos para pôr o
   ESP32 em modo de gravação.

   <div class="pair" markdown="1">
   ![O upload começa a conectar…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…pressione BOOT por 3–5 segundos agora.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "Desde a gravação do vídeo"
    Algumas placas ESP32 não precisam que você pressione BOOT; se o upload der certo sem isso, tudo
    bem. Se falhar com `Failed to connect to ESP32: No serial data received`, tente de novo e
    pressione BOOT assim que `Connecting...` aparecer.

6. Confirme que o upload deu certo: a saída termina com `Hash of data verified.` e
   `Hard resetting via RTS pin...`.

   ![Firmware carregado com sucesso.](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. Abra **Tools → Serial Monitor** a **115200 baud** e pressione o botão **EN** (reset) do ESP32.

   ![Pressione o botão de reset (EN) do ESP32.](frames/press_esp32_reset.jpg)

8. O ESP32 inicializa e pede os dados do sketch, como esperado:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![O ESP32 pede os dados do sketch.](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## Carregue os dados do sketch

Os dados do sketch são o arquivo de configuração do robô, `config.yaml`, mais a página web de
configuração do WiFi. Eles ficam em uma área separada da flash (SPIFFS), por isso são carregados à
parte.

1. **Feche o Serial Monitor**; ele ocupa a porta COM e o upload vai falhar.
2. Abra **Sketch → Show Sketch Folder** e entre na pasta `data`. Ela contém o `config.yaml`, que o
   firmware carrega ao ligar, arquivos de configuração para outros hardwares, `favicon.png` e
   `index.html`.

   ![A pasta data.](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. Apague todos os arquivos `.yaml` **exceto** `config_mini_bdc_30p.yaml`, a configuração do
   BLD-120MM-PACK com a placa BDC-30P. Mantenha `favicon.png` e `index.html`.
4. Renomeie `config_mini_bdc_30p.yaml` para `config.yaml`. Ele define os pinos do ESP32, os motores e o modelo do LiDAR.

   <div class="pair" markdown="1">
   ![Mantenha só a configuração da BDC-30P…](yt:tKfVU1n5TjA@1:44)
   ![…e renomeie-a para config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. Clique dentro da janela de código, pressione **Ctrl+Shift+P**, digite `Upload` e clique em
   **Upload SPIFFS to Pico/ESP8266/ESP32**. Em `Connecting....`, segure **BOOT** por 3 a 5 segundos.

   ![Escolha Upload SPIFFS to Pico/ESP8266/ESP32.](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   Confirme que o upload deu certo: o IDE mostra **SPIFFS upload completed!**

   ![Upload dos dados do sketch concluído.](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. Se falhar logo de cara com `ERROR: No port specified, check IDE menus.`, reinicie o IDE e tente
   de novo. Isso acontece com frequência.

   ![Um erro comum no upload SPIFFS.](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "Se o upload dos dados do sketch ainda falhar"
    - `Could not open COM3, the port doesn't exist`: feche o Serial Monitor, verifique o cabo USB e
      tente de novo.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: um nome de arquivo em `data` tem
      mais de 30 caracteres.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: placa errada selecionada no IDE.

    Veja mais no apêndice B.

7. Feche a aba de saída do SPIFFS Upload, reabra o Serial Monitor e pressione **EN**. O ESP32
   carrega o `config.yaml` e entra no modo de configuração do WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![Configuração carregada; pronto para configurar o WiFi.](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## Se você usa o Arduino IDE 1.8.19 {: #ide1-upload }

Pule esta seção se você usa o IDE 2.x. Com o IDE 1.8.19, siga estes passos no lugar das duas seções
acima.

### Carregue o firmware

1. Abra o sketch `kaiaai-esp32`. Se o IDE oferecer atualizações de bibliotecas ou placas, recuse.
2. Conecte o ESP32 ao PC via USB, com a chave liga/desliga da placa **desligada**.

   ![Ligue o cabo USB no ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Selecione **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Escolha ESP32 Dev Module.](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. Selecione sua porta COM em **Tools → Port**.
5. Clique em **Upload** (a seta para a direita). A primeira compilação demora um pouco.
6. Quando a saída mostrar `Connecting....`, pressione e segure **BOOT** por 3 a 5 segundos.

   ![Pressione BOOT por 3–5 segundos agora.](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "Desde a gravação do vídeo"
    Algumas placas ESP32 não precisam que você pressione BOOT; se o upload der certo sem isso, tudo
    bem. Se falhar com `Failed to connect to ESP32: No serial data received`, tente de novo e
    pressione BOOT assim que `Connecting...` aparecer.

7. Espere o upload terminar e confirme que deu certo: a saída termina com
   `Hash of data verified.` e `Hard resetting via RTS pin...`.

   ![Carregando o firmware no IDE 1.8.19.](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. Abra **Tools → Serial Monitor** e defina a velocidade em **115200** baud.
9. Pressione o botão **EN** (reset) do ESP32.

   ![Pressione o botão de reset (EN) do ESP32.](frames/press_esp32_reset.jpg)

10. Confirme que o ESP32 inicializa o novo firmware e pede os dados do sketch:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![O ESP32 inicializa o novo firmware.](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### Carregue os dados do sketch

1. **Feche o Serial Monitor.** Enquanto ele está aberto, ocupa a porta COM e o upload dos dados do
   sketch falha.
2. Abra **Sketch → Show Sketch Folder** e entre na pasta `data`.
3. Apague todos os arquivos `.yaml` **exceto** `config_mini_bdc_30p.yaml`. Mantenha `favicon.png` e
   `index.html`.
4. Renomeie `config_mini_bdc_30p.yaml` para `config.yaml`.

   ![Renomeie-o para config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. Execute **Tools → ESP32 Sketch Data Upload**.

   ![Tools → ESP32 Sketch Data Upload.](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. Quando a saída mostrar `Connecting....`, pressione e segure **BOOT** por 3 a 5 segundos.

   <div class="pair" markdown="1">
   ![A saída mostra Connecting….](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…pressione BOOT por 3–5 segundos agora.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. Confirme que o upload deu certo: a barra de status mostra **SPIFFS Image Uploaded** e a saída
   termina com `Hash of data verified.` e `Hard resetting via RTS pin...`.

   ![Upload dos dados do sketch bem-sucedido.](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "Se o upload dos dados do sketch falhar"
    - `Could not open COM3, the port doesn't exist`: feche o Serial Monitor, verifique o cabo USB e
      tente de novo.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: um nome de arquivo em `data` tem
      mais de 30 caracteres.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: placa errada selecionada no IDE.

    Veja mais no apêndice B.

8. Reabra **Tools → Serial Monitor**.
9. Pressione o botão **EN** (reset) do ESP32.
10. Confirme que o ESP32 carrega o `config.yaml` e entra no modo de configuração do WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![O ESP32 inicializa e carrega o config.yaml.](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## Configure o WiFi do robô

No modo de configuração (modo AP), o ESP32 cria seu próprio ponto de acesso, `KAIA.AI`. Conecte-se a
ele e use uma página web para informar ao robô o nome e a senha do seu WiFi e o endereço IP do seu
PC, onde roda o software ROS2.

1. O LED de atividade azul do ESP32 fica **aceso fixo** no modo AP.

   ![LED de atividade aceso fixo: modo AP.](yt:tKfVU1n5TjA@4:04)

   | LED de atividade | O que o robô está fazendo |
   |---|---|
   | Aceso fixo | Modo AP, esperando a configuração do WiFi |
   | Pisca lento, uma vez por segundo | Conectando ao seu WiFi |
   | Pisca muito lento, uma vez a cada 20 segundos | Conectado ao WiFi, conectando ao PC com ROS2 |
   | Pisca rápido | Conectado ao PC com ROS2 |

2. No PC, no PowerShell ou no `cmd.exe`, execute:

    ```
    ipconfig
    ```

3. Anote o **IPv4 Address** em **Wireless LAN adapter Wi-Fi** (`192.168.1.113` no vídeo), não o de
   um adaptador VMware ou outro adaptador virtual.

   ![Anote o IPv4 Address do adaptador Wi-Fi.](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. Conecte o PC à rede aberta **KAIA.AI**.

   ![Conecte-se à KAIA.AI.](yt:tKfVU1n5TjA@4:34)

5. Acesse `http://192.168.4.1` para abrir o **Kaia.ai Robot Configurator**.

   ![O Kaia.ai Robot Configurator.](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. Digite o nome do seu WiFi em **SSID 2.4GHz** e a senha em **WiFi Password**.
7. Digite o endereço IPv4 do PC, do passo 3, em **Local PC IPv4** e clique em **Connect**.

   ![Preencha o WiFi e o IP do PC e clique em Connect.](yt:tKfVU1n5TjA@5:06)

!!! warning "Só WiFi de 2.4 GHz"
    O ESP32 não funciona em 5 GHz. Se o seu roteador tem nomes de rede separados, digite o de
    2.4 GHz (`NETGEAR48`, não `NETGEAR48_5G`, no vídeo).

8. A página mostra **Connecting to WiFi...** com as configurações salvas (`dest_port 8888` é a porta
   que o robô usa para falar com o seu PC). O robô as salva em `/network.yaml`, reinicia e entra no
   seu WiFi:

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![O robô reiniciou e entrou no seu WiFi.](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. Verifique se o PC voltou a se conectar ao seu WiFi antes de continuar.

!!! note "Se o endereço IP do seu PC mudar"
    Por exemplo, depois de reiniciar o roteador, o robô entra no WiFi, mas não encontra o PC.
    Redefina as configurações de WiFi do robô (fim deste capítulo) e digite o novo endereço.

## Inicie o software do robô no PC

1. Verifique se o Docker Desktop está rodando.

   ![O Docker Desktop precisa estar rodando.](yt:tKfVU1n5TjA@5:30)

2. Verifique se o servidor X está rodando; ele mostra as janelas do software do robô (RViz) na sua
   área de trabalho. No vídeo é o VcXsrv, iniciado pelo XLaunch: defina **Display number** como `0`
   e clique em **Next** até **Finish**.

   ![No XLaunch, defina Display number como 0.](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. Abra o Windows PowerShell e inicie o contêiner do software do robô:

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![Inicie o contêiner kaiaai/kaiaai:iron.](yt:tKfVU1n5TjA@5:54)

   O prompt muda para algo como `root@6028bbee19de:/ros_ws#`: um shell Linux dentro do contêiner. O
   robô fala com o PC pela porta 8888/udp, daí o `dest_port 8888`.

!!! tip "Se o docker run falhar"
    - `error during connect: ... dockerDesktopLinuxEngine ...`: abra o Docker Desktop.
    - `Conflict. The container name "/makerspet" is already in use`: o contêiner da sua última
      sessão ainda está rodando. Execute `docker container stop makerspet` e tente de novo. Da
      próxima vez, saia de cada shell com `exit` em vez de fechar a janela.
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`: reinicie o PC.

## Inicialize o robô e teste os motores

1. Abra o Serial Monitor do Arduino para acompanhar as mensagens do robô.
2. Coloque o robô sobre um apoio, como uma caixa pequena, para que as rodas girem livremente.

   ![Rodas no ar.](yt:tKfVU1n5TjA@6:10)

3. Ligue a chave liga/desliga (**on**) e pressione **EN**. O robô entra no seu WiFi e tenta alcançar
   o PC (`Connecting to Micro-ROS agent 192.168.1.113 ...`). Se o WiFi falhar, pressione **EN** de
   novo.
4. No shell do contêiner, execute:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Execute o launch do robô físico.](yt:tKfVU1n5TjA@6:26)

5. O robô se conecta, e o Serial Monitor mostra o status periodicamente:

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![O robô informa seu status no Serial Monitor.](frames/telem_robot_status.jpg)

6. Agora o LED de atividade pisca rápido.

!!! tip "Leia a linha de status"
    `Telem` mostra a velocidade do LiDAR, a velocidade das rodas, a tensão das pilhas e o sinal do
    WiFi (RSSI). **O LiDAR RPM não pode ser zero.** Se continuar em `0.00`, verifique os fios do
    LiDAR e se o `config.yaml` corresponde ao seu LiDAR (LD14P por padrão).

!!! update "Desde a gravação do vídeo: antivírus"
    O antivírus pode bloquear a conexão do robô com o seu PC. Meu Avast começou a bloquear essas
    portas em dezembro de 2025. Se o robô entra no WiFi, mas nunca se conecta ao PC, tente
    desativar o antivírus.

!!! tip "Conectado ao WiFi, mas não ao PC?"
    Se `Connecting to Micro-ROS agent ...` se repetir sem `success`:

    - Verifique se o `physical.launch.py` está rodando no contêiner.
    - Verifique se o robô e o PC estão na mesma rede e se ela não impede que os dispositivos
      conversem entre si ("isolamento de clientes"), como costumam fazer as redes de cafés,
      restaurantes e universidades.
    - Verifique se o endereço IP do seu PC não mudou.
    - Verifique se o PC aceita conexões locais de entrada e se o antivírus não as está bloqueando
      (veja o quadro acima).

    Veja mais no apêndice B.

7. No Windows Terminal, pressione **Alt+Shift+-** para dividir a janela na horizontal e abrir um
   segundo painel do PowerShell.
8. Clique dentro dele e abra outro shell no contêiner em execução:

    ```
    docker exec -it makerspet bash
    ```

9. Execute o aplicativo de teleoperação:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![Um segundo shell no contêiner roda o teleop_keyboard.](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "Avançado: histórico de comandos"
    Em um shell do contêiner, pressione as setas **para cima** e **para baixo** para percorrer os
    comandos mais comuns do robô. Eles foram pré-carregados no histórico do bash quando a imagem
    Docker foi criada.

10. Com o painel da teleoperação selecionado, mova as rodas:
    - Pressione **w** várias vezes para acelerar para a frente até o máximo. Observe o RPM das rodas
      subir no Serial Monitor.
    - Pressione **x** várias vezes para desacelerar e dar ré.
    - Pressione **space** para parar e depois **d** para girar para a direita.
    - Pressione **space** para parar e depois **a** para girar para a esquerda.
    - Pressione **space** para parar.

    ![As rodas na velocidade máxima.](yt:tKfVU1n5TjA@7:12)

Se as duas rodas giram no sentido certo, os motores funcionam. Se uma roda não gira, gira no sentido
errado ou só funciona na velocidade máxima, veja o apêndice B.

## Verifique o LiDAR

1. Desligue a energia e desconecte o cabo USB.
2. Fixe de novo o LiDAR nos pilares do LiDAR com **parafusos M3 de cabeça abaulada**.

   ![Fixe o LiDAR de novo.](yt:tKfVU1n5TjA@7:48)

3. Clique dentro de um painel do PowerShell e pressione **Alt+Shift+-** para dividi-lo. Se um painel
   abrir no lugar errado, digite `exit` nele e tente de novo.
4. Abra outro shell do contêiner e inicie a visualização do LiDAR:

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Um terceiro shell abre o RViz.](yt:tKfVU1n5TjA@8:14)

   Uma janela vazia do RViz se abre.

5. Ligue o robô. Os pontos brancos no RViz são o que o LiDAR vê; a seta vermelha mostra para onde o
   robô está virado.

   ![Varredura do LiDAR ao vivo no RViz.](yt:tKfVU1n5TjA@8:41)

!!! warning "O RViz não abre?"
    `could not connect to display host.docker.internal:0.0` significa que o servidor X não está
    rodando. Inicie-o (display number 0) e execute o comando de novo.

!!! note
    Linhas ocasionais de `message(s) lost` e `RESULT_CRC_ERROR` são normais via WiFi. Para que sejam
    raras, dê ao robô um sinal de WiFi forte e mantenha a rede tranquila enquanto o robô roda: por
    exemplo, não faça streaming de vídeo em outro PC ou celular no mesmo WiFi.

## Desligue

1. Desligue o robô.
2. Pressione **Ctrl+C** em cada shell.
3. Digite `exit` em cada shell. Sair do shell do `docker run` encerra o contêiner, e o `--rm` o
   remove, para que o nome fique livre da próxima vez.

Em seguida, você vai mapear seu espaço e fazer o robô andar sozinho desviando dos obstáculos.

## Redefina as configurações de WiFi do robô

Para mudar a rede WiFi ou o endereço IP do seu PC:

1. Ligue o ESP32 (pelo USB ou pelas pilhas).
2. Pressione **EN** e, em até 1 segundo, pressione e segure **BOOT**. O LED pisca muito rápido.
3. Continue segurando até o LED ficar aceso fixo.
4. Solte **BOOT**. O ESP32 reinicia em modo AP; configure o WiFi de novo como acima.

<div class="pair" markdown="1">
![Pressione EN e depois segure BOOT.](yt:tKfVU1n5TjA@9:16)
![Solte BOOT: modo de configuração do WiFi.](yt:tKfVU1n5TjA@9:24)
</div>

Documentação completa e solução de problemas:
[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/) e apêndice B.
