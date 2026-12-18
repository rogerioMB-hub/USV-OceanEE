# Fluxogramas do USV OceanEE (simbologia ISO 5807). Uso: python3 fluxogramas.py <pasta_saida>
import sys, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Rectangle, Circle
OUT=sys.argv[1] if len(sys.argv)>1 else '.'
COR={'T':'#d9e8f5','P':'#ffffff','A':'#fde2d8','D':'#fff4cc','M':'#e3f3e6'}
W,H=3.9,0.8; DW,DH=3.2,1.4
class F:
    def __init__(s,titulo): s.n={}; s.items=[]; s.titulo=titulo; s.extras=[]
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
        ys=[v[2]-v[4]/2 for v in s.n.values()]+[y for pts,_,_ in s.items for _,y in pts]; ye=[v[2]+v[4]/2 for v in s.n.values()]
        x0,x1,y0,y1=min(xs)-0.4,max(xe)+0.4,min(ys)-0.4,max(ye)+0.9
        sc=0.62
        fig=plt.figure(figsize=((x1-x0)*sc,(y1-y0)*sc)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(x0,x1); ax.set_ylim(y0,y1); ax.axis('off'); ax.set_aspect('equal')
        ax.text((x0+x1)/2,y1-0.4,s.titulo,ha='center',va='center',fontsize=12,fontweight='bold')
        for pts,rot,ponta in s.items:
            xs_=[a for a,_ in pts]; ys_=[b for _,b in pts]
            ax.plot(xs_,ys_,color='#333',lw=1.4,zorder=1,solid_capstyle='butt')
            # ISO 5807: ponta de seta só na chegada a um bloco ou conector (nunca no meio do segmento)
            if ponta:
                ax.annotate('',xy=pts[-1],xytext=pts[-2],arrowprops=dict(arrowstyle='-|>,head_length=0.5,head_width=0.25',color='#333',lw=1.4,shrinkA=0,shrinkB=0),zorder=2)
            if rot:
                (ax_,ay),(bx,by)=pts[0],pts[1]
                dx=0.12 if bx>ax_ else (-0.12 if bx<ax_ else 0.12)
                if bx==ax_: ax.text(ax_+0.12,ay-0.08,rot,ha='left',va='top',fontsize=9.5,fontweight='bold',color='#1a5fa8' if rot=='Sim' else '#c0392b'); continue
                ax.text(ax_+dx,ay+0.12,rot,ha='left' if bx>=ax_ else 'right',va='bottom',fontsize=9.5,fontweight='bold',color='#1a5fa8' if rot=='Sim' else '#c0392b')
        for k,(t,x,y,w,h,txt) in s.n.items():
            kw=dict(ec='#333' if t!='A' else '#c0392b',lw=1.5,zorder=3)
            if t=='T': ax.add_patch(FancyBboxPatch((x-w/2+h/2,y-h/2),w-h,h,boxstyle=f'round,pad=0,rounding_size={h/2}',mutation_aspect=1,fc=COR[t],**kw)); ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle=f'round,pad=0,rounding_size={h/2-0.001}',fc=COR[t],**kw))
            elif t in 'PA' and h>0.05: ax.add_patch(Rectangle((x-w/2,y-h/2),w,h,fc=COR[t],**kw))
            elif t=='D': ax.add_patch(Polygon([(x,y+h/2),(x+w/2,y),(x,y-h/2),(x-w/2,y)],closed=True,fc=COR[t],**kw))
            elif t=='M': ax.add_patch(Polygon([(x-w/2,y+h/2),(x+w/2,y+h/2),(x+w/2-0.35,y-h/2),(x-w/2+0.35,y-h/2)],closed=True,fc=COR[t],**kw))
            elif t=='J': ax.add_patch(Circle((x,y),0.07,fc='#333',ec='#333',zorder=4))
            if txt: ax.text(x,y,txt,ha='center',va='center',fontsize=9,zorder=5,fontweight='bold' if t=='A' else 'normal')
        for fn in s.extras: fn(ax)
        fig.savefig(f'{OUT}/{nome}.png',dpi=140); fig.savefig(f'{OUT}/{nome}.svg'); plt.close(fig)

def V(f,a,b,la='s',lb='n'): f.seta([f.p(a,la),f.p(b,lb)])

