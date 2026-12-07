# Apêndice C. Referência rápida

## Inicie o software do robô

**Windows (PowerShell).** Primeiro inicie o Docker Desktop e o servidor X (XLaunch, número de tela 0).

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu (terminal).**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**Abra outro shell no contêiner em execução** (no Ubuntu, comece com `sudo`):

```
docker exec -it makerspet bash
```

**Pare um contêiner que ainda está rodando** (por exemplo, depois de fechar uma janela sem `exit`):

```
docker container stop makerspet
```

**Mantenha as alterações feitas dentro do contêiner:**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## Comandos do ROS 2 (dentro do contêiner)

| Tarefa | Comando |
|---|---|
| Conectar ao robô físico | `ros2 launch kaiaai_bringup physical.launch.py` |
| Dirigir pelo teclado | `ros2 run kaiaai_teleop teleop_keyboard` |
| Ver a varredura do LiDAR no RViz | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| Mapear enquanto dirige (SLAM + Nav2) | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| Explorar automaticamente | `ros2 launch explore_lite explore.launch.py` |
| Salvar o mapa | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| Navegar em um mapa salvo | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| Iniciar a simulação (Gazebo) | `ros2 launch kaiaai_gazebo world.launch.py` |
| Mapear na simulação | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| Ler um parâmetro do robô | `ros2 param get /pet motor.encoder.ppr` |

Há mais comandos nas folhas de referência de comandos em
[github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai); o contêiner mostra esse link ao iniciar.

## Teclas de teleoperação

| Tecla | Ação |
|---|---|
| `w` / `x` | Aumentar / diminuir a velocidade para a frente (continue apertando `x` para dar ré) |
| `a` / `d` | Virar mais rápido para a esquerda / direita |
| `s` | Parar de virar e seguir reto |
| `Space` | Parar |
| `Ctrl-C` | Sair |

## LED de atividade do ESP32

| LED | Significado |
|---|---|
| Aceso fixo | Modo de configuração do WiFi (AP): conecte-se à rede `KAIA.AI` e abra http://192.168.4.1 no navegador |
| Pisca lento, uma vez por segundo | Conectando ao WiFi |
| Pisca muito lento, uma vez a cada 20 segundos | Conectado ao WiFi, conectando ao PC com ROS 2 |
| Pisca rápido | Conectado ao PC com ROS 2 |

**Redefina as configurações do WiFi:** aperte e solte o botão de reset (EN) do ESP32 e, em menos de
um segundo, aperte e segure o BOOT até o LED ficar aceso fixo. Solte o BOOT; o ESP32 reinicia no
modo de configuração do WiFi.

## Versões usadas neste livro

| Item | Versão |
|---|---|
| Arduino IDE | 1.8.19 (recomendada) ou 2.x |
| Pacote de placas ESP32 (esp32 by Espressif) | 2.0.17; evite 2.0.15 e 3.x |
| Firmware do robô | Kaia.ai 0.8.x (`-iron`) |
| ROS 2 | Iron, imagem Docker `kaiaai/kaiaai:iron` (Jazzy: `kaiaai/kaiaai:jazzy`) |
| Sistema operacional do PC | Windows 10/11 com WSL2, ou Ubuntu 22.04 |

## Links

**Instruções e ajuda**

- Playlist do curso em vídeo: [youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- Guia de montagem atualizado e perguntas frequentes: [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- Tutorial de simulação: [makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- Fórum de suporte: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord: [discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**Software e configuração**

- Firmware do robô: [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- Pacotes do ROS 2 e folhas de referência de comandos: [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- Modelo do robô e configurações de navegação e teleoperação: [github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- `config.yaml` padrão (BDC-30P): [github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- Referência do arquivo de configuração: [blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- Scripts de instalação nativa (sem Docker): [github.com/kaiaai/install](https://github.com/kaiaai/install)

**Outros LiDARs**

- [YDLIDAR X3, X3PRO, X2, X2L, X4 e SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A, 2B e 2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**Impressão 3D**

Arquivos de impressão e o modelo do Fusion 360: a seção "Download Files for 3D Printing" de
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Veja o apêndice D.
