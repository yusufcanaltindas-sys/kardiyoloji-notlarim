import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
rng=np.random.default_rng(3)
FS=1000
def g(t,c,a,s): return a*np.exp(-0.5*((t-c)/s)**2)

# Morfolojiler: QRS başlangıcına göre (zaman, genlik, genişlik)
M={
'II':[(.012,-.08,.006),(.04,1.1,.012),(.068,-.2,.01),(.30,.3,.05)],
'V1':[(.02,.25,.01),(.055,-1.0,.015),(.30,.12,.05)],
'V6':[(.012,-.12,.007),(.045,1.3,.013),(.075,-.15,.01),(.30,.35,.05)],
'RBBB_V1':[(.02,.3,.01),(.055,-.45,.012),(.105,.9,.02),(.32,-.25,.05)],
'RBBB_V6':[(.012,-.1,.007),(.04,1.1,.013),(.095,-.35,.026),(.32,.3,.05)],
'LBBB_V1':[(.02,.08,.008),(.075,-1.4,.035),(.19,.18,.06),(.33,.45,.06)],
'LBBB_V6':[(.05,1.0,.022),(.105,1.1,.022),(.2,-.12,.05),(.34,-.35,.06)],
'LAFB_I':[(.012,-.15,.007),(.05,1.0,.014),(.30,.25,.05)],
'LAFB_aVL':[(.012,-.12,.007),(.05,1.1,.014),(.30,.25,.05)],
'LAFB_II':[(.02,.25,.01),(.06,-.55,.016),(.30,.15,.05)],
'LAFB_III':[(.02,.25,.01),(.06,-.9,.016),(.30,.1,.05)],
'LAFB_aVF':[(.02,.25,.01),(.06,-.75,.016),(.30,.12,.05)],
'LINF_QS':[(.045,-.8,.018),(.30,-.15,.05)],
'WIDE':[(.05,.9,.03),(.12,-.5,.03),(.36,-.35,.07)],
'VT':[(.06,1.2,.04),(.15,-.3,.035),(.38,-.45,.07)],
'FUS':[(.03,1.1,.022),(.09,-.35,.022),(.33,-.05,.06)],
'VT_V1':[(.03,.3,.012),(.08,1.3,.03),(.16,.7,.025),(.36,-.4,.07)],
'WPW':[(.03,.35,.025),(.075,1.1,.014),(.105,-.2,.01),(.30,-.2,.05)],
}
for i,(r,s) in enumerate([(.2,-1.0),(.4,-1.3),(.75,-.85),(1.05,-.5),(1.3,-.25),(1.2,-.1)]):
    M['P%d'%(i+1)]=[(.02,r,.012),(.055,s,.015),(.30,.1+.05*i,.05)]

def signal(dur,events,base=None):
    t=np.arange(0,dur,1/FS); y=np.zeros_like(t)
    for e in events:
        k=e[0]
        if k=='P': y+=g(t,e[1]+.04,e[2] if len(e)>2 else .15,.022)
        elif k=='Q':
            for c,a,s in M[e[2]]: y+=g(t,e[1]+c,a*(e[3] if len(e)>3 else 1),s)
    if base is not None: y+=base(t)
    return t,y

def grid(ax,dur,ymin,ymax):
    ax.set_facecolor('#fff7f7')
    for x in np.arange(0,dur+1e-9,.04): ax.axvline(x,color='#f6c9c9',lw=.5 if round(x/.04)%5 else 1.1,zorder=0)
    for v in np.arange(np.floor(ymin*10)/10,ymax+1e-9,.1): ax.axhline(v,color='#f6c9c9',lw=.5 if round(v*10)%5 else 1.1,zorder=0)
    ax.set_xlim(0,dur);ax.set_ylim(ymin,ymax);ax.set_xticks([]);ax.set_yticks([])
    for s in ax.spines.values(): s.set_color('#e0a0a0')
    ax.set_aspect(.4)  # 25 mm/sn, 10 mm/mV

