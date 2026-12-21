# Üfürüm şekilleri şeması -> assets/img/ufurum-sekilleri.png
from playwright.sync_api import sync_playwright as P
import math
X1,X2,X3,W=250,520,930,980
rows=[
('AD, PD','kreşendo-dekreşendo','dia',275,500,26),
('ASD (akım üfürümü)','yumuşak, kısa; S2 sabit çift','dia',280,440,14),
('HOKM','S1’den sonra başlar','dia',300,505,24),
('MY, TY, VSD','pansistolik, düz','flat',X1+6,X2-4,17),
('Akut ağır MY','erken sistolik, söner','dec',X1+6,430,24),
('MVP','klik + geç sistolik','late',400,X2-4,20),
('AY, PY','erken diyastolik, tiz, söner','dec',X2+6,800,24),
('MD','OS + rulman + presistolik','md',575,X3-4,20),
('PDA','sürekli, S2’de tepe','pda',X1+20,X3-30,26)]
o=[];H=74;y=70
def bar(x,y,h,c='#5b3fa0',w=7): o.append(f'<rect x="{x-w/2}" y="{y-h}" width="{w}" height="{2*h}" rx="2" fill="{c}"/>')
for n,d,k,a,b,h in rows:
    N=int((b-a)/6);up=[];dn=[]
    for i in range(N+1):
        t=i/N
        e={'dia':math.sin(math.pi*t),'flat':1,'dec':1-t*.95,'late':.5+.5*t}.get(k)
        if k=='md': e=(.8-.6*t/.75) if t<.75 else .2+.8*(t-.75)/.25
        if k=='pda': p=(X2-a)/(b-a); e=.15+.85*(t/p if t<p else (1-t)/(1-p))
        x=a+(b-a)*t; s=1 if i%2 else .72
        up.append((x,y-h*e*s)); dn.append((x,y+h*e*s))
    o.append(f'<line x1="{X1-15}" x2="{X3+20}" y1="{y}" y2="{y}" stroke="#bbb" stroke-width="1.5"/>')
    o.append('<polygon fill="#e8833a" points="'+' '.join(f'{x:.1f},{v:.1f}' for x,v in up+dn[::-1])+'"/>')
    bar(X1,y,22);bar(X2,y,22);bar(X3,y,22)
    if k=='late': bar(393,y,16,'#c0262d',4)
    if k=='md': bar(568,y,16,'#c0262d',4)
    if n.startswith('ASD'): bar(X2+22,y,18)
    o.append(f'<text x="12" y="{y-3}" font-size="19" font-weight="700" fill="#1f3a7a">{n}</text><text x="12" y="{y+18}" font-size="14.5" fill="#444">{d}</text>')
    y+=H
T=y-20
head=''.join(f'<text x="{x}" y="28" font-size="18" font-weight="700" text-anchor="middle" fill="#5b3fa0">{t}</text>' for x,t in((X1,'S1'),(X2,'S2'),(X3,'S1')))+''.join(f'<text x="{x}" y="28" font-size="16" text-anchor="middle" fill="#666">{t}</text>' for x,t in((385,'sistol'),(725,'diyastol')))
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{T+26}" font-family="DejaVu Sans,Arial"><rect width="100%" height="100%" fill="#fff"/>{head}{"".join(o)}<text x="12" y="{T+14}" font-size="14.5" fill="#444">Mor: kalp sesleri · Turuncu: üfürüm · Kırmızı: klik (MVP) veya açılış sesi, OS (MD)</text></svg>'
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':W,'height':T+26},device_scale_factor=1.5)
    g.set_content(f'<body style="margin:0">{svg}');g.screenshot(path='assets/img/ufurum-sekilleri.png');b.close()
