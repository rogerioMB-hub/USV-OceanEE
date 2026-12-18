"""Gera o PDF da documentação da equipe do USV.

Uso:  python3 fontes/gerar_pdf.py [saida.pdf]
Requer: pip install markdown weasyprint
Lê os capítulos 0N-*.md da pasta acima desta (docs/) e as imagens de img/.
"""
import re, os, glob, sys, markdown, weasyprint

D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAIDA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(D, 'USV_documentacao.pdf')
DATA = '18/12/2026'

CSS = '''
@page { size: A4; margin: 18mm 16mm 18mm 16mm;
  @bottom-center { content: "USV · documentação da equipe · página " counter(page); font-size: 8.5pt; color:#777; font-family: "DejaVu Sans", sans-serif; } }
@page :first { @bottom-center { content: none; } }
body { font-family: "DejaVu Sans", sans-serif; font-size: 10pt; line-height: 1.42; color:#222; }
.capa { text-align:center; page-break-after: always; padding-top: 25mm; }
.capa img { width: 150mm; margin: 12mm 0 3mm; border-radius: 4px; }
.t1 { font-size: 28pt; font-weight: bold; color:#1a5fa8; } .t2 { font-size: 13pt; margin-top: 4mm; }
.t3 { font-size: 11pt; margin-top: 18mm; } .t4 { font-size: 9.5pt; color:#666; margin-top: 3mm; } .leg { font-size: 9pt; color:#555; font-style: italic; }
.cap { page-break-before: always; } .capa + .cap { page-break-before: avoid; }
h1 { color:#1a5fa8; font-size: 17pt; border-bottom: 2px solid #1a5fa8; padding-bottom: 2mm; }
h2 { color:#1a5fa8; font-size: 13pt; margin-top: 6mm; } h3 { font-size: 11pt; }
table { border-collapse: collapse; width: 100%; margin: 3mm 0; font-size: 8.6pt; page-break-inside: avoid; }
th, td { border: 1px solid #bbb; padding: 3px 5px; vertical-align: top; } th { background: #e8f0fa; }
img { max-width: 100%; display:block; margin: 3mm auto; page-break-inside: avoid; }
p > img { max-height: 200mm; }
blockquote { border-left: 4px solid #d9572b; background: #fdf0ea; margin: 3mm 0; padding: 2mm 4mm; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 8.6pt; background:#f3f3f3; padding: 0 2px; }
pre { background:#f5f5f5; padding: 3mm; font-size: 8.4pt; page-break-inside: avoid; } pre code { background:none; }
a { color:#1a5fa8; text-decoration:none; }

.capa{padding-top:30mm} pre{white-space:pre-wrap}
.leg-tit{text-align:center;font-size:9.5pt;font-weight:bold;margin:5mm 0 1.5mm 0;page-break-after:avoid}
.fig{text-align:center;margin:0;page-break-inside:avoid;page-break-after:avoid} .fig img{max-width:100%}
.leg-fonte{text-align:center;font-size:8.5pt;margin:1mm 0 1mm 0}
.leg-nota{font-size:8.5pt;color:#444;margin:0 0 4mm 0;text-align:justify}
'''

CAPS = sorted(os.path.basename(x) for x in glob.glob(os.path.join(D, '0[0-9]-*.md')))
partes = []
for c in CAPS:
    s = open(os.path.join(D, c), encoding='utf-8').read()
    s = s.replace('src="img/', f'src="file://{D}/img/')
    s = re.sub(r'!\[([^\]]*)\]\((img/[^)]+)\)', lambda m: f'![{m.group(1)}](file://{D}/{m.group(2)})', s)
    partes.append('<section class="cap">' + markdown.markdown(s, extensions=['tables', 'fenced_code', 'sane_lists']) + '</section>')

capa = f'''<section class="capa"><div class="t1">USV</div><div class="t2">Documentação da equipe do projeto</div>
<img src="file://{D}/img/usv-lagoa-dos-patos.jpg"><div class="t3">FURG (Oceanologia) · em parceria com o IFRS Campus Rio Grande</div>
<div class="t4">{DATA} · capítulos 1 a {len(CAPS)}</div></section>'''
html = f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{capa}{"".join(partes)}</body></html>'
weasyprint.HTML(string=html, base_url='/').write_pdf(SAIDA)
print('PDF gerado:', SAIDA)
