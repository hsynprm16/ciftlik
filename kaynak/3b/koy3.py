# Köye Ocak 2027'de gelen üç yer (fırın, hayvan kliniği, lunapark), dönme dolabın dönen parçaları ve meydanın çiçekleri
from koy import *
from dukkanlar import pati,hayvanS
DIK=lambda:yonM()@Matrix.Rotation(pi/2,3,'X')
def prizma(p,y0,y1,m,pah=.06,x=0,z=0):
    """karşıdan görünen çokgen, y0'dan y1'e (öne) uzar"""
    import bmesh
    v=[P(x+a,d,z+b) for d in(y0,y1) for a,b in p];n=len(p);me=bpy.data.meshes.new('p');me.from_pydata(v,[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]);me.update();b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();return koy(me,Matrix(),m,pah)
def ekmekP(p,s=1,k='#d98f3e'):kureP(p,(.62*s,.3*s,.3*s),mat(k,.5,.14,.8,kab=.1));[kureP(Vector(p)+YAN*q*s+Z*.24*s+ON*.08*s,(.07*s,.22*s,.07*s),mat('#f6d49a',.7),0,(0,.5,0),2) for q in(-.3,0,.3)]
# ---- fırın: taş duvar, kubbeli ocak, ekmek tezgâhı ----
@yap_('firin',330,290,160,210)
def firin(H):
    W,D,Y=6.4,3.6,5.6;X=-3.2;R=['#c9573d','#b94b33','#d8674b'] if H==2 else['#94705f','#856253','#a48070'];taban(13.2,D+1.6,D+5.2,'#d9ccb0' if H else '#aea58c');n0=len(S.objects)
    d=govde(W,D,Y,'#ffeccb',H);ucgen(W-.05,D,Y-.1,3.1,d);cati(W+.7,D+1.1,Y,3.3,R,5,13,.42 if H==0 else .12 if H==1 else 0)
    kapiD(-3.6,D,.6,1.15,3.7,'#8a4a2a',H)
    kP(-.9,5.3,D-.1,D+.2,1.9,4.5,mat('#5b3a24' if H else '#2c2a2c',.8),.05);kP(-1.1,5.5,D,D+1.5,1.6,1.95,tahta('#c98a48') if H else mat('#7b6b56',.85,.12),.07)
    for x in(-.9,5.3):kP(x-.16,x+.16,D+1.1,D+1.4,.2,1.7,tahta(KOYU) if H else mat('#61503e'),.05)
    if H==2:
        tente(-1.5,5.9,D+.1,5.35,'#d8344a',8,2.0);[ekmekP(P(-.35+i*1.02,D+.75,2.28),.92,['#d98f3e','#c87a30','#e2a24c'][i%3]) for i in range(6)];[ekmekP(P(.1+i*1.02,D+.45,2.72),.86,['#e2a24c','#d98f3e'][i%2]) for i in range(5)];[simge('simit',P(.1+i*1.5,D+.35,3.75),.24) for i in range(4)]
        simge('ekmek',P(-3.6,D+.55,5.35),.4)
    kaydir(n0,YAN*X)
    # taş ocak: kemer ağzı, kubbe, baca
    c=7.6;t=['#cdbda3','#bcaa8d','#d9cbb2'] if H else['#9a8f7c','#897e6b','#a79c88'];kP(c-3.5,c+3.5,-2.4,D+.5,0,2.3,mat(t[1],.85,.1,kab=.3),.16)
    for r in range(2):
        for i in range(6):kP(c-3.5+i*1.17+.04,c-3.5+(i+1)*1.17-.04,D+.42,D+.66,.1+r*1.1,1.1+r*1.1,mat(random.choice(t),.85,.1,kab=.28),.12)
    b=['#c9744e','#b8633f','#d58662'] if H else['#8f7263','#7f6354','#9d8272']
    for r in range(8):
        a=r/8*pi/2;q=3.25*cos(a);z=2.3+3.05*sin(a);n=max(5,round(q*6))
        for i in range(n):
            e=(i+(r%2)*.5)*2*pi/n;u=YAN*cos(e)+ON*sin(e)
            if sin(e)>.72 and r<5:continue
            if H==0 and r>4 and random.random()<.45:continue
            o=kutu(-Vector((.24,q*pi/n-.03,.29)),Vector((.24,q*pi/n-.03,.29)),mat(random.choice(b),.8,.1,kab=.2),.09);o.matrix_world=Matrix.Translation(P(c,.4,0)+u*q+Z*(z+.25))@u.to_track_quat('X','Z').to_matrix().to_4x4()@Matrix.Rotation(-a,4,'Y')
    kure(P(c,.4,2.3),(2.95,2.95,2.75),mat('#7a5140' if H else '#4b3f38',.9))
    halka(P(c,3.45,2.3),1.5,.34,mat(t[2],.8,.08,kab=.2),DIK(),30,0,pi);silindir(P(c,2.6,2.55),P(c,3.5,2.55),1.35,mat('#2a1d18',.9));kP(c-1.7,c+1.7,3.2,D+.9,2.15,2.4,mat(t[0],.8,.08,kab=.2),.07)
    if H:silindir(P(c+.3,-1.2,4.2),P(c+.3,-1.2,8.6),.72,mat(t[0],.85,.1,kab=.25),.62,.05);torna([(.95,8.5),(.95,8.9),(.7,9.0)],mat(t[1],.8),P(c+.3,-1.2,0),22)
    if H==2:
        for x,z,r in((-.6,2.75,.5),(.1,2.95,.62),(.65,2.7,.45)):torna([(r,0),(r*.9,.5),(r*.35,1.05),(.02,1.35)],mat('#ff8a24',.5,isik=1.5),P(c+x,3.5,z-.35),12)
        kure(P(c,3.55,2.75),(.45,.2,.5),mat('#ffe27a',.4,isik=1.8));cubuk(P(c+2.5,D+2.4,0),P(c+3.5,D+.9,5.2),.1,tahta('#dba968'));kutuP(P(c+2.42,D+2.5,.25),(.62,.1,.62),tahta('#c98a48'),.1,0,(0,.15,0))
        for z in range(3):[silindir(P(-11.6+i*.78+z*.39,D+1.3,.38+z*.68),P(-11.6+i*.78+z*.39,D+2.9,.38+z*.68),.36,tahta('#a86c3a','#8a5a34','#b87a45')) for i in range(4-z)]
        cuval(.4,D+3.3);bitki(-7.9,D+2.6,.95);bitki(4.4,D+2.9,.9);bayrak(P(-9.7,D+1.3,5.4),P(-4.6,D+1.3,5.6),['#ffc32e','#1590a0','#e4475c'],6,.26,.5)
        kP(c-2.9,c-1.8,D+1.6,D+2.4,.15,1.0,tahta('#c98a48'),.06);[ekmekP(P(c-2.35,D+1.75+i*.4,1.15),.62) for i in range(2)]
    if H==0:yabani([(-9,6),(-5,5.4),(1,6),(5,6),(10,5.4),(-1,7)],60);moloz([(c-1,D+1.6),(c+2.4,D+1.2),(-4,7),(3,7)]);[kutuP(P(c+random.uniform(-2.6,2.6),D+random.uniform(1,2.4),.2),(.4,.25,.2),mat(random.choice(b),.85,.1),.06,random.uniform(0,3)) for _ in range(9)]
    if H==1:iskelet(-9.6,-2.2,D+1.6,6.6,2);yigin(1.6,D+3.2);cuval(c-.6,D+2.4)
