# Diagrama de blocos do USV. Uso: python3 blocos.py <saida_sem_extensao>
import sys, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
out=sys.argv[1]
fig,ax=plt.subplots(figsize=(16,9.6)); ax.set_xlim(-0.6,22.3); ax.set_ylim(-4.6,9.9); ax.axis('off'); ax.set_aspect('equal')
COR={'com':'#dbe9f7','ctl':'#fff1c7','pot':'#fde0d6','prop':'#dff2e1','terra':'#ece7f6'}
B={}
ICW=0.6
def box(k,x,y,txt,g,w=2.6,h=1.1,bold=None):
    w=w+ICW
    B[k]=(x,y,w,h)
    ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=0,rounding_size=0.12',fc=COR[g],ec='#333',lw=1.4,zorder=3))
    lines=txt.split('\n')
    ax.text(x,y,txt,ha='center',va='center',fontsize=9.6,zorder=4,linespacing=1.35,
            fontweight='normal')
    if bold: ax.text(x,y+h/2-0.22,bold,ha='center',va='center',fontsize=9.6,fontweight='bold',zorder=4)
def P(k,s):
    x,y,w,h=B[k]; return {'n':(x,y+h/2),'s':(x,y-h/2),'e':(x+w/2,y),'w':(x-w/2,y)}[s]
def line(pts,kind='sig',both=False,lab=None,lp=None):
    st={'sig':dict(color='#333',lw=1.4,ls='-'),'pot':dict(color='#b03a1e',lw=3.2,ls='-'),'rf':dict(color='#1a5fa8',lw=1.6,ls=(0,(5,3)))}[kind]
    ax.plot([p[0] for p in pts],[p[1] for p in pts],zorder=2,solid_capstyle='butt',**st)
    a=dict(arrowstyle='-|>,head_length=0.55,head_width=0.28',color=st['color'],lw=st['lw'] if kind!='pot' else 2,shrinkA=0,shrinkB=0)
    ax.annotate('',xy=pts[-1],xytext=pts[-2],arrowprops=a,zorder=2)
    if both: ax.annotate('',xy=pts[0],xytext=pts[1],arrowprops=a,zorder=2)
    if lab:
        x,y=lp; ax.text(x,y,lab,ha='center',va='center',fontsize=8.6,color=st['color'],zorder=5,bbox=dict(fc='white',ec='none',pad=1.2))
def region(x0,y0,x1,y1,t):
    ax.add_patch(Rectangle((x0,y0),x1-x0,y1-y0,fc='#fafafa',ec='#8a8a8a',lw=1.2,ls='--',zorder=0))
    ax.text(x0+0.2,y1-0.3,t,ha='left',va='center',fontsize=11,fontweight='bold',color='#444')
region(-0.3,-0.6,5.0,8.9,'ESTAÇÃO EM TERRA')
region(6.6,-4.2,22.1,9.3,'USV (caixa estanque e mastro)')
box('rc',2.35,6.6,'\n\nstick direito: CH1 direção\nCH2 acelerador (com ré)\nSwD (CH5): Manual / RTL','terra',w=3.9,h=2.1,bold='Rádio FlySky FS-i6')
box('pc',2.35,3.0,'\nMission Planner\n(configuração e telemetria)','terra',w=3.9,h=1.4,bold='Notebook')
box('ts',2.35,0.7,'Rádio de telemetria\n(módulo USB)','terra',w=3.9)
box('rx',8.8,6.6,'Receptor\nFS-iA6B','com',w=2.6)
box('tb',8.8,0.7,'Rádio de\ntelemetria','com',w=2.6)
box('px',13.4,3.75,'\n\nArduRover (barco)\ndecide modos e failsafes','ctl',w=3.4,h=2.4,bold='Pixhawk 2.4.8')
box('gps',12.5,7.9,'GPS + bússola\n(no mastro)','ctl',w=2.5)
box('sw',15.8,7.9,'Botão de\nsegurança','ctl',w=2.3)
box('pe',19.3,5.8,'Propulsor esquerdo\nAPISQUEEN + ESC','prop',w=3.0)
box('pd',19.3,1.7,'Propulsor direito\nAPISQUEEN + ESC','prop',w=3.0)
box('bat',8.8,-2.6,'Bateria LiFePO4 4S\n12,8 V, com BMS','pot',w=3.0)
box('pm',13.4,-2.6,'Módulo de potência\n(mede tensão e corrente)','pot',w=3.5)
box('di',19.3,-2.6,'Caixa de distribuição\nAPISQUEEN (12 V)','pot',w=3.4)
line([P('pc','s'),P('ts','n')],'sig',both=True,lab='USB',lp=(2.35,1.85))
line([P('rc','e'),P('rx','w')],'rf',lab='rádio 2,4 GHz (comando)',lp=(6.35,7.1))
line([P('ts','e'),P('tb','w')],'rf',both=True,lab='telemetria (dados)',lp=(6.3,1.15))
x,y=P('rx','e'); line([(x,y),(11.2,y),(11.2,4.45),(11.4,4.45)],'sig',lab='PPM → RCIN',lp=(11.2,5.5))
x,y=P('tb','e'); line([(x,y),(11.0,y),(11.0,3.05),(11.4,3.05)],'sig',both=True,lab='TELEM 1',lp=(11.0,2.2))
x,y=P('gps','s'); line([(x,y),(x,6.3),(12.8,6.3),(12.8,4.95)],'sig',lab='GPS + I2C',lp=(12.5,6.75))
x,y=P('sw','s'); line([(x,y),(x,6.3),(14.0,6.3),(14.0,4.95)],'sig',lab='SWITCH',lp=(15.8,6.75))
line([(15.4,4.45),(16.75,4.45),(16.75,5.8),P('pe','w')[0:2]],'sig',lab='MAIN OUT 1',lp=(16.75,5.2))
line([(15.4,3.05),(16.75,3.05),(16.75,1.7),P('pd','w')[0:2]],'sig',lab='MAIN OUT 3',lp=(16.75,2.35))
line([P('bat','e'),P('pm','w')],'pot')
line([P('pm','e'),P('di','w')],'pot')
x,y=P('pm','n'); line([(x,y),(x,2.55)],'pot',lab='POWER\n(5 V + medição)',lp=(13.4,-0.4))
line([P('di','n'),P('pd','s')],'pot')
x,y=P('di','e'); line([(x,y),(21.8,y),(21.8,5.8),P('pe','e')],'pot')

