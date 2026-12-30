# Tarla: toprak, çit, ekinler
from temel import *
KON=[(x,y) for y in(-15,0,15) for x in(-15,0,15)] # kare tarlada üç sıra, üçer kök
IRI=[(x,y) for y in(-11,11) for x in(-11,11)]
Y1,Y2,Y3='#4f9e3a','#6cbb48','#3a8434'
def yes(*k):return mat(random.choice(k or(Y1,Y2,Y3)),.6,.12,.8)
def yap(p,q,en,m,kal=.05):
    """p'den q'ya uzanan yaprak"""
    p,q=Vector(p),Vector(q);d=q-p;return kure((p+q)/2,(d.length/2,en,kal),m,d.to_track_quat('X','Z').to_euler(),2)
def sap(p,q,r,m):cubuk(Vector(p),Vector(q),r,m)
def don(r,z=0):a=random.uniform(0,6.283);return Vector((cos(a)*r,sin(a)*r,z))
def obek(r,h,n,m1=(Y1,Y2,Y3),en=.3):
    """yapraklı alçak öbek"""
    kure((0,0,h*.42),(r*.8,r*.8,h*.45),mat(m1[2],.7,.1),alt=2)
    for i in range(n):
        z=1-(i+.5)/n*1.35;a=i*2.39996+random.uniform(-.2,.2);q=math.sqrt(max(0,1-z*z));d=Vector((cos(a)*q,sin(a)*q,z));p=Vector((d.x*r,d.y*r,h*.45+d.z*h*.5));kure(p,(en*1.25,en*.8,en*.3),yes(*m1),(d+Vector((0,0,.4))).to_track_quat('Z','Y').to_euler(),2)
    return lambda f=1:(lambda d:Vector((d.x*r*1.02,d.y*r*1.02,h*.45+d.z*h*.52)))(Vector((random.gauss(.45,.7),random.gauss(-.45,.7),random.gauss(.35,.5))).normalized())
def cic(p,k,r=.13):cicek(p,r,k)
def top(p,r,k,uz=1,par=.6):kure(p,(r,r,r*uz),mat(k,.3,.08,parla=par))
def bugday(r):
    s,e=('#d9a83a',['#f2c040','#e5aa2c','#ffd65c']) if r else('#7fb53a',['#9ccb50','#86ba40'])
    for i in range(7):
        b=don(random.uniform(.05,.42));t=b*1.7+Z*random.uniform(2.5,3.1);sap(b,t,.055,mat(s,.7,.08));u=(t-b).normalized()
        for j in range(6):
            for q in(-1,1):kure(t+u*j*.21+YAN*q*.11,(.12,.11,.19),mat(random.choice(e),.6,.08),alt=2)
        kure(t+u*1.35,(.09,.09,.22),mat(e[0],.6),alt=2)
def havuc(r):
    if r:torna([(.03,-.3),(.3,.25),(.5,.62),(.42,.78),(.1,.82)],mat('#f5822a',.5,.1,3,kab=.2),n=20)
    h=1 if r else .7
    for i in range(11):
        q=don(random.uniform(.5,1.05)*h);t=q+Z*random.uniform(1.5,2.4)*h;sap((0,0,.6*r),t,.05,yes())
        for j in range(4):p=t*(.55+j*.15);yap(p,p+don(.45*h,.12),.13*h,yes('#4fa53a','#6cc04a'))
def domates(r):
    sap((0,0,0),(0,0,3.5),.1,mat('#a8743f',.8,.1));f=obek(.95,3.1,46)
    for i in range(9):top(f(),.3 if r else .2,'#e3342c' if r else '#c2dd74')
def misir(r):
    sap((0,0,0),(0,0,3.9),.13,yes());h=1
    for i in range(7):
        a=i*2.4;d=Vector((cos(a),sin(a),0));z=.5+i*.5;boru([Z*z,d*.5+Z*(z+.7),d*1.0+Z*(z+.75),d*1.35+Z*(z+.3)],.09,yes());yap(Z*z+d*.1,d*1.05+Z*(z+.75),.17,yes())
    for i in range(5):sap((0,0,3.8),don(.35,4.9),.05,mat('#dcb964',.7))
    if r:
        for a in(-1.4,.35):
            d=Vector((cos(a),sin(a),0));p=d*.3+Z*2.0;u=(d*.35+Z).normalized();R=u.to_track_quat('Z','Y').to_matrix()
            for j in range(7):
                for q in range(8):b=q*pi/4;g=.27*(1-(j/8)**2.5);kure(p+R@Vector((cos(b)*g,sin(b)*g,.1+j*.17)),(.1,.1,.1),mat('#ffcf38',.35,.06),alt=1)
            for b in(0,2.1,4.2):yap(p-u*.15,p+R@Vector((cos(b)*.42,sin(b)*.42,.95)),.22,yes('#8ccf5a','#6cbb48'))
