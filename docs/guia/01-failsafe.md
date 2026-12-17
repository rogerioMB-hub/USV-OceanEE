# 1. O que é failsafe

[← Índice](README.md)

**Failsafe** ("à prova de falha") é o que o barco faz **sozinho** quando perde o comando. Sem ele, se o sinal cair, o Pixhawk continua executando o último comando recebido: se o stick estava todo à frente, o barco segue acelerando até bater ou sumir de vista.

Com o failsafe, o barco entra num estado seguro:

- **Hold:** para e fica parado, ignorando os sticks.
- **RTL** (*Return To Launch*): volta sozinho, pelo GPS, ao ponto onde foi armado.

## Os três failsafes do barco

| Failsafe | Quando age | O que faz | Parâmetros | v2 (em uso) | v5 (proposta 1) | v6 (proposta 2) |
|---|---|---|---|---|---|---|
| **Rádio** | O receptor perde o sinal do controle FlySky | Hold | `FS_THR_ENABLE`, `FS_THR_VALUE`, `FS_TIMEOUT`, `FS_ACTION` | Sim: CH2 < 950 µs por 1,5 s | Igual | Igual |
| **Telemetria** (GCS) | O Pixhawk perde a conexão com o computador | Hold | `FS_GCS_ENABLE`, `FS_GCS_TIMEOUT` | Sim: **5 s** sem conexão | Sim: 10 s | Igual à v5 |
| **Bateria** | A tensão da bateria cai abaixo de um limite | Hold ou RTL | `BATT_LOW_VOLT`, `BATT_CRT_VOLT`, `BATT_FS_*` | Em 8 V, **nunca atua** ([cap. 3](03-bateria-failsafe.md)) | Igual à v2 | 12,0 V → Hold; 11,2 V → RTL |

## Como o failsafe de rádio funciona

O receptor, ao perder o sinal, não fica "mudo": ele continua mandando para o Pixhawk um valor gravado com antecedência. Gravamos para o CH2 (acelerador) um valor **fora da faixa normal**:

```
Faixa normal do CH2:     1000 ─────────── 1492 (centro) ─────────── 1986 µs
Valor de failsafe:   ~900 µs   ← nunca acontece com o stick
Limite do Pixhawk:    950 µs   ← abaixo disso por 1,5 s = "perdi o rádio"
```

O Pixhawk vê o CH2 abaixo de 950 µs, entende que o rádio caiu e põe o barco em **Hold**. Quando o sinal volta, o piloto troca o modo na SwD para retomar o controle.

## Por que Hold e não RTL?

- **Hold** é previsível: o barco para onde está. Numa lagoa com correnteza e vento ele deriva devagar, mas não sai navegando.
- **RTL** depende do GPS, da bússola e de o caminho de volta estar livre. Vale como segunda opção (é o que a v6 usa para bateria crítica), mas só depois de testado.

## Rádio x telemetria: qual é o essencial?

- **O failsafe de rádio é o essencial e fica sempre ligado**, porque é o rádio quem pilota.
- **O de telemetria** faz mais sentido em missões automáticas, em que o computador é o "piloto". Quando se pilota pelo rádio, ele pode atrapalhar: a telemetria cai e o barco para, mesmo com o rádio funcionando. Foi o que aconteceu no ensaio ([cap. 7](07-ocorrencia-17-12.md)). Mantivemos ligado, com 10 s de tolerância, e com a SwD para retomar o controle ([cap. 4](04-swd-modos.md)).

Fluxogramas de cada failsafe: [cap. 6](06-diagramas.md).
