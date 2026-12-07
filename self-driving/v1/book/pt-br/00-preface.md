# Sobre este livro

Este guia passo a passo leva você de um saco de peças ao seu próprio robô com LiDAR, que faz o mapa
da sua casa e vai sozinho a qualquer ponto em que você clicar no mapa. Você vai montá-lo, mapear sua
casa, programá-lo e deixar um assistente de IA dirigi-lo. O livro acompanha meu curso em vídeo da
Maker's Pet, acrescenta as correções e dicas que reuni de quem montou o kit depois da gravação dos
vídeos e junta tudo em um só lugar, para você ler na sua bancada.


## O que você vai construir

O robô tem cerca de 120 mm de diâmetro. Um microcontrolador ESP32, programado com o Arduino IDE,
aciona dois motorredutores N20 com encoders e lê um sensor de distância LiDAR giratório. Via WiFi, o
ESP32 conversa com o ROS 2, o Robot Operating System (sistema operacional para robôs), que roda no
seu PC. O ROS 2 faz o trabalho pesado: constrói os mapas, descobre onde o robô está e planeja um
caminho desviando dos obstáculos.

Depois de montado, seu robô pode:

- **Mapear sua casa totalmente sozinho**, usando SLAM e exploração de fronteiras
- **Andar sozinho** até qualquer lugar que você escolher no mapa, desviando dos obstáculos no caminho
- **Ser dirigido manualmente** pelo teclado do seu PC
- **Mostrar as leituras do LiDAR** ao vivo na sua tela
- **Rodar em uma simulação 3D**, mapeando e navegando em um mundo virtual
- **Ser reprogramado** em Python ou C++ para mudar seu comportamento ou processar os dados dos sensores

![O robô pronto navegando sozinho, ao lado do mapa que ele constrói ao vivo.](frames/finished_robot_navigating_on_its_own.jpg)

## Do que você precisa

- **As peças do robô.** O kit de montagem da Maker's Pet *Arduino/ROS2 Self-Driving Robot 120mm Build Pack*
  (BLD-120MM-PACK) traz tudo, incluindo a placa controladora BDC-30P, um módulo de desenvolvimento
  Maker's Pet ESP32-E e um LiDAR LDROBOT LD14P. Se você tem uma impressora 3D, pode imprimir as peças
  de plástico; os arquivos de impressão estão listados no apêndice D.
- **Seis pilhas AA alcalinas.**
- **Um PC** com Windows 10/11 ou Ubuntu 22.04. O PC roda o "cérebro" do robô, então um PC mais
  rápido deixa o mapeamento e a navegação mais suaves.
- **Uma rede WiFi de 2.4 GHz** à qual o robô e o PC possam se conectar. O ESP32 não funciona em 5 GHz.
- **Um cabo USB de dados** para o ESP32. Alguns cabos só transmitem energia e não vão funcionar.
- **Uma chave de fenda pequena e um desencapador de fios.**

Não é preciso ter experiência em robótica.

**O hardware é opcional.** Você pode aprender sem um robô físico. No capítulo 6, um robô simulado
roda em um mundo 3D no seu PC, onde você o dirige, mapeia um cômodo e o envia a objetivos. Os
programas do capítulo 7 também funcionam com o robô simulado. Você só precisa do PC.

**Quanto tempo leva.** Se você já montou um kit como este, reserve cerca de uma hora para cada etapa:
a instalação do software, a montagem e a inicialização. Se é a sua primeira vez, reserve um dia.

## Como este livro está organizado

| Capítulo | O que você faz | Vídeo |
|---|---|---|
| 1. Monte o robô | Junte as partes mecânicas e elétricas | 5 min |
| 2. Instale o software em um PC com Windows | Instale o Arduino IDE, o firmware, o WSL2, o Docker e um servidor X | 7 min |
| 3. Carregue o firmware e inicialize o robô | Grave o ESP32, conecte-o ao WiFi e teste os motores e o LiDAR | 9 min |
| 4. Mapeie seu espaço dirigindo o robô | Dirija o robô pelo teclado para criar seu primeiro mapa | 6 min |
| 5. Deixe o robô explorar e andar sozinho | Exploração autônoma e navegação até objetivos | 6 min |
| 6. Pratique em simulação | O mesmo mapeamento e navegação em um simulador 3D, sem hardware | 10 min |
| 7. Programe seu robô | Dois programas em Python (virar para o objeto mais próximo, me siga) e depois um assistente de IA dirigindo | |
| 8. Use um PC com Ubuntu | Os capítulos 2 e 3, do jeito Linux | 13 min |
| Apêndice A | Ubuntu em uma máquina virtual no Windows | 6 min |
| Apêndice B | Solução de problemas e perguntas frequentes | |
| Apêndice C | Referência rápida: comandos, códigos do LED e links | |
| Apêndice D | Impressão 3D das peças de plástico do robô | |

<div class="keep" markdown="1">
Escolha seu caminho:

- **PC com Windows:** capítulos 1 → 2 → 3 → 4 → 5.
- **PC com Ubuntu:** capítulos 1 → 8 → 4 → 5.
- **Ainda não tem o robô?** Instale o software do PC (capítulo 2 ou 8, pulando as partes do
  Arduino) e vá direto para os capítulos 6 e 7.
</div>

Cada capítulo começa com um link para o seu vídeo. As ilustrações são quadros desse vídeo; então,
se um passo não ficar claro pela imagem, você pode assistir a esse trecho do vídeo.

<div class="page-break"></div>

## Convenções

Os comandos que você digita aparecem assim:

```
docker container stop makerspet
```

Os comandos que começam com `docker` rodam em uma janela do Windows PowerShell (ou em um terminal
do Ubuntu); os comandos que começam com `ros2` rodam dentro do shell Linux do software do robô, que
o capítulo 3 ensina a abrir.

!!! update "Desde a gravação do vídeo"
    Quadros como este marcam correções e acréscimos feitos depois da publicação dos vídeos.
    Quando o livro e um vídeo não concordarem, siga o livro.

!!! tip
    As dicas facilitam um passo ou evitam um erro comum.

!!! warning
    Os avisos protegem seu robô, suas pilhas ou seu PC. Por favor, não os pule.

## Versões do software

Esta edição foi escrita para o firmware Kaia.ai 0.8.0 (ROS 2 Iron), o pacote de placas ESP32 para
Arduino 2.0.17 e a imagem Docker `kaiaai/kaiaai:iron`. Também existe uma imagem do ROS 2 Jazzy,
`kaiaai/kaiaai:jazzy`; veja o capítulo 8.

<div class="page-break"></div>

## Código aberto e onde conseguir ajuda

Tudo neste projeto é de código aberto. O software do robô está sob a licença Apache 2.0, então
fique à vontade para fazer um fork e modificá-lo; por favor, mantenha um reconhecimento.

Se você travar, consulte primeiro o apêndice B. Se ele não cobrir o seu problema, pergunte no fórum
de suporte em
[github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions) ou no
[servidor do Discord da Maker's Pet](https://discord.gg/3y2JKz5T25). As notas de montagem
atualizadas estão sempre em
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Boa montagem!
