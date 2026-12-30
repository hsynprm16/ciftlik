# Müzik ve kısa sesler gerçekten açılıyor mu (WebKit denemesinde ses yok, Firefox gerekir): python test/ses.py
from ortam import *
try:
  with sync_playwright() as p:
    b=p.firefox.launch(firefox_user_prefs={'media.autoplay.default':0});a=ac(b,'/?db=yok');kapat(a);a.evaluate("()=>{__t.S.lv=26;for(const y in __t.KOY)__t.KOY[y].m.forEach((m,i)=>{for(const k in m)__t.S.kt[y+':'+i+':'+k]=m[k]})}")
    ses=lambda:a.evaluate("()=>__t.ses");a.mouse.click(200,500);olana(lambda:ses()['kisa']==ses()['ist'],'bütün kısa sesler açılır',10);a.evaluate("()=>{for(const k of['pop','ek','su','para','ok','lv','no','tren','cekic','kalp','toren','kar1','atis','say','basla','cup','kapi','kazma','kir','kristal','ors','coz','tabak','afiyet','zilr','merdiven','yarasa'])__t.snd(k)}")
    olana(lambda:ses()['cal'] and ses()['ad'] in('ciftlik','gece'),'çiftlik müziği çalar',10)
    a.evaluate("()=>{for(const b in __t.ks.KSB)__t.S.ks.b[b]=1}")
    for y in('koy','konak'):
        a.evaluate("y=>{__t.closeS();y=='koy'?__t.AX.git(y):__t.sahneye(y)}",y);olana(lambda:a.evaluate("()=>__t.sahne")==('ciftlik' if y=='koy' else y) and ses()['ad']==y and ses()['cal'],y+' müziği çalar',20);kapat(a);bekle(.6)
    for i in range(6):kapat(a);bekle(.3)
    a.evaluate("()=>__t.oyunAc('hasat')");olana(lambda:ses()['ad']=='senlik' and ses()['cal'],'şenlik müziği çalar',10);a.evaluate("()=>{__t.oyunKapa();__t.S.set.muz=0}");olana(lambda:ses()['ad']=='' and not ses()['cal'],'ayardan kapatılınca susar')
    # iPhone'un sessiz düğmesi: tarayıcının ses oturumu taklit edilir
    x=b.new_context(viewport={'width':390,'height':844});x.route('**/fonts.g*/**',lambda r:r.abort());x.add_init_script("Object.defineProperty(navigator,'audioSession',{value:{type:'auto'}})")
    c=x.new_page();c.on('pageerror',lambda q:hatalar.append(str(q)));c.goto(U+'/?db=yok');c.wait_for_function('window.__t&&__t.S');kapat(c);tip=lambda:c.evaluate('()=>navigator.audioSession.type');bas=lambda k:(c.evaluate("()=>__t.openS('set')"),c.locator(f'[data-a=ayar][data-v={k}]').click())
    c.evaluate("()=>__t.snd('pop')");tamam(tip()=='playback','sessizdeyken de ses çıkar');bas('sessiz');tamam(tip()=='ambient' and c.evaluate('()=>__t.S.set.sessiz')==0,'ayardan kapatılır');CIK and c.screenshot(path=CIK/'ayar.png');bas('sessiz');bas('snd');tamam(tip()=='playback','yalnız müzik açıkken de sürer');bas('muz');tamam(tip()=='ambient','oyun sessizken başka uygulamanın müziğine karışmaz')
    a.evaluate("()=>__t.openS('set')");tamam(a.locator('[data-v=sessiz]').count()==0,'desteklemeyen telefonda ayar görünmez')
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
