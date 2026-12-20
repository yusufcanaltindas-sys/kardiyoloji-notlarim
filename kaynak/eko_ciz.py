"""Eko temel ölçüm şemaları -> assets/img/eko-*.png  (python3 eko_ciz.py)"""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Polygon, Wedge, Circle, FancyArrowPatch
from matplotlib.path import Path
for f in fm.findSystemFonts():
    if 'Inter' in f and 'Display' not in f: fm.fontManager.addfont(f)
plt.rcParams.update({'font.family':'Inter','font.size':11})
NAVY='#1F2A44';RED='#D0402B';BLUE='#2F7FD8';GRN='#1E9E5A';ORG='#E58A1F';PUR='#7B4FC4'
TIS='#C9CED8';TIS2='#AEB5C3';CAV='#24272E';MUT='#6B7385'
OUT='assets/img/'

def sector(ax,cx,cy,r,a0,a1):
    w=Wedge((cx,cy),r,a0,a1,facecolor=CAV,edgecolor='none',zorder=0);ax.add_patch(w);return w
def blob(ax,pts,fc,clip,z=1,ec='none',lw=0,ls='-'):
    p=Polygon(pts,closed=True,facecolor=fc,edgecolor=ec,lw=lw,ls=ls,zorder=z);ax.add_patch(p);p.set_clip_path(clip);return p
def smooth(pts,n=200):
    pts=np.array(pts+[pts[0]],float);t=np.linspace(0,1,len(pts));tt=np.linspace(0,1,n)
    from scipy.interpolate import CubicSpline
    cs=CubicSpline(t,pts,bc_type='periodic');return cs(tt)
def cal(ax,p1,p2,c,lw=2.2,tick=1.6,z=6):
    (x1,y1),(x2,y2)=p1,p2;ax.plot([x1,x2],[y1,y2],color=c,lw=lw,zorder=z,solid_capstyle='butt')
    d=np.array([x2-x1,y2-y1]);d=d/np.linalg.norm(d);n=np.array([-d[1],d[0]])*tick
    for (x,y) in (p1,p2): ax.plot([x-n[0],x+n[0]],[y-n[1],y+n[1]],color=c,lw=lw,zorder=z)
def num(ax,x,y,k,c):
    ax.add_patch(Circle((x,y),2.3,facecolor=c,edgecolor='white',lw=1.2,zorder=9))
    ax.text(x,y,str(k),color='white',ha='center',va='center',fontsize=10,fontweight='bold',zorder=10)
def legend(fig,items,y0,x=0.05,dy=0.045,fs=11.5):
    for k,(c,t) in enumerate(items):
        yy=y0-k*dy
        fig.patches.append(Circle((x,yy),0.011,transform=fig.transFigure,facecolor=c,edgecolor='none',figure=fig))
        fig.text(x,yy,str(k+1),color='white',ha='center',va='center',fontsize=9,fontweight='bold')
        fig.text(x+0.025,yy,t,ha='left',va='center',fontsize=fs,color='#222')

