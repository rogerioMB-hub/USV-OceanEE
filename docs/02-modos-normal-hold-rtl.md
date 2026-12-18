# 2. Modos de operação: normal, HOLD e RTL

> Documentação da equipe do projeto USV · **versão de 18/12/2026**

## Os três estados do barco

A posição da chave SwD e do stick direito no rádio está na Figura 3 (capítulo 1).

| Modo | O que o barco faz | Os sticks funcionam? | Como se entra | Como se sai |
|---|---|---|---|---|
| **MANUAL** (normal) | Obedece ao rádio: frente, ré e curva pelo stick direito | **Sim** | Chave SwD para cima | Pela chave ou por um failsafe |
| **HOLD** | Para os propulsores e fica parado (deriva com vento e corrente) | **Não** | Automaticamente, por um failsafe | Piloto troca o modo na SwD (precisa haver sinal de rádio) |
| **RTL** (*Return To Launch*) | Volta sozinho, pelo GPS, em linha reta, ao ponto onde foi armado, a ~1 m/s | **Não** | Chave SwD para baixo, ou bateria crítica (só v6) | Piloto leva a SwD para cima (Manual) |

Em **HOLD** e **RTL** quem pilota é o Pixhawk: os sticks são ignorados. Mas o rádio continua mandando no **modo**. Por isso, desde que haja sinal, o piloto sempre pode retomar o controle pela SwD.

> ⚠️ O RTL **não desvia de obstáculos**: o barco volta em linha reta. Só use com o caminho livre. Ele também precisa de GPS com sinal no momento em que o barco foi armado, porque é esse o "ponto de casa".

## O que acontece em cada situação, por versão

| Situação | v2 (em uso) | v5 (proposta 1) | v6 (proposta 2) |
|---|---|---|---|
| Rádio sem sinal por 1,5 s | **HOLD** | **HOLD** | **HOLD** |
| Telemetria sem conexão | **HOLD** após **5 s** | **HOLD** após **10 s** | **HOLD** após **10 s** |
| Bateria abaixo de 12,0 V por 10 s | nada (alarme em 8 V, nunca atua) | nada (igual à v2) | **HOLD** + aviso |
| Bateria abaixo de 11,2 V por 10 s | nada | nada | **RTL** |
| Bateria chega a ~10 V | BMS corta: **tudo desliga**, sem aviso | igual | só se o barco não chegou antes |
| SwD para baixo | **RTL** e também **arma** o barco ⚠️ | **RTL** | **RTL** |
| SwD para cima | **MANUAL** e também **desarma** o barco ⚠️ | **MANUAL** | **MANUAL** |
| Potência máxima / rampa | 80% / 100 %/s | 100% / 250 %/s | 100% (80% com a SwA) / 250 %/s |

> ⚠️ **Na v2 (em uso), a chave do CH5 também arma e desarma** (`RC5_OPTION` = 153). Ao levar a SwD para cima (Manual) para retomar o controle depois de um HOLD, o barco pode ficar **desarmado** e precisar ser rearmado pelo stick. Isso deve ser **verificado em bancada** antes da próxima saída; a v5 e a v6 corrigem (`RC5_OPTION` = 0).

## Fluxograma

O fluxograma mostra o ciclo de verificação que o Pixhawk faz o tempo todo enquanto o barco está armado, e como o piloto retoma o controle. As decisões marcadas *"só v6"* não existem na v2 nem na v5: nessas versões, o caminho segue direto pelo "Não".

<p class="leg-tit">Figura 5 – Fluxograma dos modos normal, HOLD e RTL nas versões v2, v5 e v6</p>

<p class="fig"><img src="img/fluxo_modos.png" alt="Fluxograma dos modos normal, HOLD e RTL nas versões v2, v5 e v6"></p>

<p class="leg-fonte">Fonte: elaborado pelos autores (2026).</p>


## Como retomar o controle (resumo para o piloto)

1. Olhe o modo no HUD do Mission Planner ou repare se o barco parou de obedecer.
2. **Se estiver em HOLD:** baixe e suba a SwD num movimento rápido (~1 s). O barco volta para MANUAL (SwD para cima). Se a chave ficar embaixo, ele começa o RTL.
3. **Se estiver em RTL pela chave:** basta subir a SwD.
4. **Se o rádio estiver sem sinal:** nada funciona pela chave. Aproxime-se do barco com o rádio até o sinal voltar e então faça o passo 2. Segure o rádio com a antena **de lado** para o barco (a ponta da antena é a direção de pior sinal), em local alto e livre.
5. **Na v2:** depois do passo 2 ou 3, confira se o barco continua **armado**. Se não, rearme pelo stick direito (centro vertical, todo para a direita, por 2 s).
