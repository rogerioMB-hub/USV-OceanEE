# 2. Responsividade, potência e consumo

[← Índice](README.md)

## O problema do ensaio

No ensaio na água de 17/12 (versão **v2**), o barco andou bem, mas **girava menos e mais devagar** que com o controle original dos propulsores APISQUEEN. Dois parâmetros explicavam isso:

| Parâmetro | O que faz (em palavras simples) | v2 (em uso, ensaio) | v5 (proposta 1) |
|---|---|---|---|
| `MOT_THR_MAX` | **Teto de potência.** O máximo que o Pixhawk manda para os propulsores, em %. | 80% | **100%** |
| `MOT_SLEWRATE` | **Rampa.** Quão rápido o comando pode mudar, em % por segundo. Funciona como um "amortecedor" do stick. | 100 %/s | **250 %/s** |

**Analogia:** o `MOT_THR_MAX` é até onde o pedal do acelerador pode descer; a `MOT_SLEWRATE` é quão rápido o pé pode afundar o pedal.

## O que a rampa faz

![Arrancada e inversão nas versões v2, v5 e v6](../graficos/grafico_4_rampa_versoes.png)

- **Arrancada** (gráfico da esquerda): na v2, o comando levava 0,8 s para chegar aos 80%. Na proposta v5, leva 0,4 s para chegar a 100%.
- **Inversão** (gráfico da direita): para girar no próprio eixo, um propulsor vai de frente total para ré total. Na v2 isso levava **1,6 s**, e o comando passava quase **1 segundo na faixa vermelha**, perto de zero, onde quase não empurra. Era isso que deixava o giro "preguiçoso". Na proposta v5, a inversão leva 0,8 s.

| Rampa (%/s) | Arrancada 0→100% | Inversão +100%→−100% | Comentário |
|---|---|---|---|
| 100 (v2) | 1,0 s | 2,0 s | Lento para girar |
| 200 | 0,5 s | 1,0 s | |
| **250 (v5 e v6)** | **0,4 s** | **0,8 s** | Escolhido: ágil sem ser brusco |
| 300 | 0,33 s | 0,67 s | |
| 0 (sem rampa) | imediato | imediato | Usado só em teste: picos de corrente e trancos |

Os gráficos mostram o **comando** que sai do Pixhawk. O motor real ainda tem inércia e a rampa interna do próprio ESC, então a resposta física é um pouco mais lenta.

## Potência x corrente: o custo dos últimos 20%

![Corrente relativa x comando](../graficos/grafico_3_corrente.png)

> ⚠️ **ATENÇÃO: os últimos 20% de comando quase DOBRAM a corrente.**

Numa hélice, a força necessária cresce muito rápido com a rotação. Pelo modelo ideal, **a corrente cresce com o cubo do comando**:

| Comando | Corrente (em % da corrente a 100%) |
|---|---|
| 50% | 12,5% |
| 70% | 34% |
| **80%** (teto da v2) | **51%** |
| 90% | 73% |
| **100%** (teto da v5) | **100%** |

Em palavras: ir de 80% para 100% de comando dá cerca de 25% a mais de comando, mas puxa **quase o dobro da corrente (~1,95×)**. Esses números vêm de um modelo idealizado. Os valores reais devem ser conferidos no log do cartão SD (`BAT.Curr` e `BAT.Volt`).

## Prós e contras

| | Prós | Contras e riscos |
|---|---|---|
| **Teto em 100%** | Mais força para manobrar, vencer vento e correnteza; giro mais forte | Com o stick no fim, corrente ~2× maior: **menos autonomia**, mais calor no ESC, nos cabos e na bateria; mais queda de tensão |
| **Rampa rápida (250)** | Resposta no ritmo da mão; giro no eixo bem mais rápido | Picos de corrente maiores nas inversões; mais esforço mecânico |
| **Sem rampa (0)** | Resposta imediata | Picos fortes de corrente, trancos, **cavitação** (bolhas na hélice, perda de empuxo e desgaste), barco "nervoso". Não recomendado |

**O que a rampa muda no consumo:** quase nada na energia total, porque as transições duram frações de segundo. Ela muda os **picos** de corrente. Quem pesa no consumo é **quanto tempo** se pilota com o stick perto do máximo.

## Boas práticas

- Pilotar normalmente **abaixo do máximo**. Tratar os 100% como **reserva para manobras**.
- Para tornar isso automático, existe a proposta da **SwA** ([cap. 5](05-swa-limitador.md)): 80% no dia a dia, 100% quando precisar.
- Ajuste da rampa depois do teste na água: giro lento → 300–400; trancos, cavitação ou queda de tensão → 200.

Para comparar: [gráfico de arrancada](../graficos/grafico_1_arrancada.png) e [de inversão](../graficos/grafico_2_inversao.png) da primeira análise (v2 x rampa zero). Relatório completo: [Ajuste de responsividade dos propulsores](https://claude.ai/artifact/Huz1Wjd7wbS9YqqQMS9MKo) (link do claude.ai, abre só para quem tem acesso).
