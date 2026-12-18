# 4. Análise de resultados

Cada constatação do [capítulo 3](03-testes-e-constatacoes.md) é analisada em três passos:

1. **Era esperado?** Ou seja, o comportamento estava previsto na configuração?
2. **Por quê:** a análise de funcionamento, isto é, qual parte do sistema produziu o efeito.
3. **Demanda:** o que precisa mudar. As soluções ficam no [capítulo 5](05-melhorias-propostas.md).

## 4.1 Resumo

| Nº | Constatação | Era esperado? | Causa | Demanda |
|---|---|---|---|---|
| C1 | Comando pelo stick direito funcionou | **Sim** | Mapeamento da v2 | Manter |
| C2 | Telemetria caiu → barco parou e ignorou os sticks | **Sim**, pela configuração, mas a equipe **não sabia** | Failsafe de telemetria (5 s → HOLD) | D1, D2 |
| C3 | Giro mais fraco e mais lento | **Sim**, pela configuração | Teto 80% e rampa 100 %/s | D3, D4 |
| C4 | 13,2 V após o uso | **Sim** | Platô da LiFePO4 | D5 |
| C5 | Antenas, bússola, cintas metálicas e cabos em posição desfavorável | Não causou falha observada | Montagem: risco de interferência e perda de alcance | D6 |

## 4.2 Análise de cada constatação

### C1. Comando pelo stick direito

- **Era esperado?** Sim.
- **Por quê:** a v2 passou o acelerador do CH3 para o CH2 (`RCMAP_THROTTLE` = 2, `RC2_REVERSED` = 1, `RC2_DZ` = 30). Centro do stick = parado, abaixo do centro = ré. A direção diferencial (`SERVO1_FUNCTION` = 73 esquerdo, `SERVO3_FUNCTION` = 74 direito) respondeu certo.

- **Demanda:** nenhuma. Manter nas próximas versões.

### C2. "O rádio parou" quando a telemetria caiu

- **Era esperado?** **Sim, pela configuração.** Estava programado, mas a equipe não esperava por isso.
- **Por quê:** na v2, `FS_GCS_ENABLE` = 1 e `FS_GCS_TIMEOUT` = 5 s. Depois de 5 s sem telemetria, o Pixhawk executa `FS_ACTION` = 2, que é **HOLD**. Em HOLD os propulsores param e os **sticks são ignorados**. O rádio continuava funcionando: é justamente ele que tira o barco do HOLD, trocando o modo na SwD.

```
Notebook desligado / USB solto
        │
        ▼  5 s (v2)
Failsafe de telemetria ──► HOLD ──► sticks ignorados ──► "o rádio parou"
```

- **Agravante:** com `RC5_OPTION` = 153, a SwD também arma e desarma. Levar a chave para cima (Manual) para retomar o controle **pode desarmar o barco**, que então precisa ser rearmado pelo stick. *A confirmar em bancada.*

- **Como confirmar no log:** deve aparecer "GCS Failsafe" seguido de "Hold". Se aparecer "Radio Failsafe", a causa seria outra (alcance ou antenas do receptor).

- **Demandas:**
  - **D1:** quedas curtas de telemetria não devem parar o barco, e a equipe precisa de um procedimento claro para retomar o controle.
  - **D2:** a chave de modos não pode desarmar o barco.

### C3. Giro mais fraco e mais lento

- **Era esperado?** **Sim, pela configuração.**
- **Por quê:** dois limites somados.
  - `MOT_THR_MAX` = 80%: o Pixhawk nunca manda mais que 80% aos propulsores.
  - `MOT_SLEWRATE` = 100 %/s: o comando só muda 100% por segundo. No giro sobre o eixo, um propulsor vai de +80% a −80%, o que leva **1,6 s**. Quase 1 s desse tempo fica perto de zero, onde a hélice quase não empurra.

| Situação | v2 (ensaio) |
|---|---|
| Arrancada de 0 ao máximo | 0,8 s (até 80%) |
| Inversão de frente total para ré total | 1,6 s |
| Tempo perto de zero na inversão | ~1 s |

<p class="leg-tit">Gráfico 1 – Arrancada e inversão do comando dos propulsores: v2 (ensaio) e propostas v5 e v6</p>

<p class="fig"><img src="img/grafico_4_rampa_versoes.png" alt="Arrancada e inversão do comando dos propulsores: v2 (ensaio) e propostas v5 e v6"></p>

<p class="leg-fonte">Fonte: elaborado pelos autores (2026).</p>

<p class="leg-nota">Nota: a linha cinza tracejada é a v2, usada no ensaio: a inversão leva 1,6 s e passa quase 1 s na faixa sem empuxo útil (faixa vermelha). As outras linhas são as propostas do capítulo 5.</p>

- **Cuidado na análise:** subir o teto de 80% para 100% quase **dobra a corrente**. Pelo modelo da hélice, a corrente cresce com o cubo do comando: 80% de comando consome ~51% da corrente de 100%.

<p class="leg-tit">Gráfico 2 – Corrente relativa em função do comando do propulsor (modelo ideal de hélice)</p>

<p class="fig"><img src="img/grafico_3_corrente.png" alt="Corrente relativa em função do comando do propulsor (modelo ideal de hélice)"></p>

