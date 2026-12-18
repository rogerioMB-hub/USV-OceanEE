# 3. Testes e constatações: ensaio de 17/12/2026

Este capítulo registra **apenas o que foi observado** no primeiro ensaio na água, sem interpretação. A análise de cada fato (era esperado? por quê?) está no [capítulo 4](04-analise-de-resultados.md). As melhorias estão no [capítulo 5](05-melhorias-propostas.md).

## 3.1 Condições do ensaio

| Item | Registro |
|---|---|
| Data e local | 17/12/2026, à tarde. Lagoa dos Patos, em frente ao Museu Oceanográfico da FURG |
| Configuração carregada | **v2** (`usv_joystick_direito.param`) |
| Potência e rampa | `MOT_THR_MAX` = 80%, `MOT_SLEWRATE` = 100 %/s |
| Failsafes configurados | Rádio: HOLD após 1,5 s sem sinal. Telemetria: HOLD após 5 s sem conexão. Bateria: RTL abaixo de 8 V |
| Chave SwD (CH5) | Modos (cima = Manual, baixo = RTL) e também armar/desarmar (`RC5_OPTION` = 153) |
| Bateria | LiFePO4 4S, 12,8 V nominal, com BMS |
| Estação em terra | Notebook com Mission Planner e rádio de telemetria no USB |
| Registro da montagem | Foto da caixa estanque às 16h10 |
| Condição da água | Ondulação curta e marola, visível no vídeo do ensaio |
| Duração, vento (velocidade), distâncias e log do cartão SD | *a completar pela equipe* |

<p class="leg-tit">Figura 6 – USV durante o ensaio de 17/12/2026 na Lagoa dos Patos</p>

<p class="fig"><img src="img/usv-ensaio-video.jpg" alt="USV durante o ensaio de 17/12/2026 na Lagoa dos Patos"></p>

<p class="leg-fonte">Fonte: acervo do projeto (2026), quadro de vídeo.</p>

<p class="leg-nota">Nota: água com ondulação curta e marola. Fora da maleta só aparece o GPS no mastro: as antenas do receptor e da telemetria estavam dentro da maleta fechada.</p>

<p class="leg-tit">Figura 7 – USV em manobra durante o ensaio de 17/12/2026</p>

<p class="fig"><img src="img/usv-ensaio-manobra.png" alt="USV em manobra durante o ensaio de 17/12/2026" style="width:55%"></p>

<p class="leg-fonte">Fonte: acervo do projeto (2026), quadro de vídeo.</p>

## 3.2 Constatações

| Nº | Constatação | Como foi observada |
|---|---|---|
| C1 | O barco navegou para frente, deu ré e fez curvas pelo stick direito | Pilotagem |
| C2 | Quando a conexão do notebook com o Pixhawk caiu (notebook desligado ou módulo USB desconectado), o barco **parou e deixou de obedecer aos sticks**. A impressão foi de que o rádio tinha falhado | Pilotagem e relato da equipe |
| C3 | O barco **girava menos e mais devagar** do que com o controle original dos propulsores APISQUEEN | Comparação feita pela equipe |
| C4 | A bateria marcou **13,2 V** depois do uso | Medição |
| C5 | Na caixa estanque: as antenas do receptor estão dentro da caixa, junto da bateria e dos cabos de potência; a bússola interna do Pixhawk está perto dos cabos da bateria; a bateria e alguns componentes estão presos por cinta de chapa metálica fina. Na água, com a maleta fechada, só o GPS fica do lado de fora: as antenas de rádio e de telemetria ficam dentro dela | Foto das 16h10, vídeo do ensaio e conferência no barco (Rogério, 18/12) |

A disposição real dos componentes na caixa (foto das 16h10, numerada) está na Figura 4 (capítulo 1). Os itens 3 e 9 da figura são as antenas citadas em C5.

## 3.3 Dados que faltam registrar

Para confirmar as constatações com dados, e não só com a percepção da equipe:

- Log do cartão SD do Pixhawk do dia 17/12: modos, failsafes ("GCS Failsafe", "Radio Failsafe"), tensão e corrente.
- Horário aproximado da parada (C2) e o que foi feito para retomar o controle.
- Tensão da bateria **antes** do ensaio e tempo total na água.
- Condições de vento e ondas.

Nos próximos ensaios, esses itens entram no checklist de campo.
