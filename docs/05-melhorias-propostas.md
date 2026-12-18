# 5. Melhorias propostas

As demandas D1 a D6 do [capítulo 4](04-analise-de-resultados.md) levaram a duas propostas de configuração. Cada uma é tratada como uma **hipótese**: uma mudança que deve produzir um efeito esperado. A hipótese só é aceita depois de testada, primeiro na bancada e depois na água.

## 5.1 Das demandas às medidas

| Demanda | Medida | Parâmetro (antes → depois) | Em qual versão |
|---|---|---|---|
| D1. Queda curta de telemetria não deve parar o barco | Mais tempo antes do failsafe de telemetria | `FS_GCS_TIMEOUT` 5 → **10 s** | v5 e v6 |
| D1. Procedimento para retomar o controle | Retomar pela SwD; regras de operação da estação em terra (5.5) | — | Procedimento |
| D2. A chave de modos não pode desarmar | SwD só troca de modo | `RC5_OPTION` 153 → **0** | v5 e v6 |
| D3. Giro mais ágil | Rampa mais rápida | `MOT_SLEWRATE` 100 → **250 %/s** | v5 e v6 |
| D4. Mais potência | Teto de potência maior | `MOT_THR_MAX` 80 → **100%** | v5 e v6 |
| D4. Sem perder o controle do consumo | Limitador 80%/100% na chave SwA | Dual Rate do CH2 no rádio (nenhum parâmetro) | v6 |
| D5. Failsafe de bateria real | Limites para LiFePO4 4S | `BATT_LOW_VOLT` 8 → **12,0 V** (HOLD); `BATT_CRT_VOLT` 0 → **11,2 V** (RTL) | v6 |
| D6. Montagem e interferências | Antenas fora da caixa e separadas, bússola externa, cabos torcidos e separados, cintas isoladas (5.6) | `COMPASS_USEx` = 0 para a bússola interna, se houver duas | Montagem |

## 5.2 Hipótese 1: v5 (proposta pós-ensaio)

**Mudanças em relação à v2:** `MOT_THR_MAX` 80 → 100, `MOT_SLEWRATE` 100 → 250, `FS_GCS_TIMEOUT` 5 → 10, `RC5_OPTION` 153 → 0.

**Ideia:** corrigir **só o que foi observado** no ensaio, com o menor número de mudanças.

| Hipótese | Efeito esperado | Como verificar |
|---|---|---|
| H1. Rampa 250 + teto 100% devolvem a agilidade do giro | Inversão de 1,6 s para **0,8 s**; giro parecido com o controle original (linha azul do Gráfico 1, capítulo 4) | Bancada: cronometrar a inversão. Água: comparar o giro com o ensaio de 17/12 |
| H2. Timeout de 10 s evita paradas por quedas curtas de telemetria | Quedas de até 10 s não colocam o barco em HOLD | Bancada: tirar o USB por 5 s (não para) e por 12 s (para em HOLD) |
| H3. `RC5_OPTION` = 0 impede desarmar pela SwD | A SwD troca entre Manual e RTL, e o barco continua armado | Bancada: mover a SwD várias vezes e confirmar que continua armado |

**Riscos:**

- Com 100% de teto, a corrente pode quase **dobrar** no stick todo à frente. Isso reduz a autonomia e aquece ESC, cabos e bateria.
- A rampa rápida aumenta os **picos de corrente** nas inversões.
- O failsafe de bateria continua inútil (8 V).

## 5.3 Hipótese 2: v6 (proposta com mais potência, controle e segurança)

**Mudanças:** tudo da v5, mais:

- SwA no rádio como limitador: **80%** no uso normal e **100%** como reserva para manobras.
- Failsafe de bateria para LiFePO4 4S: abaixo de **12,0 V por 10 s → HOLD** e aviso; abaixo de **11,2 V por 10 s → RTL**.

**Ideia:** além de corrigir o observado, **prevenir** problemas que a análise apontou e que ainda não aconteceram: consumo alto a 100% e falta de aviso de bateria.

| Hipótese | Efeito esperado | Como verificar |
|---|---|---|
| H4. SwA em 80% reduz o consumo no uso normal | Corrente ~**51%** da corrente a 100% (modelo cúbico) | Bancada: CH2 vai só até ~1100/1900 µs com a SwA em 80%. Água: comparar a corrente do log nas duas posições |
| H5. O failsafe de bateria atua antes do corte do BMS | HOLD a 12,0 V e RTL a 11,2 V, antes do BMS cortar (~10 V) | Bancada com fonte ajustável: baixar a tensão e conferir o aviso e a mudança de modo |

