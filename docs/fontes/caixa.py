# Foto real da caixa estanque (17/12, 16h10) com rótulos numerados. Uso: python3 caixa.py <foto> <saida.png>
import sys, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.image as mpimg
im=mpimg.imread(sys.argv[1])
x0,x1,y0,y1=230,1060,180,930
fig=plt.figure(figsize=(14,8.2))
ax=fig.add_axes([0,0,0.64,1]); ax.imshow(im[y0:y1,x0:x1],extent=(x0,x1,y1,y0)); ax.axis('off')
pts=[(1,'Pixhawk 2.4.8 (controladora)',(425,600)),(2,'Receptor FS-iA6B',(487,612)),(3,'Rádio de telemetria e antena',(362,500)),
     (4,'Caixa de distribuição APISQUEEN (12 V)',(450,680)),(5,'Módulo de potência',(522,515)),(6,'Bateria LiFePO4 4S, com BMS',(700,560)),
     (7,'Cinta de chapa metálica (fixação)',(578,440)),(8,'Prensa-cabos: cabos dos propulsores',(880,470)),(9,'Antenas do receptor (fios finos)',(500,748))]
for n,t,(x,y) in pts:
    ax.plot(x,y,'o',ms=22,mfc='#c0392b',mec='white',mew=2,zorder=5)
    ax.text(x,y,str(n),ha='center',va='center',color='white',fontsize=12,fontweight='bold',zorder=6)
lg=fig.add_axes([0.66,0,0.34,1]); lg.axis('off'); lg.set_xlim(0,1); lg.set_ylim(0,1)
lg.text(0.02,0.95,'Caixa estanque do USV',fontsize=14,fontweight='bold',va='top')
lg.text(0.02,0.905,'foto real, 17/12/2026, 16h10',fontsize=10,color='#555',va='top')
for i,(n,t,_) in enumerate(pts):
    y=0.83-i*0.07
    lg.plot(0.06,y,'o',ms=18,mfc='#c0392b',mec='white',mew=1.5)
    lg.text(0.06,y,str(n),ha='center',va='center',color='white',fontsize=10,fontweight='bold')
    lg.text(0.13,y,t,va='center',fontsize=11)
lg.text(0.02,0.16,'⚠ Pontos de atenção (cap. 4 e 5):',fontsize=10.5,fontweight='bold',color='#c0392b',va='top')
lg.text(0.02,0.12,'antenas 3 e 9 dentro da caixa, baixas e perto\nda bateria e dos cabos de potência;\nbússola interna do Pixhawk perto dos cabos.',fontsize=10,va='top',linespacing=1.4)
fig.savefig(sys.argv[2],dpi=130); plt.close(fig)