from matplotlib.patches import Circle, Polygon as Pg, Ellipse, Wedge
def badge(x,y,r=0.5):
    ax.add_patch(Circle((x,y),r,fc='white',ec='#333',lw=1.3,zorder=6))
def R(x,y,w,h,fc,ec='#222',lw=1,z=7,rs=0.03):
    ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle=f'round,pad=0,rounding_size={rs}',fc=fc,ec=ec,lw=lw,zorder=z))
def L(xs,ys,c='#222',lw=1.2,z=7): ax.plot(xs,ys,color=c,lw=lw,zorder=z,solid_capstyle='round')
def ic_radio(x,y):
    R(x,y-0.05,0.62,0.4,'#444'); ax.add_patch(Circle((x-0.16,y-0.05),0.09,fc='#ddd',ec='#111',lw=.8,zorder=8)); ax.add_patch(Circle((x+0.16,y-0.05),0.09,fc='#ddd',ec='#111',lw=.8,zorder=8))
    L([x+0.22,x+0.3],[y+0.15,y+0.38])
def ic_notebook(x,y):
    R(x,y+0.08,0.5,0.32,'#7fa7d6'); ax.add_patch(Pg([(x-0.33,y-0.1),(x+0.33,y-0.1),(x+0.4,y-0.2),(x-0.4,y-0.2)],closed=True,fc='#666',ec='#222',lw=.8,zorder=7))
def ic_tele(x,y):
    R(x-0.06,y-0.1,0.42,0.26,'#3a6ea5'); L([x+0.1,x+0.1],[y+0.03,y+0.38],lw=2.2)
def ic_rx(x,y):
    R(x,y-0.12,0.36,0.3,'#222'); R(x,y-0.12,0.24,0.08,'#3fb34f',ec='#3fb34f',z=8); L([x-0.08,x-0.22],[y+0.03,y+0.36],lw=.9); L([x+0.08,x+0.22],[y+0.03,y+0.36],lw=.9)
def ic_px(x,y):
    R(x,y,0.6,0.42,'#222',rs=0.06); ax.text(x,y+0.02,'PX4',color='white',fontsize=5.5,ha='center',va='center',fontweight='bold',zorder=8)
    for i in range(5): L([x-0.2+i*0.1]*2,[y-0.21,y-0.3],c='#888',lw=1)
def ic_gps(x,y):
    ax.add_patch(Wedge((x,y+0.02),0.26,0,180,fc='#f4f4f4',ec='#222',lw=1,zorder=7)); L([x-0.26,x+0.26],[y+0.02,y+0.02]); L([x,x],[y+0.02,y-0.34],lw=2)
def ic_btn(x,y):
    ax.add_patch(Circle((x,y),0.26,fc='#c0392b',ec='#222',lw=1,zorder=7)); ax.add_patch(Circle((x,y),0.14,fc='#f1948a',ec='#222',lw=.8,zorder=8))
