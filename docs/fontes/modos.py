import sys; sys.argv=[sys.argv[0], sys.argv[1]]
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'flib.py')).read())
f=F('Modos de operação: normal, HOLD e RTL (v2 em uso, v5 e v6 propostas)')
A,B,BUS,C,D=0,5.6,8.4,12.0,16.0
DWl,DHl=4.3,1.75
f.no('ini','T',A,0,'Início'); f.no('p1','P',A,-1.15,'Barco armado em MANUAL\npiloto comanda pelo rádio'); f.j('j1',A,-2.1)
ys=[-3.4,-5.6,-7.8,-10.0,-12.2]
txt=['Rádio sem sinal\npor 1,5 s?','Telemetria sem conexão\npor 5 s (v2) ou\n10 s (v5 e v6)?','Bateria abaixo de\n11,2 V por 10 s?\n(só v6)','Bateria abaixo de\n12,0 V por 10 s?\n(só v6)','Chave SwD (CH5)\npara baixo?']
out=[('A','HOLD: failsafe de rádio\nbarco para, sticks ignorados'),('A','HOLD: failsafe de telemetria\nbarco para, sticks ignorados'),('A','RTL: bateria crítica (só v6)\nbarco volta sozinho'),('A','HOLD: bateria baixa (só v6)\nbarco para e avisa'),('P','RTL pedido pelo piloto\nbarco volta sozinho ao ponto de armar')]
for i,(y,t) in enumerate(zip(ys,txt)):
    f.no(f'd{i}','D',A,y,t,w=DWl,h=DHl)
    k,tt=out[i]; f.no(f'b{i}',k,B,y,tt,w=4.0)
f.no('d5','D',A,-14.4,'Encerrar a\noperação?',w=DWl,h=DHl)
f.no('dz','P',B+0.3,-14.4,'Desarmar o barco\n(stick direito: centro vertical,\ntodo à esquerda)',w=4.0,h=1.05)
f.no('fim','T',B+0.3,-15.8,'Fim')
# recuperação
f.no('dr','D',C,-14.4,'Há sinal\nde rádio?',w=3.2,h=1.5)
f.no('pw','P',D,-14.4,'Barco segue em HOLD/RTL\naproximar-se com o rádio',w=3.6)
f.no('m1','M',C,-16.4,'Piloto: SwD para cima (Manual)\n(se estava embaixo, subir;\nsenão, baixar e subir rápido)',w=4.2,h=1.2)
f.no('a2','A',C,-18.0,'Só v2: o CH5 também desarma\n(RC5_OPTION = 153)\nrearmar pelo stick antes de seguir',w=4.2,h=1.1)
# fluxo principal
V(f,'ini','p1'); f.seta([f.p('p1','s'),(A,-2.1+0.07)]); f.seta([f.p('j1','n'),f.p('d0','n')])
for i in range(5):
    nxt=f'd{i+1}'
    f.seta([f.p(f'd{i}','s'),f.p(nxt,'n')],'Não')
    x,y=f.p(f'd{i}','e'); f.seta([(x,y),f.p(f'b{i}','w')],'Sim')
    f.seta([f.p(f'b{i}','e'),(BUS-(0.07 if i>0 else 0),ys[i])],ponta=(i>0))
    if i>0: f.j(f'jb{i}',BUS,ys[i])
f.seta([(BUS,ys[0]),(BUS,-13.1),(C-0.07,-13.1)]); f.seta([(C,-13.1),f.p('dr','n')])
f.j('jr',C,-13.1)
# encerrar
x,y=f.p('d5','e'); f.seta([(x,y),f.p('dz','w')],'Sim')
V(f,'dz','fim')
x,y=f.p('d5','s'); f.seta([(x,y),(x,-15.9),(-3.4+0.07,-15.9)],'Não'); f.seta([(-3.4,-15.9),(-3.4,-2.1),(A-0.07,-2.1)])
f.j('jl',-3.4,-15.9)
# recuperacao
x,y=f.p('dr','e'); f.seta([(x,y),f.p('pw','w')],'Não')
x,y=f.p('pw','n'); f.seta([(x,y),(x,-13.1),(C+0.07,-13.1)])
f.seta([f.p('dr','s'),f.p('m1','n')],'Sim')
V(f,'m1','a2')
x,y=f.p('a2','s'); f.seta([(x,y),(x,-19.2),(-3.4,-19.2),(-3.4,-15.9-0.07)])

