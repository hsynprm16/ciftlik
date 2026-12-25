# Köyün yapıları: koy_<yer><hâl>; hâl 0 yıkık, 1 onarılıyor, 2 canlı. Ayrıca tren, çocuklar, meydan parçaları
from temel import *
from susler import kP,tahta,KOYU,BE,KIR,ALT,kalpM,bayrak,yildizM,su
from tarla import yes,yap
from dukkanlar import bitki,tente,simge
CAMI=lambda:mat('#ffe2a0',.25,.05,isik=.35);SOLUK=lambda k,q=.55:'#%02x%02x%02x'%tuple(int(int(k[i:i+2],16)*(1-q)+c*q*.86) for i,c in((1,168),(3,158),(5,140)))
def taban(W,D0,D1,k='#d9ccb0'):
    """yapının altındaki toprak: köşeleri yuvarlak, kenarı hafif düzensiz"""
    e=KAR[1];KAR[1]=0;n=72;c=(D1-D0)/2;D=(D0+D1)/2;q=lambda v:(abs(v)**.52)*(1 if v>0 else -1);L=[]
    for i in range(n):
        a=i*2*pi/n;r=1+.022*sin(a*5+W)+.016*sin(a*11+D)+.01*sin(a*17);L.append(P(q(cos(a))*W*r*1.02,c+q(sin(a))*D*r*1.03,0))
    v=[p for p in L]+[p*1+Z*.13 for p in L]+[P(0,c,0)+(p-P(0,c,0))*.985+Z*.18 for p in L];me=bpy.data.meshes.new('t');me.from_pydata(v,[],[(b*n+i,b*n+(i+1)%n,(b+1)*n+(i+1)%n,(b+1)*n+i) for b in(0,1) for i in range(n)]+[tuple(range(2*n,3*n))])
    koy(me,Matrix(),mat(k,.9,.08,.8,kab=.2));KAR[1]=e
def cati(W,D,H,h,renk,n=6,m=13,eksik=0.0,x=0,y=0):
    """öne ve arkaya inen kiremit; eksik: dökülmüş kiremit oranı"""
    u=math.hypot(D,h);a=math.atan2(h,D);g=2*W/m
    if eksik:
        for i in range(7):q=-W+.4+i*(2*W-.8)/6;[silindir(P(x+q,y+s*D,H),P(x+q,y,H+h),.13,mat(KOYU,.8,.1)) for s in(1,-1)]
        for t in(.2,.55,.85):silindir(P(x-W+.2,y+D*(1-t),H+h*t),P(x+W-.2,y+D*(1-t),H+h*t),.1,mat('#8d6239',.8,.1))
    for s in(1,-1):
        for i in range(n):
            t=(i+.5)/n
            for j in range(m+(i%2)):
                c=-W+(j+.5-(i%2)*.5)*g;q=g/2-.02
                if i%2 and j in(0,m):q/=2;c+=q if j==0 else -q
                if eksik and random.random()<eksik:continue
                kutuP(P(x+c,y+s*D*(1-t),H-.05+h*t),(q,u/n*.62,.12),mat(random.choice(renk),.6,.1,.8,kab=.12),.08,random.uniform(-.12,.12) if eksik>.3 else 0,(s*a,0,0))
    silindir(P(x-W-.05,y,H+h+.05),P(x+W+.05,y,H+h+.05),.28,mat(renk[0],.6,.08))
def ucgen(W,D,H,h,m,x=0,y=0):
    for s in(-1,1):me=bpy.data.meshes.new('u');me.from_pydata([P(x+s*W,y+b,H+c) for b,c in((-D,0),(D,0),(0,h))],[],[(0,1,2)]);o=koy(me,Matrix(),m);o.modifiers.new('s','SOLIDIFY').thickness=.12
def pen(x,y,z,g,h,k,H):
    b=mat(BEY if H==2 else '#b9a98f',.55,.05);kP(x-g-.2,x+g+.2,y-.1,y+.16,z-.2,z+h+.2,b,.07)
    if H==0:kP(x-g,x+g,y,y+.2,z,z+h,mat('#2c2a2c',.8),.03);[kutuP(P(x,y+.3,z+h*q),(g+.35,.07,.17),tahta('#8a6a48','#7a5c3e'),.04,0,(0,r,0)) for q,r in((.3,.22),(.7,-.16))];return
    kP(x-g,x+g,y,y+.2,z,z+h,CAMI() if H==2 else mat('#a9d3dd',.15,.05,parla=.9),.03);kP(x-.06,x+.06,y+.1,y+.28,z,z+h,b,.02);kP(x-g,x+g,y+.1,y+.28,z+h*.5-.06,z+h*.5+.06,b,.02)
    if H==2:
        [kP(x+s*(g+.55)-.3,x+s*(g+.55)+.3,y,y+.2,z-.1,z+h+.1,mat(k,.5,.06),.05) for s in(-1,1)];kP(x-g-.2,x+g+.2,y+.15,y+.75,z-.62,z-.2,mat('#b87a45',.7,.12),.06)
        for i in range(7):q=P(x-g+i*g/3,y+.5,z-.1);kure(q,.25,yes(),alt=2);i%2==0 and cicek(q+Z*.2,.24,random.choice(['#ef4d63','#ff8fa8','#ffd24a']))
def kapiD(x,y,z,g,h,k,H):
    b=mat(BEY if H==2 else '#a89880',.55,.05);kP(x-g-.25,x+g+.25,y-.1,y+.16,z,z+h+.25,b,.07)
    if H==0:kP(x-g,x+g,y,y+.18,z,z+h,mat('#2a2523',.9),.03);kutuP(P(x+.25,y+.3,z+h*.46),(g*.92,.09,h*.47),mat('#7a5c3e',.8,.14,kab=.3),.05,.12,(0,.13,0));return
    kP(x-g,x+g,y,y+.24,z,z+h,mat(k,.5,.07),.06);[kP(x+s*g*.48-g*.33,x+s*g*.48+g*.33,y+.2,y+.32,z+a*h,z+b_*h,mat(k,.45,.1),.05) for s in(-1,1) for a,b_ in((.1,.45),(.53,.9))];kure(P(x+g*.7,y+.4,z+h*.48),.14,ALT())
def yabani(L,n=26):
    for i in range(n):
        x,y=random.choice(L);p=P(x+random.uniform(-.7,.7),y+random.uniform(-.4,.4),0)
        for q in range(4):cubuk(p,p+Vector((random.uniform(-.5,.5),random.uniform(-.5,.5),random.uniform(.7,1.8))),.06,mat(random.choice(['#7d8f45','#96a052','#6b7d3a']),.8,.1))
def moloz(L):
    for x,y in L:[kure(P(x+random.uniform(-.7,.7),y+random.uniform(-.5,.5),.15),(random.uniform(.2,.5),random.uniform(.2,.4),random.uniform(.18,.35)),mat(random.choice(['#b5a893','#9c907c','#c8bca6']),.9,.12,kab=.3),alt=2) for _ in range(5)]
