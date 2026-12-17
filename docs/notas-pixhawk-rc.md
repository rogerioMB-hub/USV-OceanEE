# Barco Pixhawk — resumo do projeto

> Para uma explicação didática (failsafe, potência, bateria, SwD, SwA, diagramas), veja o [Guia do USV OceanEE](guia/README.md).

## Hardware
- Pixhawk 2.4.8 com ArduRover (FRAME_CLASS = 2, barco)
- Rádio FlySky FS-i6 + receptor FS-iA6B (PPM no RCIN)
- Dois propulsores APISQUEEN com ESC embutido: esquerdo no MAIN OUT 1, direito no MAIN OUT 3 (branco = sinal, preto = GND)
- Telemetria na TELEM 1 (57600), GPS + bússola nas portas GPS e I2C, módulo de potência na POWER
- Diagrama de blocos e fluxograma: [Whiteboard](https://claude.ai/artifact/1j6e5L7sqyJUry8ri9BBKG)

## Arquivos de parâmetros
Tabela completa (horários, rampa e failsafes): [parametros/VERSOES.md](../parametros/VERSOES.md).
- v1 [usv.param](../parametros/usv.param): original, lida da placa
- **v2 [usv_joystick_direito.param](../parametros/usv_joystick_direito.param): EM USO**, testada na água em 17/12 à tarde (80%, rampa 100 %/s)
- v5 [usv_final_gcs.param](../parametros/usv_final_gcs.param): proposta 1, pós-ensaio (enviada por WhatsApp; MOT_THR_MAX = 100, MOT_SLEWRATE = 250); falta testar
- v6 [usv_swa_bateria.param](../parametros/usv_swa_bateria.param): proposta 2, para teste, com limitador 80%/100% na SwA e failsafe de bateria LiFePO4 (12,0 V → Hold, 11,2 V → RTL)

## Montagem da caixa (foto de 17/12, 16h10, dia do ensaio)

![Caixa estanque com Pixhawk, receptor, telemetria e bateria](img/caixa-eletronica-2026-12-17.jpg)

Eletrônica numa placa à esquerda (Pixhawk, FS-iA6B, telemetria), bateria LiFePO4 4S com BMS à direita, cabos dos propulsores saindo por prensa-cabos na lateral. GPS/bússola externos, no mastro.

**Dicas de montagem**
1. **Antenas do FS-iA6B:** afastar as pontas finais (~3 cm) da bateria e dos cabos de potência, a 90° uma da outra e, de preferência, no alto (tampa). Melhora o alcance e reduz o risco de failsafe de rádio.
2. **Bússola interna do Pixhawk:** fica a poucos centímetros dos cabos da bateria; com 100% de potência a corrente pode desviá-la. Se o Mission Planner mostrar duas bússolas, usar só a externa (GPS no mastro): `COMPASS_USE2` (ou `USE3`) = 0 para a interna. Conferir antes em *Hardware Obrigatório → Bússola* qual é qual.
3. **Fixação da bateria:** hoje com fita e suporte. Na água com marola, não pode deslizar nem puxar conectores: usar cinta com velcro ou abraçadeira.

## Operação
- Stick direito: frente/ré (CH2) e curva (CH1). Soltou, para.
- Armar: stick direito centrado na vertical e todo para a direita.
- SwD (CH5): para cima = Manual; para baixo = RTL.

## Failsafe
- Rádio: CH2 abaixo de 950 por 1,5 s → Hold. No FS-i6, failsafe do CH2 salvo com stick todo para frente e end point a 120% (~900 µs); CH1 no centro.
- Telemetria: sem conexão por 10 s → Hold.
- Retomar após Hold por telemetria: SwD para baixo e para cima, rápido. Volta para Manual.

## Pendências
- Configurar a SwD no CH5 do FS-i6 (Functions setup → Aux. channels)
- Calibrar o rádio no Mission Planner
- Testar em bancada (segurando o barco) e depois na água
- Se as arrancadas ficarem bruscas: MOT_SLEWRATE ≈ 200
- Bateria: conferir tensão do Mission Planner x multímetro (BATT_VOLT_MULT) e a capacidade real (arquivo tem BATT_CAPACITY = 3300 mAh)
- Montagem: reposicionar antenas do receptor, checar bússola interna, prender melhor a bateria
- Testar a v6 (SwA + bateria) e decidir se substitui a v5

## Responsividade: mudança de 2026-12-17
Relatório completo: [Ajuste de responsividade dos propulsores](https://claude.ai/artifact/Huz1Wjd7wbS9YqqQMS9MKo). Outros links em [links.md](links.md).

| Arrancada (stick todo à frente em t = 0) | Inversão de um propulsor (giro no eixo) |
|---|---|
| ![Arrancada antes e depois](graficos/grafico_1_arrancada.png) | ![Inversão antes e depois](graficos/grafico_2_inversao.png) |

Motivo: no 1º teste na água o barco respondeu pior que com o módulo APISQUEEN original, sobretudo no giro sobre o próprio eixo.

Variáveis:
- **MOT_THR_MAX** (% de saída máxima). Antes 80 → agora 100. Limita o comando máximo enviado aos propulsores; com 80, o barco nunca usava toda a potência (25% a mais de comando agora).
- **MOT_SLEWRATE** (% por segundo). Antes 100 → agora 0 (sem limite). Limita a velocidade com que a saída pode variar. Com 100 %/s:
  - arrancada de 0 a 80% levava 0,8 s;
  - inversão de frente total (+80%) para ré total (−80%) levava 1,6 s, quase 1 s perto de zero, sem empuxo — causa do giro lento.
  Com 0, o comando segue o stick na hora.

Ressalvas:
- Os gráficos mostram o comando do Pixhawk; o motor real tem inércia e a rampa interna do ESC do propulsor.
- Sem rampa, inversões bruscas geram picos de corrente na bateria e mais esforço mecânico. Se aparecerem quedas de tensão ou trancos, usar MOT_SLEWRATE entre 200 e 300 %/s (inversão completa em 0,7–1,0 s).

## ATENÇÃO: corrente com MOT_THR_MAX = 100%

![Corrente relativa x comando: a faixa de 80% a 100% quase dobra a corrente](graficos/grafico_3_corrente.png)

- Em hélices, a potência (e a corrente, a tensão constante) cresce aproximadamente com o cubo do comando/rotação.
- 80% de comando puxa ~51% da corrente de 100% → **os últimos 20% de comando quase dobram a corrente (~1,95×)**.
- Consequências com o stick no máximo: autonomia bem menor, mais aquecimento de ESC, cabos e bateria, mais queda de tensão.
- A rampa (MOT_SLEWRATE) quase não muda a energia total; ela afeta os PICOS de corrente nas arrancadas e inversões.
- Boa prática: manter MOT_THR_MAX = 100 como reserva para manobras, pilotar normalmente abaixo do máximo, usar MOT_SLEWRATE 200–300 %/s.
- Modelo idealizado: confirmar no log do cartão SD (BAT.Curr e BAT.Volt) durante arrancadas e giros.

## Decisão final de rampa (2026-12-17)
- MOT_SLEWRATE = 250 %/s no [usv_final_gcs.param](../parametros/usv_final_gcs.param) (v5): arrancada 0→100% em 0,4 s; inversão +100%→−100% em 0,8 s.
- Ajuste após teste: giro lento → 300–400; trancos, cavitação ou queda de tensão (BAT.Volt) → 200.
