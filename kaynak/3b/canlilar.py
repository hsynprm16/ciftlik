# Ağaçlar ve hayvanlar
from temel import *
YES=('#3f9132','#58ab40','#327d2c','#6dbd4c');GRI=('#6f8f68','#8aa97e','#5f7f5c','#a3bf94')
def kaydirSon(f,i):n0=len(S.objects);f(i);kaydir(n0,DON)
def agac(r=2.5,meyve=None,govde=3.2,renk=YES):
    """meyve(p,d): p noktasına, d yönünde bir meyve koyan işlev"""
    m=mat('#8a5a34' if renk!=GRI else '#8d7358',.85,.15,kab=.6);silindir((0,0,0),(0,0,govde+1.4),.52,m,.36)
    for i in range(5):
        a=i*2*pi/5+.3;boru([(cos(a)*1.0,sin(a)*1.0,.02),(cos(a)*.5,sin(a)*.5,.22),(0,0,1.0)],.17,m)
    B=[((0,0,govde+2.6),r),((1.35,.7,govde+1.6),r*.74),((-1.35,-.7,govde+1.7),r*.76),((.8,-1.3,govde+1.5),r*.72),((-.8,1.3,govde+2.0),r*.72)]
    for c,q in B:cali(c,(q,q,q*.9),120,renk,0)
    if meyve:
        L=[];g=Vector((1,-1,.82)).normalized()
        for i in range(900):
            c,q=random.choice(B);d=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized();p=Vector(c)+Vector((d.x,d.y,d.z*.9))*q*1.03
            if d.dot(g)<.3 or any((p-Vector(c2)).length<q2*.97 for c2,q2 in B if c2!=c):continue
            e=p-g*p.dot(g)
            if any((e-o).length<1.12 for o in L):continue
            L.append(e);meyve(p,d)
            if len(L)>15:break
def yuvar(k,r=.42,sap=1,uz=1,par=.6):
    def f(p,d):
        kure(p,(r,r,r*uz),mat(k,.3,.1,parla=par))
        if sap:cubuk(p+Z*r*uz*.8,p+Z*r*uz*1.35,.05,mat('#5a3a20'))
    return f
def ciceklen(k):return lambda p,d:cicek(p,.24,k)
def m_kiraz(p,d):
    for q in(-.24,.24):kure(p+YAN*q*1.25-Z*.1,.36,mat('#c0152f',.15,.06,parla=.9));cubuk(p+YAN*q+Z*.15,p+Z*.65,.04,mat('#5a8a34'))
def m_nar(p,d):
    kure(p,.46,mat('#c92a40',.35,.1,parla=.6))
    for a in range(5):kure(p+Z*.48+Vector((cos(a*1.257)*.13,sin(a*1.257)*.13,.05)),(.07,.07,.16),mat('#a51d33'))
def m_findik(p,d):
    for a in range(6):kure(p+Vector((cos(a*1.047)*.24,sin(a*1.047)*.24,.14)),(.16,.16,.22),mat('#a5cf5a',.6,.1),alt=2)
    kure(p-Z*.1,(.42,.42,.44),mat('#c98a4a',.4,.08))
def m_incir(p,d):torna([(.03,-.42),(.3,-.36),(.42,-.1),(.34,.2),(.14,.46),(.08,.62)],mat('#6b3a78',.45,.12),p,20)
MEYVE={'elma':(yuvar('#e5352f'),YES),'seftali':(yuvar('#ff9a5c',.46),YES),'kiraz':(m_kiraz,YES),'zeytin':(yuvar('#3a2c48',.27,0,1.3),GRI),'nar':(m_nar,YES),'limon':(yuvar('#ffd42e',.35,0,1.35),YES),'ceviz':(yuvar('#9fbf52',.42,0),YES),'findik':(m_findik,YES),'incir':(m_incir,('#5f8f4a','#7aa85c','#4d7a3e','#93bd70'))}
def _agackur():
    for k,(f,r) in MEYVE.items():model('ag'+k+'1',130,152,58,134,1.16,kar=1)(lambda f=f,r=r:agac(2.1,f,2.6,r))
    model('agbos0',130,152,58,134,1.16,kar=1)(lambda:agac(2.1,ciceklen('#ffe3ea'),2.6))
    model('agzeytin0',130,152,58,134,1.16,kar=1)(lambda:agac(2.1,None,2.6,GRI))
    model('yuv0',110,140,50,122,kar=1)(lambda:agac());model('yuv1',110,140,50,122,kar=1)(lambda:agac(renk=('#5fa438','#7dbd48','#4d9030','#93cc58')))