def iskelet(x0,x1,y,H,kat=2):
    """onarım iskelesi: direkler, tahtalar, merdiven, boya kovası"""
    m=mat('#c99555',.8,.1,kab=.2);n=max(2,round((x1-x0)/3.4))
    for i in range(n+1):
        x=x0+(x1-x0)*i/n;[silindir(P(x,y+d,0),P(x,y+d,H),.12,m) for d in(0,1.3)]
    for k in range(1,kat+1):
        z=H*k/(kat+.25);[silindir(P(x0-.3,y+d,z-.15),P(x1+.3,y+d,z-.15),.09,m) for d in(0,1.3)];[kP(x0-.4,x1+.4,y+.05+q*.42,y+.42+q*.42,z,z+.12,tahta('#dba968','#cf9a58'),.03) for q in range(3)]
    silindir(P(x0,y+1.35,.2),P(x0+(x1-x0)/n,y+1.35,H*.75),.07,m);x=x1-1.3;[silindir(P(x+q,y+2.2,0),P(x+q,y+1.4,H*.52),.09,mat('#e2b877',.7,.08)) for q in(-.42,.42)];[silindir(P(x-.42,y+2.2-.8*t,H*.52*t),P(x+.42,y+2.2-.8*t,H*.52*t),.07,mat('#e2b877',.7)) for t in(.15,.35,.55,.75,.92)]
    z=H/(kat+.25)+.12;torna([(.3,0),(.38,.6)],mat('#5e86a0',.4),P(x0+1.1,y+.6,z),18);silindir(P(x0+1.1,y+.6,z+.5),P(x0+1.1,y+.6,z+.56),.33,mat('#ff9f5a',.3))
def yigin(x,y):
    for k in range(3):[kP(x-1.6,x+1.6,y-.8+i*.5,y-.36+i*.5,.05+k*.28,.3+k*.28,tahta('#dba968','#cf9a58','#c48f4e'),.03) for i in range(3)]
def cuval(x,y):[kure(P(x+a,y+b,.45+c),(.62,.5,.5),mat('#d8c39a',.95,.08,3,kab=.4)) for a,b,c in((0,0,0),(1.0,.1,0),(.5,0,.7))]
def yap_(ad,w,h,ox,oy,ol=1):
    def k(f):
        for H in(0,1,2):model(f'koy_{ad}{H}',w,h,ox,oy,ol,kar=1)(lambda H=H:f(H))
        return f
    return k
def govde(W,D,H0,duvar,H,z0=.6):
    k=duvar if H==2 else SOLUK(duvar,.75 if H==0 else .35);kP(-W-.2,W+.2,-D-.2,D+.2,0,z0,mat('#b9a58c' if H else '#968975',.85,.12,kab=.3),.12);kP(-W,W,-D,D,z0,H0,mat(k,.8,.05 if H else .13,.6,kab=.1 if H else .35),.06)
    if H==0:
        for i in range(9):x=random.uniform(-W+.7,W-.7);z=random.uniform(z0+.4,H0-.6);kutuP(P(x,D+.02,z),(random.uniform(.35,.8),.04,random.uniform(.16,.4)),mat(random.choice(['#a5684a','#96593e']),.9,.14,kab=.3),.03)
        for i in range(5):x=random.uniform(-W+.5,W-.5);z=random.uniform(2,H0);boru([P(x,D+.05,z),P(x+.3,D+.05,z-.5),P(x+.1,D+.05,z-1.0),P(x+.45,D+.05,z-1.5)],.035,mat('#5d5348'))
    else:[kP(s*W-.22,s*W+.22,D-.25,D+.2,z0,H0,mat(BEY,.6,.04),.08) for s in(-1,1)]
    return mat(k,.8,.06)

@yap_('cesme',190,190,92,140)
def cesme(H):
    t=['#d8cdb8','#c9bca6','#e3d9c5'] if H==2 else['#a39a86','#8f8673','#b1a792'];S_=lambda:mat(random.choice(t),.8,.12,kab=.28);taban(6.2,3.2,4.8,'#d9ccb0' if H else '#b3a88f')
    for r in range(8):
        n=5
        for i in range(n+(r%2)):
            g=7.0/n;x=-3.5+(i+.5-(r%2)*.5)*g;q=g/2-.04
            if r%2 and i in(0,n):q/=2;x+=q if i==0 else -q
            if H==0 and r>=4+int(3.6*abs(sin(x*1.1+.7))):continue
            kP(x-q,x+q,-1.6,.3,.2+r*.82,.98+r*.82,S_(),.1)
    if H:
        kP(-4.0,4.0,-2.0,.7,6.75,7.3,mat(BEY if H==2 else '#cfc3ac',.7,.06,kab=.15),.12)
        for s,x0,x1 in((1,-4.0,0),(-1,0,4.0)):pass
        ucgen(.1,1,7.3,.1,S_());me=bpy.data.meshes.new('a');v=[P(x,y,z) for y in(-1.7,.5) for x,z in((-3.7,7.3),(3.7,7.3),(0,9.2))];me.from_pydata(v,[],[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)]);koy(me,Matrix(),mat(t[2],.7,.08,kab=.2),.12)
    # kemerli niş, çini, musluklar
    kP(-1.9,1.9,.25,.42,1.7,5.4,mat('#1f7f86' if H==2 else '#6f7f7c',.35,.1,2,parla=.7),.08)
    if H==2:
        for i in range(5):
            for j in range(5):kP(-1.75+i*.7,-1.12+i*.7,.4,.5,1.9+j*.68,2.5+j*.68,mat(['#f6f1e4','#2aa0a6','#17686f'][(i*2+j)%3],.2,.06,parla=.8),.03);(i+j)%2==0 and kure(P(-1.43+i*.7,.52,2.2+j*.68),(.13,.13,.13),mat('#e4475c',.3))
        kalpM(P(0,.72,8.05),.6,KIR('#d8344a'),.14)
    kP(-3.1,3.1,.3,3.2,.15,1.35,S_(),.18);kP(-2.65,2.65,.7,2.8,1.0,1.42,mat('#5a5347' if H==0 else '#8f8673',.9),.06)
    if H:kP(-2.6,2.6,.75,2.75,1.2,1.5,mat('#4bbcd8',.06,.1,1.5,parla=1),.04)
    for x in(-1.0,1.0):
        cubuk(P(x,.4,3.0),P(x,1.25,3.0),.13,ALT() if H else mat('#6d6a5c'));cubuk(P(x,1.25,3.0),P(x,1.3,2.7),.12,ALT() if H else mat('#6d6a5c'))
        if H==2:silindir(P(x,1.3,2.65),P(x,1.42,1.3),.1,mat('#bfeaf5',.05,0,parla=1,isik=.15),.15);[kure(P(x+random.uniform(-.35,.35),1.4+random.uniform(-.3,.3),1.38),.1,mat('#fff',.2,isik=.2),alt=2) for _ in range(7)]
    if H==0:yabani([(-4,2),(4,2.4),(-2,3.6),(3,3.5),(0,1.6)],34);moloz([(-4.3,3),(4.4,3.2),(1.5,4)])
    if H==1:iskelet(-4.4,4.4,1.1+2.4,7.6,2);cuval(-5.2,4.2)
    if H==2:bitki(-4.9,2.6,.95);bitki(4.9,2.6,.95);bayrak(P(-4,.7,7.2),P(4,.7,7.2),['#e4475c','#ffc32e','#1590a0','#ff8fb0'],9,.32,.9)

