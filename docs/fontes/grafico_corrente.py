# Gráfico 2 do cap. 4: corrente x comando (modelo ideal de hélice, corrente ∝ comando³). Uso: python3 g3.py <saida.png>
import sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
x=np.linspace(0,100,400); y=(x/100)**3*100
fig,ax=plt.subplots(figsize=(10,5.6))
ax.plot(x,y,color='#1f5fa8',lw=2.6)
xs=x[x>=80]; ax.fill_between(xs,0,(xs/100)**3*100,color='#e8a08c',alpha=0.5)
ax.plot([80,100],[51.2,100],'o',color='#d9532c',ms=9,zorder=5)
ax.annotate('',xy=(97,88),xytext=(97,55),arrowprops=dict(arrowstyle='<->',color='#d9532c',lw=2))
ax.text(79,55,'v2 (ensaio, teto 80%):\ncorrente ~51%',ha='right',va='center',fontsize=11)
ax.text(98.5,101,'v5 e v6 (teto 100%): 100%',ha='right',va='bottom',fontsize=11)
ax.text(57,78,'ATENÇÃO: os últimos 20% de comando\nquase DOBRAM a corrente (~1,95×)',fontsize=12,fontweight='bold',color='#b03a1e')
ax.set_xlim(0,102); ax.set_ylim(0,110); ax.grid(alpha=0.3)
ax.set_xlabel('Comando do propulsor (%)',fontsize=11); ax.set_ylabel('Corrente relativa (%)',fontsize=11)
ax.set_title('Corrente x comando (modelo ideal de hélice: corrente ∝ comando³)',fontsize=13)
fig.tight_layout(); fig.savefig(sys.argv[1],dpi=140)
