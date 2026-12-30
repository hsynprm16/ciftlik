# Haritanın sağındaki dağ, her kademede beliren kristaller, vagon, takıcı dükkânı ve takı simgeleri
from temel import *
from binalar import bina
from ikonlar import ik,F,kF,CAM,parilti,K
from susler import kP,tahta,KOYU,BE,KIR,ALT,kalpM,gulcuk
from tarla import yes
from dukkanlar import bitki
from koy import taban,cati,ucgen,pen,kapiD,CAMI
from kasaba import DIK,DEM,TS,kristal,tasM,cevherK,tabelaA
A=lambda:tahta('#8a5a34','#7a4d2b','#96663c')
def kaya(c,r,m,n=2,ez=.86):
    """büyük, köşeli dağ kayası"""
    o=kure(c,(r,r*.74,r*ez),m,Euler((random.uniform(-.3,.3),random.uniform(-.3,.3),random.uniform(0,6))),n)
    o.data=o.data.copy() # hazır ağ bütün taşlarda ortaktır, bozulmasın
    for v in o.data.vertices:v.co*=1+random.uniform(-.09,.09)
    for q in o.data.polygons:q.use_smooth=False
    return o
@model('dag',680,690,340,600,kar=1)
def _():
    random.seed(11);taban(30,9,13,'#b9b08f');G=('#8f8a84','#9b958d','#837e79')
    # gövde: arkadan öne alçalan kayalar; tepesi karlı
    B=[(0,-9,40,9),(-6,-8.5,32,11),(7,-8.5,31,11),(0,-7,26,13),(-14,-7,22,12),(14.5,-7,21,12),(-6,-5,17,13),(7,-5,16,13),(-21,-5,11,11),(21.5,-5,11,11),(-13,-3,8,11.5),(13.5,-3,8,11.5),(-26,-2.5,4,7),(26.5,-2.5,4,7.5),(0,-3.4,14,9.5)]
    for x,y,z,r in B:
        kaya(P(x,y,z),r,TS(*G))
        for _ in range(8):a=random.uniform(0,6.28);b=random.uniform(0,1.1);q=random.uniform(1.3,3.0);tasM(P(x,y,z)+Vector((cos(a)*cos(b)*r*.82,sin(a)*cos(b)*r*.6,sin(b)*r*.72)),(q,q*.9,q*.85),TS())
    k=mat('#f6fbff',.7,.03,3,kab=.15)
    for x,y,z,r in((0,-9.2,42.6,8.6),(-6,-9.2,35.4,10.2),(7,-9.2,34.2,10.2),(.2,-5.2,43.2,3.4),(-4.4,-4.6,39.6,3.0),(5,-4.6,38.6,3.0)):kaya(P(x,y,z),r,k)
    # çam ve çalılar
    for x,y,z in((-22,5,0),(-26,4,0),(21,6,0),(25.5,4.5,0),(-19,5.4,15),(19.5,5.4,14.5),(-12.5,3.6,26),(13.5,3.6,24)):
        s=random.uniform(.85,1.15) if z==0 else .62;cubuk(P(x,y,z),P(x,y,z+1.6*s),.35*s,tahta('#6d4a2c'))
        for i,(r,h) in enumerate(((2.5,3.2),(2.0,2.9),(1.4,2.6))):torna([(r*s,0),(r*.55*s,h*.45*s),(.05,h*s)],mat(['#2f7f46','#37904f','#43a05a'][i],.85,.12,kab=.3),P(x,y,z+(1.3+i*1.75)*s),12)
    for x,y,z in((-12,6.6,9),(12.6,6.8,9.6),(-6,5.6,19),(8.5,5.4,20),(-22,4.6,8),(22.6,4.4,8)):[kure(P(x+random.uniform(-1.8,1.8),y+random.uniform(-.5,.5),z+random.uniform(-.3,.5)),(1.15,1.0,.7),yes(),alt=2) for _ in range(7)]
    # dağın ağzı
    kP(-4.6,4.6,3,7.2,0,9.6,mat('#1b1717',1,0),.6)
    for x in(-5,5):kP(x-.75,x+.75,6.6,8.0,0,9.8,A(),.16)
    kP(-6.4,6.4,6.5,8.2,9.6,11.2,A(),.2)
    for s in(-1,1):cubuk(P(s*4.7,7.6,7.0),P(s*2.5,7.6,9.6),.38,A());cubuk(P(s*6.7,8,6.8),P(s*6.7,9,7.2),.15,DEM('#4d565d'));kP(s*6.7-.6,s*6.7+.6,8.6,9.6,4.8,6.8,mat('#ffcf62',.3,isik=1.1),.18);kP(s*6.7-.75,s*6.7+.75,8.5,9.7,6.7,7.1,DEM('#4d565d'),.1)
    tabelaA(0,8.0,11.5,4.4,3.0,'#fff0d0');[cubuk(P(s*1.4,8.7,12.0),P(-s*1.1,8.7,13.8),.19,tahta('#a86c3a')) for s in(-1,1)];[boru([P(s*-2.0,8.8,13.0),P(s*-1.1,8.8,13.9),P(s*-.1,8.8,14.0)],.24,DEM()) for s in(-1,1)]
    # ray
    [kP(q-.16,q+.16,6,17.5,.3,.6,DEM(),.05) for q in(-1.9,1.9)];[kP(-2.9,2.9,7.4+i*1.35,8.05+i*1.35,.12,.36,A(),.06) for i in range(8)]
    for x,y,r in((-9,9.6,1.7),(-11.5,8,1.3),(9.4,9.8,1.8),(12,8.2,1.4),(-15,8.4,1.6),(16,8.6,1.7)):tasM(P(x,y,r*.6),(r,r,r*.8),TS())