@yap_('okul',330,290,160,215)
def okul(H):
    W,D,Y=10,4,7.2;R=['#d8543f','#c74936','#e4654e'] if H==2 else['#9a6f5c','#8b6150','#a98070'];taban(W+2,D+1.6,D+4.6,'#d9ccb0' if H else '#aea58c');d=govde(W,D,Y,'#ffe9b8',H);ucgen(W-.05,D,Y-.1,3.6,d)
    cati(W+.7,D+1.1,Y,3.9,R,6,18,.42 if H==0 else .12 if H==1 else 0)
    # giriş kulesi, çan
    kP(-2.5,2.5,D-.2,D+1.5,0,9.2,mat('#fff3d6' if H==2 else SOLUK('#fff3d6',.7),.8,.06,kab=.12),.08);cati(3.1,1.9,9.2,2.3,R,4,6,.4 if H==0 else 0,0,D+.6);ucgen(2.4,1.3,9.1,1.9,d,0,D+.6)
    kapiD(0,D+1.5,.6,1.25,4.0,'#1f8f96',H);kP(-2.2,2.2,D+1.5,D+3.0,0,.35,mat('#cfc3ae',.8,.1,kab=.2),.1)
    for x in(-7.9,-4.9,4.9,7.9):pen(x,D,2.5,.85,2.6,'#1f8f96',H)
    if H:torna([(.75,0),(.68,.25),(.45,.6),(.38,1.0),(.1,1.2)],ALT(),P(0,D+2.45,7.1),24);kure(P(0,D+2.45,7.0),.17,mat('#7a4a28'));cubuk(P(0,D+1.4,8.35),P(0,D+2.5,8.35),.1,mat(KOYU))
    if H==2:
        kP(-1.95,1.95,D+1.5,D+1.7,5.15,6.4,mat('#17735c',.7,.05),.08);[kP(-1.4+i*.58,-1.05+i*.58,D+1.68,D+1.76,5.6,5.95,mat(['#fff','#ffd84d','#ff9fb6'][i%3],.6),.02) for i in range(6)]
        cubuk(P(9.4,D+3.2,0),P(9.4,D+3.2,11),.12,mat('#eef2f2',.4));kP(6.6,9.35,D+3.15,D+3.25,9.2,10.9,KIR('#e01f34'),.03)
        silindir(P(8.15,D+3.26,10.05),P(8.15,D+3.3,10.05),.46,BE());silindir(P(8.0,D+3.3,10.05),P(8.0,D+3.34,10.05),.37,KIR('#e01f34'));yildizM(P(7.45,D+3.33,10.05),.25,BE(),.03)
        # salıncak, seksek
        for x in(-10.4,-7.2):cubuk(P(x,D+2.9,0),P(x,D+2.2,4.2),.13,KIR('#ffb02e'));cubuk(P(x,D+1.6,0),P(x,D+2.2,4.2),.13,KIR('#ffb02e'))
        cubuk(P(-10.4,D+2.2,4.2),P(-7.2,D+2.2,4.2),.13,KIR('#ffb02e'))
        for x in(-9.6,-8.1):[cubuk(P(x+q,D+2.2,4.1),P(x+q,D+2.5,1.1),.035,mat('#7d8f9b')) for q in(-.3,.3)];kP(x-.45,x+.45,D+2.25,D+2.75,1.0,1.13,KIR(),.04)
        for i in range(5):kP(3.5+i*.95,4.3+i*.95,D+3.2,D+4.0,.17,.2,mat(['#ff9fb6','#ffd84d','#8fdcec','#a5dd5e','#c9a6f5'][i],.8),.02)
        bitki(-3.4,D+2.2,.95);bitki(3.4,D+2.2,.95)
    if H==0:yabani([(-9,6),(-5,5.4),(4,5.4),(8,6),(10,3),(-1,7)],60);moloz([(-6,7),(6,6.8),(9,7)])
    if H==1:iskelet(3.2,10.4,D+.5,7.6,2);yigin(-6.8,D+2.6);cuval(-3.6,D+3.2)

@yap_('degirmen',230,330,112,265)
def degirmen(H):
    K_=['#f7efe0','#efe5d2','#fdf7ea'] if H==2 else['#b7ab95','#a59983','#c5baa6'];taban(6.4,4.6,6.2,'#d9ccb0' if H else '#aea58c')
    for r in range(11):
        z=.2+r*1.12;R=4.3-r*.17;n=16
        for i in range(n):
            a=(i+(r%2)*.5)*2*pi/n
            if H==0 and r>6 and random.random()<.13*(r-5):continue
            kutu(Vector((R,0,z+.56))-Vector((.4,R*pi/n-.03,.53)),Vector((R,0,z+.56))+Vector((.4,R*pi/n-.03,.53)),mat(random.choice(K_),.85,.07,kab=.22),.12).matrix_world=Matrix.Rotation(a,4,'Z')@Matrix.Translation((R,0,z+.56))
    silindir((0,0,0),(0,0,12.3),3.9,mat(SOLUK('#f0e6d3',.5) if H else '#4b453c',.9),2.3)
    if H:
        k=['#2b8f96','#23808a','#36a0a6'] if H==2 else['#8a7a68','#7a6b5a','#98897a'];torna([(3.1,12.4),(2.4,13.9),(1.2,15.4),(.15,16.3)],mat(k[0],.7,.1),n=40)
        for r in range(6):
            t=r/6;R=3.25*(1-t)+.25
            for i in range(20):a=(i+(r%2)*.5)*2*pi/20;p=don2(R,a,12.45+t*3.9);kure(p,(.24,R*.19,.42),mat(random.choice(k),.6,.1),Euler((0,-.55,a)),2)
        kure((0,0,16.5),.3,ALT())
    r=4.25;kapiD2(H,r);yuvPen(P(0,3.35,7.6),.95,'#ffe9a0' if H==2 else '#8fb4bb' if H else '#2c2a2c',BEY if H==2 else '#a89880',isik=.4 if H==2 else 0)
    # kanatlar
    g=P(0,3.7,11.4);silindir(P(0,2.4,11.4),P(0,4.2,11.4),.38,mat(KOYU,.6));M=yonM()
    for i in range(4 if H<2 else 0):
        a=i*pi/2+.45;u=YAN*cos(a)+Z*sin(a);v=-YAN*sin(a)+Z*cos(a);L=6.2 if H else(3.0 if i in(0,3) else 5.2);c=P(0,4.1,11.4);cubuk(c,c+u*L,.13,mat('#8a5a34' if H else '#6f6253',.7,.1))
        if H==0 and i==2:continue
        s=[0,.22,.44,.66,.88];[cubuk(c+u*(1.2+q*(L-1.3)),c+u*(1.2+q*(L-1.3))+v*1.45,.06,mat('#a86c3a',.7)) for q in s];cubuk(c+u*1.2+v*1.45,c+u*L*.93+v*1.45,.06,mat('#a86c3a',.7))
        if H:me=bpy.data.meshes.new('b');me.from_pydata([c+u*1.25+v*.1+ON*.08,c+u*L*.95+v*.1+ON*.08,c+u*L*.95+v*1.4+ON*.22,c+u*1.25+v*1.4+ON*.22],[],[(0,1,2,3)]);o=koy(me,Matrix(),mat('#fffaf0' if H==2 else '#d6cab4',.85,.05) if i%2 or H==1 else KIR('#e4586a'));o.modifiers.new('s','SOLIDIFY').thickness=.07
    kure(g+ON*.75,.42,ALT() if H==2 else mat('#6d6a5c'))
    if H==2:cuval(3.6,4.7);cuval(-5.0,4.4);bitki(-3.0,5.2,.8);simge('bugday',P(5.6,3.6,1.2),.5)
    if H==0:yabani([(-5,4),(4.6,4),(0,5.8),(-3,5.4),(5.6,1)],50);moloz([(4.5,4.8),(-4,5.4),(1.5,6)])
    if H==1:iskelet(-5.2,-.2,4.0,9.6,3);yigin(4.2,4.7)