# ---- klinik: beyaz-yeşil ev, pati tabelası, küçük ağıl ----
@yap_('klinik',330,280,160,205)
def klinik(H):
    W,D,Y=7.4,3.8,6.0;X=-2.4;taban(13,D+1.6,D+5.0,'#d9ccb0' if H else '#aea58c');n0=len(S.objects);R=['#2aa198','#23908a','#35b0a6'] if H==2 else['#7f8d88','#727f7b','#8c9a95']
    d=govde(W,D,Y,'#f4fbf7',H);H==2 and kP(-W-.04,W+.04,-D,D+.06,.6,1.9,mat('#a8e0d2',.7,.04),.05);ucgen(W-.05,D,Y-.1,3.0,d);cati(W+.7,D+1.1,Y,3.2,R,5,15,.42 if H==0 else .12 if H==1 else 0)
    # öne çıkan giriş
    kP(-2.6,2.6,D-.2,D+1.5,0,6.6,mat('#ffffff' if H==2 else SOLUK('#f4fbf7',.7 if H==0 else .35),.75,.04),.08);prizma([(-3.1,6.5),(3.1,6.5),(0,9.0)],D-.3,D+1.8,mat(R[0],.6,.07),.1);prizma([(-2.3,6.7),(2.3,6.7),(0,8.45)],D+1.75,D+1.95,mat('#ffffff' if H==2 else '#b5b0a2',.7),.05)
    kapiD(0,D+1.5,.5,1.3,4.0,'#e8764f',H);[pen(x,D,2.5,1.0,2.4,'#2aa198',H) for x in(-5.2,5.2)]
    kP(-2.0,2.0,D+1.5,D+2.9,0,.35,mat('#cfc3ae',.8,.1,kab=.2),.1)
    if H:silindir(P(0,D+1.9,7.45),P(0,D+2.1,7.45),.95,mat('#fff',.5));halka(P(0,D+2.1,7.45),.95,.12,ALT(),DIK());pati(P(0,D+2.15,7.3),.48,mat('#e8764f' if H==2 else '#9a8a7c',.55))
    if H==2:
        q=mat('#ef4458',.45,.03,parla=.5);kP(-6.5,-4.1,D+.3,D+.85,6.75,7.55,q,.1);kP(-5.7,-4.9,D+.3,D+.85,5.95,8.35,q,.1)
        bayrak(P(3.0,D+1.2,6.0),P(7.6,D+1.0,5.7),['#2aa198','#ffc32e','#ff8fb0'],6,.26,.5)
    kaydir(n0,YAN*X)
    # hasta ağılı
    m=(lambda:mat('#fffaf0',.6,.05)) if H==2 else(lambda:tahta('#8f7a60','#7f6b53'));x0,x1,y0,y1=5.9,12.2,1.2,D+3.4
    def cit(a,b):
        a=Vector(a);b=Vector(b);n=max(2,round((b-a).length/1.25))
        for i in range(n+1):
            p=a+(b-a)*i/n
            if H==0 and random.random()<.3:continue
            kutuP(p+Z*.95,(.17,.14,.95),m(),.06,0,(0,random.uniform(-.2,.2) if H==0 else 0,0))
        if H:[cubuk(a+Z*z,b+Z*z,.1,m()) for z in(.65,1.45)]
    cit(P(x0,y0,0),P(x1,y0,0));cit(P(x1,y0,0),P(x1,y1,0));cit(P(x0,y1,0),P(x1,y1,0))
    if H==2:
        hayvanS('ankuzu0',P(8.3,3.4,.15),.74);hayvanS('antavsan0',P(10.6,5.2,.15),.8);[kure(P(random.uniform(6.4,11.6),random.uniform(1.8,6.4),.1),(.5,.4,.14),yes(),alt=2) for _ in range(16)]
        torna([(.7,0),(.9,.5),(.75,.5),(.65,.2)],KIR('#1590a0'),P(7.1,5.7,.1),22);silindir(P(7.1,5.7,.42),P(7.1,5.7,.52),.74,mat('#4bbcd8',.08,parla=1));silindir(P(11.2,2.6,.1),P(11.2,2.6,1.5),.95,mat('#e2b84c',.95,.14,2,kab=.5));halka(P(11.2,2.6,.8),.97,.07,mat('#c0503a'))
        kP(-11.6,-8.6,D+2.5,D+3.4,1.0,1.2,tahta('#c98a48'),.06);kP(-11.6,-8.6,D+2.4,D+2.55,1.5,2.4,tahta('#c98a48'),.06);[kP(x-.12,x+.12,D+2.6,D+3.3,0,1.0,mat('#33505a'),.04) for x in(-11.2,-9.0)];hayvanS('ankedi0',P(-10.0,D+2.95,1.2),.66)
        bitki(-5.4,D+3.2,1.0);bitki(1.0,D+3.2,1.0)
    if H==0:yabani([(-10,5),(-6,5.6),(2,6),(7,3),(10,4),(9,7),(-2,7.4)],76);moloz([(-7,7),(4,7),(10,6)])
    if H==1:iskelet(-9.8,-5.0,D+.5,6.8,2);yigin(8.6,D);cuval(3.2,D+2.9)