<p class="leg-tit">Gráfico 4 – Efeito da chave SwA (80% / 100%) no comando e na corrente</p>

<p class="fig"><img src="img/grafico_5_swa_limitador.png" alt="Efeito da chave SwA (80% / 100%) no comando e na corrente"></p>

<p class="leg-fonte">Fonte: elaborado pelos autores (2026).</p>

<p class="leg-nota">Nota: com a SwA em 80%, o mesmo movimento do stick dá menos comando (esquerda) e, no fim do curso, a corrente cai para ~51% da máxima (direita). A rampa continua a mesma. Para H5, ver o Gráfico 3 (cap. 4): os limites de 12,0 V e 11,2 V ficam acima do corte do BMS.</p>

**Riscos:**

- O limite da SwA vale **só em Manual**. Em RTL o teto volta a ser 100%.
- Na LiFePO4, a tensão cai rápido perto do fim. Os limites de 12,0 V e 11,2 V precisam ser **confirmados com o multímetro** (`BATT_VOLT_MULT`) e com uma descarga real.
- Um RTL por bateria crítica precisa de GPS com fix no momento de armar.
- Há mais mudanças a testar de uma vez.

## 5.4 Por que duas versões

| | v5 | v6 |
|---|---|---|
| Objetivo | Corrigir o que foi **observado** | Corrigir o observado **e prevenir** o que a análise apontou |
| Mudanças em relação à v2 | 4 parâmetros | 4 parâmetros + 4 de bateria + SwA no rádio |
| Potência | 100% sempre disponível | 80% no dia a dia, 100% quando precisar |
| Bateria | Sem aviso (8 V) | HOLD a 12,0 V, RTL a 11,2 V |
| Risco de teste | Menor: poucas variáveis | Maior: mais coisas mudando juntas |

**Sequência de teste sugerida:** um passo de cada vez, para saber qual mudança causou cada efeito. Antes de cada etapa, preparar o barco conforme a seção 5.7.
1. **Bancada com a v5** (barco preso, hélices livres ou fora da água): H1, H2 e H3.
2. **Água com a v5**: comparar giro e consumo com o ensaio de 17/12.
3. **Bancada com a v6**: H4 e H5.
4. **Água com a v6**: uso normal em 80% e manobras em 100%, com o log ligado.
5. Escolher a versão de uso e registrar no capítulo de versões.

## 5.5 Medidas de operação (sem mudar parâmetros)

- **Não desligar o notebook nem soltar o rádio de telemetria** com o barco na água. Notebook na tomada ou com bateria cheia, e suspensão automática desativada.
- Prender o cabo USB do rádio de telemetria.
- **Antena do rádio FS-i6 (no solo):** a ponta da antena é a direção de **pior** sinal. Não apontar a ponta para o barco. Manter a antena de lado para ele, e o piloto em local alto e livre, sem gente ou veículos na frente.
- **Antena de telemetria no solo:** vertical, no alto (num tripé ou mastro curto), afastada do corpo, do notebook e de superfícies metálicas.
- **Antes de soltar o barco:** conferir no Mission Planner o RSSI e o ruído (*noise*) da telemetria. Se o ruído estiver alto ou o RSSI baixo perto da margem, corrigir as antenas antes de ir mais longe.
- **Se o barco parar sozinho:** olhar o modo no HUD. Se estiver em HOLD, baixar e subir a SwD num movimento rápido (~1 s).
- Registrar em cada ensaio: tensão antes e depois, duração, vento e o log do cartão SD.

## 5.6 Medidas de montagem: antenas e interferências

Os números dos itens se referem à Figura 4 (capítulo 1).

A Figura 8 compara a montagem usada no ensaio com a montagem proposta nesta seção.

<p class="leg-tit">Figura 8 – Montagem no ensaio de 17/12/2026 e montagem proposta das antenas</p>

<p class="fig"><img src="img/montagem_antes_depois.png" alt="Comparação entre a montagem do ensaio e a montagem proposta"></p>

<p class="leg-fonte">Fonte: (a) acervo do projeto (2026), quadro de vídeo; (b) ilustração gerada por IA (Gemini) a pedido dos autores (2026).</p>