def don2(r,a,z):return Vector((cos(a)*r,sin(a)*r,z))
def kapiD2(H,r):
    kapi(r,1.2,3.9,'#1f8f96' if H==2 else '#8a7a66' if H else '#3a342f',BEY if H==2 else '#a89880',.2)
    if H==0:[kutuP(P(0,r+.75,1.4+i*1.1),(1.6,.08,.2),tahta('#8a6a48'),.04,0,(0,q,0)) for i,q in((0,.18),(1,-.14))]

@yap_('iskele',330,230,150,130)
def iskele(H):
    m=(lambda:tahta('#cf9656','#c18745','#dba768')) if H==2 else(lambda:tahta('#8f7a60','#7f6b53','#9d886d'));e=KAR[1]
    for i in range(17):
        x=-8+i*1.0
        if H==0 and i in(4,5,9,13):continue
        kutuP(P(x,0,1.35),(.46,2.5,.14),m(),.05,random.uniform(-.06,.06) if H==0 else 0,(0,0,random.uniform(-.05,.05) if H==0 else 0))
    for i in range(7):
        x=3.2+i*.98
        if H==0 and i in(2,5):continue
        kP(3.0+i*0,8.6,2.6+i*.95,3.45+i*.95,1.2,1.48,m(),.05) if i<6 else None
    for x in(-8,-4,0,4,8):[silindir(P(x,y,-1.2),P(x,y,2.6 if not(H==0 and x in(-4,4)) else 1.9),.3,mat('#7a5534' if H else '#61503e',.8,.14,kab=.3)) for y in(-2.3,2.3)]
    [silindir(P(x,y,-1.2),P(x,y,2.6),.3,mat('#7a5534' if H else '#61503e',.8,.14,kab=.3)) for x,y in((3.2,8.0),(8.4,8.0),(3.2,5.2),(8.4,5.2))]
    if H:
        for y in(-2.3,2.3):[boru([P(a,y,2.3),P(a+2,y,1.75),P(a+4,y,2.3)],.09,mat('#e6d3a8',.8)) for a in((-8,-4,0,4) if y<0 else(-8,-4,0))]
    if H==2:
        # balıkçı kulübesi, ağ, fener, kayık
        kP(-7.6,-3.0,-2.2,1.0,1.5,5.0,mat('#4fa9b8',.75,.09,kab=.15),.08);[kP(-7.65,-2.95,1.0,1.06,1.7+i*.55,1.76+i*.55,mat('#3b8c9a',.7),.01) for i in range(6)];cati(2.8,2.2,5.0,1.7,['#f2ece0','#e6dfd0','#fff8ec'],4,6,0,-5.3,-.6);kapiD(-6.1,1.0,1.5,.7,2.5,'#fff3d6',2);pen(-4.2,1.0,2.7,.6,1.2,'#e4475c',2)
        halka(P(-5.2,1.35,4.35),.55,.17,KIR('#e4475c'),yonM()@Matrix.Rotation(pi/2,3,'X'));cubuk(P(8.4,8.0,2.4),P(8.4,8.0,5.0),.14,mat('#33505a',.4));torna([(.35,0),(.45,.9),(.55,.95),(.1,1.4)],mat('#ffe39a',.3,isik=1.1),P(8.4,8.0,5.0),6)
        for i in range(3):simge(['sazan','levrek','alabalik'][i],P(.2+i*1.5,-1.9,3.1),.32)
        cubuk(P(-.8,-1.9,4.0),P(4.2,-1.9,4.0),.08,mat(KOYU));[cubuk(P(x,-1.9,1.4),P(x,-1.9,4.0),.1,mat(KOYU)) for x in(-.8,4.2)]
        kayik(P(-1.5,5.6,.2),['#e4475c','#fff3d6']);torna([(.5,0),(.62,.5),(.5,1.1)],tahta(),P(6.8,3.6,1.5),20);torna([(.5,0),(.62,.5),(.5,1.1)],tahta(),P(7.6,4.8,1.5),20)
    if H==1:yigin(-5.4,-.4);iskelet(3.4,8.2,5.4,5.0,1);cuval(1,.4)
    if H==0:kayik(P(-2,5.4,-.1),['#8b8274','#7a7265'],.25);yabani([(-8.6,2.6),(-8.8,-1)],16)
def kayik(p,k,yat=0):
    v=[];f=[];n=12;p=Vector(p)
    for i in range(n+1):
        t=i/n*2-1;w=1.5*math.sqrt(max(0,1-abs(t)**2.6))+.03;h=.35*t*t
        for y,z in((-w,1.25+h),(-w*.7,.3+h*.5),(0,.02+h*.6),(w*.7,.3+h*.5),(w,1.25+h)):v.append(p+YAN*t*4.1+ON*(y+z*yat)+Z*z)
    f=[(i*5+q,i*5+5+q,i*5+6+q,i*5+1+q) for i in range(n) for q in range(4)];me=bpy.data.meshes.new('k');me.from_pydata(v,[],f);me.update();[setattr(q,'use_smooth',True) for q in me.polygons];o=koy(me,Matrix(),mat(k[0],.5,.08));o.modifiers.new('s','SOLIDIFY').thickness=.16
    for q in(0,4):boru([v[i*5+q]+Z*.06 for i in range(n+1)],.12,mat(k[1],.5))
    for t in(-.42,.32):kutuP(p+YAN*t*4+Z*.95,(.36,1.3,.08),tahta(),.04)
    if not yat:cubuk(p+P(-1.4,1.9,1.4),p+P(2.0,-1.2,1.5),.08,tahta('#d9a968'));kureP(p+P(-1.7,2.1,1.35),(.55,.2,.1),tahta('#d9a968'))

