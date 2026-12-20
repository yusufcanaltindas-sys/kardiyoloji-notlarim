# Kapak sınav notunu hastalıklara ayırır, mitral konularını bu geceki notla birleştirir -> content/konu/*.html
import re
from bs4 import BeautifulSoup as B
F=lambda h:B(h,'html.parser')
FIX=[('konduït','kondüit'),('rubéola','rubella'),('komüssür','komissür'),('Akılda tutulacak ortak "girme" koşulu:','Girişime ortak engel:'),('apendiksın','apendiksin'),('erken girişimin mantığı','erken girişimin mantığı')]
raw=open('content/kapak.html',encoding='utf8').read()
for a,b in FIX: raw=raw.replace(a,b)
S={}
for part in re.split(r'(?=<h2)',raw)[1:]:
    s=F(part);t=s.h2.get_text();s.h2.decompose();S[t]=str(s)
def subs(html):
    p=re.split(r'(?=<h3)',html);out=[(None,p[0])]
    for x in p[1:]:
        s=F(x);t=s.h3.get_text();s.h3.decompose();out.append((t,str(s)))
    return out
def h3ify(html):      # "Asemptomatik ciddi AD:" gibi ara satırlar alt başlık olsun
    s=F(html)
    for p in s.find_all('p',recursive=False):
        t=p.get_text().strip();n=p.find_next_sibling()
        if n is not None and n.name=='ul' and t.endswith(':') and len(t)<95:
            h=s.new_tag('h3');h.string=t[:-1];p.replace_with(h)
    return str(s)
def topic(name,secs):
    h='<h1>x</h1>'
    for t,b in secs: h+=('<h2>%s</h2>'%t if t else '')+h3ify(b)
    open('content/konu/%s.html'%name,'w',encoding='utf8').write(h)
def cap(t): return {'i':'İ','ı':'I'}.get(t[0],t[0].upper())+t[1:]
g=subs(S['Genel ilkeler']); topic('genel',g+[('Bu notlar nasıl okunur',S['Bu not nasıl okunur']),('Kısaltmalar',S['Kısaltmalar sözlüğü'])])
for k,n in(('Aort darlığı (AD)','aort-darligi'),('Aort yetersizliği (AY)','aort-yetersizligi')): topic(n,subs(S[k]))
t=subs(S['Triküspit yetersizliği (TY) ve triküspit darlığı (TD)'])
topic('trikuspit-yetersizligi',[(x and {'etiyolojisi':'Etiyoloji','patofizyolojisi':'Patofizyoloji','semptom ve muayenesi':'Semptom ve muayene','ekokardiyografisi':'Ekokardiyografi','medikal tedavisi':'Medikal tedavi'}.get(x[3:],cap(x[3:])) if x and x.startswith('TY ') else x,b) for x,b in t if x!='Triküspit darlığı (TD)'])
td=F(dict((x,b) for x,b in t if x)['Triküspit darlığı (TD)']);secs=[]
for li in td.ul.find_all('li',recursive=False):
    st=li.find('strong');n=st.get_text().strip(' :');st.decompose();p=li.find('p',recursive=False)
    tx=p.decode_contents().strip().lstrip(':').strip();nest=''.join(str(u) for u in li.find_all('ul',recursive=False))
    secs.append((n,('<p>%s</p>'%cap(tx) if tx else '')+nest))
topic('trikuspit-darligi',secs)
p=subs(S['Pulmoner darlık (PD) ve pulmoner yetersizlik (PY)'])
def pre(pr,extra=()): 
    return [(None,p[0][1])]+[(cap(x[len(pr):]),b) for x,b in p if x and x.startswith(pr)]+[(x,b) for x,b in p if x in extra]
topic('pulmoner-darlik',pre('Pulmoner darlık: '));topic('pulmoner-yetersizlik',pre('Pulmoner yetersizlik: ',('Pulmoner hipertansiyona bağlı PY',)))
c=subs(S['Çoklu kapak hastalığı, protez kapaklar ve antitrombotik tedavi']);M='Çoklu ve karışık kapak hastalığı'
topic('coklu-kapak',[('Ölçüm tuzakları ve 2025 önerileri',dict(c)[M])]);topic('protez-kapak',[x for x in c if x[0]!=M])
topic('ozel-durumlar',subs(S['Özel durumlar']));topic('kapak-tekrar',subs(S['Sınav öncesi hızlı tekrar']))

