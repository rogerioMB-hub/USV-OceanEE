# USV OceanEE

Barco não tripulado (USV) desenvolvido no **IFRS Campus Rio Grande**, em parceria com a **FURG (Oceanologia)**, e usado também em atividades com os alunos do curso técnico.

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

## Arquivos

- [`parametros/`](parametros/): arquivos `.param` do Mission Planner. A tabela de versões está em [`parametros/VERSOES.md`](parametros/VERSOES.md). Em uso: **`usv_final_gcs.param` (v5)**.
- [`docs/notas-pixhawk-rc.md`](docs/notas-pixhawk-rc.md): anotações de hardware, ligações, operação, failsafe e responsividade.
- Gráficos: [arrancada](docs/graficos/grafico_1_arrancada.png), [inversão](docs/graficos/grafico_2_inversao.png) e [corrente x potência 80–100%](docs/graficos/grafico_3_corrente.png), explicados nas notas.
- [`docs/links.md`](docs/links.md): links do diagrama de blocos e do relatório.
