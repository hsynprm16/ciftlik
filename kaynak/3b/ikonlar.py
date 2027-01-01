# Ürün ve menü resimleri (64x64, ortası (32,32))
from temel import *
from tarla import sap,yap,yes,don,cic,Y1,Y2,Y3
from susler import kP,tahta,KOYU,BE,KIR,ALT,kalpM,gulcuk,yildizM,tabela
K=Euler((radians(60),0,radians(45))).to_matrix();KE=K.to_euler()
def F(x,y,z=0):
    """x sağa, y yukarı, z kameraya"""
    return K@Vector((x,y,z))
def ik(ad,dz=-2.4,ol=1,ey=0):
    def k(f):
        def g():
            n0=len(S.objects);ZEMIN[0]=0;f();kaydir(n0,Matrix.Translation(Z*dz))
        T['ic'+ad]=(g,64,64,32,32,ol,(0,0),0);return f
    return k
def kF(c,r,m,ek=None,alt=3):
    R=K@Euler(ek).to_matrix() if ek else K
    return kure(c,r,m,R.to_euler(),alt)
def kutF(c,h,m,pah=.06,don_=0):
    c,h=Vector(c),Vector(h);return kutu(c-h,c+h,m,pah,(K@Matrix.Rotation(don_,3,'Z')).to_euler())
def levha(p,m,z0=-.2,z1=.2,pah=.08,C=(0,0,0)):
    """kameraya bakan çokgen levha"""
    import bmesh
    n=len(p);q=[Vector(C)+F(a,b,z0) for a,b in p]+[Vector(C)+F(a,b,z1) for a,b in p];me=bpy.data.meshes.new('l');me.from_pydata(q,[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]);me.update();b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);bmesh.ops.triangulate(b,faces=[f for f in b.faces if len(f.verts)>4]);b.to_mesh(me);b.free();return koy(me,Matrix(),m,pah)
PAR=lambda k,o=.06:mat(k,.22,o,parla=.9)
CAM=lambda k:mat(k,.1,.03,parla=1)
def tabak(r=2.7,k='#f7f3ea',z=0):torna([(r*.55,z),(r*.95,z+.28),(r,z+.42),(r*.96,z+.48),(r*.66,z+.26),(.02,z+.24)],mat(k,.25,.02,parla=.7),n=56);return z+.26
def yaprakF(p,a,u,en=.4,k=None):q=Vector(p)+F(cos(a)*u,sin(a)*u,.1);return kure((Vector(p)+q)/2,(u/2,en,.09),k or yes(),(K@Matrix.Rotation(a,3,'Z')).to_euler())
def parilti(p,r=.2):kF(p,(r,r*1.5,.06),mat('#ffffff',.2,0,isik=.7),(0,0,-.5),2)
def serp(n,r,z,ks,b=.12):
    for i in range(n):p=don(r*math.sqrt(random.random()),z);kure(p,(b*1.3,b,b*.8),mat(random.choice(ks),.5,.1),Euler((0,0,random.uniform(0,3))),2)
# --- sebze, meyve ---
@ik('bugday',-2.5)
def _():
    for i,(a,h) in enumerate(((-.62,3.3),(.62,3.3),(-.3,3.9),(.3,3.9),(0,4.3))):
        b=P(sin(a)*-.75,.1*i,.0);t=P(sin(a)*h*.72,.12*i,h*cos(a)*.72);sap(b,t,.1,mat('#d9a83a',.7,.08));u=(t-b).normalized();M=u.to_track_quat('Z','Y').to_matrix();v=u.cross(ON).normalized()
        for j in range(5):[kure(t+u*(j*.42-.5)+v*q*.27,(.27,.25,.4),mat(random.choice(['#f2c040','#e9b032','#ffd65c']),.5,.08),(M@Matrix.Rotation(q*.35,3,'Y')).to_euler()) for q in(-1,1)]
        kure(t+u*1.7,(.24,.24,.42),mat('#ffd65c',.5),M.to_euler())
    kureP(P(0,.5,1.15),(.85,.6,.32),KIR('#d8344a'))
@ik('havuc',0)
def _():
    a=Matrix.Rotation(-.7,3,'Z');q=lambda x,y,z=0:F(*(a@Vector((x,y,z))));torna([(.03,-2.6),(.4,-1.8),(.8,-.2),(1.02,.9),(.85,1.35),(.2,1.45)],mat('#f5822a',.45,.08,2,kab=.15),n=36,M=K@a@Matrix.Rotation(-pi/2,3,'X'))
    for i in range(6):b=(i-2.5)*.3;boru([q(0,1.3),q(sin(b)*.7,2.0,.1),q(sin(b)*1.7,2.9,.1)],.1,yes());[yap(q(sin(b)*(.5+j*.3),1.9+j*.28),q(sin(b)*(.5+j*.3)+s*.45,2.2+j*.28),.15,yes('#4fa53a','#6cc04a'),.07) for j in range(4) for s in(-1,1)]
def domatesI(r=2.15):
    m=PAR('#e3342c');[kure((cos(i*1.257)*r*.28,sin(i*1.257)*r*.28,r*.85),(r*.75,r*.75,r*.82),m,alt=4) for i in range(5)]
    for i in range(6):a=i*1.047;yap((0,0,r*1.62),(cos(a)*r*.68,sin(a)*r*.68,r*1.5),.22,yes(),.08)
    boru([(0,0,r*1.55),(.05,.05,r*1.85),(.25,.3,r*2.1)],.13,yes())
ik('domates',-2.0)(domatesI)
def kocan(c,u,k='#ffcf38',h=3.6,g0=.92):
    R=Vector(u).normalized().to_track_quat('Z','Y').to_matrix();torna([(g0*.8,0),(g0*.9,h*.3),(g0*.7,h*.75),(.05,h)],mat('#e0a520'),c,M=R,n=20)
    for j in range(12):
        t=j/12;g=g0*(1-t**2.6)*.98
        for i in range(13):b=(i+j%2*.5)*2*pi/13;kure(Vector(c)+R@Vector((cos(b)*g,sin(b)*g,.1+t*h)),(.235,.235,.19),mat(random.choice([k,'#ffdc62']),.3,.05,parla=.6),alt=2)
@ik('misir',0)
def _():
    u=F(.35,1,.1);kocan(F(-.75,-2.0),u,h=4.6)
    for a,x in((.25,-1.35),(-.75,.35),(-.25,-.3)):kF(F(x,-1.35,.35 if x==-.3 else .2),(.62,1.65,.28),yes('#6cbb48','#58ab40','#83cc58'),(0,0,-a-.2))
def cilekI(c=(0,0,0),s=1,M=None):
    M=M or Matrix.Identity(3);c=Vector(c);L=[(.05,-2.3),(.7,-1.7),(1.45,-.5),(1.85,.6),(1.65,1.3),(.8,1.7),(.05,1.75)];torna([(a*s,b*s) for a,b in L],PAR('#e5263f'),c,36,M)
    for j in range(5):
        z=-1.5+j*.62;r=[.88,1.32,1.62,1.85,1.75][j];n=[6,8,10,11,11][j];[kure(c+M@Vector((cos((i+j%2*.5)*2*pi/n)*r*s,sin((i+j%2*.5)*2*pi/n)*r*s,z*s)),(.1*s,.1*s,.15*s),mat('#ffe08a',.5),alt=2) for i in range(n)]
    for i in range(8):a=i*pi/4;yap(c+M@Vector((0,0,1.75*s)),c+M@Vector((cos(a)*1.5*s,sin(a)*1.5*s,(1.5+.2*(i%2))*s)),.33*s,yes(),.09*s)
    sap(c+M@Vector((0,0,1.7*s)),c+M@Vector((.15*s,.1*s,2.4*s)),.12*s,yes())
ik('cilek',0)(cilekI)
def ayci(c,r,s=1):
    for j in range(2):
        for i in range(16):a=(i+j*.5)*pi/8;kF(Vector(c)+F(cos(a)*r*.75,sin(a)*r*.75,-.1+j*.12),(r*.34,r*.15,.08),mat(random.choice(['#ffc21f','#ffd84d','#ffb30f']),.5,.06),(0,0,a),2)
    kF(c,(r*.5,r*.5,.3*s),mat('#6b4020',.9,.12,4,kab=.5));[kF(Vector(c)+F(cos(i*2.4)*r*.085*math.sqrt(i),sin(i*2.4)*r*.085*math.sqrt(i),.27*s-.0035*i),(r*.045,)*3,mat('#96673a',.7),alt=1) for i in range(28)]
@ik('aycicegi',0)
def _():ayci((0,0,0),2.75)
def kabakI(R=1.25,k='#ee7c1f',n=9):
    [kure((cos(i*2*pi/n)*R*.72,sin(i*2*pi/n)*R*.72,1.75),(R*.95,R*.62,1.75),mat(k,.35,.08,parla=.6),Euler((0,0,i*2*pi/n)),4) for i in range(n)];boru([(0,0,3.2),(.05,.05,3.9),(.5,.45,4.3)],.27,mat('#5d8a34',.7,.1));yap(P(.2,0,3.5),P(1.7,.4,3.7),.55,yes(),.1)
ik('kabak',-2.1,1.02)(kabakI)
@ik('lavanta')
def _():
    for i in range(19):
        a=(i-9)*.062;t=P(sin(a)*3.7,cos(i*1.7)*.7,3.0+cos(i*2.1)*.55);sap(P(-sin(a)*1.0,0,-.1),t,.06,mat('#7fa56a',.8));u=(t-P(0,0,0)).normalized();[kure(t+u*j*.22,(.22,.22,.17),mat(random.choice(['#8a5bd0','#a77ee6','#7748bd']),.7,.1),alt=2) for j in range(6)]
    kureP(P(0,.1,1.3),(.62,.5,.26),ALT())
@ik('yumurta',-1.7)
def _():
    for x,y,a,k in((-.95,.3,.0,'#fbf3e6'),(1.05,-.1,.35,'#e9c79c')):torna([(.05,0),(.9,.25),(1.42,1.2),(1.38,2.0),(.95,3.0),(.45,3.45),(.03,3.55)],mat(k,.4,.03,parla=.5),P(x,y,0),36,Matrix.Rotation(a,3,ON))
def etiket(r,z0,z1,f=None,k='#fffaf0'):
    """şişenin önündeki etiket"""
    v=[];n=14
    for i in range(n+1):a=-pi/4+(i/n-.5)*1.75;v+=[(cos(a)*r,sin(a)*r,z0),(cos(a)*r,sin(a)*r,z1)]
    me=bpy.data.meshes.new('e');me.from_pydata(v,[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]);me.update();[setattr(p,'use_smooth',True) for p in me.polygons];o=koy(me,Matrix(),mat(k,.6,.02));o.modifiers.new('s','SOLIDIFY').thickness=.08
    if f:f(P(0,r+.05,(z0+z1)/2))
def nokta(k,r=.42):return lambda p:kureP(p,(r,.12,r),mat(k,.4,.05))
def sutS(k='#fff',kap='#2f86b0',f=None):
    torna([(1.2,0),(1.4,.15),(1.4,3.0),(1.2,3.6),(.75,4.1),(.72,4.6)],mat('#f8fafc',.12,.02,parla=1));torna([(.86,4.45),(.86,5.0),(.75,5.08),(.02,5.08)],mat(kap,.4,.04));etiket(1.46,.7,2.4,f,'#dff1f8');kure(P(-.95,1.15,2.95),(.12,.12,.35),mat('#fff',.2,0,isik=.6),alt=2)
