# Seviye ödülleri, özel hatıralar, yenilik penceresi: python test/odul.py [klasör]
from ortam import *
up=lambda s:s.locator('#up').inner_text()
try:
  with sync_playwright() as p:
    b=p.webkit.launch();cek=lambda s,ad,t=.5:CIK and (bekle(t),s.screenshot(path=CIK/(ad+'.png')))
    al="()=>({coin:__t.S.coin,inci:__t.S.inci,gub:__t.S.gub,yem:__t.S.ol.n,su:__t.S.su,env:{...__t.S.env},bo:__t.S.bo.x-Date.now()})"
    k=kayitYap(b,4,1000);k.update(su=3,dz=1);a=ac(b,'/?db=yok',k,True);kapat(a);tamam(not a.evaluate("()=>Object.keys(__t.S.env).some(k=>k[0]=='s'&&k[1]=='_')"),'5. seviyeden önce hatıra yok')
    a.locator('#lvb').click();bekle(.4);t=a.locator('#sheet').inner_text();tamam('Altın horoz' in t and 'Sıradaki hediyeler' in t and '5. seviye' in t,'seviyeye dokununca sıradaki hediyeler görünür');cek(a,'sevod');a.evaluate("()=>document.querySelector('#shb').scrollTop=9e3");cek(a,'sevod2');a.evaluate('()=>__t.closeS()')
    def atla(l):
        o=a.evaluate(al);a.evaluate("()=>{const S=__t.S;S.xp=0;__t.xp(__t.need(S.lv));__t.dirty()}");tamam(S(a,'lv')==l,f'{l}. seviyeye geçilir');olana(lambda:f'{l}. seviye!' in up(a),f'{l}. seviye penceresi');return o,a.evaluate(al)
    o,y=atla(5);tamam(y['coin']-o['coin']==40*5+14*25 and y['inci']-o['inci']==5,'altın ve inci');tamam(y['env'].get('s_horoz')==1,'5. seviyede altın horoz');tamam(y['su']==20,'su deposu dolar');tamam('Altın horoz' in up(a) and 'Yeni açılanlar' in up(a),'pencere hediyeyi ve açılanları ayrı yazar');cek(a,'seviye5',1);kapat(a)
    o,y=atla(6);tamam(y['gub']-o['gub']==6,'6. seviyede 6 gübre');cek(a,'seviye6',1);kapat(a);o,y=atla(7);tamam(y['yem']-o['yem']==10,'7. seviyede 10 olta yemi');kapat(a);o,y=atla(8);tamam(sum(y['env'].values())==sum(o['env'].values())+1,'8. seviyede süs');kapat(a);o,y=atla(9);tamam(1.7e6<y['bo']<=1.801e6,'9. seviyede yarım saatlik bol kazanç');cek(a,'seviye9',1);kapat(a)
    o,y=atla(10);tamam(y['inci']-o['inci']==10 and y['env'].get('s_taht')==1,'10. seviyede 10 inci ve gül tahtı');kapat(a);a.evaluate("()=>__t.openS('shop',2)");bekle(.4);t=a.locator('#sheet').inner_text();tamam('Gül tahtı' in t and 'Dönme dolap' not in t and 'dönme dolap' not in t,'dükkânda yalnız kazanılan hatıralar çıkar');cek(a,'dukkan');a.locator('[data-a=de][data-v=s_taht]').click();bekle(.6);cek(a,'yerlestir');a.locator('#placeok').click();bekle(.3);tamam(a.evaluate("()=>__t.S.decor.some(d=>d.k=='s_taht')&&!__t.S.env.s_taht"),'hatıra çiftliğe konur');cek(a,'kondu')
    a.evaluate('()=>__t.flush()');a.reload();a.wait_for_function('window.__t&&__t.S');bekle(.5);tamam(a.evaluate("()=>!__t.S.env.s_taht&&__t.S.env.s_horoz===1"),'yeniden açınca hatıra ikinci kez gelmez')
    # ödüller yenilenmeden önce 26. seviyeye gelmiş oyuncu
    k=kayitYap(b,26,1000);k.pop('so',None);[k['env'].pop(q) for q in list(k['env']) if q.startswith('s_')]
    c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,locale='tr-TR',timezone_id='Europe/Istanbul');c.route('**/fonts.g*/**',lambda r:r.abort());c.add_init_script("if(!localStorage.getItem('ciftlik1')){localStorage.setItem('ciftlik_yenilik','8');localStorage.setItem('ciftlik_armagan','altin4');localStorage.setItem('ciftlik_canli','canli5');localStorage.setItem('ciftlik1',%s)}"%json.dumps(json.dumps(k)))
    e=c.new_page();sayfalar.append(e);e.on('pageerror',lambda q:hatalar.append(str(q)));e.goto(U+'/?db=yok');e.wait_for_function('window.__t&&__t.S');olana(lambda:'ışıl ışıl' in up(e) and 'özel hatıraları' in up(e),'yenilik penceresi hatıraları anlatır');cek(e,'yenilik',1);kapat(e)
    tamam(e.evaluate("()=>Object.keys(__t.S.env).filter(k=>/^s_/.test(k)).length")==5 and S(e,'coin')==1000,'beş hatıra gelir, para değişmez');e.evaluate('()=>__t.flush()');e.reload();e.wait_for_function('window.__t&&__t.S');bekle(1);tamam('ışıl ışıl' not in up(e) and e.evaluate("()=>__t.S.env.s_horoz")==1,'ikinci açılışta yenilenmez')
    e.evaluate("()=>{const S=__t.S;S.decor=[];['s_horoz','s_taht','s_kugu','s_agacev','s_donme','s_gokkusagi','s_inek','s_saat'].forEach((k,i)=>S.decor.push({k,x:640+i%4*130,y:760+(i>>2)*170,i:'h'+i}));__t.dirty();__t.kamDur();__t.bak(840,820);__t.zum(.7)}");cek(e,'hatiralar',2)
    e.evaluate("()=>__t.openS('sevod')");bekle(.3);tamam('35. seviye' in e.locator('#sheet').inner_text(),'kalan hatıralar kilitli görünür');cek(e,'sevod26')
    tamam(not hatalar,'konsolda hata yok '+str(hatalar[:3]));print(len(gecen),'geçti');b.close()
finally:sun.kill()
