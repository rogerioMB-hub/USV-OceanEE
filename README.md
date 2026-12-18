# USV

Barco não tripulado (USV) da **FURG (Oceanologia)**, desenvolvido em parceria com o **IFRS Campus Rio Grande** e usado também em atividades com os alunos do curso técnico.

![USV navegando na Lagoa dos Patos](docs/img/usv-lagoa-dos-patos.jpg)

*USV navegando na Lagoa dos Patos, em frente ao Museu Oceanográfico da FURG.*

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

## Documentação da equipe (comece por aqui)

A [**documentação da equipe**](docs/README.md) descreve o sistema, o ensaio de 17/12/2026 e as melhorias propostas, em formato de relatório técnico. Para ler ou compartilhar, use o PDF: [`docs/USV_documentacao.pdf`](docs/USV_documentacao.pdf).

1. [Apresentação do sistema](docs/01-apresentacao-do-sistema.md): diagrama de blocos, rádio FS-i6 (SwA, SwD, stick direito) e caixa estanque
2. [Modos Normal, HOLD e RTL](docs/02-modos-normal-hold-rtl.md): fluxograma e failsafes das versões v2, v5 e v6
3. [Testes e constatações](docs/03-testes-e-constatacoes.md): o que foi observado no ensaio de 17/12/2026
4. [Análise de resultados](docs/04-analise-de-resultados.md): era esperado? por quê? demandas D1 a D6
5. [Melhorias propostas](docs/05-melhorias-propostas.md): hipóteses v5 e v6, montagem, antenas e passo a passo

## Arquivos

- [`parametros/`](parametros/): arquivos `.param` do Mission Planner. A tabela de versões está em [`parametros/VERSOES.md`](parametros/VERSOES.md). Em uso: **`usv_joystick_direito.param` (v2)**, testada na água em 17/12. Propostas para teste: v5 (`usv_final_gcs.param`) e v6 (`usv_swa_bateria.param`).
- [`docs/img/`](docs/img/): figuras e gráficos da documentação.
- [`docs/fontes/`](docs/fontes/): scripts que geram diagramas, fluxograma, gráficos e o PDF (`python3 docs/fontes/gerar_pdf.py`).

> O guia anterior (capítulos 01 a 07, de 17/12) foi substituído por esta documentação. Ele continua guardado no branch [`guia-antigo-2026-12-17`](../../tree/guia-antigo-2026-12-17).
>
> Algumas fotos de componentes no diagrama de blocos e no rádio vêm de anúncios do AliExpress, para uso interno da equipe. Trocar por fotos próprias antes de publicar.
