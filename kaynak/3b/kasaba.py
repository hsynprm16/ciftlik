# İş kasabası: maden, usta atölyesi, restoran, pansiyon ve iş bürosu (ks_); maden kayaları, iç mekânlar, simgeler
from temel import *
from ikonlar import ik,F,kF,kutF,levha,PAR,CAM,tabak,parilti,serp,K
from susler import kP,tahta,KOYU,BE,KIR,ALT,kalpM,bayrak,yildizM,gulcuk
from tarla import yes,yap
from dukkanlar import bitki,tente,simge
from koy import taban,cati,ucgen,pen,kapiD,govde,yigin,cuval,CAMI,moloz,yabani
from esyalar import karo,parke
DIK=lambda:yonM()@Matrix.Rotation(pi/2,3,'X')
DEM=lambda k='#6f7b84':mat(k,.35,.06,parla=.8)
TS=lambda *k:mat(random.choice(k or('#9a948c','#87817a','#aca69d')),.85,.12,kab=.35)
CEV={'komur':('#2c2d33','#474a54',0),'bakir':('#c8693a','#e89058',0),'demir':('#8d99a6','#b9c5cf',0),'gumus':('#c9d6de','#f2f7fa',0),'altinc':('#f0ae22','#ffd75e',.1),'ametist':('#8c4fd6','#b98cf2',.35),'zumrut':('#1fa866','#63dba0',.35),'yakut':('#d81f45','#ff6b86',.35),'elmas':('#9fe3f5','#e6fbff',.45)}
TAKI=('ametist','zumrut','yakut','elmas')
def kristal(p,y,r,h,m):
    """altıgen kristal: y yönünde uzar"""
    y=Vector(y).normalized();torna([(r*.82,0),(r,h*.18),(r*.94,h*.7),(.02,h)],m,p,6,y.to_track_quat('Z','Y').to_matrix())
def tasM(p,r,m,n=1):
    o=kure(p,r,m,Euler((random.uniform(0,3),random.uniform(0,3),random.uniform(0,3))),1)
    for q in o.data.polygons:q.use_smooth=False
    return o
def cevherK(k,s=1,o=Vector((0,0,0))):
    a,b,i=CEV[k];M=lambda c:mat(c,.12 if k in TAKI else .32,.1,parla=1,isik=i)
    if k in TAKI:
        for x,y,h,r,e in((0,0,2.7,.62,0),(-.85,.25,1.9,.48,-.45),(.85,.2,2.05,.5,.42),(-.35,.75,1.35,.4,-.2),(.45,.8,1.25,.38,.3),(1.35,-.1,1.2,.34,.8),(-1.4,0,1.1,.32,-.8)):kristal(o+P(x*s,y*s,0),YAN*e+Z+ON*.12*(1 if y>.5 else 0),r*s,h*s,M(b if h<1.5 else a))
    else:
        for x,y,z,r in((0,0,.8,1.05),(-1.05,.3,.5,.75),(1.05,.25,.55,.8),(-.3,.95,.4,.62),(.6,.95,.35,.5),(0,.1,1.6,.6),(-1.6,-.1,.3,.45),(1.65,0,.3,.42)):tasM(o+P(x*s,y*s,z*s),(r*s,r*s*.9,r*s*.82),M(random.choice([a,a,b])))
# ---- karakterler: 8-12 çalışanlar, 13-15 ünlü misafirler (komsular.YZ içinde) ----
# ---- binalar ----
def bina_(ad,w,h,ox,oy):return model('ks_'+ad,w,h,ox,oy,kar=1)
def yazi(t,p,boy,m):
    cu=bpy.data.curves.new('y','FONT');cu.body=t;cu.size=boy;cu.align_x='CENTER';cu.align_y='CENTER';cu.extrude=.05;cu.offset=.02;cu.materials.append(m);o=bpy.data.objects.new('y',cu);S.collection.objects.link(o);o.matrix_world=Matrix.Translation(p)@DIK().to_4x4();return o
def tabelaA(x,y,z,g,h,k,ik_=None,s=.3):
    kP(x-g,x+g,y,y+.3,z,z+h,tahta('#8a5a2e'),.1);kP(x-g+.22,x+g-.22,y+.25,y+.42,z+.22,z+h-.22,mat(k,.6,.05),.08)
    if ik_:e=KAR[1];KAR[1]=0;simge(ik_,P(x,y+.75,z+h/2),s);KAR[1]=e
def dag(H):
    random.seed(7);taban(11.5,6.0,7.6,'#cbbd9f' if H else '#aba288')
    for x,y,z,r,q in((0,-3.2,3.4,6.4,1),(-6.6,-2.4,2.0,4.6,1),(6.6,-2.4,2.2,4.8,1),(-3.4,-3.6,7.0,4.4,1),(3.6,-3.4,6.4,4.5,1),(.4,-4,9.6,3.6,1),(-9.4,-1.4,1.0,2.7,1),(9.5,-1.3,1.0,2.8,1)):
        o=tasM(P(x,y,z),(r,r*.72,r*.86),TS('#8f8a84','#9b958d','#837e79'));o.modifiers.new('s','SUBSURF').levels=1;t=o.modifiers.new('r','BEVEL');t.width=.2
        for _ in range(9):a=random.uniform(0,6.28);b=random.uniform(.1,1.2);tasM(P(x,y,z)+Vector((cos(a)*cos(b)*r*.86,sin(a)*cos(b)*r*.7,sin(b)*r*.8)),(random.uniform(.8,1.7),)*3,TS())
    for x,y,z in((-6.8,1.4,4.6),(6.9,1.6,5.0),(-3.6,.2,10),(3.9,.4,9.5)):[kure(P(x+random.uniform(-1.2,1.2),y+random.uniform(-.4,.4),z+random.uniform(-.2,.3)),(.8,.7,.45),yes(),alt=2) for _ in range(6)]
    # giriş
    kP(-3.1,3.1,1.0,3.5,0,6.6,mat('#1b1717',1,0),.4);A=lambda:tahta('#8a5a34','#7a4d2b','#96663c')
    for x in(-3.3,3.3):kP(x-.5,x+.5,2.9,3.9,0,6.8,A(),.12);kP(x-.42,x+.42,1.6,2.4,0,6.4,A(),.1)
    kP(-4.3,4.3,2.8,4.0,6.6,7.7,A(),.14)
    for s in(-1,1):cubuk(P(s*3.1,3.5,4.9),P(s*1.7,3.5,6.6),.26,A())
    if H:
        [kP(-1.25+q,-1.05+q,2.6,8.6,.3,.5,DEM(),.04) for q in(0,2.3)];[kP(-1.9,1.9,3.2+i*.95,3.65+i*.95,.14,.32,A(),.05) for i in range(6)]
        # araba
        for x in(-1.0,1.0):[silindir(P(x-.12*(1 if x>0 else -1),y,.85),P(x+.16*(1 if x>0 else -1),y,.85),.55,DEM('#4d565d')) for y in(5.4,7.0)]
        me=bpy.data.meshes.new('a');v=[P(a*x,6.2+b*y,z) for z,a,b in((1.1,1.1,1.0),(2.9,1.55,1.5)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))];me.from_pydata(v,[],[(0,3,2,1)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)]);koy(me,Matrix(),mat('#c0503a',.5,.12,kab=.15)).modifiers.new('s','SOLIDIFY').thickness=.16;[cubuk(P(a*1.55,6.2+b*1.5,2.95),P(c*1.55,6.2+d*1.5,2.95),.13,DEM('#4d565d')) for a,b,c,d in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))]
        for i,k in enumerate(('altinc','ametist','bakir','zumrut')):cevherK(k,.42,P(-.8+i*.55,6.1+(i%2)*.6,2.55))
        for x in(-4.4,4.4):cubuk(P(x,3.9,4.6),P(x,4.6,4.9),.1,DEM('#4d565d'));kP(x-.4,x+.4,4.3,5.0,3.3,4.6,mat('#ffcf62',.3,isik=1.1),.12);kP(x-.5,x+.5,4.2,5.1,4.55,4.8,DEM('#4d565d'),.08)
        tabelaA(0,3.9,7.9,3.0,2.0,'#fff0d0');[cubuk(P(s*.95,4.4,8.3),P(-s*.75,4.4,9.5),.13,tahta('#a86c3a')) for s in(-1,1)];[boru([P(s*-1.35,4.5,8.95),P(s*-.75,4.5,9.55),P(s*-.1,4.5,9.6)],.16,DEM()) for s in(-1,1)]
        cevherK('ametist',.75,P(-7.8,4.6,.2));cevherK('zumrut',.62,P(8.0,4.4,.2));bitki(-5.6,5.4,.85);yigin(6.0,6.0)
    else:
        for z,r in((1.6,.16),(3.2,-.2),(4.8,.1)):kutuP(P(0,4.1,z),(3.6,.14,.42),tahta('#8a6a48','#7a5c3e'),.06,0,(0,r,0))
        moloz([(-3,5.6),(2.6,5.8),(0,5),(5.6,5.4),(-6,5.6)]);yabani([(-8,5),(7.6,5),(-3,6.6),(4,6.4)],44)
bina_('maden0',300,270,150,190)(lambda:dag(0));bina_('maden1',300,270,150,190)(lambda:dag(1))
@bina_('arsa',250,150,125,85)
def _():
    taban(9.5,4.0,5.2,'#b9a97f');yabani([(-7,-2),(6,-2),(-4,2),(7,3),(-8,3)],46);moloz([(-5,0),(4,2)])
    for x in(-8.4,-4.2,4.2,8.4):cubuk(P(x,-3,0),P(x,-3,2.0),.16,tahta());
    for z in(.8,1.6):cubuk(P(-8.4,-3,z),P(8.4,-3,z),.09,tahta())
    for x in(-2.2,2.2):cubuk(P(x,1.4,0),P(x,1.4,4.6),.2,tahta('#a86c3a'))
    kP(-3.4,3.4,1.5,1.85,2.4,5.6,tahta('#c98a48'),.12);kP(-3.0,3.0,1.8,1.95,2.8,5.2,mat('#fff3dc',.7),.05);yazi('BOŞ',P(0,2.05,4.5),1.15,mat('#a8323e',.5));yazi('ARSA',P(0,2.05,3.45),1.15,mat('#a8323e',.5));yigin(5.6,1.4);cuval(-6.6,1.2)
    [kP(x-1,x+1,3.0,3.9,.1+i*.45,.5+i*.45,mat('#b8573c',.85,.12,kab=.2),.06) for i in range(2) for x in(-1.6+i*.5,.6+i*.5)]
