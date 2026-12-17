# Fluxogramas do USV OceanEE (simbologia ISO 5807). Uso: python3 gerar_fluxogramas.py <pasta_saida>   (requer matplotlib)
import sys, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Rectangle, Circle
OUT=sys.argv[1]
COR={'T':'#d9e8f5','P':'#ffffff','A':'#fde2d8','D':'#fff4cc','M':'#e3f3e6'}
W,H=3.9,0.8; DW,DH=3.2,1.4
class F:
    def __init__(s,titulo): s.n={}; s.items=[]; s.titulo=titulo
    def no(s,k,tipo,x,y,txt,w=None,h=None):
        w=w or (DW if tipo=='D' else (2.0 if tipo=='T' else W)); h=h or (DH if tipo=='D' else (0.62 if tipo=='T' else (0.95 if tipo=='M' else H)))
        s.n[k]=(tipo,x,y,w,h,txt)
    def j(s,k,x,y): s.n[k]=('J',x,y,0.14,0.14,'')
    def p(s,k,lado):
        t,x,y,w,h,_=s.n[k]
        if t=='J': return (x,y)
        return {'n':(x,y+h/2),'s':(x,y-h/2),'e':(x+w/2,y),'w':(x-w/2,y)}[lado]
    def seta(s,pts,rot=None,ponta=True):
        s.items.append((pts,rot,ponta))
    def desenha(s,nome):
        xs=[v[1]-v[3]/2 for v in s.n.values()]+[x for pts,_,_ in s.items for x,_ in pts]
        xe=[v[1]+v[3]/2 for v in s.n.values()]+[x for pts,_,_ in s.items for x,_ in pts]
        ys=[v[2]-v[4]/2 for v in s.n.values()]; ye=[v[2]+v[4]/2 for v in s.n.values()]
        x0,x1,y0,y1=min(xs)-0.4,max(xe)+0.4,min(ys)-0.4,max(ye)+0.9
        sc=0.62
        fig=plt.figure(figsize=((x1-x0)*sc,(y1-y0)*sc)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(x0,x1); ax.set_ylim(y0,y1); ax.axis('off'); ax.set_aspect('equal')
        ax.text((x0+x1)/2,y1-0.4,s.titulo,ha='center',va='center',fontsize=12,fontweight='bold')
        for pts,rot,ponta in s.items:
            xs_=[a for a,_ in pts]; ys_=[b for _,b in pts]
            ax.plot(xs_,ys_,color='#333',lw=1.4,zorder=1,solid_capstyle='butt')
            if ponta:
                ax.annotate('',xy=pts[-1],xytext=pts[-2],arrowprops=dict(arrowstyle='-|>,head_length=0.5,head_width=0.25',color='#333',lw=1.4,shrinkA=0,shrinkB=0),zorder=2)
            if rot:
                (ax_,ay),(bx,by)=pts[0],pts[1]
                dx=0.12 if bx>ax_ else (-0.12 if bx<ax_ else 0.12)
                ax.text(ax_+dx,ay+0.12,rot,ha='left' if bx>=ax_ else 'right',va='bottom',fontsize=9.5,fontweight='bold',color='#1a5fa8' if rot=='Sim' else '#c0392b')
        for k,(t,x,y,w,h,txt) in s.n.items():
            kw=dict(ec='#333' if t!='A' else '#c0392b',lw=1.5,zorder=3)
            if t=='T': ax.add_patch(FancyBboxPatch((x-w/2+h/2,y-h/2),w-h,h,boxstyle=f'round,pad=0,rounding_size={h/2}',mutation_aspect=1,fc=COR[t],**kw)); ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle=f'round,pad=0,rounding_size={h/2-0.001}',fc=COR[t],**kw))
            elif t in 'PA' and h>0.05: ax.add_patch(Rectangle((x-w/2,y-h/2),w,h,fc=COR[t],**kw))
            elif t=='D': ax.add_patch(Polygon([(x,y+h/2),(x+w/2,y),(x,y-h/2),(x-w/2,y)],closed=True,fc=COR[t],**kw))
            elif t=='M': ax.add_patch(Polygon([(x-w/2,y+h/2),(x+w/2,y+h/2),(x+w/2-0.35,y-h/2),(x-w/2+0.35,y-h/2)],closed=True,fc=COR[t],**kw))
            elif t=='J': ax.add_patch(Circle((x,y),0.07,fc='#333',ec='#333',zorder=4))
            if txt: ax.text(x,y,txt,ha='center',va='center',fontsize=9,zorder=5,fontweight='bold' if t=='A' else 'normal')
        fig.savefig(f'{OUT}/{nome}.png',dpi=140); fig.savefig(f'{OUT}/{nome}.svg'); plt.close(fig)

