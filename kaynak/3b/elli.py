# 50 seviye: meyve tarifleri, yeni hayvan, ağaç ve binaların modelleri
from ikonlar import *
from binalar import bina
def damla(p,k,r=.4):kureP(p,(r,.12,r),PAR(k))
ik('elmasirke',-2.45)(lambda:sise('#d9a13a','#8a5a34',lambda p:(damla(p-Z*.05,'#d8241f'),yap(p+Z*.3,p+Z*.5+YAN*.35,.12,yes()))))
ik('zeytinezme',-2.0,1.05)(lambda:kavanoz('#4d4a30','#8d9a3c',lambda p:[kureP(p+YAN*x+Z*z,(.24,.1,.3),PAR(k)) for x,z,k in((-.32,0,'#3a2c48'),(.3,.05,'#7d8f35'))]))
ik('seftalirecel',-2.0,1.05)(lambda:kavanoz('#f0883a','#e4572e',lambda p:(damla(p-Z*.05,'#ff9a56',.42),yap(p+Z*.32,p+Z*.5+YAN*.38,.13,yes()))))
ik('limonrecel',-2.0,1.05)(lambda:kavanoz('#ffcf2e','#4f9e3a',lambda p:kureP(p,(.5,.12,.34),PAR('#ffd93a'))))
ik('elmasuyu',-2.2)(lambda:bardak('#e9bd45',lambda h:(limonD(P(1.2,.7,h+.2),.85,'#d8241f'),pipet('#4f9e3a'))))
ik('seftalisuyu',-2.2)(lambda:bardak('#ff9a56',lambda h:(limonD(P(1.2,.7,h+.2),.85,'#f2743a'),pipet('#e4475c'))))
ik('kirazsurup',-2.2)(lambda:bardak('#9c1230',lambda h:[(kure(P(x,.7,h+.25),.48,PAR('#c0152f')),boru([P(x,.7,h+.6),P(x*.9+.1,.6,h+1.2),P(.85,.5,h+1.75)],.06,yes())) for x in(.5,1.35)]))
ik('nareksisi',-2.45)(lambda:sise('#6d0f22','#3a2030',lambda p:(damla(p-Z*.05,'#c9263f'),torna([(.1,.3),(.2,.55),(.12,.42)],PAR('#a81c30'),p,10))))
@ik('kirazkek',-1.1)
def _():
    z=tabak(2.9);m=mat('#e0aa62',.85,.12,3,kab=.5);kutu((-1.5,-1.5,z),(1.5,1.5,z+1.3),m,.15);kutu((-1.54,-1.54,z+1.1),(1.54,1.54,z+1.5),mat('#fff0dc',.4,.05),.18)
    for x,y in((-.8,-.7),(.8,-.7),(0,.1),(-.8,.8),(.8,.8)):kure((x,y,z+1.7),.38,PAR('#c0152f'))
@ik('elmakurusu',-1.2)
def _():
    z=tabak(2.9)
    for x,y,a in((-1.35,.3,0),(1.35,.3,0),(0,1.3,0),(0,-.7,0),(0,.3,.5),(-.7,-.2,.75),(.8,.9,.7)):c=P(x,y,z+.25+a);halka(c,.62,.27,mat('#f2d79c',.8,.08,3,kab=.3));halka(c,.88,.07,mat('#c0392b',.7))

# ---- ikinci ağılların hayvanları: aynı tür, başka renk ----
import binalar,canlilar,temel,colorsys
from canlilar import hayvan,bas,egri,gozler,bacak,yun,agac as _agac,yuvar,YES
from binalar import krema
from kahveci import tane
from odul import kaide,cevreCicek,altin
from susler import bayrak
def renkli(mod,f,don):
    """f'yi renkleri don'dan geçirerek kurar; don(renk) yeni renk ya da None"""
    def g(*a):
        E=[(m,m.mat) for m in(mod,temel)];ham=temel.mat;y=lambda h,*b,**k:ham(don(h) or h,*b,**k)
        yer0=getattr(mod,'yer',None)
        def yer2(*b): # toprak ve otlar kendi renginde kalır
            for m,e in E:m.mat=e
            yer0(*b)
            for m,_ in E:m.mat=y
        for m,_ in E:m.mat=y
        if yer0:mod.yer=yer2
        try:f(*a)
        finally:
            for m,e in E:m.mat=e
            if yer0:mod.yer=yer0
    return g
def ton(d,parlak=1,doy=1):
    """renk tonunu d kadar çevirir (0-1); soluk renklere dokunmaz"""
    def k(h):
        r,g,b=(int(h.lstrip('#')[i:i+2],16)/255 for i in(0,2,4)) if len(h)>4 else(int(h[i]*2,16)/255 for i in(1,2,3))
        H,L,Q=colorsys.rgb_to_hls(r,g,b)
        if Q<.18 or max(r,g,b)-min(r,g,b)<.13:return None
        return'#%02x%02x%02x'%tuple(round(min(1,max(0,v))*255) for v in colorsys.hls_to_rgb((H+d)%1,min(.95,L*parlak),min(1,Q*doy)))
    return k
hayvan('antavuk2',84,76,42,62,1)(renkli(canlilar,canlilar.tavuk,{'#ebe1d1':'#b4622f','#e6dac8':'#9c4f25','#d8cab4':'#6f3518'}.get))
hayvan('aninek2',130,104,60,86,1.1)(lambda i:canlilar.inek(i,'#d9a467','#7d4a2a'))
hayvan('ankoyun2',100,84,46,70,1.0)(lambda i:canlilar.koyun(i,'#6d5a4e','#3b312d'))
hayvan('ankeci2',104,92,46,74,1.05)(renkli(canlilar,canlilar.keci,{'#b87a42':'#4a3a33','#f4e8d6':'#efe6d8'}.get))
@hayvan('ankaz',96,92,46,74,1)
def kaz(ad):
    W=mat('#f0e8da',.75,.05,2,kab=.12);G=mat('#b9b2a8',.8,.07,2,kab=.15);T=mat('#f0901c',.45,.06)
    kure((-.1,0,1.75),(1.75,1.05,1.05),W,Euler((0,-.1,0)),4);kure((-1.55,0,2.15),(.75,.5,.5),W,Euler((0,.55,0)))
    for i in(-1,0,1):kure((-2.1,i*.2,2.45),(.55,.16,.2),G,Euler((0,.75,i*.25)))
    for s in(-1,1):
        kure((-.25,s*.92,1.95),(1.2,.24,.68),G,Euler((0,.1,0)))
        for i in range(4):kure((-.7-i*.24,s*1.05,1.72+i*.14),(.5,.09,.15),mat('#8f887e' if i%2 else '#a29a90',.8,.05),Euler((0,.16,0)),2)
        d=.32*s if ad else 0;cubuk((.1,s*.42,.9),(.1+d,s*.42,.14),.12,T);kure((.42+d,s*.42,.09),(.5,.36,.08),T)
    boru([(1.15,0,2.1),(1.62,0,2.75),(1.62,-.03,3.6),(1.72,-.08,4.3)],.4,W);kure((1.25,0,2.1),(.62,.72,.72),W);h,P_,R=bas(1.8,-.1,4.5,-.45);kure(P_(0,0,0),(.68,.55,.56),W,R,4)
    silindir(P_(.5,0,-.08),P_(1.35,0,-.22),.3,T,.17);kure(P_(1.35,0,-.22),(.18,.2,.12),T,R);kure(P_(.56,0,.2),(.2,.22,.2),T,R);gozler(P_,R,.42,.33,.14,.14)