_agackur()
@model('cam',110,150,50,130,kar=1)
def cam():
    silindir((0,0,0),(0,0,3),.5,mat('#7d5030',.85,.15,kab=.6),.4)
    for i in range(6):
        z=1.9+i*1.55;r=3.0*(1-i/6.6)
        silindir((0,0,z),(0,0,z+2.5*(1-i*.05)),r*.82,mat('#2f7d4a'),.05);n=int(16*(1-i/8))+4
        for h in range(3):
            for j in range(n):
                a=(j+h*.33)*2*pi/n;d=Vector((cos(a),sin(a),0));q=1-h*.3;p=d*r*q+Vector((0,0,z+.1+h*.62));e=d*.92-Vector((0,0,.62-h*.05));t=.62*(1-i*.09);o=kure(p,1,mat(random.choice(['#3a8f55','#48a565','#2f7d4a','#5ab575']),.6,.12,.6),alt=2);o.matrix_world=Matrix.Translation(p)@e.to_track_quat('X','Z').to_matrix().to_4x4()@Matrix.Diagonal((t*1.15,t*.6,t*.34,1))

DON=Matrix.Rotation(pi/4-.28,4,'Z')  # burnu sağa ve biraz öne bakar
def hayvan(ad,w,h,ox,oy,ol):
    def k(f):
        for i in(0,1):model(ad+str(i),w,h,ox,oy,ol)(lambda i=i:kaydirSon(f,i))
        return f
    return k
def gozler(P,R,x,y,z,r,kas=0):
    for s in(-1,1):
        kure(P(x,s*y,z),(r*.72,r*.95,r*1.2),mat('#1d1512',.12,0,parla=1),R);kure(P(x+r*.62,s*y-r*.25,z+r*.45),r*.33,mat('#ffffff',.2,0,isik=.8),alt=2)
def bas(x,y,z,don=-.55,eg=0):
    h=Matrix.Translation((x,y,z))@Matrix.Rotation(don,4,'Z')@Matrix.Rotation(eg,4,'Y');return h,(lambda *v:h@Vector(v)),h.to_3x3().to_euler()
def egri(h,*e):return(h.to_3x3()@Euler(e).to_matrix()).to_euler()
def bacak(L,ad,r,ust,m,toynak=None,th=.35):
    for x,y,a in L:
        dx=a*ad;silindir((x+dx,y,.2),(x,y,ust),r*.85,m,r*1.15)
        if toynak:silindir((x+dx,y,0),(x+dx,y,th),r*1.1,toynak,r*.95)
        else:kure((x+dx+r*.25,y,r*.6),(r*1.25,r*1.05,r*.62),m)
def yun(c,r,m,n=60,s=.42):
    kure(c,(r[0]*.93,r[1]*.93,r[2]*.93),m)
    for i in range(n):
        z=1-(i+.5)/n*2;a=i*2.39996;q=math.sqrt(1-z*z);d=Vector((cos(a)*q,sin(a)*q,z));e=s*random.uniform(.85,1.2);kure(Vector(c)+Vector((d.x*r[0],d.y*r[1],d.z*r[2]))*.93,(e,e,e*.9),m,alt=2)
@hayvan('antavuk',84,76,42,62,1)
def tavuk(ad):
    W=mat('#ebe1d1',.75,.05,2,kab=.15);T=mat('#f29a1e',.5,.06);K=mat('#e23a34',.45,.06)
    kure((0,0,1.65),(1.3,1.0,1.0),W,Euler((0,-.18,0)),4);kure((-1.0,0,2.05),(.75,.55,.62),W,Euler((0,.6,0)))
    for i in(-1,0,1):kure((-1.55,i*.22,2.55),(.32,.17,.62),W,Euler((0,-.55,i*.3)))
    for s in(-1,1):
        kure((-.1,s*.92,1.7),(.82,.22,.56),mat('#e6dac8',.75,.06),Euler((0,.12,0)))
        for i in range(3):kure((-.55-i*.16,s*1.02,1.5+i*.13),(.34,.1,.16),mat('#d8cab4',.8,.05),Euler((0,.2,0)),2)
        d=(.32*s if ad else 0);cubuk((.05,s*.38,.9),(.05+d,s*.38,.12),.1,T)
        for q in(-.5,0,.5):cubuk((.05+d,s*.38,.1),(.5+d-abs(q)*.2,s*.38+q*.45,.07),.075,T)
    kure((.95,0,2.45),(.62,.58,.85),W,Euler((0,.25,0)));h,P,R=bas(1.12,-.06,3.15,-.5);kure(P(0,0,0),(.72,.68,.7),W,alt=4)
    silindir(P(.55,0,-.05),P(1.2,0,-.18),.24,T,.03);gozler(P,R,.5,.36,.16,.17)
    for x,z,r in((.28,.72,.23),(-.05,.86,.27),(-.38,.76,.22)):kure(P(x,0,z),(r,.15,r*1.15),K,R)
    for s in(-.1,.1):kure(P(.62,s,-.42),(.14,.13,.26),K,R)