<p class="leg-nota">Nota: a ilustração (b) é apenas esquemática. Ela mostra a ideia (antenas do receptor fora da maleta e a 90° entre si, telemetria afastada, GPS e bússola no mastro), mas não representa todos os detalhes do barco real. A pá de leme desenhada na popa não existe: o USV vira pela diferença de rotação entre os dois propulsores.</p>

**Receptor FS-iA6B (2,4 GHz, comando), itens 2 e 9**

- Levar as **pontas das duas antenas** (os ~3 cm finais, a parte sem blindagem) para fora da caixa ou para a tampa, o mais **alto** possível acima da água.
- Deixar as duas pontas a **90° uma da outra** (uma vertical, outra horizontal), para não perder sinal quando o barco gira.
- Afastar as pontas pelo menos ~5 cm de metal, bateria, cabos de potência e cintas metálicas. Não dobrar o cabo coaxial em ângulo vivo.
- Se precisar passar pela tampa, usar prensa-cabo e manter a ponta para fora, protegida da água por um tubo plástico fino.

**Rádio de telemetria do barco, item 3**

- Antena **vertical, fora da caixa e no alto**, de preferência no mastro, mas abaixo do GPS e afastada dele.
- Manter **distância das antenas do receptor**, idealmente 20 cm ou mais, para o rádio de telemetria não ensurdecer o receptor.
- Conferir qual é a frequência do par (433 ou 915 MHz) e a potência configurada. Usar só a potência necessária e respeitar a faixa permitida.

**GPS e bússola (mastro)**

- GPS no topo do mastro, com céu livre e sem antenas encostadas nele.
- Usar só a **bússola externa** do mastro: se o Mission Planner mostrar duas, desativar a interna (`COMPASS_USEx` = 0). Conferir antes qual é qual em *Hardware Obrigatório → Bússola*.
- **Recalibrar a bússola** com o barco montado na configuração final, longe de carros e estruturas metálicas.

**Cabos e cintas, itens 7 e 8**

- **Torcer juntos** os pares positivo e negativo da bateria e dos propulsores. O campo magnético de um anula o do outro, e isso reduz o efeito sobre a bússola e o ruído nos sinais.
- Passar os cabos de sinal (PPM, servos, telemetria, GPS) **separados** dos cabos de potência. Se tiverem que se cruzar, que seja a 90°.
- **Cintas metálicas:** a fixação por chapa metálica fina fica mantida. Isolar as bordas e os pontos de contato (fita isolante ou termorretrátil), garantir que nenhuma encoste nos terminais da bateria ou em placas e mantê-las longe das antenas e da bússola. Se forem de aço, ficar ainda mais longe da bússola.

**Como verificar (bancada e margem)**

1. Com o barco preso e montado, conferir no Mission Planner que a bússola externa aponta o rumo certo, com os propulsores parados e depois girando. Se o rumo mudar com a potência, ainda há interferência magnética.
2. **Teste de alcance em terra:** barco parado e desarmado, afastar-se com o rádio até perto do limite esperado e conferir que não há failsafe de rádio. Repetir girando o barco.
3. Com a telemetria ligada, conferir o RSSI e o ruído no Mission Planner a várias distâncias.

## 5.7 Como aplicar cada proposta (passo a passo)

As hipóteses H1 a H5 só podem ser testadas se a proposta for **carregada no Pixhawk e no rádio do mesmo jeito por todos**. Esta seção diz o que fazer em cada versão e qual demanda cada passo atende. Assim, quem for preparar o barco sabe por que está fazendo cada ajuste.

| Passo | v5 | v6 | Atende |
|---|---|---|---|
| A. Carregar o arquivo de parâmetros | `usv_final_gcs.param` | `usv_swa_bateria.param` | D1, D2, D3, D4, D5 |
| B. Configurar a SwD (modos) no rádio | Sim | Sim | D1, D2 |
| C. Configurar a SwA (limitador 80/100%) no rádio | Não | Sim | D4 |
| D. Calibrar o rádio e conferir o failsafe | Sim | Sim (com a SwA em 100%) | Segurança |

### A. Carregar o arquivo de parâmetros (Mission Planner)

**Por quê:** é o arquivo que muda potência, rampa, tempo do failsafe de telemetria, a função da chave do CH5 e, na v6, os limites de bateria.

