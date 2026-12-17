# USV OceanEE

Barco não tripulado (USV) da **FURG (Oceanologia)**, desenvolvido em parceria com o **IFRS Campus Rio Grande** e usado também em atividades com os alunos do curso técnico.

![USV OceanEE navegando na Lagoa dos Patos](docs/img/usv-lagoa-dos-patos.jpg)

*USV OceanEE navegando na Lagoa dos Patos, em frente ao Museu Oceanográfico da FURG.*

## Sistema

- **Controladora:** Pixhawk 2.4.8 com ArduRover (`FRAME_CLASS = 2`, barco), configurada pelo Mission Planner.
- **Propulsão:** dois propulsores APISQUEEN com ESC embutido e bidirecional, em direção diferencial
  - esquerdo no MAIN OUT 1 (`SERVO1_FUNCTION = 73`)
  - direito no MAIN OUT 3 (`SERVO3_FUNCTION = 74`)
- **Rádio:** FlySky FS-i6 com receptor FS-iA6B (PPM no RCIN)
  - stick direito: CH2 = acelerador (com ré), CH1 = direção
  - SwD no CH5 = modos (Manual / RTL)
- **Telemetria:** TELEM 1 (57600 baud)
- **Navegação:** GPS e bússola nas portas GPS e I2C
- **Energia:** módulo de potência na porta POWER

## Guia do barco (comece por aqui)

O [**Guia do USV OceanEE**](docs/guia/README.md) explica, em linguagem simples e com gráficos e diagramas:

1. [O que é failsafe](docs/guia/01-failsafe.md)
2. [Responsividade, potência e consumo](docs/guia/02-responsividade-potencia-consumo.md)
3. [Bateria LiFePO4 e failsafe de bateria](docs/guia/03-bateria-failsafe.md)
4. [Chave SwD: troca de modos](docs/guia/04-swd-modos.md)
5. [Chave SwA: limitador de potência](docs/guia/05-swa-limitador.md)
6. [Diagramas de blocos e fluxogramas](docs/guia/06-diagramas.md)
7. [Ocorrência de 17/12: o rádio "parou"](docs/guia/07-ocorrencia-17-12.md)

## Arquivos

- [`parametros/`](parametros/): arquivos `.param` do Mission Planner. A tabela de versões está em [`parametros/VERSOES.md`](parametros/VERSOES.md). Em uso: **`usv_joystick_direito.param` (v2)**, testada na água em 17/12. Propostas para teste: v5 (`usv_final_gcs.param`) e v6 (`usv_swa_bateria.param`).
- [`docs/notas-pixhawk-rc.md`](docs/notas-pixhawk-rc.md): notas técnicas de trabalho (hardware, montagem, decisões e pendências).
- [`docs/graficos/`](docs/graficos/): gráficos usados no guia e nas notas (arrancada, inversão, corrente, rampa por versão, SwA e bateria).
- [`docs/links.md`](docs/links.md): links do diagrama de blocos e do relatório.