# --- mitral birleştirme ---
parts=re.split(r'(?=<h1)',open('content/mitral.html',encoding='utf8').read())[1:]
class D:
    def __init__(s,h): s.s=F(h)
    def h(s,t,lv=None): 
        r=[x for x in s.s.find_all(['h2','h3']) if x.get_text()==t];assert r,t;return r[0]
    def blk(s,head,st):
        for e in s.h(head).find_all_next('p'):
            if e.get_text().startswith(st): return e
        raise Exception((head,st))
    def li(s,head,st,*new):     # satırın altına yeni satırlar
        e=s.blk(head,st).find_parent('li')
        for n in reversed(new): e.insert_after(F('<li><p>%s</p></li>'%n))
    def sub(s,head,st,*new): 
        s.blk(head,st).find_parent('li').append(F('<ul>'+''.join('<li><p>%s</p></li>'%n for n in new)+'</ul>'))
    def end(s,head,html):       # bölümün sonuna
        e=s.h(head);last=e
        for x in e.find_next_siblings():
            if x.name=='h1' or x.name=='h2' or (e.name=='h3' and x.name=='h3'): break
            last=x
        last.insert_after(F(html))
    def rep(s,head,st,html): 
        e=s.blk(head,st);e.clear();e.append(F(html))
U=lambda *a:'<ul>'+''.join('<li><p>%s</p></li>'%x for x in a)+'</ul>'

m=D(parts[0])
m.end('Tanım ve fizyopatoloji','<h3>Ayrıntılar</h3>'+U('Alan yaklaşık 2,5 cm²’nin altına inince eforla, 1,5 cm²’nin altına inince istirahatte bile anlamlı gradiyent oluşur.','Gradiyent, kapaktan geçen <strong>akımın karesiyle</strong> artar ve diyastol süresi kısaldıkça yükselir.','PH önce pasif (postkapiller) başlar; zamanla pulmoner arteriyollerde reaktif daralma eklenir (kombine pre- ve postkapiller PH).','LV normal veya küçüktür. LV büyükse eşlik eden mitral veya aort yetersizliği ara.','LA genişler → AF → apendikste staz ve trombüs → emboli. Emboli bazen ilk bulgudur ve darlığın derecesiyle tam ilişkili değildir.'))
m.li('Etiyoloji','Hasta genellikle genç','Kadınlarda 2–3 kat daha sıktır; akut romatizmal ateşten on yıllar sonra ortaya çıkar.','Patoloji: komissürlerin kaynaşması (temel mekanizma), yaprakçıkta kalınlaşma ve fibroz, kordalarda kısalma ve kaynaşma, geç evrede kalsifikasyon.')
m.li('Etiyoloji','Hasta yaşlıdır','Kronik böbrek hastalığı, hipertansiyon ve diyabetle ilişkilidir.')
m.li('Semptomlar','Yorgunluk','Hemoptizinin nedeni genişlemiş bronşiyal venlerin yırtılması veya akciğer ödemidir.')
m.li('Semptomlar','Ses kısıklığı','Disfaji: büyük LA’nın özofagusa basısı','Gebelikte ilk kez semptom vermesi çok tipiktir.')
m.li('EKG ve akciğer grafisi','Çift kontur','Sol ana bronşun yükselmesi')
m.li('Basınç yarılanma zamanı (PHT, pressure half-time)','PHT 150') 
m.end('Ortalama gradiyent','<p>Kabaca (kalp hızı 60–80/dk iken): hafif &lt;5, orta 5–10, ciddi &gt;10 mmHg.</p>')
m.end('Wilkins skoru','<p><strong>Cormier skoru:</strong> Floroskopide kalsifikasyonu da içeren 3 gruplu anatomik sınıflama. Grup 3 (herhangi bir kalsifikasyon) PMK için olumsuzdur.</p>')
m.li('Transözofageal eko (TEE) ve efor testi','Efor testi','Eforla ortalama gradiyentin <strong>&gt;15 mmHg</strong>, sistolik pulmoner basıncın <strong>&gt;60 mmHg</strong> olması hemodinamik önemi gösterir (yaygın kullanılan eşikler).')
m.s.find_all('h2')
m.h('Takip').insert_before(F('<h2>PMK ve cerrahi</h2>'+U('<strong>Nasıl yapılır:</strong> Transseptal yolla girilir, Inoue balonuyla kaynaşmış komissürler ayrılır.','<strong>Başarı ölçütü:</strong> Kapak alanı ≥1,5 cm² ve MY en fazla 2/4','<strong>Komplikasyonlar:</strong> Ciddi MY (en önemlisi), tamponad, emboli, kalıcı atriyal septal defekt','<strong>Uzun dönem:</strong> Uygun anatomide sonuçlar cerrahi komissürotomiye benzer.','<strong>Restenoz:</strong> Seçilmiş hastada PMK tekrarlanabilir; çoğunlukla kapak replasmanı gerekir.','<strong>Cerrahi:</strong> Açık komissürotomi veya çoğunlukla mitral kapak replasmanı. AF varsa cerrahi ablasyon ve sol atriyal apendiks kapatılması eklenir.','<strong>MAC’ta cerrahi:</strong> Risk yüksektir; anulus dikiş tutmaz, atriyoventriküler oluk rüptürü olabilir. Semptomun kapağa bağlı olduğu kesinse karar verilir.')))
m.end('Ritim kontrolü','<p>Yeni AF ve orta derecede büyümüş LA’da, başarılı girişimden kısa süre sonra amiodaronla kardiyoversiyon denenebilir.</p>')