@hayvan('ankoyun',100,84,46,70,1.0)
def koyun(ad,Y='#ebe2d2',D='#5a4a45'):
    d=mat(D,.6,.06);w=mat(Y,.9,.04,2,kab=.2);bacak([(1.0,-.6,.35),(1.0,.6,-.3),(-1.1,-.6,-.32),(-1.1,.6,.35)],ad,.27,1.5,d);yun((-.1,0,2.45),(1.95,1.3,1.35),w,85,.5)
    h,P,R=bas(1.95,-.4,3.0);kure(P(.1,0,-.05),(.78,.66,.8),d,R,4);kure(P(.55,0,-.38),(.42,.46,.36),mat('#6d5b54',.6,.05),R)
    for s in(-1,1):kure(P(-.12,s*.9,.12),(.2,.5,.24),d,egri(h,-s*.35,0,0));kure(P(.92,s*.14,-.3),(.06,.07,.05),mat('#2c211e'),alt=2)
    for s in(-1,1):kure(P(.62,s*.36,.12),(.16,.24,.28),mat('#fffaf2',.4,.0),R)
    gozler(P,R,.74,.34,.1,.16);yun(P(-.2,0,.62),(.55,.6,.4),w,20,.3);kure((-2.0,0,2.7),(.4,.35,.4),w)
@hayvan('ankuzu',84,72,42,60,.66)
def kuzu(ad):koyun(ad,'#f2e9db','#6b5953')
def patili(ad,B,U,boy=1.45,en=.72,yuk=1.35,bac=.24):
    """kedi ve köpek gövdesi"""
    kure((0,0,yuk),(boy,en,.72),B,alt=4);kure((.7,0,yuk+.1),(.72,en*.98,.78),B);kure((-.8,0,yuk),(.72,en*1.02,.74),B);bacak([(.85,-.4,.42),(.85,.4,-.36),(-.9,-.42,-.38),(-.9,.42,.42)],ad,bac,1.2,U)
@hayvan('ankedi',84,76,42,62,1.0)
def kedi(ad):
    W=mat('#efe5d6',.75,.04,2,kab=.1);O=mat('#f0953c',.7,.08,2,kab=.1);Pk=mat('#f39aa6',.5,.03);patili(ad,W,W)
    kure((-.5,-.2,1.75),(.78,.62,.42),O);kure((.2,.3,1.85),(.4,.4,.28),O)
    boru([(-1.4,0,1.5),(-2.2,-.05,1.5),(-2.5,-.1,2.3),(-2.1,-.12,3.0),(-2.35,-.15,3.5)],.21,O);kure((-2.35,-.15,3.5),.21,O)
    h,P,R=bas(1.35,-.25,2.45);kure(P(0,0,0),(.92,1.02,.86),W,R,4);kure(P(-.02,.42,.35),(.8,.55,.55),O,R);kure(P(-.4,-.35,.4),(.45,.5,.42),O,R)
    for s in(-1,1):
        silindir(P(-.05,s*.58,.5),P(-.05,s*.78,1.35),.4,O if s>0 else W,.04);silindir(P(.1,s*.6,.55),P(.06,s*.77,1.2),.24,Pk,.03);kure(P(.82,s*.17,-.26),(.2,.22,.17),W,R)
        kure(P(.68,s*.6,-.2),(.1,.17,.1),mat('#ffb7b7',.7),R)
        for q in(-.06,.08):cubuk(P(.82,s*.35,-.24+q),P(.75,s*.98,-.2+q*2.4),.018,mat('#cfc4b6'))
    gozler(P,R,.74,.4,.08,.2);kure(P(.98,0,-.14),(.08,.11,.08),mat('#e8788a',.4),R)
