# 4. Chave SwD: troca de modos

[← Índice](README.md)

## Para que serve

A SwD é a chave que escolhe o **modo** do barco. Usamos dois:

| Posição da SwD | Canal 5 (CH5) | Modo | O que o barco faz |
|---|---|---|---|
| **Para cima** (repouso) | ~1000 µs | **Manual** | Obedece aos sticks |
| **Para baixo** | ~2000 µs | **RTL** | Volta sozinho ao ponto onde foi armado |

## Por que uma chave para isso

1. **Retomar o controle depois de um Hold.** No ArduRover, quando o failsafe põe o barco em Hold, ele **só volta a obedecer os sticks quando o piloto troca o modo**. A SwD é esse "botão de retomar": baixar e subir num movimento rápido (~1 s) leva o barco de volta para Manual. Veja o fluxograma no [cap. 6](06-diagramas.md#quando-a-telemetria-cai-v5-e-v6).
2. **Mandar o barco voltar sozinho** (RTL), se for preciso.

## Por que a SwD

- No FS-i6, a **SwD** fica no alto, à direita, mais para fora. É uma chave de **2 posições**: rápida e sem posição intermediária.
- Chaves de 3 posições (SwC) ou botões giratórios (VrA, VrB) passam por outros modos no meio do caminho (como Auto) e não servem para isso.

## Como configurar

**No Pixhawk (já está nas propostas v5 e v6, nada a fazer):**

- `MODE_CH` = 5: o canal 5 escolhe o modo.
- `MODE1` = 0 (Manual), para o CH5 baixo; `MODE6` = 11 (RTL), para o CH5 alto.
- `RC5_OPTION` = 0: a chave **só** troca de modo. Na v1 e na v2 está em 153 (armar/desarmar), e mexer na chave pode **desarmar** o barco.

> ⚠️ **Na v2, a versão em uso,** o CH5 também arma e desarma (`RC5_OPTION` = 153). O movimento de retomar o controle pode desarmar o barco. Enquanto a v2 estiver carregada, teste isso em bancada antes de depender da SwD na água; a correção vem com a v5 ou a v6.

**No rádio FS-i6:**

1. Segure **OK** para abrir o menu e entre em *Functions setup → Aux. channels*.
2. Em **Channel 5**, use UP/DOWN até aparecer **SwD**.
3. Segure **CANCEL** para salvar.
4. No Mission Planner, em *Ajuste Inicial → Calibração de Rádio*, confira: SwD para cima → barra **Radio 5** em ~1000 (o HUD mostra **Manual**); para baixo → ~2000 (**RTL**). Se estiver ao contrário, inverta em *Functions setup → Reverse → Ch5*.

## Cuidados

- O movimento de retomar tem que ser **rápido**. Se a chave ficar para baixo, o barco começa o RTL.
- A SwD **não resolve** a queda do **rádio**: sem sinal, o Pixhawk não recebe a chave. Aí só quando o sinal voltar.
- Teste em bancada: com o barco preso e armado em Manual, desconecte a telemetria do PC, espere o Hold, faça o movimento na SwD e confira se o controle volta.