def cilek(r):
    f=obek(.85,1.35,24,en=.38)
    for i in range(9 if r else 6):
        p=f()
        if r:
            p.z=max(.3,p.z-.1);torna([(.03,-.46),(.23,-.24),(.36,.05),(.28,.26),(.03,.32)],mat('#e5263f',.28,.08,parla=.8),p,18)
            for a in range(5):kure(p+Vector((cos(a*1.257)*.13,sin(a*1.257)*.16,.33)),(.16,.08,.03),mat('#4f9e3a'),Euler((0,.2,a*1.257)),1)
        else:cic(p,'#fff',.17)
def aycicegi(r):
    sap((0,0,0),(0,0,3.7),.12,yes())
    for i in range(5):a=i*2.4;d=Vector((cos(a),sin(a),0));yap(d*.08+Z*(.7+i*.5),d*1.0+Z*(1.1+i*.5),.32,yes())
    n=Vector((.62,-.62,.5)).normalized();R=n.to_track_quat('Z','Y').to_matrix();c=Vector((0,0,4.0))
    if r:
        for j in range(2):
            for i in range(14):
                a=(i+j*.5)*2*pi/14;q=c+R@Vector((cos(a)*.88,sin(a)*.88,-.05+j*.07));kure(q,(.42,.17,.05),mat(random.choice(['#ffc21f','#ffd84d','#ffb30f']),.55,.06),(R@Matrix.Rotation(a,3,'Z')).to_euler(),2)
        kure(c,(.6,.6,.2),mat('#6b4020',.9,.12,4,kab=.6),R.to_euler());
        for i in range(20):a=i*2.4;q=.1*math.sqrt(i);kure(c+R@Vector((cos(a)*q,sin(a)*q,.2-.02*q*i*.1)),.05,mat('#8a5a30'),alt=1)
    else:
        kure(c,(.42,.42,.4),mat('#8fc95a',.6,.1))
        for i in range(7):a=i*.9;yap(c-Z*.2,c+Vector((cos(a)*.35,sin(a)*.35,.55)),.16,yes('#8fc95a','#ffd84d','#6cbb48'))
def govdeli(r,k,R,H,n,yivk,serit=0):
    for i in range(6):a=i*1.05+random.uniform(-.2,.2);d=Vector((cos(a),sin(a),0));yap(d*.3+Z*.15,d*(1.25)+Z*random.uniform(.25,.6),.42,yes(),.07)
    if not r:cic((.2,-.3,.55),'#ffc832',.24);top((0,0,.3),.3,'#9fce60');return
    if serit:kure((0,0,H*.92),(R*1.15,R*.92,H),mat(k,.3,.08,parla=.6),Euler((0,0,.5)),4)
    else:
        for i in range(n):a=i*2*pi/n;kure((cos(a)*R*.42,sin(a)*R*.42,H*.9),(R*.62,R*.42,H*.92),mat(k,.4,.1,parla=.5),Euler((0,0,a)))
        boru([(0,0,H*1.7),(.05,.05,H*2.1),(.3,.2,H*2.4)],.13,mat('#5d8a34',.7))
def kabak(r):govdeli(r,'#ee7c1f',1.15,.85,9,0)
def karpuz(r):
    govdeli(r,'#4aa04a',1.12,.88,0,0,1)
    if r:
        M=Euler((0,0,.5)).to_matrix()
        for i in range(8):
            a=i*pi/4;L=[]
            for j in range(9):t=-pi/2+pi*(j+.5)/9.5;w=random.uniform(-.09,.09);L.append(Vector((0,0,.81))+M@Vector((sin(t)*1.29,cos(t)*cos(a+w)*1.04,cos(t)*sin(a+w)*.89)))
            boru(L,.075,mat('#1f6a35',.35,.08))