@hayvan('ankopek',90,80,43,65,1.1)
def kopek(ad):
    B=mat('#dd9a50',.75,.07,2,kab=.12);K=mat('#a5672f',.75,.07,2,kab=.12);W=mat('#fbf1e2',.75,.04);patili(ad,B,B,1.4,.76,1.5,.27);kure((.75,0,1.25),(.66,.7,.62),W);kure((-.5,-.15,1.95),(.65,.6,.35),K)
    boru([(-1.4,0,1.9),(-2.0,-.05,2.2),(-2.2,-.1,2.9),(-1.95,-.1,3.4)],.19,B);kure((-1.95,-.1,3.4),.2,W)
    h,P,R=bas(1.35,-.25,2.8);kure(P(0,0,0),(.95,.95,.9),B,R,4);kure(P(.3,0,.25),(.72,.3,.68),W,R);kure(P(.78,0,-.24),(.55,.52,.4),W,R,4);kure(P(1.27,0,-.05),(.17,.22,.16),mat('#2a1d18',.2,0,parla=.9),R)
    for s in(-1,1):kure(P(-.12,s*.92,-.12),(.42,.2,.72),K,egri(h,s*.22,0,0))
    gozler(P,R,.76,.4,.2,.18);kure(P(1.05,.05,-.68),(.24,.2,.09),mat('#ee6f86',.4),egri(h,0,.7,0))
    for i in range(18):a=i*2*pi/18;kure((1.12+.2*sin(a),-.12+cos(a)*.72,2.05+sin(a)*.4),.1,mat('#d8344a',.5),alt=2)
    kure((1.72,-.4,1.65),.2,mat('#ffc233',.25,.03,parla=.9))
def tavsangil(ad,W,G,buyuk=0):
    s0=1.25 if buyuk else 1;zp=.18*ad;Pk=mat('#f5a9b4',.6,.03)
    if buyuk:yun((-.35,0,1.25+zp),(1.7,1.15,1.1),W,80,.42);yun((-2.0,0,1.2+zp),(.4,.4,.4),W,14,.22)
    else:kure((-.35,0,1.15+zp),(1.25,.88,.95),W,Euler((0,-.2,0)),4);kure((-1.5,0,1.15+zp),.4,W)
    for s in(-1,1):kure((-.45-.2*ad,s*.72*s0,.42+zp*.3),(.78,.32,.4),G);kure((-.1-.3*ad,s*.68*s0,.17),(.68,.26,.17),W);kure((.75+.25*ad,s*.4,.2),(.38,.22,.2),W);cubuk((.7,s*.36,.9+zp),(.75+.25*ad,s*.4,.25),.2,W)
    h,P,R=bas(1.05 if not buyuk else 1.3,-.2,2.05+zp);kure(P(0,0,0),(.8,.78,.74),W,R,4)
    for s in(-1,1):
        q=(egri(h,-s*.16,-.2,0));kure(P(-.25,s*.32,1.25),(.17,.27,.85),W,q);kure(P(-.12,s*.33,1.25),(.1,.16,.66),Pk,q);kure(P(.68,s*.16,-.2),(.2,.2,.16),W,R);kure(P(.55,s*.52,-.18),(.1,.15,.1),mat('#ffb7b7',.7),R)
    gozler(P,R,.62,.36,.1,.17);kure(P(.86,0,-.08),(.08,.11,.08),mat('#ec7c8e',.4),R)
@hayvan('antavsan',84,76,42,62,.98)
def tavsan(ad):tavsangil(ad,mat('#ece3d6',.8,.04,2,kab=.12),mat('#e8dfd2',.8,.04,2,kab=.12))
@hayvan('antiftik',90,76,45,62,1.0)
def tiftik(ad):tavsangil(ad,mat('#f3eae0',.9,.03,2,kab=.2),mat('#ece2d6',.9,.03,2,kab=.2),1)
@model('anordek0',70,56,35,46)
def ordek():
    ZEMIN[0]=0;W=mat('#ece3d5',.7,.04);kure((0,0,.5),(1.45,.9,.75),W,alt=4);kure((-1.25,0,.95),(.6,.45,.35),W,Euler((0,.6,0)))
    for s in(-1,1):kure((-.2,s*.8,.7),(.9,.2,.45),mat('#e6dbc9',.7,.05),Euler((0,.15,0)))
    kure((.95,0,1.2),(.42,.4,.75),W);h,P,R=bas(1.15,-.05,1.95,-.4);kure(P(0,0,0),(.6,.55,.55),W,alt=4);kure(P(.72,0,-.12),(.42,.28,.12),mat('#f29a1e',.4,.05),R);gozler(P,R,.42,.3,.12,.14);kaydir(0,DON)