@yap_('cay',300,250,146,180)
def cay(H):
    taban(12.4,7.0,8.2,'#d2b98c' if H else '#a99d7c')
    # çınar
    G_=['#4f9e3a','#6cbb48','#3f8a35'] if H==2 else['#7f8a4a','#93995a','#6c7a40'];silindir(P(-7,-3.4,0),P(-6.8,-3.4,6),.95,mat('#8a6b4e',.85,.16,kab=.6),.6);[cubuk(P(-6.8,-3.4,5),P(-6.8+a,-3.4+b,8),.34,mat('#8a6b4e',.85,.14)) for a,b in((-2,.6),(1.9,.5),(.2,-1))]
    for x,y,z,r in((-9.2,-3,8.6,2.6),(-4.8,-3.2,8.8,2.8),(-7,-2.6,10.6,2.9)):cali(P(x,y,z),(r,r,r*.8),70 if H else 34,G_,0)
    # çay ocağı
    kP(1.5,9.8,-5.4,-1.6,.18,5.4,mat('#e8f1e0' if H==2 else SOLUK('#e8f1e0',.7),.8,.06,kab=.12),.08);cati(4.8,2.7,5.4,2.0,['#3f9a63','#358a57','#4cab70'] if H==2 else['#7f8b74','#727e68','#8d9982'],4,9,.42 if H==0 else 0,5.65,-3.5);kapiD(3.2,-1.6,.2,.9,3.6,'#a5402f',H)
    kP(4.9,9.2,-1.7,-1.4,2.2,4.4,mat('#5b4634',.8) if H else mat('#2c2a2c',.9),.05);kP(4.7,9.4,-1.7,-.7,1.95,2.25,tahta(),.06)
    if H==2:tente(4.8,9.3,-1.5,4.9,'#d8344a',7,1.7);simge('demlicay',P(7,-.3,6.9),.75);[torna([(.28,0),(.2,.3),(.27,.6)],mat('#b5381c',.1,.05,parla=1),P(5.6+i*.7,-1.05,2.25),16) for i in range(3)];semaver(P(8.4,-1.1,2.25),.62)
    M=[(-7.6,2.0),(-2.4,1.0),(2.6,3.2),(-4.4,5.6),(8.0,3.4)]
    for i,(x,y) in enumerate(M):
        if H==0 and i in(1,4):continue
        t=tahta('#c98a48') if H==2 else mat('#857560',.85,.12);silindir(P(x,y,0),P(x,y,1.75),.16,t);silindir(P(x,y,1.75),P(x,y,1.95),1.3,mat(['#fff3f0','#eef8f8'][i%2] if H==2 else '#93836c',.7,.05))
        if H==2:halka(P(x,y,1.9),1.3,.1,KIR(['#e4475c','#1590a0'][i%2]));[torna([(.2,0),(.13,.22),(.19,.42)],mat('#b5381c',.1,.05,parla=1),P(x+q,y+.2,1.97),14) for q in(-.55,.5)];torna([(.16,0),(.2,.3)],mat('#fff'),P(x,y-.3,1.97),12);cicek(P(x,y-.3,2.4),.2,['#ff8fa8','#ffd24a'][i%2])
        for s in(-1,1):
            if H==0 and s==1:continue
            k=x+s*2.0;silindir(P(k,y+.1,1.0),P(k,y+.1,1.14),.52,tahta() if H else mat('#7b6b56'));[cubuk(P(k+a,y+.1+b,0),P(k+a*.8,y+.1+b*.8,1.0),.07,mat(KOYU)) for a in(-.35,.35) for b in(-.3,.3)]
    if H==2:
        L=[P(-4.8,-2.4,6.4),P(1.6,-1.4,6.0)];boru([L[0],(L[0]+L[1])/2-Z*1.0,L[1]],.05,mat('#5b4634'));[kure(L[0]+(L[1]-L[0])*t-Z*(.95*4*t*(1-t)*.55+.25),.24,mat(['#ffd45e','#ff9f7a','#9fe0e6'][i%3],.3,isik=1.0)) for i,t in enumerate((.1,.25,.4,.55,.7,.85))];bitki(-11,3.6,.9);bitki(11,1.2,.9)
    if H==0:yabani([(-9,4),(0,4),(5,1),(9,5),(-3,3),(3,6)],70);moloz([(6,.6),(-1,6)])
    if H==1:iskelet(1.7,9.6,-1.2,5.6,1);yigin(-9,6);cuval(4.4,6.2)
def semaver(p,s):p=Vector(p);torna([(.5*s,0),(.35*s,.3*s),(.75*s,.8*s),(.95*s,1.6*s),(.7*s,2.3*s),(.45*s,2.5*s),(.3*s,3.0*s)],ALT(),p,28);kure(p+Z*3.35*s,(.45*s,.45*s,.38*s),mat('#fff3f0',.2,parla=.8));cubuk(p+ON*.8*s+Z*1.2*s,p+ON*1.4*s+Z*1.1*s,.12*s,ALT());[halka(p+YAN*q*1.0*s+Z*1.7*s,.3*s,.08*s,ALT(),yonM()@Matrix.Rotation(pi/2,3,'X')) for q in(-1,1)]

@yap_('istasyon',360,260,172,170)
def istasyon(H):
    W,D,Y=9,3.2,6.6;taban(15.4,D+2,D+3.6,'#cfc3ae' if H else '#a0967f');d=govde(W,D,Y,'#f6d9c4',H);ucgen(W-.05,D,Y-.1,3.0,d);cati(W+.7,D+1,Y,3.2,['#3b6f8f','#33627f','#467d9f'] if H==2 else['#75808a','#68737d','#838e98'],5,17,.42 if H==0 else .1 if H==1 else 0)
    kapiD(0,D,.6,1.3,3.9,'#7a3b2a',H);[pen(x,D,2.4,.9,2.4,'#3b6f8f',H) for x in(-6.6,-3.6,3.6,6.6)]
    # peron saçağı
    m=mat('#2f5f55' if H else '#6f6a5e',.5,.06,parla=.5)
    for x in(-12.5,12.5):[cubuk(P(x+q,D+1.4,.2),P(x+q,D+1.4,4.6),.16,m) for q in(-1.4,1.4)];(H or x<0) and (kP(x-2.5,x+2.5,D-.8,D+3.0,4.6,4.85,mat('#3b6f8f' if H==2 else '#8b8f8c',.6,.08),.08))
    # kule saati
    kP(-1.7,1.7,-1.2,2.0,8.4,12.0,mat('#fff1df' if H==2 else SOLUK('#fff1df',.7),.8,.06),.08);cati(2.3,2.1,12.0,2.0,['#3b6f8f','#33627f','#467d9f'] if H==2 else['#75808a','#68737d'],3,5,.3 if H==0 else 0,0,.4);silindir(P(0,2.0,10.3),P(0,2.2,10.3),1.25,BE() if H else mat('#8d877a'));halka(P(0,2.2,10.3),1.25,.15,mat(KOYU),yonM()@Matrix.Rotation(pi/2,3,'X'))
    if H:cubuk(P(0,2.35,10.3),P(.55,2.35,10.75),.08,mat('#26211f'));cubuk(P(0,2.35,10.3),P(-.1,2.35,11.2),.06,mat('#26211f'))
    if H==2:
        kP(-2.6,2.6,D+.2,D+.45,5.0,6.1,mat('#17415c',.5,.04),.1);[kP(-2.2+i*.5,-1.88+i*.5,D+.43,D+.5,5.4,5.75,mat('#fff',.5),.02) for i in range(9) if i!=4]
        for x in(-12.5,12.5):kP(x-1.6,x+1.6,D+.4,D+1.2,1.2,1.42,tahta('#cf8f50'),.06);kP(x-1.6,x+1.6,D+.3,D+.5,1.6,2.4,tahta('#cf8f50'),.06);[kP(x+q-.1,x+q+.1,D+.4,D+1.1,.2,1.2,mat('#33505a'),.03) for q in(-1.2,1.2)]
        for i,(x,k) in enumerate(((-4.6,'#b5552e'),(-3.9,'#2a7a86'),(5.6,'#8a5a34'))):kP(x-.6,x+.6,D+1.6,D+2.2,.2,1.2+i%2*.4,mat(k,.5,.08),.12);kP(x-.62,x+.62,D+1.85,D+1.95,.2,1.22+i%2*.4,mat('#f0d9a0'),.02)
        [bitki(x,D+1.6,.85) for x in(-8.6,8.6)];bayrak(P(-9.5,D+1.2,6.2),P(-2.6,D+.6,6.6),['#e4475c','#ffc32e','#1590a0'],8,.3,.6);bayrak(P(2.6,D+.6,6.6),P(9.5,D+1.2,6.2),['#e4475c','#ffc32e','#1590a0'],8,.3,.6)
    if H==0:yabani([(-12,4.6),(-6,5),(5,5),(12,4),(9,5)],64);moloz([(12,3),(-3,6),(7,6)])
    if H==1:iskelet(-9.4,-1.8,D+.4,7.0,2);yigin(6,D+2.0);cuval(11.6,D+1.6)