@hayvan('analpaka',108,116,46,96,1.05)
def alpaka(ad):
    w=mat('#e2b98c',.92,.05,2,kab=.25);k=mat('#c99a6c',.92,.05,2,kab=.25);d=mat('#a87a52',.7,.06);bacak([(1.0,-.55,.34),(1.0,.55,-.3),(-1.15,-.55,-.32),(-1.15,.55,.34)],ad,.27,2.1,d)
    for x,y in((1.0,-.55),(1.0,.55),(-1.15,-.55),(-1.15,.55)):yun((x,y,1.75),(.42,.4,.5),w,14,.2)
    yun((-.1,0,2.95),(1.95,1.15,1.2),w,90,.46);kure((-2.0,0,3.35),(.4,.32,.5),k)
    for i in range(6):yun((1.45+i*.07,-.03*i,3.4+i*.42),(.66-i*.035,.62-i*.035,.5),w,16,.26)
    h,P_,R=bas(1.95,-.25,6.1,-.5);kure(P_(0,0,0),(.72,.62,.66),w,R,4);kure(P_(.6,0,-.16),(.48,.4,.36),mat('#f3dcc0',.7,.04),R,4);kure(P_(1.02,0,-.06),(.1,.17,.11),mat('#5a3d2c',.4),R)
    boru([P_(1.0,-.18,-.28),P_(1.08,0,-.32),P_(1.0,.18,-.28)],.03,mat('#7a5540'));yun(P_(-.1,0,.66),(.52,.55,.42),k,24,.27);gozler(P_,R,.52,.42,.12,.16)
    for s in(-1,1):kure(P_(-.2,s*.5,.95),(.16,.17,.52),w,egri(h,-s*.35,-.1,0))
    for i in range(16):a=i*2*pi/16;kure((1.5+.12*cos(a),-.02+sin(a)*.76,3.72+cos(a)*.24),.13,mat(['#e4475c','#ffc83d','#1f9a90'][i%3],.6),alt=2)
@hayvan('anipekbocegi',88,66,43,50,1)
def ipekbocegi(ad):
    """hasır tepside dut yaprağı, tırtıllar ve kozalar; oyunda yürümez"""
    t=mat('#c68a4c',.8,.12,3,kab=.35);torna([(1.9,.3),(2.15,.35),(2.2,.95),(2.05,.95),(2.0,.55),(.02,.5)],t,n=40);halka(Z*.95,2.12,.12,mat('#a86c3a',.8,.1))
    for x,y in((-1.3,-1.1),(1.3,-1.1),(1.3,1.1),(-1.3,1.1)):cubuk((x,y,0),(x*.95,y*.95,.45),.14,mat('#8a5a34'))
    for i in range(20):a=i*2.4;r=.42*math.sqrt(i);d=Vector((cos(a),sin(a),0));kure(d*r+Z*(.68+.03*(i%3)),(.52,.3,.05),yes('#4f9e3a','#6cbb48','#3f8a35'),Euler((random.uniform(-.2,.2),random.uniform(-.2,.2),a)),2)
    for j,(x,y,a) in enumerate(((.55,-.75,.3),(-.75,-.45,2.2),(.15,.75,-.5))):
        u=Vector((cos(a),sin(a),0))
        for i in range(7):kure(Vector((x,y,.95+.13*abs(sin(i*.9+ad*1.3+j))))+u*(i-3)*.24,(.2,.2,.2),mat('#fbf6e6' if i%2 else '#efe6cf',.6,.03),alt=2)
        for q in(-1,1):kure(Vector((x,y,1.1+.13*abs(sin(5.4+ad*1.3+j))))+u*.86+Vector((-u.y,u.x,0))*q*.09,.05,mat('#2a1d18'),alt=1)
    for x,y in((1.2,.35),(-1.15,.6),(-.2,-1.35)):kure((x,y,.98),(.42,.28,.28),mat('#fff3d2',.8,.04,4,kab=.4),Euler((0,0,x)))
# ---- ağaçlar ----
def m_dut(p,d):
    for i in range(10):kure(p+Vector((cos(i*2.4)*.15,sin(i*2.4)*.15,.26-i*.065)),.13,mat(random.choice(['#4a1f3f','#5f2850','#351430']),.3,.1,parla=.7),alt=2)
def m_badem(p,d):kure(p,(.3,.24,.44),mat('#a9c47c',.7,.08,3,kab=.15),Euler((random.uniform(-.4,.4),random.uniform(-.4,.4),0)));cubuk(p+Z*.4,p+Z*.62,.04,mat('#5a3a20'))
def m_ayva(p,d):torna([(.03,-.5),(.3,-.46),(.52,-.12),(.46,.2),(.24,.46),(.12,.52)],mat('#f5cb2e',.4,.08,parla=.6),p,20);cubuk(p+Z*.5,p+Z*.75,.05,mat('#5a3a20'))
for _a,(_f,_r) in {'ayva':(m_ayva,('#5f9442','#7cb155','#4c7d35','#96c46a')),'dut':(m_dut,('#3f8a35','#56a544','#2f7029','#74bd55')),'badem':(m_badem,('#6f9f5a','#8cba70','#5b8a49','#a8cd8a'))}.items():
    model('ag'+_a+'1',130,152,58,134,1.16,kar=1)(lambda f=_f,r=_r:_agac(2.1,f,2.6,r))