<p class="leg-fonte">Fonte: elaborado pelos autores (2026).</p>

<p class="leg-nota">Nota: os últimos 20% de comando quase dobram a corrente (~1,95×). Modelo idealizado; os valores reais devem vir do log (BAT.Curr).</p>

- **Demandas:**
  - **D3:** mais agilidade no giro (rampa mais rápida).
  - **D4:** mais potência disponível, mas **sem perder o controle do consumo**.

### C4. 13,2 V após o uso

- **Era esperado?** **Sim.**
- **Por quê:** a LiFePO4 mantém a tensão quase constante na maior parte da descarga, perto de 3,2–3,3 V por célula, ou cerca de 13 V em 4S. A queda só fica rápida perto do fim. Por isso 13,2 V indica carga razoável, mas não diz com precisão quanto falta.

- **Achado da análise:** a v2 (assim como a v1 e a v5) usa `BATT_LOW_VOLT` = 8 V. O BMS corta a bateria por volta de 10 V, e o Pixhawk é alimentado por ela. O barco desliga antes de chegar a 8 V, então **o failsafe de bateria nunca atuaria**. Hoje o barco não tem aviso nenhum de bateria baixa.

<p class="leg-tit">Gráfico 3 – Curva típica de tensão da bateria LiFePO4 4S e limites de failsafe</p>

<p class="fig"><img src="img/grafico_6_bateria_lifepo4.png" alt="Curva típica de tensão da bateria LiFePO4 4S e limites de failsafe"></p>

<p class="leg-fonte">Fonte: elaborado pelos autores (2026).</p>

<p class="leg-nota">Nota: a tensão fica quase plana e despenca no fim. Os 13,2 V medidos após o ensaio ficam no platô. O alarme de 8 V das versões v1, v2 e v5 está abaixo do corte do BMS (~10 V). As linhas de 12,0 V e 11,2 V são os limites propostos na v6 (capítulo 5). Curva típica, a confirmar com uma descarga real desta bateria.</p>

- **Pendências de medição:** tensão do Mission Planner x multímetro (`BATT_VOLT_MULT` = 10,1) e capacidade real da bateria (`BATT_CAPACITY` = 3300 mAh no arquivo).

- **Demanda D5:** failsafe de bateria ajustado para LiFePO4 4S, que avise e traga o barco de volta antes do corte do BMS.

### C5. Montagem, antenas e interferências

- **Era esperado?** Não se aplica. Nenhuma falha foi atribuída à montagem, mas a análise aponta riscos latentes de **rádio** e de **interferência**:

| Elemento | Situação observada | Risco | Por quê |
|---|---|---|---|
| Antenas do receptor FS-iA6B (2,4 GHz) | Dentro da caixa, junto da bateria e dos cabos de potência | Menos alcance; **failsafe de rádio** mais cedo | Metal, bateria e cabos perto da ponta ativa da antena (os ~3 cm finais) bloqueiam e desafinam o sinal. A água absorve muito os 2,4 GHz, então antena baixa, perto da linha d'água, perde alcance |
| Antena de telemetria do barco | Dentro da maleta fechada (vídeo do ensaio) | Quedas de telemetria (→ HOLD em 5 ou 10 s) | Mesmo motivo. Além disso, um rádio de telemetria potente (centenas de mW) muito perto do receptor de 2,4 GHz pode "ensurdecer" o receptor, mesmo em outra faixa |
| Bússola interna do Pixhawk | A poucos centímetros dos cabos da bateria | Rumo errado; RTL em direção errada | Corrente contínua alta gera campo magnético. A 100% de potência a corrente quase dobra, e o desvio também |
| Cintas de chapa metálica | Prendem a bateria e alguns componentes | Curto-circuito; desvio da bússola; sombra nas antenas | Se forem de aço, são magnéticas. Metal perto de antena muda o diagrama de irradiação. Borda de metal pode gastar o isolamento de um cabo |
| GPS no mastro | No alto, fora da caixa | Baixo, se o mastro estiver livre | Precisa de céu aberto. Antenas de telemetria encostadas no GPS podem atrapalhar a recepção |
| Cabos de sinal (PPM, servos, telemetria) | Na mesma placa dos cabos de potência | Ruído no comando dos propulsores | Cabos de potência paralelos e próximos induzem ruído nos de sinal |

- **Demanda D6:** corrigir a montagem e o posicionamento das antenas **antes** de aumentar a potência, e medir a qualidade dos enlaces (alcance e RSSI).

## 4.3 Aprendizados

1. **"O barco não obedece" nem sempre é falha do rádio.** Primeiro olhar o **modo** no HUD. Em HOLD e RTL os sticks são ignorados por projeto.
2. A telemetria virou um **ponto único de parada**: o notebook ou o cabo USB podiam parar o barco.
3. Uma mesma chave com duas funções (modo e armar) é **perigosa em emergência**.
4. **Limites de segurança** (teto e rampa) têm um custo de manobrabilidade que só apareceu na água.
5. Parâmetros herdados (8 V de bateria) precisam ser **revisados para o hardware real**.
6. **Antena e interferência** são parte do projeto, não detalhe de montagem: definem o alcance do rádio e da telemetria e a confiança da bússola.
7. Sem **log e medições**, a análise depende da percepção da equipe. Os próximos ensaios precisam registrar dados.
