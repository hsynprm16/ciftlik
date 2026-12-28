# Kareli yerleşim, derleme ve ambar sırası: python test/duzen.py [klasör]
from ortam import *
YER="()=>JSON.parse(JSON.stringify(__t.S.yer))";HEP="()=>Object.fromEntries(__t.nesne().filter(o=>!o.d).map(o=>[o.k,[o.x,o.y]]))"
try:
  with sync_playwright() as p:
    b=p.webkit.launch();k=kayitYap(b,24,54321)
    k.pop('kg');k.update(dz=0,land=34,ar={'guney':1,'dogu':1},store={'ekmek':3,'bugday':40,'elma':6,'sut':5,'sazan':2,'kiraz':4,'havuc':7,'zeytinyagi':2,'kunefe':1,'un':3,'yumurta':9,'domates':3})
    k['an']={g:[{'e':0}]*3 for g in['tavuk','inek','koyun','keci','tiftik','manda','elma','zeytin','seftali','kiraz','nar','limon','ari']};k['bl'].update({q:{'s':3,'q':[]} for q in['sut','recel','dokuma','degirmen','sabun','tatlici','serbetci']})
    k['yer']={'u:elma:1':[1500,1500],'p:koyun':[1300,1620],'u:kiraz:0':[900,1700],'t:3':[1141,1068]}
    a=ac(b,'/?db=yok',k,True);cek=lambda ad,x,y,z:(a.evaluate("([x,y,z])=>{__t.kamDur();__t.bak(x,y);__t.zum(z)}",[x,y,z]),bekle(.6),CIK and a.screenshot(path=CIK/(ad+'.png')))
    y=a.evaluate(YER);tamam(a.evaluate('()=>__t.S.kg')==1 and all((v[0]-240)%24==0 and (v[1]-448)%24==0 for q,v in y.items() if q[:2] in('t:','p:')),'eski eğik kayıt karelere geçer');cek('derli',1000,1100,.42);cek('yakin',720,800,1);cek('yakin2',1300,800,.75)
    a.evaluate('()=>__t.duzBas()');cek('kareler',700,900,1);cek('kareler_uzak',1000,1100,.42)
    # gerçek dokunuşla sürükleme: bırakılan ağaç kareye oturur, geri alınır
    a.evaluate("()=>{const q=__t.pos('u:elma:0');__t.kamDur();__t.bak(q[0],q[1]);__t.zum(1.2)}");bekle(.4);m=a.mouse;m.move(195,392);m.down();m.move(230,440,steps=6);m.move(263,481,steps=6);bekle(.2);CIK and a.screenshot(path=CIK/'surukle.png');m.up();bekle(.2)
    y2=a.evaluate(YER);tamam([q for q in y2 if y2[q]!=y.get(q)].__len__()==1,'tek nesne taşındı '+str([q for q in y2 if y2[q]!=y.get(q)]));a.locator('#duzg').click();tamam(a.evaluate(YER)==y,'geri al son taşımayı geri alır')
    m.move(195,392);m.down();m.move(230,440,steps=6);m.move(263,481,steps=6);m.up();bekle(.2);a.locator('#duzd').click();bekle(1);y=a.evaluate(HEP);tamam(all(any(y[f'u:{g}:0'][q]==y[f'u:{g}:1'][q]==y[f'u:{g}:2'][q] for q in(0,1)) for g in('elma','kiraz','nar','ari')),'Derle ağaçları yeniden sıraya sokar');CIK and a.screenshot(path=CIK/'dugmeler.png');a.locator('#duzx').click()
    a.evaluate("()=>__t.openS('barn')");bekle(.5);t=a.evaluate("()=>[...document.querySelectorAll('.cells button')].map(b=>b.dataset.v)");CIK and a.screenshot(path=CIK/'ambar.png');print(t);tamam(t==['bugday','havuc','domates','elma','kiraz','yumurta','sut','sazan','ekmek','un','zeytinyagi','kunefe'],'ambar sırası');a.evaluate('()=>__t.closeS()')
    a.evaluate("()=>__t.place('bank')");bekle(1);CIK and a.screenshot(path=CIK/'sus.png');a.locator('#placex').click()
    a.reload();a.wait_for_function('window.__t&&__t.S');bekle(4);tamam(a.evaluate(HEP)==y,'yeniden açınca yerleşim aynı kalır')
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