def kume(ad,L,w=150,h=130):
    @model(ad,w,h,w//2,h-34)
    def _():
        KAR[1]=0;ZEMIN[0]=0;random.seed(3)
        for k,s,x,y in L:cevherK(k,s,P(x,y,0))
kume('dagk2',[('ametist',1.9,-.6,0),('gumus',.9,3.4,1.2)]);kume('dagk3',[('zumrut',1.9,0,0),('yakut',1.1,3.6,1.2)]);kume('dagk4',[('elmas',2.0,0,0),('yakut',1.1,-3.6,1.2)]);kume('dagk5',[('altinc',1.9,0,0),('elmas',1.1,3.8,1.2),('ametist',1.0,-3.8,1.2)])
def vagon(dolu):
    random.seed(5)
    for x in(-2.0,2.0):[silindir(P(x-.2*(1 if x>0 else -1),y,1.1),P(x+.26*(1 if x>0 else -1),y,1.1),.95,DEM('#4d565d')) for y in(-1.4,1.4)]
    me=bpy.data.meshes.new('a');v=[P(a*x,b*y,z) for z,a,b in((1.6,2.2,2.0),(4.9,3.1,2.9)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))];me.from_pydata(v,[],[(0,3,2,1)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)]);koy(me,Matrix(),mat('#c0503a',.5,.12,kab=.15)).modifiers.new('s','SOLIDIFY').thickness=.3
    [cubuk(P(a*3.1,b*2.9,5.0),P(c*3.1,d*2.9,5.0),.24,DEM('#4d565d')) for a,b,c,d in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))];[kure(P(x,2.75,3.6),.2,DEM(),alt=2) for x in(-2,0,2)]
    if dolu:
        kP(-2.7,2.7,-2.5,2.5,3.6,4.5,mat('#4a4650',.9),.3)
        for i,k in enumerate(('komur','altinc','ametist','bakir','gumus','zumrut','demir','yakut')):cevherK(k,.62,P(-2.0+i%4*1.3,-1.2+i//4*2.1,4.5+(i%2)*.4))
@model('vagon0',100,90,50,66)
def _():vagon(0)
@model('vagon1',100,110,50,86)
def _():vagon(1)
@bina('takici')
def _():
    W,D,Y=7.2,3.6,6.4;taban(W+2.0,D+1.0,D+3.6,'#d9ccb0');kP(-W,W,-D,D,0,Y,mat('#f3e6d2',.85,.06,kab=.12),.08);kP(-W-.15,W+.15,-D-.1,D+.25,0,1.0,mat('#5a4a7a',.7,.06),.1)
    ucgen(W-.05,D,Y-.1,3.1,mat('#f3e6d2',.85,.06));cati(W+.7,D+1.1,Y,3.4,['#6a4fa3','#7a5fb5','#5b4391'],6,13)
    # vitrin: kadife üstünde takılar
    kP(-6.3,-.6,D,D+.3,1.5,5.2,mat('#c99a2e',.35,parla=.9),.1);kP(-5.9,-1.0,D+.15,D+.38,1.85,4.9,mat('#3b2b58',.8),.05);kP(-6.4,-.5,D+.25,D+1.3,1.1,1.6,tahta('#8a5a2e'),.08);kP(-5.9,-1.0,D+.35,D+1.1,1.6,1.8,mat('#a8323e',.9),.06)
    halka(P(-5.0,D+.75,2.4),.52,.13,ALT(),DIK(),24);cevherK('elmas',.3,P(-3.5,D+.8,1.8));halka(P(-2.0,D+.75,2.4),.5,.12,DEM('#dfe7ec'),DIK(),24);kure(P(-2.0,D+.8,3.0),.24,mat('#d81f45',.05,parla=1,isik=.4),alt=2)
    boru([P(-4.8,D+.5,4.6),P(-3.5,D+.6,3.6),P(-2.1,D+.5,4.6)],.1,ALT());kure(P(-3.5,D+.7,3.45),.28,mat('#1fa866',.05,parla=1,isik=.4),alt=2)
    kapiD(3.3,D,.2,1.3,4.6,'#5b4391',2)
    # tabela: büyük mavi taşlı yüzük
    c=P(-3.4,D+1.6,8.6);halka(c,1.35,.3,ALT(),DIK(),40);torna([(.02,-1.1),(1.2,.25),(.85,.75),(.02,.8)],mat('#6fd0f0',.05,.05,parla=1,isik=.5),c+Z*1.9,8)
    kP(4.6,6.6,-1.6,.4,Y+.6,12.4,mat('#8a6f63',.9,.12,kab=.35),.1);kP(4.35,6.85,-1.85,.65,12.2,12.8,TS('#6d655c'),.1)
    silindir(P(6.6,D+2.4,0),P(6.6,D+2.4,1.2),.8,tahta('#8a5a34'));kP(5.5,7.7,D+1.9,D+2.9,1.2,1.75,DEM('#7f8b94'),.12);bitki(-7.6,D+2.6,.8);bitki(.8,D+2.4,.6)
# ---- takı simgeleri ----
def zumr(k):return mat(k,.05,.05,parla=1,isik=.3)
@ik('bilezik',0)
def _():halka(F(0,0),1.9,.42,mat('#c8693a',.22,.06,parla=1),K,48);[kF(F(cos(a)*1.9,sin(a)*1.9,.42),(.24,.24,.2),mat('#8fdcec',.1,isik=.3)) for a in[i*pi/5 for i in range(10)]];parilti(F(1.0,1.9,.6))
@ik('tepsi',0)
def _():
    m=mat('#c8693a',.22,.08,parla=1);kF(F(0,0,0),(2.5,2.5,.12),m);halka(F(0,0,.1),2.45,.2,mat('#e89058',.2,parla=1),K,56);halka(F(0,0,.16),1.55,.07,mat('#e89058',.2,parla=1),K,48)
    for i in range(8):a=i*pi/4;kF(F(cos(a)*1.0,sin(a)*1.0,.16),(.42,.2,.09),mat('#e89058',.2,parla=1),(0,0,a))
    kF(F(0,0,.18),(.4,.4,.12),mat('#ffd75e',.2,parla=1));parilti(F(1.3,1.5,.5))
@ik('kupe',0)
def _():
    for s in(-1,1):boru([F(s*1.2,2.4),F(s*1.2+.35,2.75),F(s*1.2+.55,2.3),F(s*1.2+.1,1.7)],.11,DEM('#c9d6de'));halka(F(s*1.2,.4),1.0,.2,DEM('#dfe9ef'),K,40);kF(F(s*1.2,1.5,.1),(.3,.3,.26),mat('#fff',.12,parla=1));kF(F(s*1.2,-1.35,.1),(.42,.62,.36),zumr('#6fb8f0'))
    parilti(F(1.9,1.2,.6))
@ik('kolye',0)
def _():halka(F(0,.75),1.95,.2,DEM('#c9d3da'),K,48,pi*.68,pi*1.64);torna([(.02,-.9),(1.0,.2),(.7,.6),(.02,.65)],zumr('#8c4fd6'),F(0,-1.6,.1),8,K@Matrix.Rotation(-pi/2,3,'X'));halka(F(0,-1.45,.1),1.0,.16,DEM('#e8eef2'),K);parilti(F(.5,-.9,.9))
@ik('bros',0)
def _():
    for i in range(6):a=i*pi/3+pi/6;kF(F(cos(a)*1.45,sin(a)*1.45,0),(.95,.62,.3),zumr('#a06be6' if i%2 else '#8c4fd6'),(0,0,a));halka(F(cos(a)*1.45,sin(a)*1.45,-.05),.8,.09,DEM('#dfe9ef'),K)
    kF(F(0,0,.3),(.75,.75,.45),ALT());[kF(F(cos(a)*.5,sin(a)*.5,.7),(.13,.13,.1),mat('#fff',.1,parla=1)) for a in[i*pi/3 for i in range(6)]];parilti(F(1.3,1.6,.7))
@ik('altinsaat',0)
def _():
    [kF(F(0,s*(1.9+i*.55),-.1),(.85-.06*i,.24,.2),ALT(),None) for s in(-1,1) for i in range(3)];kF(F(0,0,0),(1.65,1.65,.35),ALT());kF(F(0,0,.2),(1.3,1.3,.24),mat('#fffaf0',.3,parla=.6));halka(F(0,0,.35),1.4,.16,ALT(),K,48)
    [kF(F(cos(a)*1.0,sin(a)*1.0,.46),(.09,.09,.05),mat(KOYU)) for a in[i*pi/6 for i in range(12)]];cubuk(F(0,0,.55),F(.05,.75,.55),.07,mat(KOYU));cubuk(F(0,0,.55),F(.55,-.25,.55),.08,mat(KOYU));kF(F(1.8,0,0),(.22,.26,.22),ALT());parilti(F(1.0,1.2,.8))
@ik('yuzuk',0)
def _():halka(F(0,-.8),1.7,.36,ALT(),K,48);torna([(.02,-1.2),(1.35,.3),(.95,.85),(.02,.9)],zumr('#1fa866'),F(0,1.7),8,K@Matrix.Rotation(-pi/2,3,'X'));parilti(F(.6,2.3,1))
@ik('ayna',0)
def _():
    g=DEM('#dfe9ef');kF(F(0,.9,0),(1.75,1.95,.25),g);kF(F(0,.9,.18),(1.35,1.55,.2),mat('#bfe6f5',.04,0,parla=1,isik=.25));kF(F(-.4,1.4,.38),(.25,.6,.03),mat('#fff',.2,isik=.5),(0,0,-.5));cubuk(F(0,-1.0,0),F(0,-2.7,0),.3,g);kF(F(0,-2.8,0),(.42,.42,.3),g)
    [kF(F(cos(a)*1.72,.9+sin(a)*1.92,.24),(.2,.2,.18),mat('#fff6ee' if i%3 else '#8c4fd6',.1,parla=1,isik=.2)) for i,a in enumerate(j*pi/9 for j in range(18))];kF(F(0,-1.05,.3),(.36,.36,.25),zumr('#1fa866'))
@ik('gerdanlik',0)
def _():
    halka(F(0,1.0),2.2,.16,ALT(),K,56,pi*.96,pi*2.04)
    for i in range(9):a=pi+(i+.5)*pi/9;u=2.3;s=.36+.3*sin((i+.5)*pi/9);kF(F(cos(a)*u,1.0+sin(a)*u,.12),(s,s*1.25,s*.6),zumr('#d81f45'),(0,0,a+pi/2));kF(F(cos(a+.17)*2.2,1.0+sin(a+.17)*2.2,.12),(.14,.14,.12),mat('#ffe8a0',.15,parla=1))
    torna([(.02,-.75),(.75,.15),(.52,.5),(.02,.55)],zumr('#f0325a'),F(0,-2.3,.2),8,K@Matrix.Rotation(-pi/2,3,'X'));parilti(F(1.5,.2,.7))
@ik('tac',-1.6)
def _():
    torna([(2.25,0),(2.4,.15),(2.3,.35),(2.35,1.2),(2.42,1.35),(2.2,1.35),(2.15,.1)],ALT(),n=64);torna([(2.1,.2),(1.9,1.5),(1.2,2.0),(.02,2.15)],mat('#8a2a4e',.9,.05),n=48)
    for i in range(8):a=(i+.5)*pi/4;u=2.0 if i%2 else 1.45;d=Vector((cos(a),sin(a),0));torna([(.62,0),(.42,u*.45),(.14,u*.85),(.02,u)],ALT(),d*2.22+Z*1.25,24);kure(d*2.22+Z*(1.3+u),.27,mat('#e6fbff' if i%2 else '#d81f45',.05,parla=1,isik=.4))
    [kure(Vector((cos(a)*2.3,sin(a)*2.3,.55)),(.3,.3,.3),mat(k,.05,parla=1,isik=.4)) for a,k in((-.8,'#d81f45'),(-.2,'#9fe3f5'),(-1.4,'#1fa866'))]
@ik('vagon',-1.7,.62)
def _():vagon(1)