# quadro explicativo (anotação, fora do fluxo)
def quadro(ax):
    from matplotlib.patches import FancyBboxPatch
    x0,x1,y0,y1=9.2,17.9,-11.3,-1.6
    ax.add_patch(FancyBboxPatch((x0,y0),x1-x0,y1-y0,boxstyle='round,pad=0,rounding_size=0.15',fc='#f4f7fb',ec='#7a8ca5',lw=1.2,ls=(0,(4,2)),zorder=1))
    X=x0+0.3; y=y1-0.45
    def t(txt,dy,**kw):
        nonlocal y; ax.text(X+kw.pop('dx',0),y,txt,ha='left',va='top',zorder=6,**kw); y-=dy
    t('QUADRO EXPLICATIVO',0.6,fontsize=10.5,fontweight='bold',color='#2c3e50')
    t('HOLD (parar e segurar)',0.42,fontsize=9.8,fontweight='bold',color='#c0392b')
    for l in ['• Os propulsores param e o barco fica onde está (deriva com vento e corrente).','• Os sticks são ignorados; o rádio só muda o modo.','• Saída: baixar e subir a SwD rápido (~1 s) → Manual.']:
        t(l,0.4,fontsize=9)
    y-=0.2
    t('RTL (Return To Launch, voltar ao ponto de partida)',0.42,fontsize=9.8,fontweight='bold',color='#c0392b')
    for l in ['• Volta sozinho, pelo GPS, em linha reta, ao ponto onde foi armado, a ~1 m/s.','• Os sticks são ignorados. Precisa de GPS com fix no momento de armar.','• Saída: SwD para cima → Manual.']:
        t(l,0.4,fontsize=9)
    y-=0.25
    t('GATILHOS DOS FAILSAFES',0.5,fontsize=9.8,fontweight='bold',color='#2c3e50')
    cols=[X,X+2.55,X+4.55,X+6.6]
    rows=[('Gatilho','v2 (em uso)','v5','v6'),
          ('Rádio sem sinal\n(CH2 < 950 µs, 1,5 s)','HOLD','HOLD','HOLD'),
          ('Telemetria\nsem conexão','5 s → HOLD','10 s → HOLD','10 s → HOLD'),
          ('Bateria baixa\n(10 s abaixo do limite)','8 V → RTL\n(nunca atua)','8 V → RTL\n(nunca atua)','12,0 V → HOLD'),
          ('Bateria crítica\n(10 s abaixo do limite)','—','—','11,2 V → RTL')]
    for i,r in enumerate(rows):
        h=0.42 if i==0 else 0.78
        if i>0: ax.plot([X,x1-0.3],[y+0.08,y+0.08],color='#c5cfdb',lw=0.8,zorder=5)
        for c,v in zip(cols,r):
            ax.text(c,y,v,ha='left',va='top',fontsize=8.8,zorder=6,fontweight='bold' if i==0 else 'normal',linespacing=1.2)
        y-=h
    y-=0.1
    t('Ação de todos os failsafes de rádio e telemetria: FS_ACTION = 2 (HOLD).',0.4,fontsize=8.6,style='italic',color='#444')
f.extras.append(quadro)

def legenda(ax):
    from matplotlib.patches import FancyBboxPatch, Rectangle, Polygon, Circle
    X=9.5; y=-9.95
    ax.text(X,y,'SÍMBOLOS (ISO 5807)',ha='left',va='top',fontsize=9.8,fontweight='bold',color='#2c3e50',zorder=6)
    itens=[('T','Início / Fim'),('P','Processo'),('A','Failsafe ou alerta'),('D','Decisão'),('M','Ação do piloto'),('J','Conector (junção)')]
    for i,(k,txt) in enumerate(itens):
        cx=X+0.5+(i%3)*2.6; cy=y-0.95-(i//3)*0.85; w,h=0.9,0.5
        kw=dict(lw=1.2,zorder=6,ec='#c0392b' if k=='A' else '#333')
        if k=='T': ax.add_patch(FancyBboxPatch((cx-w/2,cy-h/2),w,h,boxstyle='round,pad=0,rounding_size=0.25',fc='#dbe9f7',**kw))
        elif k=='P': ax.add_patch(Rectangle((cx-w/2,cy-h/2),w,h,fc='white',**kw))
        elif k=='A': ax.add_patch(Rectangle((cx-w/2,cy-h/2),w,h,fc='#fde0d6',**kw))
        elif k=='D': ax.add_patch(Polygon([(cx,cy+h/2+0.05),(cx+w/2,cy),(cx,cy-h/2-0.05),(cx-w/2,cy)],closed=True,fc='#fff1c7',**kw))
        elif k=='M': ax.add_patch(Polygon([(cx-w/2,cy+h/2),(cx+w/2,cy+h/2),(cx+w/2-0.15,cy-h/2),(cx-w/2+0.15,cy-h/2)],closed=True,fc='#dff2e1',**kw))
        elif k=='J': ax.add_patch(Circle((cx,cy),0.08,fc='#333',ec='#333',zorder=6))
        ax.text(cx+0.58,cy,txt,ha='left',va='center',fontsize=8.5,zorder=6)
# legenda de símbolos removida a pedido (18/12)
f.desenha('fluxo_modos')
