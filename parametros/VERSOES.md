# Versões dos arquivos de parâmetros

Todos os arquivos têm no topo um cabeçalho (linhas com `#`) com versão, descrição e o que mudou. O Mission Planner ignora essas linhas ao carregar.

| Versão | Arquivo | Data | Descrição | O que mudou (antes → depois) | Situação |
|---|---|---|---|---|---|
| v0 | `barco_ardurover.param` | 15/12/2026 | Sugestão inicial parcial (34 parâmetros), feita antes de ler a placa | — | Histórico, não usar |
| v1 | `usv.param` | 15/12/2026 | Parâmetros lidos da placa, base de todas as versões seguintes | — (acelerador no CH3, `RC3_TRIM` 1000, sem ré) | Histórico |
| v2 | `usv_joystick_direito.param` | 15/12/2026 | Todo o comando no stick direito, com ré | `RCMAP_THROTTLE` 3→2, `RCMAP_PITCH` 2→3, `RC2_REVERSED` 0→1, `RC2_DZ` 0→30, `RC3_DZ` 30→0, `RC3_TRIM` 1000→1500 | Histórico |
| v3 | `usv_responsivo.param` | 17/12/2026 | Potência total e sem rampa | `MOT_THR_MAX` 80→100, `MOT_SLEWRATE` 100→0 | Histórico |
| v4 | `usv_final.param` | 17/12/2026 | Sem failsafe de telemetria; CH5 só troca modo | `FS_GCS_ENABLE` 1→0, `RC5_OPTION` 153→0 | Histórico |
| **v5** | **`usv_final_gcs.param`** | 17/12/2026 | Failsafe de telemetria ativo (10 s, Hold) e rampa moderada | `FS_GCS_ENABLE` 0→1, `FS_GCS_TIMEOUT` 5→10, `MOT_SLEWRATE` 0→250 | **Em uso** |
| v6 | `usv_swa_potencia.param` | 17/12/2026 | v5 + limitador de potência 80%/100% na chave SwA | Nenhum parâmetro muda; o limitador é o Dual Rate do CH2 no rádio | Proposta, sem teste |

## v6: limitador 80%/100% na SwA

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
- Pelo modelo de hélice (corrente ∝ comando³), a 80% de comando a corrente fica em cerca de **51%** da corrente a 100%. Ver `docs/graficos/grafico_3_corrente.png`.
- Antes da água, teste em bancada com o barco preso: confira na tela *Dados de Voo* que o CH2 vai só até ~1100/1900 com a SwA em 80%.