@ik('sut',-2.35)
def _():sutS(f=lambda p:[kureP(p+YAN*x+Z*z,(a,.1,b),mat('#4d3a33',.6)) for x,z,a,b in((-.3,.1,.4,.3),(.4,-.25,.28,.22))])
@ik('kecisut',-2.35)
def _():sutS(kap='#1f9a90',f=lambda p:(kureP(p-Z*.1,(.3,.12,.4),mat('#b87a42')),[boru([p+YAN*s*.15+Z*.2,p+YAN*s*.5+Z*.55,p+YAN*s*.65+Z*.25],.09,mat('#7d6a5c')) for s in(-1,1)]))
@ik('mandasut',-2.35)
def _():sutS(kap='#1f9a90',f=lambda p:(kureP(p-Z*.1,(.42,.12,.38),mat('#4d474c')),[boru([p+YAN*s*.3+Z*.1,p+YAN*s*.75+Z*.2,p+YAN*s*.65+Z*.6],.1,mat('#8d8388')) for s in(-1,1)]))
def yunI(k):
    m=mat(k,.92,.04,2,kab=.3)
    for x,y,z,r in((0,0,1.7,1.5),(-1.3,.2,1.2,1.1),(1.3,.1,1.2,1.15),(0,.6,1.0,1.2),(-.7,0,2.6,1.0),(.8,0,2.5,1.05)):kure(P(x,y,z),r,m)
    for x,y,z in((-.6,1.2,1.7),(.9,1.1,1.5),(.1,1.0,2.7)):halka(P(x,y,z),.42,.12,mat(k,.9),K,n=20,s=4.6)
ik('yun',-1.7,1.05)(lambda:yunI('#efe6d8'));ik('tiftikyun',-1.7,1.05)(lambda:(yunI('#f7eef2'),kF(P(1.3,1.6,.9),(.45,.4,.3),mat('#ffb7c6',.8))))
def kavanoz(k,kap,f=None,dolu=1):
    torna([(1.45,0),(1.7,.2),(1.75,1.0),(1.75,2.7),(1.5,3.3),(1.35,3.45)],mat(k,.13,.06,1.5,parla=1));torna([(1.55,3.3),(1.6,3.4),(1.6,4.15),(1.45,4.3),(.02,4.32)],mat(kap,.45,.05));halka((0,0,3.45),1.58,.08,mat('#ffffff',.5));etiket(1.82,.65,2.35,f);kure(P(-1.25,1.35,2.65),(.13,.13,.35),mat('#fff',.2,0,isik=.6),alt=2)
RE={'bal':('#f0a21a','#ffc233',lambda p:kutuP(p,(.35,.08,.35),mat('#f0a21a'),.05,0,(0,pi/4,0))),'recel':('#c81a38','#d8344a',lambda p:(torna([(.03,-.5),(.4,-.1),(.45,.15),(.1,.35)],KIR('#e5263f'),p,18),[yap(p+Z*.33,p+Z*.4+YAN*s*.4,.12,yes()) for s in(-1,1)])),
'kirazrecel':('#7d0f28','#4f9e3a',lambda p:[kure(p+YAN*s*.32-Z*.15,.27,PAR('#c0152f')) for s in(-1,1)]),'gulrecel':('#f0708f','#d8344a',lambda p:gulcuk(p,.42,'#dc2f48')),'pekmez':('#35162a','#8a5bc0',lambda p:[kure(p+YAN*x+Z*z,.2,PAR('#6b3a9a')) for x,z in((-.3,.2),(0,.2),(.3,.2),(-.15,-.1),(.15,-.1),(0,-.38))]),
'incirrecel':('#7a3a4a','#6b3a78',lambda p:torna([(.03,-.45),(.4,-.2),(.3,.25),(.08,.6)],PAR('#6b3a78'),p,18)),'findikezme':('#8a5430','#c98a4a',lambda p:[kure(p+YAN*s*.3,(.27,.2,.3),PAR('#c98a4a')) for s in(-1,1)])}
for _k,_v in RE.items():ik(_k,-2.0,1.05)(lambda v=_v:kavanoz(*v))
@ik('zeytin',0)
def _():
    for x,y in((-1.0,-1.2),(1.05,-1.0)):kF(F(x,y,.3),(1.0,1.3,1.0),PAR('#3a2c48'),(0,0,-.2*x),4);parilti(F(x-.35,y+.45,1.2),.16);sap(F(x*.9,y+1.2,.2),F(0,1.9),.08,mat('#7d6a3a'))
    sap(F(-2.2,2.0),F(2.2,1.7),.1,mat('#7d6a3a'));[yaprakF(F(x,1.9),a,1.5,.3,yes('#7d9f6a','#93b37e','#6a8c5a')) for x,a in((-1.6,.7),(-.8,2.4),(.3,.6),(1.2,.9),(1.8,-.3),(-2.0,-2.7))]
def meyveI(k,s=1.0,y=1,uz=.95):
    m=PAR(k);[kure((cos(i*pi/2+.4)*.42,sin(i*pi/2+.4)*.42,2.0),(1.62,1.62,1.85*uz),m,alt=4) for i in range(4)];boru([(0,0,3.3),(.05,.05,3.8),(.25,.25,4.3)],.12,mat('#6d4025'));yap(P(.1,0,3.8),P(1.9,.3,4.2),.48,yes(),.1) if y else 0;kF(P(-.95,1.4,2.8),(.25,.4,.08),mat('#fff',.2,0,isik=.55),(0,0,-.5),2)
ik('elma',-2.3)(lambda:meyveI('#d8241f'))
@ik('seftali',-2.2)
def _():kure((0,0,2),(2.05,2.05,1.95),mat('#ff9a5c',.6,.12,.6),alt=4);kureP(P(.75,.75,2.0),(1.35,1.3,1.65),mat('#f5705a',.6,.08,.6),alt=4);boru([(0,0,3.6),(.1,.1,4.2)],.12,mat('#6d4025'));yap(P(.1,0,3.9),P(2.0,.3,4.3),.52,yes(),.1)
@ik('patates',-1.5)
def _():
    for x,y,z,a,s in((-.6,-.5,2.0,.5,.95),(.5,.6,1.1,-.35,1.1)):
        kureP(P(x,y,z),(1.95*s,1.15*s,1.1*s),mat('#c8965a',.8,.1,2,kab=.2),0,(0,a,0),4);[kF(P(x+q*.6,y+1.1*s,z+q*-a*.5+.35*(-1)**q),(.14,.08,.05),mat('#94672f')) for q in(-2,-1,0,1,2)]
@ik('pancar',-2.6)
def _():torna([(.03,0),(.2,.5),(.9,1.1),(1.75,1.9),(1.8,2.6),(1.2,3.2),(.3,3.4)],PAR('#8f2450',.1));[(sap((0,0,3.2),P(a*1.1,.1,4.1),.11,mat('#c23a6a')),kureP(P(a*1.7,.1,4.9),(.5,.14,.95),yes('#58ab40','#6dbd4c'),0,(0,a*.5,0))) for a in(-1,0,1)]
def biberI(c=(0,0,0),k='#d8261f',s=1):torna([(a*s,z*s) for a,z in((.03,0),(.45,.7),(.9,2.0),(1.2,3.3),(1.0,3.9),(.3,4.0))],PAR(k),c,30);boru([Vector(c)+Z*3.9*s,Vector(c)+Z*4.5*s,Vector(c)+Z*4.9*s+YAN*.5*s],.17*s,yes());[yap(Vector(c)+Z*4.0*s,Vector(c)+Vector((cos(i*1.257),sin(i*1.257),3.75))*s,.25*s,yes(),.08) for i in range(5)]
ik('biber',-2.4)(biberI)
@ik('pamuk',-2.4)
def _():[kure(P(x,y,z),r,mat('#f5f1e9',.95,.02,2,kab=.25)) for x,y,z,r in((-1.1,.2,3.2,1.15),(1.1,.2,3.2,1.15),(0,.5,3.0,1.1),(0,0,4.0,1.15))];sap((0,0,0),(0,0,2.3),.16,mat('#8a6238'));[yap((0,0,2.0),P(s*1.6,.5,2.0),.42,mat('#8a6238'),.09) for s in(-1,1)];yap((0,0,.7),P(-1.7,.3,1.0),.45,yes(),.1)
@ik('karpuz',0)
def _():
    n=24
    def yarim(r,m,z0,z1,y=.9):levha([(cos(-i*pi/n)*r,y+sin(-i*pi/n)*r) for i in range(n+1)],m,z0,z1,.06)
    yarim(2.9,mat('#2f8a42',.4,.1),-.55,.45);yarim(2.62,mat('#e9f5c8',.5),-.56,.5);yarim(2.42,mat('#ea3c4c',.45,.08,2),-.57,.56);[kF(F(x,y,.6),(.1,.17,.05),mat('#2a1a18',.3)) for x,y in((-1.5,.3),(-.6,.4),(.4,.35),(1.4,.3),(-1.0,-.45),(0,-.4),(1.0,-.5),(-.4,-1.1),(.5,-1.1))]
def gulI(z=3.6,s=1,c=(0,0,0)):
    c=Vector(c)+Z*z;kure(c,.8*s,KIR('#c22840'),alt=3)
    for k in range(3):
        for a in range(5+k):b=(a+k*.5)*2*pi/(5+k);v=Vector((cos(b),sin(b),.55-k*.45)).normalized();kure(c+v*(.55+k*.32)*s,(.72*s+k*.12*s,.72*s+k*.1*s,.2*s),mat(['#d02a44','#dc3a54','#e84e66'][k],.55,.1),v.to_track_quat('Z','Y').to_euler())
@ik('gul',-2.5)
def _():gulI();sap((0,0,0),(0,0,3),.14,yes());yap((0,0,1.0),P(-1.7,.3,1.5),.45,yes(),.1);yap((0,0,1.4),P(1.7,.3,1.9),.45,yes(),.1)
def kirazI(s=1):
    for x,z in((-1.15,1.2),(1.15,1.1)):kure(P(x,0,z),1.2,PAR('#c0152f'),alt=4);kF(P(x-.4,1.1,z+.6),(.2,.3,.06),mat('#fff',.2,0,isik=.6),(0,0,-.5),2);boru([P(x,0,z+1.0),P(x*.7,0,3.4),P(.4,0,4.6)],.08,mat('#5a8a34'))
    yap(P(.4,0,4.5),P(-1.7,.3,4.3),.5,yes(),.1)
ik('kiraz',-2.2)(kirazI)
def balikI(k,k2,c=(0,0,0),s=1,ben=0):
    q=lambda x,y,z=0:Vector(c)+F(x*s,y*s,z*s);kF(q(-.35,0),(2.25*s,1.12*s,.75*s),mat(k,.3,.08,parla=.7),None,4);kF(q(-.35,-.35,.08),(2.0*s,.78*s,.72*s),mat(k2,.35,.05,parla=.7),None,4)
    for a in(-.5,.5):kF(q(2.2,.62*(1 if a>0 else -1)),(.95*s,.4*s,.14*s),mat(k,.4,.12),(0,0,a*1.6))
    kF(q(-.2,1.1),(.85*s,.42*s,.12*s),mat(k,.4,.14),(0,0,-.2));kF(q(.2,-.35,.75),(.55*s,.24*s,.07*s),mat(k,.4,.14),(0,0,-.4));kF(q(-1.65,.25,.52),(.25*s,.25*s,.12*s),mat('#fff',.2));kF(q(-1.7,.25,.62),(.14*s,.14*s,.08*s),mat('#1d1512',.1));halka(q(-1.0,0,.32),.75*s,.045*s,mat(k,.5,.0),K,n=14,b=-1,s=2)
    if ben:[kF(q(random.uniform(-.7,1.2),random.uniform(-.1,.7),.6),(.1*s,.1*s,.2*s),mat('#d8486a'),alt=2) for _ in range(9)]
ik('sazan',0,1.05)(lambda:balikI('#b88a3e','#e8c988'));ik('alabalik',0,1.05)(lambda:balikI('#6f988c','#f0b8b0',ben=1));ik('levrek',0,1.05)(lambda:balikI('#7890a8','#d5e0ea'))
@ik('sogan',-2.3)
def _():
    torna([(.1,0),(1.1,.3),(1.95,1.4),(1.85,2.4),(1.0,3.3),(.35,4.0),(.25,4.4)],mat('#cf8a3e',.3,.1,parla=.7));[boru([(0,0,4.1),P(a*.4,0,4.7),P(a*1.1,0,5.2)],.14,yes()) for a in(-1,0,1)]
    for i in range(9):b=-pi/4+(i-4)*.35;boru([Vector((cos(b)*r,sin(b)*r,z)) for r,z in((.5,.12),(1.2,.35),(1.98,1.4),(1.88,2.4),(1.02,3.3),(.4,3.95))],.035,mat('#a8641f'))