y=D(parts[1])
y.end('Tanım ve fizyopatoloji','<h3>Kronik seyir</h3>'+U('LV’de eksantrik hipertrofi gelişir. LA genişleyip uyum sağladıkça basınç uzun süre makul kalır.','Cerrahiden sonra düşük basınçlı kaçış yolu kapanır, bu yüzden EF tipik olarak düşer.','LA genişlemesi → AF; yüksek LA basıncı → pulmoner hipertansiyon → sağ ventrikül yükü ve triküspit yetersizliği. Bunların hepsi asemptomatik hastada cerrahi kriteridir.'))
y.sub('Etiyoloji','Dejeneratif:','<strong>Barlow hastalığı:</strong> Genç-orta yaş; miksomatöz, kalın, fazla dokulu; iki yaprakçıkta çok segmentli prolapsus','<strong>Fibroelastik yetmezlik:</strong> Yaşlı; ince yaprakçık; genellikle tek segmentte (sıklıkla P2) korda rüptürü ve flail. Onarımı daha kolaydır.')
y.li('Etiyoloji','Romatizmal, endokardit','İlaçlar (ergot türevleri), atriyoventriküler septal defekt')
y.li('Etiyoloji','Atriyal:','Atriyal formun risk faktörleri: ≥65 yaş, kadın cinsiyet, diyastolik disfonksiyon. Yalancı prolapsus görünümü primer MY sandırabilir. Prognozu ventriküler formdan iyidir.')
y.li('Oskültasyon','S3:') if False else None
ms='Mitral prolapsus'
y.end(ms,'<h3>Aritmik mitral prolapsus</h3><p>Ani ölüm riskini artıran bulgular:</p>'+U('İki yaprakçıkta prolapsus','Mitral anüler ayrılma (disjunction)','Kardiyak MR’da (manyetik rezonans) inferolateral fibrozis','İnferior derivasyonlarda T negatifliği ve sık ventriküler ekstrasistol'))
y.li('Akut mitral yetersizliği ve papiller kas rüptürü','Üfürüm kısa','Pulmoner kapiller kama basıncı eğrisinde dev v dalgası görülür. LA ve LV boyutu normaldir, EF hiperdinamiktir.')
y.li('EKG ve akciğer grafisi','Grafi:','Akut MY’de kalp normal boyutta, ama akciğer ödemi vardır.','Sekonder MY’de EKG’de eski enfarktüs veya dal bloğu olabilir.')
y.li('Destekleyen bulgular','E dalgası','Mitral VTI / aort VTI (akım hızı-zaman integrali) oranı &gt;1,4','PISA yarıçapı ≥10 mm (Nyquist 30–40 cm/s iken)','LA’nın yarısından fazlasını dolduran merkezi jet veya LA duvarına yapışıp dönen eksantrik jet')
y.h('Formül ve tuzaklar').insert_before(F('<h3>Hafif MY</h3>'+U('Vena kontrakta &lt;3 mm','EROA &lt;20 mm², kaçak hacmi &lt;30 mL, kaçak oranı &lt;%30')+'<h3>Atriyal mi, ventriküler mi?</h3>'+U('<strong>Atriyal:</strong> LV ve EF normal, LA orantısız büyük, anulus geniş ve düz, jet genellikle merkezi','<strong>Ventriküler:</strong> LV geniş, EF düşük, yaprakçıklar apekse çekilmiş (tenting)')+'<h3>Diğer yöntemler</h3>'+U('<strong>3D TEE (transözofageal eko):</strong> Etkilenen segmenti ve onarılabilirliği gösterir.','<strong>Kardiyak MR:</strong> Kaçak hacmini ve oranını doğrudan ölçer; fibrozis kötü prognoz göstergesidir.','<strong>Efor eko:</strong> Asemptomatik hastada kapasiteyi, eforla MY artışını ve pulmoner basıncı gösterir. Sekonder MY’de dinamik ciddi kaçağı yakalar.')))
y.li('Class I','Sonuç kalıcı','Başka bir kapak için ameliyat edilen hastada ciddi MY: mitral cerrahi (I, C)')
y.end('Onarım neden üstün?','<h3>Cerrahi teknik</h3>'+U('Anuloplasti halkası, yaprakçık rezeksiyonu, yapay korda (neokorda)','Replasman gerekirse subvalvüler aparat korunur; LV geometrisi bozulmaz.','Deneyimli merkezde dejeneratif MY’de onarım oranı %90’ın üzerindedir.'))
y.end('Ventriküler sekonder MY','')
e=y.h('Ventriküler sekonder MY')
y.li('Ventriküler sekonder MY','TEER’e uygun olmayan','Ciddi MY ve kompleks olmayan koroner hastalık: önce perkütan koroner girişim, MY yeniden değerlendirilince TEER düşünülebilir (IIb, C)','TEER ölçütlerini karşılamayan seçilmiş hasta: LVAD (sol ventrikül destek cihazı) veya nakil değerlendirildikten sonra semptom için TEER düşünülebilir (IIb, B)')
y.rep('Ventriküler sekonder MY','Son bir yılda','Son bir yılda kalp yetmezliğinden yatış veya yüksek natriüretik peptit (BNP ≥300 pg/mL veya NT-proBNP ≥1000 pg/mL)')
y.li('Ventriküler sekonder MY','Ciddi sağ ventrikül','Revaskülarizasyon gerektiren koroner hastalık, ciddi aort veya triküspit hastalığı olmaması','Hipertrofik, restriktif veya infiltratif kardiyomiyopati olmaması')
y.h('Atriyal sekonder MY').insert_before(F('<h3>Orantılı ve orantısız MY</h3><p>MY’nin şiddeti LV hacmiyle açıklanıyorsa (orantılı) hedef ventrikül tedavisidir. LV boyutuna göre beklenenden fazlaysa (orantısız) kapak girişimi daha yararlıdır. MITRA-FR (nötr) ile COAPT (yararlı) çalışmalarının farkını açıklamak için önerilmiştir.</p><h3>Cerrahi neden geri planda?</h3><p>Sorun ventriküldedir; kapağı düzeltmek hastalığı tek başına çözmez. CTSN çalışmasında iskemik MY’de onarım sonrası nüks, korda koruyucu replasmana göre çok daha sıktı.</p>'))
y.li('Kronik MY’de ilaç','LV bozuk','<strong>Atriyal sekonder MY:</strong> AF ve korunmuş EF’li kalp yetmezliği tedavi edilir. Ritim kontrolü MY’yi ve LA boyutunu azaltabilir; SGLT2 inhibitörü önerilir.')
y.li('Mitral yetersizliğinde takip','Ciddi, asemptomatik','Seçilmiş hastada BNP, EKG veya Holter, efor eko ve kardiyak MR eklenir.')
for n,d in(('mitral-darlik',m),('mitral-yetersizligi',y)): open('content/konu/%s.html'%n,'w',encoding='utf8').write(str(d.s))
