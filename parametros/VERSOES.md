# Versões dos arquivos de parâmetros

Veja também: [notas do projeto](../docs/notas-pixhawk-rc.md) · [gráficos](../docs/graficos/) · [links (diagrama e relatório)](../docs/links.md)

Todos os arquivos têm no topo um cabeçalho (linhas com `#`) com versão, descrição e o que mudou. O Mission Planner ignora essas linhas ao carregar.

| Versão | Arquivo | Criada em (horário de Brasília) | Descrição | O que mudou (antes → depois) | Situação |
|---|---|---|---|---|---|
| v0 | [`barco_ardurover.param`](barco_ardurover.param) | 15/12, tarde | Sugestão inicial parcial (34 parâmetros), feita antes de ler a placa | — | Histórico, não usar |
| v1 | [`usv.param`](usv.param) | 15/12, ~16h40 | Parâmetros lidos da placa, base de todas as versões seguintes | — (acelerador no CH3, `RC3_TRIM` 1000, sem ré) | Histórico |
| v2 | [`usv_joystick_direito.param`](usv_joystick_direito.param) | 15/12, ~16h40 | Todo o comando no stick direito, com ré | `RCMAP_THROTTLE` 3→2, `RCMAP_PITCH` 2→3, `RC2_REVERSED` 0→1, `RC2_DZ` 0→30, `RC3_DZ` 30→0, `RC3_TRIM` 1000→1500 | **Usada no ensaio de 17/12 à tarde** |
| v3 | [`usv_responsivo.param`](usv_responsivo.param) | 17/12, 16h21 | Potência total e sem rampa | `MOT_THR_MAX` 80→100, `MOT_SLEWRATE` 100→0 | Pós-ensaio, histórico |
| v4 | [`usv_final.param`](usv_final.param) | 17/12, 17h22 | Sem failsafe de telemetria; CH5 só troca modo | `FS_GCS_ENABLE` 1→0, `RC5_OPTION` 153→0 | Pós-ensaio, histórico |
| **v5** | **[`usv_final_gcs.param`](usv_final_gcs.param)** | 17/12, 17h25 (rampa ajustada às 19h12) | Failsafe de telemetria ativo (10 s, Hold) e rampa moderada | `FS_GCS_ENABLE` 0→1, `FS_GCS_TIMEOUT` 5→10, `MOT_SLEWRATE` 0→250 | **Em uso** (modificada após o ensaio; ainda sem teste na água) |
| v6 | [`usv_swa_potencia.param`](usv_swa_potencia.param) | 17/12, 19h45 | v5 + chave SwA com limitador de potência 80%/100% | Nenhum parâmetro muda; o limitador é o Dual Rate do CH2 no rádio | Proposta, sem teste |
| v7 | [`usv_bateria_lifepo4.param`](usv_bateria_lifepo4.param) | 17/12, 19h55 | v5 + failsafe de bateria para LiFePO4 4S com BMS | `BATT_LOW_VOLT` 8→12,0, `BATT_CRT_VOLT` 0→11,2, `BATT_FS_LOW_ACT` RTL→Hold, `BATT_FS_CRT_ACT` nada→RTL | Proposta, sem teste (candidata a substituir a v5) |

## Resumo por versão: potência, rampa e failsafes

| Versão | `MOT_THR_MAX` | `MOT_SLEWRATE` | Arrancada 0→máx / inversão | Failsafe de rádio | Failsafe de telemetria | Failsafe de bateria | CH5 |
|---|---|---|---|---|---|---|---|
| v1 | 80% | 100 %/s | 0,8 s / 1,6 s | Sim: CH3 < 950 µs por 1,5 s → Hold | Sim: 5 s → Hold | Sim: < 8 V por 10 s → RTL | Modos + armar (153) |
| v2 (ensaio) | 80% | 100 %/s | 0,8 s / 1,6 s | Sim: CH2 < 950 µs por 1,5 s → Hold | Sim: 5 s → Hold | Sim: < 8 V → RTL | Modos + armar (153) |
| v3 | 100% | 0 (sem rampa) | imediato | Sim (CH2) → Hold | Sim: 5 s → Hold | Sim → RTL | Modos + armar (153) |
| v4 | 100% | 0 (sem rampa) | imediato | Sim (CH2) → Hold | **Não** | Sim → RTL | Só modos |
| **v5** | 100% | **250 %/s** | 0,4 s / 0,8 s | Sim (CH2) → Hold | Sim: **10 s** → Hold | Sim → RTL | Só modos |
| v6 | 100% (80% com a SwA) | 250 %/s | 0,4 s / 0,8 s (até 80%: 0,32 s / 0,64 s) | Sim (CH2) → Hold | Sim: 10 s → Hold | Sim → RTL | Só modos |
| v7 | 100% | 250 %/s | 0,4 s / 0,8 s | Sim (CH2) → Hold | Sim: 10 s → Hold | **< 12,0 V → Hold; < 11,2 V → RTL** | Só modos |