def ic_bat(x,y):
    R(x,y-0.03,0.56,0.32,'#2e86c1'); R(x+0.32,y-0.03,0.06,0.12,'#222'); ax.text(x,y-0.03,'+  −',color='white',fontsize=6,ha='center',va='center',fontweight='bold',zorder=8)
def ic_pm(x,y):
    R(x,y,0.3,0.24,'#2d8a4e'); R(x-0.3,y,0.18,0.16,'#e6c229'); R(x+0.3,y,0.18,0.16,'#e6c229'); L([x,x],[y+0.12,y+0.34],c='#b03a1e',lw=1.2)
def ic_dist(x,y):
    R(x-0.24,y,0.18,0.16,'#e6c229'); L([x-0.15,x+0.05,x+0.2],[y,y,y+0.18],c='#b03a1e',lw=1.6); L([x+0.05,x+0.2],[y,y-0.18],c='#b03a1e',lw=1.6)
    R(x+0.27,y+0.2,0.14,0.12,'#e6c229'); R(x+0.27,y-0.2,0.14,0.12,'#e6c229')
def ic_prop(x,y):
    R(x-0.05,y,0.46,0.22,'#333',rs=0.1); L([x+0.2,x+0.26],[y,y],lw=1.5)
    ax.add_patch(Ellipse((x+0.3,y+0.12),0.07,0.24,fc='#9aa',ec='#222',lw=.7,zorder=8)); ax.add_patch(Ellipse((x+0.3,y-0.12),0.07,0.24,fc='#9aa',ec='#222',lw=.7,zorder=8))
def icon(k,fn):
    x,y,w,h=B[k]; cx,cy=x-w/2+0.48,y
    fn(cx,cy)

import matplotlib.image as mpimg
import os; FOTOS=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fotos/')
def foto(k,arq,S=0.95):
    x,y,w,h=B[k]; cx,cy=x+w/2+0.05,y+h/2+0.12
    ax.add_patch(Rectangle((cx-S/2-0.05,cy-S/2-0.05),S+0.1,S+0.1,fc='white',ec='#333',lw=1.1,zorder=9))
    ax.imshow(mpimg.imread(FOTOS+arq),extent=(cx-S/2,cx+S/2,cy-S/2,cy+S/2),zorder=10,interpolation='antialiased')
for k,a in [('px','pixhawk.jpg'),('rx','receptor.jpg'),('tb','telemetria_kit.jpg'),('ts','telemetria_kit.jpg'),('rc','radio_fsi6.jpg'),('di','distribuicao.jpg'),('pe','propulsor.jpg'),('pd','propulsor.jpg'),('pm','modulo_potencia.jpg'),('sw','botao.jpg'),('bat','bateria.jpg'),('gps','gps.jpg')]:
    foto(k,a)
# conector XT60 na linha bateria -> módulo de potência
xc=(B['pm'][0]+B['pm'][2]/2+B['di'][0]-B['di'][2]/2)/2+0.2; S=0.8
ax.add_patch(Rectangle((xc-S/2-0.05,-1.95-S/2-0.05),S+0.1,S+0.1,fc='white',ec='#333',lw=1.1,zorder=9))
ax.imshow(mpimg.imread(FOTOS+'xt60.jpg'),extent=(xc-S/2,xc+S/2,-1.95-S/2,-1.95+S/2),zorder=10)
ax.text(xc,-1.95+S/2+0.22,'XT60',ha='center',va='center',fontsize=8.6,color='#b03a1e',fontweight='bold',zorder=11)
ax.set_xlim(-0.6,22.3); ax.set_ylim(-4.6,9.9)
# legenda
lx,ly=0.0,-2.3
ax.text(lx,ly+0.9,'Legenda',fontsize=10,fontweight='bold')
for i,(k,t) in enumerate([('rf','enlace sem fio'),('sig','sinal / dados (fio)'),('pot','alimentação (potência)')]):
    st={'sig':dict(color='#333',lw=1.4,ls='-'),'pot':dict(color='#b03a1e',lw=3.2,ls='-'),'rf':dict(color='#1a5fa8',lw=1.6,ls=(0,(5,3)))}[k]
    ax.plot([lx,lx+1.2],[ly-i*0.55,ly-i*0.55],**st); ax.text(lx+1.4,ly-i*0.55,t,va='center',fontsize=9)
ax.text(10.6,9.0,'',fontsize=1)
fig.savefig(out+'.png',dpi=150,bbox_inches='tight'); fig.savefig(out+'.svg',bbox_inches='tight')