@bina_('atolye',330,290,165,205)
def _():
    W,D,Y=9.0,4.2,7.0;taban(W+3.2,D+1.4,D+5.6,'#cdbfa6')
    # taş duvar
    kP(-W,W,-D,D,0,Y,mat('#7d766d',.9,.1),.1)
    for z in range(6):
        x=-W-(z%2)*.8
        while x<W:g=random.uniform(1.3,2.1);a,b=max(-W-.1,x),min(W+.1,x+g);b-a>.4 and kP(a+.05,b-.05,D-.1,D+.22,z*1.17+.05,z*1.17+1.12,TS('#a39b90','#948c82','#b3aba0','#88807a'),.14);x+=g
    ucgen(W-.05,D,Y-.1,3.6,mat('#6a4a34',.8,.1));cati(W+.8,D+1.4,Y,3.9,['#3e5566','#4a6376','#35495a'],6,17)
    # büyük ocak ağzı
    kP(-6.9,-1.3,D,D+.6,0,5.8,mat('#5b544d',.9,.12,kab=.3),.12);kP(-6.0,-2.2,D+.2,D+.75,.3,4.7,mat('#1d1613',1),.5);[kure(P(-4.1+random.uniform(-1.4,1.4),D+.8,.7+random.uniform(0,.5)),(.42,.3,.34),mat(random.choice(['#ff7a1f','#ffb52e','#ff4a1a']),.5,isik=1.6),alt=2) for _ in range(16)];[kristal(P(-4.1+x,D+.7,1.0),Z+YAN*x*.12,.38,h,mat('#ff9a2e',.4,isik=1.7)) for x,h in((-1.0,1.7),(-.3,2.5),(.5,2.1),(1.1,1.4))]
    kapiD(2.0,D+.2,.2,1.3,4.6,'#8a3b2a',2);pen(6.2,D+.2,2.4,1.2,2.6,'#8a3b2a',2)
    # baca
    kP(-7.6,-4.6,-2.6,.4,Y+.5,15.4,mat('#8a6f63',.9,.12,kab=.35),.12);kP(-7.9,-4.3,-2.9,.7,15.2,15.9,TS('#6d655c'),.12);kP(-7.1,-5.1,-2.1,-.1,15.8,16.0,mat('#3a2c26',.9),.05)
    # örs, çekiç, su fıçısı, alet rafı
    silindir(P(-.4,D+3.6,0),P(-.4,D+3.6,1.5),1.0,tahta('#8a5a34'));kP(-1.6,.8,D+3.1,D+4.1,1.5,1.95,DEM('#59636b'),.12);kP(-.9,.1,D+3.3,D+3.9,1.95,2.4,DEM('#59636b'),.08);kP(-1.7,1.0,D+3.0,D+4.2,2.4,3.05,DEM('#7f8b94'),.14);kristal(P(.9,D+3.6,2.72),YAN,.42,1.4,DEM('#7f8b94'));cubuk(P(-1.0,D+3.8,3.35),P(1.0,D+3.4,3.5),.13,tahta('#c98a48'));kutuP(P(-1.2,D+3.85,3.4),(.32,.62,.36),DEM('#4b545b'),.08)
    torna([(1.0,0),(1.2,.9),(1.0,2.0)],tahta('#a86c3a'),P(4.6,D+3.3,0),24);[halka(P(4.6,D+3.3,z),1.14,.09,DEM('#4d565d')) for z in(.45,1.5)];silindir(P(4.6,D+3.3,1.85),P(4.6,D+3.3,1.92),.92,mat('#4bbcd8',.06,parla=1))
    kP(7.4,10.6,D+2.0,D+2.3,.4,4.2,tahta('#a86c3a'),.08);[cubuk(P(7.9+i*.8,D+2.5,1.0),P(7.9+i*.8,D+2.5,3.1),.1,tahta('#dba968')) for i in range(4)];[kutuP(P(7.9+i*.8,D+2.55,3.2),(.3,.14,.32),DEM(),.05) for i in range(4)];cevherK('komur',.8,P(-8.8,D+3.0,.1))
    # dişli tabela
    c=P(2.0,D+1.0,8.1);silindir(c-ON*.2,c+ON*.25,1.55,ALT());[kutuP(c+YAN*cos(a)*1.65+Z*sin(a)*1.65,(.34,.22,.34),ALT(),.05,0,(0,-a,0)) for a in[i*pi/4 for i in range(8)]];silindir(c+ON*.2,c+ON*.34,1.1,mat('#8a3b2a',.6));cubuk(c+ON*.45-Z*.6-YAN*.5,c+ON*.45+Z*.45+YAN*.4,.12,tahta('#dba968'));kutuP(c+ON*.5+Z*.5+YAN*.42,(.5,.16,.27),DEM(),.05,0,(0,.7,0));bitki(9.4,D+4.4,.9)