# ---------------- 1) PLAX ----------------
def plax():
    fig=plt.figure(figsize=(9,10.6),dpi=130);ax=fig.add_axes([0.02,0.37,0.96,0.6]);ax.set_xlim(0,110);ax.set_ylim(80,-12);ax.axis('off')
    W=sector(ax,55,-12,92,38,142)
    blob(ax,[(0,-2),(110,-2),(110,6),(0,6)],TIS2,W)                      # chest wall
    blob(ax,[(0,15),(64,15),(72,14.5),(110,14.5),(110,19),(72,19),(64,20),(0,20.5)],TIS,W)   # IVS -> anterior aortic wall
    blob(ax,smooth([(0,6),(60,5.5),(110,6),(110,6.5),(60,7.2),(0,7)]),TIS,W)  # RV free wall
    blob(ax,[(0,41),(56,41.2),(64,42),(66,44),(66,48),(0,47.5)],TIS,W)   # LV posterior wall
    ax.plot([0,66],[49.5,50],color='#E9ECF2',lw=2.5,zorder=2,clip_path=W)  # pericardium
    blob(ax,[(66,33),(110,33),(110,36.5),(70,36.5),(66,37.5)],TIS,W)     # posterior aortic wall / aorto-mitral curtain
    for yb,s_ in ((19,1),(33,-1)):
        xs=np.linspace(73,92,40);ax.fill_between(xs,yb,yb-s_*2.4*np.sin(np.pi*(xs-73)/19),color=CAV,zorder=2,clip_path=W)
    ax.plot([71,72],[19,25.5],color='white',lw=1.6,zorder=3);ax.plot([71,72],[33,26.5],color='white',lw=1.6,zorder=3)
    la=smooth([(67,38.5),(82,37.5),(98,41),(101,52),(92,64),(76,65),(67,58),(66,48)])
    ax.plot(la[:,0],la[:,1],color=TIS,lw=4,zorder=2,clip_path=W)
    ax.plot([66,59.5],[37.5,41.2],color='white',lw=2.2,solid_capstyle='round',zorder=3)   # anterior mitral leaflet (open)
    ax.plot([66,61],[44,42.4],color='white',lw=2.2,solid_capstyle='round',zorder=3)       # posterior leaflet
    blob(ax,smooth([(32,41.5),(38,37.5),(43,41.5)]),TIS,W)
    for t,x,y in (('RV',36,11),('LV',22,31),('Ao',95,26),('LA',84,52),('IVS',14,17.8),('PW',14,44.3),('perikard',30,52.3)):
        ax.text(x,y,t,color='white',fontsize=10.5 if t!='perikard' else 9,ha='center',va='center',zorder=4,alpha=.85)
    cal(ax,(56,15.2),(56,20.6),RED);cal(ax,(56,20.6),(56,41.2),RED);cal(ax,(56,41.2),(56,47.5),RED)
    num(ax,51,18,1,RED);num(ax,51,31,2,RED);num(ax,51,44.3,3,RED)
    cal(ax,(68.2,20.1),(68.2,36.9),GRN);num(ax,63.4,28,4,GRN)
    cal(ax,(82.5,16.7),(82.5,35.2),BLUE);num(ax,87.5,22,5,BLUE)
    cal(ax,(82.5,38.4),(82.5,64.6),ORG);num(ax,87.5,58,6,ORG)
    cal(ax,(80,7.1),(80,14.5),PUR);num(ax,85,10.8,7,PUR)
    fig.text(0.5,0.977,'Parasternal uzun eksen (PLAX)',ha='center',fontsize=15,fontweight='bold',color=NAVY)
    legend(fig,[(RED,'IVSd: septum kalınlığı, diyastol sonu'),(RED,'LVIDd: sol ventrikül iç çapı, diyastol sonu (sistol sonunda LVIDs)'),
                (RED,'LVPWd: arka duvar kalınlığı, diyastol sonu'),
                (GRN,'LVOT çapı: mid-sistol, anulusa yakın (zoom), iç kenar–iç kenar'),
                (BLUE,'Aort kökü (sinüs düzeyi): diyastol sonu, ön kenar–ön kenar'),
                (ORG,'Sol atriyum AP çapı: sistol sonu (asıl ölçüm hacimdir)'),
                (PUR,'RVOT proksimal çapı: diyastol sonu')],0.325,dy=0.04)
    fig.text(0.05,0.035,'1–3: mitral yaprakçık uçları düzeyinde, sol ventrikül uzun eksenine dik, 2B görüntüde',fontsize=10.5,color=MUT)
    fig.text(0.05,0.012,'iç kenardan iç kenara. Şekil diyastolü gösterir (mitral açık, aort kapağı kapalı).',fontsize=10.5,color=MUT)
    fig.savefig(OUT+'eko-plax.png');plt.close(fig)