# ---- ikinci binalar ----
bina('firin2')(renkli(binalar,binalar.firin,lambda h:ton(.53,1.02,.8)(h) if h in('#e08a52','#d67b45','#e99a63','#cc7040','#a85c36','#b9553c','#a94a34','#c9664a','#8a3a2a') else None))
bina('sut2',260)(renkli(binalar,binalar.sut,ton(.43,.92,.95)))
bina('recel2',250)(renkli(binalar,binalar.recel,lambda h:None if h in('#4f9e3a','#ffe08a','#1f9a90','#b87a45') else ton(.12,1.12,1) (h)))
bina('dokuma2',240)(renkli(binalar,binalar.dokuma,lambda h:None if h in('#e4475c','#ffc32e','#1f9a90','#8a5a34','#e2b77e','#ffc83d','#efe6d4') else ton(-.3,.95,.9)(h)))
@bina('mutfak2',240)
def mutfak2():
    """yazlık mutfak: asmalı çardak altında taş ocak ve tezgâh"""
    yer();tas_=['#d9cbb2','#c9b99c','#e6dac4'];kirm=['#c9482a','#d65a35','#bd3f24','#de6c42']
    for x in(-5.2,5.2):
        for y in(-2.6,2.6):kP(x-.32,x+.32,y-.32,y+.32,0,7.0,tahta('#8a5a34','#7d4f2b'),.08);kP(x-.55,x+.55,y-.55,y+.55,0,.7,mat('#b8ab95',.85,.1,kab=.3),.1)
    for y in(-2.6,2.6):kP(-6.2,6.2,y-.24,y+.24,7.0,7.5,tahta('#a86c3a'),.08)
    for i in range(9):kP(-5.9+i*1.45,-5.6+i*1.45,-3.6,3.6,7.5,7.85,tahta('#c68a53','#b87a45'),.06)
    for i in range(80):
        x=random.uniform(-6.1,6.1);y=random.uniform(-3.5,3.5);kure(P(x,y,8.0+random.uniform(0,.45)),(.75,.6,.18),yes('#4f9e3a','#6cbb48','#3f8a35'),Euler((random.uniform(-.4,.4),random.uniform(-.4,.4),x)),2)
    for x in(-4.3,-1.8,2.0,4.4):
        for j in range(15):z=-j*.1;w=.42*(1-j/17);a=j*2.4;kure(P(x+cos(a)*w,3.3+sin(a)*w,7.1+z),.2,mat(random.choice(['#7a3fb0','#8f55c4','#653098']),.3,.08,parla=.6),alt=2)
    # tezgâh ve ocak
    for i in range(12):
        for j in range(3):kP(-5.0+i*.83+(j%2)*.3,-4.22+i*.83+(j%2)*.3,-1.5,1.5,.05+j*.75,.75+j*.75,mat(random.choice(tas_),.85,.1,kab=.3),.12)
    kP(-5.3,5.5,-1.75,1.75,2.3,2.7,mat('#1f8f8d',.35,.06,parla=.6),.1)
    kP(-4.4,-1.6,1.4,1.75,.2,1.9,mat('#35170c',1,0),.1);[kure(P(x,1.75,.55),(.4,.2,.5),mat(k,.6,0,isik=1.1)) for x,k in((-3.5,'#f2600c'),(-3.0,'#ffc02a'),(-2.5,'#f56f12'))]
    c=P(-3.0,0,2.7);torna([(.9,0),(1.3,.25),(1.4,1.3),(1.3,1.45),(1.25,1.3),(.02,1.2)],mat('#c9743c',.24,.06,2,parla=1),c);torna([(1.2,1.35),(.02,1.45)],mat('#d9572c',.4,.1),c);[halka(c+YAN*s*1.45+Z*.95,.28,.09,mat('#8a4a22'),yonM()@Matrix.Rotation(pi/2,3,'X')) for s in(-1,1)]
    for i in range(3):boru([c+P(-.4+i*.4,-.2,1.8),c+P(-.2+i*.4,-.2,2.4),c+P(-.5+i*.4,-.2,3.0)],.12,mat('#ffffff',.9,0,isik=.25))
    kP(-.6,1.9,-.6,1.2,2.7,2.9,tahta('#e2b77e'),.08);[kure(P(x,.4,3.15),.36,mat(k,.3,.06,parla=.7)) for x,k in((-.1,'#e5352f'),(.65,'#e5352f'),(1.35,'#6cbb48'))]
    s_=P(3.9,.1,2.7);torna([(.7,0),(1.25,.6),(1.35,.95),(1.2,.95),(.02,.6)],mat('#fff6e4',.3,.03,parla=.6),s_);[kure(s_+P(cos(i*1.05)*.65,sin(i*1.05)*.65,1.0),.4,mat(['#ffc83d','#e4475c','#6cbb48'][i%3],.35,.06,parla=.6)) for i in range(6)]
    # asılı tavalar, davlumbaz
    kP(-4.6,4.6,-2.5,-2.2,5.6,5.85,tahta('#8a5a34'),.05)
    for x,r in((-.2,.62),(1.2,.75),(2.7,.58)):cubuk(P(x,-2.2,5.7),P(x,-2.2,4.7),.07,mat('#6d4522'));q=P(x,-2.15,4.7-r);silindir(q-ON*.1,q+ON*.14,r,mat('#c9743c',.24,.06,2,parla=1))
    for i in range(6):kP(-4.3+i*.05,-1.7-i*.05,-2.5+i*.1,-1.5,2.7+i*1.55,4.25+i*1.55,mat(kirm[i%4],.75,.1,kab=.3),.1)
    kP(-4.35,-1.65,-2.6,-1.4,11.8,12.2,mat('#8a3a2a',.75,.1),.12)
    # küçük masa, tabure
    m=P(4.2,5.2,0);cubuk(m,m+Z*1.5,.18,tahta());silindir(m+Z*1.5,m+Z*1.7,1.35,tahta('#c68a53'));torna([(.5,0),(.8,.1),(.78,.16),(.02,.1)],mat('#fff',.3),m+Z*1.72);[torna([(.55,0),(.6,.1),(.5,.9),(.65,1.0),(.02,1.05)],tahta(),m+P(u,v,0),20) for u,v in((-2.0,.3),(1.9,.5))]
    for x in(-6.0,-4.7):p=P(x,4.6,0);torna([(.55,0),(.75,.9),(.8,1.0),(.02,.9)],mat('#c9643c',.8,.1),p);cali(p+Z*1.5,(.8,.8,.7),30,kok=0);[cicek(p+Vector((cos(i*2.1)*.6,sin(i*2.1)*.6,1.9)),.22,'#e4475c') for i in range(4)]