def fig(panels,cols,name,title=None,w=None):
    rows=int(np.ceil(len(panels)/cols))
    durs=[p['dur'] for p in panels]; dmax=max(durs)
    hs=[p.get('ylim',(-1.5,1.5)) for p in panels]; hmax=max(b-a for a,b in hs)
    W=w or (dmax*cols*4.2+.3); H=rows*(hmax*1.68+.55)
    f,axs=plt.subplots(rows,cols,figsize=(W,H),squeeze=False)
    for ax in axs.flat: ax.axis('off')
    for ax,p in zip(axs.flat,panels):
        ax.axis('on'); y0,y1=p.get('ylim',(-1.5,1.5)); grid(ax,p['dur'],y0,y1)
        t,y=signal(p['dur'],p['ev'],p.get('base'))
        ax.plot(t,y,color='#111',lw=1.6,zorder=3)
        ax.text(.02,y1-.08,p['lab'],fontsize=12,fontweight='bold',va='top',color='#0b2a5b',zorder=4,
                bbox=dict(fc='white',ec='none',alpha=.85,pad=1.5))
        for a in p.get('ann',[]):
            x,yy,txt=a[:3]; c=a[3] if len(a)>3 else '#c0392b'
            ax.annotate(txt,(x,yy),xytext=(x+a[4] if len(a)>4 else x,yy+(a[5] if len(a)>5 else .45)),fontsize=10,color=c,fontweight='bold',ha='center',zorder=5,
                        arrowprops=dict(arrowstyle='->',color=c,lw=1.3),bbox=dict(fc='white',ec='none',alpha=.8,pad=1))
        for x0,x1,yy,txt in p.get('br',[]):
            ax.annotate('',(x0,yy),(x1,yy),arrowprops=dict(arrowstyle='<->',color='#1a5fb4',lw=1.3),zorder=5)
            ax.text((x0+x1)/2,yy+.06,txt,ha='center',va='bottom',fontsize=9.5,color='#1a5fb4',fontweight='bold',zorder=5,bbox=dict(fc='white',ec='none',alpha=.8,pad=.8))
    if title: f.suptitle(title,fontsize=14,fontweight='bold',color='#b71c1c',y=.995)
    f.tight_layout(pad=.4); f.savefig('assets/img/'+name,dpi=130); plt.close(f); print(name)

def beat(tb,m,pr=.16,p=True,pa=.15): return ([('P',tb-pr,pa)] if p else [])+[('Q',tb,m)]

# 1. Normal: V1, V6 ve R progresyonu
fig([{'dur':.8,'ev':beat(.25,'V1'),'lab':'V1: rS','ann':[(.27,.27,'septal r',None,-.1,.5),(.305,-1.0,'derin S',None,.15,-.45)]},
     {'dur':.8,'ev':beat(.25,'V6'),'lab':'V6: qR','ann':[(.262,-.12,'septal q',None,-.12,-.5)]}],2,'ekg-normal-v1v6.png')
fig([{'dur':.6,'ev':beat(.2,'P%d'%i),'lab':'V%d'%i,'ylim':(-1.5,1.5)} for i in range(1,7)],3,'ekg-r-progresyon.png','R progresyonu: geçiş zonu V3–V4')

# 2. Dal blokları ve LAFB
fig([{'dur':.8,'ev':beat(.25,'RBBB_V1'),'lab':'RBBB, V1: rSR\'','ann':[(.355,.9,"R'",None,.12,.3),(.43,-.25,'negatif T',None,.15,-.5)]},
     {'dur':.8,'ev':beat(.25,'RBBB_V6'),'lab':'RBBB, V6','ann':[(.345,-.35,'geniş S',None,.13,-.45)]},
     {'dur':.8,'ev':beat(.25,'LBBB_V1'),'lab':'LBBB, V1: QS','ann':[(.325,-1.4,'geniş, derin QS',None,.2,.0),(.58,.45,'ST↑, T+',None,.1,.4)]},
     {'dur':.8,'ev':beat(.25,'LBBB_V6'),'lab':'LBBB, V6','ann':[(.33,1.12,'çentikli R, q yok',None,.12,.3),(.59,-.35,'T−',None,.08,-.5)]}],2,'ekg-dal-bloklari.png')
fig([{'dur':.6,'ev':beat(.2,'LAFB_'+l),'lab':l+(': qR' if l in('I','aVL') else ': rS'),'ylim':(-1.05,1.25)} for l in ['I','II','aVL','III','aVF']]+
    [{'dur':.6,'ev':beat(.2,'LINF_QS'),'lab':'Karşılaştır: QS = eski inferior MI','ylim':(-1.05,1.25)}],2,'ekg-lafb.png','Sol ön fasiküler blok: D1–aVL qR, inferiorda rS')

