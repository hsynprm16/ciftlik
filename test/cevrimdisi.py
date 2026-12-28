# İnternetsiz açılış, bağlantı gelince eşitleme ve yeni sürümün gelmesi: python test/cevrimdisi.py [klasör]. OYUN_TARAYICI=firefox ile Firefox'ta da koşar
from ortam import *
SW="window.CIFTLIK_SW=1"
def yeni(b,kayit=None):
    c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,locale='tr-TR',timezone_id='Europe/Istanbul')
    c.add_init_script(SW+";localStorage.setItem('ciftlik_yenilik','12');localStorage.setItem('ciftlik_canli','canli5');localStorage.setItem('ciftlik_armagan','altin4')")
    if kayit:c.add_init_script("if(!localStorage.getItem('ciftlik1'))localStorage.setItem('ciftlik1',%s)"%json.dumps(json.dumps(kayit)))
    s=c.new_page();sayfalar.append(s);s.on('pageerror',lambda e:hatalar.append(str(e)));return c,s
hazir=lambda s:s.wait_for_function('window.__t&&__t.S&&__t.S.v',timeout=15000)
try:
  with sync_playwright() as p:
    b=getattr(p,os.environ.get('OYUN_TARAYICI','webkit')).launch();c,s=yeni(b,kayitYap(p.webkit.launch(),12,4321));s.goto(U+'/#c='+KOD+'&ben=1');hazir(s);olana(lambda:s.locator('#orte').is_visible(),'kurulum');s.locator('#orte').click();olana(lambda:db()['kayit'],'ortak kayıt');kapat(s)
    olana(lambda:s.evaluate("async()=>!!navigator.serviceWorker.controller&&!!(await(await caches.open('ciftlik-sayfa-1')).match('./'))"),'ilk açılışta oyun telefona saklanır',15)
    olana(lambda:s.evaluate("async()=>(await(await caches.open('ciftlik-resim')).keys()).length")==2,'çiftliğin ve köyün resimleri saklanır',20)
    tamam(not s.evaluate("async()=>{for(const a of await caches.keys())for(const r of await(await caches.open(a)).keys())if(r.url.includes('c='))return r.url;return ''}"),'gizli bağlantı hiçbir depoya yazılmaz')
    s.evaluate("()=>{__t.S.coin=777;__t.S.lv=12;__t.dirty();__t.flush()}");olana(lambda:(db()['kayit'] or {}).get('j') and json.loads(db()['kayit']['j'])['coin']==777,'kayıt karşıya gider',10)
    # internet yok
    c.set_offline(True);s.close();s=c.new_page();sayfalar.append(s);s.on('pageerror',lambda e:hatalar.append(str(e)));t=time.time();s.goto(U+'/');hazir(s);tamam(time.time()-t<8,'internetsiz açılır: %.1f sn'%(time.time()-t));kapat(s)
    tamam(S(s,'coin')==777 and S(s,'lv')==12,'kaldığı yerden sürer');tamam(s.evaluate("()=>!!__t.bina('firin')?.c?.width"),'hazır resimler internetsiz de gelir');bekle(1);CIK and s.screenshot(path=CIK/'internetsiz.png')
    s.evaluate("()=>{__t.S.coin+=100;__t.S.store.bugday=5;__t.dirty();__t.flush()}");s.evaluate("()=>__t.ks&&__t.sahneye?.('koy')");s.reload();hazir(s);tamam(S(s,'coin')==877,'internetsiz kazanılan telefonda kalır');tamam(json.loads(db()['kayit']['j'])['coin']==777,'karşı taraf henüz bilmez')
    c.set_offline(False);olana(lambda:json.loads(db()['kayit']['j'])['coin']==877,'internet gelince kendiliğinden eşitlenir',40)
    # yeni sürüm: sunucudaki sayfa değişince ilk yenilemede gelir
    s.evaluate("async()=>{const d=await caches.open('ciftlik-sayfa-1');await d.put('./',new Response('<html><body>ESKİ</body></html>',{headers:{'Content-Type':'text/html; charset=utf-8'}}))}");s.reload();hazir(s);gecen.append('yeni sürüm');print('✔ internet varken hep yayındaki sürüm açılır')
    olana(lambda:s.evaluate("async()=>(await(await(await caches.open('ciftlik-sayfa-1')).match('./')).text()).length")>9e5,'saklanan sürüm de yenilenir',10)
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