> ⚠️ **Failsafe de bateria (v1 a v6):** `BATT_LOW_VOLT` = 8 V com ação RTL. A bateria é **LiFePO4 4S com BMS** (13,2 V medidos após o ensaio de 17/12), e o BMS corta por volta de 10 V. Como o Pixhawk é alimentado pela mesma bateria, ele desliga junto antes de chegar aos 8 V: **nessas versões o failsafe de bateria nunca atua**. A v7 corrige isso.

## Como configurar a SwD (troca de modos, v4, v5 e v6)

No Pixhawk nada muda: `MODE_CH` = 5, `RC5_OPTION` = 0, `MODE1` = Manual (CH5 ~1000) e `MODE6` = RTL (CH5 ~2000).

No FS-i6:

1. Segure **OK** para abrir o menu e entre em *Functions setup → Aux. channels*.
2. Em **Channel 5**, use UP/DOWN até aparecer **SwD**.
3. Segure **CANCEL** para salvar.
4. No Mission Planner, *Ajuste Inicial → Calibração de Rádio*: SwD **para cima** deve dar Radio 5 ~1000 (**Manual**) e **para baixo** ~2000 (**RTL**). Se ficar ao contrário, inverta em *Functions setup → Reverse → Ch5*.

**Para retomar o controle após um Hold por queda de telemetria:** baixe e suba a SwD num movimento rápido (~1 s). O barco volta para Manual. Se demorar na posição de baixo, ele começa o RTL.

> ⚠️ Na v1, v2 e v3 o `RC5_OPTION` = 153 faz a mesma chave também armar e desarmar. Nessas versões, mexer na SwD pode desarmar o barco.

## Como configurar a SwA (limitador 80%/100%, v6)

O ArduRover não tem uma função de canal que altere o `MOT_THR_MAX` durante a operação. Por isso o limitador fica no rádio, e os valores da v6 são os mesmos da v5.

**No FS-i6**

1. *Functions setup → Dual rate/exp*, canal **CH2** (acelerador).
2. Uma posição da **SwA** com rate **80%** (uso normal) e a outra com **100%** (reserva para manobras). Confira no menu do seu rádio se a SwA pode ser escolhida para o D/R.
3. Deixe a SwA em 100% e **recalibre o rádio** no Mission Planner, para o Pixhawk aprender o curso completo do stick.

**Como fica o comando** (com `RC2_TRIM` = 1492, `RC2_MIN` = 1000 e `RC2_MAX` = 1986)

| SwA | PWM no stick todo à frente | Comando à frente | PWM no stick todo para trás | Comando em ré |
|---|---|---|---|---|
| 80% | ~1100 µs | ~80% | ~1900 µs | ~83% |
| 100% | 1000 µs | 100% | 1986 µs | 100% |

**Atenção**

- O limite vale só em **Manual**. Em Auto e RTL, o teto continua sendo o `MOT_THR_MAX` = 100.
- O failsafe de rádio não muda: o valor gravado no receptor (~900 µs) continua abaixo do `FS_THR_VALUE` = 950. Grave o failsafe com a SwA em 100%.
- Pelo modelo de hélice (corrente ∝ comando³), a 80% de comando a corrente fica em cerca de **51%** da corrente a 100%. Ver o [gráfico de corrente](../docs/graficos/grafico_3_corrente.png) e a [análise nas notas](../docs/notas-pixhawk-rc.md#atenção-corrente-com-mot_thr_max--100).
- Antes da água, teste em bancada com o barco preso: confira na tela *Dados de Voo* que o CH2 vai só até ~1100/1900 com a SwA em 80%.
