# Müzik ve kısa sesler gerçekten açılıyor mu (WebKit denemesinde ses yok, Firefox gerekir): python test/ses.py
from ortam import *
try:
  with sync_playwright() as p:
    b=p.firefox.launch(firefox_user_prefs={'media.autoplay.default':0});a=ac(b,'/?db=yok');kapat(a);a.evaluate("()=>{__t.S.lv=26;for(const y in __t.KOY)__t.KOY[y].m.forEach((m,i)=>{for(const k in m)__t.S.kt[y+':'+i+':'+k]=m[k]})}")
    ses=lambda:a.evaluate("()=>__t.ses");a.mouse.click(200,500);olana(lambda:ses()['kisa']==ses()['ist'],'bütün kısa sesler açılır',10);a.evaluate("()=>{for(const k of['pop','ek','su','para','ok','lv','no','tren','cekic','kalp','toren','kar1','atis','say','basla','cup','kapi','kazma','kir','kristal','ors','coz','tabak','afiyet','zilr','merdiven','yarasa'])__t.snd(k)}")
    olana(lambda:ses()['cal'] and ses()['ad'] in('ciftlik','gece'),'çiftlik müziği çalar',10)
    a.evaluate("()=>{for(const b in __t.ks.KSB)__t.S.ks.b[b]=1}")
    for y in('koy','konak','maden','restoran'):
        a.evaluate("y=>{__t.closeS();__t.sahneye(y)}",y);olana(lambda:a.evaluate("()=>__t.sahne")==y and ses()['ad']==y and ses()['cal'],y+' müziği çalar',20);kapat(a);bekle(.6)
    for i in range(6):kapat(a);bekle(.3)
    a.evaluate("()=>__t.oyunAc('hasat')");olana(lambda:ses()['ad']=='senlik' and ses()['cal'],'şenlik müziği çalar',10);a.evaluate("()=>{__t.oyunKapa();__t.S.set.muz=0}");olana(lambda:ses()['ad']=='' and not ses()['cal'],'ayardan kapatılınca susar')
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
