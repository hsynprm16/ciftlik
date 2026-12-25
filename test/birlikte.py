# Hediye ve yan yana anlar: python test/birlikte.py [klasör]
from ortam import *
foto=lambda s,ad:CIK and (bekle(.45),s.screenshot(path=CIK/(ad+'.png')))
up=lambda s:s.locator('#up').inner_text()
sh_=lambda s:s.locator('#sheet').text_content()
paket="()=>{const[x,y]=__t.paketler().find(p=>p[2]);__t.tap(x,y-10)}"
es="()=>{const k=__t.kz2;__t.tap(k.x,k.y-50)}"
try:
  with sync_playwright() as p:
    b=p.webkit.launch();ileri=kayitYap(b,12,4321);ileri['st']={'balik':1};geri=kayitYap(b,2,77)
    # bağlantısız oyunda hiçbiri yok
    t=ac(b,'/',geri);kapat(t);bekle(1.3);t.evaluate("()=>__t.openS('ach')");tamam('Bu hafta' not in sh_(t),'bağlantısız oyunda haftalık hedef yok');t.evaluate("()=>__t.openS('mail')");tamam('Hatıralar' not in sh_(t),'bağlantısız oyunda hatıralar yok');t.evaluate("()=>__t.openS('gez')");tamam('Ahsen' not in sh_(t) and 'Hüseyin' not in sh_(t),'bağlantısız oyunda eş düğmesi yok');tamam(S(t,'hf') is None and not t.evaluate("()=>__t.hediyeGonder('gul','')"),'bağlantısız oyunda hedef ve hediye oluşmaz');t.context.close()
    a=ac(b,f'/#c={KOD}&ben=1',ileri);olana(lambda:a.locator('#orte').is_visible(),'kurulum');a.locator('#orte').click();olana(lambda:db()['kayit'],'ortak kayıt')
    c=ac(b,f'/#c={KOD}&ben=2',geri);olana(lambda:S(c,'coin')==4321,'katılır');kapat(a);kapat(c);olana(lambda:a.evaluate('()=>__t.yanimda()') and c.evaluate('()=>__t.yanimda()'),'ikisi de oyunda')
    # hediye
    c.evaluate(es);olana(lambda:c.evaluate('()=>__t.sheet')=='es','eşin karakterine dokununca pencere açılır');foto(c,'es')
    c.locator('[data-a=hdk][data-v=cikolata]').click();c.fill('#hdn','Canım <b>eşim</b> & "sen"');a.evaluate("()=>{__t.S.coin+=9;__t.dirty()}");bekle(2);tamam(c.input_value('#hdn')=='Canım <b>eşim</b> & "sen"','not yazarken gelen değişiklik yazıyı silmez')
    c.locator('[data-a=hdk][data-v=ayi]').click();tamam(c.input_value('#hdn').startswith('Canım') and c.locator('.hdc .on').get_attribute('data-v')=='ayi','hediye seçmek yazıyı silmez')
    c.locator('[data-a=hdg]').click();olana(lambda:len(a.evaluate('()=>__t.banaGelen()'))==1,'hediye karşıya ulaşır');olana(lambda:S(c,'coin')==4330,'gönderince eşitleme sürer');tamam(c.evaluate("()=>document.activeElement===document.body"),'klavye kapanır')
    olana(lambda:'hediye bıraktı' in a.locator('#toast').inner_text(),'hediye haberi gelir');a.evaluate("()=>__t.bak(__t.kz.x,__t.kz.y)");foto(a,'paket')
    a.evaluate(paket);olana(lambda:'Hüseyin sana peluş ayı gönderdi' in up(a),'paket açılır');tamam('Canım <b>eşim</b> & "sen"' in up(a) and a.locator('#up .mek b').count()==1,'not olduğu gibi, zararsız yazılır');foto(a,'hediye');kapat(a)
    olana(lambda:c.evaluate('()=>__t.bekleyen().length')==0,'açıldığı karşıya geçer');tamam(a.evaluate('()=>__t.paketler().length')==0,'paket kalkar')
    a.evaluate("()=>__t.openS('mail',1)");tamam('Peluş ayı' in sh_(a) and '<b>eşim</b>' in sh_(a),'hatıralarda durur');foto(a,'hatira');a.evaluate('()=>__t.closeS()')
    for i in range(5):tamam(c.evaluate("()=>__t.hediyeGonder('gul','')"),f'hediye {i+1}')
    tamam(not c.evaluate("()=>__t.hediyeGonder('gul','')"),'altıncı bekleyen hediye gönderilmez');c.evaluate("()=>__t.openS('es')");tamam(c.locator('[data-a=hdg]').is_disabled(),'gönder düğmesi kapalı');c.evaluate('()=>__t.closeS()')
    olana(lambda:a.evaluate('()=>__t.banaGelen().length')==5,'beşi de ulaşır')
    for i in range(5):a.evaluate(paket);kapat(a)
    tamam(a.evaluate('()=>__t.banaGelen().length')==0,'hepsi açılır')
    # yan yana anlar
    ya,yc=S(a,'kz'),S(c,'kz')
    for h,m in(('el','sana el sallıyor'),('saril','sana sarıldı'),('dans','seninle dans ediyor')):
        c.evaluate("h=>__t.anYap(h)",h);tamam(c.evaluate('()=>__t.an&&__t.an.k')==h,h+' başlar');olana(lambda:a.evaluate('()=>__t.an&&__t.an.k')==h,h+' karşıda da oynar',4);tamam(m in a.locator('#toast').inner_text(),h+' haberi');bekle(.8);foto(c,'an_'+h);olana(lambda:not a.evaluate('()=>__t.an') and not c.evaluate('()=>__t.an'),h+' biter',10)
    bekle(2);tamam(not a.evaluate('()=>__t.an'),'hareket yeniden oynamaz');tamam(S(a,'kz')==ya and S(c,'kz')==yc,'karakterlerin yeri değişmez')
    a.evaluate("()=>__t.oyuncuGeldi({x:700,y:700,s:'ciftlik',e:[700,700],kr:{tip:'e'},t:Date.now()-30e3,h:{k:'dans',i:'eski'}})");tamam(not a.evaluate('()=>__t.an'),'eski hareket oynamaz')
    a.evaluate("()=>{for(const h of[{k:'constructor',i:'x'},{k:'el'},7,{k:'<b>',i:'y'}])__t.oyuncuGeldi({x:700,y:700,s:'ciftlik',e:[700,700],kr:{tip:'e'},t:Date.now(),h})}");tamam(not a.evaluate('()=>__t.an'),'bozuk hareket zararsız')
    olana(lambda:c.evaluate('()=>__t.yanimda()'),'hâlâ yan yana');c.evaluate("()=>__t.openS('es')");c.locator('[data-v=foto]').click();tamam(c.evaluate('()=>__t.foto&&__t.an.k')=='foto','birlikte fotoğraf açılır');bekle(1);foto(c,'foto');c.locator('#fotx').click();tamam(c.evaluate('()=>__t.an')is None,'fotoğraf kapanınca herkes yerine döner')
    # çevrimdışı eş
    c.context.close();a.evaluate("()=>{__t.kz2.t0-=60e3;__t.openS('es')}");tamam('oyunda değil' in sh_(a) and a.locator('[data-a=an2]').count()==0,'eş yokken yan yana anlar kapalı');a.evaluate("()=>__t.anYap('el')");tamam(not a.evaluate('()=>__t.an'),'eş yokken hareket başlamaz')
    n=db()['yazma'];bekle(3);tamam(db()['yazma']-n<=1,'boşuna yazma yok');tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
