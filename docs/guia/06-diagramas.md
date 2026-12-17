# 6. Diagramas de blocos e fluxogramas

[← Índice](README.md)

Os **diagramas de blocos** são desenhados pelo próprio GitHub (Mermaid): para editar, basta mudar o texto entre as marcas ```` ```mermaid ````. Os **fluxogramas** são imagens geradas por script, para seguir a simbologia padrão.

**Legenda dos diagramas de blocos:** linha tracejada = enlace sem fio; linha cheia = fio de sinal ou dados; linha grossa = alimentação (potência).

## Diagrama de blocos: versão em uso (v2) e proposta 1 (v5)

```mermaid
flowchart LR
  subgraph TERRA["Em terra"]
    PC["Notebook<br/>Mission Planner"]
    TS["Rádio de telemetria<br/>(solo, no USB)"]
    RC["Rádio FlySky FS-i6<br/>stick direito: CH1 direção, CH2 acelerador<br/>SwD: CH5 modos"]
  end
  subgraph BARCO["No barco (caixa estanque)"]
    TB["Rádio de telemetria<br/>(barco)"]
    RX["Receptor FS-iA6B"]
    PX["Pixhawk 2.4.8<br/>ArduRover"]
    GPS["GPS + bússola<br/>(no mastro)"]
    SW["Botão de segurança"]
    BAT["Bateria LiFePO4 4S<br/>com BMS"]
    PM["Módulo de potência<br/>(mede tensão e corrente)"]
    DIST["Distribuição XT60"]
    ME["Propulsor esquerdo<br/>(ESC embutido)"]
    MD["Propulsor direito<br/>(ESC embutido)"]
  end
  PC -- USB --- TS
  TS -. "telemetria 57600" .- TB
  TB -- TELEM 1 --- PX
  RC -. "2,4 GHz (AFHDS 2A)" .- RX
  RX -- "PPM → RCIN" --- PX
  GPS -- "GPS + I2C" --- PX
  SW -- SWITCH --- PX
  PX -- "MAIN OUT 1 (sinal)" --> ME
  PX -- "MAIN OUT 3 (sinal)" --> MD
  BAT ==> PM
  PM == "POWER (5 V + medição)" ==> PX
  PM ==> DIST
  DIST ==> ME
  DIST ==> MD
```

Os dois enlaces sem fio são **independentes**: se a telemetria cair, o rádio continua funcionando, e vice-versa. O que muda é o comportamento do Pixhawk (fluxogramas abaixo).

## Diagrama de blocos: proposta v6 (ainda não testada)

As ligações físicas são as mesmas. Mudam a SwA no rádio e o failsafe de bateria no Pixhawk:

```mermaid
flowchart LR
  subgraph TERRA["Em terra"]
    PC["Notebook<br/>Mission Planner"]
    TS["Rádio de telemetria (solo)"]
    RC["Rádio FlySky FS-i6<br/>SwD: CH5 modos<br/><b>SwA: Dual Rate do CH2 (80% / 100%)</b>"]
  end
  subgraph BARCO["No barco"]
    TB["Telemetria (barco)"]
    RX["Receptor FS-iA6B"]
    PX["Pixhawk 2.4.8<br/><b>FS bateria: 12,0 V → Hold<br/>11,2 V → RTL</b>"]
    BAT["Bateria LiFePO4 4S<br/>BMS corta ~10 V"]
    PM["Módulo de potência"]
    MOT["Propulsores E e D"]
  end
  PC --- TS
  TS -. telemetria .- TB --- PX
  RC -. "2,4 GHz: CH2 já limitado pela SwA" .- RX --- PX
  BAT ==> PM
  PM == "tensão medida" ==> PX
  PM ==> MOT
  PX -- "MAIN OUT 1 e 3" --> MOT
```

## Como ler os fluxogramas

Os fluxogramas seguem a simbologia da norma **ISO 5807**: começam num terminal de **Início**, terminam num de **Fim**, cada decisão recebe o fluxo pelo **vértice de cima** e as saídas **Sim** e **Não** saem pelos **vértices laterais**. Quando um fluxo volta para trás, ele entra numa linha já existente por um **conector** (o ponto preto), e não no losango.

![Símbolos usados nos fluxogramas](fluxogramas/legenda_simbolos.png)

## Quando a telemetria cai (v5 e v6)

![Fluxograma: quando a telemetria cai](fluxogramas/fluxo_telemetria.png)

> Na **v2 (em uso)**, a espera é de **5 s** em vez de 10 s, e o movimento da SwD também pode **desarmar** o barco (`RC5_OPTION` = 153). Ver [cap. 4](04-swd-modos.md).

## Quando o rádio cai (todas as versões)

![Fluxograma: quando o rádio cai](fluxogramas/fluxo_radio.png)

## Failsafe de bateria (v6)

![Fluxograma: failsafe de bateria na v6](fluxogramas/fluxo_bateria.png)

Os fluxogramas são gerados pelo script [`fluxogramas/gerar_fluxogramas.py`](fluxogramas/gerar_fluxogramas.py) (Python + matplotlib), que também salva versões em SVG para impressão. Para mudar um texto ou um caminho, edite o script e rode `python3 gerar_fluxogramas.py .` dentro da pasta.

> Nas versões v1, v2 e v5, o alarme está em 8 V. O caminho é direto de "Operação normal" para "BMS corta a bateria", sem aviso nenhum ([cap. 3](03-bateria-failsafe.md)).

Também existe um quadro editável com o diagrama de blocos e o fluxograma da telemetria no [Whiteboard](https://claude.ai/artifact/1j6e5L7sqyJUry8ri9BBKG) (link do claude.ai).
