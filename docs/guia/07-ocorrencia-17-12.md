# 7. Ocorrência de 17/12: o rádio "parou"

[← Índice](README.md)

## O que se viu

Durante o ensaio de 17/12, com a **v2** carregada, quando a conexão do notebook com o Pixhawk caiu (notebook desligado ou rádio de telemetria desconectado do USB), **o barco parou de obedecer ao rádio**. Parecia que o rádio tinha falhado.

## O que aconteceu de fato

O rádio **não falhou**. Quem agiu foi o **failsafe de telemetria**:

1. A telemetria caiu: o notebook desligou ou o módulo USB saiu.
2. Na v2, `FS_GCS_ENABLE` = 1 e `FS_GCS_TIMEOUT` = 5 s. Depois de 5 s sem telemetria, o Pixhawk executou o `FS_ACTION` = 2: **Hold**.
3. Em Hold, o barco **para e ignora os sticks**. Por isso parecia que o rádio tinha parado.
4. O controle só volta quando o piloto **troca o modo**. Na v2 isso tinha uma armadilha: o `RC5_OPTION` = 153 fazia a mesma chave do CH5 também armar e desarmar. Mexer nela podia **desarmar** o barco em vez de devolver o controle.

```
Notebook desligado / USB solto
        │
        ▼  (5 s na v2, 10 s na v5)
Failsafe de telemetria ──► HOLD ──► sticks ignorados ──► "o rádio parou"
```

## Como confirmar

No Mission Planner, em *Dados de Voo → Mensagens*, ou no log do cartão SD, no momento da queda deve aparecer **"GCS Failsafe"** seguido de **"Hold"**.

- Se aparecer **"Radio Failsafe"**, a causa foi outra: alcance do rádio, antenas do receptor ou alimentação do receptor.

## O que as propostas mudam

| O que | v2 (em uso, ensaio) | Propostas v5 e v6 | Por quê |
|---|---|---|---|
| Tempo até o failsafe de telemetria | 5 s | **10 s** | Quedas curtas de telemetria não param mais o barco |
| `RC5_OPTION` | 153 (modos + armar) | **0** (só modos) | A chave não desarma mais o barco |
| Chave de modos | indefinida | **SwD** (cima = Manual, baixo = RTL) | Retomar o controle com um movimento rápido ([cap. 4](04-swd-modos.md)) |

## Recomendações de operação

- **Não desligar o notebook nem desconectar o rádio de telemetria** com o barco na água. Deixar o notebook na tomada ou com bateria carregada e desativar a suspensão automática.
- Fixar bem o cabo USB do rádio de telemetria; um cabo solto derruba a telemetria.
- Antena de telemetria do barco **na vertical, fora da caixa e no alto**; no solo, afastada do corpo e do notebook.
- Se o barco parar sozinho: olhar o HUD. Se estiver em **Hold**, fazer o movimento da SwD.
- Antes da próxima ida à água, simular em bancada: barco preso e armado em Manual, desconectar a telemetria, esperar 10 s, confirmar o Hold e retomar com a SwD.

Fluxograma completo: [cap. 6](06-diagramas.md#quando-a-telemetria-cai-v5-e-v6).