@yap_('muze',300,250,146,175)
def muze(H):
    W,D,Y=9,4,7;t='#f2e9da' if H==2 else SOLUK('#f2e9da',.75 if H==0 else .4);taban(W+2.4,D+1,D+4.4,'#d9ccb0' if H else '#aea58c');d=govde(W,D,Y,'#e9ddf0' if H==2 else '#e9ddd0',H,1.4)
    for i in range(4):kP(-5.6-(3-i)*.5,5.6+(3-i)*.5,D,D+4.0-i*.8,i*.35,(i+1)*.35,mat(t,.7,.06,kab=.12),.08)
    for i,x in enumerate((-4.6,-1.75,1.75,4.6)):
        h=Y-.2 if not(H==0 and i==2) else 3.4;torna([(.72,1.4),(.72,1.7),(.5,1.9),(.44,h-.7),(.7,h-.4),(.72,h)],mat(t,.6,.05),P(x,D+1.2,0),28)
    if H==0:cubuk(P(3.6,D+3.6,.6),P(6.8,D+3.0,.5),.5,mat(t,.7,.1))
    kP(-6.1,6.1,D-.2,D+2.0,Y-.2,Y+.75,mat(t,.6,.05),.1);me=bpy.data.meshes.new('a');v=[P(x,y,z) for y in(D-.1,D+1.95) for x,z in((-6.1,Y+.75),(6.1,Y+.75),(0,Y+3.5))];me.from_pydata(v,[],[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)]);koy(me,Matrix(),mat(t,.65,.06),.1)
    ucgen(W-.05,D,Y-.1,2.5,d);cati(W+.6,D+.9,Y,2.8,['#8a5bb0','#7c4fa2','#986abd'] if H==2 else['#857d8c','#77707e','#938b9a'],5,16,.4 if H==0 else .1 if H==1 else 0)
    kapiD(0,D,1.4,1.2,4.0,'#6b3f8f',H);[pen(x,D,2.9,.75,2.5,'#8a5bb0',H) for x in(-7.4,7.4)]
    if H==2:
        halka(P(0,D+2.15,Y+1.75),.72,.14,ALT(),yonM()@Matrix.Rotation(pi/2,3,'X'));simge('m_amfora',P(0,D+2.2,Y+1.75),.26)
        for x,k in((-3.2,'#8a5bb0'),(3.2,'#e0a92e')):kP(x-.55,x+.55,D+1.75,D+1.85,2.6,6.4,mat(k,.8,.05),.03);yildizM(P(x,D+1.95,5.2),.34,BE(),.05)
        bitki(-8.2,D+2.8,1.05);bitki(8.2,D+2.8,1.05);torna([(1.0,0),(1.0,1.1),(1.15,1.25)],mat(t,.6),P(-10.2,D+3.0,0),24);simge('m_ammonit',P(-10.2,D+3.0,2.35),.42)
    if H==0:yabani([(-9,6),(9,6),(-7,7),(2,8),(7,5)],56);moloz([(-4,8),(5,8),(8,7)])
    if H==1:iskelet(-6.4,6.4,D+2.4,8.2,2);cuval(8.6,D+2.8);yigin(-9,D+2.4)

@yap_('konak',360,330,172,245)
def konak(H):
    W,D=9.6,4.4;taban(W+3.4,D+1,D+5.2,'#dccba6' if H else '#a79d80');d=govde(W,D,6.2,'#fff4e2',H);W2=W+.8;k='#a9d8cf' if H==2 else SOLUK('#a9d8cf',.8 if H==0 else .45)
    kP(-W2,W2,-D-.3,D+.8,6.2,6.7,tahta('#8a5a34') if H else mat('#75654f'),.08);kP(-W2+.1,W2-.1,-D-.2,D+.7,6.7,12.0,mat(k,.75,.06,.7,kab=.12),.07)
    for x in(-W2+.15,-3.6,3.6,W2-.15):kP(x-.2,x+.2,D+.6,D+.95,6.6,12.0,tahta('#8a5a34') if H else mat('#75654f'),.05)
    # cumba
    kP(-3.0,3.0,D+.6,D+2.5,6.4,11.6,mat('#fff4e2' if H==2 else SOLUK('#fff4e2',.7),.75,.05),.08);[boru([P(x,D+.6,4.6),P(x,D+1.4,5.2),P(x,D+2.2,6.4)],.2,mat('#8a5a34' if H else '#6b5c49')) for x in(-2.5,2.5)];[pen(x,D+2.5,7.7,.62,2.5,'#1f8f96' if H==2 else '#777',H if H<2 else 1) for x in(-1.75,0,1.75)]
    ucgen(W2-.15,D+.3,11.9,3.5,mat(k,.75,.06),0,.2);cati(W2+.8,D+1.6,12.0,4.0,['#c9573d','#b94b33','#d8674b'] if H==2 else['#94705f','#856253','#a48070'],6,18,.4 if H==0 else .1 if H==1 else 0,0,.2);kP(5.2,6.5,-1.0,.3,13,17.4,mat('#c98a6a' if H else '#85705f',.85,.12,kab=.3),.08);H and kP(5.0,6.7,-1.2,.5,17.3,17.7,BE(),.08)
    kapiD(0,D,.6,1.5,4.4,'#8a3b2a',H);[pen(x,D,2.4,.95,2.6,'#1f8f96',H) for x in(-7.0,-4.0,4.0,7.0)];[pen(x,D+.7,8.0,.8,2.6,'#1f8f96',H) for x in(-8.2,-5.4,5.4,8.2)]
    [kP(-2.4+i*.25,2.4-i*.25,D,D+2.4-i*.75,i*.22,(i+1)*.22,mat('#d8ccb6' if H else '#93897a',.8,.08),.06) for i in range(3)]
    if H==2:
        for s in(-1,1):
            [cali(P(s*(10.8),D-.6+z*.1,1.0+z*1.35),(1.0,.9,1.0),26,('#4f9e3a','#5fae45','#3f8a35'),0) for z in range(7)];[gulcuk_(P(s*(10.8+random.uniform(-.7,.5)),D+.5,1+random.random()*8.5)) for _ in range(14)];bitki(s*3.3,D+2.2,1.0)
            for i in range(5):x=s*(4.6+i*1.75);kP(x-.12,x+.12,D+4.2,D+4.4,0,1.9,BE(),.05);kure(P(x,D+4.3,2.0),.2,BE())
            kP(min(s*4.4,s*11.8),max(s*4.4,s*11.8),D+4.22,D+4.38,.6,.8,BE(),.04);kP(min(s*4.4,s*11.8),max(s*4.4,s*11.8),D+4.22,D+4.38,1.3,1.5,BE(),.04)
            [cicek(P(s*(4.6+i*.85),D+3.4,.6+i%2*.25),.36,['#ef4d63','#ffd24a','#ff8fa8','#fff'][i%4]) for i in range(9)];[kure(P(s*(4.6+i*.85),D+3.4,.25),.42,yes(),alt=2) for i in range(9)]
        kalpM(P(0,D+2.75,10.9),.42,KIR('#d8344a'),.08)
    if H==0:yabani([(-10,6),(-5,6),(5,6),(10,6),(-2,8),(3,8),(8,8)],90);moloz([(-7,8),(7,7),(2,9)])
    if H==1:iskelet(-10.8,-3.4,D+1.3,12.4,3);yigin(6.5,D+3.2);cuval(3.6,D+3.4)
