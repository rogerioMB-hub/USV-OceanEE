# Rádio FlySky FS-i6 com as chaves e o stick usados no USV. Uso: python3 radio.py <foto> <saida.png>
import sys, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.image as mpimg
im=mpimg.imread(sys.argv[1]); H,W=im.shape[:2]
fig=plt.figure(figsize=(12,8.2)); ax=fig.add_axes([0.2,0,0.6,1]); ax.imshow(im); ax.axis('off')
ax.set_xlim(-560,W+560); ax.set_ylim(H-30,30)
R='#c0392b'; G='#7f8c8d'
def call(xy,txy,txt,cor,ha):
    ax.annotate(txt,xy=xy,xytext=txy,ha=ha,va='center',fontsize=11.5,color='#222',
        bbox=dict(boxstyle='round,pad=0.4',fc='white',ec=cor,lw=1.6),
        arrowprops=dict(arrowstyle='-|>',color=cor,lw=1.8,shrinkA=0,shrinkB=6))
    ax.plot(*xy,'o',ms=16,mfc='none',mec=cor,mew=2.4)
call((185,312),(-40,120),'SwA (só v6)\nlimitador de potência\n80% ou 100%',R,'right')
call((840,315),(1040,120),'SwD (CH5): modos\ncima = MANUAL\nbaixo = RTL',R,'left')
call((770,505),(1040,470),'Stick DIREITO (em uso)\n↕ CH2: acelerador, com ré\n↔ CH1: direção',R,'left')
call((245,505),(-40,470),'Stick esquerdo\nnão usado',G,'right')
call((750,742),(1040,790),'OK / CANCEL\n(menus de configuração)',G,'left')
fig.savefig(sys.argv[2],dpi=130,bbox_inches='tight',pad_inches=0.1); plt.close(fig)
