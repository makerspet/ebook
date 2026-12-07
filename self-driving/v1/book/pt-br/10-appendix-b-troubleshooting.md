# Apêndice B. Solução de problemas e perguntas frequentes

Os problemas mais comuns, por sintoma. A versão mais recente está em
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Procure pistas em dois lugares:

- **No ESP32.** Conecte-o via USB, abra o Serial Monitor do Arduino a 115200 baud e pressione EN
  (reset). O firmware imprime sua configuração, o andamento da conexão e a telemetria (veja B.9).
- **No ROS2.** Leia a saída no shell em que você o iniciou.

## B.1 Onde conseguir ajuda

Se este apêndice não cobrir o seu problema, pergunte:

- No fórum de suporte: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions).
- No [servidor do Discord da Maker's Pet](https://discord.gg/3y2JKz5T25).

Inclua a saída do Serial Monitor, a saída completa do ROS2, o comando `docker run` exato, o sistema
(Windows com WSL, Ubuntu, uma máquina virtual) e fotos da fiação. Para problemas de navegação,
acrescente uma gravação de tela do RViz e do terminal e um vídeo do robô feito com o celular.

## B.2 Alimentação e pilhas

### Pilhas conectadas, mas sem energia

- Verifique a chave liga/desliga (ON/OFF) da placa.
- Verifique se os fios das pilhas estão nos bornes com parafuso corretos e fazem bom contato. Meça a
  tensão nos bornes de alimentação da placa.
- Verifique a polaridade. **A polaridade invertida queima a placa.**
- Mexa as pilhas no suporte. Meça cada pilha e a tensão nos terminais do suporte.
- Verifique se o LED de alimentação do ESP32 acende com a chave em ON.

### Posso usar baterias Li-Ion 18650 em vez de 6×AA?

A placa BDC-30P foi projetada para pilhas alcalinas e **não tem proteção na placa** para células
recarregáveis. Se mesmo assim você for usá-las, a base de 120 mm comporta um suporte de baterias
18650 para 2 células:

- Use células **protegidas** em série (contra curto-circuito, sobrecorrente, sobrecarga, descarga
  excessiva etc.).
- Retire as células para carregá-las no seu próprio carregador.
- O robô consome até cerca de 3 A contínuos e cerca de 5 A de pico; o consumo típico é bem menor
  (veja [Consumo de energia](#power-consumption)).

Monte os pilares traseiros nos furos extras externos da base, fixe o batente do suporte de baterias
atrás da bateria com dois parafusos escareados M3 e use o aro do LiDAR mais largo, que corresponde às
posições dos pilares traseiros.

!!! warning
    O uso de baterias recarregáveis é por sua conta e risco.

!!! tip
    Se o suporte 18650 bater nos pilares do LiDAR, confira a montagem com a foto da modificação 18650
    no capítulo 1: os pilares traseiros vão nos furos extras externos da base.

### Qual tensão de bateria aciona os motores? (Vbat, Vmot, JP2)

A placa **eleva** a tensão da bateria (Vbat) até a tensão dos motores (Vmot), com cerca de 2 V de
margem:

- Para Vmot de 12 V (JP2 fechado, o padrão), a Vbat deve ficar em cerca de 6–10 V. Uma LiPo 3S
  (11.1 V) não vai funcionar de forma confiável; use um pack 2S (cerca de 7.4 V).
- Para Vmot de 24 V (JP2 aberto), a Vbat pode ficar em cerca de 6–21 V.

O JP2 seleciona a saída Vmot; ele não passa a tensão bruta da bateria para os motores.

### Consumo de energia {: #power-consumption }

Medido com uma bateria de 9 V, o ESP32 conectado ao PC com ROS2 via WiFi (USB desconectado), um
LiDAR LDROBOT LD14P funcionando e dois motores N20 de 12 V, firmware 0.8.0-iron:

| Condição | Corrente da bateria |
|---|---|
| Os dois motores desligados | cerca de 240 mA |
| Os dois motores no máximo, girando livres | cerca de 430–450 mA |

## B.3 Motores e encoders

### Um motor não gira ou se comporta de forma estranha

Comece pela mecânica e pela fiação:

- Garanta que a aba do pilar da placa não encoste em um motor (veja a figura). Um motor travado pode
  queimar.
- Verifique se a chave está em ON e se as pilhas estão conectadas e novas.
- **Confira duas vezes as conexões dos motores**, o problema mais comum:
    - A carcaça do conector do motor pode deslizar para cima e sair dos pinos. Empurre-a de volta até
      o fim.
    - Garanta que os fios do motor vão para os bornes com parafuso corretos.
    - Um fio do borne com parafuso pode se soltar ou não fazer contato. Siga o capítulo 1 para fazer
      conexões confiáveis.
- Verifique o LED verde de cada motor. Apagado significa que o encoder está sem alimentação:
  verifique as pilhas, a chave e as conexões do cabo nas duas pontas.
- Mantenha sujeira fora da caixa de redução; ela pode travar as engrenagens e queimar o motor.
- Não aperte demais os parafusos do motor. Plástico empenado (incluindo a base) pode prender as
  engrenagens ou o disco do encoder e queimar o motor.
- Gire o ímã com cuidado para girar o eixo interno do motor. Ele deve girar livre; se não girar, o motor ou a caixa de redução pode estar travado.
- Sensores do encoder entortados podem encostar na roda do encoder. Desentorte-os e verifique se o
  ímã gira livre.

![A aba do pilar não pode encostar no motor, como acontece aqui.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

Depois teste: inicie a teleoperação no ROS2 e pressione **W** para girar os motores para a frente.

### Um motor não se mexe de jeito nenhum

- Verifique se há cabos bloqueando o ímã do encoder.
- Verifique se nenhum motor está travado mecanicamente.
- Verifique se os fios M1 e M2 estão bem conectados à placa.
- Verifique se as pilhas estão novas.

### Um motor funciona e o outro não

Troque os dois motores de lugar (veja o capítulo 1). Se o problema acompanhar o motor, a falha está
no motor ou no seu cabo; se ficar do mesmo lado, verifique as conexões da placa desse lado.

### Um motor gira na velocidade máxima em um sentido, não importa o comando

Para a frente, para trás e parar dão o mesmo resultado.

- Troque entre si os fios ENCA e ENCB do encoder desse motor.
- Verifique se os dois fios do encoder estão bem conectados.

### Um motor só gira na velocidade máxima, mas muda de sentido

Provavelmente um fio do encoder está com mau contato, na placa ou no motor.

### Os dois motores giram a uma velocidade fixa e apertar uma tecla várias vezes não muda nada

Geralmente é a fiação dos motores. Tente trocar M+ e M− e/ou ENCA e ENCB
([fórum #63](https://github.com/makerspet/support/discussions/63)).

### Um motor gira no sentido errado, mas fora isso responde corretamente

Troque entre si os fios ENCA e ENCB do motor e depois os fios M1 e M2 dele.

### Um motor gira de forma irregular

- Verifique se há conexões de fios instáveis.
- Com motores de terceiros (não da Maker's Pet), pode ser preciso ajustar os coeficientes PID do
  motor no `config.yaml`.

### O motor muda de velocidade de repente

Verifique as soldas na placa do encoder do motor e ressolde os componentes soltos.

![Um sensor Hall mal soldado na placa do encoder do N20.](yt:jNF1pKFe9b8@0:02)

### Um motor gira na velocidade máxima ao ligar, antes de o WiFi conectar

Alguns GPIOs do ESP32 ligados ao driver dos motores flutuam ou ficam em HIGH durante o boot ou o
reset, girando um motor na velocidade máxima até o firmware assumir o controle. Não é falha de
fiação. Coloque esses pinos em LOW com `digitalWrite(pin, LOW);` logo no início do `setup()`.

### Meu motor não gira, não muda de velocidade ou não para (driver de motor externo)

Com uma placa de driver de motor separada, o firmware aplica PWM nas entradas IN1/IN2 do driver.
TB6612FNG, DRV8871, DRV8833, DRV8835 e L298N funcionam. Duas coisas são obrigatórias:

1. **Mantenha os pinos de habilitação do driver em HIGH**, ou o motor não vai se mexer. Em um
   TB6612FNG, ligue PWMA, PWMB e STBY em nível alto; em um L298N, ENA e ENB (com os jumpers da placa
   ou em 5 V). Ligue-os em nível alto pela fiação ou adicione `digitalWrite(PWMA, HIGH);` (e assim
   por diante) no começo do `setup()`.
2. **Defina o tipo de driver no `config.yaml`** (`IN1_IN2` para esses drivers) e mapeie os GPIOs
   de cada motor. Se uma roda girar no sentido errado ou não parar, troque entre si `in1`/`in2`
   desse motor, ou `a`/`b` do encoder dele.

Veja o [exemplo completo com o TB6612FNG](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/),
o esquema abaixo ([fórum #24](https://github.com/makerspet/support/discussions/24)) e a
[referência do arquivo de configuração](https://blog.kaia.ai/kaiaai-configuration-file). Escolha
quaisquer GPIOs dentro das limitações do ESP32
([ESP32](https://makerspet.com/blog/esp32-gpio-limitations/),
[ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/)).
Um L298N ligado desse jeito funciona com o firmware e o `config.yaml` sem modificações
([fórum #77](https://github.com/makerspet/support/discussions/77)).

![Ligação do TB6612FNG a um ESP32 de 30 pinos; os números de GPIO são um exemplo. Do fórum #24.](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### Usando um motor BLDC com controlador embutido (tipo ESC, saída FG)

Os motores BLDC de cinco fios "tipo ESC" têm driver embutido, então não é preciso um ESC externo. No
`config.yaml`, defina `motor.driver.type: PWM_CW` e `motor.encoder.type: FG` e depois mapeie os
GPIOs FG, PWM e CW de cada lado.

- O FG informa só a velocidade, não o sentido; o sentido segue a entrada CW/CCW.
- O PID precisa de cerca de 1000 PPR. Um sinal FG com PPR baixo deixa o controle em baixa velocidade
  instável.

!!! warning
    As entradas PWM e CW de um motor BLDC podem ter pull-up interno para 12 V ou 24 V, o que danifica
    o ESP32. Use um conversor de nível lógico.

### Posso usar uma IMU (BNO055, MPU6050) em vez dos encoders das rodas?

Não. Não há suporte embutido para IMU, e o PID dos motores precisa dos encoders para controlar a
RPM. Você pode mapear e navegar sem odometria (uma opção no `navigation.yaml`), mas não sem
encoders. Transmitir dados da IMU é possível, mas não é trivial: o link WiFi/UDP perde parte dos
pacotes de IMU de alta taxa.

## B.4 Arduino IDE: compilação e upload

### A compilação falha com "This code runs on ESP32"

```
aiaai-esp32:16:4: error: #error This code runs on ESP32
   #error This code runs on ESP32
    ^~~~~
In file included from /home/ilia/Arduino/kaiaai-esp32/kaiaai-esp32.ino:19:0:
robot_config.h:16:10: fatal error: SPIFFS.h: No such file or directory
 #include <SPIFFS.h>
          ^~~~~~~~~~
compilation terminated.
exit status 1
#error This code runs on ESP32
```

Selecione sua placa em **Tools → Board → ESP32 Arduino** (geralmente ESP32 Dev Module). Se ESP32
Arduino não aparecer na lista, adicione o pacote de placas ESP32 da Espressif (capítulos 2 e 8).

### Qual versão do pacote de placas ESP32 devo usar?

Use a **2.0.17**.

- Não a 2.0.15: a HardwareSerial dela está quebrada, então o LiDAR não retorna dados. Use a 2.0.16
  ou mais nova.
- Não a 3.x: ela removeu `ledcAttachPin` e `ledcSetup`, então o firmware não compila.

### "use of deleted function MotorController()" ou "ledcAttachPin was not declared"

O Library Manager do Arduino IDE 2.x pode substituir silenciosamente as bibliotecas MotorController
e PID do firmware por outras com o mesmo nome. Copie de volta as bibliotecas do firmware para a sua
pasta de bibliotecas do Arduino e renomeie-as (por exemplo, `MotorController_kaia`).

As linhas `#include` do sketch não precisam mudar: o Arduino encontra as bibliotecas pelos arquivos
de cabeçalho, não pelos nomes das pastas. Outra opção é reinstalar o Arduino IDE do zero e não
instalar nenhuma biblioteca de terceiros; use só as que vêm com o firmware.

### O upload falha com "Failed to connect to ESP32: No serial data received"

O upload para em `Connecting......`:

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

Tente de novo e, assim que aparecer `Connecting...`, segure o botão **BOOT** do ESP32 por 3–5
segundos e solte. O mesmo vale para o upload dos dados do sketch (SPIFFS). Algumas placas nem
precisam do BOOT.

### O upload falha no Ubuntu: "No module named 'serial'"

```
Traceback (most recent call last):
  File "/home/ilia/.arduino15/packages/esp32/tools/esptool_py/4.5.1/esptool.py", line 31, in <module>
    import esptool
  ...
  File "/home/ilia/.arduino15/packages/esp32/tools/esptool_py/4.5.1/esptool/loader.py", line 30, in <module>
    import serial
ModuleNotFoundError: No module named 'serial'
exit status 1
Error compiling for board ESP32 Dev Module.
```

Instale o pyserial (capítulo 8):

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### O Arduino IDE não detecta a porta COM do ESP32

- Garanta que o ESP32 está alimentado e que o LED de alimentação dele está aceso.
- Tente outro cabo USB. Alguns são **só de carga**, sem os fios de dados.
- O chip USB-serial do ESP32 pode falhar. Teste o ESP32 em outro PC e outro ESP32 no seu.

### O upload SPIFFS falha: "No port specified" ou "Could not open COM3"

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

Reinicie o Arduino IDE e tente de novo.

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- **Feche o Serial Monitor**, a causa mais comum; ele ocupa a porta.
- Garanta que o ESP32 está conectado e que a porta serial USB dele funciona.
- Tente outro PC ou outro ESP32.

### O upload SPIFFS falha: "SPIFFS_write error(-10010)"

```
SPIFFS_write error(-10010): unknown
error adding file!
```

Um nome de arquivo na pasta `data` do sketch é longo demais. Use nomes com no máximo 30 caracteres.

### O upload SPIFFS falha: "This chip is ESP32-S3 not ESP32"

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

Selecione a placa correta no Arduino IDE.

### O comando de upload SPIFFS não aparece no Arduino IDE 2.x

O Arduino IDE 2.x precisa de um plugin de upload SPIFFS separado (capítulo 2): copie tudo o que está
dentro da pasta `.arduinoIDE` do plugin para `C:\Users\<your user name>\.arduinoIDE\plugins\` e
reinicie o IDE. Se o comando ainda não aparecer, instale o Arduino IDE 1.8.19 com o plugin SPIFFS
dele ao lado do 2.x ([fórum #87](https://github.com/makerspet/support/discussions/87)).

### O upload SPIFFS falha no Ubuntu sem motivo

O plugin gera a imagem, parece não tentar o upload e falha:

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

Em vez disso, carregue os dados do sketch a partir de um PC com Windows. Uma pessoa que montou o kit
viu isso todas as vezes com o Arduino IDE 1.8.19 no Ubuntu 24.04; o Arduino IDE 2.x no Windows
funcionou ([fórum #70](https://github.com/makerspet/support/discussions/70)).

### O Serial Monitor mostra caracteres sem sentido

- Configure o Serial Monitor para 115200 baud.
- Pressione o botão EN (reset) do ESP32. Caracteres sem sentido costumam aparecer logo depois de um
  upload do firmware.

### Quais placas ESP32 são suportadas?

ESP32, ESP32-S3 e ESP32-E. Cada uma tem um arquivo de configuração correspondente na
[pasta data](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data) do firmware. A placa do
kit usa o [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
padrão.

!!! warning
    Uma configuração de ESP32-S3 em um ESP32 comum (ou o contrário) pode fazer a placa iniciar sempre
    no modo de configuração do WiFi (modo AP): as configurações usam um GPIO diferente para o botão de
    reset, então o botão parece estar pressionado o tempo todo.

## B.5 WiFi e conexão com o PC com ROS2

### O que o LED de atividade do ESP32 indica

| LED | Significado |
|---|---|
| Aceso fixo | Modo AP: o ESP32 cria seu próprio ponto de acesso WiFi `KAIA.AI` para a configuração |
| Pisca lento, uma vez por segundo | Conectando ao seu WiFi |
| Pisca muito lento, uma vez a cada 20 segundos | Conectado ao WiFi, conectando ao PC com ROS2 |
| Pisca rápido | Conectado ao PC com ROS2 |

### Como redefinir a configuração do WiFi

Para digitar de novo o nome e a senha do seu WiFi ou o endereço IP do seu PC:

1. Ligue o ESP32 (pelo USB ou pela bateria).
2. Pressione o botão de reset (EN) do ESP32.
3. Em até um segundo, pressione e segure o BOOT. O LED pisca muito rápido.
4. Continue segurando o BOOT até o LED ficar aceso fixo.
5. Solte o BOOT. O ESP32 reinicia no modo AP (configuração do WiFi).
6. Conecte seu celular ou PC ao WiFi `KAIA.AI`, abra `http://192.168.4.1`, digite suas
   configurações e clique em **Connect**. O Connect salva as configurações e reinicia o ESP32; não há
   botão Save.

!!! tip
    Enquanto estiver conectado ao `KAIA.AI`, você pode conferir o que o ESP32 guardou em
    `http://192.168.4.1/network.yaml` (configurações do WiFi) e `http://192.168.4.1/config.yaml`
    (configuração da placa) ([fórum #93](https://github.com/makerspet/support/discussions/93)).

### O ESP32 não se conecta ao WiFi

- Confira o nome e a senha do WiFi que você digitou.
- Seu WiFi precisa ser de **2.4 GHz**; o ESP32 não suporta 5 GHz.
- Pressione o botão de reset (EN) do ESP32. Isso costuma ajudar se o WiFi estiver configurado
  corretamente.
- Garanta que você carregou o `config.yaml` correto para a sua placa (veja o próximo item).
- Redefina a configuração do WiFi (acima) e digite suas configurações de novo.

### O ESP32 sempre inicia a configuração do WiFi: "BOOT button pressed"

O ESP32 nunca entra no seu WiFi. Em vez disso, toda vez que ele inicia, o Serial Monitor mostra o
botão BOOT como pressionado e o ESP32 cria o ponto de acesso `KAIA.AI` de configuração, mesmo sem
você tocar no botão:

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

O botão BOOT quase certamente está bom. Os dados do sketch têm o `config.yaml` errado para a sua
placa. As placas que o firmware suporta usam pinos GPIO diferentes para o botão BOOT. Uma
configuração escrita para outra placa aponta para um pino que a sua placa não usa, e o firmware lê
esse pino como um botão pressionado.

Para corrigir, carregue como dados do sketch a configuração que corresponde à sua placa (capítulo
3). Para a placa controladora BDC-30P da Maker's Pet do kit, com o módulo Maker's Pet ESP32-E de 30
pinos, é o [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
padrão.

### O ESP32 se conecta ao WiFi, mas não ao PC com ROS2

O Serial Monitor fica imprimindo `Connecting to Micro-ROS agent ...` sem `success`.

- Garanta que o contêiner `kaiaai/kaiaai:iron` está rodando e que dentro dele você iniciou
  `ros2 launch kaiaai_bringup physical.launch.py`.
- Garanta que o robô e o PC estão na mesma rede WiFi local.
- O WiFi de cafés, restaurantes e universidades costuma impedir que os dispositivos conversem entre
  si ("isolamento de clientes"). Teste com o ponto de acesso do celular
  ([fórum #69](https://github.com/makerspet/support/discussions/69)).
- Garanta que o firewall do seu PC aceita conexões locais de entrada.
- Tente desativar seu antivírus. (O Avast começou a bloquear essas portas em dezembro de 2025.)
- Verifique se o endereço IP do seu PC mudou. Se mudou, redefina a configuração do WiFi e digite o
  novo endereço.

- Como último recurso, vincule as portas publicadas ao endereço IPv4 do seu PC no comando
  `docker run`. Isso resolveu para um usuário de Windows que conseguia fazer ping no robô
  ([fórum #93](https://github.com/makerspet/support/discussions/93)):

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### Erros de CRC frequentes ou "message(s) lost"

Linhas frequentes de `RESULT_CRC_ERROR` e `N message(s) lost` na saída do ROS2 (e travamentos com
"queue full" no RViz) quase sempre significam pacotes WiFi perdidos, não um defeito do LiDAR.

- Mantenha o robô e o PC perto do roteador WiFi.
- Use uma rede de 2.4 GHz dedicada e evite uso pesado do WiFi enquanto o robô funciona: streaming
  de vídeo, downloads grandes, sincronização com a nuvem (o OneDrive, por exemplo).
- Verifique se o PC não está sem CPU ou memória livre e se a bateria não está fraca.
- Deixe a antena da placa do ESP32 a alguns centímetros de distância de cobre e de outras placas,
  acima e abaixo, com a ponta da antena/USB virada para fora. Não coloque o ESP32 espremido entre o
  LiDAR e a placa principal. Prefira um módulo cuja antena fique para fora da borda da placa.
- Se acontecer em um só robô, teste um ESP32 que você sabe que funciona. Alguns módulos transmitem
  mal ([fórum #47](https://github.com/makerspet/support/discussions/47)).

### Erros do micro-ROS no Serial Monitor

```
rmw_uros_sync_session() error 1
OK
UTC time Thu Jan  1 00:00:06 1970
rclc_node_init_default(pet) error 1
addROSParams() error 1
...
rclc_executor_spin_some() error 1
rcl_publish(telem_msg) error 300
rclc_executor_spin_some() error 1
...
```

Pressione o botão de reset (EN) do ESP32.

## B.6 Docker e ROS2 no PC

### `docker run` ou `docker pull` falha: "error during connect"

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

O Docker Engine não está rodando. Inicie o Docker Desktop e tente de novo.

### `docker run` falha: "Ports are not available"

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

Reinicie seu PC com Windows.

### `docker run` falha: o nome de contêiner "/makerspet" já está em uso

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

Um contêiner `makerspet` da última vez ainda está rodando. Pare-o e rode o `docker run` de novo:

```
docker container stop makerspet
```

Para evitar isso, saia de todos os shells do contêiner ao terminar, em vez de só fechar a janela do
PowerShell.

### O RViz ou outra interface gráfica não abre: "could not connect to display"

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

No Windows, inicie o servidor X antes de abrir qualquer interface gráfica. No Ubuntu, verifique se
você usou o comando `docker run` do Ubuntu (capítulo 8), não o do Windows.

### Não consigo fazer o X11 funcionar: veja as interfaces gráficas por VNC

Use VNC (por exemplo, em vez do XQuartz em um Mac); o TigerVNC e o Xfce estão na imagem. Inicie o
contêiner e o servidor VNC e depois aponte um visualizador VNC para `localhost:5901`:

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### Um comando ROS2 não termina nem depois de Ctrl-C

Em outra janela Bash no contêiner, liste os processos com `ps -al` e encerre com `kill` os processos
`ros2` e `python3` travados pelo PID (aqui, 334 e 272):

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### A instalação do WSL2 do Windows falha

Siga as [instruções de instalação do WSL](https://learn.microsoft.com/en-us/windows/wsl/install) e a
[página de solução de problemas do WSL](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting)
da Microsoft. Como último recurso, rode o Ubuntu em uma máquina virtual (apêndice A); o ROS2 vai
ficar lento.

### Como mantenho minhas alterações quando reinicio o contêiner?

Um contêiner novo criado a partir da imagem perde as alterações feitas dentro do antigo. Faça commit
do contêiner em execução para a imagem; para ter um backup fora do seu PC, envie-a (push) para o seu
próprio repositório no Docker Hub:

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

Para a imagem Jazzy, use `kaiaai/kaiaai:jazzy`.

!!! warning
    Não faça commit nem publique uma imagem que contenha segredos, como as credenciais do seu WiFi.


### Rodando mais de um robô em um PC

O mais simples: um contêiner Docker por robô, cada um com seu próprio `--name` e sua porta UDP no
host. Aponte a configuração de WiFi de cada robô para a porta dele:

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

Para ter namespaces de tópicos de verdade, edite os arquivos YAML em
`/ros_ws/src/makerspet_mini/config` (por exemplo,
[`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml)), no estilo
do Turtlebot3. Com a imagem Jazzy, cada contêiner tem sua própria rede, então não é preciso
`--ipc=host`.

### Rodando o lado ROS2 em um Raspberry Pi (ARM64)

A imagem Docker é só x86-64; então, em uma placa ARM64 como o Raspberry Pi, instale o ROS2
diretamente no sistema:

1. Instale o Ubuntu 22.04 no Pi.
2. Instale o ROS2 Iron com
   [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh)
   (ou com as instruções oficiais do ROS2 Iron para Ubuntu).
3. Instale os complementos Kaia.ai com
   [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh).

Para o ROS2 Jazzy, use o Ubuntu 24.04 com
[`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh)
e [`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh).

!!! note
    O robô do kit não tem um Raspberry Pi a bordo; o Pi só substitui o PC.

## B.7 LiDAR

Verifique nesta ordem: o LiDAR gira, o ESP32 captura os dados dele, os dados chegam ao ROS2.

### O LiDAR não gira

O LiDAR deve começar a girar assim que o robô se conecta ao PC com ROS2. Se não girar:

- Verifique a fiação do LiDAR.
- Verifique se o seu modelo está na [lista de modelos de LiDAR suportados](https://github.com/kaiaai/kaiaai).
- Garanta que o firmware e o ROS2 estão configurados para o seu modelo (veja abaixo). Os dois usam
  por padrão o LDROBOT LD14P.

### Verifique se o ESP32 captura os dados do LiDAR

Com o LiDAR girando, observe a telemetria no Serial Monitor. **O LiDAR RPM não pode ser zero:**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

`LiDAR RPM 0.00` significa que o ESP32 não recebe dados do LiDAR. Verifique a fiação e a
configuração do modelo.

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    Modelos parecidos não são necessariamente compatíveis. Uma pessoa com um LDROBOT LD14 (não LD14P)
    viu `LiDAR RPM 0.00` e nenhuma varredura no RViz; um LD14P resolveu
    ([fórum #62](https://github.com/makerspet/support/discussions/62)).

### Verifique se os dados do LiDAR chegam ao ROS2

Inicie o RViz:

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

Você deve ver os pontos do LiDAR ao vivo. Se não vir, leia a saída do terminal do ROS2:

- Confira o modelo de LiDAR impresso (`LDS model ...`). Se não for o seu, o lado ROS2 está mal
  configurado (veja abaixo).
- Procure erros de CRC e linhas "message(s) lost". Um WiFi instável os causa (B.5), assim como um
  modelo de LiDAR errado na configuração do ROS2.

![O modelo de LiDAR esperado aparece impresso; "message(s) lost" significa pacotes WiFi perdidos. Do fórum #25.](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### Usando um LiDAR diferente do LD14P

Mude o modelo em **dois** lugares:

1. **No firmware.** Na seção `lidar:` do `config.yaml`, comente todas as linhas `model:` exceto a
   do seu e depois carregue os dados do sketch de novo. No boot, o Serial Monitor deve imprimir
   `LIDAR model` e o seu modelo.
2. **No ROS2.** No contêiner, defina `lidar_model` em `/ros_ws/src/makerspet_mini/config/telem.yaml`
   (por exemplo, `3IROBOTIX-DELTA-2G`). Faça commit do contêiner para manter a alteração (B.6).

([Fórum #25](https://github.com/makerspet/support/discussions/25).) Guias de ligação (em inglês):

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![Delta-2G ligado à porta de LiDAR da BDC-30P. Do fórum #25.](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![Pinagem do conector do LDS02RR. Do fórum #45.](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    O TX do Delta-2G sai em 5 V, não em 3.3 V. Você pode colocar um resistor (de 100 Ω a 10 kΩ) em
    série com o TX ([fórum #25](https://github.com/makerspet/support/discussions/25)).

### Adaptador caseiro mais barato para o LDS02RR

Se o frete do adaptador oficial do LDS02RR sair caro demais, acione o motor do LiDAR com um
TB6612FNG ligado conforme o [esquema do LDS02RR-ADPT-V030](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf).
A posição do conector aparece nas fotos do produto (e na pinagem acima, do
[fórum #45](https://github.com/makerspet/support/discussions/45)), então você não precisa abrir a
carcaça. Os arquivos de fabricação do adaptador (CAM/CPL) não são mais disponibilizados.

### Quais pinos do ESP32 usar para a UART do LiDAR? (ESP32-S3, WROVER)

- **ESP32-S3:** porta serial de hardware 1 nos GPIO17 (TX) e GPIO18 (RX).
- **ESP32-WROVER:** os GPIO16 e GPIO17 são reservados para a PSRAM. Mude o TX/RX do LiDAR para os
  GPIO32/33.

Se o LiDAR desligar antes de atingir a velocidade (um erro de RPM do motor), aumente
`scan_rpm_err_thresh` para dar a ele tempo de acelerar.

## B.8 Mapeamento e navegação

### Prepare seu espaço primeiro

- Bloqueie (com papelão, por exemplo) os objetos que o LiDAR não consegue detectar: objetos pretos
  (não reflexivos) e transparentes, objetos abaixo do plano do laser, objetos muito finos, como uma
  tela fina e esparsa, espelhos e objetos muito reflexivos, e objetos iluminados por luz rica em
  infravermelho próximo (luz do sol, lâmpadas incandescentes).
- O robô não consegue passar por tapetes grossos nem por soleiras com mais de cerca de 5 mm (1/5″).
- Mantenha o ambiente parado durante o mapeamento; não abra nem feche portas.
- Arrume a bagunça e deixe bastante espaço entre os obstáculos.
- Bloqueie rampas. Um piso inclinado inclina o plano do laser do LiDAR e bagunça o mapa.

### Erros "Goal Failed"

O robô não consegue encontrar um caminho seguro, geralmente porque os obstáculos estão próximos
demais uns dos outros. Ele recusa um caminho que passe perto demais de um obstáculo, mesmo sem
encostar nele.

- Garanta que você tem um mapa limpo.
- Retire obstáculos e deixe bastante espaço entre os que ficarem.

![Um mapa limpo.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Um PC lento também pode fazer a navegação falhar. Erros como
`Transform data too old when converting from odom to map` significam que o processamento da
odometria demorou demais. Feche programas pesados ou use um PC mais rápido.

A velocidade, o raio de inflação (a distância que o robô mantém dos obstáculos) e outros ajustes
ficam em `/ros_ws/src/makerspet_mini/config/navigation.yaml` no contêiner
([no GitHub](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml)). Para o
ajuste fino, pesquise "ROS2 Nav2 tuning"; se você encontrar valores melhores, compartilhe-os no
fórum, por favor.

!!! note
    Se você mudou o tamanho do robô (uma montagem própria), atualize-o no `config.yaml` do firmware,
    no URDF e possivelmente no `navigation.yaml`
    ([fórum #60](https://github.com/makerspet/support/discussions/60)).

### O mapa sai torto ou distorcido

Mapeie devagar, tanto andando em linha reta quanto virando; movimentos rápidos fazem o SLAM entortar
muito o mapa. Verifique primeiro os sensores com `ros2 launch kaiaai_bringup monitor_robot.launch.py`
e depois mapeie dirigindo com a teleoperação. Comece com um cômodo simples (um obstáculo central).

Se o mapa distorcer justamente enquanto o robô se move, verifique também a calibração dos encoders
(a seguir).

### O mapa distorce ou o robô sai do mapa (calibração dos encoders)

A velocidade real das rodas provavelmente não corresponde à velocidade comandada, em geral porque o
PPR (pulsos por revolução) do encoder no `config.yaml` está errado.

1. Leia os valores ao vivo:

        ros2 param get /pet motor.encoder.ppr

    Também são úteis: `motor.left.encoder.now`, `motor.right.encoder.now`, `motor.left.rpm.now`,
    `motor.right.rpm.now`, `base.wheel.diameter` e `base.wheel.track`.

2. Conte os pulsos do encoder em uma volta completa da roda e divida por 4. O firmware multiplica o
   PPR configurado por 4 por causa das bordas da quadratura, então informe o valor 1×.
3. Defina o PPR correto e uma Max RPM que o motor consiga realmente atingir e depois carregue os
   dados do sketch de novo.


### A varredura ou o mapa desliza para o lado quando o robô anda em linha reta

Se a varredura ou o mapa desliza junto com o robô quando ele anda em linha reta, mas as curvas
parecem certas (e a odometria está calibrada), o LiDAR está montado girado em relação ao seu frame
no URDF. Adicione o deslocamento de yaw correspondente ao `rpy` da junta do laser; para um LiDAR
montado girado 180 graus, adicione 3.14 rad.

### O robô anda devagar demais durante a navegação

Quem define a velocidade de navegação é o controlador do Nav2, não a teleoperação. No
`navigation.yaml`, seção `controller_server`, em `FollowPath`:

- `max_vel_x`: velocidade máxima para a frente em m/s (padrão 0.22), a principal. Aumente-a aos
  poucos, por exemplo para 0.30, e defina `max_speed_xy` com o mesmo valor.
- `max_vel_theta`: velocidade máxima de giro em rad/s (padrão 1.0).
- `acc_lim_x` e `acc_lim_theta`: opcionalmente, aumente-as para atingir a velocidade-alvo mais cedo.

O [`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml)
indica como limite do sistema de tração `max_lin_vel: 0.4` m/s e `max_ang_vel: 7.72` rad/s (para o
motor de 200 RPM, com redução para 90%), então mantenha `max_vel_x` com folga abaixo de 0.4. Uma
velocidade maior deixa ao planejador menos tempo para reagir; então aumente os valores em pequenos
passos e teste.

Reinicie o launch de navegação depois de editar. Para manter a alteração, faça commit do contêiner
com a tag da imagem que você usa:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### O robô faz um barulho de batida

Se você imprimiu as peças em 3D, defina **Seam Position** como **Random** no seu slicer para o
rolete, ou a costura pode fazê-lo bater. Faça o mesmo nas rodas, ou o robô pode balançar um pouco
(apêndice D).

## B.9 Saída de referência do Serial Monitor

### Boot saudável: conectado ao WiFi e ao PC com ROS2

Um robô funcionando depois de um reset (sem as linhas da boot ROM):

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
Board model BDC-30P, version v1.1.0, manufacturer makerspet.com
LIDAR model LDROBOT LD14P
LIDAR RX buffer size 1024, baud rate 230400
Battery ADC attenuation 7.00, voltage 0.99V
Motor driver type IN1_IN2; motor encoder type AB_QUAD
Motor Max RPM 180.00; encoder PPR 1035.00 TPR 4140.00

Connecting to WiFi NETGEAR48 ... connected, IP 192.168.1.5
Connecting to Micro-ROS agent 192.168.1.113 ... success
Syncing time ... OK
UTC time Tue Feb 11 23:02:53 2025
micro-ROS client key 0xDD9181CC; ROS2 node /pet
Micro-ROS initialized
LiDAR info Model: LDROBOT LD14P
startLIDAR() result: OK

Telem avg 106 max 5667ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

Isto foi capturado com alimentação pelo USB e a bateria desligada, por isso cerca de 1 V e LiDAR RPM
zero. Com a bateria ligada, espere a tensão da sua bateria e um LiDAR RPM diferente de zero (B.7).

O ponto em que a saída para diz onde procurar:

- Para em `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`: modo de configuração do WiFi.
  Conecte-se ao `KAIA.AI` e configure-o (B.5).
- Repete `Connecting to WiFi ...`: veja "O ESP32 não se conecta ao WiFi" (B.5).
- Repete `Connecting to Micro-ROS agent ...`: veja "O ESP32 se conecta ao WiFi, mas não ao PC com
  ROS2" (B.5).

### Firmware carregado, mas sem dados do sketch

O ESP32-E do kit imprime:

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

Carregue os dados do sketch (capítulo 3).