def gulcuk_(p):kure(p,.3,mat(random.choice(['#ff6f8f','#ffa3b8','#e4475c']),.6,.1),alt=2)

# ---- tren: lokomotif ve iki vagon ayrı resim ----
def teker(x,y,r,k='#c0304c'):silindir(P(x,y,r),P(x,y+.3,r),r,mat('#2b3338',.4));silindir(P(x,y+.28,r),P(x,y+.4,r),r*.72,mat(k,.45));silindir(P(x,y+.35,r),P(x,y+.5,r),r*.22,ALT())
@model('koy_loko',240,180,110,130)
def loko():
    ZEMIN[0]=1;K=mat('#17735c',.35,.05,parla=.7);Q=KIR('#d8344a');kP(-7.5,8,-1.8,1.8,1.3,2.0,mat('#33424a',.5),.1);silindir(P(-1.5,0,3.9),P(6.4,0,3.9),1.75,K);silindir(P(6.4,0,3.9),P(6.9,0,3.9),1.85,mat('#33424a',.4));[halka(P(x,0,3.9),1.8,.13,ALT(),yonM()@Matrix.Rotation(pi/2,3,'Y')) for x in(-.6,2.2,5.0)]
    kP(-7.2,-1.6,-2.0,2.0,2.0,6.9,Q,.12);kP(-7.7,-1.1,-2.4,2.4,6.9,7.35,K,.14);[kP(x-.95,x+.95,1.95,2.12,4.2,6.3,CAMI(),.08) for x in(-5.8,-3.2)];kP(-7.2,-1.6,1.98,2.1,3.3,3.55,ALT(),.03)
    torna([(.65,5.4),(.6,6.9),(1.05,7.7),(1.1,8.0),(.7,8.0)],mat('#33424a',.4),P(4.9,0,0));torna([(.62,5.5),(.62,6.0),(.3,6.5)],ALT(),P(1.6,0,0));kure(P(7.2,0,5.0),.55,mat('#fff0b0',.2,isik=1.2));[teker(x,1.7,1.05) for x in(-5.9,-3.4)];[teker(x,1.7,.85) for x in(1.0,3.4,5.8)];cubuk(P(-5.9,2.25,.95),P(3.4,2.25,.85),.13,mat('#c9d2d6',.3))
    v=[P(7.9,-1.8,1.5),P(7.9,1.8,1.5),P(9.4,0,.25),P(7.9,-1.8,.25),P(7.9,1.8,.25)];me=bpy.data.meshes.new('m');me.from_pydata(v,[],[(0,1,2),(3,2,4),(0,2,3),(1,4,2),(0,3,4,1)]);koy(me,Matrix(),ALT(),.05)
for i,(k,c) in enumerate((('#2c86a8','#ffe9b8'),('#e0982e','#fff3dc'))):
    @model(f'koy_vagon{i}',220,150,104,105)
    def vagon(k=k,c=c):
        ZEMIN[0]=1;kP(-7.6,7.6,-1.9,1.9,1.2,1.8,mat('#33424a',.5),.1);kP(-7.3,7.3,-2.0,2.0,1.8,6.3,mat(k,.4,.05,parla=.6),.14);kP(-7.3,7.3,1.96,2.08,3.0,3.3,mat(c,.5),.03);kP(-7.7,7.7,-2.35,2.35,6.3,6.75,mat(c,.5,.04),.16)
        [(kP(x-1.05,x+1.05,1.95,2.12,3.7,5.7,mat(c,.5),.06),kP(x-.85,x+.85,2.05,2.2,3.9,5.5,CAMI(),.05)) for x in(-5.4,-1.8,1.8,5.4)];[teker(x,1.7,.85,'#e9dfc8') for x in(-5.6,-3.4,3.4,5.6)];cubuk(P(-9,0,1.5),P(9,0,1.5),.16,mat('#33424a'))
# ---- çocuklar: koy_cocuk<no><adım> ----
import komsular
def cocuk(i,f):
    ten,sac,giy,alt,uz=[('#f3c7a2','#5b3418','#ffb92e','#2b6f8f',0),('#e3a67a','#3b2417','#ff8fb0','#8a5bd0',1),('#f3c5a0','#a5522a','#43b0a0','#d8543f',0)][i];T_=mat(ten,.55,.03);H=mat(sac,.6,.1,3,kab=.2);G=mat(giy,.7,.05)
    for q in(-1,1):b=.5*q if f else 0;cubuk(P(q*.36,b,.25),P(q*.32,0,1.6),.24,mat(alt,.7));kureP(P(q*.36,b+.16,.16),(.3,.42,.18),mat('#fff',.5));cubuk(P(q*.72,0,2.6),P(q*1.05,-b*.9+.2,1.75),.19,G);kure(P(q*1.07,-b*.9+.25,1.6),.2,T_)
    torna([(.72,1.35),(.78,1.5),(.7,2.3),(.46,2.95)],G,n=28)
    if uz:torna([(1.05,1.15),(.72,2.0)],G,n=28)
    c=P(0,.05,4.05);kure(c,(1.1,1.1,1.05),T_,alt=4);kure(c-ON*.22+Z*.2,(1.16,1.16,1.06),H,alt=4)
    for q in(-1,1):kureP(c+YAN*q*.38+ON*1.02-Z*.05,(.13,.08,.19),mat('#2b1d18',.12,parla=.9));kureP(c+YAN*q*.62+ON*.86-Z*.35,(.2,.07,.13),mat('#f08d7c',.8));uz and kure(c+YAN*q*1.2+Z*.3,(.42,.42,.55),H);uz and kure(c+YAN*q*1.02+Z*.55,.17,KIR())
    boru([c+YAN*x+ON*y+Z*z for x,y,z in((-.24,1.02,-.4),(0,1.04,-.5),(.24,1.02,-.4))],.05,mat('#a8433a'))
    [kureP(c+YAN*a*.32+ON*.74+Z*.72,(.34,.26,.26),H,0,(0,a*.3,0)) for a in(-2,-1,0,1,2)]
    if i==0:kP(-.5,.5,-1.15,-.62,1.7,2.8,KIR(),.14)
for i in range(3):
    for f in(0,1):model(f'koy_cocuk{i}{f}',40,64,20,54)(lambda i=i,f=f:cocuk(i,f))
# ---- meydan parçaları ----
@model('koy_agac',110,140,55,118,kar=1)
def agac_():
    silindir((0,0,0),(0,0,4.4),.6,mat('#8a6b4e',.85,.16,kab=.6),.38);[cali(P(x,y,z),(r,r,r*.85),60,('#4f9e3a','#6cbb48','#3f8a35'),0) for x,y,z,r in((-1.5,.2,5.6,2.1),(1.5,0,5.8,2.2),(0,.2,7.6,2.3))]