@bina('pastane',270)
def pastane():
    """köşk biçimli pastane: çizgili tente, vitrin, çatıda dev pasta"""
    yer();n0=len(S.objects);L,W,H=9.0,7.6,4.9;b=mat('#fffaf2',.5,.03)
    kutu((-L-.08,-.08,0),(.08,W+.08,.7),mat('#c98a9c',.8,.08,kab=.2),.12);kutu((-L,0,.65),(0,W,H),mat('#ffd3de',.65,.04,.6,kab=.08),.1)
    for x,y in((-L,0),(0,0),(0,W)):kutu((x-.2,y-.2,.65),(x+.2,y+.2,H),b,.06)
    kutu((-L-.5,-.5,H),(.5,W+.5,H+.6),b,.16);kutu((-L-.25,-.25,H+.5),(.25,W+.25,H+.9),mat('#f58fb4',.5,.05),.14)
    for i in range(15):t=(i+.5)/15;kure((-L-.4+t*(L+.8),-.5,H+.02),(.32,.16,.36),b,alt=2);kure((.5,-.4+t*(W+.8),H+.02),(.16,.3,.36),b,alt=2)
    # vitrinler
    ic=mat('#ffe9b8',.4,0,isik=.35)
    kutu((-L+.7,-.16,1.3),(-.8,.1,3.5),b,.06);kutu((-L+.95,-.22,1.5),(-1.05,.1,3.3),ic,.03);kutu((.02-.12,3.6,1.3),(.16,W-.6,3.5),b,.06);kutu((-.1,3.85,1.5),(.22,W-.85,3.3),ic,.03)
    for i,k in enumerate(['#e4475c','#fff6e4','#8a5bd0','#7a4024','#6fc3bf']):
        c=Vector((-L+1.7+i*1.35,-.42,1.55));silindir(c,c+Z*.12,.5,b);silindir(c+Z*.12,c+Z*.72,.42,mat(k,.5,.05));kure(c+Z*.9,.17,mat('#d6183a',.15,.03,parla=1))
    for i,k in enumerate(['#7a4024','#f58fb4','#ffc83d']):c=Vector((.45,4.4+i*1.0,1.55));silindir(c,c+Z*.12,.42,b);silindir(c+Z*.12,c+Z*.7,.34,mat(k,.5,.05));kure(c+Z*.86,.15,mat('#fff6e4',.3))
    # tente
    n=12
    for i in range(n):
        x0=-L-.1+i*(L+.2)/n;x1=x0+(L+.2)/n;m=mat('#e4475c' if i%2 else '#fff6ea',.7,.04);c=Vector(((x0+x1)/2,-.75,3.95));kutu(c-Vector(((x1-x0)/2,.85,.08)),c+Vector(((x1-x0)/2,.85,.08)),m,.03,Euler((.42,0,0)));kure(((x0+x1)/2,-1.52,3.5),((x1-x0)/2,.09,.32),m,alt=2)
    # kapı
    kutu((-.05,.7,.65),(.24,2.9,3.9),b,.06);kutu((0,.92,.65),(.34,2.68,3.7),mat('#c04a80',.5,.06),.06);kutu((.3,1.2,2.2),(.4,2.4,3.4),ic,.05);kure((.46,2.4,1.9),.13,mat('#ffc83d',.25,0,parla=.9))
    # çatıda üç katlı pasta
    c=Vector((-L/2,W/2,H+.8));torna([(3.6,0),(3.75,.15),(3.6,.35)],mat('#fff',.25,.02,parla=.7),c,64);n1=len(S.objects)
    torna([(3.05,0),(3.05,1.9)],mat('#ffe3c2',.7,.06,kab=.15));krema(3.05,2.0,'#fffaf0',18,.8);torna([(2.1,2.2),(2.1,3.9)],mat('#f9a8c4',.6,.05));krema(2.1,4.0,'#fffaf0',14,.7);torna([(1.2,4.2),(1.2,5.6)],mat('#ffe3c2',.7,.06));krema(1.2,5.6,'#f58fb4',9,.6)
    for r,z,k in((2.65,2.45,10),(1.7,4.42,8)):[kure((cos(i*2*pi/k)*r,sin(i*2*pi/k)*r,z),(.3,.3,.34),mat('#e5263f',.28,.05,parla=.8)) for i in range(k)]
    kalpM(P(0,0,6.9),.85,mat('#ffc22e',.24,.04,parla=1),.24);kaydir(n1,c)
    kaydir(n0,(L/2,-W/2,0));onden(n0,'x');kaydir(n0,P(0,-.4,0))
    # dışarıda masa ve menü tahtası
    m=P(6.6,4.4,0);cubuk(m,m+Z*1.6,.15,b);silindir(m+Z*1.6,m+Z*1.78,1.2,mat('#fff3f6',.4,.03));silindir(m+Z*1.8,m+Z*2.3,.42,mat('#7a4024',.5,.05));kure(m+Z*2.5,.17,mat('#d6183a',.15,.03,parla=1));torna([(.5,0),(.55,.1),(.45,.9),(.6,1.0),(.02,1.05)],mat('#f58fb4',.5),m+P(-1.7,.6,0),20)
    t=P(-6.7,4.2,0);kutuP(t+Z*1.3,(.8,.12,1.15),tahta('#8a5a34'),.08);kutuP(t+Z*1.35+ON*.14,(.62,.05,.92),mat('#33474a',.8,.04),.03);kalpM(t+Z*1.5+ON*.24,.32,mat('#ff9fbe',.6),.05)
# ---- simgeler: ham ürünler ----
def tuyI(x,y,s,a,k='#fffdf8'):
    R=Matrix.Rotation(a,3,'Z');q=lambda u,v,z=0:F(*(Vector((x,y,0))+R@Vector((u*s,v*s,z*s))));m=mat(k,.8,.03,3,kab=.15)
    for i in range(13):
        t=i/12;v=-1.5+t*3.7;g=.95*math.sin(pi*min(1,.18+t*.86))**.7
        for w in(-1,1):kF(q(w*g*.5,v+.22,.05),(g*.62*s,.2*s,.09*s),m,(0,0,a+w*.75),2)
    boru([q(0,-2.6,.12),q(.05,0,.2),q(0,2.0,.14)],.07*s,mat('#d8cfc0',.5))