def lavanta(r):
    for i in range(13):
        b=don(random.uniform(0,.3));t=b*2.6+Z*random.uniform(1.7,2.3);sap(b,t,.045,mat('#7fa56a',.8));u=(t-b).normalized()
        for j in range(5):kure(t+u*j*.16,(.14,.14,.11),mat(random.choice(['#8a5bd0','#a77ee6','#7748bd'] if r else['#94b184','#aec59c']),.7,.1),alt=2)
def patates(r):
    f=obek(.95,1.6,26,('#4a8f52','#63a968','#3a7a45'),.36)
    if r:
        for i in range(4):cic(f(),'#fff6ff',.16)
        for i in range(4):a=-.8+(i-1.5)*.9;kure((cos(a)*.95,sin(a)*.95,.2),(.36,.27,.24),mat('#c8965a',.8,.1,3,kab=.2),Euler((0,0,a)))
def pancar(r):
    if r:kure((0,0,.4),(.55,.55,.5),mat('#9c2a55',.5,.1))
    h=1 if r else .7
    for i in range(9):d=don(.55*h)+Z*1.0*h;q=d*1.0+d.normalized()*.9*h+Z*.55*h;sap((0,0,.5*r),d,.07,mat('#c23a6a'));yap(d*.8,q,.32*h,yes('#58ab40','#6dbd4c','#3f9132'),.07)
def biber(r):
    sap((0,0,0),(0,0,2),.11,yes());f=obek(.92,2.7,36,en=.34)
    for i in range(7):p=f();p.z=max(.75,p.z);torna([(.02,-.85),(.14,-.55),(.26,0),(.2,.16),(.05,.2)],mat('#e02f28' if r else '#a9d25a',.25,.08,parla=.8),p,14);sap(p+Z*.12,p+Z*.3,.045,yes())
def pamuk(r):
    for i in range(6):
        d=don(random.uniform(.35,.85));t=d+Z*random.uniform(1.6,2.7);sap((0,0,.2),t,.06,mat('#8a6238',.8))
        for j in range(3):p=t*random.uniform(.4,.8);yap(p,p+don(.5,.1),.22,yes('#5f9a4a','#78b35c'))
        if r:
            for q in range(5):kure(t+don(.2,random.uniform(0,.2)),.24,mat('#f7f3ec',.95,.02,2,kab=.2),alt=2)
        else:kure(t,(.18,.18,.24),mat('#a5c878',.6),alt=2)
def gul(r):
    for i in range(5):
        d=don(random.uniform(.3,.85));t=d+Z*random.uniform(1.6,2.6);sap((0,0,.1),t,.06,yes())
        for j in range(4):p=t*random.uniform(.3,.85);yap(p,p+don(.48,.12),.2,yes())
        if r:
            c=mat('#dc2f48',.55,.1);kure(t,.24,c)
            for k in range(2):
                for a in range(5):b=(a+k*.5)*1.257;v=Vector((cos(b),sin(b),.35-k*.3)).normalized();kure(t+v*(.17+k*.12),(.24+k*.05,.24+k*.05,.08),mat('#e5405a' if k else '#d02a44',.55,.1),v.to_track_quat('Z','Y').to_euler(),2)
        else:kure(t,(.15,.15,.24),yes('#a7d86c','#e88a9a'),alt=2)
def sogan(r):
    if r:torna([(.05,0),(.42,.15),(.55,.45),(.4,.75),(.12,1.0)],mat('#cf8a3e',.45,.12,2,parla=.5),n=24)
    for i in range(8 if r else 6):d=don(.5);t=d*random.uniform(.6,1.4)+Z*random.uniform(1.8,2.8)*(1 if r else .75);boru([Z*.6*r,d*.4+Z*1.3,t],.1,yes('#4c9a3f','#6fb852'))
def uzum(r):
    for q in(-1,1):sap(P(q*.8,0,0),P(q*.8,0,2.8),.1,mat('#8a5a34',.8,.1))
    sap(P(-.95,0,2.4),P(.95,0,2.4),.08,mat('#8a5a34',.8,.1));n0=len(S.objects);obek(1.05,1.5,28,en=.4);kaydir(n0,Z*2.0)
    for q in(-.6,.15,.7):
        c=P(q,.65,1.95)
        for j in range(12):z=-j*.075;w=.28*(1-j/14);kure(c+don(w,z),.13,mat(random.choice(['#7a3fb0','#8f55c4','#653098']) if r else '#b5d56a',.3,.08,parla=.6),alt=2)
