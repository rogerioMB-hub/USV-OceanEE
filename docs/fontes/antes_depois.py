"""Figura de comparação: montagem no ensaio (quadro do vídeo) x montagem proposta (ilustração IA)."""
import os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
a = Image.open(os.path.join(D, 'img/usv-ensaio-video.jpg')).convert('RGB')
b = Image.open(os.path.join(D, 'fontes/fotos/montagem_proposta_ia.jpg')).convert('RGB')
b = b.crop((330, 90, 2380, 1380))           # tira a margem branca
H = 900
a = a.resize((int(a.width * H / a.height), H)); b = b.resize((int(b.width * H / b.height), H))
gap, top = 40, 90
W = a.width + b.width + gap
img = Image.new('RGB', (W, H + top), 'white')
img.paste(a, (0, top)); img.paste(b, (a.width + gap, top))
dr = ImageDraw.Draw(img)
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 44)
dr.text((a.width // 2, top // 2), '(a) Ensaio de 17/12: antenas dentro da maleta', font=f, fill='#b03a2e', anchor='mm')
dr.text((a.width + gap + b.width // 2, top // 2), '(b) Proposta: antenas fora, no alto e a 90°', font=f, fill='#1a5fa8', anchor='mm')
img.save(os.path.join(D, 'img/montagem_antes_depois.png'))
