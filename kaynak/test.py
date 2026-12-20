from playwright.sync_api import sync_playwright as P
import json
with P() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':393,'height':820},device_scale_factor=2,has_touch=True);g=c.new_page();er=[]
    g.on('pageerror',lambda e:er.append(str(e)));g.goto('file://'+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/assets/index.html');g.wait_for_timeout(300);g.screenshot(path='out/1.png')
    g.click('#menu');g.wait_for_timeout(400);g.screenshot(path='out/2.png')
    g.click('.tp:has-text("Hipertrofik")');g.click('.sub.open button:has-text("Obstrüktif HKMP")');g.wait_for_timeout(500)
    def box(t): return g.locator('[data-b]',has_text=t).first.bounding_box()
    def drag(x1,y1,x2,y2):
        g.mouse.move(x1,y1);g.mouse.down()
        for i in range(1,11): g.mouse.move(x1+(x2-x1)*i/10,y1+(y2-y1)*i/10)
        g.mouse.up()
    g.click('#t_hl');r=box('Susuz kalmaktan');drag(r['x']+5,r['y']+12,r['x']+200,r['y']+12)
    g.click('[aria-label=Yeşil]');r=box('Arteriyel ve');drag(r['x']+5,r['y']+12,r['x']+150,r['y']+42)
    g.click('#t_ul');r=box('Yeni veya kontrolsüz');drag(r['x']+5,r['y']+12,r['x']+220,r['y']+12)
    g.click('#t_pen');r=box('İlaç basamakları');drag(r['x'],r['y']+30,r['x']+180,r['y']+26)
    g.click('#t_note');g.locator('[data-b]',has_text='Arteriyel ve').first.click();g.fill('#nt','Hoca bunu sordu: amlodipin de yasak');g.click('#nOk');g.wait_for_timeout(200);g.screenshot(path='out/3.png')
    st=json.loads(g.evaluate("localStorage.ann_hkmp"));print({k:len(v) for k,v in st.items()},[h['q'][h['s']:h['e']] for h in st['hl']])
    g.click('#t_er');r=box('Susuz kalmaktan');g.mouse.move(r['x']+30,r['y']+12);g.mouse.down();g.mouse.up()
    print('erase',len(json.loads(g.evaluate("localStorage.ann_hkmp"))['hl']));g.click('#t_undo');print('undo',len(json.loads(g.evaluate("localStorage.ann_hkmp"))['hl']))
    g.click('#bSet');g.click('#dk');g.click('#fp');g.click('#sX');g.wait_for_timeout(200);g.click('#t_read');g.screenshot(path='out/4.png')
    g.click('#bAll');g.screenshot(path='out/5.png');g.click('#aX');g.click('#menu');g.fill('#q','fenilefrin');g.wait_for_timeout(400);g.screenshot(path='out/6.png');g.click('.hit >> nth=0');g.wait_for_timeout(100)
    # content update: stale block id is remapped
    g.evaluate("()=>{let a=JSON.parse(localStorage.ann_hkmp);a.hl.forEach(h=>{h.b='old'+h.s;h.q=h.q.replace('(IIa, C)','(IIb, C)')});a.notes.forEach(n=>n.b='oldn');localStorage.ann_hkmp=JSON.stringify(a)}");g.reload();g.wait_for_timeout(300)
    print('remap marks',g.locator('mark').count(),'notes',g.locator('.note').count(),g.evaluate("document.documentElement.scrollWidth"))
    g.set_viewport_size({'width':1180,'height':800});g.evaluate("document.body.classList.remove('dark')");g.click('#t_pen');g.evaluate("go('s10')");g.wait_for_timeout(100);g.screenshot(path='out/7.png')
    # touch: two finger scroll, one finger draw
    cd=c.new_cdp_session(g);y0=g.evaluate('sc.scrollTop')
    def t(k,pts): cd.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':[{'x':x,'y':y,'id':i} for i,(x,y) in enumerate(pts)]})
    n0=g.evaluate("ann(T.id).ink.length");t('touchStart',[(500,500)]);t('touchStart',[(500,500),(600,500)])
    for i in range(1,9): t('touchMove',[(500,500-i*15),(600,500-i*15)])
    t('touchEnd',[]);g.wait_for_timeout(50);print('2f scroll',g.evaluate('sc.scrollTop')-y0,'ink added',g.evaluate("ann(T.id).ink.length")-n0)
    g.wait_for_timeout(1500);t('touchStart',[(500,400)])
    for i in range(1,9): t('touchMove',[(500+i*10,400+i*3)])
    t('touchEnd',[]);g.wait_for_timeout(50);print('1f ink added',g.evaluate("ann(T.id).ink.length")-n0);print('errors',er)