def cay(r):
    f=obek(1.0,1.7,30,('#2f7a48','#3f9058','#256a3c'),.36)
    if r:
        for i in range(13):p=f();p.z=max(p.z,.9);[yap(p-Z*.1,p+don(.22,.48),.12,mat('#b5e05c',.5,.1)) for _ in range(3)]
def ahududu(r):
    f=obek(.92,2.5,40,en=.32)
    for i in range(9):
        p=f()
        if r:[kure(p+don(.21*(1-j/16),.22-j*.045),.13,mat(random.choice(['#d8265c','#e8447a']),.35,.06,parla=.6),alt=1) for j in range(14)]
        else:cic(p,'#fff',.14)
def safran(r):
    for i in range(6):
        b=don(random.uniform(.1,.6));t=b*1.3+Z*random.uniform(1.1,1.5);sap(b,t,.05,mat('#cfe0b8'))
        for j in range(3):yap(b,b*1.6+don(.4,random.uniform(1.0,1.6)),.05,yes())
        if r:
            for a in range(6):v=Vector((cos(a*1.047),sin(a*1.047),0));yap(t,t+v*.42+Z*.62,.16,mat(random.choice(['#9a5fd6','#8347c4','#b07fe6']),.55,.1))
            for a in range(3):sap(t+Z*.1,t+don(.13,.85),.045,mat('#f0481f',.5))
        else:kure(t+Z*.15,(.13,.13,.32),mat('#b79be0',.6),alt=2)
def enginar(r):
    G=('#7fa58a','#93b89a','#6b9276')
    for i in range(10):d=don(1.0);yap(d*.15,d*random.uniform(.9,1.2)+Z*random.uniform(.6,1.4),.22,yes(*G),.06)
    h=2.5 if r else 1.8;R=.62 if r else .34;sap((0,0,0),(0,0,h),.13,yes(*G));kure((0,0,h+R*.6),(R*.75,R*.75,R*.95),mat('#7fae6a',.6,.1))
    for j in range(5):
        for a in range(7):b=(a+j*.5)*.8976;t=-.35+j*.34;v=Vector((cos(b)*cos(t),sin(b)*cos(t),sin(t)));kure(Vector((0,0,h+R*.6))+v*R*.85,(R*.38,R*.46,R*.12),yes('#8dbb72','#79a862','#9ac884'),(v+Z*.0).to_track_quat('Z','Y').to_euler(),2)
    if r:[yap((0,0,h+R*1.4),don(.16,h+R*1.95),.06,mat('#9a6fc8')) for _ in range(8)]
def susam(r):
    for i in range(5):
        b=don(random.uniform(.05,.55));t=b*1.3+Z*random.uniform(2.5,3.1);k=mat('#d8b768' if r else '#6fae4a',.75,.1);sap(b,t,.07,k)
        for j in range(7):p=b+(t-b)*(.25+j*.115);[kure(p+YAN*q*.17,(.11,.11,.2),mat(random.choice(['#ecd692','#dcc06e'] if r else['#8cc85e','#74b64a']),.7,.08),alt=2) for q in(-1,1)]
        if not r:cic(t,'#fff2fa',.13)
def kusburnu(r):
    f=obek(1.0,2.2,36,('#3f8f55','#57a868','#327a46'),.33)
    for i in range(10):
        p=f()
        if r:kure(p,(.19,.19,.27),mat('#e0341f',.25,.08,parla=.8),alt=2);kure(p-Z*.28,(.08,.08,.08),mat('#6a3a20'),alt=1)
        else:cic(p,'#ffb3c6',.18)
def patlican(r):
    sap((0,0,0),(0,0,2),.12,yes('#6f8f4a'));f=obek(.85,2.5,28,('#5a9a4c','#74b25e','#457f3e'),.36)
    for i in range(8):
        a=-.8+(i-3.5)*.42;p=Vector((cos(a)*1.02,sin(a)*1.02,1.25+.75*(i%2))) if r else f()
        if r:torna([(.02,-1.05),(.27,-.95),(.4,-.6),(.32,-.1),(.2,.2),(.03,.26)],mat('#5b2a86',.18,.07,parla=1),p,16);torna([(.02,.32),(.2,.2),(.24,.02),(.17,.14)],yes('#5f9a48'),p,12);sap(p+Z*.25,p+Z*.5,.05,yes())
        else:cic(p,'#b48be0',.17)