# ---------------- 2) M-mod ----------------
def mmod():
    fig=plt.figure(figsize=(9,7.6),dpi=130);ax=fig.add_axes([0.06,0.33,0.9,0.6]);ax.set_xlim(0,100);ax.set_ylim(62,-14);ax.axis('off')
    ax.add_patch(plt.Rectangle((0,-2),100,62,facecolor=CAV,zorder=0))
    t=np.linspace(0,100,800);P=50.0;ph=((t-8)%P)/P
    sysw=lambda ph:np.where(ph<0.38,np.sin(np.pi*np.clip(ph,0,0.38)/0.38*0.5)**1.0,np.where(ph<0.55,1-((ph-0.38)/0.17)**1.2,0))
    sw=np.where(ph<0.38,np.sin(0.5*np.pi*ph/0.38),np.where(ph<0.56,np.cos(0.5*np.pi*(ph-0.38)/0.18),0))
    ivs_top=14-0*sw+1.5*sw;ivs_bot=20+5*sw          # septum moves posteriorly & thickens
    pw_top=44-8*sw;pw_bot=51-6*sw                     # posterior wall moves anteriorly & thickens
    ax.fill_between(t,3,6,color=TIS2,zorder=1)        # chest/RV wall
    ax.fill_between(t,ivs_top,ivs_bot,color=TIS,zorder=1);ax.fill_between(t,pw_top,pw_bot,color=TIS,zorder=1)
    ax.plot(t,53-6*sw,color='#E9ECF2',lw=2.5,zorder=1)
    # mitral anterior leaflet M/W pattern in diastole
    mv=np.where((ph>0.58)&(ph<0.74),36-9*np.sin(np.pi*(ph-0.58)/0.16),np.where((ph>0.86)&(ph<0.97),36-5*np.sin(np.pi*(ph-0.86)/0.11),36))
    ax.plot(t,mv,color='white',lw=1.3,zorder=2,alpha=.8)
    for txt,y in (('RV',10),('IVS',17.5),('LV',30),('PW',47.5)):ax.text(1.5,y,txt,color='white',fontsize=10,va='center',zorder=5)
    # ECG
    ecg=np.zeros_like(t)
    for k in range(3):
        c=8+k*P;ecg+= -7*np.exp(-((t-c)/0.6)**2)+1.6*np.exp(-((t-c+0.9)/0.5)**2)-2.2*np.exp(-((t-c-12)/3)**2)-1.2*np.exp(-((t-c+8)/2)**2)
    ax.plot(t,-7+ecg,color=GRN,lw=1.6,zorder=3);ax.text(99,-11,'EKG',color=GRN,ha='right',fontsize=10)
    ed=8+P;es=8+P+0.36*P
    for x,c,l in ((ed,RED,'diyastol sonu\n(QRS başı)'),(es,BLUE,'sistol sonu\n(septumun en geri noktası)')):
        ax.plot([x,x],[-13,59],color=c,lw=1,ls=(0,(4,3)),zorder=4);ax.text(x,60.5,l,color=c,ha='center',va='top',fontsize=10)
    i=np.argmin(abs(t-ed));j=np.argmin(abs(t-es))
    x0=ed+1.6
    cal(ax,(x0,ivs_top[i]),(x0,ivs_bot[i]),RED,tick=1.1);cal(ax,(x0,ivs_bot[i]),(x0,pw_top[i]),RED,tick=1.1);cal(ax,(x0,pw_top[i]),(x0,pw_bot[i]),RED,tick=1.1)
    cal(ax,(es+1.6,ivs_bot[j]),(es+1.6,pw_top[j]),BLUE,tick=1.1)
    for y,k in ((17,1),(32,2),(47.5,3)): num(ax,x0+5.5,y,k,RED)
    num(ax,es+7,30,4,BLUE)
    fig.text(0.5,0.965,'M-mod: sol ventrikül (PLAX, mitral uçları düzeyi)',ha='center',fontsize=15,fontweight='bold',color=NAVY)
    legend(fig,[(RED,'IVSd'),(RED,'LVIDd'),(RED,'LVPWd   (1–3 diyastol sonunda)'),(BLUE,'LVIDs: sistol sonunda iç çap')],0.215,dy=0.042)
    fig.text(0.4,0.215,'Zamansal çözünürlüğü yüksektir, ama imleç',fontsize=10.5,color=MUT)
    fig.text(0.4,0.185,'sol ventrikül uzun eksenine dik değilse çaplar',fontsize=10.5,color=MUT)
    fig.text(0.4,0.155,'olduğundan büyük çıkar. ASE 2015: lineer',fontsize=10.5,color=MUT)
    fig.text(0.4,0.125,'ölçümler tercihen 2B görüntüden alınır.',fontsize=10.5,color=MUT)
    fig.savefig(OUT+'eko-mmod.png');plt.close(fig)