# ---- lunapark: dönme dolabın çarkı ve kabinleri oyunda ayrı çizilip döndürülür (koysahne.js, lunaCiz) ----
LX,LY,LZ,LR=-4.6,-2.2,10.2,6.6
LK=['#e4475c','#ffc32e','#49b4cf','#5bab4d','#ff8fb0','#8a5bd0','#f5872a','#2fb8a4']
def ayak(y,k,hub=1):
    for s in(-1,1):cubuk(P(LX+s*3.9,y*1.6+LY,0),P(LX,y+LY,LZ),.3,mat(k,.45,.05,parla=.5))
    cubuk(P(LX-2.2,y*1.35+LY,4.4),P(LX+2.2,y*1.35+LY,4.4),.17,mat(k,.45,.05,parla=.5))
def carkI(M,c,R,pas=0,eksik=()):
    k=(lambda i:mat('#8a6a55' if pas else['#fff7ea','#e4475c'][i%2],.5,.08,parla=0 if pas else .6));halka(c,R,.24,k(1),M,60);halka(c,R*.56,.13,k(0),M,40)
    for i in range(8):
        if i in eksik:continue
        a=i*pi/4;u=M@Vector((cos(a),sin(a),0));cubuk(c,c+u*R,.14,k(0));b=a+pi/8;w=M@Vector((cos(b),sin(b),0));cubuk(c+u*R*.56,c+w*R,.07,k(0));cubuk(c+M@Vector((cos(a+pi/4),sin(a+pi/4),0))*R*.56,c+w*R,.07,k(0))
