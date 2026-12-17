# 5. Chave SwA: limitador de potência 80% / 100% (proposta v6)

[← Índice](README.md)

## Por que

Com o teto em 100% (v5), o barco ficou mais forte e mais ágil, mas o stick no fim puxa **quase o dobro da corrente** de 80% ([cap. 2](02-responsividade-potencia-consumo.md)). A ideia da SwA é ter os dois:

- **SwA em 80%:** uso normal. Mais autonomia, menos calor, pilotagem mais suave. Bom também para alunos começando.
- **SwA em 100%:** reserva para manobras, vento forte ou correnteza.

![Efeito da SwA no comando e na corrente](../graficos/grafico_5_swa_limitador.png)

No gráfico da direita: com a SwA em 80%, mesmo com o stick no fim, a corrente fica em ~51% da máxima. A rampa continua a mesma (250 %/s), então o barco segue ágil: com o teto em 80%, a arrancada leva 0,32 s e a inversão 0,64 s (linha verde no [gráfico do cap. 2](../graficos/grafico_4_rampa_versoes.png)).

## Como funciona

O ArduRover não tem uma função que mude o `MOT_THR_MAX` por uma chave. Por isso o limitador é feito **no rádio**, com o **Dual Rate (D/R)** do canal do acelerador (CH2):

- Com o D/R em 80%, o rádio reduz o curso do CH2: o stick todo à frente manda ~1100 µs em vez de 1000 µs.
- O Pixhawk, calibrado com o curso completo, entende isso como ~80% de comando à frente (~83% em ré).

| SwA | PWM com o stick todo à frente | Comando à frente | PWM com o stick todo para trás | Comando em ré |
|---|---|---|---|---|
| 80% | ~1100 µs | ~80% | ~1900 µs | ~83% |
| 100% | 1000 µs | 100% | 1986 µs | 100% |

## Como configurar no FS-i6

1. Em *Functions setup → Dual rate/exp*, escolha o canal **CH2** (acelerador).
2. Configure uma posição com **rate 80%** e a outra com **rate 100%**, comutadas pela **SwA**. Confira no menu do seu rádio se a SwA pode ser escolhida para o D/R.
3. Com a SwA em **100%**, refaça a **calibração do rádio** no Mission Planner e, se for regravar, o **failsafe** do CH2.
4. Teste em bancada, com o barco preso: em *Dados de Voo*, com a SwA em 80%, o CH2 deve ir só até ~1100 e ~1900 µs.

## Cuidados

- O limite vale **só em Manual**. Em Auto e RTL (inclusive no RTL por bateria crítica), o barco pode usar 100%.
- O failsafe de rádio **não é afetado**: o valor gravado no receptor (~900 µs) continua abaixo de 950.
- No arquivo `usv_swa_bateria.param` (v6), a SwA não muda nenhum parâmetro; o que muda em relação à v5 é o failsafe de bateria ([cap. 3](03-bateria-failsafe.md)).