ik('kaztuyu',0)(lambda:(tuyI(-1.0,.1,1.05,.42),tuyI(1.35,-.35,.88,-.4,'#e3dcd0')))
@ik('alpakayun',-1.75,1.05)
def _():
    for c,r,k in((P(-1.25,.1,1.5),1.55,'#d9a874'),(P(1.35,.1,1.35),1.4,'#f0dcc0'),(P(.05,.2,3.3),1.35,'#a87a52')):
        kure(c,r-.1,mat(k,.9,.05));
        for q in range(4):
            M=Euler((q*.9,q*1.3,q*.7)).to_matrix()
            for i in range(-3,4):h=i*r*.24;halka(c+M@Z*h,math.sqrt(max(.01,r*r-h*h)),.13,mat(k,.9,.09,2,kab=.3),M,30)
@ik('ipek',-1.1,1.05)
def _():
    z=.1;[kure(P(cos(i*1.05)*1.7,sin(i*1.05)*1.3,.15),(1.3,.8,.1),yes('#4f9e3a','#6cbb48'),Euler((0,0,i*1.05+.78)),2) for i in range(6)]
    for x,y,h,a in((-1.35,.3,1.0,.5),(1.35,.3,1.0,-.5),(0,-.2,2.4,.1)):
        kureP(P(x,y,h),(1.35,.9,.9),mat('#fff6dc',.7,.05,5,kab=.35),0,(0,a,0),4);[halka(P(x+u*.75*cos(a),y,h-u*.75*sin(a)),.86*math.sqrt(1-(u*.55)**2),.03,mat('#e6d8b0',.8),yonM()@Matrix.Rotation(a,3,'Y')@Matrix.Rotation(pi/2,3,'Y'),24) for u in(-1,0,1)]
@ik('ayva',-2.1)
def _():
    torna([(.05,.2),(1.0,.05),(1.85,.8),(2.05,1.7),(1.75,2.7),(1.05,3.4),(.55,3.75),(.05,3.7)],mat('#f5c92e',.42,.08,1.5,kab=.12,parla=.6),n=56);kF(P(-.6,1.3,2.7),(.3,.45,.06),mat('#fff',.2,0,isik=.5),(0,0,-.5),2);boru([(0,0,3.6),(.05,.05,4.4)],.13,mat('#6d4025'));yap(P(.1,0,4.0),P(1.9,.3,4.5),.55,yes(),.1)
@ik('dut',-2.0)
def _():
    for x,h,k in((-1.15,2.0,('#4a1f3f','#5f2850','#351430')),(1.15,1.8,('#5a2247','#73305f','#42183a'))):
        for i in range(44):t=(i+.5)/44;z=1-2*t;r=math.sqrt(1-z*z);a=i*2.4;kure(P(x+cos(a)*r*.85,sin(a)*r*.85,h+z*1.5),.35,mat(random.choice(k),.25,.08,parla=.8),alt=2)
        boru([P(x,0,h+1.5),P(x*.7,0,h+2.2),P(0,0,4.7)],.09,mat('#5a8a34'))
    yap(P(0,0,4.6),P(-1.9,.3,4.5),.6,yes(),.1);yap(P(0,0,4.6),P(1.7,.3,4.9),.5,yes(),.1)
def bademI(c,s,a,k='#a8662f'):
    kF(c,(.95*s,1.45*s,.55*s),mat(k,.6,.1,3,kab=.3),(0,0,a),4);R=Matrix.Rotation(a,3,'Z');[kF(Vector(c)+K@(R@Vector((x*s,0,.5*s))),(.05*s,(1.1-abs(x)*.6)*s,.06*s),mat('#c98f55',.7),(0,0,a),2) for x in(-.5,-.17,.17,.5)];kF(Vector(c)+K@(R@Vector((0,1.35*s,0))),(.22*s,.3*s,.25*s),mat(k,.6,.1),(0,0,a))
@ik('badem',0)
def _():bademI(F(-1.25,-.6,.2),1.15,.55);bademI(F(1.3,-.7,.3),1.15,-.5,'#9a5a28');bademI(F(0,1.1,-.2),1.1,.05,'#b87238');yaprakF(F(1.0,1.9,.3),.5,1.6)
@ik('vanilya',0)
def _():
    for x,k in((-1.5,'#4b2715'),(-1.05,'#5a3018'),(-.6,'#3f2010')):boru([F(x-.6,-2.5,0),F(x-.2,-.8,.1),F(x+.15,1.0,.1),F(x+.05,2.6,0)],.17,mat(k,.35,.08,parla=.7))
    c=F(1.0,.35,.5)
    for i in range(5):a=i*2*pi/5+pi/2;kF(c+F(cos(a)*1.05,sin(a)*1.05,0),(1.0,.55,.13),mat('#fff4c9',.6,.04),(0,0,a),3)
    kF(c+F(0,-.1,.25),(.55,.62,.3),mat('#ffd75e',.5,.05));kF(c+F(0,-.05,.5),(.25,.3,.2),mat('#e89a20',.5))
# ---- simgeler: dokuma ----
def yastikI(k):
    m=mat(k,.8,.05,3,kab=.15);kn=[]
    for i in range(48):a=i*2*pi/48;c,s=cos(a),sin(a);r=1/max(abs(c),abs(s));r=1+(r-1)*.86;kn.append((c*r*2.15,s*r*1.65))
    levha(kn,m,-.25,.25,.24);kF(F(0,0,0),(1.95,1.5,.85),m,None,4);boru([F(x,y,0) for x,y in kn+kn[:1]],.1,mat('#7fb2d6',.7))
ik('kazyastik',0)(lambda:(yastikI('#cfe3ee'),kF(F(0,0,.75),(1.35,1.0,.35),mat('#ffffff',.8,.03)),tuyI2()))
def tuyI2():
    n0=len(S.objects);tuyI(0,0,.5,.6,'#8fb8d8');kaydir(n0,F(0,0,1.15))
@ik('kazyorgan',-1.0)
def _():
    m=mat('#8fb8e0',.8,.05,3,kab=.12);w=mat('#fffaf2',.85,.03,3,kab=.15);kutuP(P(0,0,.5),(2.6,2.0,.4),w,.3)
    for i in range(5):
        for j in range(4):kureP(P(-1.95+i*.98,-1.4+j*.95,1.05),(.6,.58,.42),m if(i+j)%2 else mat('#bcd8ee',.8,.05,3,kab=.12))
    kureP(P(0,-1.9,1.6),(2.1,.7,.6),w,0,None,4)
