"""PLAX ölçümleri, evre evre -> assets/img/plax-*.png"""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Polygon, Wedge, Circle
from scipy.interpolate import CubicSpline
for f in fm.findSystemFonts():
    if 'Inter' in f and 'Display' not in f: fm.fontManager.addfont(f)
plt.rcParams.update({'font.family':['Inter','DejaVu Sans'],'font.size':11})
NAVY='#1F2A44';RED='#D0402B';BLUE='#2F7FD8';GRN='#1E9E5A';ORG='#E58A1F';PUR='#7B4FC4';TEAL='#0E9AA7';PNK='#C2378B'
TIS='#C9CED8';TIS2='#AEB5C3';CAV='#24272E';MUT='#5F6779';VAL='#FFE27A'
def spl(p,n=200):
    p=np.array(p,float);t=np.linspace(0,1,len(p));return CubicSpline(t,p)(np.linspace(0,1,n))
def cal(ax,x,y1,y2,c):
    ax.plot([x,x],[y1,y2],color=c,lw=2.6,zorder=6,solid_capstyle='butt')
    for y in(y1,y2):ax.plot([x-1.4,x+1.4],[y,y],color=c,lw=2.6,zorder=6)
def num(ax,x,y,k,c):
    ax.add_patch(Circle((x,y),2,facecolor=c,edgecolor='white',lw=1.2,zorder=9));ax.text(x,y+.1,str(k),color='white',ha='center',va='center',fontsize=10.5,fontweight='bold',zorder=10)
def view(name,title,sub,mitral,aort,sys_,items,note):
    n=len(items);H=7.35+.36*n+.3*len(note)
    fig=plt.figure(figsize=(9,H),dpi=130)
    def Y(inch):return 1-inch/H
    ax=fig.add_axes([.01,Y(7.15),.98,5.75/H]);ax.set_xlim(2,110);ax.set_ylim(74,-1);ax.set_aspect('equal');ax.axis('off')
    W=Wedge((56,-14),88,24,156,facecolor=CAV,edgecolor='none',zorder=0);ax.add_patch(W)
    def blob(p,fc=TIS,z=1):
        q=Polygon(p,closed=True,facecolor=fc,edgecolor='none',zorder=z);ax.add_patch(q);q.set_clip_path(W)
    def line(p,c,lw,z=3):
        p=np.array(p);l,=ax.plot(p[:,0],p[:,1],color=c,lw=lw,zorder=z,solid_capstyle='round');l.set_clip_path(W)
    sb=20+3.2*sys_;pt=41.2-4.6*sys_
    blob([(0,-14),(112,-14),(112,5),(0,5)],TIS2);blob([(0,5),(112,5),(112,7),(0,7)])
    blob([(0,15),(64,15),(72,14.5),(112,14.5),(112,18),(89,18),(89,19),(73,19),(64,sb-.6*sys_),(56,sb),(0,sb+.4)])
    blob([(0,pt),(54,pt),(60,pt+2+2.6*sys_),(66,45.3),(66,49),(0,47.5)])
    line([(0,49.6),(66,51)],'#EEF1F6',2.6,2)
    blob([(66,33),(89,33),(89,34),(112,34),(112,37.4),(66,37)])
    xs=np.linspace(73,88,40);b=2.5*np.sin(np.pi*(xs-73)/15)
    for y0,s in((19,-1),(33,1)):
        q=ax.fill_between(xs,y0,y0+s*b,color=CAV,zorder=2);q.set_clip_path(W)
    e=1.2*sys_
    line(spl([(66.5,37.6),(82,37.8),(97,40),(103+e,50),(96+e,61+e),(80,65+e),(69,60+e),(66,49)]),TIS,5,2)
    if mitral: line([(66,36.5),(60,31.5),(56.5,31)],VAL,3.2,5);line([(66,45.6),(61,43.3),(58.5,43.4)],VAL,3.2,5)
    else: line(spl([(66,36.5),(62.8,38.2),(61.2,41)]),VAL,3.2,5);line(spl([(66,45.6),(63.2,44),(61.2,41)]),VAL,3.2,5)
    if aort: line([(72,19),(80,20)],VAL,3,5);line([(72,33),(80,32)],VAL,3,5)
    else: line([(72,19),(74.5,25.9),(77.5,26)],VAL,3,5);line([(72,33),(74.5,26.1),(77.5,26)],VAL,3,5)
    for t,x,y in(('RV',34,11),('LV',22,31),('Ao',104,26),('LA',93,52),('IVS',22,17.6),('PW',22,44.3)):
        ax.text(x,y,t,color=NAVY if t in('IVS','PW') else 'white',fontsize=11,ha='center',va='center',zorder=4)
    if aort:
        ax.annotate('',xy=(97,26),xytext=(73.5,26),arrowprops=dict(arrowstyle='-|>',color='#FF8A7A',lw=2.6),zorder=4)
    for k,(x,y1,y2,c,dx,dy,_) in enumerate(items,1):
        cal(ax,x,y1,y2,c);num(ax,x+dx,(y1+y2)/2+dy,k,c)
    fig.text(.5,Y(.3),title,ha='center',va='center',fontsize=17,fontweight='bold',color=NAVY)
    fig.text(.5,Y(.65),sub,ha='center',va='center',fontsize=11.5,color=MUT)
    for x,t,o in((.27,'Mitral (AV) kapak',mitral),(.73,'Aort (semilüner) kapak',aort)):
        fig.text(x,Y(1.08),f'{t}: {"AÇIK" if o else "KAPALI"}',ha='center',va='center',fontsize=13,fontweight='bold',color='white',bbox=dict(boxstyle='round,pad=.45',facecolor=GRN if o else RED,edgecolor='none'))
    y=7.4
    for k,it in enumerate(items,1):
        fig.text(.045,Y(y),str(k),color='white',ha='center',va='center',fontsize=10,fontweight='bold',bbox=dict(boxstyle='circle,pad=.28',facecolor=it[3],edgecolor='none'))
        fig.text(.08,Y(y),it[6],va='center',fontsize=12,color='#222');y+=.36
    for t in note: fig.text(.045,Y(y),t,va='center',fontsize=11,color=MUT);y+=.28
    fig.savefig(f'assets/img/{name}.png');plt.close(fig)