def kabinI(p,i,pas=0):
    """p: kabinin asıldığı yer"""
    p=Vector(p);m=mat('#8f7a6c' if pas else LK[i%8],.4,.06,parla=.6);b=mat('#9a8b7b' if pas else '#fff7ea',.5,.04);torna([(.45,-2.5),(1.05,-2.25),(1.2,-1.5),(1.08,-1.45),(.95,-1.7),(.02,-1.75)],m,p,28);halka(p-Z*1.48,1.16,.1,b);torna([(1.25,-.25),(.9,.15),(.2,.5),(.02,.55)],m,p,28);[cubuk(p+Vector((cos(a),sin(a),0))*1.0-Z*1.5,p+Vector((cos(a),sin(a),0))*1.0-Z*.2,.06,b) for a in(.4,1.97,3.54,5.11)];kure(p+Z*.6,.17,ALT() if not pas else b,alt=2)
@yap_('lunapark',350,330,172,250)
def lunapark(H):
    taban(13.4,5.0,8.4,'#e3cf9f' if H else '#aea58c');c=P(LX,LY,LZ);M=Matrix((YAN,Z,ON)).transposed();kP(LX-5.0,LX+5.0,LY-2.0,LY+2.2,0,.6,mat('#fff1d8' if H==2 else '#a99e8b',.7,.08,kab=.15),.14)
    if H==2:
        ayak(-1.1,'#2a8f9c');[kure(P(LX-4.6+i*1.02,LY+2.25,.38),.2,mat('#ffe27a',.3,isik=1.1),alt=2) for i in range(10)]
    elif H==1:ayak(-1.1,'#2a8f9c');carkI(M,c,LR,0,(2,3));[kabinI(c+(YAN*cos(i*pi/4)+Z*sin(i*pi/4))*LR,i) for i in(5,6,7)];ayak(1.1,'#2a8f9c')
    else:
        ayak(-1.1,'#7d6a5a');N=M@Matrix.Rotation(.12,3,'Y');carkI(N,c-Z*.3,LR,1,(1,4));[kabinI(c-Z*.3+(YAN*cos(i*pi/4)+Z*sin(i*pi/4))*LR,i,1) for i in(0,5,7)];ayak(1.1,'#7d6a5a');kabinI(P(LX+5.6,LY+5.0,2.3),2,1)
    # atlıkarınca
    x,y=6.4,1.4;o=P(x,y,0);G_=(lambda i:mat(['#e4475c','#fff6ea'][i%2],.6,.05)) if H==2 else(lambda i:mat(['#a8857a','#b9ad99'][i%2],.8,.1));silindir(o,o+Z*.75,4.6,mat('#2a8f9c' if H==2 else '#8b8272',.6,.06));silindir(o+Z*.7,o+Z*.85,4.3,tahta('#dba768') if H else mat('#857560',.85,.12));halka(o+Z*.75,4.62,.14,ALT() if H==2 else mat('#8d8069'),None,60)
    silindir(o+Z*.8,o+Z*6.2,.75,mat('#fff6ea' if H==2 else '#a59983',.6,.06));n=16
    for i in range(n):
        if H==0 and i in(3,4,11):continue
        a,b=i*2*pi/n,(i+1)*2*pi/n;f=lambda q,r,z:o+Vector((cos(q)*r,sin(q)*r,z));me=bpy.data.meshes.new('c');me.from_pydata([f(a,4.9,6.0),f(b,4.9,6.0),f(a,2.2,7.9),f(b,2.2,7.9),o+Z*9.3],[],[(0,1,3,2),(2,3,4)]);me.update();koy(me,Matrix(),G_(i)).modifiers.new('s','SOLIDIFY').thickness=.12;w=(f(a,4.9,6.0)+f(b,4.9,6.0))/2;kure(w-Z*.2,(.78,.78,.5),mat('#ffc32e' if i%2 else '#1590a0',.5) if H==2 else G_(i+1),alt=2)
    for i in range(6):
        a=i*pi/3+.35;p=o+Vector((cos(a)*3.1,sin(a)*3.1,0));cubuk(p+Z*.8,p+Z*6.0,.09,ALT() if H==2 else mat('#8d8069'))
        if H:at(p+Z*(2.3+.5*(i%2)),a+pi/2,['#fff6ea','#c98a5a','#ffd0dc','#d9e6f2','#f0d9a0','#b98ad0'][i] if H==2 else '#b9ad99',LK[i] if H==2 else '#8f8474')
    if H==2:
        kure(o+Z*9.5,.34,ALT());cubuk(o+Z*9.4,o+Z*11,.08,mat(KOYU));prizma([(0,10.0),(0,11.0),(1.7,10.5)],y-.04,y+.04,KIR('#1590a0'),.02,x);[kure(o+Vector((cos(i*pi/8)*4.95,sin(i*pi/8)*4.95,6.15)),.17,mat('#ffe27a',.3,isik=1.1),alt=2) for i in range(16)]
        # gişe
        g=-10.6;kP(g-1.5,g+1.5,3.0,5.4,0,3.9,mat('#ffd9e2',.7,.04),.08);kP(g-1.0,g+1.0,5.35,5.5,1.9,3.2,mat('#5b2f45',.8),.05);kP(g-1.25,g+1.25,5.3,6.0,1.65,1.9,tahta('#c98a48'),.05);kP(g-1.3,g+1.3,5.38,5.55,.25,1.4,mat('#e4475c',.6,.04),.05);yildizM(P(g,5.62,.85),.42,ALT(),.05)
        for i in range(12):a,b=i*pi/6,(i+1)*pi/6;q=P(g,4.2,0);me=bpy.data.meshes.new('g');me.from_pydata([q+Vector((cos(a)*2.5,sin(a)*2.5,3.8)),q+Vector((cos(b)*2.5,sin(b)*2.5,3.8)),q+Z*6.0],[],[(0,1,2)]);me.update();koy(me,Matrix(),G_(i)).modifiers.new('s','SOLIDIFY').thickness=.1
        kure(P(g,4.2,6.1),.3,ALT());[(kure(P(-7.4+a,7.2,4.6+b),(.66,.66,.8),mat(k,.15,parla=.9)),boru([P(-7.4,7.2,1.1),P(-7.4+a*.4,7.2,2.6),P(-7.4+a,7.2,3.9+b)],.035,mat('#e9dfc8'))) for a,b,k in((-.8,.1,'#e4475c'),(.1,.9,'#ffc32e'),(.9,.2,'#49b4cf'),(.15,-.5,'#ff8fb0'))];kP(-7.9,-6.9,6.8,7.6,0,1.1,tahta('#c98a48'),.08)
        for s in(-12.4,-1.2,11.6):cubuk(P(s,9.6,0),P(s,9.6,4.6),.13,KIR('#1590a0'))
        bayrak(P(-12.4,9.6,4.5),P(-1.2,9.6,4.5),LK,11,.32,.8);bayrak(P(-1.2,9.6,4.5),P(11.6,9.6,4.5),LK[3:],12,.32,.8);bitki(1.2,8.2,.9);bitki(10.6,8.0,.9);bitki(-10.4,8.2,.9)
    if H==0:yabani([(-10,5),(-6,6),(0,6),(4,8),(10,6),(-2,9),(8,8)],90);moloz([(-9,7),(2,8),(10,7)])
    if H==1:iskelet(-11.4,-8.4,3.4,8.4,2);yigin(-3.4,7.4);cuval(11,7.4)
