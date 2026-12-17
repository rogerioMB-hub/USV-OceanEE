# Guia do USV OceanEE

Material de apoio para quem vai operar ou estudar o barco. Cada capítulo explica um assunto em linguagem simples, com gráficos e diagramas. Não é preciso ser engenheiro eletricista para acompanhar.

📄 **Versão em PDF para compartilhar:** [Guia_USV_OceanEE.pdf](Guia_USV_OceanEE.pdf) (gerada em 17/12/2026; refazer quando o guia mudar).

| # | Capítulo | Em uma frase |
|---|---|---|
| 1 | [O que é failsafe](01-failsafe.md) | O que o barco faz sozinho quando perde o comando |
| 2 | [Responsividade, potência e consumo](02-responsividade-potencia-consumo.md) | Por que mexemos na rampa e na potência, e quanto isso custa em corrente |
| 3 | [Bateria LiFePO4 e failsafe de bateria](03-bateria-failsafe.md) | Por que o alarme de 8 V nunca funcionaria e o que a v6 propõe |
| 4 | [Chave SwD: troca de modos](04-swd-modos.md) | Para que serve, como configurar e como retomar o controle |
| 5 | [Chave SwA: limitador de potência](05-swa-limitador.md) | Proposta de 80% para o dia a dia e 100% como reserva |
| 6 | [Diagramas de blocos e fluxogramas](06-diagramas.md) | Como tudo se liga, nas propostas v5 e v6 |
| 7 | [Ocorrência de 17/12: o rádio "parou"](07-ocorrencia-17-12.md) | O que aconteceu quando a telemetria caiu e como evitar |

**Versões dos parâmetros citadas no guia** (detalhes em [parametros/VERSOES.md](../../parametros/VERSOES.md)):

| Versão | Arquivo | Situação |
|---|---|---|
| v1 | `usv.param` | Original, lida da placa |
| **v2** | `usv_joystick_direito.param` | **Em uso**: testada na água em 17/12 |
| v5 | `usv_final_gcs.param` | Proposta 1, pós-ensaio: corrige rampa e potência (falta testar) |
| v6 | `usv_swa_bateria.param` | Proposta 2: mais potência, controle e segurança (falta testar) |

> ⚠️ **Regra de ouro:** qualquer arquivo de parâmetros novo é testado **primeiro em bancada, com o barco preso**, e só depois na água.