def uzumI(k=('#7a3fb0','#8f55c4','#653098')):
    for j in range(6):
        w=[1.75,1.7,1.4,1.05,.65,.1][j];n=[9,9,7,5,3,1][j];[kure(P(cos(i*2*pi/n+j)*w,sin(i*2*pi/n+j)*w*.6,3.4-j*.62),.56,PAR(random.choice(k))) for i in range(n)]
    sap((0,0,3.3),P(.2,0,4.8),.13,mat('#6d4025'));yap(P(.1,0,4.2),P(2.0,.3,4.5),.7,yes(),.1)
ik('uzum',-2.3)(uzumI)
@ik('cay',-2.4)
def _():sap((0,0,0),(0,0,3.6),.13,yes());[kureP(P(x,.1,z),(.52,.13,u),mat(k,.45,.1,parla=.5),0,(0,a,0)) for x,z,u,a,k in((-1.15,1.9,1.35,-.95,'#3f9132'),(1.15,1.9,1.35,.95,'#3f9132'),(-.72,3.4,1.25,-.55,'#6cbb48'),(.72,3.4,1.25,.55,'#6cbb48'),(0,4.1,1.15,0,'#b5e05c'))]
def ahuduI(c=(0,0,0),s=1):
    for j in range(6):
        w=[1.35,1.6,1.5,1.2,.8,.2][j]*s;n=[9,10,10,8,5,1][j];[kure(Vector(c)+Vector((cos((i+j%2*.5)*2*pi/n)*w,sin((i+j%2*.5)*2*pi/n)*w,(3.4-j*.58)*s)),.47*s,PAR(random.choice(['#d8265c','#e8447a','#c71f50']))) for i in range(n)]
    kure(Vector(c)+Z*2.2*s,(1.2*s,1.2*s,1.5*s),mat('#a81a45'));[yap(Vector(c)+Z*3.8*s,Vector(c)+Vector((cos(i*1.047)*1.5,sin(i*1.047)*1.5,3.9))*s,.3*s,yes(),.09) for i in range(6)];sap(Vector(c)+Z*3.7*s,Vector(c)+Z*4.6*s,.13*s,yes())
ik('ahududu',-2.2)(ahuduI)
@ik('safran',-1.7)
def _():
    for h,n,u,k in((0,6,2.5,'#8347c4'),(.5,6,2.1,'#9a5fd6')):
        for i in range(n):a=(i+h)*2*pi/n;v=Vector((cos(a),sin(a),0));yap(Z*.6,v*u*.85+Z*(1.7+h*1.6),.62,mat(k,.5,.1),.11)
    [sap((0,0,.8),don(.55,3.6),.12,mat('#f0481f',.5)) for _ in range(4)];sap((0,0,-.9),(0,0,.6),.16,mat('#cfe0b8'))
def narI():
    kure((0,0,1.9),(2.0,2.0,1.85),PAR('#c02238'),alt=4);[kure((cos(i*1.047)*.42,sin(i*1.047)*.42,3.95),(.17,.17,.5),mat('#a51d33'),Euler((-sin(i*1.047)*.3,cos(i*1.047)*.3,0))) for i in range(6)];y=P(.75,1.0,.35).normalized();c=Z*1.8;M=y.to_track_quat('Z','Y').to_matrix();silindir(c+y*1.2,c+y*1.92,1.0,mat('#fbe3c4',.6));[kure(c+y*1.95+M@Vector((cos(i*2.4)*.22*math.sqrt(i),sin(i*2.4)*.22*math.sqrt(i),0)),.23,PAR('#d81f3c'),alt=2) for i in range(16)]
ik('nar',-2.1)(narI)
@ik('limon',0)
def _():torna([(.05,-2.6),(.35,-2.35),(1.1,-1.8),(1.65,-.6),(1.65,.6),(1.1,1.7),(.4,2.2),(.3,2.5),(.05,2.6)],mat('#ffd42e',.35,.06,3,kab=.12,parla=.7),n=40,M=K@Matrix.Rotation(-.9,3,'Z')@Matrix.Rotation(-pi/2,3,'X'));yaprakF(F(1.7,1.3),.55,1.6,.5);parilti(F(-.6,.7,1.5),.25)
@ik('ceviz',-1.9)
def _():
    m=mat('#a87440',.7,.12,2,kab=.5);kure((0,0,1.9),(1.95,1.8,1.95),m,alt=4);halka((0,0,1.9),1.92,.16,mat('#8a5a2e'),yonM()@Matrix.Rotation(pi/2,3,'Y'),48)
    for i in range(26):a=random.uniform(-2.4,.8);t=random.uniform(-.7,1.1);v=lambda a,t:Vector((cos(a)*cos(t)*1.95,sin(a)*cos(t)*1.85,1.9+sin(t)*1.95));boru([v(a,t),v(a+.2,t+.15),v(a+.1,t+.35)],.07,mat('#8a5a2e'))
    yap(P(0,0,3.8),P(1.6,.2,4.3),.45,yes(),.1)
@ik('enginar',-2.3)
def _():
    sap((0,0,0),(0,0,1.2),.36,yes('#7fae6a'));R=1.85;c=Z*2.6;kure(c,(1.4,1.4,1.6),mat('#7fae6a'))
    for j in range(6):
        for a in range(8):b=(a+j*.5)*pi/4;t=-.6+j*.36;v=Vector((cos(b)*cos(t),sin(b)*cos(t),sin(t)));kure(c+v*R*.82,(.72,.62,.2),yes('#8dbb72','#79a862','#9ac884'),(v+Z*.25).to_track_quat('Z','Y').to_euler())
    [yap(c+Z*1.5,c+don(.45,2.5),.14,mat('#9a6fc8'),.08) for _ in range(14)]
@ik('susam',-1.8)
def _():
    torna([(1.2,.1),(1.9,.9),(2.2,1.5),(2.1,1.55),(1.8,1.1)],tahta('#b87a45'));kure((0,0,1.35),(1.95,1.95,.75),mat('#e8cf8e',.8));[kure((cos(i*2.4)*.23*math.sqrt(i),sin(i*2.4)*.23*math.sqrt(i),2.1-.0085*i),(.2,.13,.1),mat(random.choice(['#f5e2ae','#ecd692','#dcc06e']),.6),Euler((0,0,i)),2) for i in range(70)];sap(P(1.4,0,1.5),P(2.0,0,4.6),.07,yes());[kure(P(1.5+j*.09+s*.2,.05,2.6+j*.36),(.15,.15,.26),yes('#8cc85e','#74b64a'),alt=2) for j in range(6) for s in(-1,1)]
@ik('kusburnu',-2.2)
def _():
    for x,y,z,s in((-1.15,.2,1.2,1),(1.15,.1,1.5,1),(0,.9,.9,.85)):kureP(P(x,y,z),(.88*s,.85*s,1.2*s),PAR('#e0341f'),alt=4);[kure(P(x,y,z-1.2*s)+don(.2),(.09,.09,.22),mat('#6a4a20')) for _ in range(4)];boru([P(x,y,z+1.1*s),P(x*.5,0,3.6),P(.1,0,4.6)],.08,mat('#6d6a2a'))
    yap(P(.1,0,4.3),P(-1.7,.3,4.4),.48,yes(),.1);yap(P(.1,0,4.2),P(1.8,.3,4.2),.48,yes(),.1)
@ik('findik',-1.6)
def _():
    for x,y,z,s in((-1.1,0,1.4,1),(1.2,.2,1.3,.95),(0,1.0,.9,.9)):
        torna([(.05,0),(.9,.3),(1.25,1.0),(1.05,1.7),(.4,2.3),(.05,2.45)],mat('#b8722f',.35,.12,parla=.6),P(x,y,z-1.2),30);kure(P(x,y,z-1.05),(1.0*s,1.0*s,.3),mat('#e0c090',.8))
    yap(P(0,0,2.9),P(-1.6,.2,3.7),.6,yes(),.1);yap(P(0,0,2.9),P(1.5,.2,3.9),.6,yes(),.1)
def incirS(c,s=1,k='#6b3a78'):torna([(a*s,b*s) for a,b in((.05,0),(1.1,.25),(1.6,1.2),(1.35,2.2),(.6,3.2),(.25,3.9),(.2,4.3))],mat(k,.4,.12,1.5,parla=.5),c,32)
@ik('incir',-2.0)
def _():
    incirS(P(-.85,-.2,0));c=P(1.2,1.2,1.15);kF(c,(1.3,1.45,.55),mat('#6b3a78',.4,.1));kF(c+F(0,0,.32),(1.12,1.26,.42),mat('#f5e6d0',.6));kF(c+F(0,-.05,.5),(.85,.98,.35),mat('#d8405a',.5,.1));[kF(c+F(cos(i*2.4)*.16*math.sqrt(i),sin(i*2.4)*.18*math.sqrt(i),.84-.012*i),(.07,.09,.05),mat('#ffe0a0'),alt=1) for i in range(22)]
# --- yemekler ---
@ik('ekmek',-1.3)
def _():kureP(P(0,0,1.3),(2.75,1.75,1.4),mat('#d08a3a',.55,.12,.8,kab=.1),alt=4);[kureP(P(x,.75,2.3),(.22,.95,.2),mat('#f6d49a',.7,.05),0,(-.5,0,.45)) for x in(-1.5,-.5,.5,1.5)]
@ik('menemen',-1.0)
def _():
    d=mat('#37434a',.4,.05,parla=.6);torna([(2.0,0),(2.5,.7),(2.55,.95),(2.35,.95),(2.2,.5)],d);torna([(2.32,.55),(2.32,.8),(.02,.82)],mat('#e2452c',.4,.1,1.5,kab=.2));cubuk(P(2.4,.0,.8),P(3.2,-1.6,1.5),.24,d)
    for x,y in((-.8,.1),(.85,.5)):kureP(P(x,y,.85),(.85,.8,.13),mat('#fffaf0',.3));kureP(P(x,y,.95),(.38,.38,.25),PAR('#ffb31a'))
    serp(16,2.0,.9,['#4f9e3a','#6cbb48','#ffc32e'],.15)
@ik('peynir',-1.3)
def _():
    p=[P(-2.7,.9,0),P(2.5,1.0,0),P(2.0,-1.7,0)];v=p+[q+Z*2.1 for q in p];me=bpy.data.meshes.new('p');me.from_pydata(v,[],[(2,1,0),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)]);import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();koy(me,Matrix(),mat('#ffcf45',.45,.05),.14);[kureP(P(x,.97,z),(r,.12,r),mat('#e0a51f',.6)) for x,z,r in((-.9,.8,.35),(.4,1.3,.45),(1.4,.6,.3),(1.8,1.5,.2))];[kureP(P(x,y,2.1),(r,r*.8,.08),mat('#e0a51f',.6)) for x,y,r in((.6,-.1,.35),(1.6,-.6,.3))]
def sise(k,kap,f=None):torna([(1.05,0),(1.2,.15),(1.2,2.7),(.95,3.3),(.42,3.9),(.4,4.6)],CAM(k));torna([(.5,4.5),(.5,5.15),(.02,5.2)],mat(kap,.6,.06));etiket(1.26,.7,2.2,f);kure(P(-.8,1.0,2.6),(.1,.1,.35),mat('#fff',.2,0,isik=.6),alt=2)
ik('zeytinyagi',-2.45)(lambda:sise('#a9ad2e','#8a5a34',lambda p:kureP(p,(.28,.12,.38),PAR('#3a2c48'))));ik('aycicekyagi',-2.45)(lambda:sise('#ffc32e','#d8344a',lambda p:([kureP(p+YAN*cos(i*.785)*.35+Z*sin(i*.785)*.35,(.17,.08,.17),mat('#ffb30f')) for i in range(8)],kureP(p,(.24,.13,.24),mat('#6b4020')))));ik('gulsuyu',-2.45)(lambda:sise('#ffa3b8','#d8344a',lambda p:gulcuk(p,.36,'#dc2f48')))
def dokukup(p,m,c=(0,0,0),kal=.4):return levha(p,m,-kal,kal,.22,c)
@ik('kazak',0)
def _():
    m=mat('#d8344a',.9,.08,3,kab=.25);dokukup([(-1.5,-2.4),(1.5,-2.4),(1.6,.6),(2.3,-.4),(2.95,.4),(1.5,2.2),(.7,2.35),(0,1.95),(-.7,2.35),(-1.5,2.2),(-2.95,.4),(-2.3,-.4),(-1.6,.6)],m);w=mat('#fff4e6',.9);boru([F(-1.5+i*.5,.35*(-1)**i,.5) for i in range(7)],.15,w);cubuk(F(-1.45,-1.0,.48),F(1.45,-1.0,.48),.14,mat('#ffc32e',.9));[cubuk(F(-1.4+i*.35,-2.3,.35),F(-1.4+i*.35,-1.9,.42),.1,mat('#b9283e',.9)) for i in range(9)]
