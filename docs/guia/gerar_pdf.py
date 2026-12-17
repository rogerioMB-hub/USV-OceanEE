# Gera docs/guia/Guia_USV_OceanEE.pdf a partir dos capitulos (requer markdown e weasyprint; diagramas de blocos pre-renderizados com mermaid-cli em /tmp/gen/bloco1.png e bloco2.png). Uso: python3 gerar_pdf.py <saida.pdf>
import re, os, markdown, weasyprint
R='/home/user/usv-oceanee'; G=R+'/docs/guia'
caps=['README.md','01-failsafe.md','02-responsividade-potencia-consumo.md','03-bateria-failsafe.md','04-swd-modos.md','05-swa-limitador.md','06-diagramas.md','07-ocorrencia-17-12.md']
mm=iter(['/tmp/gen/bloco1.png','/tmp/gen/bloco2.png'])
parts=[]
for c in caps:
    s=open(f'{G}/{c}').read()
    s=s.replace('[← Índice](README.md)\n','')
    s=re.sub(r'```mermaid\n[\s\S]*?```', lambda m: f'![Diagrama de blocos]({next(mm)})', s)
    def img(m):
        alt,p=m.group(1),m.group(2)
        if not p.startswith('/'): p=os.path.normpath(os.path.join(G,p))
        return f'![{alt}](file://{p})'
    s=re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', img, s)
    # links internos .md -> texto
    s=re.sub(r'(?<!!)\[([^\]]+)\]\((?!http)[^)]*\)', r'\1', s)
    if c=='README.md':
        s=s.replace('# Guia do USV OceanEE','## Apresentação')
        s=s.replace('| # | Capítulo | Em uma frase |','| Cap. | Assunto | Em uma frase |')
    s=s.replace('Os **diagramas de blocos** são desenhados pelo próprio GitHub (Mermaid): para editar, basta mudar o texto entre as marcas ```` ```mermaid ````. Os **fluxogramas** são imagens geradas por script, para seguir a simbologia padrão.','')
    s=re.sub(r'Os fluxogramas são gerados pelo script.*?\n','',s)
    html=markdown.markdown(s,extensions=['tables','fenced_code','sane_lists'])
    parts.append(f'<section class="cap">{html}</section>')
capa=f'''<section class="capa">
<div class="t1">Guia do USV OceanEE</div>
<div class="t2">Barco não tripulado com Pixhawk 2.4.8 e ArduRover</div>
<img src="file://{R}/docs/img/usv-lagoa-dos-patos.jpg">
<div class="leg">Navegando na Lagoa dos Patos, em frente ao Museu Oceanográfico da FURG</div>
<div class="t3">FURG (Oceanologia) · em parceria com o IFRS Campus Rio Grande</div>
<div class="t4">Material de apoio para operação e estudo · versão de 17/12/2026</div>
</section>'''
css='''
@page { size: A4; margin: 18mm 16mm 18mm 16mm;
  @bottom-center { content: "Guia do USV OceanEE · página " counter(page); font-size: 8.5pt; color:#777; font-family: "DejaVu Sans", sans-serif; } }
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
'''
html=f'<html><head><meta charset="utf-8"><title>Guia do USV OceanEE</title><style>{css}</style></head><body>{capa}{"".join(parts)}</body></html>'
open('/tmp/gen/guia.html','w').write(html)
weasyprint.HTML(string=html,base_url='/').write_pdf(os.sys.argv[1])