def at(c,a,k,e):
    """atlıkarınca atı: c gövdenin ortası, a baktığı yön"""
    M=Matrix.Translation(c)@Matrix.Rotation(a,4,'Z');n0=len(S.objects);m=mat(k,.35,.03,parla=.7);b=mat(e,.5,.05);kure((0,0,0),(1.05,.48,.55),m);cubuk((.75,0,.2),(1.25,0,1.05),.3,m);kure((1.55,0,1.15),(.52,.27,.28),m);[kure((.62+i*.16,0,.5+i*.27),(.2,.14,.24),b,alt=2) for i in range(4)];kure((1.2,0,1.5),(.1,.16,.2),m,alt=2);boru([(-.95,0,.15),(-1.35,0,.1),(-1.5,0,-.55)],.15,b);[cubuk((x,y,-.3),(x+d,y,-1.15),.12,m) for x,y,d in((.65,.22,.45),(.65,-.22,.25),(-.65,.22,-.35),(-.65,-.22,-.15))];kure((0,0,.42),(.42,.5,.2),b);kaydir(n0,M)
@model('koy_cark',160,160,80,80)
def cark_():
    from ikonlar import F,K
    ZEMIN[0]=0;c=Vector((0,0,0));carkI(K,c,LR);[kure(F(cos(i*pi/12)*LR,sin(i*pi/12)*LR,.28),.18,mat('#ffe27a',.3,isik=1.1),alt=2) for i in range(24)];silindir(F(0,0,-.3),F(0,0,.5),.85,KIR('#e4475c'))