@ik('gomlek',0)
def _():
    dokukup([(-1.5,-2.4),(1.5,-2.4),(1.5,.5),(2.2,-.4),(2.9,.35),(1.5,2.2),(.7,2.35),(0,1.6),(-.7,2.35),(-1.5,2.2),(-2.9,.35),(-2.2,-.4),(-1.5,.5)],mat('#e9eff5',.8,.05,1.2,kab=.1));[levha([(0,1.5),(s*.35,.85),(s*1.15,1.75),(s*.7,2.5)],mat('#ffffff',.7),.3,.55,.05) for s in(-1,1)];cubuk(F(0,1.4,.4),F(0,-2.3,.4),.05,mat('#c5d0da'));[kF(F(.2,.6-i*.8,.48),(.14,.14,.08),mat('#1f9a90')) for i in range(4)]
@ik('atki',0)
def _():
    m=mat('#2f86b0',.9,.08,3,kab=.25);w=mat('#fff4e6',.9);halka(F(0,1.15),1.35,.62,m,K@Matrix.Diagonal((1.25,1,1)),48)
    for x,y,a,z in((-.45,-1.25,-.16,.35),(.75,-1.5,.12,.6)):
        q=lambda u,v,d=0:F(x+cos(a)*u-sin(a)*v,y+sin(a)*u+cos(a)*v,z+d);kutF(q(0,0),(.72,1.35,.24),m,.18,a);[kutF(q(0,-.95+i*.45,.03),(.74,.11,.25),w,.05,a) for i in(0,1)];[cubuk(q(-.55+i*.275,-1.35),q(-.55+i*.275,-1.8),.09,m) for i in range(5)]
    kutF(F(.1,-.1,.6),(.85,.5,.3),m,.22,-.1)
@ik('hd_el',0)
def _():
    t=mat('#f3c9a0',.6,.04);n0=len(S.objects);kF((0,-.0,0),(1.35,1.3,.6),t,None,4);kutF(F(0,-.35),(1.2,.95,.5),t,.4)
    for x,y,u,a in((-.95,.9,1.2,.2),(-.33,1.1,1.5,.06),(.33,1.1,1.45,-.06),(.95,.85,1.1,-.2)):cubuk(F(x,y*.5),F(x-sin(a)*u*1.1,y+u*.8),.33,t)
    cubuk(F(1.0,-.6),F(2.1,.35),.36,t);torna([(1.0,-1.2),(1.15,-1.2),(1.2,-2.4),(1.0,-2.4)],mat('#0f8b8d',.7,.06),M=K@Matrix.Rotation(-pi/2,3,'X'),n=36);kaydir(n0,(K@Matrix.Rotation(-.18,3,'Z')@K.inverted()).to_4x4());g=mat('#ffc32e',.5);[boru([F(cos(b)*r-.1,sin(b)*r+.6) for b in[c+j*.12 for j in range(6)]],.13,g) for c,r in((2.35,2.55),(.35,2.7))]
@ik('hd_dans',0)
def _():
    m=mat('#8a5bd0',.3,.04,parla=.7);r=KIR('#e4475c');kF(F(-1.35,-1.7),(.85,.65,.5),m,(0,0,.4));kF(F(1.35,-1.25),(.85,.65,.5),m,(0,0,.4));cubuk(F(-.68,-1.5),F(-.68,1.7),.17,m);cubuk(F(2.02,-1.05),F(2.02,2.15),.17,m);levha([(-.85,1.0),(2.2,1.5),(2.2,2.5),(-.85,2.0)],m,-.2,.2,.1);kalpM(F(-2.0,1.6,.2),.62,r,.2,K@Matrix.Rotation(-pi/2,3,'X'))
@ik('komposto',-2.2)
def _():torna([(1.3,.3),(1.75,4.0)],CAM('#ffbe6a'));torna([(.9,0),(1.0,.3),(1.3,.4)],mat('#e6f1f6',.1,0,parla=1));halka((0,0,4.05),1.75,.12,mat('#f2f9fc',.1,parla=1));[kure(P(x,y,z),.55,PAR(k)) for x,y,z,k in((-.7,.4,4.0,'#ff8a5c'),(.7,.5,4.05,'#ffa060'),(0,-.5,4.1,'#f5705a'))];[kureP(P(x,1.5,z),(.5,.25,.5),mat('#f5804a',.3)) for x,z in((-.5,1.4),(.5,2.4),(-.3,3.0))]
@ik('kahvalti',-.8)
def _():
    z=tabak(2.9);kureP(P(-1.4,-.7,z+.3),(.85,.6,.45),mat('#d08a3a',.6,.1));kutuP(P(.9,-1.1,z+.35),(.55,.5,.35),mat('#ffcf45',.5),.08,.4);kureP(P(.1,.8,z+.1),(.85,.75,.13),mat('#fffaf0',.3));kureP(P(.1,.8,z+.2),(.36,.36,.24),PAR('#ffb31a'));[kure(P(1.5+random.uniform(-.4,.4),.3+random.uniform(-.4,.5),z+.25),.26,PAR('#3a2c48')) for _ in range(5)];[kure(P(-1.5+i*.45,.75,z+.3),.36,PAR('#e3342c')) for i in(0,1)]
def kase(k,ic,ust=None,kab=.1,r=2.4):
    torna([(1.0,0),(1.15,.25),(1.9,1.0),(r,2.0),(r,2.15),(r-.2,2.15),(r-.35,1.7)],mat(k,.3,.05,parla=.6));torna([(r-.25,1.75),(r-.22,1.9),(.02,1.95)],mat(ic,.45,.1,1.5,kab=kab));ust and ust(1.98)
TUR='#1f8f8d'
ik('salata',-1.6,1.05)(lambda:kase(TUR,'#5fae44',lambda z:([kure(don(random.uniform(0,1.7),z+random.uniform(.0,.55)),(.65,.5,.12),yes('#6cbb48','#8fd35f','#4f9e3a'),Euler((random.uniform(-1,1),random.uniform(-1,1),0))) for _ in range(26)],[kure(don(random.uniform(.3,1.5),z+.6),(.42,.42,.3),PAR('#e3342c')) for _ in range(6)],[kure(don(random.uniform(.3,1.4),z+.65),(.3,.3,.1),mat('#ffe9b0')) for _ in range(4)])))
def duman():[boru([P(x,-.5,3.0),P(x+.25,-.5,3.6),P(x-.15,-.5,4.2),P(x+.15,-.5,4.8)],.1,mat('#ffffff',.9,0,isik=.25)) for x in(-.6,.7)]
ik('corba',-2.0)(lambda:kase(TUR,'#f0a84a',lambda z:(serp(14,1.7,z,['#f5872a','#6cbb48','#e3342c','#ffe08a'],.24),duman())));ik('sogancorba',-2.0)(lambda:kase(TUR,'#e8c078',lambda z:([halka(don(random.uniform(.3,1.4),z+.05),.36,.09,mat('#fff4d8',.4),n=20) for _ in range(6)],duman())));ik('asure',-1.6,1.05)(lambda:kase(TUR,'#dcb27a',lambda z:([kure(don(random.uniform(0,1.8),z),(.25,.22,.2),PAR(random.choice(['#c0152f','#8a4a20','#f5e2ae','#ff9a3c','#6b3a78']))) for _ in range(34)])))
ik('sutlac',-1.5,1.1)(lambda:(torna([(1.5,0),(1.7,.2),(2.2,2.0),(2.2,2.2),(2.0,2.2),(1.9,1.8)],mat('#b9653a',.6,.1)),torna([(1.95,1.85),(1.95,2.0),(.02,2.05)],mat('#fff1d0',.4)),[kure(don(random.uniform(.2,1.2),2.02),(random.uniform(.4,.8),.4,.05),mat(random.choice(['#a8642a','#c98a4a','#8a4a1c']),.4)) for _ in range(6)]))
ik('yogurt',-1.7,1.05)(lambda:(torna([(1.5,0),(1.7,.2),(2.1,2.7),(2.2,2.9),(2.2,3.1),(2.0,3.1)],mat('#b9653a',.7,.1)),halka((0,0,2.1),2.06,.09,BE()),torna([(2.0,2.8),(1.95,3.1),(1.4,3.4),(.6,3.35),(.02,3.7)],mat('#fffcf5',.3,.01,parla=.6))))
@ik('tatli',-1.5)
def _():z=tabak(2.7);torna([(1.7,z),(1.75,.6),(1.4,1.8),(.9,2.5),(.4,2.75),(.02,2.8)],mat('#e8761d',.3,.1,parla=.7));torna([(1.05,2.3),(.9,2.65),(.45,2.95),(.02,3.05)],mat('#fff8ea',.4));[cubuk((cos(i*.9)*.95,sin(i*.9)*.95,2.4),(cos(i*.9)*1.35,sin(i*.9)*1.35,1.6+.25*(i%3)),.2,mat('#fff8ea',.4)) for i in range(7)];serp(12,.8,3.0,['#6cbb48','#8a5a34'],.12)
@ik('sabun',-1.2)
def _():
    m=mat('#a77ee6',.3,.05,parla=.7);kutuP(P(0,0,1.0),(2.5,1.4,.85),m,.5);kutuP(P(0,0,1.75),(1.7,.75,.15),mat('#bd9af0',.35),.12);[kure(P(x,y,z),r,CAM('#e4f3ff')) for x,y,z,r in((1.7,.4,2.6,.65),(2.4,.2,3.5,.42),(1.1,-.2,3.4,.35),(-1.9,1.3,.5,.5))]