# ---------------- 3) A4C ----------------
def a4c():
    fig=plt.figure(figsize=(9,10.8),dpi=130);ax=fig.add_axes([0.02,0.36,0.96,0.61]);ax.set_xlim(0,110);ax.set_ylim(84,-12);ax.axis('off')
    W=sector(ax,55,-12,96,36,144)
    heart=smooth([(55,0),(66,4),(79,18),(90,40),(93,56),(92,72),(84,82),(58,83),(26,81),(17,67),(18,50),(27,30),(42,8)])
    blob(ax,heart,TIS,W)
    LV=[(60.5,8),(67,14),(74,26),(80,40),(82.5,52),(70,54),(59,53),(58,40),(58,24),(58.5,13)]
    RV=[(50.5,13),(45,19),(37,31),(28.5,44),(25.5,50),(37,51.5),(51,50.5),(52,36),(52,22)]
    LA=[(60,57),(71,56.5),(83,57),(86,67),(80,77),(66,78),(58,70)]
    RA=[(26,55),(39,54),(51.5,55),(52,65),(46,75),(31,75),(24.5,65)]
    for P_ in (LV,RV,LA,RA): blob(ax,smooth(P_),CAV,W,z=2)
    for x0,y0,x1,y1 in ((59,53.5,63.5,44),(82.5,53,77.5,44.5),(26,51,30.5,43.5),(51,51,47,44)):
        ax.plot([x0,x1],[y0,y1],color='white',lw=2,solid_capstyle='round',zorder=3)
    for t_,x,y in (('LV',70,30),('RV',41,35),('LA',72,68),('RA',38,66)):ax.text(x,y,t_,color='white',fontsize=11,ha='center',va='center',zorder=4,alpha=.85)
    lv=smooth(LV);ax.plot(lv[:,0],lv[:,1],color=ORG,lw=2,ls=(0,(4,2.5)),zorder=5);num(ax,88,30,1,ORG)
    la=smooth(LA);ax.plot(la[:,0],la[:,1],color=PUR,lw=2,ls=(0,(4,2.5)),zorder=5);num(ax,92,68,2,PUR)
    cal(ax,(27.3,47.5),(51.6,47.5),BLUE,tick=1.3);num(ax,20,44,3,BLUE)
    ax.plot([55,26],[-12,51],color=GRN,lw=1.6,ls=(0,(2,2)),zorder=5);ax.add_patch(Circle((26,51),1.2,facecolor='none',edgecolor=GRN,lw=2,zorder=6));num(ax,21,55.5,4,GRN)
    ax.plot([55,70.5],[-12,45],color='white',lw=1,ls=(0,(2,3)),zorder=5,alpha=.7)
    for yy in (44.2,46.4): ax.plot([69.3,71.9],[yy,yy],color=RED,lw=2.4,zorder=6)
    num(ax,75.5,40,5,RED)
    for (x,y) in ((59,53.3),(82.6,52.8)): ax.add_patch(plt.Rectangle((x-1.3,y-1.6),2.6,3.2,facecolor='none',edgecolor='#11B5B5',lw=2,zorder=6))
    num(ax,64,59,6,'#11A5A5');num(ax,89,50,6,'#11A5A5')
    fig.text(0.5,0.978,'Apikal dört boşluk (A4C)',ha='center',fontsize=15,fontweight='bold',color=NAVY)
    legend(fig,[(ORG,'LV hacimleri ve EF: biplan Simpson (A4C + A2C), diyastol ve sistol sonunda'),
                (PUR,'Sol atriyum hacmi: sistol sonu (mitral açılmadan hemen önce), A4C + A2C'),
                (BLUE,'Sağ ventrikül bazal çapı: RV odaklı A4C, diyastol sonu'),
                (GRN,'TAPSE: M-mod imleci lateral triküspit anulusundan'),
                (RED,'Mitral akım (PW): örnek hacim yaprakçık uçlarında (E, A, DT)'),
                ('#11A5A5',"Doku Doppler e': septal ve lateral mitral anulus")],0.32,dy=0.042)
    fig.text(0.05,0.035,'Simpson izinde papiller kaslar boşluğa dahil edilir; apeks kısaltılmamış (foreshortening yok)',fontsize=10.5,color=MUT)
    fig.text(0.05,0.012,'görüntü gerekir. Sol atriyum hacmine pulmoner venler ve atriyal apendiks katılmaz.',fontsize=10.5,color=MUT)
    fig.savefig(OUT+'eko-a4c.png');plt.close(fig)