@hayvan('ankeci',104,92,46,74,1.05)
def keci(ad):
    W=mat('#f4e8d6',.75,.05,2,kab=.12);K=mat('#b87a42',.75,.08,2,kab=.12);t=mat('#5d4a40',.6);kure((-.1,0,2.35),(1.65,.88,.92),W,alt=4);kure((-1.0,0,2.4),(.85,.9,.88),W);kure((-.3,-.1,2.85),(.95,.83,.5),K)
    bacak([(1.0,-.5,.4),(1.0,.5,-.34),(-1.15,-.52,-.36),(-1.15,.52,.4)],ad,.23,2.0,W,t);kure((-.8,0,1.55),(.4,.35,.28),mat('#f2a9a9',.5));kure((-1.95,0,3.0),(.42,.18,.26),W,Euler((0,.6,0)))
    silindir((1.0,0,2.6),(1.65,-.15,3.75),.62,W,.45);h,P,R=bas(1.85,-.25,4.05,-.5,.25);kure(P(0,0,0),(.75,.6,.64),W,R,4);kure(P(.68,0,-.2),(.52,.42,.38),W,R);kure(P(-.05,0,.32),(.55,.45,.35),K,R);kure(P(1.14,0,-.12),(.1,.2,.13),mat('#e8949a',.5),R)
    silindir(P(.55,0,-.5),P(.42,0,-1.35),.22,W,.03);gozler(P,R,.5,.38,.14,.15)
    for s in(-1,1):kure(P(-.2,s*.8,.08),(.2,.48,.2),K,egri(h,-s*.4,0,0));boru([P(-.05,s*.24,.5),P(-.2,s*.32,1.1),P(-.65,s*.42,1.6),P(-1.3,s*.52,1.65)],.15,mat('#7d6a5c',.6,.12,3,kab=.4))
def inek(ad=0,B='#efe6d8',L='#5b4038',man=0):
    """burnu ekranın sağına ve biraz öne bakar"""
    W=mat(B,.65,.03,kab=.05);K=mat(L,.65,.06);Pm=mat('#f7a9b0' if not man else '#8d8388',.5,.05)
    n0=len(S.objects);kokler=[]
    kure((0,0,2.75),(2.05,1.28,1.28),W,alt=4);kure((-1.0,0,2.8),(1.28,1.22,1.24),W,alt=4);kure((1.0,0,2.85),(1.22,1.18,1.2),W,alt=4)
    # benekler: gövdeye yapışan, yüzeye oturan yassı parçalar
    def benek(d,r,c=(0,0,2.75),q=(2.05,1.28,1.28)):
        d=Vector(d).normalized();p=Vector((c[0]+d.x*q[0],c[1]+d.y*q[1],c[2]+d.z*q[2]));nn=Vector((d.x/q[0],d.y/q[1],d.z/q[2])).normalized();o=kure(p,1,K,alt=3);o.matrix_world=Matrix.Translation(p-nn*.12)@nn.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((r,r*.8,.2,1))
    if not man:
     for d,r in(((-.75,-.62,.5),.72),((-.45,-.5,.85),.55),((.35,-.8,.55),.62),((.1,-.95,-.1),.45),((.45,.2,.9),.6),((-.6,.5,.8),.6)):benek(d,r)
    ad_=[(1.25,-.72,.34),(1.25,.72,-.3),(-1.25,-.72,-.32),(-1.25,.72,.34)]
    for x,y,a in ad_:
        dx=a*ad;silindir((x+dx,y,.35),(x,y,2.3),.36,W,.46);kure((x+dx,y,.42),(.4,.4,.3),K);silindir((x+dx,y,.0),(x+dx,y,.42),.42,K,.38)
    kure((-.55,-.25,1.6),(.55,.5,.4),Pm)
    for x,y in((-.8,-.5),(-.35,-.55)):cubuk((x,y,1.35),(x,y,1.15),.1,Pm)
    boru([(-2.2,0,3.3),(-2.75,-.1,3.0),(-2.85,-.15,2.2),(-2.7,-.2,1.6)],.1,W);kure((-2.7,-.2,1.4),(.24,.24,.38),K)
    # baş: kameraya biraz dönük
    h=Matrix.Translation((2.15,-.35,4.1))@Matrix.Rotation(-.55,4,'Z');P=lambda *v:h@Vector(v);R=h.to_3x3().to_euler()
    kure((1.65,-.12,3.4),(.85,.72,.85),W);kure(P(0,0,0),(1.0,.92,.95),W,R,4);kure(P(.72,0,-.38),(.62,.78,.52),Pm,R,4)
    for y in(-.28,.28):kure(P(1.27,y,-.3),(.08,.11,.13),mat('#b8606c',.6),R)
    boru([P(1.22,-.34,-.6),P(1.3,0,-.68),P(1.22,.34,-.6)],.035,mat('#b8606c',.6))
    kure(P(.18,-.5,.38),(.66,.46,.55),K,R)
    for y in(-.46,.46):
        kure(P(.8,y,.22),(.17,.23,.29),mat('#1d1512',.12,0,parla=1),R);kure(P(.95,y-.05,.33),.075,mat('#ffffff',.2,0,isik=.8))
        s=1 if y>0 else -1;kure(P(-.1,s*1.18,.35),(.24,.56,.3),W if s>0 else K,(h.to_3x3()@Matrix.Rotation(s*.3,3,'X')).to_euler());kure(P(.08,s*1.2,.33),(.12,.4,.18),Pm,(h.to_3x3()@Matrix.Rotation(s*.3,3,'X')).to_euler())
        if man:boru([P(-.05,s*.4,.75),P(-.15,s*1.05,1.15),P(-.35,s*1.55,.95),P(-.55,s*1.75,.45)],.2,mat('#cdbfb0',.5,.1,3,kab=.3))
        else:boru([P(-.05,s*.45,.8),P(-.05,s*.78,1.0),P(.0,s*.82,1.45)],.13,mat('#ecd29a',.5,.06))
        kure(P(.72,s*.62,-.12),(.1,.17,.12),mat('#ffc0c0',.7),R)
    kure(P(-.05,0,.9),(.32,.34,.22),W,R)
    # tasma ve çan
    for i in range(22):
        a=i*2*pi/22;kure((1.78-.42*sin(a),-.16+cos(a)*1.0,3.1+sin(a)*.95),.15,mat('#e23c4c',.5),alt=2)
    kure((2.12,-.6,2.4),(.3,.3,.33),mat('#ffc233',.25,.03,parla=.9));kure((2.14,-.62,2.12),.12,mat('#b8811a',.4))
    kaydir(n0,DON)
