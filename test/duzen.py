# Kareli yerleşim, derleme ve ambar sırası: python test/duzen.py [klasör]
from ortam import *
YER="()=>JSON.parse(JSON.stringify(__t.S.yer))"
try:
  with sync_playwright() as p:
    b=p.webkit.launch();k=kayitYap(b,24,54321)
    k.update(dz=0,land=34,ar={'guney':1,'dogu':1},store={'ekmek':3,'bugday':40,'elma':6,'sut':5,'sazan':2,'kiraz':4,'havuc':7,'zeytinyagi':2,'kunefe':1,'un':3,'yumurta':9,'domates':3})
    k['an']={g:[{'e':0}]*3 for g in['tavuk','inek','koyun','keci','tiftik','manda','elma','zeytin','seftali','kiraz','nar','limon','ari']};k['bl'].update({q:{'s':3,'q':[]} for q in['sut','recel','dokuma','degirmen','sabun','tatlici','serbetci']})
    k['yer']={'u:elma:1':[1500,1500],'p:koyun':[1300,1620],'u:kiraz:0':[900,1700],'t:3':[1141,1068]}
    a=ac(b,'/?db=yok',k,True);cek=lambda ad,x,y,z:(a.evaluate("([x,y,z])=>{__t.kamDur();__t.bak(x,y);__t.zum(z)}",[x,y,z]),bekle(.6),CIK and a.screenshot(path=CIK/(ad+'.png')))
    tamam(a.evaluate('()=>__t.S.dz')==0,'eski kayıt derlenmemiş gelir');cek('once',1000,1100,.42)
    olana(lambda:a.evaluate('()=>__t.S.dz')==1,'bir kez kendiliğinden derlenir',10);bekle(2);CIK and a.screenshot(path=CIK/'derli0.png');cek('derli',1000,1100,.42);y=a.evaluate(YER);tamam(y['t:3']==[1141,1068],'tarla yerinde')
    a.evaluate('()=>__t.duzBas()');cek('kareler',700,900,1);cek('kareler_uzak',1000,1100,.42)
    # gerçek dokunuşla sürükleme: bırakılan ağaç kareye oturur, geri alınır
    a.evaluate("()=>{const q=__t.pos('u:elma:0');__t.kamDur();__t.bak(q[0],q[1]);__t.zum(1.2)}");bekle(.4);m=a.mouse;m.move(195,392);m.down();m.move(230,440,steps=6);m.move(263,481,steps=6);bekle(.2);CIK and a.screenshot(path=CIK/'surukle.png');m.up();bekle(.2)
    y2=a.evaluate(YER);tamam([q for q in y2 if y2[q]!=y.get(q)].__len__()==1,'tek nesne taşındı '+str([q for q in y2 if y2[q]!=y.get(q)]));a.locator('#duzg').click();tamam(a.evaluate(YER)==y,'geri al son taşımayı geri alır')
    a.locator('#duzg').click();tamam(a.evaluate(YER)==k['yer'],'bir daha basınca derlemeden önceki hâl döner');a.locator('#duzd').click();bekle(1);tamam(a.evaluate(YER)==y,'Derle yeniden aynı düzeni verir');CIK and a.screenshot(path=CIK/'dugmeler.png');a.locator('#duzx').click()
    a.evaluate("()=>__t.openS('barn')");bekle(.5);t=a.evaluate("()=>[...document.querySelectorAll('.cells button')].map(b=>b.dataset.v)");CIK and a.screenshot(path=CIK/'ambar.png');print(t);tamam(t==['bugday','havuc','domates','elma','kiraz','yumurta','sut','sazan','ekmek','zeytinyagi','un','kunefe'],'ambar sırası');a.evaluate('()=>__t.closeS()')
    a.evaluate("()=>__t.place('bank')");bekle(1);CIK and a.screenshot(path=CIK/'sus.png');a.locator('#placex').click()
    a.reload();a.wait_for_function('window.__t&&__t.S');bekle(4);tamam(a.evaluate(YER)==y,'yeniden açınca yerleşim aynı kalır')
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