def V(f,a,b,la='s',lb='n'): f.seta([f.p(a,la),f.p(b,lb)])

# ---------- Telemetria ----------
f=F('Quando a telemetria cai (v5 e v6)')
A,B,C=0,4.5,7.0
f.no('ini','T',A,0,'Início'); f.no('p1','P',A,-1.1,'Operação normal em MANUAL\npiloto comanda pelo rádio'); f.j('j1',A,-2.05)
f.no('d1','D',A,-3.2,'A telemetria\ncaiu?')
f.no('p2','P',B,-4.7,'Rádio continua funcionando\nPixhawk conta o tempo sem telemetria')
f.no('d2','D',B,-6.15,'A telemetria voltou\nantes de 10 s?')
f.no('p3','A',A,-7.7,'FAILSAFE DE TELEMETRIA\nbarco em HOLD: para e ignora os sticks')
f.no('m1','M',A,-9.0,'Piloto: SwD para baixo\ne para cima (~1 s)')
f.no('p4','P',A,-10.3,'Barco volta para MANUAL e obedece\no rádio, mesmo sem telemetria')
f.no('p5','P',A,-11.45,'Trazer o barco e\nrestabelecer a telemetria'); f.no('fim','T',A,-12.55,'Fim')
V(f,'ini','p1'); f.seta([f.p('p1','s'),f.p('j1','n')],ponta=False); V(f,'j1','d1','n','n')
f.seta([f.p('j1','n'),f.p('d1','n')])
x,y=f.p('d1','w'); f.seta([(x,y),(-2.3,y),(-2.3,-2.05),(A-0.07,-2.05)],'Não')
x,y=f.p('d1','e'); f.seta([(x,y),(B,y),f.p('p2','n')],'Sim')
V(f,'p2','d2')
x,y=f.p('d2','e'); f.seta([(x,y),(C,y),(C,-2.05),(A+0.07,-2.05)],'Sim')
x,y=f.p('d2','w'); f.seta([(x,y),(A,y),f.p('p3','n')],'Não')
V(f,'p3','m1'); V(f,'m1','p4'); V(f,'p4','p5'); V(f,'p5','fim')
f.desenha('fluxo_telemetria')

# ---------- Rádio ----------
f=F('Quando o rádio cai (todas as versões)')
L=-4.5
f.no('ini','T',A,0,'Início'); f.no('p1','P',A,-1.1,'Operação normal em MANUAL'); f.j('j1',A,-2.05)
f.no('d1','D',A,-3.2,'O receptor perdeu\no sinal do FS-i6?')
f.no('p2','P',B,-4.7,'Receptor envia o valor de failsafe\nCH2 ≈ 900 µs')
f.no('d2','D',B,-6.15,'CH2 abaixo de 950 µs\npor 1,5 s?')
f.no('p3','A',A,-7.7,'FAILSAFE DE RÁDIO\nbarco em HOLD'); f.j('j2',A,-8.6)
f.no('d3','D',A,-9.75,'O sinal\nvoltou?')
f.no('p4','P',L,-11.2,'Barco parado, à deriva\nSwD não funciona sem sinal\naproximar-se com o rádio',h=1.0)
f.no('m1','M',B,-11.2,'Piloto: SwD para baixo\ne para cima (~1 s)')
f.no('p5','P',B,-12.5,'Barco volta para MANUAL'); f.no('fim','T',B,-13.6,'Fim')
V(f,'ini','p1'); f.seta([f.p('p1','s'),f.p('j1','n')],ponta=False); f.seta([f.p('j1','n'),f.p('d1','n')])
x,y=f.p('d1','w'); f.seta([(x,y),(-2.3,y),(-2.3,-2.05),(A-0.07,-2.05)],'Não')
x,y=f.p('d1','e'); f.seta([(x,y),(B,y),f.p('p2','n')],'Sim')
V(f,'p2','d2')
x,y=f.p('d2','e'); f.seta([(x,y),(C,y),(C,-2.05),(A+0.07,-2.05)],'Não')
x,y=f.p('d2','w'); f.seta([(x,y),(A,y),f.p('p3','n')],'Sim')
f.seta([f.p('p3','s'),f.p('j2','n')],ponta=False); f.seta([f.p('j2','n'),f.p('d3','n')])
x,y=f.p('d3','w'); f.seta([(x,y),(L,y),f.p('p4','n')],'Não')
x,y=f.p('p4','w'); f.seta([(x,y),(L-2.4,y),(L-2.4,-8.6),(A-0.07,-8.6)])
x,y=f.p('d3','e'); f.seta([(x,y),(B,y),f.p('m1','n')],'Sim')
V(f,'m1','p5'); V(f,'p5','fim')
f.desenha('fluxo_radio')