@ik('patatesk',-2.4)
def _():
    for i in range(16):x=-1.3+(i%6)*.52+random.uniform(-.05,.05);kutuP(P(x,-.5+(i//6)*.45,3.1+random.uniform(-.3,.6)),(.2,.2,1.5),mat(random.choice(['#ffd24a','#f5bc32','#ffe07a']),.5,.08),.05,0,(0,(x)*.1,0))
    v=[P(x*w,y*d,z) for z,w,d in((0,1.25,.8),(2.9,1.75,1.1)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))];me=bpy.data.meshes.new('k');me.from_pydata(v,[],[(3,2,1,0),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);me.update();koy(me,Matrix(),KIR('#dc3a45')).modifiers.new('s','SOLIDIFY').thickness=.1;kureP(P(0,1.05,1.6),(.6,.12,.6),BE())
@ik('balik',-1.2)
def _():
    z=tabak(2.9);n0=len(S.objects);kureP(P(-.3,.1,z+.75),(1.85,.55,.95),mat('#c07a34',.4,.12,parla=.6),alt=4);[kureP(P(1.75,.1,z+.75+s*.45),(.65,.15,.35),mat('#a8642a',.5),0,(0,-s*.7,0)) for s in(-1,1)];[boru([P(x,.6,z+.35),P(x+.1,.68,z+.8),P(x+.05,.5,z+1.25)],.07,mat('#6d3a18')) for x in(-.9,-.3,.3,.9)];kureP(P(-1.5,.52,z+.95),(.17,.1,.17),mat('#fff'));kureP(P(-1.5,.6,z+.95),(.09,.06,.09),mat('#222'));silindir(P(1.4,1.3,z+.05),P(1.4,1.3,z+.2),.6,mat('#ffd93a'));yap(P(-1.7,1.5,z+.1),P(-.6,1.6,z+.3),.3,yes(),.1)
@ik('dolma',-1.4)
def _():
    z=tabak(2.8)
    for x,k in((-1.05,'#5fae44'),(1.05,'#d8261f')):torna([(.8,z),(1.02,.8),(1.05,1.9),(.95,2.3)],PAR(k),P(x,.1,0),32);torna([(.95,2.2),(.85,2.5),(.02,2.65)],mat('#f5dfae',.8,.1,4,kab=.6),P(x,.1,0),24);[kure(P(x,.1,2.55)+don(random.uniform(0,.6)),(.15,.09,.08),mat(random.choice(['#fff4d8','#6cbb48','#e3342c'])),alt=2) for _ in range(12)]
@ik('kurabiye',0)
def _():
    for x,y,z in((.8,-.75,-.3),(-.7,.7,.4)):silindir(F(x,y,z-.25),F(x,y,z+.1),1.75,mat('#d99a4c',.8,.1));kF(F(x,y,z+.1),(1.72,1.72,.3),mat('#e2a85c',.8,.1,2,kab=.3),None,4);[kF(F(x+cos(i*2.4)*.44*math.sqrt(i),y+sin(i*2.4)*.44*math.sqrt(i),z+.38-.012*i),(.2,.2,.13),mat('#4a2818',.4)) for i in range(11)]
@ik('misirekmegi',-1.3)
def _():kutu((-1.75,-1.75,0),(1.75,1.75,1.7),mat('#e8b53a',.75,.1,2.5,kab=.5),.2);kutu((-1.78,-1.78,1.5),(1.78,1.78,1.95),mat('#c98a2c',.65,.12,2,kab=.3),.18);serp(16,1.4,1.97,['#ffd65c','#a86a1c'],.14)
def turtaT(k,ust):torna([(1.9,0),(2.5,.8),(2.6,1.0)],mat('#d99a4c',.7,.1));[kure((cos(i*2*pi/20)*2.45,sin(i*2*pi/20)*2.45,1.1),(.42,.42,.32),mat('#e2a85c',.6,.1)) for i in range(20)];torna([(2.3,.9),(2.2,1.2),(.02,1.35)],mat(k,.3,.1,2,kab=.2,parla=.6));ust(1.35)
def kafes(z):
    for i in range(-2,3):
        w=math.sqrt(2.3**2-(i*.8)**2);boru([Vector((-w,i*.8,z-.15)),Vector((0,i*.8,z+.12)),Vector((w,i*.8,z-.15))],.2,mat('#eab86a',.6,.1));boru([Vector((i*.8,-w,z-.15)),Vector((i*.8,0,z+.18)),Vector((i*.8,w,z-.15))],.2,mat('#eab86a',.6,.1))
ik('turta',-1.0,1.03)(lambda:turtaT('#d8402c',kafes));ik('tart',-1.0,1.03)(lambda:turtaT('#fff0c8',lambda z:([ahuduI((cos(i*1.047)*1.4,sin(i*1.047)*1.4,z-.75),.36) for i in range(6)],ahuduI((0,0,z-.7),.4),[yap(don(.5,z+.6),don(1.0,z+.9),.25,yes(),.08) for _ in range(3)])))
def pogaI(c,s):kure(c,(1.35*s,1.35*s,.95*s),mat('#dd9a42',.4,.13,.8,parla=.6),alt=4);[kure(Vector(c)+Vector((cos(i*2.4)*.2*math.sqrt(i),sin(i*2.4)*.2*math.sqrt(i),.95-.018*i))*s,(.1,.07,.05),mat(['#3a2a20','#fff0c8'][i%2]),alt=1) for i in range(14)]
ik('pogaca',-1.4)(lambda:[pogaI(P(x,y,z),1) for x,y,z in((-1.3,0,.9),(1.3,.1,.9),(0,.2,2.1))])
@ik('pasta',-1.8)
def _():
    tabak(2.8);torna([(2.1,.3),(2.1,1.4)],mat('#f5cf8e',.8,.08,2,kab=.2));torna([(2.12,1.35),(2.18,1.5),(2.18,2.6),(2.0,2.8),(.02,2.82)],mat('#ff9fbe',.4,.03,parla=.4));[kure((cos(i*2*pi/14)*2.1,sin(i*2*pi/14)*2.1,1.45),.27,BE()) for i in range(14)];[cilekI((cos(i*1.257-.8)*1.15,sin(i*1.257-.8)*1.15,3.35),.36,Matrix.Rotation(pi,3,'X') if 0 else None) for i in range(5)]
ik('tereyagi',-1.0)(lambda:(tabak(2.9),kutuP(P(0,0,1.15),(1.7,.95,.85),mat('#ffd95a',.45,.04),.15,.3),kutuP(P(1.35,.85,.55),(.16,.9,.25),mat('#ffe68a',.45),.08,.3)))
ik('kecipeyniri',-1.0)(lambda:(torna([(2.4,0),(2.5,.2),(2.5,1.5),(2.3,1.75),(.02,1.75)],mat('#fbf6ea',.7,.03,2,kab=.15)),serp(16,2.0,1.77,['#6cbb48','#4f9e3a'],.13)))
@ik('dondurma',-3.1,.95)
def _():
    torna([(.05,0),(1.35,3.1),(1.4,3.3)],mat('#dda55c',.7,.1));[boru([Vector((cos(a+s*t*1.6)*t*1.33,sin(a+s*t*1.6)*t*1.33,.05+t*3.05)) for t in[j/8 for j in range(9)]],.06,mat('#a8702f')) for a in[i*pi/4 for i in range(8)] for s in(-1,1)]
    for x,z,k in((-.8,3.9,'#fff0cf'),(.8,3.9,'#ff9fbe'),(0,5.0,'#ff7fa0')):kure(P(x,.1,z),1.12,mat(k,.6,.05,2,kab=.15),alt=4)
    kure(P(0,.1,6.25),.36,PAR('#d6183a'))
def cuval(k,f,bag='#a86c3a'):torna([(1.6,0),(1.9,.4),(1.95,2.2),(1.6,3.1),(1.25,3.5)],mat(k,.9,.07,3,kab=.35));halka((0,0,3.5),1.25,.15,mat(bag));torna([(1.2,3.5),(1.7,4.3),(1.55,4.35),(1.0,3.7)],mat(k,.9,.07,3,kab=.35));f(P(0,1.95,1.75))
def basakN(p):
    for a in(-.35,0,.35):sap(p-Z*.9,p+YAN*a*1.4+Z*.3,.06,mat('#d9a83a'));[kureP(p+YAN*(a*(1.4+j*.3)+s*.11)+Z*(.3+j*.24),(.13,.13,.18),mat('#e5aa2c')) for j in range(4) for s in(-1,1)]
ik('un',-2.05)(lambda:cuval('#eadcc0',basakN));ik('gubre',-2.05)(lambda:cuval('#b98a56',lambda p:(sap(p-Z*.8,p+Z*.3,.1,yes()),[yap(p+Z*.1,p+YAN*s*.95+Z*.7+ON*.1,.32,yes('#6cc04a'),.1) for s in(-1,1)]),TUR))
@ik('seker',-1.5)
def _():m=mat('#f3f6fa',.5,.02,5,kab=.25);[kutu((x-.95,y-.95,z),(x+.95,y+.95,z+1.8),m,.18) for x,y,z in((-1.05,0,0),(1.05,0,0),(0,0,1.85),(0,-2.0,0))]
@ik('kilim',0)
def _():
    m=lambda k:mat(k,.92,.08,3,kab=.25);kutF((0,0,0),(2.6,1.7,.12),m('#c92f40'),.05);kutF(F(0,0,.1),(2.25,1.35,.08),m('#e8505c'),.03);levha([(-1.7,0),(0,1.2),(1.7,0),(0,-1.2)],m('#ffc32e'),.1,.25,.02);levha([(-1.0,0),(0,.7),(1.0,0),(0,-.7)],m(TUR),.15,.32,.02);[levha([(s*2.2,-.6),(s*2.2,.6),(s*1.55,0)],m('#fff4e6'),.1,.24,.02) for s in(-1,1)];[cubuk(F(s*2.6,-1.5+i*.375),F(s*3.0,-1.5+i*.375),.07,m('#fff0d8')) for s in(-1,1) for i in range(9)]
ik('mum',-2.2)(lambda:(torna([(1.35,0),(1.35,3.1),(1.15,3.3),(.02,3.1)],mat('#c3a6ee',.4,.05,parla=.5)),cubuk((0,0,3.1),(0,0,3.6),.07,mat('#333')),torna([(.05,3.4),(.42,3.9),(.3,4.5),(.02,5.2)],mat('#ff9a2e',.5,0,isik=1.0),n=20),torna([(.05,3.5),(.24,3.85),(.02,4.4)],mat('#ffe58a',.5,0,isik=1.2),P(0,.3,0),16),cubuk(P(-.9,1.0,3.1),P(-.95,1.0,2.1),.2,mat('#d3bdf5',.4))))
ik('yem',-1.8)(lambda:(torna([(1.55,0),(1.95,3.0),(2.1,3.1),(2.1,3.4),(1.8,3.4),(1.7,2.8)],mat('#8d9ca3',.35,.04,parla=.7)),torna([(1.75,2.8),(.02,3.0)],mat('#6d4025',.95,.12,3,kab=.6)),etiket(1.85,.8,2.2,lambda p:(kureP(p,(.5,.1,.27),mat(TUR)),kureP(p+YAN*.55,(.2,.1,.27),mat(TUR)))),[boru([don(.9,3.0),don(1.0,3.9),don(1.1,3.7),don(1.3,3.1)],.2,mat('#e8808a',.4,.08)) for _ in range(5)]))
@ik('kahve',-1.4)
def _():tabak(2.7);torna([(.9,.3),(1.35,.7),(1.55,2.4),(1.45,2.5),(1.35,2.1)],BE());torna([(1.4,2.1),(.02,2.2)],mat('#5a3018',.3,.08));halka(P(1.75,0,1.5),.62,.2,BE(),yonM()@Matrix.Rotation(pi/2,3,'X'));kalpM(P(-.1,1.5,1.5),.5,KIR(),.08);duman()
@ik('manti',-1.0)
def _():
    z=tabak(2.9);[torna([(.45,0),(.6,.2),(.45,.5),(.1,.75),(.2,.95)],mat('#f5e2bc',.6,.06),don(1.0*math.sqrt(i/3.2),z+.03*i),16) for i in range(12)];torna([(1.6,z+.55),(1.2,z+.95),(.02,z+1.15)],mat('#fffaf0',.4));boru([P(-1.4,.5,z+.95),P(-.5,1.0,z+1.05),P(.2,.2,z+1.25),P(.8,1.0,z+1.0),P(1.5,.3,z+.9)],.13,KIR('#d8402c'));serp(8,1.1,z+1.15,['#4f9e3a'],.1)
def yigin(k,ust=None):z=tabak(2.8);torna([(1.9,z),(1.85,.7),(1.4,1.6),(.7,2.1),(.02,2.25)],mat(k,.8,.12,4,kab=.8));ust and ust(z)
ik('pilav',-1.2,1.05)(lambda:yigin('#f3c85a',lambda z:[(lambda a,t:kure(Vector((cos(a)*cos(t)*1.85,sin(a)*cos(t)*1.85,.45+sin(t)*1.75)),(.24,.1,.09),mat(random.choice(['#ffe69a','#f7d470','#e3342c','#6cbb48','#fff4d8'])),Euler((0,random.uniform(-.8,.8),a)),2))(random.uniform(0,6.3),random.uniform(0,1.4)) for _ in range(90)]))
ik('kaymak',-1.2,1.05)(lambda:yigin('#fff9ec',lambda z:(torna([(.9,1.95),(.8,2.3),(.02,2.5)],PAR('#ffb31a')),[cubuk((cos(i*1.6)*.75,sin(i*1.6)*.75,2.1),(cos(i*1.6)*1.4,sin(i*1.6)*1.4,1.5),.17,PAR('#ffb31a')) for i in range(4)])))
def dilim(m,ust,x=0,y=0,z=0,s=1.5,h=1.1):kutu((x-s,y-s,z),(x+s,y+s,z+h),m,.12);ust(x,y,z+h)
@ik('cevizlikek',-1.1)
def _():z=tabak(2.9);m=mat('#a8642f',.85,.12,3,kab=.5);kutu((-1.5,-1.5,z),(1.5,1.5,z+1.4),m,.15);kutu((-1.52,-1.52,z+1.2),(1.52,1.52,z+1.55),mat('#7d4520',.6,.1),.12);[(kure((x,y,z+1.65),(.42,.36,.24),mat('#d9a86a',.7,.12,4,kab=.6)),kure((x,y,z+1.72),(.1,.38,.22),mat('#a8703a'))) for x in(-.8,0,.8) for y in(-.8,0,.8) if(x+y)!=.8 or x==0]
ik('yastik',0)(lambda:(levha([(-2.6,-2.0),(0,-1.75),(2.6,-2.0),(2.35,0),(2.6,2.0),(0,1.75),(-2.6,2.0),(-2.35,0)],mat('#bd9af0',.8,.06),-.5,.5,.45),kF(F(0,0,.3),(2.0,1.5,.55),mat('#c9acf5',.8,.05),None,4),[kF(F(a*2.6,b*2.0,.1),(.35,.35,.35),mat('#8a5bd0',.8)) for a in(-1,1) for b in(-1,1)],kalpM(F(0,.05,.9),.75,BE(),.1,K@Matrix.Rotation(-pi/2,3,'X'))))
@ik('yorgan',-1.6)
def _():
    kutuP(P(0,0,.8),(2.6,1.8,.75),BE(),.3);[kutuP(P(x,-1.0,2.0),(1.1,.65,.45),mat('#eef4fa',.8),.35) for x in(-1.25,1.25)];kutuP(P(0,.45,1.15),(2.7,1.5,.85),mat('#e4475c',.85,.06),.35);w=mat('#ffd0d6',.8);[cubuk(P(-2.4+i*.8,1.97,.45),P(-1.6+i*.8,1.97,1.6),.06,w) for i in range(6)];[cubuk(P(-1.6+i*.8,1.97,.45),P(-2.4+i*.8,1.97,1.6),.06,w) for i in range(6)]
@ik('lokum',-1.4)
def _():
    for x,y,z,k in((-1.15,.2,0,'#ff9fbe'),(1.15,.2,0,'#a5dc8a'),(0,.1,1.65,'#ffc95e'),(0,-1.8,0,'#ffc95e')):c=P(x,y,z+.8);kutuP(c,(.85,.85,.8),mat(k,.35,.05,parla=.4),.18,.5);[kure(c+Vector((random.uniform(-.7,.7),random.uniform(-.7,.7),.82)),.08,mat('#fff'),alt=1) for _ in range(10)]
@ik('kunefe',-1.0)
def _():tabak(3.0,'#c8963a');torna([(2.3,.3),(2.4,.6),(2.35,1.2),(2.1,1.35),(.02,1.35)],mat('#e8842a',.6,.14,4,kab=.8));[(lambda a,r:boru([Vector((cos(a)*r,sin(a)*r,1.4)),Vector((cos(a+.3)*r,sin(a+.3)*r,1.5)),Vector((cos(a+.6)*r*.9,sin(a+.6)*r*.9,1.4))],.06,mat(random.choice(['#f5a040','#ffb85a','#c9661a']))))(random.uniform(0,6.3),random.uniform(.4,2.1)) for _ in range(60)];torna([(.75,1.4),(.6,1.75),(.02,1.9)],BE());serp(14,.5,1.92,['#6cbb48','#4f9e3a'],.11)
def baklavaI(k,k2,fis,n=((-1.35,0,0),(1.35,0,0),(0,-1.35,0),(0,1.35,0),(0,0,.95))):
    z=tabak(3.0)
    for x,y,h in n:
        for i in range(4):kutu((x-.72,y-.72,z+h+i*.23),(x+.72,y+.72,z+h+i*.23+.2),mat([k,k2][i%2],.5,.1),.06)
        kure((x,y,z+h+1.0),(.3,.3,.15),mat(fis,.8,.1,4,kab=.5))
ik('baklava',-1.2)(lambda:baklavaI('#e2a040','#b9702a','#6cbb48'))
def bardak(k,f=None,r0=1.15,r1=1.5,h=3.8):torna([(r0,0),(r0+.05,.15),(r1,h*.86)],CAM(k));torna([(r1,h*.84),(r1+.08,h),(r1-.05,h),(r1-.1,h*.84)],mat('#eaf5fa',.08,0,parla=1));halka((0,0,h),r1+.02,.07,mat('#ffffff',.1));kure(P(-.95,1.0,h*.55),(.1,.1,.6),mat('#fff',.2,0,isik=.5),alt=2);f and f(h)
def limonD(c,r=.95,k='#ffd93a'):kF(c,(r,r,.16),mat(k,.4));kF(Vector(c)+F(0,0,.08),(r*.85,r*.85,.12),mat('#fff8d8',.5));[kF(Vector(c)+F(cos(i*pi/3)*r*.45,sin(i*pi/3)*r*.45,.16),(r*.3,r*.2,.07),mat(k,.3),(0,0,i*pi/3)) for i in range(6)]
pipet=lambda k:cubuk(P(.3,0,2.5),P(1.0,-.2,5.3),.13,KIR(k))
ik('uzumsuyu',-2.2)(lambda:bardak('#7a3fb0',lambda h:([kure(P(1.0+x,.5,h+z),.36,PAR('#8f55c4')) for x,z in((-.3,.3),(.3,.35),(0,.8))],pipet('#4f9e3a'))));ik('narsuyu',-2.2)(lambda:bardak('#c81f38',lambda h:(limonD(P(1.2,.7,h+.2),.85,'#d8344a'),)));ik('limonata',-2.2)(lambda:bardak('#ffe070',lambda h:(limonD(P(1.2,.7,h+.2)),pipet('#e4475c'),[yap(P(-.6,.5,h),P(-1.2+i*.5,.6,h+.8),.25,yes(),.08) for i in range(3)])));ik('ahudusuyu',-2.2)(lambda:bardak('#f0568a',lambda h:(ahuduI(P(1.0,.7,h-.3),.33),yap(P(.5,.6,h),P(-.4,.7,h+.7),.28,yes(),.08))));ik('serbet',-2.2)(lambda:bardak('#ffae3a',lambda h:([yap(P(1.0,.5,h-.1),P(1.0+a,.6,h+1.2),.25,mat('#9a5fd6'),.08) for a in(-.5,0,.5)],[kureP(P(random.uniform(-.8,.8),1.42,random.uniform(.6,2.8)),(.05,.05,.25),mat('#d8401f'),0,(0,random.uniform(-1,1),0)) for _ in range(9)])))
def caybardak(k):torna([(2.0,0),(2.1,.2),(1.9,.35),(.02,.3)],BE());halka((0,0,.25),2.0,.12,KIR());torna([(.75,.35),(.95,.7),(.95,1.4),(.72,2.3),(.95,3.5)],CAM(k),n=36);torna([(.95,3.45),(1.05,4.0),(.95,4.0),(.85,3.5)],mat('#eaf5fa',.08,0,parla=1),n=36);kure(P(-.6,.75,1.3),(.09,.09,.4),mat('#fff',.2,0,isik=.6),alt=2);cubuk(P(.8,.9,.4),P(1.9,1.1,.55),.09,mat('#cfd8dc',.2));kutuP(P(-1.4,.8,.55),(.3,.3,.25),mat('#fff'),.06,.4)
ik('demlicay',-2.0)(lambda:caybardak('#b8421c'));ik('kusburnucay',-2.0)(lambda:(caybardak('#e0341f'),kure(P(1.3,1.1,.75),(.35,.3,.35),PAR('#e0341f'))))
ik('zerde',-2.0)(lambda:(torna([(1.2,0),(1.25,.2),(.3,.5),(.28,1.1),(1.1,1.6),(1.95,2.6),(2.05,3.5),(1.9,3.5)],mat('#e3f0f5',.1,.02,parla=1)),torna([(1.95,2.7),(1.98,3.4),(1.7,3.6),(.02,3.65)],PAR('#ffbe2e')),serp(16,1.4,3.68,['#c0152f','#fff4d8','#8a5a34'],.15)))
@ik('enginarz',-1.1)
def _():
    z=tabak(2.9)
    for x,y in((-1.25,.1),(1.2,.4)):torna([(.5,0),(1.15,.5),(1.25,.85),(1.0,.8)],mat('#b9cf8a',.5,.08),P(x,y,z),28);[kure(P(x,y,z+.95)+don(random.uniform(0,.75),random.uniform(0,.25)),.24,PAR(random.choice(['#f5872a','#6cbb48','#8fd35f','#fff0c8']))) for _ in range(16)]
    [yap(P(0,-1.3,z+.1),P(a,-1.9,z+.9),.25,yes(),.08) for a in(-.8,0,.8)]
@ik('simit',0)
def _():
    M=K;m=mat('#c0702a',.6,.12,2,kab=.2);[boru([F(cos(a+q)*(1.8+.28*cos(a*5+q*0+h)),sin(a+q)*(1.8+.28*cos(a*5+h)),.28*sin(a*5+h)) for a in[i*2*pi/40 for i in range(42)]],.5,m) for q,h in((0,0),(0,pi))]
    for i in range(110):a=random.uniform(0,6.3);b=random.uniform(-1.2,1.2);r=1.8+.72*sin(b);kF(F(cos(a)*r,sin(a)*r,.42+.38*cos(b)),(.14,.08,.07),mat(random.choice(['#fff0c8','#f0d490'])),(0,0,random.uniform(0,3)),1)
ik('kuruincir',-1.2)(lambda:(tabak(2.9),[torna([(.5,0),(.95,.25),(.9,.55),(.35,.8),(.15,1.1)],mat('#a87a50',.8,.14,3,kab=.5),P(x,y,z),24) for x,y,z in((-1.3,.2,.3),(1.3,.2,.3),(0,1.1,.3),(0,-.8,.35),(0,.25,1.05))]))
ik('kuruyemis',-1.6,1.05)(lambda:kase('#b87a45','#8a5a34',lambda z:[kure(don(random.uniform(0,1.75),z+random.uniform(0,.5)),(.42,.3,.28),mat(random.choice(['#b8722f','#e8c890','#8fa65a','#a87440','#6b3a28']),.5,.1),Euler((0,random.uniform(-.6,.6),random.uniform(0,3)))) for _ in range(44)]))
ik('helva',-1.0)(lambda:(tabak(2.9),[kutuP(P(x,.1,1.15),(.62,1.1,.85),mat('#ecd3a0',.85,.1,3,kab=.4),.1,.15) for x in(-1.35,0,1.35)],[kure(P(random.uniform(-1.8,1.8),random.uniform(-.8,1.0),2.02),(.2,.17,.12),mat(random.choice(['#8fc95a','#8a5a34'])),alt=2) for _ in range(16)]))
def rulo(c,k):kutuP(c,(1.0,.65,.6),mat(k,.35,.1,2,parla=.5),.2,.3);[kure(Vector(c)+Vector((random.uniform(-.8,.8),random.uniform(-.6,.6),.6)),.12,mat(random.choice(['#fff6e8','#8fc95a'])),alt=1) for _ in range(16)]
ik('cezerye',-1.1)(lambda:(tabak(2.9),[rulo(P(x,y,z),'#c8501c') for x,y,z in((-1.2,.1,.9),(1.2,.3,.9),(0,.1,2.05))]))
@ik('pestil',-1.5)
def _():
    tabak(2.9)
    for x,y,z,k in((-1.0,.2,1.05,'#8a3a1c'),(1.0,.2,1.05,'#a84a20'),(0,.1,2.55,'#9a4220')):
        a=P(x,y-1.3,z);b=P(x,y+1.3,z);silindir(a,b,.88,mat(k,.4,.12,2,parla=.5),.86,.05);boru([b+YAN*cos(t)*(.12+t*.055)+Z*sin(t)*(.12+t*.055)+ON*.04 for t in[i*.4 for i in range(32)]],.05,mat('#e8a060'))
    serp(10,2.2,.62,['#8fc95a'],.12)
ik('incirtatli',-1.3)(lambda:(tabak(2.9),[incirS(P(x,y,.35),.6,'#8a4a5a') for x,y in((-1.2,0),(1.2,.1),(0,.9))],[torna([(.35,2.2),(.4,2.6),(.02,2.9)],BE(),P(x,y,0),18) for x,y in((-1.2,0),(1.2,.1),(0,.9))],serp(16,2.0,.6,['#a86c3a','#6cbb48'],.13)))
# --- menü simgeleri ve eşyalar ---
def madalyon(r,k,k2,f=None):M=K;silindir(F(0,0,-.3),F(0,0,.2),r,mat(k,.28,.04,parla=.8));halka(F(0,0,.2),r*.93,r*.09,mat(k,.25,.03,parla=.9),K,56);silindir(F(0,0,.1),F(0,0,.24),r*.84,mat(k2,.35,.04,parla=.6));f and f()
@ik('para',0)
def _():
    g=mat('#b9770f',.4,.04);madalyon(2.65,'#ffc233','#ffd35a');cubuk(F(-.25,-1.25,.3),F(-.25,1.45,.3),.2,g);cubuk(F(-.95,.35,.3),F(.75,1.05,.3),.15,g);cubuk(F(-.95,-.3,.3),F(.75,.4,.3),.15,g);boru([F(-.25,-1.25,.3),F(.6,-1.25,.3),F(1.15,-.75,.3),F(1.2,-.1,.3)],.2,g);parilti(F(-1.7,1.5,.35),.17)
def yildizF(r,k,ic=.5):p=[(cos(pi/2+i*pi/5)*r*(1 if i%2==0 else ic),sin(pi/2+i*pi/5)*r*(1 if i%2==0 else ic)-.15) for i in range(10)];levha(p,mat(k,.28,.04,parla=.8),-.4,.35,.3);parilti(F(-.55,.55,.4),.15)
ik('xp',0)(lambda:(yildizF(2.95,'#1f8f8d'),levha([(cos(pi/2+i*pi/5)*1.75*(1 if i%2==0 else .5),sin(pi/2+i*pi/5)*1.75*(1 if i%2==0 else .5)-.12) for i in range(10)],mat('#4fc0ba',.3),.2,.5,.12)));ik('yildiz',0)(lambda:yildizF(2.95,'#ffc233'))
ik('su',0)(lambda:(torna([(.05,-2.4)]+[(1.8*cos(t),-.7+1.75*sin(t)) for t in[-1.3+i*.17 for i in range(10)]]+[(1.35,.75),(.7,1.75),(.05,2.8)],mat('#3aa5e0',.1,.05,parla=1),M=K@Matrix.Rotation(-pi/2,3,'X'),n=40),kF(F(-.75,-.7,1.35),(.2,.55,.1),mat('#fff',.2,0,isik=.7),(0,0,.3))))
def dukkanS(x,y,W,H,k,d,kp,yon=1):
    """küçük dükkân: şeritli dalgalı tente, vitrin, yuvarlak tabela"""
    kP(x-W,x+W,y-1,y+1,0,H,mat(d,.6,.04),.12);kP(x-W-.12,x+W+.12,y-1.1,y+1.1,H-.1,H+.22,BE(),.08);kP(x-W+.1,x+W-.1,y-.9,y+.95,H+.15,H+.62,KIR(k),.14);kP(x-W-.05,x+W+.05,y-1.02,y+1.08,0,.3,mat('#b9a58c',.8,.08),.06)
    u=x-yon*W*.5;kP(u-W*.3,u+W*.3,y+.98,y+1.12,.28,1.95,mat(kp,.5),.07);kP(u-W*.19,u+W*.19,y+1.08,y+1.16,1.05,1.75,CAM('#bfe9f5'),.05);u=x+yon*W*.44;kP(u-W*.44,u+W*.44,y+.98,y+1.12,.72,1.95,BE(),.06);kP(u-W*.36,u+W*.36,y+1.06,y+1.16,.84,1.85,mat('#ffe9b0',.25,isik=.35),.04)
    n=5 if W<1.6 else 7;w=(2*W+.5)/n
    for i in range(n):
        q=x-W-.25+(i+.5)*w;v=[P(q+a*w/2,y+.95+b,H-.18-c+(.07 if a==0 else 0)) for b,c in((0,0),(.45,.22),(.95,.62)) for a in(-1,0,1)]+[P(q-w/2*.98,y+1.94,H-.98),P(q,y+1.98,H-1.16),P(q+w/2*.98,y+1.94,H-.98)];me=bpy.data.meshes.new('t');me.from_pydata(v,[],[(j*3+u,j*3+u+1,j*3+u+4,j*3+u+3) for j in range(3) for u in(0,1)]);me.update();[setattr(p,'use_smooth',True) for p in me.polygons];koy(me,Matrix(),KIR(k) if i%2==0 else BE()).modifiers.new('s','SOLIDIFY').thickness=.12
@ik('n_shop',-2.35)
def _():
    dukkanS(0,0,2.3,3.5,'#e4475c','#fff3dc','#14696b');silindir(P(0,1.0,4.6),P(0,1.3,4.6),.92,BE(),None,.05);halka(P(0,1.3,4.6),.9,.13,ALT(),yonM()@Matrix.Rotation(pi/2,3,'X'),40);kP(-.42,.42,1.3,1.45,4.1,4.75,KIR('#1f9a90'),.1);halka(P(0,1.4,4.75),.25,.07,KIR('#14696b'),yonM()@Matrix.Rotation(pi/2,3,'X'),20,0,pi)
    from dukkanlar import bitki
    bitki(-2.45,1.9,.5);[kure(P(.62+i*.44,1.24,1.06),.2,mat(c,.35,parla=.6),alt=2) for i,c in enumerate(('#e4475c','#ffb03a','#5bab4d'))]
@ik('n_barn',-2.2)
def _():
    pr=[(-2.2,0),(2.2,0),(2.2,2.7),(1.45,4.2),(0,5.1),(-1.45,4.2),(-2.2,2.7)];import bmesh
    v=[P(a,y,b) for y in(-1.2,1.0) for a,b in pr];n=7;me=bpy.data.meshes.new('a');me.from_pydata(v,[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]);b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();koy(me,Matrix(),KIR('#d8402f'),.06);w=BE();[cubuk(P(*a[:1],1.1,a[1]),P(*c[:1],1.1,c[1]),.24,w) for a,c in zip(pr[2:],pr[3:])];[cubuk(P(a,1.1,b),P(c,1.1,d),.14,w) for a,b,c,d in((-1.1,.15,1.1,.15),(-1.1,2.4,1.1,2.4),(-1.1,.15,-1.1,2.4),(1.1,.15,1.1,2.4),(-1.1,.15,1.1,2.4),(1.1,.15,-1.1,2.4))];kP(-.5,.5,1.0,1.1,3.0,3.8,mat('#4a2c1a'),.04)
ik('n_cook',-1.7)(lambda:(torna([(1.8,0),(2.1,.3),(2.15,2.1),(2.25,2.25),(2.25,2.45),(2.0,2.45),(1.9,2.0)],KIR('#dc3a50')),torna([(1.95,2.1),(.02,2.25)],mat('#ffb03a',.4,.08)),serp(9,1.5,2.3,['#6cbb48','#f5872a','#e3342c'],.35),[halka(P(s*2.35,0,1.7),.42,.17,mat('#cfd8dc',.3),n=24) for s in(-1,1)],duman()))
@ik('n_ord',0)
def _():
    kutF((0,-.15,0),(2.15,2.7,.2),tahta('#a86c3a'),.25);kutF(F(0,-.35,.2),(1.75,2.2,.08),BE(),.06);kutF(F(0,2.45,.3),(.9,.35,.18),mat('#aeb9be',.3,.03,parla=.8),.12);g=mat('#4f9e3a',.4)
    for y in(.75,-1.05):boru([F(-1.3,y,.36),F(-.95,y-.45,.36),F(-.95,y-.45,.36),F(-.2,y+.55,.36)],.16,g);cubuk(F(.25,y+.2,.32),F(1.25,y+.2,.32),.12,mat('#9fb7b8'));cubuk(F(.25,y-.3,.32),F(1.0,y-.3,.32),.12,mat('#c5d5d6'))
ik('n_set',0)(lambda:(levha([(cos(a)*r,sin(a)*r) for i in range(8) for a,r in((i*pi/4-.24,2.05),(i*pi/4-.17,2.75),(i*pi/4+.17,2.75),(i*pi/4+.24,2.05))],mat('#1f8f8d',.35,.04,parla=.6),-.4,.35,.2),halka(F(0,0,.4),1.35,.22,mat('#4fc0ba',.3),K),silindir(F(0,0,.3),F(0,0,.45),.85,mat('#eef8f8',.5))))
def kutuHed(k='#e4475c',k2='#ffc233'):
    n0=len(S.objects);kP(-1.8,1.8,-1.6,1.6,0,2.7,KIR(k),.12);kP(-2.0,2.0,-1.8,1.8,2.5,3.3,KIR(k),.12);b=mat(k2,.3,.04,parla=.7);kP(-.35,.35,-1.83,1.83,0,3.36,b,.05);kP(-2.03,2.03,-.35,.35,0,3.36,b,.05);[halka(P(q*.75,0,3.85),.62,.2,b,yonM()@Matrix.Rotation(pi/2,3,'X')@Matrix.Rotation(q*.4,3,'Z'),n=24) for q in(-1,1)];kure(P(0,0,3.6),.34,b);kaydir(n0,Matrix.Rotation(-.5,4,'Z'))
ik('hediye',-2.2)(kutuHed);ik('paket',-2.2)(lambda:kutuHed('#1f9a90','#ffd6e0'))
@ik('inci',0)
def _():
    # açık istiridye kabuğu içinde parlak inci
    o=Vector((0,-1.5,0));p=[]
    for i in range(7):
        a=.12+(i+.5)*(pi-.24)/7
        for q in range(-4,5):b=a+q*(pi-.24)/7/9;r=3.55+.38*cos(q/4*pi/2)+(.25 if 1<i<5 else 0)-(.35 if i in(0,6) else 0);p.append((cos(b)*r*.86,-1.5+sin(b)*r))
    levha(p+[(-.9,-1.9),(.9,-1.9)],mat('#ff9db8',.35,.04,parla=.7),-.8,-.35,.14)
    for i in range(7):a=.12+(i+.5)*(pi-.24)/7;u=F(cos(a)*.86,sin(a));kF(F(0,-1.5,-.3)+u*2.1,(.36,1.55,.22),mat('#ffc6d6',.35,.04,parla=.7),(0,0,a-pi/2),3)
    kF(F(0,-1.75,.1),(2.1,.85,.8),mat('#ff86a6',.35,.05,parla=.7));[kF(F((i-2)*.76,-1.78-.05*abs(i-2),.78-.12*abs(i-2)),(.25,.55,.14),mat('#ffc4d4',.4),(0,0,-(i-2)*.22),2) for i in range(5)]
    c=F(0,.05,1.2);kure(c,1.6,mat('#efd6f5',.08,.02,.5,parla=1),alt=4)
    for x,y,a,b in((-.38,.42,.46,.3),(-.62,.06,.13,.13)):n=F(x,y,math.sqrt(1-x*x-y*y));kure(c+n*1.58,(a,b,.07),mat('#ffffff',.1,0,isik=1.3),(n.to_track_quat('Z','Y').to_matrix()@Matrix.Rotation(.7,3,'Z')).to_euler(),3)
ik('kupa',-2.6)(lambda:(torna([(1.2,0),(1.3,.2),(1.2,.7),(.5,.9),(.35,1.7),(.9,2.2),(1.7,3.3),(1.85,4.8),(1.95,5.0),(1.7,5.0),(1.55,3.5)],mat('#ffc233',.18,.04,parla=1)),[halka(P(s*2.05,0,3.8),.75,.18,mat('#ffc233',.2,.03,parla=1),yonM()@Matrix.Rotation(pi/2,3,'X')) for s in(-1,1)],yildizM(P(0,1.75,3.7),.7,BE(),.08),torna([(1.5,-.35),(1.5,.15),(.02,.15)],tahta())))
ik('pusula',0)(lambda:(madalyon(2.7,'#1f8f8d','#fffaf0'),levha([(-.5,0),(0,1.75),(.5,0)],KIR('#d8344a'),.3,.5,.04),levha([(-.5,0),(.5,0),(0,-1.75)],mat('#93a6ad'),.3,.5,.04),kF(F(0,0,.5),(.27,.27,.15),ALT()),[kF(F(cos(i*pi/2)*2.0,sin(i*pi/2)*2.0,.3),(.12,.12,.05),mat('#1f8f8d')) for i in range(4)]))
ik('olta',0)(lambda:(cubuk(F(-2.3,-2.4),F(-1.2,-1.2),.24,tahta(KOYU)),cubuk(F(-1.4,-1.4),F(1.6,2.5),.13,tahta()),silindir(F(-1.0,-1.35,-.2),F(-1.0,-1.35,.5),.5,mat('#cfd8dc',.3,parla=.8)),cubuk(F(1.6,2.5),F(1.75,-.4),.04,mat('#f2f2f2')),kF(F(1.75,-1.0),(.62,.62,.62),BE()),torna([(.64,-.02),(.6,-.3),(.35,-.55),(.02,-.65)],KIR('#d8344a'),F(1.75,-1.0),M=K@Matrix.Rotation(-pi/2,3,'X'))))
@ik('sandik',-1.7)
def _():kP(-2.3,2.3,-1.4,1.4,.1,3.3,mat(KOYU),.05);[kP(-2.4,2.4,1.35,1.55,.1+i*1.1,1.1+i*1.1,tahta('#c68a53','#b87a45'),.07) for i in range(3)];[kP(-2.4,2.4,-1.4+i*.95,-.5+i*.95,3.2,3.4,tahta('#c68a53','#b87a45'),.07) for i in range(3)];[kP(x-.25,x+.25,1.5,1.7,.05,3.4,tahta('#a86c3a'),.06) for x in(-2.15,2.15)];cubuk(P(-1.9,1.62,.4),P(1.9,1.62,3.0),.22,tahta('#a86c3a'))
ik('kar',0)(lambda:[(cubuk(F(0,0),F(cos(a)*2.7,sin(a)*2.7),.2,mat('#7cc8f0',.2,.03,parla=.8)),[cubuk(F(cos(a)*r,sin(a)*r),F(cos(a)*r+cos(a+s*.8)*.8,sin(a)*r+sin(a+s*.8)*.8),.15,mat('#9fd8f7',.2,.03,parla=.8)) for r in(1.0,1.75) for s in(-1,1)]) for a in[pi/2+i*pi/3 for i in range(6)]])
@ik('el',0)
def _():m=mat('#1f8f8d',.35,.04,parla=.6);[levha([tuple((Matrix.Rotation(i*pi/2,2)@Vector(p))) for p in((-.55,2.8),(.55,2.8),(.55,1.75),(1.15,1.75),(0,.55),(-1.15,1.75),(-.55,1.75))],m,-.3,.3,.14) for i in range(4)]
@ik('carsi',-2.3)
def _():
    dukkanS(-1.4,.15,1.3,2.9,'#e4475c','#fff3dc','#7a4a28');dukkanS(1.42,-.1,1.3,3.9,'#1f9a96','#ffdca8','#7a3b2a',-1);kP(.75,2.1,.86,.98,2.95-.2,3.35,mat('#8fd3ea',.15,parla=1),.06)
    kalpM(P(-1.4,1.0,3.9),.5,KIR('#ff8fb0'),.12);yildizM(P(1.42,.7,4.95),.52,ALT(),.12);[cicek(P(x,1.75,.3),.26,c) for x,c in((-2.5,'#ffd24a'),(0,'#ff8fa8'),(2.55,'#fff'))]
@ik('arazi',-1.5)
def _():
    kutu((-2.0,-2.0,-.9),(2.0,2.0,-.1),mat('#7d481f',.95,.12,1.5,kab=.4),.1);kutu((-2.05,-2.05,-.2),(2.05,2.05,.2),mat('#6fae42',.9,.12,1.5,kab=.3),.15)
    for x,y,s in((-.9,.7,1),(.9,.9,1.15),(.5,-.9,.9),(-1.1,-.9,.8)):silindir((x,y,0),(x,y,.8),.16,mat(KOYU));[silindir((x,y,.5+i*.75*s),(x,y,1.75*s+i*.75*s),(.95-i*.22)*s,yes('#3a8f55','#48a565'),.04) for i in range(3)]
    kaydir(0,Matrix.Rotation(pi/4,4,'Z'))
@ik('tarla',-1.0)
def _():
    from tarla import bugday
    kutu((-2.05,-2.05,-.7),(2.05,2.05,-.05),mat('#8a5226',.95,.12,1.5,kab=.4),.1)
    for x in(-1.3,0,1.3):
        for y in(-1.3,0,1.3):n0=len(S.objects);bugday(1);kaydir(n0,Matrix.Translation((x,y,0))@Matrix.Scale(.72,4))
    kaydir(0,Matrix.Rotation(pi/4,4,'Z'))
@ik('sapka',-1.2)
def _():s=mat('#eec46a',.85,.1,3,kab=.4);torna([(2.9,.35),(2.95,.5),(2.2,.55),(1.5,.6),(1.45,1.6),(1.1,2.3),(.5,2.5),(.02,2.5)],s,n=56);torna([(1.55,.6),(1.55,1.15),(1.4,1.2)],KIR('#d8344a'));[halka((0,0,.52),r,.05,mat('#cf9f45')) for r in(1.9,2.3,2.7)]
@ik('mektup',0)
def _():kutF((0,0,0),(2.75,1.9,.16),mat('#ffd0da',.75,.03),.12);levha([(-2.6,1.8),(2.6,1.8),(0,-.35)],mat('#ffe2e9',.75,.02),.12,.28,.08);[cubuk(F(s*2.6,-1.75,.16),F(s*.5,.1,.16),.05,mat('#f0a5b8')) for s in(-1,1)];kalpM(F(0,.15,.45),.85,KIR('#dc3a50'),.18,K@Matrix.Rotation(-pi/2,3,'X'))
@ik('hazine',-1.7,1.25)
def _():
    from susler import hazine;hazine();ZEMIN[0]=0
@ik('kamera',0)
def _():d=mat('#37505a',.45,.05,parla=.5);kutF((0,-.2,0),(2.75,1.7,.6),d,.3);kutF(F(-.1,1.6,0),(1.1,.5,.5),d,.2);kutF(F(0,-.2,.05),(2.78,.85,.6),mat('#4d6a75',.6,.06,2,kab=.2),.1);silindir(F(0,-.25,.5),F(0,-.25,1.1),1.4,mat('#cfd8dc',.25,parla=.8));silindir(F(0,-.25,1.0),F(0,-.25,1.2),1.15,mat('#22333a',.2));kF(F(0,-.25,1.15),(.85,.85,.35),CAM('#3a9fc8'));parilti(F(-.35,.15,1.5),.17);kF(F(2.0,.95,.6),(.27,.27,.12),ALT());kutF(F(-1.9,1.7,0),(.4,.18,.3),KIR(),.08)
@ik('kitap',0)
def _():
    for s in(-1,1):levha([(0,-1.9),(s*2.9,-1.6),(s*2.9,2.0),(0,1.7)],KIR('#d8344a'),-.35,-.1,.08);levha([(0,-1.65),(s*1.3,-1.25),(s*2.65,-1.4),(s*2.65,1.95),(s*1.3,2.1),(0,1.75)],BE(),-.1,.18,.08);[boru([F(s*.5,y,.24),F(s*1.3,y+.25,.24),F(s*2.2,y+.15,.24)],.07,mat('#9fc0c8')) for y in(1.0,.3,-.4)]
@ik('takvim',0)
def _():kutF((0,-.25,0),(2.4,2.3,.25),BE(),.2);kutF(F(0,1.6,.08),(2.42,.65,.26),KIR('#d8344a'),.15);[cubuk(F(x,1.7,.3),F(x,2.75,.3),.2,mat('#7a3a3a')) for x in(-1.3,1.3)];g=mat('#4f9e3a',.4);[(boru([F(-1.5,y,.32),F(-1.15,y-.45,.32),F(-1.15,y-.45,.32),F(-.4,y+.5,.32)],.16,g),cubuk(F(.2,y,.3),F(1.6,y,.3),.13,mat('#b5c5cb'))) for y in(.2,-1.4)]
@ik('sepet',-1.8)
def _():
    m=lambda:mat(random.choice(['#c68a4a','#b87a3a','#d39a5a']),.85,.15,4,kab=.5);[halka((0,0,.25+i*.36),1.7+i*.11,.2,m()) for i in range(6)];silindir((0,0,0),(0,0,.3),1.7,m());boru([P(-2.2,0,2.0),P(-2.0,0,4.0),P(0,0,5.4),P(2.0,0,4.0),P(2.2,0,2.0)],.17,m());[kure(don(random.uniform(0,1.4),2.25+random.uniform(0,.3)),.6,PAR(k)) for k in('#e3342c','#f5872a','#6cbb48','#ffc32e','#e3342c','#8a5bd0','#f5872a','#6cbb48')]
ik('hd_gul',-2.6)(lambda:(gulI(4.0,.85),sap((0,0,0),(0,0,3.4),.14,yes()),yap((0,0,1.5),P(-1.6,.3,2.2),.42,yes(),.1),yap((0,0,1.9),P(1.6,.3,2.6),.42,yes(),.1),[kureP(P(s*.6,.2,1.0),(.6,.2,.35),KIR('#ff8fb0'),0,(0,s*-.4,0)) for s in(-1,1)],kure(P(0,.3,1.0),.24,KIR('#e4607f'))))
@ik('hd_cikolata',-1.0)
def _():
    M=yonM();k=mat('#8f1f33',.5,.05)
    def kl(r,z0,z1,m):
        import bmesh
        n=40;v=[(16*sin(2*pi*i/n)**3/17*r,-(13*cos(2*pi*i/n)-5*cos(4*pi*i/n)-2*cos(6*pi*i/n)-cos(8*pi*i/n)+2)/17*r) for i in range(n)];q=[P(a,b*1.25,z0) for a,b in v]+[P(a,b*1.25,z1) for a,b in v];me=bpy.data.meshes.new('k');me.from_pydata(q,[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]);b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();koy(me,Matrix(),m,.1)
    kl(2.95,0,1.0,KIR('#d8344a'));kl(2.55,.9,1.08,mat('#ffe0e6'))
    for x,y,c in((-1.5,-1.3,'#5a3018'),(0,-.9,'#f3dfc0'),(1.5,-1.3,'#5a3018'),(-1.7,.1,'#8a5030'),(-.6,.4,'#5a3018'),(.6,.4,'#8a5030'),(1.7,.1,'#f3dfc0'),(0,1.7,'#5a3018')):kure(P(x,y,1.3),(.5,.5,.42),mat(c,.3,.06,parla=.6))
def _hd(ad,k):T['ic'+ad]=T['ic'+k]
_hd('hd_kahve','kahve');_hd('hd_kurabiye','kurabiye')
@ik('hd_ayi',-2.4)
def _():
    m=mat('#c08a52',.85,.06,3,kab=.25);a=mat('#e8c99a',.8);kure((0,0,1.4),(1.4,1.25,1.4),m);kureP(P(0,.75,1.4),(.9,.6,1.0),a);[kure(P(s*1.0,.8,.5),(.6,.75,.55),m) for s in(-1,1)];[kure(P(s*1.0,1.4,.6),(.34,.2,.34),a) for s in(-1,1)];[kureP(P(s*1.45,.3,1.9),(.45,.45,.85),m,0,(0,-s*.6,0)) for s in(-1,1)];kure((0,0,3.6),(1.5,1.4,1.35),m,alt=4);[(kure(P(s*1.15,0,4.7),.55,m),kure(P(s*1.15,.35,4.72),.34,a)) for s in(-1,1)];kureP(P(0,1.15,3.3),(.65,.45,.5),a);kure(P(0,1.62,3.5),.2,mat('#2a1a14',.2));[kure(P(s*.55,1.22,3.95),.17,mat('#1d1512',.1)) for s in(-1,1)];[kureP(P(s*.5,1.25,2.45),(.48,.18,.32),KIR('#d8344a')) for s in(-1,1)]
ik('hd_kalp',0)(lambda:(kalpM((0,-.0,0),2.75,mat('#e4405a',.2,.05,parla=.9),.85,K@Matrix.Rotation(-pi/2,3,'X')),kF(F(0,.05,.45),(1.7,1.4,.75),mat('#ee5a72',.2,.03,parla=.9)),parilti(F(-1.3,1.05,1.2),.3)))
# dünyadaki eşyalardan alınan simgeler
from susler import tezgah as _tz,tekne as _tk,carkyuz as _cy
def _al(ad,f,dz,ol):
    def g():n0=len(S.objects);f();ZEMIN[0]=0;kaydir(n0,Matrix.Translation(Z*dz))
    T['ic'+ad]=(g,64,64,32,32,ol,(0,0),0)
_al('tezgah',_tz,-4.6,.48);_al('tekne',_tk,-3.0,.46);_al('cark',_cy,0,.76)
IK=[k[2:] for k in T if k.startswith('ic')]