@model('koy_lamba',46,110,23,100,kar=1)
def lamba_():
    d=mat('#2f5f55',.4,.05,parla=.6);torna([(.6,0),(.55,.3),(.2,.7),(.14,6.2)],d,n=18);boru([P(0,0,6.1),P(.5,0,6.9),P(1.2,0,6.7)],.12,d);torna([(.2,5.5),(.55,5.6),(.35,6.4),(.1,6.6)],mat('#ffe39a',.3,isik=1.1),P(1.2,0,0),8);torna([(.62,6.4),(.12,6.85)],d,P(1.2,0,0),8)
@model('koy_pazar',180,150,86,112,kar=1)
def pazar_():
    taban(6.2,2.6,3.4);[cubuk(P(x,y,.1),P(x,y,5.4 if y<0 else 4.7),.14,tahta()) for x in(-4.8,4.8) for y in(-1.8,1.6)];tente(-5.2,5.2,-1.9,6.1,'#17938f',11,4.6);kP(-4.6,4.6,.2,1.9,.2,1.9,tahta('#c98a48'),.08);kP(-4.9,4.9,0,2.2,1.9,2.15,tahta('#dba768'),.06)
    for i,k in enumerate(('elma','domates','havuc','limon','peynir')):kP(-4.4+i*1.8,-2.9+i*1.8,.4,2.0,2.15,2.6,tahta('#a86c3a'),.04);simge(k,P(-3.65+i*1.8,1.2,3.0),.26)
@model('koy_pano',90,110,45,96,kar=1)
def pano_():
    [cubuk(P(x,0,0),P(x,0,5.8),.2,tahta('#8a5a34')) for x in(-2.7,2.7)];kP(-2.7,2.7,-.12,.12,2.2,5.6,tahta('#c98a48'),.08);cati(3.4,1.0,5.7,1.0,['#d8543f','#c74936'],2,7);[kutuP(P(x,.18,z),(.62,.04,.5),mat(k,.8,.03),.03,0,(0,r,0)) for x,z,k,r in((-1.5,4.4,'#fff',.08),(.1,4.5,'#ffe9a0',-.1),(1.6,4.3,'#ffd3dc',.12),(-1.0,3.0,'#d9f1ee',-.06),(1.0,2.95,'#fff',.05))];kalpM(P(.1,.3,4.5),.24,KIR(),.04)
@model('koy_kanat',150,150,75,75)
def kanat_():
    # kameraya dönük çizilir, oyunda döndürülür
    from ikonlar import F
    ZEMIN[0]=0
    for i in range(4):
        a=i*pi/2;u=F(cos(a),sin(a));v=F(-sin(a),cos(a));n=F(0,0,1);L=6.4;cubuk(F(0,0),u*L,.15,mat('#8a5a34',.7,.1));[cubuk(u*(1.2+q*(L-1.3)),u*(1.2+q*(L-1.3))+v*1.5,.07,mat('#a86c3a',.7)) for q in(0,.22,.44,.66,.88,.97)];cubuk(u*1.2+v*1.5,u*L*.97+v*1.5,.08,mat('#a86c3a',.7))
        me=bpy.data.meshes.new('b');me.from_pydata([u*1.25+v*.12+n*.08,u*L*.95+v*.12+n*.08,u*L*.95+v*1.42+n*.22,u*1.25+v*1.42+n*.22],[],[(0,1,2,3)]);o=koy(me,Matrix(),mat('#fffaf0',.85,.05) if i%2 else KIR('#e4586a'));o.modifiers.new('s','SOLIDIFY').thickness=.07
    kure(F(0,0,.2),.5,ALT())
@model('koy_ray',96,44,48,22)
def ray_():
    ZEMIN[0]=0;[kP(-4.45+i*1.6,-3.55+i*1.6,-1.7,1.7,0,.22,tahta('#7a5534','#6b4a2e','#86603d'),.05) for i in range(6)];[kP(-4.8,4.8,y-.13,y+.13,.2,.5,mat('#9fadb4',.3,.05,parla=.9),.03) for y in(-1.1,1.1)]
@model('koy_isaret',60,90,30,78,kar=1)
def isaret_():
    cubuk(P(0,0,0),P(0,0,6),.2,tahta('#8a5a34'));[levhaP([(-2.2*s,z),(1.8*s,z),(2.6*s,z+.5),(1.8*s,z+1.0),(-2.2*s,z+1.0)],k) for z,s,k in((4.7,1,'#17938f'),(3.3,-1,'#d8543f'))]
def levhaP(p,k):
    v=[P(a,d,b) for d in(.15,.4) for a,b in p];n=len(p);me=bpy.data.meshes.new('l');me.from_pydata(v,[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]);me.update();import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();koy(me,Matrix(),mat(k,.6,.07),.06)
@model('koy_senlik',200,190,98,142,kar=1)
def senlik_():
    taban(7.4,3.4,4.6);n=16
    for i in range(n):
        a,b=i*2*pi/n,(i+1)*2*pi/n;m=mat('#e4475c' if i%2 else '#fff6ea',.75,.05);v=[Vector((cos(a)*4.6,sin(a)*4.6,.1)),Vector((cos(b)*4.6,sin(b)*4.6,.1)),Vector((cos(b)*5.0,sin(b)*5.0,5.4)),Vector((cos(a)*5.0,sin(a)*5.0,5.4)),Vector((0,0,9.6))]
        kapi_=abs((v[0]+v[1]).normalized().dot(ON)-1)<.03;me=bpy.data.meshes.new('c');me.from_pydata(v,[],([] if kapi_ else[(0,1,2,3)])+[(3,2,4)]);koy(me,Matrix(),m).modifiers.new('s','SOLIDIFY').thickness=.1
        c=(v[2]+v[3])/2;kure(c-Z*.15,(.62,.62,.5),mat('#ffc32e' if i%2 else '#17938f',.6),alt=2)
    silindir((0,0,.1),(0,0,.16),4.4,mat('#4b2a3a',.9));kure(Z*9.7,.35,ALT());cubuk(Z*9.6,Z*11.6,.09,mat(KOYU));me=bpy.data.meshes.new('b');me.from_pydata([Z*11.5,Z*10.3,Z*10.9+YAN*2.0],[],[(0,1,2)]);koy(me,Matrix(),mat('#17938f',.7)).modifiers.new('s','SOLIDIFY').thickness=.08
    for s in(-1,1):cubuk(P(s*6.6,3.4,0),P(s*6.6,3.4,5.6),.14,tahta());bayrak(P(s*6.6,3.4,5.4),P(s*3.2,3.6,5.2),['#ffc32e','#1590a0','#ff8fb0'],4,.3,.5)
    for i,k in enumerate(('#ffc32e','#1590a0','#ff8fb0')):kure(P(6.2+i*.55-.5,3.5,6.6+(i%2)*.9),(.62,.62,.74),mat(k,.15,parla=.9))
    kP(-6.4,-3.9,3.4,4.2,.18,1.5,tahta('#c98a48'),.08);[kure(P(-6.0+i*.45,3.8,1.75),.24,mat(k,.4),alt=2) for i,k in enumerate(('#e4475c','#ffd24a','#8fd06a','#ff8fb0','#5fc4ec'))]