# ---------- Bateria ----------
f=F('Failsafe de bateria (proposta v6)')
C=8.4
f.no('ini','T',A,0,'Início'); f.no('p1','P',A,-1.1,'Operação normal\nbateria acima de 12,0 V'); f.j('j1',A,-2.05)
f.no('d1','D',A,-3.2,'Tensão abaixo de\n12,0 V por 10 s?')
f.no('p2','A',B,-4.6,'BATERIA BAIXA\nHOLD + aviso no Mission Planner')
f.no('m1','M',B,-5.9,'Piloto: SwD para baixo e para cima\n→ MANUAL e traz o barco já',w=4.4); f.j('j2',B,-7.0)
f.no('d2','D',B,-8.15,'O barco chegou\nà margem?')
f.no('d3','D',A,-9.6,'Tensão abaixo de\n11,2 V por 10 s?')
f.no('p3','A',B,-11.0,'BATERIA CRÍTICA\nRTL: o barco volta sozinho')
f.no('d4','D',B,-12.45,'Chegou antes\nde ~10 V?')
f.j('j3',C,-12.45)
f.no('p4','A',A,-14.0,'BMS corta a bateria\nPixhawk e motores desligam\n(barco à deriva, sem telemetria)',h=1.0)
f.no('p5','P',C,-14.0,'Trocar ou carregar\na bateria',w=2.8)
f.no('fim','T',B,-15.4,'Fim')
V(f,'ini','p1'); f.seta([f.p('p1','s'),f.p('j1','n')],ponta=False); f.seta([f.p('j1','n'),f.p('d1','n')])
x,y=f.p('d1','w'); f.seta([(x,y),(-2.3,y),(-2.3,-2.05),(A-0.07,-2.05)],'Não')
x,y=f.p('d1','e'); f.seta([(x,y),(B,y),f.p('p2','n')],'Sim')
V(f,'p2','m1'); f.seta([f.p('m1','s'),f.p('j2','n')],ponta=False); f.seta([f.p('j2','n'),f.p('d2','n')])
x,y=f.p('d2','e'); f.seta([(x,y),(C,y),f.p('p5','n')],'Sim')
x,y=f.p('d2','w'); f.seta([(x,y),(A,y),f.p('d3','n')],'Não')
x,y=f.p('d3','w'); f.seta([(x,y),(-2.3,y),(-2.3,-7.0),(B-0.07,-7.0)],'Não')
x,y=f.p('d3','e'); f.seta([(x,y),(B,y),f.p('p3','n')],'Sim')
V(f,'p3','d4')
x,y=f.p('d4','e'); f.seta([(x,y),(C-0.07,y)],'Sim')
x,y=f.p('d4','w'); f.seta([(x,y),(A,y),f.p('p4','n')],'Não')
x,y=f.p('p4','s'); f.seta([(x,y),(x,-15.4),f.p('fim','w')])
x,y=f.p('p5','s'); f.seta([(x,y),(x,-15.4),f.p('fim','e')])
f.desenha('fluxo_bateria')

# ---------- Legenda ----------
f=F('Símbolos usados nos fluxogramas (norma ISO 5807)')
f.no('t','T',0,0,'Início / Fim',w=2.2); f.no('p','P',3.0,0,'Processo',w=2.4); f.no('a','A',5.9,0,'Processo de alerta\n(failsafe)',w=2.6)
f.no('d','D',9.0,0,'Decisão',w=2.4,h=1.2); f.no('m','M',12.0,0,'Operação manual\n(ação do piloto)',w=2.8); f.j('j',14.3,0)
f.no('jt','P',15.5,0,'Conector\n(junção de fluxos)',w=1.6,h=0.01)
f.desenha('legenda_simbolos')