def kavun(r):
    govdeli(r,'#e9c651',1.1,.9,0,0,1)
    if r:
        M=Euler((0,0,.5)).to_matrix();m=mat('#fbeebb',.7,.05)
        for i in range(10):
            a=i*pi/5;boru([Vector((0,0,.83))+M@Vector((sin(q)*1.275,cos(q)*cos(a)*1.025,cos(q)*sin(a)*.91)) for q in[-pi/2+pi*(j+.5)/9.5 for j in range(9)]],.035,m)
        for q in(-.9,-.45,0,.45,.9):boru([Vector((0,0,.83))+M@Vector((sin(q)*1.275,cos(q)*cos(a)*1.025,cos(q)*sin(a)*.91)) for a in[i*2*pi/16 for i in range(18)]],.035,m)
def cekirdek(r):
    sap((0,0,0),(0,0,2.4),.12,mat('#8a5a34',.8,.1));f=obek(.98,2.9,40,('#2f7d42','#46964f','#256537'),.4)
    for i in range(13):
        p=f();p.z=max(.8,p.z)
        for q in range(4 if r else 3):
            c=p+don(.17,random.uniform(-.12,.14))
            if r:kure(c,(.19,.19,.21),mat(random.choice(['#d3202c','#e8392f','#b8161f']),.22,.06,parla=.9),alt=2)
            else:cic(c,'#fffdf4',.13)
def salep(r):
    for i in range(7):d=don(.8);yap(d*.1,d*random.uniform(.9,1.3)+Z*random.uniform(.35,.9),.2,yes('#5aa348','#79bd58'),.06)
    for i in range(3):
        b=don(random.uniform(.1,.4));t=b*1.3+Z*random.uniform(2.3,2.9);sap(b,t,.075,yes('#7fb65e'))
        for j in range(16):
            a=j*2.4;h=j/16;p=b+(t-b)*(.42+.6*h);v=Vector((cos(a),sin(a),.25));g=.32*(1.05-h*.7)
            if r:kure(p+v*g,(.17,.17,.1),mat(random.choice(['#d85fb4','#ec86cb','#bf4aa0']),.5,.08),v.to_track_quat('Z','Y').to_euler(),2);kure(p+v*(g+.09)-Z*.08,(.08,.08,.06),mat('#fff0fa',.6),alt=1)
            else:kure(p+v*g*.7,(.1,.1,.14),yes('#a9d47c','#c9a0cf'),alt=1)
def vanilya(r):
    """çubuğa sarılan orkide; olgununda koyu renkli uzun çubuklar sarkar"""
    sap((0,0,0),(0,0,3.0),.11,mat('#8a6a3a',.85,.1))
    boru([(.17*cos(i*.8),.17*sin(i*.8),.1+i*.19) for i in range(16)],.07,yes('#4f9e3a'))
    for i in range(9):a=i*2.4;d=Vector((cos(a),sin(a),0));z=.35+i*.3;yap(d*.15+Z*z,d*.78+Z*(z+.12),.24,yes('#4f9e3a','#6cbb48'),.07)
    if r:
        for i in range(6):
            a=-1.9+i*.75;d=Vector((cos(a),sin(a),0));z=2.75-(i%3)*.62;boru([d*.2+Z*z,d*.5+Z*(z-.12),d*.58+Z*(z-.55),d*.52+Z*(z-1.0)],.075,mat('#54301a' if i%2 else '#6d4122',.4,.08,parla=.6))
    for i in range(5):
        a=-1.6+i*.8;d=Vector((cos(a),sin(a),0));p=d*.42+Z*(2.95-(i%3)*.75)
        for q in range(5):v=Vector((cos(q*1.257),sin(q*1.257),.35))*.2;kure(p+v,(.16,.1,.07),mat('#fff6d0' if r else '#e6eeb0',.6,.04),v.to_track_quat('X','Z').to_euler(),1)
        kure(p+Z*.08,(.09,.09,.1),mat('#f2b632',.5),alt=1)