for _i in range(4):
    @model(f'koy_kabin{_i}',44,52,22,12)
    def _(i=_i):ZEMIN[0]=0;kabinI((0,0,0),i*2 if i<3 else 5)
@model('koy_carkon',110,130,55,28)
def carkon_():
    """çarkın önündeki ayaklar; tutma noktası çarkın ortasıdır"""
    global LX,LY,LZ
    ZEMIN[0]=0;n0=len(S.objects);ayak(1.1,'#37a7b5');yildizM(P(LX,1.5+LY,LZ),1.05,ALT(),.2);kaydir(n0,-P(LX,LY,LZ))
# ---- meydandaki çiçek tarhı ve yol kenarı fıçısı ----
@model('koy_tarh',90,64,45,38,kar=1)
def tarh_():
    for i in range(16):a=i*pi/8;kure(P(cos(a)*3.0,sin(a)*2.4,.25),(.62,.55,.42),mat(random.choice(['#d8cdb8','#c9bca6','#e3d9c5']),.85,.1,kab=.3),alt=2)
    kure(P(0,0,.1),(2.9,2.5,.5),mat('#6d4a30',.95,.12,kab=.4));cali(P(0,0,.9),(1.0,1.0,.9),26)
    for i in range(22):a=i*2.4;r=.75+(i%3)*.72;cicek(P(cos(a)*r*1.05,sin(a)*r*.85,1.55-r*.38),.42,['#ef4d63','#ffd24a','#ff8fb0','#ffffff','#a77ee6'][i%5])
    for i in range(14):a=i*2.1;kure(P(cos(a)*2.2,sin(a)*1.8,.55),(.42,.42,.26),yes(),alt=2)
@model('koy_ficicicek',50,66,25,54,kar=1)
def ficicicek_():
    torna([(1.0,0),(1.25,.9),(1.05,1.8),(.9,1.75)],tahta('#b87a45'),n=26);[halka(Z*z,r,.07,mat('#4b545b',.4)) for z,r in((.45,1.16),(1.35,1.18))];cali(Z*2.1,(1.0,1.0,.7),22);[cicek(Vector((cos(i*2.4)*.75,sin(i*2.4)*.75,2.55+(i%2)*.25)),.32,['#ff8fb0','#ffffff','#e4475c'][i%3]) for i in range(8)]