1. Conectar o Pixhawk ao Mission Planner (USB ou telemetria), com o barco **desarmado** e os propulsores fora da água ou com o barco preso.
2. *Config/Tuning → Full Parameter List → Load from file* e escolher o arquivo da versão.
3. Clicar em **Write Params**, esperar a confirmação e **reiniciar** o Pixhawk.
4. Conferir na lista: `MOT_THR_MAX` = 100, `MOT_SLEWRATE` = 250, `FS_GCS_TIMEOUT` = 10, `RC5_OPTION` = 0. Na v6, conferir também `BATT_LOW_VOLT` = 12, `BATT_CRT_VOLT` = 11,2, `BATT_FS_LOW_ACT` = 2 (Hold) e `BATT_FS_CRT_ACT` = 1 (RTL).

### B. Configurar a SwD no FS-i6 (v5 e v6)

Posição da SwD, dos botões OK e CANCEL e do stick direito: Figura 3 (capítulo 1).

**Por quê:** com `RC5_OPTION` = 0, o CH5 deixa de armar e desarmar (D2) e passa a servir **só** para trocar o modo. A SwD vira o jeito rápido de sair do HOLD (D1). No Pixhawk nada mais muda: `MODE_CH` = 5, `MODE1` = Manual (CH5 ~1000) e `MODE6` = RTL (CH5 ~2000).

1. No rádio, segurar **OK** e entrar em *Functions setup → Aux. channels*.
2. Em **Channel 5**, escolher **SwD** com UP/DOWN.
3. Segurar **CANCEL** para salvar.
4. No Mission Planner, em *Ajuste Inicial → Calibração de Rádio*, conferir: SwD **para cima** dá Radio 5 em ~1000 (**Manual**) e **para baixo** dá ~2000 (**RTL**). Se estiver ao contrário, inverter em *Functions setup → Reverse → Ch5*.
5. Treinar o movimento de retomada: **baixar e subir** a SwD rápido (~1 s). Se a chave ficar embaixo, o barco começa o RTL.

### C. Configurar a SwA no FS-i6 (só v6)

Posição da SwA: Figura 3 (capítulo 1).

**Por quê:** o ArduRover não tem como trocar o `MOT_THR_MAX` por uma chave durante a operação. Por isso o limitador de 80% (D4, hipótese H4) é feito **no rádio**, com o Dual Rate do acelerador (CH2). O arquivo da v6 já deixa o teto em 100% para as manobras.

1. *Functions setup → Dual rate/exp*, canal **CH2**.
2. Uma posição da **SwA** com rate **80%** (uso normal) e a outra com **100%** (reserva para manobras). Conferir no menu se a SwA pode ser escolhida para o Dual Rate.
3. Deixar a SwA em **100%** antes do passo D.

Como fica o comando, com `RC2_TRIM` = 1492, `RC2_MIN` = 1000 e `RC2_MAX` = 1986:

| SwA | Stick todo à frente | Comando à frente | Stick todo para trás | Comando em ré |
|---|---|---|---|---|
| 80% | ~1100 µs | ~80% | ~1900 µs | ~83% |
| 100% | 1000 µs | 100% | 1986 µs | 100% |

**Atenção:** o limite da SwA vale **só em Manual**. Em RTL o teto volta a ser 100%.

### D. Calibrar o rádio e conferir o failsafe (v5 e v6)

**Por quê:** a calibração ensina ao Pixhawk o curso completo dos sticks. Feita com a SwA em 80%, ele acharia que 80% é o máximo. O failsafe de rádio depende do valor que o receptor manda quando perde o sinal.

1. Com a SwA em **100%** (na v6), fazer *Ajuste Inicial → Calibração de Rádio* no Mission Planner.
2. Conferir que o valor de failsafe gravado no receptor (~900 µs no CH2) fica **abaixo** do `FS_THR_VALUE` = 950. Gravar o failsafe do receptor também com a SwA em 100%.
3. Teste em bancada, com o barco preso: desligar o transmissor e confirmar que o barco entra em **HOLD** em até 1,5 s.

> ⚠️ **Antes de qualquer teste na água:** bancada com o barco preso, conferir o sentido dos propulsores, a ré, o failsafe de rádio (desligar o transmissor → HOLD), o failsafe de telemetria e o comportamento da SwD. Cuidado ao armar: as hélices giram com qualquer comando fora do centro.