for _i in(0,1):model('aninek%d'%_i,130,104,60,86,1.1)(lambda i=_i:inek(i));model('anmanda%d'%_i,136,104,62,86,1.12)(lambda i=_i:inek(i,'#4d474c','#332e33',1))
@hayvan('antospik',90,66,43,52,1.05)
def tospik(ad):
    D=mat('#9cc06a',.6,.08,2,kab=.1);K=mat('#5c8f3c',.45,.1,1.5,parla=.5)
    for x,y,a in((.95,-.8,.25),(.95,.8,-.25),(-.95,-.8,-.25),(-.95,.8,.25)):kure((x+a*ad,y,.3),(.42,.34,.3),D)
    kure((-1.7,0,.5),(.45,.2,.16),D,Euler((0,-.3,0)));torna([(1.55,.45),(1.68,.62),(1.6,.8)],mat('#c9b56a',.6,.08),n=40);torna([(1.55*cos(i*pi/20),.72+1.45*sin(i*pi/20)) for i in range(10)]+[(.02,2.17)],K,n=40)
    for i in range(7):
        a,t=(i*pi/3,.55) if i<6 else(0,pi/2);n=Vector((cos(a)*cos(t),sin(a)*cos(t),sin(t)));kure(Vector((0,0,.72))+Vector((n.x*1.52,n.y*1.52,n.z*1.42)),(.46,.46,.1),mat('#7fb350',.45,.08,parla=.5),n.to_track_quat('Z','Y').to_euler())
    silindir((1.2,0,.7),(2.0,-.1,1.25),.36,D,.32);h,P,R=bas(2.15,-.15,1.45,-.45);kure(P(0,0,0),(.62,.58,.55),D,R,4);gozler(P,R,.42,.32,.12,.14)
    for s in(-1,1):kure(P(.42,s*.42,-.14),(.08,.13,.08),mat('#f2a58f',.7),R)
    boru([P(.55,-.2,-.2),P(.64,0,-.28),P(.55,.2,-.2)],.03,mat('#4f6a30'))
