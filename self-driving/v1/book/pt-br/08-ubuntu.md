# 8. Use um PC com Ubuntu

Vídeo (em inglês): [Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

Este capítulo repete os capítulos 2 e 3 em um PC com **Ubuntu 22.04**. As diferenças: você dá ao seu
usuário acesso às portas seriais, instala duas peças em Python de que o carregador do ESP32 precisa,
usa o Docker Engine em vez do Docker Desktop e compartilha seu display X11 com o contêiner em vez de
rodar um servidor X. Os passos iguais aos do Windows ficam curtos e remetem ao capítulo 3.

Reserve cerca de uma hora, mais o tempo de download da imagem Docker. Você precisa do robô montado,
de um cabo USB para o ESP32 e de uma rede WiFi de 2.4 GHz.

![Instalação do software e inicialização no Ubuntu 22.04.](yt:fHPyjVdTNg4@0:21)

## Instale o Arduino IDE 1.8.19

1. Em arduino.cc, clique em **Software**, role até **Legacy IDE (1.8.X)** e baixe o **Arduino IDE
   1.8.19** para **Linux 64 bits**. (**Just download** pula a doação.)

   ![Baixe o Legacy IDE 1.8.19 para Linux de 64 bits.](yt:fHPyjVdTNg4@0:38)

2. Abra um terminal: clique na grade **Apps**, digite `terminal`, clique com o botão direito no ícone
   do Terminal e escolha **Add to Favorites**.
3. Descompacte o arquivo (pressione **Tab** para completar os nomes de arquivo):

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![Descompactando o arquivo do Arduino.](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. Rode o script de instalação. Ele pede sua senha porque instala para todo o sistema:

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![O script de instalação termina com "done!".](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. Em **Apps**, adicione o **Arduino IDE** aos Favoritos e abra-o.

## Adicione a toolchain do ESP32

Igual ao capítulo 3.

1. Em **File → Preferences**, cole isto em **Additional Boards Manager URLs**:

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![Adicionando a URL de placas da Espressif.](yt:fHPyjVdTNg4@1:58)

2. Em **Tools → Board → Boards Manager**, defina **Type** como **Contributed**, encontre **esp32 by
   Espressif Systems**, selecione **2.0.17** e clique em **Install**.

   ![Instale o esp32 versão 2.0.17.](yt:fHPyjVdTNg4@2:12)

3. Selecione **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Escolha ESP32 Dev Module.](yt:fHPyjVdTNg4@2:25)

!!! update "Desde a gravação do vídeo"
    Fique no pacote de placas ESP32 **2.0.17**. Na 2.0.15, a HardwareSerial está quebrada: o firmware
    compila, mas o LiDAR não retorna dados. A 3.x removeu `ledcAttachPin`/`ledcSetup`, de que o
    firmware precisa.

## Dê a si mesmo acesso às portas seriais e instale o pyserial

No Ubuntu, só membros do grupo `dialout` podem abrir portas seriais, e o carregador do ESP32
(`esptool.py`) precisa de dois ajustes no Python.

1. Adicione seu usuário ao `dialout` (no vídeo, `YOUR_USERNAME` é `ilia`):

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. **Reinicie o PC** para que a participação no grupo tenha efeito.

3. Instale o pip e a biblioteca serial do Python:

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![pyserial instalado.](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   Ignore o aviso de que `pyserial-miniterm` e `pyserial-ports` não estão no seu PATH; o Arduino IDE
   não os usa.

!!! tip "O upload falha com \"No module named 'serial'\""
    Sem o pyserial, o upload termina com `ModuleNotFoundError: No module named 'serial'` e
    `Error compiling for board ESP32 Dev Module.` Rode os dois comandos acima e carregue de novo.

## Baixe o firmware e copie-o para o sketchbook

1. Em [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware), clique em **Releases**,
   expanda **Assets** abaixo da release mais recente e baixe **Source code (tar.gz)**.

   ![Baixe a release mais recente do firmware.](yt:fHPyjVdTNg4@3:21)

2. Descompacte-o e copie seu conteúdo para o seu sketchbook, `~/Arduino`. O vídeo usa a release
   0.8.4; use o número de versão do seu arquivo:

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   O `ls` deve listar `kaiaai-esp32` (o sketch), `libraries`, `LICENSE`, `README.md` e `tools`.
   `tools` contém o plugin **ESP32FS** para o **ESP32 Sketch Data Upload**, então, diferente do
   Windows, você não instala um plugin SPIFFS separado.

3. As ferramentas de upload do ESP32 chamam `python`, mas o Ubuntu 22.04 só tem `python3`. Crie um
   link entre eles:

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![Firmware copiado e link do python criado.](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    `ln: failed to create symbolic link '/usr/bin/python': File exists` significa que o link já
    existe (por exemplo, do `python-is-python3`); pule este passo.

## Carregue o firmware

1. Reinicie o Arduino IDE para que ele reconheça as novas bibliotecas e o ESP32FS.
2. Abra `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino` (**File → Open**).
3. **Antes** de conectar o robô, anote as portas em **Tools → Port**. No meu PC só existe
   `/dev/ttyS0`, uma porta serial embutida.

   ![Antes de conectar, só /dev/ttyS0 aparece na lista.](yt:fHPyjVdTNg4@4:23)

4. Conecte o ESP32 com a chave liga/desliga do robô em **OFF**.
5. Em **Tools → Port**, selecione a nova porta, geralmente `/dev/ttyUSB0`.

   ![Selecione /dev/ttyUSB0.](yt:fHPyjVdTNg4@4:39)

    !!! tip
        Ou rode `ls /dev/ttyUSB*` antes e depois de conectar; a nova entrada é o seu robô.

6. Clique em **Upload**. Quando a saída mostrar `Connecting....`, segure o **BOOT** por 3–5 segundos.

   ![Segure o BOOT por 3–5 segundos enquanto o IDE se conecta.](yt:fHPyjVdTNg4@4:50)

## Carregue os dados de configuração

A pasta `data` do sketch guarda arquivos YAML que descrevem os pinos do ESP32 da placa e as
propriedades do robô (base e diâmetro das rodas, distância entre as rodas, tipo de motor, pulsos do
encoder e mais).

1. Pressione **Ctrl+K** (**Sketch → Show Sketch Folder**) e abra a pasta `data`.
2. Mantenha o arquivo YAML da sua placa e do seu robô e apague os outros arquivos `config*.yaml`. Para
   o BLD-120MM-PACK (corpo Mini, placa BDC-30P), mantenha `config_mini_bdc_30p.yaml`.

   ![Mantenha config_mini_bdc_30p.yaml.](yt:fHPyjVdTNg4@5:12)

3. Renomeie-o para `config.yaml`.

   ![Renomeie-o para config.yaml.](yt:fHPyjVdTNg4@5:22)

4. Desconecte o ESP32 e conecte-o de novo.
5. Escolha **Tools → ESP32 Sketch Data Upload** e segure o **BOOT** por 3–5 segundos enquanto ele se
   conecta.

   ![Tools → ESP32 Sketch Data Upload.](yt:fHPyjVdTNg4@5:41)

6. Quando terminar, desconecte e reconecte o ESP32.

!!! update "O upload SPIFFS falha no Ubuntu"
    O plugin SPIFFS do Ubuntu às vezes gera a imagem (`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`)
    e depois imprime `SPIFFS Upload failed!` sem tentar o upload. Se isso acontecer, carregue os dados
    uma vez a partir de um PC com Windows (capítulo 3) e depois continue usando o Ubuntu.

## Configure o WiFi do robô

1. Abra **Tools → Serial Monitor** a **115200** baud. Você deve ver a versão do firmware,
   `SPIFFS mounted successfully`, `/config.yaml found; loaded OK` e
   `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`.
2. Copie o endereço IP do seu PC (atenção ao `I` maiúsculo):

    ```bash
    hostname -I
    ```

   ![Configuração do WiFi pronta (em cima); o endereço IP do PC (embaixo).](yt:fHPyjVdTNg4@6:21)

    !!! note
        Se ele imprimir vários endereços (um pode ser do Docker), use o da sua rede doméstica, como
        `192.168.1.x`.

3. Conecte seu PC à rede WiFi **KAIA.AI**.
4. Acesse `http://192.168.4.1`, digite o **SSID 2.4GHz** e a **WiFi Password** da sua rede de
   2.4 GHz, cole o IP do seu PC em **Local PC IPv4** e clique em **Connect**.

   ![A página Kaia.ai Robot Configurator.](yt:fHPyjVdTNg4@6:51)

5. Reconecte seu PC à sua rede WiFi local.
6. No Serial Monitor, o robô imprime `Connecting to WiFi ...`; se ficar travado, pressione **EN**
   (reset). Depois de conectado, ele carrega `/network.yaml`, imprime o modelo da placa e do LiDAR e
   repete `Connecting to Micro-ROS agent 192.168.1.139 ...` com o IP do seu PC. Isso é esperado: o
   ROS2 ainda não está rodando.

   ![O robô entra na sua rede WiFi.](yt:fHPyjVdTNg4@7:28)

## Instale o Docker Engine

1. Abra a página [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/)
   do Docker.
2. Em **Install using the apt repository**, copie o passo 1 (*Set up Docker's apt repository*) e
   rode-o no terminal. Copie-o da página do Docker, porque eles o atualizam.

   ![Copie o passo 1 da página do Docker.](yt:fHPyjVdTNg4@7:51)

3. Rode o passo 2 (*Install the Docker packages*). Na época do vídeo, era:

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![Instalando os pacotes do Docker.](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. Teste; você deve ver **Hello from Docker!**:

    ```bash
    sudo docker run hello-world
    ```

   ![Docker instalado.](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    Todo comando `docker` aqui começa com `sudo`. Para dispensá-lo, veja os
    [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/) do Docker.

## Baixe a imagem do software do robô

1. Deixe [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) aberto em **Launch ROS2/Kaia.ai
   (Docker only)**; as linhas `# Ubuntu` de lá são os comandos abaixo.
2. Baixe a imagem (vários gigabytes):

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![Baixando kaiaai/kaiaai:iron.](yt:fHPyjVdTNg4@8:54)

## Instale o Terminator

O **Terminator** divide uma janela nos três ou quatro shells de que você vai precisar.

1. Instale-o:

    ```bash
    sudo apt install terminator
    ```

   ![Instalando o Terminator.](yt:fHPyjVdTNg4@9:13)

2. Adicione o **Terminator** aos Favoritos e abra-o.
3. Pressione **Ctrl+Shift+O** (ou clique com o botão direito, **Split Horizontally**) para dividi-lo
   em dois painéis.

   ![Ctrl+Shift+O divide a janela.](yt:fHPyjVdTNg4@9:37)

## Inicie o software do robô

1. No painel **de cima**, inicie o contêiner (a versão Ubuntu do `docker run` do capítulo 3):

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   Em comparação com o Windows:

   - `-v ~/maps:/root/maps` guarda os mapas em `~/maps` em vez de `c:\maps`.
   - `-p 8888:8888/udp` é a porta do agente micro-ROS do robô; `-p 4430:4430/tcp` é a mesma porta
     extra do Windows.
   - `-e DISPLAY`, `-e QT_X11_NO_MITSHM=1` e os volumes `/tmp/.X11-unix` e `${XAUTHORITY}` permitem
     que o RViz desenhe na sua área de trabalho, então nenhum servidor X é necessário.

2. No painel **de baixo**, abra um segundo shell no contêiner:

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![Os dois painéis no prompt do contêiner, root@...:/ros_ws#.](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## Inicialize o robô

Daqui em diante, tudo funciona como no capítulo 3.

1. No painel de cima, inicie a inicialização:

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![O agente micro-ROS inicia na porta 8888.](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. Desconecte o cabo USB, monte o LiDAR se você o removeu e ligue o robô (**ON**).

3. O robô se conecta, o painel de cima imprime a telemetria e o LiDAR gira.

   ![O LiDAR gira assim que o robô se conecta.](yt:fHPyjVdTNg4@10:41)

    !!! note
        Linhas ocasionais de `1 message(s) lost` e `RESULT_CRC_ERROR` são pacotes WiFi perdidos e não
        causam problema. Se rolarem sem parar ou o RViz travar, veja "Erros de CRC frequentes" no
        apêndice B.

4. No painel de baixo, inicie a teleoperação pelo teclado:

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   **w** anda para a frente, **x** dá ré, **a** e **d** viram para a esquerda e para a direita,
   **espaço** para.

   ![Teleoperação no painel de baixo.](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## Visualize o robô

1. Clique com o botão direito no painel de cima, escolha **Split Horizontally** e abra outro shell
   no contêiner:

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. Inicie a visualização:

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Três painéis: inicialização, monitor e teleoperação.](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. O RViz mostra a varredura do LiDAR e uma seta vermelha de direção. Dirija pelo painel de
   teleoperação e veja a varredura se mover.

   ![O RViz enquanto você dirige com d, a e espaço.](yt:fHPyjVdTNg4@11:44)

## Desligue

1. Feche o RViz.
2. Pressione **Ctrl+C** em cada painel.
3. Digite `exit` no painel de cima. O `--rm` remove o contêiner e encerra os outros shells. Feche o
   Terminator.

   ![Ctrl+C em cada painel e depois exit no painel de cima.](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

Da próxima vez, basta iniciar o contêiner, rodar `physical.launch.py` e ligar o robô. Nos capítulos
seguintes, use o `sudo docker run` deste capítulo onde eles mostram o do Windows.

!!! tip "Mapeamento no Ubuntu"
    Os mapas salvos em `/root/maps` no contêiner vão parar em `~/maps` no seu PC. Para a simulação,
    remova `-p 4430:4430/tcp`:

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## Alternativas

**ROS2 sem Docker.** No Ubuntu 22.04, instale o ROS2 Iron e os pacotes Kaia.ai com dois scripts de
[github.com/kaiaai/install](https://github.com/kaiaai/install). Rode-os com o seu usuário normal;
eles pedem sua senha quando precisam de `sudo`:

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

Onde este capítulo roda `sudo docker exec -it makerspet bash`, abra um terminal comum em vez disso.

**ROS2 Jazzy.** A imagem Jazzy, `kaiaai/kaiaai:jazzy`, é iniciada no Linux com `start_jazzy.sh`:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

Sem Docker, no Ubuntu 24.04:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "Imagem Jazzy: adicione --ipc=host sempre que usar --net=host"
    A imagem Jazzy passa as mensagens do ROS2 por memória compartilhada, e o `start_jazzy.sh` usa
    `--net=host`. No seu próprio `docker run` com `--net=host`, adicione `--ipc=host`. Sem isso, os
    nós ROS2 fora do contêiner (no seu PC ou em outro contêiner `--net=host`) veem os tópicos dele,
    mas não recebem nenhuma mensagem. Os nós dentro do contêiner, e o robô, funcionam de qualquer
    jeito.

**Raspberry Pi e outras placas ARM64.** A imagem Docker é só x86-64. Instale o Ubuntu 22.04 no Pi e
rode os dois scripts Iron acima (ou siga as instruções oficiais .deb do ROS2 Iron para Ubuntu). Para
o Jazzy, use o Ubuntu 24.04 e os dois scripts Jazzy.

**Ubuntu em uma máquina virtual no Windows.** Se o WSL2 não funcionar, você pode seguir este
capítulo em uma VM com Ubuntu 22.04. Não recomendo: na minha experiência, a VM deixa o ROS2 lento.
Você também pode carregar o firmware pelo Windows (capítulo 3) e rodar só o ROS2 na VM.