@ik('alpakasal',0)
def _():
    m=mat('#c98f5a',.92,.07,3,kab=.3);w=mat('#fff0dc',.9);d=mat('#7d5434',.9);levha([(-2.5,-1.3),(2.5,-1.3),(2.5,1.9),(-2.5,1.9)],m,-.35,.35,.25)
    for y,k in((1.35,w),(-.75,w)):cubuk(F(-2.45,y,.4),F(2.45,y,.4),.13,k)
    for i in range(5):levha([(-2.0+i-.38,.3),(-2.0+i,.85),(-2.0+i+.38,.3),(-2.0+i,-.25)],d,.3,.48,.04)
    for i in range(13):cubuk(F(-2.35+i*.39,-1.3,.1),F(-2.4+i*.4,-2.25,.1),.1,m if i%2 else w)
@ik('hirka',0)
def _():
    m=mat('#d2a06c',.92,.07,3,kab=.3);d=mat('#8a5a34',.9,.05,3,kab=.2);dokukup([(-1.5,-2.5),(1.5,-2.5),(1.6,.5),(2.3,-.7),(3.0,-.1),(1.6,2.2),(.75,2.4),(0,1.2),(-.75,2.4),(-1.6,2.2),(-3.0,-.1),(-2.3,-.7),(-1.6,.5)],m);boru([F(-.75,2.35,.4),F(0,1.15,.5),F(.75,2.35,.4)],.2,d);cubuk(F(0,1.1,.45),F(0,-2.4,.45),.16,d);[kF(F(.32,.5-i*.85,.55),(.17,.17,.1),mat('#fff4e2',.4)) for i in range(4)];cubuk(F(-1.45,-2.35,.42),F(1.45,-2.35,.42),.18,d)
    for s in(-1,1):levha([(s*.55,-1.6),(s*1.25,-1.6),(s*1.25,-.8),(s*.55,-.8)],d,.35,.5,.05)
@ik('ipekesarp',0)
def _():
    m=mat('#e4475c',.25,.1,1.2,parla=1);n=mat('#c22f48',.28,.1,1.2,parla=1);halka(F(0,1.0,0),1.45,.6,m,K@Matrix.Diagonal((1.3,1,1)),48);kF(F(-.2,-.35,.55),(.75,.6,.5),n)
    for s,u,k in((-1,2.6,m),(1,2.2,n)):levha([(-.2+s*.1,-.4),(-.2+s*1.0,-.55),(s*1.55,-u-.1),(s*.35,-u)],k,.1,.4,.12);[kF(F(-.05+s*(.55+.14*i),-1.0-i*.42,.45),(.13,.13,.05),mat('#ffd65e',.3)) for i in range(4)]
@ik('ipekelbise',0)
def _():
    m=mat('#8a6cd9',.24,.08,1.2,parla=1);d=mat('#6c4fc0',.26,.08,1.2,parla=1);levha([(-.95,.35),(.95,.35),(2.35,-2.5),(-2.35,-2.5)],m,-.45,.45,.25);levha([(-.95,.3),(.95,.3),(1.05,1.7),(.6,2.5),(.35,1.8),(-.35,1.8),(-.6,2.5),(-1.05,1.7)],m,-.35,.4,.15)
    for i in range(5):x=-1.6+i*.8;cubuk(F(x*.4,.2,.45),F(x*1.1,-2.4,.5),.13,d)
    cubuk(F(-1.0,.35,.42),F(1.0,.35,.42),.22,mat('#ffc83d',.3,.03,parla=.9));kF(F(0,.35,.65),(.28,.28,.15),mat('#ffe08a',.2,parla=1));[kF(F(-2.1+i*.6,-2.45,.5),(.32,.25,.12),mat('#fff',.5)) for i in range(8)]
@ik('ipekhali',0)
def _():
    m=mat('#a8243c',.45,.1,2,kab=.1,parla=.6);w=mat('#fff0d8',.6);g=mat('#ffc83d',.35,.04,parla=.7);t=mat('#1f8f8d',.45,.06,parla=.5);levha([(-2.0,-2.4),(2.0,-2.4),(2.0,2.4),(-2.0,2.4)],m,-.15,.15,.08)
    for x0,y0,k in((1.75,2.12,g),(1.42,1.78,t)):
        for s in(-1,1):cubuk(F(s*x0,-y0,.18),F(s*x0,y0,.18),.09,k);cubuk(F(-x0,s*y0,.18),F(x0,s*y0,.18),.09,k)
    levha([(0,1.4),(1.05,0),(0,-1.4),(-1.05,0)],g,.1,.26,.05);levha([(0,.95),(.7,0),(0,-.95),(-.7,0)],t,.2,.33,.04);kF(F(0,0,.35),(.3,.3,.08),w)
    for s in(-1,1):
        for u in(-1,1):kF(F(s*1.0,u*1.3,.2),(.24,.24,.08),w)
        [cubuk(F(-1.9+i*.42,s*2.4,0),F(-1.9+i*.42,s*2.85,0),.08,w) for i in range(10)]
# ---- simgeler: fırın, reçel, içecek ----
def kurabiyeI(k,ust):
    z=tabak(2.9)
    for x,y,a in((-1.35,.35,0),(1.35,.35,0),(0,-1.2,0),(0,.6,.75)):c=P(x,y,z+.35+a);kure(c,(1.2,1.2,.5),mat(k,.75,.12,2.5,kab=.4),alt=4);ust(c+Z*.45)
ik('findikkurabiye',-1.2)(lambda:kurabiyeI('#d79a50',lambda c:[kure(c+Vector((cos(i*2.1)*.5,sin(i*2.1)*.5,-.02)),(.27,.27,.25),PAR('#9a5a28')) for i in range(3)]))
ik('acibadem',-1.2)(lambda:kurabiyeI('#f0d29c',lambda c:kureP(c,(.32,.55,.2),mat('#b87238',.55,.1))))
@ik('incirkek',-1.1)
def _():
    z=tabak(2.9);m=mat('#c98a4a',.85,.12,3,kab=.5);kutu((-1.55,-1.55,z),(1.55,1.55,z+1.4),m,.18);kutu((-1.58,-1.58,z+1.2),(1.58,1.58,z+1.55),mat('#a8642f',.7,.1),.15);serp(12,1.3,z+1.6,['#fff3dc'],.1)
    for x,y in((-.75,-.75),(.75,-.75),(-.75,.75),(.75,.75)):torna([(.62,0),(.62,.16),(.02,.2)],PAR('#6b3a78'),(x,y,z+1.52),20);torna([(.46,.17),(.02,.26)],mat('#e58a6a',.5,.1),(x,y,z+1.52),20)