# 3. AV bloklar (D2)
def avstrip(pp,prs,dur,m='II',ofs=.2):
    ev=[];t=ofs
    for pr in prs:
        ev.append(('P',t))
        if pr: ev.append(('Q',t+pr,m))
        t+=pp
    return ev
S=[]
S.append({'dur':4.2,'ev':avstrip(.85,[.30]*5,4.2),'lab':'Birinci derece: PR 300 ms, sabit, atım düşmez','ylim':(-.6,1.3),'br':[(.24,.54,.3,'PR 300')]})
S.append({'dur':4.2,'ev':avstrip(.7,[.18,.26,.30,None,.18,.26],4.2),'lab':'Mobitz I (Wenckebach): PR uzar, sonra QRS düşer','ylim':(-.6,1.3),
          'ann':[(2.34,.17,'iletilmeyen P',None,0,.6)],'br':[(.24,.42,.3,'180'),(.94,1.2,.3,'260'),(1.64,1.94,.3,'300')]})
S.append({'dur':4.2,'ev':avstrip(.7,[.16,.16,.16,None,.16,.16],4.2,'WIDE'),'lab':'Mobitz II: PR sabit, QRS aniden düşer (sıklıkla geniş QRS)','ylim':(-.6,1.3),
          'ann':[(2.34,.17,'iletilmeyen P',None,0,.6)],'br':[(.24,.4,.3,'160'),(.94,1.1,.3,'160'),(1.64,1.8,.3,'160')]})
S.append({'dur':4.2,'ev':avstrip(.6,[.2,None]*4,4.2),'lab':'2:1 AV blok: her iki P\'den biri iletilmez','ylim':(-.6,1.3),'ann':[(.84,.17,'P',None,0,.5),(2.04,.17,'P',None,0,.5)]})
ev=[('P',.15+i*.66) for i in range(7)]+[('Q',.55+i*1.45,'II') for i in range(3)]
S.append({'dur':4.2,'ev':ev,'lab':'Tam AV blok: P\'ler (90/dk) ve QRS\'ler (41/dk) bağımsız','ylim':(-.6,1.3),
          'ann':[(.19,.17,'P',None,0,.5),(1.51,.17,'P',None,0,.5),(2.83,.17,'P',None,0,.5),(3.49,.17,'P',None,0,.5)]})
for i,s in enumerate(S): fig([s],1,'ekg-avblok-%d.png'%(i+1))

# 4. Dar QRS'li taşikardiler
def tachy(rr,dur,m,rp,pa,ofs=.15):
    ev=[];t=ofs
    while t<dur-.1: ev+=[('Q',t,m),('P',t+rp-.04,pa)]; t+=rr
    return ev
fig([{'dur':2.2,'ev':tachy(.34,2.2,'V1',.085,.14),'lab':'Tipik AVNRT, V1: psödo r\'','ylim':(-1.3,1.0),'ann':[(.61,.13,"psödo r'",None,.12,.5)]},
     {'dur':2.2,'ev':tachy(.34,2.2,'II',.085,-.16),'lab':'Tipik AVNRT, D2: psödo S','ylim':(-1.3,1.4),'ann':[(.61,-.2,'psödo S',None,.12,-.55)]},
     {'dur':2.2,'ev':tachy(.34,2.2,'II',.15,-.18),'lab':'Ortodromik AVRT, D2: P ST segmentinde (RP > 70 ms)','ylim':(-1.3,1.4),'ann':[(.67,-.2,'retrograd P',None,.12,-.6)]},
     {'dur':2.2,'ev':tachy(.55,2.2,'II',.40,.2),'lab':'Uzun RP taşikardi, D2: P bir sonraki QRS\'e yakın','ylim':(-1.0,1.4),'ann':[(.59,.2,'P',None,0,.5)],'br':[(.15,.55,-.4,'RP uzun'),(.55,.70,-.4,'PR')]}],
    1,'ekg-dar-qrs.png',w=9.5)

# 5. WPW ve preeksite AF
fig([{'dur':.8,'ev':beat(.25,'II'),'lab':'Normal','ann':[],'br':[(.09,.25,-.35,'PR 160')]},
     {'dur':.8,'ev':beat(.25,'WPW',pr=.10),'lab':'WPW','ann':[(.275,.3,'delta',None,-.17,.45),(.55,-.2,'T zıt yönde',None,.08,-.5)],'br':[(.15,.25,-.35,'PR<120')]}],2,'ekg-wpw.png')
