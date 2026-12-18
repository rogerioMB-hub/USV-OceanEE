# 1. Apresentação do sistema

> Documentação da equipe do projeto USV · FURG (Oceanologia) em parceria com o IFRS Campus Rio Grande · **versão de 18/12/2026**

## O que é o USV

O USV (*Unmanned Surface Vehicle*, veículo de superfície não tripulado) é um barco pequeno, de **casco duplo** (catamarã), comandado a distância por rádio. Ele foi pensado para coleta de dados e para atividades de ensino, e já navegou na Lagoa dos Patos, em frente ao Museu Oceanográfico da FURG.


<p class="leg-tit">Figura 1 – USV navegando na Lagoa dos Patos, em frente ao Museu Oceanográfico da FURG (17/12/2026)</p>

<p class="fig"><img src="img/usv-lagoa-dos-patos.jpg" alt="USV navegando na Lagoa dos Patos, em frente ao Museu Oceanográfico da FURG (17/12/2026)"></p>

<p class="leg-fonte">Fonte: acervo do projeto (2026).</p>

## Como ele funciona, em uma frase

O piloto, em terra, comanda o barco por um **rádio controle**. No barco, um **piloto automático (Pixhawk)** recebe esse comando, confere o GPS, a bateria e as comunicações, e decide quanto cada um dos **dois propulsores** deve empurrar. Para fazer curva, um propulsor empurra mais que o outro (direção diferencial, como num tanque de guerra).

## Diagrama de blocos

<p class="leg-tit">Figura 2 – Diagrama de blocos do USV</p>

<p class="fig"><img src="img/diagrama_blocos.png" alt="Diagrama de blocos do USV"></p>

<p class="leg-fonte">Fonte: elaborado pelos autores (2026). Fotos dos componentes: acervo do projeto (receptor, botão, bateria, módulo de potência, XT60, caixa de distribuição) e AliExpress (rádio FS-i6, Pixhawk, propulsor, GPS, rádio de telemetria).</p>

<p class="leg-nota">Nota: imagens de produto do AliExpress são de uso interno da equipe e devem ser trocadas antes de qualquer publicação.</p>

## O rádio de comando (FlySky FS-i6)

Todo o comando do barco fica no **stick direito**, e só duas chaves são usadas: a **SwD**, que troca o modo, e a **SwA**, que é o limitador de potência e existe só na v6 (Figura 3). Os capítulos 2 e 5 fazem referência a esta figura.

<p class="leg-tit">Figura 3 – Rádio FlySky FS-i6: stick e chaves usados no USV</p>

<p class="fig"><img src="img/radio_fsi6_comandos.png" alt="Rádio FlySky FS-i6: stick e chaves usados no USV"></p>

<p class="leg-fonte">Fonte: adaptado de AliExpress (2026).</p>

<p class="leg-nota">Nota: imagem de produto para uso interno da equipe; trocar por foto do rádio do projeto antes de publicar.</p>

O barco tem **dois enlaces sem fio independentes**:

- **Rádio de comando (2,4 GHz):** é por ele que o piloto controla o barco. É o enlace **essencial**.
- **Telemetria:** liga o barco ao notebook, para acompanhar posição, bateria e mensagens, e para configurar. O barco **navega sem ele**, mas, se a telemetria cair, o Pixhawk aciona um failsafe (cap. 2).

## Onde fica cada componente na caixa estanque

<p class="leg-tit">Figura 4 – Caixa estanque do USV com os componentes numerados (17/12/2026, 16h10)</p>

<p class="fig"><img src="img/caixa_rotulada.png" alt="Caixa estanque do USV com os componentes numerados (17/12/2026, 16h10)"></p>

<p class="leg-fonte">Fonte: acervo do projeto (2026), adaptado pelos autores.</p>

<p class="leg-nota">Nota: os números ligam a foto ao diagrama de blocos (Figura 2) e à tabela de componentes. Os pontos de atenção (antenas 3 e 9 e bússola interna) são analisados nos capítulos 4 e 5. A identificação dos itens 5 e 9 deve ser conferida pela equipe.</p>

## Componentes

| Bloco | Componente | Função | Onde liga no Pixhawk |
|---|---|---|---|
| Estação em terra | Rádio FlySky FS-i6 | Comando do barco. Stick direito: CH1 direção, CH2 acelerador com ré. Chave SwD (CH5): Manual / RTL | (sem fio, até o receptor) |
| Estação em terra | Notebook com Mission Planner | Configuração dos parâmetros e acompanhamento em tempo real | (sem fio, pela telemetria) |
| Estação em terra | Rádio de telemetria (USB) | Liga o notebook ao barco | USB do notebook |
| Comunicação | Receptor FS-iA6B | Recebe o comando do rádio e repassa ao Pixhawk | RCIN (sinal PPM) |
| Comunicação | Rádio de telemetria (barco) | Par do módulo USB, a 57600 bps | TELEM 1 |
| Controle | Pixhawk 2.4.8 com ArduRover | Piloto automático: lê sensores, aplica modos e failsafes, comanda os propulsores | (central) |
| Navegação | GPS + bússola | Posição e rumo; necessários para o RTL | GPS e I2C |
| Controle | Botão de segurança | Libera as saídas dos motores | SWITCH |
| Energia | Bateria LiFePO4 4S, 12,8 V, com BMS | Alimenta tudo. O BMS corta a saída por volta de 10 V | — |
| Energia | Módulo de potência | Leva 5 V ao Pixhawk e mede tensão e corrente da bateria | POWER |
| Energia | Conectores XT60 e caixa de distribuição APISQUEEN (12 V) | Ligam a bateria ao módulo de potência e dividem a alimentação entre os dois propulsores | — |
| Propulsão | Propulsor esquerdo APISQUEEN (ESC embutido, com ré) | Empuxo do lado esquerdo | MAIN OUT 1 |
| Propulsão | Propulsor direito APISQUEEN (ESC embutido, com ré) | Empuxo do lado direito | MAIN OUT 3 |

## Versões da configuração (arquivos de parâmetros)

| Versão | Arquivo | Situação | Em resumo |
|---|---|---|---|
| **v2** | `usv_joystick_direito.param` | **Em uso**: testada na Lagoa dos Patos em 17/12 | Comando todo no stick direito, com ré. Potência até 80%, resposta suave |
| v5 | `usv_final_gcs.param` | **Proposta 1** (pós-ensaio), para teste | Corrige rampa e potência: até 100%, resposta mais rápida |
| v6 | `usv_swa_bateria.param` | **Proposta 2**, para teste | v5 + chave SwA (80% / 100%) + failsafe de bateria que funciona |

---