view('plax-diyastol-sonu','Diyastol sonu','Mitral yeni kapandı, aort henüz açılmadı · EKG: R tepesi · sol ventrikül en büyük',0,0,0,[
 (54,15,20,RED,-5,0,'IVSd: septum kalınlığı'),(54,20,41.2,RED,-5,0,'LVIDd (LVEDD): sol ventrikül iç çapı'),(54,41.2,47.6,RED,-5,0,'PWd: arka duvar kalınlığı (perikard hariç)'),
 (68,7,14.8,PUR,5,0,'Proksimal RVOT: sağ ventrikül ön duvarı – septum/aort birleşimi'),(80.5,16.5,35.5,BLUE,-4.2,-5.5,'Valsalva sinüsleri: en geniş yer'),
 (88.5,18.7,33.3,TEAL,3.6,-3,'Sinotübüler bileşke (STJ)'),(97,18,34,PNK,3.8,3.5,'Çıkan aort: STJ’nin üstünde en geniş yer')],
 ['Dikkat: 1-3 aynı hatta, mitral uçlarının hemen altında, uzun eksene dik ölçülür.'])
view('plax-orta-sistol','Orta sistol','Kan aorta atılıyor · aort kapağı en açık anında',0,1,.55,[
 (68.8,19.9,33,GRN,-4,0,'LVOT çapı: anulusun 3-10 mm altı, iç kenar – iç kenar'),(72,19,33,ORG,3.6,3.6,'Aort anulusu: yaprakçıkların tutunma yerleri arası')],
 ['Dikkat: ikisi de görüntü yakınlaştırılarak (zoom) ölçülür.'])
view('plax-sistol-sonu','Sistol sonu','Aort yeni kapandı, mitral henüz açılmadı · EKG: T dalgasının sonu · sol ventrikül en küçük',0,0,1,[
 (54,23.2,36.6,RED,-5,0,'LVIDs (LVESD): sol ventrikül iç çapı'),(80.5,37.6,65.8,ORG,-5,0,'Sol atriyum ön-arka çapı: atriyum en büyük')],
 ['Dikkat: sol atriyum çapı, Valsalva sinüsü düzeyinde aort köküne dik ölçülür.'])
# zaman şeridi
fig=plt.figure(figsize=(9,6.6),dpi=130);ax=fig.add_axes([.17,.06,.81,.83]);ax.set_xlim(0,100);ax.set_ylim(0,60);ax.axis('off')
t=np.linspace(0,100,2000);R=[14,92];y=np.zeros_like(t)
for r in R:
    y+=9*np.exp(-((t-r)/.7)**2)-1.8*np.exp(-((t-r+1.5)/.6)**2)-2.4*np.exp(-((t-r-1.5)/.6)**2)+1.6*np.exp(-((t-r+9)/2)**2)+3*np.exp(-((t-r-31)/4)**2)
ax.plot(t,44+y,color=NAVY,lw=1.8);ax.text(-2,45,'EKG',ha='right',va='center',fontsize=12,color=NAVY,fontweight='bold')
def bar(y,segs,l):
    ax.text(-2,y,l,ha='right',va='center',fontsize=12,color=NAVY,fontweight='bold')
    for a,b,o in segs:
        ax.add_patch(plt.Rectangle((a,y-3),b-a,6,facecolor=GRN if o else RED,edgecolor='white',lw=1.5));ax.text((a+b)/2+(7 if b-a>30 else 0),y,('açık' if o else 'kapalı'),color='white',ha='center',va='center',fontsize=12,fontweight='bold',zorder=8)
bar(33,[(0,14,1),(14,60,0),(60,92,1),(92,100,0)],'Mitral');bar(24,[(0,20,0),(20,52,1),(52,100,0)],'Aort')
for a,b,c in((14,20,'#F3D9D5'),(52,60,'#D8E7F8')): ax.add_patch(plt.Rectangle((a,16),b-a,41,facecolor=c,zorder=0))
for x,c,l,p in((14.4,RED,'Diyastol sonu','IVSd, LVIDd, PWd\nRVOT, sinüs, STJ\nçıkan aort'),(36,ORG,'Orta sistol','LVOT\nanulus'),(59.4,BLUE,'Sistol sonu','LVIDs\nsol atriyum')):
    ax.plot([x,x],[15,57],color=c,lw=2,ls=(0,(4,2)));ax.text(x,13,l,color=c,ha='center',va='top',fontsize=12.5,fontweight='bold');ax.text(x,9.4,p,ha='center',va='top',fontsize=11,color='#222')
ax.text(80,13,'Gölgeli iki kısa anda\niki kapak da kapalıdır',ha='center',va='top',fontsize=11,color=MUT)
fig.text(.5,.95,'Hangi anda hangi kapak açık, ne ölçülür?',ha='center',va='center',fontsize=16,fontweight='bold',color=NAVY)
fig.savefig('assets/img/plax-zaman.png');plt.close(fig)
