# Documentação da equipe do USV

FURG (Oceanologia) em parceria com o IFRS Campus Rio Grande · versão de 18/12/2026

PDF para leitura e compartilhamento: [USV_documentacao.pdf](USV_documentacao.pdf)

| Cap. | Título | Conteúdo |
|---|---|---|
| 1 | [Apresentação do sistema](01-apresentacao-do-sistema.md) | O que é o USV, diagrama de blocos, rádio FS-i6, caixa estanque, componentes e versões |
| 2 | [Modos Normal, HOLD e RTL](02-modos-normal-hold-rtl.md) | Fluxograma, quadro explicativo e tabela das versões v2, v5 e v6 |
| 3 | [Testes e constatações](03-testes-e-constatacoes.md) | Fatos do ensaio de 17/12/2026 (C1 a C5) |
| 4 | [Análise de resultados](04-analise-de-resultados.md) | Era esperado? Por quê? Demandas D1 a D6 |
| 5 | [Melhorias propostas](05-melhorias-propostas.md) | Hipóteses v5 e v6, medidas de operação e montagem, passo a passo |

## Como regerar o PDF

```
pip install markdown weasyprint
python3 docs/fontes/gerar_pdf.py
```

Os scripts em `fontes/` geram o diagrama de blocos (`blocos.py`), o fluxograma (`modos.py` + `flib.py`), a foto da caixa rotulada (`caixa.py`), a figura do rádio (`radio.py`) e os gráficos. Os prompts usados para a imagem de abertura estão em `fontes/prompts-imagens.md`.
