# Gera os graficos 4, 5 e 6 do guia. Uso: python3 gerar_graficos_4a6.py <pasta_de_saida>  (requer matplotlib)
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np, sys
out=sys.argv[1]
B='#1a5fa8'; R='#d9572b'; G='#2e8b57'; GR='#888888'
plt.rcParams.update({'font.size':11,'axes.grid':True,'grid.alpha':.3,'figure.dpi':150})

# g4 rampa x versões
def ramp(t, start, target, slew, cap):
    target=max(-cap,min(cap,target))
    if slew==0: return np.where(t>0,target,start)
    v=start+np.sign(target-start)*slew*t
    return np.clip(v, min(start,target), max(start,target))
t=np.linspace(0,2,401)
fig,ax=plt.subplots(1,2,figsize=(11,4.4))
cases=[('v2 (em uso): rampa 100 %/s, teto 80%',100,80,GR,'--'),
       ('v5 (proposta 1): rampa 250 %/s, teto 100%',250,100,B,'-'),
       ('v6 (proposta 2) com SwA em 80%: rampa 250 %/s, até 80%',250,80,G,'-.')]
for lab,s,c,col,ls in cases:
    ax[0].plot(t,ramp(t,0,100,s,c),color=col,ls=ls,lw=2.5,label=lab)
    ax[1].plot(t,ramp(t,c,-100,s,c),color=col,ls=ls,lw=2.5,label=lab)
ax[0].set_title('Arrancada: stick todo à frente em t = 0'); ax[1].set_title('Inversão (giro no eixo): de frente total para ré total')
for a in ax: a.set_xlabel('Tempo (s)'); a.set_ylabel('Comando do propulsor (%)')
ax[1].axhspan(-20,20,color=R,alpha=.12); ax[1].text(1.25,-12,'faixa sem\nempuxo útil',color=R,fontsize=9)
ax[0].set_ylim(-5,110); ax[1].set_ylim(-110,110)
ax[0].legend(loc='lower right',fontsize=8.5)
fig.suptitle('Responsividade: quanto tempo o comando leva para chegar ao valor pedido',fontsize=12)
fig.tight_layout(); fig.savefig(f'{out}/grafico_4_rampa_versoes.png'); plt.close()

# g5 SwA: stick x comando x corrente
s=np.linspace(0,100,201)
fig,ax=plt.subplots(1,2,figsize=(11,4.4))
for k,col,lab in [(1.0,B,'SwA em 100%'),(0.8,G,'SwA em 80%')]:
    cmd=s*k
    ax[0].plot(s,cmd,color=col,lw=2.5,label=lab)
    ax[1].plot(s,100*(cmd/100)**3,color=col,lw=2.5,label=lab)
ax[0].set_title('Posição do stick x comando do propulsor'); ax[0].set_xlabel('Stick à frente (% do curso)'); ax[0].set_ylabel('Comando (%)')
ax[1].set_title('Posição do stick x corrente da bateria'); ax[1].set_xlabel('Stick à frente (% do curso)'); ax[1].set_ylabel('Corrente relativa (% da máxima)')
ax[1].annotate('stick no fim:\n100% → corrente 100%\n80% → corrente ~51%',xy=(100,51),xytext=(30,62),fontsize=9,color=R,arrowprops=dict(arrowstyle='->',color=R))
for a in ax: a.legend(loc='upper left')
fig.suptitle('Limitador na SwA: o stick fica mais "manso" e a corrente máxima cai pela metade (modelo ideal de hélice)',fontsize=11.5)
fig.tight_layout(); fig.savefig(f'{out}/grafico_5_swa_limitador.png'); plt.close()

# g6 bateria LiFePO4 4S
soc=[100,90,80,70,60,50,40,30,20,10,0]; vc=[3.40,3.35,3.32,3.30,3.27,3.26,3.25,3.22,3.20,3.00,2.50]
v=[4*x for x in vc]
fig,ax=plt.subplots(figsize=(10,5))
ax.plot(soc,v,color=B,lw=2.8,marker='o',label='Tensão em repouso (típica LiFePO4 4S)')
ax.plot(soc,[x-0.4 for x in v],color=B,lw=1.5,ls='--',label='Sob carga (estimativa: ~0,4 V a menos)')
ax.axhline(12.0,color='#e0a000',lw=2); ax.text(99,12.05,'v6: 12,0 V → HOLD (bateria baixa)',ha='left',va='bottom',color='#a07000',fontsize=10)
ax.axhline(11.2,color=R,lw=2); ax.text(99,11.25,'v6: 11,2 V → RTL (bateria crítica)',ha='left',va='bottom',color=R,fontsize=10)
ax.axhline(10.0,color='black',lw=2,ls=':'); ax.text(99,10.05,'BMS corta (~10 V): Pixhawk e motores desligam',ha='left',va='bottom',fontsize=10)
ax.axhline(13.2,color=G,lw=1.2,ls='-.'); ax.text(1,13.25,'medido após o ensaio de 17/12: 13,2 V',ha='right',color=G,fontsize=9.5)
ax.annotate('v1/v2/v5: alarme em 8 V\n(abaixo do corte do BMS: NUNCA atua)',xy=(3,9.6),xytext=(95,9.2),fontsize=10,color=R,fontweight='bold',arrowprops=dict(arrowstyle='->',color=R))
ax.set_ylim(9,14); ax.set_xlim(102,-2)
ax.set_xlabel('Carga restante (%)'); ax.set_ylabel('Tensão da bateria (V)')
ax.set_title('Bateria LiFePO4 4S: a tensão fica quase plana e despenca no fim')
ax.legend(loc='upper center',bbox_to_anchor=(0.5,-0.13),ncol=2,fontsize=9)
fig.tight_layout(); fig.savefig(f'{out}/grafico_6_bateria_lifepo4.png'); plt.close()
