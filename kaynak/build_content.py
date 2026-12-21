import re,json,hashlib
from bs4 import BeautifulSoup
TOP=[
('kalp-sesleri', 'Kalp sesleri ve üfürüm manevraları', 'Fizik muayene', 'content/konu/kalp-sesleri.html', 0),
('ufurumler', 'Üfürümler: tipleri, nedenleri ve ayırıcı tanı', 'Fizik muayene', 'content/konu/ufurumler.html', 0),
('nabiz', 'Nabız muayenesi ve özel nabızlar', 'Fizik muayene', 'content/konu/nabiz.html', 0),
('juguler-ven', 'Juguler ven muayenesi ve dalgaları', 'Fizik muayene', 'content/konu/juguler-ven.html', 0),
('ekg-normal', 'Normal ileti ve QRS', 'EKG', 'content/konu/ekg-normal.html', 0),
('ekg-dal-bloklari', 'Dal ve fasiküler bloklar', 'EKG', 'content/konu/ekg-dal-bloklari.html', 0),
('ekg-av-blok', 'AV bloklar ve AV disosiyasyon', 'EKG', 'content/konu/ekg-av-blok.html', 0),
('ekg-dar-qrs', "Dar QRS'li taşikardiler", 'EKG', 'content/konu/ekg-dar-qrs.html', 0),
('ekg-wpw', 'WPW ve preeksitasyon', 'EKG', 'content/konu/ekg-wpw.html', 0),
('ekg-genis-qrs', "Geniş QRS'li taşikardi: VT mi, SVT mi?", 'EKG', 'content/konu/ekg-genis-qrs.html', 0),
('ekg-af-flutter', 'AF, flutter ve Ashman fenomeni', 'EKG', 'content/konu/ekg-af-flutter.html', 0),
('ekg-hipertrofi-st', 'Hipertrofi, ST ayırıcı tanısı, elektrolitler ve QT', 'EKG', 'content/konu/ekg-hipertrofi-st.html', 0),
('ekg-antiaritmik', 'Antiaritmik ilaçlar', 'EKG', 'content/konu/ekg-antiaritmik.html', 0),
('atriyal-fibrilasyon', 'Atriyal fibrilasyon (2024 ESC)', 'Aritmi, senkop ve cihazlar', 'content/konu/atriyal-fibrilasyon.html', 0),
('senkop', 'Senkop', 'Aritmi, senkop ve cihazlar', 'content/konu/senkop.html', 0),
('kalp-pilleri', 'Kalp pilleri, CRT ve ICD', 'Aritmi, senkop ve cihazlar', 'content/konu/kalp-pilleri.html', 0),
('aks', 'Akut koroner sendrom (AKS)', 'Koroner arter hastalığı', 'content/aks.html', 0),
('aks-mi', 'AKS: 2026 MI tanımı ve MI komplikasyonları', 'Koroner arter hastalığı', 'content/konu/aks-mi.html', 0),
('mi-mekanik', 'MI\'nın mekanik komplikasyonları (ayrıntılı)', 'Koroner arter hastalığı', 'content/konu/mi-mekanik.html', 0),
('kalp-yetmezligi', 'Kalp yetmezliği (2026 ESC)', 'Kalp yetmezliği ve yoğun bakım', 'content/konu/kalp-yetmezligi.html', 0),
('yogun-bakim', 'Kardiyoloji yoğun bakım: şok, destek cihazları, acil durumlar', 'Kalp yetmezliği ve yoğun bakım', 'content/konu/yogun-bakim.html', 0),
('hkmp', 'Hipertrofik kardiyomiyopati (HKMP)', 'Kardiyomiyopatiler', 'content/hkmp.html', 0),
('kardiyomiyopatiler', 'Kardiyomiyopatiler ve kardiyak amiloidoz', 'Kardiyomiyopatiler', 'content/konu/kardiyomiyopatiler.html', 0),
('miyo-perikardit', 'Miyokardit ve perikardit (2025 ESC)', 'Miyokard ve perikard hastalıkları', 'content/konu/miyo-perikardit.html', 0),
('konstriktif-perikardit', 'Konstriktif perikardit', 'Miyokard ve perikard hastalıkları', 'content/konu/konstriktif-perikardit.html', 0),
('genel', 'Kapak hastalıklarında genel ilkeler', 'Kapak hastalıkları', 'content/konu/genel.html', 0),
('aort-darligi', 'Aort darlığı', 'Kapak hastalıkları', 'content/konu/aort-darligi.html', 0),
('aort-yetersizligi', 'Aort yetersizliği', 'Kapak hastalıkları', 'content/konu/aort-yetersizligi.html', 0),
('mitral-darlik', 'Mitral darlık', 'Kapak hastalıkları', 'content/konu/mitral-darlik.html', 0),
('mitral-yetersizligi', 'Mitral yetersizliği', 'Kapak hastalıkları', 'content/konu/mitral-yetersizligi.html', 0),
('trikuspit-yetersizligi', 'Triküspit yetersizliği', 'Kapak hastalıkları', 'content/konu/trikuspit-yetersizligi.html', 0),
('trikuspit-darligi', 'Triküspit darlığı', 'Kapak hastalıkları', 'content/konu/trikuspit-darligi.html', 0),
('pulmoner-darlik', 'Pulmoner darlık', 'Kapak hastalıkları', 'content/konu/pulmoner-darlik.html', 0),
('pulmoner-yetersizlik', 'Pulmoner yetersizlik', 'Kapak hastalıkları', 'content/konu/pulmoner-yetersizlik.html', 0),
('coklu-kapak', 'Çoklu ve karışık kapak hastalığı', 'Kapak hastalıkları', 'content/konu/coklu-kapak.html', 0),
('protez-kapak', 'Protez kapaklar ve antitrombotik tedavi', 'Kapak hastalıkları', 'content/konu/protez-kapak.html', 0),
('ozel-durumlar', 'Kapak hastalığında özel durumlar', 'Kapak hastalıkları', 'content/konu/ozel-durumlar.html', 0),
('endokardit', 'Enfektif endokardit (2023 ESC)', 'Kapak hastalıkları', 'content/konu/endokardit.html', 0),
('girisim-kriterleri', 'Kapak hastalıkları: girişim kriterleri tablosu', 'Kapak hastalıkları', 'content/konu/girisim-kriterleri.html', 0),
('kapak-tekrar', 'Kapak hastalıkları: hızlı tekrar', 'Kapak hastalıkları', 'content/konu/kapak-tekrar.html', 0),
('pulmoner-hipertansiyon', 'Pulmoner hipertansiyon (PH)', 'Pulmoner hastalıklar', 'content/konu/pulmoner-hipertansiyon.html', 0),
('pulmoner-emboli', 'Akut pulmoner emboli', 'Pulmoner hastalıklar', 'content/konu/pulmoner-emboli.html', 0),
('eko-temel', 'Ekokardiyografi: temel ölçümler ve yorum', 'Görüntüleme', 'content/konu/eko-temel.html', 0),
('eko-plax-olcum', 'Eko: PLAX ölçümleri, evre evre', 'Görüntüleme', 'content/konu/eko-plax-olcum.html', 0),
('eriskin-dogumsal', 'Erişkin doğumsal kalp hastalıkları', 'Diğer konular', 'content/konu/eriskin-dogumsal.html', 0),
('kisa-konular', 'Hipertansiyon, lipid, kalp dışı cerrahi, gebelik', 'Diğer konular', 'content/konu/kisa-konular.html', 0)]
REN={'Mitral yetersizliğinde fizik muayene':'Fizik muayene','Mitral yetersizliğinde ekokardiyografi':'Ekokardiyografi','Mitral yetersizliğinde takip':'Takip','Mitral yetersizliğinde en çok karışan noktalar':'Sınavda en çok karışan noktalar'}
out=[]
for tid,title,grp,f,n in TOP:
    raw=open(f,encoding='utf8').read().replace('aynı sıftan','aynı sınıftan')
    part=re.split(r'(?=<h1)',raw)[1:][n]
    s=BeautifulSoup(part,'html.parser'); s.h1.decompose()
    secs=[];cur={'h':None,'els':[]}
    for e in list(s.children):
        if not getattr(e,'name',None): continue
        if e.name=='p' and '@Yusuf' in e.get_text(): continue
        if e.name=='h2': 
            secs.append(cur); cur={'h':e.get_text(),'els':[e]}
            t=REN.get(e.get_text()); 
            if t: e.string=t; cur['h']=t
        else: cur['els'].append(e)
    secs.append(cur); seen={}
    res=[]
    for i,c in enumerate(secs):
        if not c['els']: continue
        html=''
        for e in c['els']:
            for li in e.find_all('li'):
                assert li.find('p',recursive=False),li
            for b in ([e] if e.name in('p','h2','h3') else e.find_all(['p'])):
                txt=b.get_text()
                if not txt.strip(): continue
                k=hashlib.md5((tid+'|'+str(c['h'])+'|'+txt).encode()).hexdigest()[:10]
                seen[k]=seen.get(k,0)+1
                if seen[k]>1:k+='-%d'%seen[k]
                st=b.find('strong'); cls=[]
                if b.name=='p' and e is b and st and st.get_text().strip()==txt.strip(): cls.append('lead')
                if txt.startswith(('Akılda tutma','Kural:','Kısaca:')): cls.append('tip')
                b.attrs={'data-b':k}; 
                if cls:b['class']=' '.join(cls)
            for x in [e]+e.find_all(True):
                if x.has_attr('id'): del x['id']
                if x.name=='ol': x.attrs={}
            h=str(e)
            h=re.sub(r'\((I|IIa|IIb|III), ?([ABC])\)',r'<span class="c c\1">(\1, \2)</span>',h)
            h=re.sub(r'(?<![\w-])(III|IIa|IIb|I)-([ABC])(?![\w-])(?![^<]*>)',r'<span class="c c\1">\1-\2</span>',h)
            h=re.sub(r'<img(?![^>]*src="img/)[^>]*>','<img src="img/aks-trombus.png" alt="Beyaz ve kırmızı trombüs karşılaştırması">',h)
            html+=h
        res.append({'id':'s%d'%i,'t':c['h'] or 'Giriş','exam':'karışan' in (c['h'] or '') or 'hızlı tekrar' in (c['h'] or ''),'html':html})
    out.append({'id':tid,'t':title,'g':grp,'s':res})
    print(title,len(res),sum(len(x['html']) for x in res))
import time
open('assets/content.js','w',encoding='utf8').write('var CVER='+str(int(time.time()))+';var TOPICS='+json.dumps(out,ensure_ascii=False)+';')
