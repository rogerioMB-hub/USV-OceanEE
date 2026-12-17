# Barco Pixhawk — resumo do projeto

## Hardware
- Pixhawk 2.4.8 com ArduRover (FRAME_CLASS = 2, barco)
- Rádio FlySky FS-i6 + receptor FS-iA6B (PPM no RCIN)
- Dois propulsores APISQUEEN com ESC embutido: esquerdo no MAIN OUT 1, direito no MAIN OUT 3 (branco = sinal, preto = GND)
- Telemetria na TELEM 1 (57600), GPS + bússola nas portas GPS e I2C, módulo de potência na POWER
- Diagrama de blocos e fluxograma: https://claude.ai/artifact/1j6e5L7sqyJUry8ri9BBKG

## Arquivos de parâmetros
- **usv_final_gcs.param — ARQUIVO EM USO** (MOT_THR_MAX = 100, MOT_SLEWRATE = 250 desde 2026-12-17)
- usv.param — original (ré não funcionava: RC3_TRIM = 1000)
- usv_joystick_direito.param — comando todo no stick direito, com ré
- usv_responsivo.param — + MOT_THR_MAX = 100 e MOT_SLEWRATE = 0
- usv_final.param — variante sem failsafe de telemetria (FS_GCS_ENABLE = 0)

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

## Responsividade: mudança de 2026-12-17 (gráficos grafico_1_arrancada.png e grafico_2_inversao.png)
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

## ATENÇÃO: corrente com MOT_THR_MAX = 100% (grafico_3_corrente.png)
- Em hélices, a potência (e a corrente, a tensão constante) cresce aproximadamente com o cubo do comando/rotação.
- 80% de comando puxa ~51% da corrente de 100% → **os últimos 20% de comando quase dobram a corrente (~1,95×)**.
- Consequências com o stick no máximo: autonomia bem menor, mais aquecimento de ESC, cabos e bateria, mais queda de tensão.
- A rampa (MOT_SLEWRATE) quase não muda a energia total; ela afeta os PICOS de corrente nas arrancadas e inversões.
- Boa prática: manter MOT_THR_MAX = 100 como reserva para manobras, pilotar normalmente abaixo do máximo, usar MOT_SLEWRATE 200–300 %/s.
- Modelo idealizado: confirmar no log do cartão SD (BAT.Curr e BAT.Volt) durante arrancadas e giros.

## Decisão final de rampa (2026-12-17)
- MOT_SLEWRATE = 250 %/s no usv_final_gcs.param: arrancada 0→100% em 0,4 s; inversão +100%→−100% em 0,8 s.
- Ajuste após teste: giro lento → 300–400; trancos, cavitação ou queda de tensão (BAT.Volt) → 200.