ev=[];t=.12
while t<4.1:
    k=rng.uniform(.4,1.0); ev.append(('Q',t,'WPW')); M.setdefault('x',0)
    ev[-1]=('Q',t,'WPW',1); t+=rng.uniform(.2,.42)
# değişken preeksitasyon: genişlik ve delta farklı morfoloji listeleri
PE=[[(.03,.35*a,.025*a+.01),(.075+.02*a,1.1+.2*a,.014+.01*a),(.12+.02*a,-.4*a,.02),(.3,-.3*a,.05)] for a in (.3,.6,1,1.4)]
for i,a in enumerate(PE): M['PE%d'%i]=a
ev=[('Q',e[1],'PE%d'%rng.integers(4)) for e in ev]
fig([{'dur':4.2,'ev':ev,'lab':'Preeksite AF: hızlı, geniş, düzensiz; QRS şekli atımdan atıma değişir','ylim':(-1.0,1.9)}],1,'ekg-preeksite-af.png')

# 6. Geniş QRS: AV disosiyasyon, capture, füzyon
ev=[('Q',.15+i*.4,'VT') for i in range(10) if i not in (5,8)]+[('P',.32+i*.72) for i in range(6)]
ev+=[('Q',1.94,'II'),('Q',3.35,'FUS')]
fig([{'dur':4.2,'ev':ev,'lab':'VT: AV disosiyasyon, capture ve füzyon atımları (D2)','ylim':(-1.1,1.9),
      'ann':[(.36,.15,'P',None,0,.55),(1.8,.15,'P',None,0,.55),(1.98,1.1,'capture',None,0,.45),(3.38,1.1,'füzyon',None,0,.45)]}],1,'ekg-vt-disosiyasyon.png')
fig([{'dur':.8,'ev':beat(.25,'RBBB_V1'),'lab':"Aberan ileti, V1: trifazik rSR'",'ann':[(.355,.9,"R' > r",None,.14,.3)],'ylim':(-1.0,1.9)},
     {'dur':.8,'ev':[('Q',.25,'VT_V1')],'lab':'VT lehine, V1: sol tepe büyük','ann':[(.335,1.3,'sol kulak büyük',None,.22,-.15)],'ylim':(-1.0,1.9)}],2,'ekg-v1-vt-aberan.png')

# 7. AF, flutter, Ashman
fib=lambda t: .05*np.sin(2*np.pi*6.3*t)+.035*np.sin(2*np.pi*8.7*t+1)+.02*np.sin(2*np.pi*11*t+2)
ev=[];t=.1
for d in [.52,.78,.44,.95,.6,.48,.83,.55]: ev.append(('Q',t,'II')); t+=d
fig([{'dur':4.2,'ev':ev,'base':fib,'lab':'AF (D2): RR tamamen düzensiz, P yok, f dalgaları','ylim':(-.6,1.4)}],1,'ekg-af.png')
saw=lambda t: np.where((t*5)%1<.7,.14-.28*((t*5)%1)/.7,-.14+.28*(((t*5)%1)-.7)/.3)
ev=[('Q',.12+i*.4,'II') for i in range(11)]
fig([{'dur':4.2,'ev':ev,'base':saw,'lab':'Tipik flutter (D2): negatif testere dişi F dalgaları, 2:1 iletim, hız 150/dk','ylim':(-.6,1.4)}],1,'ekg-flutter.png')
ev=[('Q',.15,'V1'),('Q',.65,'V1'),('Q',1.85,'V1'),('Q',2.15,'RBBB_V1'),('Q',2.75,'V1'),('Q',3.3,'V1'),('Q',3.8,'V1')]
fig([{'dur':4.2,'ev':ev,'base':fib,'lab':"Ashman fenomeni (V1): uzun RR'den sonra kısa RR, sağ dal bloğu morfolojisi",'ylim':(-1.3,1.3),
      'br':[(.67,1.87,.95,'uzun RR'),(1.87,2.17,.95,'kısa')],'ann':[(2.25,.9,'aberan atım',None,.35,-.1)]}],1,'ekg-ashman.png')