ik('ayvarecel',-2.0,1.05)(lambda:kavanoz('#e8842c','#d8344a',lambda p:(torna([(.03,-.45),(.4,-.2),(.38,.15),(.12,.42)],PAR('#ffd02e'),p,18),yap(p+Z*.35,p+Z*.5+YAN*.38,.12,yes()))))
@ik('ayvatatli',-1.1)
def _():
    z=tabak(3.0)
    for x,y in((-1.35,.2),(1.35,.2),(0,-1.3)):
        c=P(x,y,z);torna([(.5,0),(1.15,.35),(1.25,.75),(1.0,1.0),(.5,.7),(.02,.65)],mat('#d8432a',.18,.08,1.5,parla=1),c,36);kure(c+Z*1.0,(.58,.58,.42),mat('#fffaf2',.45,.02));kure(c+Z*1.4,(.2,.14,.2),mat('#a8662f',.6))
    [kure(P(.2+i*.32,1.7+.1*(i%2),z+.15),(.12,.12,.12),mat('#4a1f1f',.4),alt=1) for i in range(4)]
ik('ayvasuyu',-2.2)(lambda:bardak('#f0b838',lambda h:(limonD(P(1.2,.7,h+.2),.85,'#f5c92e'),pipet('#e4572e'))))
ik('dutsurup',-2.2)(lambda:bardak('#6a2050',lambda h:([kure(P(.8+.32*(i%3),.75,h+.2+.3*(i//3)),.27,PAR(['#4a1f3f','#73305f'][i%2])) for i in range(6)],pipet('#8a5bd0'))))
ik('dutpekmez',-2.45)(lambda:sise('#3a1430','#8a5a34',lambda p:[kureP(p+YAN*(.2*(i%3)-.2)+Z*(.28-.24*(i//3)),(.17,.1,.17),PAR('#73305f')) for i in range(8)]))
ik('bademsutu',-2.45)(lambda:sise('#fff6e6','#4f9e3a',lambda p:kureP(p,(.28,.12,.45),mat('#a8662f',.6))))
@ik('dutkurusu',-1.2)
def _():
    torna([(1.4,0),(2.5,1.1),(2.6,1.35),(2.4,1.35),(.02,1.0)],mat('#8a5bd0',.3,.05,parla=.7),n=56)
    for i in range(46):r=2.1*math.sqrt(random.random());a=random.uniform(0,6.28);kure((cos(a)*r,sin(a)*r,1.45+(1-r/2.2)*.95*random.uniform(.7,1)),(.42,.28,.27),mat(random.choice(['#e8d5a8','#d9bf8a','#c9a66c']),.85,.1,4,kab=.5),Euler((0,0,a)))
@ik('cevizsucuk',0)
def _():
    cubuk(F(-2.6,2.35,0),F(2.6,2.35,0),.2,mat('#8a5a34',.8,.1))
    for x,n in((-1.6,8),(0,9),(1.6,7)):
        cubuk(F(x,2.4,.1),F(x,1.7,.1),.06,mat('#f0e2c4'))
        for i in range(n):kF(F(x+.05*(-1)**i,1.5-i*.5,.1),(.52,.36,.5),mat(['#7a2f2a','#6b2624','#8a3a30'][i%3],.3,.1,2,kab=.15,parla=.7))
@ik('bademezme',-1.2)
def _():
    z=tabak(2.9)
    for x,y,a,k in((-1.3,.4,0,'#fff3d6'),(1.3,.4,0,'#ffdbe4'),(0,-1.1,0,'#e2f0cf'),(0,.35,1.0,'#fff3d6')):c=P(x,y,z+.55+a);kutuP(c,(.95,.75,.5),mat(k,.7,.05,2,kab=.1),.25);kureP(c+Z*.55,(.28,.5,.16),mat('#b87238',.55,.1),.5)
@ik('vanilyadondurma',-2.65,.9)
def _():
    torna([(1.3,0),(1.35,.15),(.35,.5),(.3,1.2),(1.2,1.8),(2.1,2.9),(2.2,3.05),(2.05,3.05),(.02,2.4)],CAM('#cfeaf2'),n=56)
    for x,y,z in((-1.0,.4,3.2),(1.0,.4,3.2),(0,-.2,4.3)):kure(P(x,y,z),1.12,mat('#fff0c0',.7,.06,3,kab=.3),alt=4);[kF(P(x+cos(i*2.4)*.7,y+.9,z+sin(i*2.4)*.6),.05,mat('#4b2715'),None,1) for i in range(6)]
    for q in(0,.35):boru([P(.7+q,-.2,4.2),P(1.15+q,-.4,5.2),P(1.25+q,-.4,5.7)],.11,mat('#4b2715',.35,parla=.7))
    yap(P(-.3,.6,5.2),P(-1.3,.8,5.7),.35,yes(),.08)
@ik('muhallebi',-1.6)
def _():
    torna([(1.1,0),(1.6,.3),(2.45,1.7),(2.5,1.95),(2.3,1.95),(.02,1.7)],mat('#6fc3bf',.28,.05,parla=.7),n=56);torna([(2.32,1.8),(2.2,2.0),(.02,2.08)],mat('#fffaf0',.45,.02))
    serp(34,1.5,2.1,['#a8602a','#8a4a1c'],.1);[boru([P(-1.3,.2+q,2.2),P(.1,.4+q,2.5),P(1.5,.1+q,2.3)],.1,mat('#4b2715',.35,parla=.7)) for q in(0,.35)]
    c=P(.2,-.9,2.25)
    for i in range(5):a=i*2*pi/5;kure(c+Vector((cos(a)*.5,sin(a)*.5,.05)),(.42,.24,.1),mat('#fff4c9',.6),Euler((0,-.2,a)),2)
    kure(c+Z*.15,.2,mat('#f2b632'),alt=2)
@ik('ekler',-1.2)
def _():
    z=tabak(3.0)
    for y,h,k in((1.05,0,'#5a2f18'),(-.95,0,'#ff9fbe'),(.05,1.05,'#5a2f18')):
        c=P(0,y,z+.5+h);kureP(c,(2.15,.72,.52),mat('#dba45c',.6,.1,2,kab=.2),0,None,4);kureP(c+Z*.1,(2.02,.74,.2),mat('#fff6df',.5));kureP(c+Z*.32,(1.95,.62,.32),mat(k,.18,.05,parla=1),0,None,4);[kureP(c+YAN*(-1.2+i*.6)+Z*.62,(.12,.12,.08),mat('#ffd65e' if k!='#ff9fbe' else '#fff',.4),0,None,1) for i in range(5)]
def pastaI(k1,k2,ust,fis=None):
    z=tabak(3.0);torna([(2.3,z),(2.35,z+.1),(2.35,z+2.1)],mat(k1,.7,.08,2,kab=.2),n=64);halka(Z*(z+1.05),2.34,.13,mat(k2,.4));krema(2.35,z+2.2,k2,18,.8)
    for i in range(8):a=i*2*pi/8;kure((cos(a)*1.75,sin(a)*1.75,z+2.65),(.4,.4,.36),mat(k2,.4,.03))
    ust(z+2.6)
ik('bademlipasta',-1.9,.93)(lambda:pastaI('#7a4a2a','#fff3dc',lambda z:([kure((cos(i*pi/4)*1.75,sin(i*pi/4)*1.75,z+.4),(.2,.32,.16),mat('#b87238',.55,.1),Euler((0,0,i*pi/4)),2) for i in range(8)],[kure((cos(i*2.4)*.32*math.sqrt(i),sin(i*2.4)*.32*math.sqrt(i),z+.05),(.32,.18,.07),mat('#f3dcb0',.7,.1),Euler((.2,.2,i)),2) for i in range(16)])))
ik('meyvelipasta',-1.9,.93)(lambda:pastaI('#ffe0b0','#fffaf2',lambda z:[kure((cos(i*2.4)*.36*math.sqrt(i),sin(i*2.4)*.36*math.sqrt(i),z+.3),(.4,.4,.42),PAR(['#d12c45','#ff9a56','#8a5bd0','#e5263f','#6cbb48'][i%5])) for i in range(19)]))
@ik('dugunpasta',-3.0,.72)
def _():
    z=tabak(3.4);w=mat('#fffaf4',.45,.02);n=mat('#ffd3de',.5,.03)
    for r,z0,h in((2.8,z,1.7),(2.0,z+1.7,1.6),(1.25,z+3.3,1.4)):
        torna([(r,z0),(r,z0+h-.12),(r-.15,z0+h),(.02,z0+h)],w,n=64);halka(Z*(z0+.12),r+.02,.14,n);k=int(r*8)
        for i in range(k):a=i*2*pi/k;kure((cos(a)*(r+.03),sin(a)*(r+.03),z0+h-.35-.18*abs(sin(i*pi/2))),.13,n,alt=1)
    for i in range(11):a=-2.0+i*.33;r=2.75-i*.16;zz=z+1.7+i*.33;gulcuk((cos(a)*min(2.45,r),sin(a)*min(2.45,r),zz),.36,['#e4475c','#ff8fa8','#fff0f3'][i%3])
    for i in range(5):a=-1.5+i*.4;gulcuk((cos(a)*2.95,sin(a)*2.95,z+.3),.36,['#e4475c','#ff8fa8'][i%2])
    kalpM(P(0,0,z+5.7),.95,mat('#e4344f',.2,.04,parla=1),.25);cubuk(P(0,0,z+4.6),P(0,0,z+5.2),.08,ALT())
# ---- seviye hatıraları ----
from susler import sus
@sus('s_tavus',1,150,150)
def _():
    """çimden ve çiçekten tavus kuşu"""
    kaide(2.6,1.1);C=['#ff8fa8','#ffc83d','#8a5bd0','#5fc0e8','#fff'];o=P(0,-.5,2.2)
    for h in range(4):
        n=9+h*2;r=2.2+h*1.15
        for i in range(n):
            a=-1.35+2.7*i/(n-1);p=o+YAN*sin(a)*r+Z*cos(a)*r*.98-ON*h*.12;kure(p,(.62,.62,.62),yes(),alt=2);cicek(p+ON*.45,.42,C[(h+i%2)%5])
    for i in range(13):a=-1.35+2.7*i/12;p=o+YAN*sin(a)*6.6+Z*cos(a)*6.5-ON*.5;kure(p,.42,mat('#1f8f96',.4,.05,parla=.6),alt=2);kure(p+ON*.3,.2,mat('#ffc83d',.3),alt=2)
    m=mat('#1f7fa8',.35,.08,parla=.8);kureP(P(0,.6,2.4),(1.15,1.2,1.35),m,0,None,4);boru([P(0,.9,3.2),P(0,1.15,4.0),P(0,1.1,4.9)],.45,m);h=P(0,1.2,5.3);kure(h,.68,m,alt=4)
    silindir(h+ON*.5-Z*.05,h+ON*1.15-Z*.2,.2,mat('#ffb52e',.4),.03);[kure(h+YAN*s*.32+ON*.52+Z*.12,.13,mat('#1d1512',.1,parla=1),alt=2) for s in(-1,1)]
    for i in(-1,0,1):q=h+Z*1.25+YAN*i*.42;cubuk(h+Z*.55,q,.05,ALT());kure(q,.16,ALT(),alt=2)
    cevreCicek(3.1,14)
@sus('s_anit',1,150,190)
def _():
    """final hatırası: gül halkalı kaide üstünde altın kalp"""
    kaide(3.6,.9);n0=len(S.objects);kaide(2.6,1.0);kaydir(n0,Z*.9);w=mat('#fbf3e2',.45,.04,parla=.5)
    torna([(1.3,1.9),(1.05,2.3),(.9,4.6),(1.2,5.0),(1.45,5.2),(1.45,5.5),(.02,5.5)],w,n=40,yivli=0);halka(Z*2.25,1.08,.12,ALT());halka(Z*4.75,1.05,.12,ALT())
    n1=len(S.objects);kalpM(P(0,0,7.9),2.35,mat('#ffbf2b'),.6);altin(n1);kF(P(-.95,.8,9.0),(.35,.6,.08),mat('#fff',.2,0,isik=.6),(0,0,-.5),2)
    for i in range(22):t=i/21;a=t*4*pi;gulcuk((cos(a)*1.15,sin(a)*1.15,2.4+t*2.5),.3,['#e4475c','#ff8fa8','#fff0f3'][i%3])
    for s in(-1,1):
        c=P(s*2.6,.6,1.95);kureP(c+Z*.35,(.55,.38,.36),mat('#ffffff',.6,.03));kure(c+Z*.75+YAN*-s*.4,.26,mat('#ffffff',.6),alt=3);kureP(c+Z*.35+YAN*s*.6,(.4,.2,.12),mat('#eef2f5',.6));kure(c+Z*.72-YAN*s*.68,(.1,.1,.07),mat('#ffb52e'),alt=1)
    kalpM(P(0,2.62,1.4),.42,mat('#e4344f',.25,.04,parla=1),.1);cevreCicek(4.1,20)