EKIN=dict(bugday=bugday,havuc=havuc,domates=domates,misir=misir,cilek=cilek,aycicegi=aycicegi,kabak=kabak,lavanta=lavanta,patates=patates,pancar=pancar,biber=biber,pamuk=pamuk,karpuz=karpuz,gul=gul,sogan=sogan,uzum=uzum,cay=cay,ahududu=ahududu,safran=safran,enginar=enginar,susam=susam,kusburnu=kusburnu,patlican=patlican,kavun=kavun,cekirdek=cekirdek,salep=salep,vanilya=vanilya)
def dik(f,r):
    L=[(-9,-10),(9,10)] if f in(karpuz,kavun) else IRI if f is kabak else KON
    for x,y in L:
        n0=len(S.objects);f(r);bpy.context.view_layer.update();o=1 if r else .8;M=Matrix.Translation(P(x/10,y/5,0))@Matrix.Rotation(random.uniform(-.25,.25) if f is not uzum else 0,4,'Z')@Matrix.Scale(o,4)
        kaydir(n0,M)
for _k,_f in EKIN.items():
    for _r in(0,1):model('cr%s%d'%(_k,_r+2),104,100,48,76)(lambda f=_f,r=_r:dik(f,r))
@model('crtohum0',104,100,48,76)
def tohum():
    for x,y in KON:c=P(x/10,y/5,0);kure(c,(.36,.36,.16),mat('#6d3d1c',.95,.1,3,kab=.4));kure(c+Z*.16,(.17,.12,.1),mat('#ead095',.6))
@model('crfiliz1',104,100,48,76)
def filizler():
    for x,y in KON:
        c=P(x/10,y/5,0);sap(c,c+Z*.7,.06,yes('#6cbb48'));a=random.uniform(-.6,.6)
        for q in(-1,1):v=(YAN*cos(a)+ON*sin(a))*q;yap(c+Z*.62,c+Z*1.0+v*.78,.24,yes('#8bd85c','#6cc04a'),.07)
def toprak(k1,k2):
    ZEMIN[0]=0;g,h=2.27,4.3;kutuP(P(0,0,-.2),(g,h,.17),mat(k2,.95,.12,1.2,kab=.4),.1)
    for i in range(5):kutuP(P(0,-h+(i+.5)*2*h/5,-.12),(g*.95,.72,.24),mat(k1,.95,.14,1.4,kab=.6),.2)
    for i in range(16):kure(P(random.uniform(-2.1,2.1),random.uniform(-4.2,4.2),.08),random.uniform(.07,.14),mat(random.choice([k1,k2,'#c9a27a']),.9,.1),alt=1)
model('soildry',80,80,40,36)(lambda:toprak('#a5662f','#7d481f'));model('soilwet',80,80,40,36)(lambda:toprak('#70401f','#542d14'))
@model('soilsale',80,90,40,48)
def satilik():
    ZEMIN[0]=0;kutuP(P(0,0,-.15),(2.27,4.3,.15),mat('#6fae42',.95,.12,1.2,kab=.3),.12)
    for i in range(12):c=P(random.uniform(-2.1,2.1),random.uniform(-4.2,4.2),0);[sap(c,c+don(.25,random.uniform(.4,.75)),.05,yes()) for _ in range(4)]
    sap((0,0,0),(0,0,2.2),.17,mat('#8a5a34',.8,.1));kutuP((0,0,2.75),(1.85,.16,.72),mat('#d0935a',.65,.12,kab=.2),.12);b=mat('#fff9ee',.5);kutuP(P(0,.2,2.75),(.62,.06,.14),b,.05);kutuP(P(0,.2,2.75),(.14,.06,.5),b,.05)
def cit(on,k):
    """ağılın çiti: on=0 arka ve yanlar, on=1 ön sıra"""
    m=[mat(c,.7,.1,1.2,kab=.15) for c in(['#b97f45','#a96f38','#c98f55'] if k=='ahsap' else['#e6dfd0','#dad2c1','#ece5d8'])];g,h=6.95,9.3
    for a,b,n in([(P(-g,h,0),P(g,h,0),7)] if on else[(P(-g,-h,0),P(g,-h,0),7),(P(-g,-h,0),P(-g,h,0),5),(P(g,-h,0),P(g,h,0),5)]):
        for i in range(n+1):
            p=a+(b-a)*i/n;silindir(p,p+Z*2.35,.27,random.choice(m),.25);kure(p+Z*2.35,(.27,.27,.16),m[0])
        for z in(.85,1.65):silindir(a+Z*z,b+Z*z,.15,random.choice(m))
for _k in('ahsap','beyaz'):
    model('fb'+_k,160,130,80,80,kar=1)(lambda k=_k:cit(0,k));model('ff'+_k,160,100,80,20,kar=1)(lambda k=_k:cit(1,k))
