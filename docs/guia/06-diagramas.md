# 6. Diagramas de blocos e fluxogramas

[← Índice](README.md)

Os diagramas abaixo são desenhados pelo próprio GitHub (Mermaid). Para editar, basta mudar o texto entre as marcas ```` ```mermaid ````.

**Legenda:** linha tracejada = enlace sem fio; linha cheia = fio de sinal ou dados; linha grossa = alimentação (potência).

## Diagrama de blocos: versão em uso (v5)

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

## Quando a telemetria cai (v5 e v6)

```mermaid
flowchart TD
  A["Operação normal<br/>Manual: pilotando pelo rádio"] --> B{"A telemetria caiu?<br/>(notebook desligou, cabo USB saiu,<br/>barco longe demais)"}
  B -- Não --> A
  B -- Sim --> C["O rádio continua funcionando<br/>O Pixhawk começa a contar"]
  C --> D{"Voltou antes de 10 s?"}
  D -- Sim --> A
  D -- Não --> E["FAILSAFE DE TELEMETRIA<br/>Barco em HOLD: para e ignora os sticks"]
  E --> F["Piloto: SwD para baixo e para cima,<br/>rápido (~1 s)"]
  F --> G["Barco volta para MANUAL<br/>e obedece o rádio, mesmo sem telemetria"]
  G --> H["Trazer o barco e restabelecer a telemetria"]
```

## Quando o rádio cai (todas as versões)

```mermaid
flowchart TD
  A["Operação normal"] --> B{"O receptor perdeu<br/>o sinal do FS-i6?"}
  B -- Não --> A
  B -- Sim --> C["Receptor manda o valor de failsafe<br/>CH2 ≈ 900 µs"]
  C --> D{"CH2 abaixo de 950 µs<br/>por 1,5 s?"}
  D -- Não --> A
  D -- Sim --> E["FAILSAFE DE RÁDIO<br/>Barco em HOLD"]
  E --> F{"O sinal voltou?"}
  F -- Não --> G["Barco parado à deriva<br/>A SwD não adianta: não há sinal<br/>Aproximar-se com o rádio"]
  G --> F
  F -- Sim --> H["SwD para baixo e para cima<br/>→ MANUAL"]
```

## Failsafe de bateria (v6)

```mermaid
flowchart TD
  A["Operação normal<br/>bateria acima de 12,0 V"] --> B{"Tensão abaixo de 12,0 V<br/>por 10 s?"}
  B -- Não --> A
  B -- Sim --> C["BATERIA BAIXA<br/>Barco em HOLD + aviso no Mission Planner"]
  C --> D["Piloto: SwD baixa e sobe → MANUAL<br/>Trazer o barco AGORA"]
  D --> E{"Tensão abaixo de 11,2 V<br/>por 10 s?"}
  E -- Não --> F["Barco chega à margem<br/>Trocar ou carregar a bateria"]
  E -- Sim --> G["BATERIA CRÍTICA<br/>Barco em RTL: volta sozinho"]
  G --> H{"Chegou antes de ~10 V?"}
  H -- Sim --> F
  H -- Não --> I["BMS corta a bateria<br/>Pixhawk e motores desligam"]
```

> Nas versões v1, v2 e v5, o alarme está em 8 V. O caminho é direto de "Operação normal" para "BMS corta a bateria", sem aviso nenhum ([cap. 3](03-bateria-failsafe.md)).

Também existe um quadro editável com o diagrama de blocos e o fluxograma da telemetria no [Whiteboard](https://claude.ai/artifact/1j6e5L7sqyJUry8ri9BBKG) (link do claude.ai).
