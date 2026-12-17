# 3. Bateria LiFePO4 e failsafe de bateria

[← Índice](README.md)

## A bateria do barco

- Tipo: **LiFePO4 4S** (quatro células de lítio-ferro-fosfato em série), 12,8 V nominal, **com BMS**.
- O **BMS** (*Battery Management System*) é um circuito dentro da bateria que a protege: **corta a saída** se a tensão cair demais (por volta de 10 V), se a corrente for excessiva ou se houver curto.
- No ensaio de 17/12, a bateria mediu **13,2 V depois do uso**.

## Como a tensão de uma LiFePO4 se comporta

![Curva de tensão da LiFePO4 4S com os limites](../graficos/grafico_6_bateria_lifepo4.png)

A LiFePO4 tem uma característica importante: **a tensão fica quase plana** durante a maior parte da descarga (entre ~13,3 e 12,8 V) e **despenca no fim**. Isso tem duas consequências:

1. Olhando só a tensão, é difícil saber se a bateria está com 70% ou com 30%. O melhor indicador é a **energia já consumida** (mAh), que o Mission Planner mostra a partir do módulo de potência.
2. Quando a tensão começa a cair, o fim está perto. O alarme precisa estar **logo no começo da queda**.

Os valores da curva são típicos de LiFePO4 e servem como referência; sob carga (motores acelerando), a tensão fica alguns décimos de volt mais baixa.

## O problema nas versões v1, v2 e v5

> ⚠️ Nas versões v1, v2 e v5, o alarme de bateria está em **8 V**, com ação RTL. **Ele nunca atua.**

O BMS desliga a bateria por volta de **10 V**. Como o **Pixhawk é alimentado pela mesma bateria**, ele apaga junto, antes de a tensão chegar a 8 V. Na prática, o barco ficaria **parado, sem telemetria e sem aviso**, no meio da água.

## A proposta da v6

| Parâmetro | v5 | v6 | Efeito |
|---|---|---|---|
| `BATT_LOW_VOLT` | 8 V | **12,0 V** (3,0 V por célula) | Primeiro aviso, no começo da queda |
| `BATT_FS_LOW_ACT` | 1 (RTL) | **2 (Hold)** | Para e avisa, como os outros failsafes |
| `BATT_CRT_VOLT` | 0 (desligado) | **11,2 V** (2,8 V por célula) | Segundo nível, já perto do fim |
| `BATT_FS_CRT_ACT` | 0 (nada) | **1 (RTL)** | Volta sozinho se a tensão continuar caindo |
| `BATT_LOW_TIMER` | 10 s | 10 s | A tensão precisa ficar 10 s abaixo do limite: arrancadas não disparam alarme falso |

**Na água:**

- Ao entrar em **Hold por bateria baixa** (12,0 V): baixe e suba a SwD para voltar ao Manual e **traga o barco de volta já**. É a hora de voltar.
- Abaixo de **11,2 V**, o barco tenta voltar sozinho (RTL). Sobra pouca energia, então não conte com essa margem.

## Antes de usar a v6

1. Compare a tensão do Mission Planner com a do multímetro, com o barco ligado. Se forem diferentes, calibre o `BATT_VOLT_MULT` (hoje 10,1).
2. Confira a capacidade real da bateria (Ah no rótulo). O arquivo tem `BATT_CAPACITY` = 3300 mAh, que pode não ser a real.
3. Depois do teste, veja no log (`BAT.Volt`) quanto a tensão cai nas arrancadas e ajuste os limites, se for preciso.

Fluxograma do failsafe de bateria: [cap. 6](06-diagramas.md#failsafe-de-bateria-v6).