# ---------------- 4) Doppler eğrileri ----------------
def panel(ax,title,tag,c):
    ax.set_facecolor(CAV);ax.set_xticks([]);ax.set_yticks([])
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.set_title(title,fontsize=11.5,color=NAVY,fontweight='bold',loc='left',pad=6)
    ax.text(0.98,0.95,tag,transform=ax.transAxes,ha='right',va='top',fontsize=9.5,color='white',bbox=dict(boxstyle='round,pad=0.3',fc=c,ec='none'))
def doppler():
    fig,axs=plt.subplots(3,2,figsize=(9,11),dpi=130);fig.subplots_adjust(left=0.04,right=0.96,top=0.93,bottom=0.03,hspace=0.42,wspace=0.12)
    fig.text(0.5,0.968,'Doppler ve M-mod eğrileri: ne, nerede ölçülür?',ha='center',fontsize=15,fontweight='bold',color=NAVY)
    t=np.linspace(0,10,1000);g=lambda m,s,a:a*np.exp(-((t-m)/s)**2)
    # a) mitral inflow
    ax=axs[0,0];panel(ax,'Mitral akım (A4C)','PW · uçlarda',RED)
    y=np.zeros_like(t)
    for c in (1,6): 
        e=np.where((t>c)&(t<c+0.6),(t-c)/0.6,0)+np.where((t>=c+0.6)&(t<c+2.0),1-(t-c-0.6)/1.4,0);y+=0.9*e
        y+=g(c+2.9,0.35,0.55)
    ax.fill_between(t,0,y,color='#E9ECF2',alpha=.85);ax.axhline(0,color='white',lw=.8);ax.set_ylim(-0.3,1.2);ax.set_xlim(0,10)
    ax.text(1.6,0.95,'E',color=RED,fontsize=12,fontweight='bold',ha='center');ax.text(3.9,0.62,'A',color=RED,fontsize=12,fontweight='bold',ha='center')
    ax.annotate('',xy=(3.0,-0.12),xytext=(1.6,-0.12),arrowprops=dict(arrowstyle='<->',color=ORG,lw=1.5));ax.text(2.3,-0.25,'DT',color=ORG,ha='center',fontsize=10)
    ax.plot([1.6,3.0],[0.9,0],color=ORG,lw=1.3,ls='--')
    # b) TDI
    ax=axs[0,1];panel(ax,"Mitral anulus doku Doppler",'TDI · septal + lateral','#11A5A5')
    y=np.zeros_like(t)
    for c in (0.5,5.5): y+=g(c+0.9,0.35,0.55)-g(c+2.4,0.35,0.9)-g(c+4.1,0.3,0.6)
    ax.plot(t,y,color='#E9ECF2',lw=2);ax.axhline(0,color='white',lw=.8);ax.set_ylim(-1.15,0.85);ax.set_xlim(0,10)
    for x,yy,l in ((1.4,0.62,"s'"),(2.9,-1.05,"e'"),(4.6,-0.78,"a'")):ax.text(x,yy,l,color='#11C5C5',fontsize=12,fontweight='bold',ha='center')
    # c) TAPSE
    ax=axs[1,0];panel(ax,'TAPSE (A4C, lateral triküspit anulus)','M-mod',GRN)
    ph=(t%5)/5;mot=np.where(ph<0.4,np.sin(0.5*np.pi*ph/0.4),np.where(ph<0.6,np.cos(0.5*np.pi*(ph-0.4)/0.2),0))
    yy=0.15+0.6*mot;ax.fill_between(t,yy,yy+0.08,color='#E9ECF2');ax.set_ylim(1.05,-0.05);ax.set_xlim(0,10)
    ax.annotate('',xy=(2.0,0.75),xytext=(2.0,0.15),arrowprops=dict(arrowstyle='<->',color=GRN,lw=1.8));ax.text(3.2,0.55,'TAPSE\n(<17 mm azalmış)',color='#6EE7A0',fontsize=10,va='center')
    # d) TR CW
    ax=axs[1,1];panel(ax,'Triküspit yetersizliği (birden çok pencere)','CW',BLUE)
    y=np.zeros_like(t)
    for c in (0.8,5.8): y+=np.where((t>c)&(t<c+3),-np.clip(np.sin(np.pi*(t-c)/3),0,1)**0.8*3.0,0)
    ax.fill_between(t,0,y,color='#E9ECF2',alpha=.9);ax.axhline(0,color='white',lw=.8);ax.set_ylim(-3.8,0.5);ax.set_xlim(0,10)
    ax.axhline(-3.0,color=BLUE,lw=1.2,ls='--');ax.text(9.8,-3.3,'Vmax',color='#8DBDF2',ha='right',fontsize=10.5)
    ax.text(5,-3.65,'sPAB = 4 × Vmax² + RAB',color='white',fontsize=10,ha='center')
    # e) LVOT VTI
    ax=axs[2,0];panel(ax,'LVOT akımı (A5C, kapağın ~5 mm altı)','PW',RED)
    y=np.zeros_like(t)
    for c in (1,6): y+=np.where((t>c)&(t<c+2.6),-np.clip(np.sin(np.pi*(t-c)/2.6),0,1)**1.2*1.0,0)
    ax.fill_between(t,0,y,color='#E9ECF2',alpha=.35);ax.plot(t,y,color='#E9ECF2',lw=1.5)
    ax.fill_between(t[(t>1)&(t<3.6)],0,y[(t>1)&(t<3.6)],color=ORG,alpha=.55);ax.text(2.3,-0.5,'VTI',color='white',ha='center',fontsize=11,fontweight='bold')
    ax.axhline(0,color='white',lw=.8);ax.set_ylim(-1.3,0.3);ax.set_xlim(0,10)
    ax.text(5,-1.18,'Atım hacmi = LVOT alanı × VTI',color='white',fontsize=10,ha='center')
    # f) IVC
    ax=axs[2,1];panel(ax,'Vena kava inferior (subkostal)','2B / M-mod',PUR)
    top=0.25+np.where((t>5)&(t<6.6),0.22*np.sin(np.pi*(t-5)/1.6),0)+0.02*np.sin(2*np.pi*t/1.5)
    bot=0.80-np.where((t>5)&(t<6.6),0.22*np.sin(np.pi*(t-5)/1.6),0)-0.02*np.sin(2*np.pi*t/1.5)
    ax.fill_between(t,top-0.06,top,color='#E9ECF2');ax.fill_between(t,bot,bot+0.06,color='#E9ECF2');ax.set_ylim(1.0,0);ax.set_xlim(0,10)
    ax.annotate('',xy=(2,bot[200]),xytext=(2,top[200]),arrowprops=dict(arrowstyle='<->',color='#B79CF0',lw=1.6));ax.text(2.2,0.52,'ekspiryum çapı',color='#C9B6F5',fontsize=10,va='center')
    ax.annotate('',xy=(5.8,bot[580]),xytext=(5.8,top[580]),arrowprops=dict(arrowstyle='<->',color='#B79CF0',lw=1.6));ax.text(6.05,0.52,'koklama',color='#C9B6F5',fontsize=10,va='center')
    ax.text(5,0.95,'Sağ atriyum girişinin 1–2 cm proksimali',color='white',fontsize=9.5,ha='center')
    fig.savefig(OUT+'eko-doppler.png');plt.close(fig)

if __name__=='__main__':
    plax();mmod();a4c();doppler()