@bina_('restoran',350,340,172,250)
def _():
    W,D,Y=10,4.4,7.6;taban(W+3.6,D+1.2,D+7.2,'#e3d2b2');d=mat('#fff1dc',.8,.05,kab=.1);kP(-W-.2,W+.2,-D-.2,D+.2,0,.7,mat('#17635f',.7,.08),.12);kP(-W,W,-D,D,.6,Y,d,.06)
    kP(-W-.2,W+.2,-D-.2,D+.35,Y-.1,Y+.5,mat('#17635f',.6,.05),.08);kP(-W+.5,W-.5,-D,D-.2,Y+.4,13.2,mat('#fff1dc',.8,.05,kab=.1),.06)
    kP(-W-.1,W+.1,-D-.4,D+.2,13.1,13.8,mat('#17635f',.6,.05),.1);cati(W+.3,D+.7,13.7,3.0,['#c8424f','#b83645','#d9525c'],5,18);ucgen(W-.6,D-.1,13.6,2.8,d)
    # vitrin camları ve kapı
    for x in(-6.3,6.3):
        kP(x-2.7,x+2.7,D,D+.25,1.5,6.1,mat('#17635f',.5),.08);kP(x-2.35,x+2.35,D+.15,D+.35,1.85,5.8,CAMI(),.04);[kP(x+q-.07,x+q+.07,D+.2,D+.42,1.8,5.8,mat('#17635f',.5),.02) for q in(-.8,.8)];kP(x-2.7,x+2.7,D+.2,D+1.0,.8,1.5,tahta('#8a5a2e'),.08)
        for i in range(9):q=P(x-2.3+i*.57,D+.6,1.7);kure(q,.36,yes(),alt=2);i%2==0 and gulcuk(q+Z*.3+ON*.12,.26,['#d8344a','#ff8fa8','#fff0f0'][i//2%3])
    kapiD(0,D,.6,1.8,4.9,'#a8323e',2);kP(-3,3,D,D+2.2,0,.35,mat('#d9ccb8',.8),.08);kP(-1.6,1.6,D+2.1,D+4.4,.18,.26,KIR('#c23344'),.03)
    tente(-9.6,9.6,D+.1,7.4,'#d8344a',14,2.6)
    for x in(-7,-3.5,0,3.5,7):pen(x,D-.2,9.0,.85,2.9,'#17635f',2)
    # tabela: kapaklı tabak
    c=P(0,D+.9,8.35);kP(-3.4,3.4,D+.3,D+.7,7.5,9.0,mat('#17635f',.5),.1)
    kP(-3.1,3.1,D+.6,D+.8,7.7,8.8,mat('#ffe6b0',.4,isik=.15),.05);yazi('RESTORAN',P(0,D+.9,8.25),1.0,mat('#a8323e',.5));torna([(1.7,0),(1.75,.12),(1.3,.2),(1.25,.5),(.95,1.1),(.3,1.4),(.05,1.42)],DEM('#d5dde2'),P(0,D+1.2,16.6),32);kure(P(0,D+1.2,18.2),.24,ALT());silindir(P(0,D+1.2,15.6),P(0,D+1.2,16.6),.2,ALT())
    # dış masalar
    for x,k in((-7.4,'#fff'),(7.4,'#fff')):
        y=D+4.6;silindir(P(x,y,0),P(x,y,1.7),.18,DEM('#3f474d'));silindir(P(x,y,1.7),P(x,y,1.9),1.55,mat('#fffaf0',.6));silindir(P(x,y,1.9),P(x,y,1.94),1.0,KIR());torna([(.2,0),(.26,.5),(.16,.7)],CAM('#8fd3ea'),P(x,y,1.95),16);gulcuk(P(x,y,2.8),.26,'#ff8fa8')
        for s in(-1,1):kP(x+s*2.3-.55,x+s*2.3+.55,y-.5,y+.5,.95,1.12,tahta('#c98a48'),.05);[cubuk(P(x+s*2.3+a,y+b,0),P(x+s*2.3+a,y+b,1),.08,DEM('#3f474d')) for a in(-.42,.42) for b in(-.4,.4)];kP(x+s*2.8-.08,x+s*2.8+.08,y-.5,y+.5,1.0,2.5,tahta('#c98a48'),.05)
    for x in(-3.2,3.2):bitki(x,D+2.9,1.1)
    bayrak(P(-9.6,D+.6,13.2),P(9.6,D+.6,13.2),['#ffc32e','#17938f','#ff8fb0','#fff6ea'],18,.34,.8)
@bina_('pansiyon',330,390,162,300)
def _():
    W,D=8.8,4.4;taban(W+3.6,D+1.2,D+6.4,'#dccba6');R=['#fbd9c8','#cfe6ea','#fdeab8']
    for i in range(3):
        z=.6+i*5.6;kP(-W+i*.25,W-i*.25,-D,D-i*.15,z,z+5.6,mat(R[i],.8,.05,kab=.12),.06);kP(-W-.25,W+.25,-D-.2,D+.3,z+5.35,z+5.85,BE(),.1)
        if i:
            for x in(-5.4,0,5.4):
                pen(x,D-.1,z+1.5,1.0,2.9,['','#d8707a','#3f8fa0'][i],2)
                if i==1 or x==0:kP(x-1.9,x+1.9,D-.1,D+1.6,z+.1,z+.4,BE(),.08);[cubuk(P(x-1.75+q*.58,D+1.5,z+.4),P(x-1.75+q*.58,D+1.5,z+1.6),.07,DEM('#4b545b')) for q in range(7)];cubuk(P(x-1.85,D+1.5,z+1.65),P(x+1.85,D+1.5,z+1.65),.11,DEM('#4b545b'));[cubuk(P(x+s*1.8,D+.1,z+1.65),P(x+s*1.8,D+1.5,z+1.65),.09,DEM('#4b545b')) for s in(-1,1)]
    kP(-W-.2,W+.2,-D-.2,D+.2,0,.7,mat('#b9a58c',.85,.12,kab=.3),.12);cati(W+.6,D+1.2,17.3,4.2,['#6f7fb0','#6272a4','#7d8cbd'],6,16);ucgen(W-.6,D-.3,17.2,3.9,mat('#fdeab8',.8))
    kP(-1.7,1.7,D-.4,D+1.7,17.6,20.4,mat('#fff6ea',.7),.08);pen(0,D+1.7,18.1,.8,1.7,'#3f8fa0',1);cati(2.1,1.5,20.3,1.5,['#6f7fb0','#6272a4'],3,5,0,0,D+.7)
    kapiD(0,D,.6,1.7,4.2,'#3f8fa0',2);[pen(x,D,2.0,1.1,2.6,'#3f8fa0',2) for x in(-5.4,5.4)];kP(-3.2,3.2,D+.2,D+3.2,5.0,5.3,BE(),.08);[silindir(P(s*2.9,D+2.9,.2),P(s*2.9,D+2.9,5.0),.24,BE()) for s in(-1,1)];tente(-3.2,3.2,D+3.0,5.4,'#3f8fa0',7,.8)
    [kP(-2.6+i*.3,2.6-i*.3,D,D+3.4-i*.8,i*.22,(i+1)*.22,mat('#d8ccb6',.8,.08),.06) for i in range(3)]
    # anahtar tabela
    cubuk(P(W-.1,D+.2,8.6),P(W+2.6,D+.2,8.6),.13,DEM('#4b545b'));kP(W+.4,W+2.6,D,D+.35,5.7,8.2,mat('#3f8fa0',.5),.12);halka(P(W+1.5,D+.5,7.5),.38,.12,ALT(),DIK());cubuk(P(W+1.5,D+.5,7.1),P(W+1.5,D+.5,6.1),.11,ALT());[cubuk(P(W+1.5,D+.5,z),P(W+1.95,D+.5,z),.1,ALT()) for z in(6.15,6.5)]
    # bavullar, bisiklet park, çiçek
    for x,k,h in((-4.7,'#c0503a',1.7),(-6.3,'#e0a92e',1.3)):kP(x-.75,x+.75,D+3.0,D+3.7,.15,.15+h,mat(k,.6,.08),.12);[kP(x+q-.09,x+q+.09,D+2.95,D+3.76,.12,.2+h,mat(KOYU,.6),.03) for q in(-.4,.4)];halka(P(x,D+3.35,.2+h),.25,.07,mat(KOYU),DIK(),16,0,pi)
    for x in(-3.9,3.9,7.4):bitki(x,D+4.3 if x!=7.4 else D+3.0,1.0)
    for s in(-1,1):cubuk(P(s*2.5,D+3.3,5.0),P(s*2.5,D+3.3,4.5),.05,mat(KOYU));kure(P(s*2.5,D+3.3,4.2),.34,mat('#ffe2a0',.3,isik=.9))
@bina_('buro',300,240,148,165)
def _():
    W,D,Y=7.6,3.8,5.8;taban(W+3.6,D+1.2,D+5.2,'#d2b98c');d=mat('#a86c3a',.8,.1);kP(-W,W,-D,D,0,Y,d,.08)
    [kP(-W-.1,W+.1,D-.05,D+.2,.1+i*.82,.86+i*.82,tahta('#b87a45','#a86c3a','#c68a53'),.06) for i in range(7)];ucgen(W-.05,D,Y-.1,3.2,tahta('#b87a45'));cati(W+.8,D+1.4,Y,3.4,['#4f9a5b','#448a50','#5bab67'],5,15)
    kapiD(-.2,D+.15,.2,1.25,4.2,'#e0a92e',2);pen(-4.6,D+.15,2.1,1.1,2.4,'#fff6ea',2)
    # ilan panosu
    kP(2.4,7.0,D+.2,D+.5,1.4,5.0,tahta('#8a5a2e'),.1);kP(2.7,6.7,D+.45,D+.55,1.7,4.7,mat('#d9b27a',.9,.08),.04)
    for x,z,k,r in((3.4,3.7,'#fff',.1),(4.7,3.8,'#ffe9a8',-.08),(5.9,3.6,'#fff',.06),(3.7,2.4,'#d5eef2',-.1),(5.1,2.4,'#fff',.08),(6.1,2.3,'#ffd5dc',-.05)):kutuP(P(x,D+.62,z),(.5,.03,.56),mat(k,.8,.02),.02,0,(0,r,0));kure(P(x,D+.7,z+.42),.1,KIR(),alt=2)
    # çatıda baret ve aletler
    c=P(-.2,D+1.6,8.6);torna([(2.05,-.1),(2.1,.05),(1.5,.18),(1.42,.6),(1.0,1.25),(.1,1.5)],mat('#ffc32e',.35,.03,parla=.8),c,36);kP(-.45,.05,D+.3,D+3.0,8.75,10.2,mat('#ffd75e',.35),.2);silindir(P(-.2,D+3.0,9.5),P(-.2,D+3.25,9.5),.42,mat('#fffbe0',.2,isik=1.2));kP(-1.2,.8,D+.6,D+2.4,7.6,8.55,tahta('#8a5a2e'),.08)
    # bank, askıda aletler, termos
    kP(-7.2,-2.6,D+2.8,D+3.7,1.0,1.2,tahta('#c98a48'),.06);[kP(x-.12,x+.12,D+2.9,D+3.6,0,1.0,tahta(KOYU),.05) for x in(-6.8,-3.0)];kP(-7.2,-2.6,D+2.7,D+2.85,1.5,2.5,tahta('#c98a48'),.06)
    torna([(1.1,0),(1.15,.1),(1.1,.25),(.75,.3),(.7,.65),(.1,.8)],mat('#d8344a',.4,parla=.7),P(-3.6,D+3.2,1.2),24);cubuk(P(-6.2,D+3.9,.2),P(-5.4,D+2.9,3.6),.1,tahta('#dba968'));kutuP(P(-6.25,D+3.95,.4),(.5,.12,.55),DEM(),.06)
    torna([(.8,0),(.95,1.4),(.85,1.5)],DEM('#8fa0aa'),P(8.4,D+2.6,0),24);[cubuk(P(8.4+x,D+2.6,.5),P(8.4+x*2.2,D+2.6+y,4.0+h),.1,tahta('#dba968')) for x,y,h in((-.3,0,0),(.05,.2,.5),(.35,-.1,.2))];kutuP(P(7.7,D+2.6,4.1),(.5,.12,.4),DEM(),.05);kutuP(P(8.5,D+2.9,4.7),(.55,.1,.2),DEM(),.05);bitki(-8.8,D+3.4,1.0);cuval(4.2,D+3.0)
# ---- maden: kaya blokları (92 x 64 taban), dört derinlik ----
TEMA=(('#a9825a','#8d6a47','#c29b70'),('#7f93a8','#6a7e94','#9db1c4'),('#7b6a9e','#66578a','#9686b8'),('#6a4640','#543631','#86594f'))
def zeminT(t):
    a,b,c=TEMA[t];kP(-4.7,4.7,-6.5,6.5,-.4,0,mat(b,.95,.12,.7,kab=.4),.03)
    for _ in range(16):q=P(random.uniform(-4.2,4.2),random.uniform(-5.8,5.8),0);kure(q,(random.uniform(.3,.8),random.uniform(.2,.6),.1),mat(random.choice([a,b]),.95,.1,kab=.3),alt=2)
    if t==3:[boru([P(x,y,.02),P(x+1.2,y+.9,.02),P(x+1.6,y+2.2,.02)],.09,mat('#ff7a1f',.5,isik=1.3)) for x,y in((-3,-3),(1,1.5))]
for _t in range(4):
    @model(f'ks_z{_t}',96,72,48,36)
    def _(t=_t):ZEMIN[0]=0;random.seed(40+t);zeminT(t)
def blok(t,cins):
    a,b,c=TEMA[t];random.seed(t*10+len(cins)+ord(cins[0]))
    if cins=='toprak':
        kP(-4.3,4.3,-5.9,5.9,0,2.9,mat(a,.95,.14,.9,kab=.5),.9)
        for _ in range(34):x,y=random.uniform(-3.6,3.6),random.uniform(-5.2,5.4);kure(P(x,y,2.9),(random.uniform(.4,1.1),random.uniform(.4,.9),random.uniform(.15,.4)),mat(random.choice([a,b,c]),.95,.12,kab=.4),alt=2)
        for _ in range(12):kure(P(random.uniform(-3.8,3.8),5.8,random.uniform(.4,2.3)),(random.uniform(.3,.8),.25,random.uniform(.25,.5)),mat(random.choice([a,b]),.95,.12,kab=.4),alt=2)
    else:
        k=('#9b9790','#857f79','#b2ada5') if cins=='tas' else('#5a5d68','#484b56','#6d717e')
        if t==1:k=tuple('#%02x%02x%02x'%tuple(min(255,int(int(q[i:i+2],16)*.8+w*.2)) for i,w in((1,120),(3,190),(5,240))) for q in k)
        if t==2:k=tuple('#%02x%02x%02x'%tuple(min(255,int(int(q[i:i+2],16)*.78+w*.22)) for i,w in((1,150),(3,90),(5,220))) for q in k)
        if t==3:k=tuple('#%02x%02x%02x'%tuple(min(255,int(int(q[i:i+2],16)*.8+w*.2)) for i,w in((1,190),(3,70),(5,40))) for q in k)
        h=3.6 if cins=='tas' else 4.2;kP(-3.9,3.9,-5.4,5.4,0,h*.7,mat(k[1],.9,.1),.6)
        L=[(-2.3,-3,2.4),(2.0,-3.2,2.5),(0,-.6,2.7),(-2.6,1.2,2.2),(2.6,1.0,2.3),(-1.4,3.8,2.1),(1.6,3.9,2.2),(3.2,3.4,1.5),(-3.3,3.6,1.5)]
        for x,y,r in L:o=tasM(P(x,y,h*.45),(r,r*1.02,h*.72),mat(random.choice(k),.85,.13,kab=.3));m=o.modifiers.new('b','BEVEL');m.width=.16;m.segments=2
        for _ in range(9):tasM(P(random.uniform(-3.8,3.8),5.4+random.uniform(-.3,.4),.3),(random.uniform(.3,.7),)*3,mat(random.choice(k),.85,.13,kab=.3))
        if cins=='kaya':[tasM(P(x,y,h*.95),(.5,.5,.35),mat(c,.5,.1)) for x,y in((-1.8,-2.4),(1.4,-1.6),(-.6,2.2))]
for _t in range(4):
    for _c in('toprak','tas','kaya'):model(f'ks_{_c}{_t}',100,116,50,72)(lambda t=_t,c=_c:(ZEMIN.__setitem__(0,0),blok(t,c)))
@model('ks_merdiven',96,100,48,56)
def _():
    ZEMIN[0]=0;silindir(P(0,0,.02),P(0,0,.06),3.6,mat('#0d0a0c',1));[tasM(P(cos(a)*3.7,sin(a)*3.7,.3),(.8,.8,.6),TS()) for a in[i*2*pi/15 for i in range(15)]]
    for s in(-1,1):cubuk(P(s*1.1,1.2,-.5),P(s*1.1,-1.7,5.2),.2,tahta('#c98a48'))
    for i in range(6):t=(i+.6)/6.3;cubuk(P(-1.1,1.2-2.9*t,-.5+5.7*t),P(1.1,1.2-2.9*t,-.5+5.7*t),.16,tahta('#dba968'))
@model('ks_sandik',80,80,40,50)
def _():ZEMIN[0]=0;sandik()
def sandik(ac=0):
    kP(-2.3,2.3,-1.4,1.4,0,1.8,tahta('#a86c3a'),.12);cokgen([(cos(pi*i/12)*1.45,1.8+sin(pi*i/12)*1.2) for i in range(13)],'x',-2.3,2.3,tahta('#b87a45'),.05).matrix_world=yonM().to_4x4()
    for x in(-1.7,1.7):kP(x-.22,x+.22,-1.45,1.5,0,1.85,ALT(),.05);[kP(x-.22,x+.22,cos(a)*1.5-.25,cos(a)*1.5+.25,1.75+sin(a)*1.22-.1,1.8+sin(a)*1.25+.1,ALT(),.04) for a in[pi*i/9 for i in range(10)]]
    kP(-.45,.45,1.35,1.62,1.2,2.2,ALT(),.08);kure(P(0,1.66,1.7),.14,mat('#3b2a1a'))
@model('ks_mesale',50,100,25,85)
def _():ZEMIN[0]=0;cubuk(P(0,0,2.6),P(0,.5,5.0),.2,tahta('#8a5a34'));halka(P(0,.45,4.7),.36,.09,DEM());[kristal(P(x,.5,5.0),Z+YAN*x*.3,r,h,mat(k,.4,isik=1.8)) for x,r,h,k in((0,.55,2.0,'#ff9a2e'),(-.25,.35,1.3,'#ffd24a'),(.28,.35,1.4,'#ff6a1f'))]
@model('ks_mduvar',620,190,310,150)
def _():
    ZEMIN[0]=0;random.seed(3);kP(-30,30,-2.6,-1.4,0,14,mat('#4d463f',1,.1),.1)
    for z in range(5):
        for x in range(22):
            X=-30+x*2.85+(z%2)*1.3
            if abs(X)<4.2 and z<3:continue
            tasM(P(X,-1.2+random.uniform(-.3,.3),1.2+z*2.8),(random.uniform(1.5,2.1),1.2,random.uniform(1.4,1.9)),TS('#7d766d','#6d665f','#8d867c'))
    A=lambda:tahta('#8a5a34','#7a4d2b');kP(-3.6,3.6,-1.4,-.6,0,7.6,mat('#241c18',1),.2)
    for x in(-4.0,4.0):kP(x-.6,x+.6,-.9,.4,0,8.2,A(),.12)
    kP(-5.4,5.4,-1.0,.5,8.0,9.2,A(),.14);[cubuk(P(s*3.7,-.1,6.0),P(s*2.0,-.1,8.0),.3,A()) for s in(-1,1)]
    for x in(-19,19):
        kP(x-.6,x+.6,-.9,.4,0,12.6,A(),.12)
    kP(-29,29,-.8,.5,12.2,13.4,A(),.14)
    for x,k in((-12,'ametist'),(12.5,'zumrut'),(-24.5,'altinc'),(25,'yakut')):cevherK(k,1.0,P(x,.8,.2))
# ---- restoran içi ----
@model('ks_odarest',600,560,300,365)
def _():
    ZEMIN[0]=0;KAR[1]=0;W,D,Y=27,35,19;kP(-W,W,-D,D,-1,0,mat('#5b2f24'),.05);g=2*W/16;m=round(2*D/g*.62)
    for i in range(16):
        for j in range(m):kP(-W+i*g+.05,-W+(i+1)*g-.05,-D+j*2*D/m+.05,-D+(j+1)*2*D/m-.05,0,.12,mat('#f3e4cb' if(i+j)%2 else '#b5544a',.25,.06,parla=.7),.05)
    kP(-W-1,W+1,-D-1,-D,-1,Y,mat('#1f6b66',.85,.04,.6),.05);kP(-W,W,-D,-D+.3,0,7.2,mat('#8a5236',.6,.1,kab=.15),.05);kP(-W,W,-D,-D+.55,7.0,7.7,mat('#c98a48',.5,.1),.08);[kP(-W+i*3.6+.35,-W+(i+1)*3.6-.35,-D+.25,-D+.45,1.2,6.2,mat('#9c6040',.55,.1),.12) for i in range(15)]
    kP(-W-1,W+1,-D-1,-D+.7,Y-1.0,Y,mat('#c98a48',.5,.1),.12);[kP(s*W,s*(W+1),-D-1,D,-1,1.2,mat('#8a5236'),.1) for s in(-1,1)]
    # mutfak penceresi
    kP(-7.4,7.4,-D,-D+.7,8.0,16.4,mat('#c98a48',.5,.08),.15);kP(-6.7,6.7,-D+.2,-D+.75,8.7,15.8,mat('#ffdf9e',.5,.05,isik=.5),.05);kP(-7.8,7.8,-D,-D+2.2,7.6,8.4,mat('#e6d9c4',.3,parla=.7),.12)
    for x,k in((-5,'#d8344a'),(-1.8,'#8fa0aa'),(1.8,'#e0a92e')):torna([(.9,0),(1.1,.2),(1.1,1.4),(.95,1.5)],mat(k,.35,parla=.8),P(x,-D+1.2,8.4),24);torna([(1.1,1.5),(.7,1.8),(.1,1.9)],mat(k,.35,parla=.8),P(x,-D+1.2,8.4),24);kure(P(x,-D+1.2,10.5),.18,mat(KOYU))
    [silindir(P(-5.6+i*1.4,-D+1.0,14.6),P(-5.6+i*1.4,-D+1.0,13.0-i%2*.5),.09,DEM()) for i in range(9)];[silindir(P(-5.6+i*1.4,-D+1.0,12.9-i%2*.5),P(-5.6+i*1.4,-D+1.15,12.9-i%2*.5),.42,DEM('#b98a5a' if i%3 else '#8fa0aa')) for i in range(9)];cubuk(P(-6.4,-D+1.0,14.7),P(6.4,-D+1.0,14.7),.1,ALT());kF(P(4.6,-D+1.4,9.2),.6,ALT())
    for x in(-13,13):cubuk(P(x,-D+.4,12.6),P(x,-D+1.4,12.9),.12,ALT());torna([(.9,0),(.5,1.2)],mat('#ffe2a0',.3,isik=.9),P(x,-D+1.6,12.8),20)
def masa(k,ortu,san,o):
    kP(-.0,.0,0,0,0,0,mat(BEY)) if 0 else None
    for s in(-1,1):
        kP(s*4.2-1.1,s*4.2+1.1,-1.1,1.1,1.8,2.15,mat(san,.7,.08),.12);[cubuk(P(s*4.2+a,b,0),P(s*4.2+a,b,1.8),.15,tahta(k)) for a in(-.85,.85) for b in(-.85,.85)];kP(s*5.2-.16,s*5.2+.16,-1.1,1.1,2.1,5.0,mat(san,.7,.08),.12)
    torna([(1.5,0),(1.4,.25),(.35,.5),(.3,3.0)],tahta(k),n=24)
    silindir(Z*3.0,Z*3.3,2.45,tahta(k));torna([(3.05,2.15),(3.0,3.3),(2.9,3.42),(.02,3.44)],mat(ortu,.85,.05,2,kab=.15),yivli=.06);o()
def mum(p,r=.2):silindir(p,p+Z*.9,r,mat('#fff3dc',.6));kure(p+Z*1.15,(.13,.13,.26),mat('#ffb52e',.3,isik=1.6));torna([(.5,0),(.6,.12)],ALT(),p-Z*.05,20)
def tabakM(x,y):silindir(P(x,y,3.44),P(x,y,3.52),.85,mat('#ffffff',.25,parla=.8));silindir(P(x,y,3.5),P(x,y,3.56),.55,mat('#f0e6d8',.3))
@model('ks_masa_a',150,100,75,64)
def _():ZEMIN[0]=0;masa('#a86c3a','#e4475c','#c98a48',lambda:(tabakM(-1.6,.2),tabakM(1.6,.2),torna([(.3,0),(.42,.6),(.2,1.0)],mat('#fff',.3,parla=.7),P(0,-.4,3.44),18),[gulcuk(P(x,-.4+y,4.75),.3,k) for x,y,k in((-.25,0,'#ffd24a'),(.25,.1,'#fff'),(0,.3,'#ff8fa8'))]))
@model('ks_masa_b',150,100,75,64)
def _():ZEMIN[0]=0;masa('#4b2f22','#fffaf2','#17635f',lambda:(tabakM(-1.6,.2),tabakM(1.6,.2),mum(P(0,-.3,3.5)),mum(P(.75,-.7,3.5),.16),[kure(P(x,.9,3.5),(.16,.22,.05),KIR(),alt=2) for x in(-.4,.1,.6)]))
@model('ks_masa_c',150,100,75,64)
def _():ZEMIN[0]=0;masa('#e8d9c8','#f6b8c8','#fff0f3',lambda:(tabakM(-1.6,.2),tabakM(1.6,.2),torna([(.9,0),(.15,.1),(.12,.6),(1.0,.7)],mat('#fff',.3),P(0,-.3,3.44),24),torna([(.7,0),(.7,.55),(.6,.6)],mat('#ffd9e4',.6),P(0,-.3,4.12),24),kure(P(0,-.3,4.85),.2,KIR('#d8344a'))))
@model('ks_lamba_a',110,110,55,95)
def _():ZEMIN[0]=0;cubuk(Z*9.2,Z*5.6,.08,mat(KOYU));torna([(2.4,3.6),(1.7,4.9),(.5,5.6),(.1,5.7)],mat('#d9b565',.8,.15,3,kab=.7));kure(Z*3.7,.75,mat('#ffe9a8',.3,isik=1.5))
@model('ks_lamba_b',110,110,55,95)
def _():
    ZEMIN[0]=0;cubuk(Z*9.2,Z*4.4,.1,ALT());kure(Z*4.4,.5,ALT());halka(Z*4.2,2.6,.13,ALT())
    for i in range(6):a=i*pi/3+.3;p=Vector((cos(a)*2.6,sin(a)*2.6,4.2));cubuk(Z*4.4,p,.08,ALT());silindir(p,p+Z*.8,.17,BE());kure(p+Z*1.1,(.2,.2,.38),mat('#ffdf8a',.3,isik=1.8));kristal(p-Z*.05,-Z,.16,.7,CAM('#dff5fb'))
@model('ks_lamba_c',110,110,55,95)
def _():ZEMIN[0]=0;[(cubuk(P(x,0,9.2),P(x,0,z+1),.05,mat(KOYU)),kure(P(x,0,z),r,mat(k,.35,isik=1.0)),halka(P(x,0,z),r,.05,ALT())) for x,z,r,k in((-1.9,4.6,.95,'#ff9fb6'),(0,3.2,1.15,'#ffd66a'),(1.9,5.0,.9,'#8fdcec'))]
@model('ks_kose_a',150,150,75,110)
def _():
    ZEMIN[0]=0;k=mat('#2a1a18',.15,.05,parla=1);kP(-4.2,4.2,-1.5,1.0,2.4,3.6,k,.15);kP(-4.2,4.2,-1.6,-.4,3.4,7.0,k,.15);kP(-3.7,3.7,.6,1.9,3.0,3.3,k,.08)
    for i in range(18):kP(-3.6+i*.4,-3.24+i*.4,.75,1.85,3.3,3.42,mat('#fffdf5',.3),.03);i%7 in(0,1,3,4,5) and kP(-3.36+i*.4,-3.12+i*.4,.75,1.4,3.42,3.58,mat('#1c1412',.3),.03)
    [cubuk(P(x,y,0),P(x,y,2.5),.2,k) for x in(-3.8,3.8) for y in(-1.2,1.5)];kP(-1.3,1.3,-.38,-.2,4.4,6.0,mat('#fff',.8),.03);kP(-1.4,1.4,2.7,4.0,1.5,1.8,KIR('#b5324a'),.1);[cubuk(P(x,y,0),P(x,y,1.5),.13,k) for x in(-1.1,1.1) for y in(2.9,3.8)];mum(P(-3.2,-1.0,7.0));torna([(.35,0),(.45,.5),(.25,.9)],mat('#8fd3ea',.2),P(3.0,-1.0,7.0),18);[gulcuk(P(3.0+x,-1.0,8.2+y),.32,q) for x,y,q in((-.3,0,'#d8344a'),(.3,.1,'#ff8fa8'),(0,.4,'#fff'))]
@model('ks_kose_b',150,150,75,110)
def _():
    ZEMIN[0]=0;kP(-3.8,3.8,-1.5,1.5,0,2.4,tahta('#7a4a30'),.12);kP(-3.6,3.6,-1.4,1.4,2.4,6.6,mat('#7fd0e8',.05,.05,parla=1,isik=.35),.1);kP(-3.8,3.8,-1.5,1.5,6.5,7.1,tahta('#7a4a30'),.12);[kP(x-.12,x+.12,1.3,1.55,2.4,6.6,ALT(),.03) for x in(-3.7,3.7)]
    for x,z,k,s in((-2.0,5.2,'#ff8a3a',1),(.8,4.2,'#ffd24a',-1),(2.2,5.5,'#ff6b86',1),(-1.0,3.5,'#fff',-1)):kureP(P(x,1.5,z),(.6,.12,.4),mat(k,.3,isik=.3));kutuP(P(x-.75*s,1.5,z),(.25,.06,.3),mat(k,.3,isik=.3),.04);kure(P(x+.3*s,1.62,z+.08),.07,mat('#222'),alt=2)
    [boru([P(x,1.45,2.5),P(x+.25,1.5,3.3),P(x-.1,1.5,4.2+random.random())],.12,yes()) for x in(-3.0,-2.6,1.6,3.0)];[kure(P(-3.2+i*.5,1.45,2.6),(.3,.1,.2),TS(),alt=2) for i in range(13)];[kure(P(.2,1.5,4.9+i*.45),.1,mat('#fff',.1,isik=.5),alt=2) for i in range(3)]
@model('ks_kose_c',150,170,75,130)
def _():
    ZEMIN[0]=0;torna([(3.6,0),(3.8,.3),(3.8,1.1),(3.4,1.2),(3.3,.7),(.1,.7)],mat('#e9e1d3',.6,.06),n=40);silindir(Z*.7,Z*.95,3.35,mat('#4bbcd8',.06,.1,parla=1));torna([(.6,.7),(.4,2.6),(1.9,3.0),(2.0,3.25),(.1,3.2)],mat('#e9e1d3',.6,.06),n=32);silindir(Z*3.2,Z*3.3,1.75,mat('#4bbcd8',.06,parla=1));torna([(.3,3.2),(.25,4.6),(.9,4.9),(.1,4.95)],mat('#e9e1d3',.6,.06),n=24)
    for i in range(10):a=i*2*pi/10;boru([Vector((0,0,5.2)),Vector((cos(a)*.9,sin(a)*.9,5.5)),Vector((cos(a)*1.8,sin(a)*1.8,3.3))],.07,mat('#d9f3fa',.05,parla=1,isik=.3))
    for i in range(20):a=i*2*pi/20;kure((cos(a)*3.7,sin(a)*3.7,1.2),.5,yes(),alt=2);i%2 and gulcuk((cos(a)*3.8,sin(a)*3.8,1.6),.36,random.choice(['#ff8fa8','#fff','#ffd24a']))
def cerc(x,z,g,h,k,f):kP(x-g-.35,x+g+.35,0,.3,z-h-.35,z+h+.35,ALT(),.1);kP(x-g,x+g,.2,.38,z-h,z+h,mat(k,.8,.05),.03);f(P(x,.45,z))
@model('ks_tablo_a',150,90,75,80)
def _():ZEMIN[0]=0;cerc(-4.3,4,2.0,2.4,'#cfe9f4',lambda p:(kutuP(p-Z*1.4,(2.0,.04,1.0),mat('#7cbf4e',.8)),kure(p+Z*.9+YAN*.8,.5,mat('#ffd24a',.5))));cerc(1.6,4.4,2.6,1.7,'#fff0dc',lambda p:[kure(p+YAN*a-Z*.5,(.6,.12,.6),mat(k,.6)) for a,k in((-1,'#d8344a'),(0,'#ffb02e'),(1,'#7cbf4e'))]);cerc(6.2,4,1.2,1.4,'#ffd9e2',lambda p:kalpM(p,.7,KIR(),.05))
@model('ks_tablo_b',150,90,75,80)
def _():
    ZEMIN[0]=0;c=P(0,.3,4.2);silindir(P(0,0,4.2),P(0,.3,4.2),3.4,tahta('#7a4a30'));silindir(c,c+ON*.1,2.9,mat('#fff6e2',.6));halka(c+ON*.1,3.1,.22,ALT(),DIK());[kutuP(c+ON*.2+YAN*sin(a)*2.4+Z*cos(a)*2.4,(.1,.05,.3),mat(KOYU),.02,0,(0,a,0)) for a in[i*pi/6 for i in range(12)]];cubuk(c+ON*.25,c+ON*.25+YAN*1.1+Z*1.0,.14,mat('#1b2a33'));cubuk(c+ON*.25,c+ON*.25-YAN*.5+Z*1.9,.1,mat('#1b2a33'));kure(c+ON*.3,.24,ALT())
    for s in(-1,1):cubuk(P(s*5.6,.3,2.2),P(s*5.6,.3,6.2),.18,DEM('#cfd8dc'));kureP(P(s*5.6,.35,6.4),(.65,.16,.9),DEM('#cfd8dc')) if s>0 else [cubuk(P(-5.6+q,.3,5.6),P(-5.6+q,.3,7.2),.11,DEM('#cfd8dc')) for q in(-.45,0,.45)]
@model('ks_tablo_c',150,90,75,80)
def _():
    ZEMIN[0]=0
    for x in(-4.8,0,4.8):kP(x-1.9,x+1.9,0,1.1,2.4,2.8,tahta('#c98a48'),.08);[torna([(.4,0),(.55,.7),(.5,.8)],mat(k,.7),P(x+q,.6,2.8),18) or cali(P(x+q,.6,4.0),(.65,.5,.75),18) for q,k in((-1.0,'#fff'),(1.0,'#ff9fb6'))];[gulcuk(P(x+q,1.1,4.3+r),.28,k) for q,r,k in((-1.2,0,'#ff8fa8'),(-.7,.4,'#fff'),(.8,.1,'#ffd24a'),(1.3,.4,'#c9a6f5'))]
def tezgah(k,ust,f):kP(-7.4,7.4,-1.6,1.6,0,4.0,mat(k,.6,.08),.12);[kP(-7+i*2.36+.12,-7+(i+1)*2.36-.12,1.55,1.75,.5,3.5,mat(k,.5,.12),.12) for i in range(6)];kP(-7.8,7.8,-1.9,2.0,3.9,4.4,mat(ust,.2,.08,parla=.8),.1);f()
@model('ks_bar_a',200,130,100,90)
def _():ZEMIN[0]=0;tezgah('#a86c3a','#dba968',lambda:([torna([(.9,0),(1.0,.15)],mat('#fff',.3),P(x,.2,4.4),24) for x in(-5,-2)],[kure(P(-5+a*.6,.2+b,4.8),(.42,.36,.3),mat('#d9964a',.7,.1,3,kab=.3)) for a,b in((-.6,0),(.6,0),(0,.4),(0,-.4))],[kure(P(-2+a*.6,.2+b,4.8),(.36,.36,.36),mat('#d8344a',.4)) for a,b in((-.6,0),(.6,0),(0,.4))],torna([(.9,0),(1.1,1.4),(.6,2.0),(.5,2.4)],mat('#c8703f',.7,.1),P(1.6,-.2,4.4),24),bitki_(5.4)))
def bitki_(x):n0=len(S.objects);bitki(x,0,.9);kaydir(n0,Z*4.4)
@model('ks_bar_b',200,130,100,90)
def _():ZEMIN[0]=0;tezgah('#17635f','#f3efe6',lambda:(kP(-6.4,-2.4,-1.2,1.0,4.4,7.2,DEM('#d5dde2'),.25),kP(-6.0,-2.8,.9,1.2,5.4,6.6,mat('#22292e',.3),.1),[cubuk(P(x,1.2,5.4),P(x,1.6,4.9),.14,DEM('#59636b')) for x in(-5.2,-3.6)],[torna([(.3,0),(.42,.55)],mat('#fff',.3),P(x,1.5,4.4),16) for x in(-5.2,-3.6)],[torna([(.35,0),(.38,1.3),(.15,1.8),(.15,2.3)],mat(k,.1,parla=1),P(0+i*.95,-.6,4.4),18) for i,k in enumerate(('#2f7d4a','#7a1f36','#e0b04a','#2f7d4a'))],torna([(1.3,0),(.2,.15),(.18,.7),(1.2,.8)],mat('#fff',.3),P(5.4,.2,4.4),24),torna([(.95,0),(.95,.9),(.85,1)],mat('#6b3a26',.6),P(5.4,.2,5.2),24),kure(P(5.4,.2,6.35),.22,KIR())))
@model('ks_bar_c',200,130,100,90)
def _():ZEMIN[0]=0;tezgah('#ffd3de','#ffffff',lambda:(kP(-6.8,1.2,-1.4,1.2,4.4,7.4,mat('#dff4fa',.05,parla=1,isik=.2),.15),kP(-7,1.4,-1.5,1.3,7.3,7.6,ALT(),.08),[torna([(.8,0),(.8,.7),(.72,.8)],mat(k,.6),P(-5.6+i*1.9,1.25,4.9),22) or kure(P(-5.6+i*1.9,1.3,5.9),.2,KIR()) for i,k in enumerate(('#fff0c9','#ff9fb6','#8a4a2c','#c9e8b0'))],kP(3.4,6.4,-1,.9,4.4,6.4,mat('#ff8fb0',.4,parla=.7),.2),kP(3.7,6.1,.8,1.0,5.5,6.2,mat('#e8fbff',.3,isik=.4),.05)))
# ---- pansiyon içi: odalar 280x210 ----
def oda_(n):
    ZEMIN[0]=0;KAR[1]=0;W,D,Y=13.4,9.5,11.6;random.seed(60+n);dv=['#9b9184','#f2dcc2','#cfe3ea','#f3d3dc'][n];kP(-W,W,-D,D,-.8,0,mat('#6d472d'),.05)
    for j in range(9):
        x=-W-random.uniform(0,5);z=-D+j*2*D/9
        while x<W:g=random.uniform(5,8);a,b=max(-W,x),min(W,x+g);b-a>.4 and kP(a+.04,b-.04,z+.03,z+2*D/9-.03,0,.12,tahta(*(['#7d7264','#6e6457'] if n==0 else ['#c98d52','#be8149'] if n==1 else ['#d9b58a','#cfa97c'] if n==2 else ['#8a5a3c','#7d5034'])),.03);x+=g
    kP(-W-.6,W+.6,-D-.7,-D,-.8,Y,mat(dv,.9,.05,.6),.05);[kP(s*W,s*(W+.6),-D-.7,D,-.8,1.0,BE(),.08) for s in(-1,1)];kP(-W,W,-D,-D+.35,0,.8,BE(),.08);kP(-W-.6,W+.6,-D-.7,-D+.4,Y-.7,Y,BE(),.1)
    kP(3.2,8.8,-D,-D+.4,3.6,10,BE(),.1);kP(3.7,8.3,-D+.1,-D+.45,4.1,9.5,mat('#bfe9f7' if n else '#6f7d80',.3,.04,isik=.5 if n else 0),.03);kP(5.9,6.1,-D,-D+.5,4.1,9.5,BE(),.04);kP(3.7,8.3,-D,-D+.5,6.9,7.1,BE(),.04)
    if n==0:
        for z,r in((5.4,.2),(8,-.15)):kutuP(P(6,-D+.6,z),(3.4,.14,.36),tahta('#8a6a48'),.05,0,(0,r,0))
        cuval(-8,2);yigin(4,3);[kP(x-1.1,x+1.1,-3,-1,.1,2.0,tahta('#c98a48'),.08) for x in(-3.4,9)];return
    # yatak
    k=['','#c0503a','#3f8fa0','#a8436a'][n];x=-7.4;h=[0,4.0,5.2,6.6][n];kP(x-3.6,x+3.6,-D+.6,-D+1.1,0,h,tahta('#a86c3a') if n<3 else mat('#f6e6c8',.4,parla=.7),.2);kP(x-3.4,x+3.4,-D+1,2.0,.4,1.9,BE(),.15);kP(x-3.5,x+3.5,-3.6,2.2,1.2,2.4,mat(k,.85,.07,2,kab=.2),.3);kP(x-3.5,x+3.5,-4.4,-3.2,2.0,2.55,mat('#fff',.8),.2);[kureP(P(x+s*1.7,-6.4,2.5),(1.5,1.1,.55),mat('#ffffff',.85)) for s in(-1,1)];kP(x-3.6,x+3.6,2.0,2.4,0,1.9,tahta('#a86c3a') if n<3 else mat('#f6e6c8',.4,parla=.7),.12)
    if n==3:[cubuk(P(x+s*3.5,y,0),P(x+s*3.5,y,9.6),.16,ALT()) for s in(-1,1) for y in(-D+.9,2.2)];kP(x-3.7,x+3.7,-D+.7,2.5,9.4,9.8,mat('#d989ab',.8,.04),.1);[silindir(P(x+s*(3.4-i*.35),2.4,9.4),P(x+s*(3.5-i*.12),2.4,1.6),.26,mat('#fbe8ee',.8)) for s in(-1,1) for i in range(3)]
    # komodin, lamba
    kP(-2.6,-.4,-D+.8,-D+2.8,0,2.4,tahta('#8a5a34') if n<3 else mat('#f6e6c8',.4),.1);cubuk(P(-1.5,-D+1.8,2.4),P(-1.5,-D+1.8,3.8),.12,ALT());torna([(1.0,3.6),(.6,5.0)],mat('#ffe2a0',.3,isik=.9),P(-1.5,-D+1.8,0),20)
    silindir(P(3.6,3.2,.12),P(3.6,3.2,.2),[0,3.0,4.0,4.6][n],mat(['','#e0a92e','#f4f1e4','#fff0f3'][n],.95,.07,3,kab=.4));n>1 and silindir(P(3.6,3.2,.18),P(3.6,3.2,.25),[0,0,3.0,3.6][n],mat(k,.95,.07,3,kab=.4))
    if n>1:
        for s in(-1,1):[silindir(P(6+s*(3.2-i*.4),-D+.8,10.4),P(6+s*(3.3-i*.25),-D+.8,3.0),.3,mat(['','','#fff','#a8436a'][n],.85)) for i in range(4)]
        kP(9.2,12.6,-D+.8,-D+3.2,0,[0,0,5.6,7.4][n],tahta('#a86c3a') if n==2 else mat('#f6e6c8',.4),.15);[kP(9.4+q*1.55,10.85+q*1.55,-D+3.15,-D+3.35,.4,[0,0,5.2,7.0][n],tahta('#b87a45') if n==2 else mat('#fff6e2',.4),.1) for q in(0,1)];[kure(P(10.7+q*.4,-D+3.5,3),.14,ALT()) for q in(0,1)]
        cerc_=P(-7.4,-D+.3,8.2) if n==2 else P(1.2,-D+.3,8.0);kutuP(cerc_,(1.3,.15,1.0),ALT(),.08);kutuP(cerc_+ON*.14,(1.05,.08,.76),mat('#cfe9f4',.7),.03);kure(cerc_+ON*.25-Z*.2,(.4,.1,.4),mat('#7cbf4e'),alt=2)
    if n==3:cubuk(P(3.4,0,Y+1.4),P(3.4,0,9.8),.07,ALT());halka(P(3.4,0,9.6),1.5,.1,ALT());[kure(P(3.4+cos(a)*1.5,sin(a)*1.5,10),(.2,.2,.35),mat('#ffdf8a',.3,isik=1.6)) for a in[i*pi/3 for i in range(6)]];bitki(11.3,4.4,1.0)
for _n in range(4):model(f'ks_pn{_n}',290,240,145,165)(lambda n=_n:oda_(n))
@model('ks_catip',620,150,310,120)
def _():
    ZEMIN[0]=0;KAR[1]=0;kP(-29.5,29.5,-1,1,0,.9,BE(),.12);R=['#6f7fb0','#6272a4','#7d8cbd']
    for i in range(6):
        for j in range(30):q=.98;x=-28.6+j*1.97+(i%2)*.5;t=i/6;abs(x)<29-t*5 and kutuP(P(x,1.4-t*2,1.2+t*7.2),(q,.24,.92),mat(random.choice(R),.6,.1,.8,kab=.12),.1,0,(-.35,0,0))
    for x in(-14,0,14):kP(x-2.6,x+2.6,.6,2.4,1.6,6.0,mat('#fff6ea',.7),.1);kP(x-1.7,x+1.7,2.3,2.6,2.2,5.4,BE(),.08);kP(x-1.4,x+1.4,2.5,2.7,2.5,5.1,CAMI(),.03);kP(x-.08,x+.08,2.6,2.8,2.5,5.1,BE(),.02);[kutuP(P(x+s*1.7,2.0,6.9),(2.1,.9,.2),mat(R[0],.6,.1),.08,0,(0,s*.5,0)) for s in(-1,1)]
    kP(18,20.4,-1,.6,6,11,mat('#b8705a',.85,.12,kab=.3),.1);kP(17.7,20.7,-1.2,.8,10.8,11.4,BE(),.08)
@model('ks_lobi',600,250,300,170)
def _():
    ZEMIN[0]=0;KAR[1]=0;W,D,Y=27.6,10,12;kP(-W,W,-D,D,-.8,0,mat('#6d472d'),.05);n=20
    for i in range(n):
        for j in range(5):kP(-W+i*2*W/n+.05,-W+(i+1)*2*W/n-.05,-D+j*4+.05,-D+(j+1)*4-.05,0,.12,mat('#efe3cd' if(i+j)%2 else '#8fb5bd',.25,.06,parla=.7),.05)
    kP(-W-.6,W+.6,-D-.7,-D,-.8,Y,mat('#fdeab8',.9,.05,.6),.05);kP(-W,W,-D,-D+.3,0,4.6,mat('#3f8fa0',.7,.05),.05);kP(-W,W,-D,-D+.5,4.5,5.0,BE(),.08);kP(-W-.6,W+.6,-D-.7,-D+.4,Y-.7,Y,BE(),.1)
    kP(-3,3,-D,-D+.5,0,9.6,BE(),.1);kP(-2.5,2.5,-D+.3,-D+.6,.2,9.2,mat('#3f8fa0',.5),.1);[kP(x-.95,x+.95,-D+.55,-D+.72,4.4,8.6,CAMI(),.05) for x in(-1.25,1.25)];kP(-2.6,2.6,-D+.8,8.5,.13,.24,KIR('#b5324a'),.04)
    # resepsiyon
    kP(-19,-8,-3.4,-.8,0,4.2,tahta('#a86c3a'),.15);kP(-19.4,-7.6,-3.8,-.4,4.1,4.6,mat('#f3efe6',.2,parla=.8),.12);torna([(.8,0),(.75,.2),(.5,.6),(.1,.7)],ALT(),P(-10,-1.6,4.6),24);kure(P(-10,-1.6,5.4),.15,ALT());kP(-16.6,-14.2,-2.2,-1.0,4.6,4.8,mat('#fff'),.03);torna([(.4,0),(.55,.7),(.3,1.2)],mat('#8fd3ea',.2),P(-18,-2,4.6),18);[gulcuk(P(-18+x,-2,6.2+y),.4,k) for x,y,k in((-.4,0,'#ff8fa8'),(.4,.1,'#ffd24a'),(0,.5,'#fff'))]
    kP(-18.4,-8.6,-D,-D+.5,5.8,10.6,tahta('#8a5a34'),.1);[(kP(-17.6+i*1.75,-16.6+i*1.75,-D+.45,-D+.6,6.4+j*2.1,7.6+j*2.1,mat('#5b3a24'),.04),halka(P(-17.1+i*1.75,-D+.75,7.2+j*2.1),.2,.07,ALT(),DIK(),14),cubuk(P(-17.1+i*1.75,-D+.75,7.0+j*2.1),P(-17.1+i*1.75,-D+.75,6.5+j*2.1),.06,ALT())) for i in range(5) for j in range(2)]
    # koltuk köşesi
    kP(9,18,-7.6,-4.6,.4,2.4,mat('#d8707a',.85,.06,2,kab=.15),.4);kP(9,18,-8.6,-7.2,.4,5.2,mat('#d8707a',.85,.06,2,kab=.15),.4);[kP(x-.7,x+.7,-8.2,-4.4,.4,3.6,mat('#c65f6a',.85,.06,2),.4) for x in(8.7,18.3)];[kureP(P(x,-6.6,3.3),(1.1,.5,1.0),mat(k,.85)) for x,k in((10.8,'#ffe08a'),(16.2,'#8fdcec'))]
    silindir(P(13.5,-1.4,1.8),P(13.5,-1.4,2.1),2.2,tahta('#a86c3a'));cubuk(P(13.5,-1.4,0),P(13.5,-1.4,1.8),.3,tahta('#8a5a34'));torna([(.5,0),(.8,.6),(.6,1.2)],mat('#fff',.3,parla=.7),P(13.2,-1.4,2.1),20);bitki(22.6,-6,1.6);bitki(-24,-6,1.6)
    kP(23.4,25.6,-.6,1.2,.1,2.6,mat('#e0a92e',.6),.15);kP(21.6,23.2,.6,2.2,.1,2.0,mat('#c0503a',.6),.15)
# ---- simgeler ----
for _k in CEV:ik('cv_'+_k,-1.35,1.05)(lambda k=_k:cevherK(k,1.15))
def sapF(a,b,r=.24,k='#c98a48'):cubuk(F(*a),F(*b),r,tahta(k))
@ik('at_kazma',0)
def _():sapF((-1.6,-2.5),(1.0,1.5),.28);boru([F(-1.7,1.9,.1),F(-.2,2.5,.2),F(1.2,1.8,.2),F(2.3,.4,.2),F(2.5,-1.1,.1)],.36,DEM('#8fa0aa'));kF(F(1.05,1.6,.2),(.55,.55,.5),ALT())
@ik('at_fener',-2.6)
def _():torna([(1.5,0),(1.6,.3),(1.3,.6)],DEM('#c0503a'),n=30);torna([(1.15,.6),(1.4,1.5),(1.3,2.8),(1.0,3.2)],mat('#ffe08a',.1,parla=1,isik=.9),n=30);torna([(1.3,3.1),(1.4,3.4),(.7,4.0),(.4,4.4)],DEM('#c0503a'),n=30);[cubuk(P(cos(a)*1.5,sin(a)*1.5,.4),P(cos(a)*1.4,sin(a)*1.4,3.3),.1,DEM('#59636b')) for a in(.5,1.57,2.64,-.6,3.8)];halka(Z*4.3,1.1,.12,DEM('#59636b'),DIK(),24,0,pi)
@ik('at_sulama',-1.9,.84)
def _():torna([(1.5,0),(1.6,.2),(1.45,2.4),(1.3,2.5)],mat('#3fa0c8',.35,.05,parla=.8),n=36);[halka(Z*z,1.56,.09,ALT()) for z in(.5,2.0)];cubuk(P(1.3,0,.7),P(2.7,0,2.6),.24,mat('#3fa0c8',.35,parla=.8));silindir(P(2.6,0,2.45),P(3.0,0,3.0),.35,ALT(),.6);boru([P(-1.3,0,.7),P(-2.7,0,1.2),P(-2.5,0,2.9),P(-.9,0,2.9)],.2,ALT());[kure(P(3.1+i*.05,.3,2.0-i*.7),(.13,.13,.22),CAM('#8fdcec')) for i in range(3)]
@ik('at_orak',0)
def _():sapF((-1.3,-2.6),(-.7,-.6),.34,'#a8323e');boru([F(-.7,-.6),F(-1.3,1.2),F(.0,2.6),F(1.7,2.2),F(2.5,.5)],.3,DEM('#b9c5cf'));halka(F(-.72,-.7),.38,.12,ALT(),K@Matrix.Rotation(pi/2,3,'X'));[kF(F(x,y,.3),(.2,.42,.2),mat('#f2c040'),(0,0,a)) for x,y,a in((.6,-.4,.3),(1.1,-.9,-.2),(.4,-1.3,.1),(1.2,-1.8,.4))]
@ik('at_olta',0)
def _():cubuk(F(-2.4,-2.4),F(-1.1,-1.1),.3,mat('#a8323e',.5));cubuk(F(-1.2,-1.2),F(1.7,2.6),.14,ALT());silindir(F(-.9,-1.2,-.1),F(-.9,-1.2,.6),.62,DEM('#b9c5cf'));cubuk(F(1.7,2.6),F(1.9,-.2),.04,mat('#fff'));boru([F(1.9,-.2),F(1.95,-1.1),F(1.5,-1.4),F(1.3,-1.0)],.1,DEM());kF(F(1.9,.2),(.3,.42,.3),KIR())
@ik('at_terazi',-2.6)
def _():
    torna([(1.5,0),(1.4,.3),(.3,.6),(.2,4.3)],ALT(),n=30);cubuk(P(-2.2,0,3.7),P(2.2,0,4.1),.15,ALT());kure(Z*4.5,.32,ALT())
    for s,z in((-1,3.7),(1,4.1)):[cubuk(P(s*2.1,0,z),P(s*2.1+q,.2,z-1.9),.04,ALT()) for q in(-.8,.8)];torna([(.2,0),(.9,.2),(1.0,.45)],ALT(),P(s*2.1,.1,z-2.2),24)
    kure(P(-2.1,.2,1.9),(.5,.5,.4),KIR());cevherK('altinc',.32,P(2.1,.2,2.2))
@ik('at_tencere',-1.7)
def _():torna([(1.9,0),(2.1,.25),(2.1,2.0),(2.25,2.1)],mat('#c8693a',.25,.08,parla=1),n=40);torna([(2.2,2.1),(1.7,2.7),(.4,3.05),(.05,3.1)],mat('#d9824f',.25,.08,parla=1),n=40);kure(Z*3.35,.34,ALT());[boru([P(s*2.0,0,1.5),P(s*2.9,0,1.6),P(s*2.9,0,1.0),P(s*2.0,0,1.0)],.17,ALT()) for s in(-1,1)];kalpM(P(0,2.1,1.1),.6,ALT(),.08)
@ik('at_semaver',-3.0,.9)
def _():torna([(1.3,0),(1.2,.3),(.6,.6),(.7,1.0),(1.6,1.7),(1.8,2.8),(1.4,3.9),(.8,4.3),(.8,4.7)],ALT(),n=40);torna([(.7,4.7),(1.0,5.0),(1.05,5.6),(.6,6.0),(.1,6.2)],mat('#fff',.3,parla=.8),n=30);cubuk(P(0,1.7,1.9),P(0,2.4,1.8),.17,ALT());kP(-.3,.3,2.0,2.2,2.1,2.4,mat(KOYU),.05);[boru([P(s*1.6,0,2.3),P(s*2.5,0,2.6),P(s*2.4,0,3.5),P(s*1.4,0,3.6)],.15,mat(KOYU)) for s in(-1,1)];halka(Z*2.4,1.78,.07,mat('#c8693a',.3))
@ik('mc_bilezik',0)
def _():halka(F(0,0),1.9,.42,mat('#c8693a',.22,.06,parla=1),K,48);[kF(F(cos(a)*1.9,sin(a)*1.9,.42),(.24,.24,.2),mat('#8fdcec',.1,isik=.3)) for a in[i*pi/5 for i in range(10)]];parilti(F(1.0,1.9,.6))
@ik('mc_kolye',0)
def _():halka(F(0,.75),1.95,.2,DEM('#c9d3da'),K,48,pi*.68,pi*1.64);torna([(.02,-.9),(1.0,.2),(.7,.6),(.02,.65)],mat('#8c4fd6',.05,.05,parla=1,isik=.3),F(0,-1.6,.1),8,K@Matrix.Rotation(-pi/2,3,'X'));halka(F(0,-1.45,.1),1.0,.16,DEM('#e8eef2'),K);parilti(F(.5,-.9,.9))
@ik('mc_yuzuk',0)
def _():halka(F(0,-.8),1.7,.36,ALT(),K,48);torna([(.02,-1.2),(1.35,.3),(.95,.85),(.02,.9)],mat('#1fa866',.05,.05,parla=1,isik=.3),F(0,1.7),8,K@Matrix.Rotation(-pi/2,3,'X'));parilti(F(.6,2.3,1))
@ik('mc_tac',-1.6)
def _():
    torna([(2.25,0),(2.4,.15),(2.3,.35),(2.35,1.2),(2.42,1.35),(2.2,1.35),(2.15,.1)],ALT(),n=64);torna([(2.1,.2),(1.9,1.5),(1.2,2.0),(.02,2.15)],mat('#8a2a4e',.9,.05),n=48)
    for i in range(8):a=(i+.5)*pi/4;u=2.0 if i%2 else 1.45;d=Vector((cos(a),sin(a),0));torna([(.62,0),(.42,u*.45),(.14,u*.85),(.02,u)],ALT(),d*2.22+Z*1.25,24);kure(d*2.22+Z*(1.3+u),.27,mat('#e6fbff' if i%2 else '#d81f45',.05,parla=1,isik=.4))
    [kure(Vector((cos(a)*2.3,sin(a)*2.3,.55)),(.3,.3,.3),mat(k,.05,parla=1,isik=.4)) for a,k in((-.8,'#d81f45'),(-.2,'#9fe3f5'),(-1.4,'#1fa866'))]
@ik('maden',-1.7,.9)
def _():
    [tasM(P(x,y,z),(r,r*.9,r*.9),TS()) for x,y,z,r in((0,-.8,1.7,2.3),(-1.8,-.2,1,1.5),(1.8,-.2,1.1,1.6))];kP(-1.3,1.3,1.1,1.5,0,2.6,mat('#1b1717',1),.3);[kP(s*1.4-.25,s*1.4+.25,1.2,1.8,0,2.7,tahta('#a86c3a'),.08) for s in(-1,1)];kP(-1.9,1.9,1.2,1.85,2.6,3.1,tahta('#a86c3a'),.1);cevherK('ametist',.45,P(-2.1,1.7,0));cevherK('altinc',.45,P(2.1,1.7,0))
@ik('atolye',-1.6)
def _():silindir(Z*0,Z*1.1,1.4,tahta('#8a5a34'));kP(-1.3,1.3,-.6,.6,1.1,1.5,DEM('#59636b'),.1);kP(-1.9,1.5,-.8,.8,1.8,2.6,DEM('#7f8b94'),.14);kP(-.8,.8,-.5,.5,1.4,1.9,DEM('#59636b'),.08);kristal(P(1.4,0,2.2),YAN,.5,1.5,DEM('#7f8b94'));cubuk(P(-1.2,.6,3.0),P(1.4,.2,4.1),.18,tahta('#dba968'));kutuP(P(-1.4,.65,2.95),(.5,.6,.55),DEM('#4b545b'),.1,0,(0,-.4,0));[kF(P(-.2+x,.9,3.0+z),(.12,.12,.12),mat('#ffb52e',.4,isik=1.5)) for x,z in((.3,.6),(-.3,1.0),(.9,.2))]
@ik('restoran',-1.4)
def _():torna([(2.7,0),(2.8,.2),(2.5,.35),(.02,.35)],DEM('#e3eaee'),n=48);torna([(2.2,.35),(2.15,1.1),(1.6,2.2),(.7,2.8),(.05,2.95)],DEM('#d5dde2'),n=48);kure(Z*3.25,.36,ALT());halka(Z*.45,2.2,.13,ALT());parilti(P(-.9,1.6,2.0),.22);[kure(P(x,.0,3.9+i*.0),(.0001,)*3,BE()) for i,x in enumerate(())]
@ik('pansiyon',-1.7)
def _():kP(-2.6,2.6,-1.6,1.6,.3,1.2,tahta('#a86c3a'),.12);kP(-2.7,-2.2,-1.6,1.6,0,3.0,tahta('#a86c3a'),.15);kP(2.2,2.7,-1.6,1.6,0,1.9,tahta('#a86c3a'),.12);kP(-2.2,2.2,-1.4,1.4,1.1,1.8,BE(),.2);kP(-.8,2.25,-1.5,1.5,1.3,2.1,mat('#3f8fa0',.85,.07,2,kab=.2),.25);kureP(P(-1.5,0,2.1),(.65,1.1,.4),mat('#fff',.8));yildizM(P(1.4,.6,3.5),.55,ALT(),.12);kF(P(-.4,.6,3.9),(.28,.28,.1),ALT())
@ik('buro',-1.2)
def _():torna([(2.7,-.1),(2.8,.1),(2.0,.25),(1.95,.9),(1.4,2.0),(.1,2.4)],mat('#ffc32e',.3,.03,parla=.9),n=48);kP(-.4,.4,-1.9,2.0,.6,2.6,mat('#ffd75e',.3),.3);silindir(P(0,1.9,1.4),P(0,2.35,1.4),.65,DEM('#59636b'));silindir(P(0,2.3,1.4),P(0,2.45,1.4),.5,mat('#fffbe0',.2,isik=1.3))
@ik('enerji',0)
def _():levha([(.5,2.8),(-1.7,-.2),(-.2,-.2),(-.7,-2.8),(1.7,.5),(.2,.5)],mat('#ffc32e',.3,.04,parla=.9,isik=.2),-.35,.35,.15)
