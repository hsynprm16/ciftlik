# Çiftlik süsleri, tabelalar, araçlar
from temel import *
from tarla import sap,yap,yes,don,cic
def kP(x0,x1,y0,y1,z0,z1,m,pah=.06):return kutuP(P((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(abs(x1-x0)/2,abs(y1-y0)/2,abs(z1-z0)/2),m,pah)
def tahta(*k):return mat(random.choice(k or('#b87a45','#a86c3a','#c68a53')),.75,.1,1.2,kab=.2)
KOYU='#7a4a28';BE=lambda:mat(BEY,.55,.03);KIR=lambda k='#e4475c':mat(k,.5,.06);ALT=lambda:mat('#ffc233',.28,.04,parla=.8)
def kalpM(c,r,m,kal=.3,M=None,uz=None):
    """karşıdan görünen dolgun kalp"""
    M=M or yonM();v=[];n=40
    for i in range(n):t=2*pi*i/n;v.append((16*sin(t)**3/17,(13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t)+2)/17))
    q=[Vector(c)+M@Vector((a*r,-kal,b*r)) for a,b in v]+[Vector(c)+M@Vector((a*r,kal,b*r)) for a,b in v]
    me=bpy.data.meshes.new('k');me.from_pydata(q,[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]);me.update();import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free()
    for p in me.polygons:p.use_smooth=True
    return koy(me,Matrix(),m,min(.16,kal*.8))
def gulcuk(p,r,k):
    kure(p,(r,r,r*.85),mat(k,.6,.1));
    for a in range(5):kure(Vector(p)+Vector((cos(a*1.257)*r*.55,sin(a*1.257)*r*.55,r*.35)),(r*.5,r*.5,r*.42),mat(k,.6,.14),alt=2)
def bayrak(p,q,C,n,s=.45,sark=.5):
    """iki nokta arasında üçgen flamalar"""
    p,q=Vector(p),Vector(q);f=lambda t:p+(q-p)*t-Z*sin(pi*t)*sark;boru([f(i/8) for i in range(9)],.05,mat('#efe6d4'));u=(q-p).normalized()
    for i in range(n):
        c=f((i+.5)/n);me=bpy.data.meshes.new('f');me.from_pydata([c-u*s,c+u*s,c-Z*s*2],[],[(0,1,2)]);o=koy(me,Matrix(),mat(C[i%len(C)],.7,.04));so=o.modifiers.new('s','SOLIDIFY');so.thickness=.09
def yildizM(c,r,m,kal=.2):
    M=yonM();v=[(cos(pi/2+i*pi/5)*r*(1 if i%2==0 else .5),sin(pi/2+i*pi/5)*r*(1 if i%2==0 else .5)) for i in range(10)];q=[Vector(c)+M@Vector((a,-kal,b)) for a,b in v]+[Vector(c)+M@Vector((a,kal,b)) for a,b in v]
    me=bpy.data.meshes.new('y');me.from_pydata(q,[],[tuple(range(10)),tuple(range(19,9,-1))]+[(i,i+10,(i+1)%10+10,(i+1)%10) for i in range(10)]);me.update();import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();return koy(me,Matrix(),m,.08)
def su(c,r,k='#4bbcd8'):silindir(Vector(c)-Z*.1,Vector(c),r,mat(k,.08,.12,1.5,parla=1))
def sus(ad,kar=0,w=116,h=126):return model('d'+ad,w,h,w//2-2,h-20,kar=kar)
def diger(ad,w,h,ox,oy,ol=1,kar=0):return model(ad,w,h,ox,oy,ol,kar=kar)
@sus('lale')
def lale():
    kure((0,0,.05),(2.3,2.3,.3),mat('#5a9c36',.8,.12));kure((0,0,-.02),(2.5,2.5,.2),mat('#8a5a34',.9))
    for i in range(13):
        a=i*2.4;r=.55*math.sqrt(i);b=Vector((cos(a)*r,sin(a)*r,.2));t=b+Z*random.uniform(1.2,1.7);sap(b,t,.07,yes());k=['#e4475c','#ffc32e','#ff8fb0','#fff'][i%4];kure(t+Z*.25,(.27,.27,.36),mat(k,.5,.1))
        for q in range(5):kure(t+Vector((cos(q*1.257)*.17,sin(q*1.257)*.17,.42)),(.13,.13,.3),mat(k,.5,.12),alt=2)
        for q in range(2):yap(b,b+don(.5,1.0),.13,yes())
@sus('bank',1)
def bank():
    d=mat('#48575e',.4,.05,parla=.6)
    for x in(-2.1,2.1):cubuk(P(x,.8,0),P(x,.7,1.3),.14,d);cubuk(P(x,-.6,0),P(x,-.8,3.1),.14,d);cubuk(P(x,.8,1.25),P(x,-.7,1.25),.12,d);cubuk(P(x,-.7,2.0),P(x,.8,2.0),.11,d)
    for i in range(3):kP(-2.7,2.7,-.55+i*.5,-.12+i*.5,1.3,1.52,tahta('#cf8f50','#c08040'),.07)
    for i in range(2):kP(-2.7,2.7,-.85,-.66,1.95+i*.62,2.45+i*.62,tahta('#cf8f50','#c08040'),.07)
@sus('fener',1)
def fener():
    d=mat('#33505a',.4,.05,parla=.6);torna([(.75,0),(.7,.25),(.35,.45),(.2,.8),(.17,5.0),(.35,5.15),(.35,5.3)],d,n=20);torna([(.42,5.3),(.68,6.7)],mat('#ffe39a',.3,0,isik=1.1),n=6)
    for i in range(6):a=i*pi/3;cubuk(Vector((cos(a)*.44,sin(a)*.44,5.3)),Vector((cos(a)*.72,sin(a)*.72,6.7)),.05,d)
    torna([(1.0,6.7),(.95,6.85),(.3,7.5),(.12,7.65),(.1,7.9)],d,n=6);kure((0,0,8.0),.17,d)
@sus('kardan')
def kardan():
    k=mat('#eaf2fa',.85,.03,2,kab=.15);kure((0,0,1.25),(1.5,1.5,1.3),k,alt=4);kure((0,0,3.2),(1.08,1.08,1.02),k,alt=4);s=mat('#26211f',.5);r=KIR('#d8344a')
    for q in(-1,1):kure(P(q*.36,.95,3.5),.13,s);boru([P(q*1.2,.2,1.7),P(q*1.9,.3,2.3),P(q*2.4,.3,2.6)],.09,mat(KOYU));cubuk(P(q*2.1,.3,2.42),P(q*2.2,.3,2.9),.06,mat(KOYU))
    silindir(P(.05,1.0,3.2),P(.35,1.95,3.1),.16,mat('#f5872a',.5),.02);
    for i in range(6):kure(P(-.42+i*.17,.98-abs(i-2.5)*.02,2.88-.09*(1-abs(i-2.5)/2.5)),.06,s,alt=2)
    for i in(0,1):kure(P(0,1.42-i*.05,1.0+i*.6),.12,s)
    torna([(1.0,2.2),(1.05,2.4),(.92,2.6)],r);kutuP(P(.6,1.1,1.75),(.24,.12,.6),r,.08,0,(0,.25,0));torna([(1.2,4.0),(1.2,4.13)],s);torna([(.78,4.1),(.76,5.1)],s);torna([(.8,4.15),(.8,4.4)],r)
@sus('kalpcali',1)
def kalpcali():
    silindir((0,0,0),(0,0,1.8),.28,mat('#8a5a34',.8,.15,kab=.5));c=Vector((0,0,3.5));kalpM(c-Z*.1,1.75,mat('#3a8434',.7,.1),.45)
    for i in range(230):
        t=random.uniform(0,2*pi);q=math.sqrt(random.random())*1.9;x=16*sin(t)**3/17*q;z=(13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t)+2)/17*q;y=random.uniform(.2,.75)*(1-(q/2.4)**2)+.15;kureP(c+YAN*x+Z*z+ON*y,(.3,.13,.22),yes(),0,(random.uniform(-.7,.7),random.uniform(-3,3),random.uniform(-.7,.7)),2)
    for i in range(11):t=i*2.4;q=.45*math.sqrt(i+.5);gulcuk(c+YAN*cos(t)*q*.95+Z*(sin(t)*q*.8+.3)+ON*.95,.25,random.choice(['#e4475c','#ff8fa8']))
@sus('piknik')
def piknik():
    n=6;g,h=3.1,4.2
    for i in range(n):
        for j in range(n):kutuP(P(-g+(i+.5)*g/3,-h+(j+.5)*h/3,.05),(g/6,h/6,.05),mat('#e4475c' if(i+j)%2 else '#fff7f2',.85,.05),.03)
    c=P(-1.0,-.6,0);torna([(.8,.1),(.95,.9),(1.0,1.0)],mat('#b87a45',.85,.15,4,kab=.6),c,24)
    for z in(.3,.55,.8):halka(c+Z*z,.86+z*.12,.07,mat('#d39a5f'))
    halka(c+Z*1.0,.9,.09,mat(AHS),yonM()@Matrix.Rotation(pi/2,3,'X'),n=20,s=pi);kure(c+P(.2,.1,1.0),(.5,.42,.35),mat('#d98f3f',.6,.1));kure(c+P(-.35,.1,1.05),.3,KIR('#d6183a'))
    torna([(.75,.1),(.95,.2)],BE(),P(1.3,.5,0),28)
    for x,y,k in((1.05,.4,'#e5263f'),(1.55,.3,'#ffc32e'),(1.3,.75,'#7cc353')):kure(P(x,y,.38),.23,mat(k,.4,.08,parla=.6))
    torna([(.25,.1),(.32,.7)],mat('#ffb03a',.15,.05,parla=.9),P(.1,1.3,0),18)
@sus('kuyu',1)
def kuyu():
    R=2.0
    for h in range(3):
        for i in range(14):a=(i+h%2*.5)*2*pi/14;c=Vector((cos(a)*R,sin(a)*R,.32+h*.58));kutu(c-Vector((.3,.42,.28)),c+Vector((.3,.42,.28)),mat(random.choice(['#c9bca6','#b8ab95','#d6cab4']),.85,.12,kab=.35),.12,Euler((0,0,a)))
    su((0,0,1.35),1.75,'#3a9fc0');halka((0,0,1.8),R,.2,mat('#d6cab4',.8,.1))
    for x in(-1.95,1.95):cubuk(P(x,0,.5),P(x,0,4.6),.17,tahta())
    silindir(P(-2.2,0,3.7),P(2.2,0,3.7),.15,mat(KOYU));silindir(P(-.5,0,3.7),P(.5,0,3.7),.3,mat('#e3cda0',.9));cubuk(P(.2,.3,3.6),P(.2,.3,2.6),.04,mat('#e3cda0'));torna([(.3,0),(.38,.6)],tahta(),P(.2,.3,2.0),18)
    for s in(-1,1):
        for i in range(4):
            for j in range(6):kutuP(P(-2.4+j*.96,s*(1.75-i*.52),4.35+i*.42),(.46,.38,.07),mat(random.choice(['#c9482a','#d65a35','#de6c42']),.6,.1),.05,0,(s*.68,0,0))
    silindir(P(-2.95,0,5.85),P(2.95,0,5.85),.17,mat('#c9482a'))
def kemerP(c,w,h,n=30):
    """yerden kalkıp dönen kemerin noktaları"""
    L=[];u=h-w
    for i in range(n+1):
        t=i/n*(2*u+pi*w)
        L.append(Vector(c)+(P(-w,0,t) if t<u else P(w,0,u-(t-u-pi*w)) if t>u+pi*w else P(-cos((t-u)/w)*w,0,u+sin((t-u)/w)*w)))
    return L
@sus('gulkemer')
def gulkemer():
    for y in(-.4,.4):
        L=kemerP(P(0,y,0),2.4,7.0);[cubuk(a,b,.12,BE()) for a,b in zip(L,L[1:])]
    for i in range(0,31,3):p=L[i];cubuk(p,p-ON*.8,.08,BE())
    for i,p in enumerate(kemerP((0,0,0),2.45,7.05,46)):
        for q in range(4):e=p+don(.45,random.uniform(-.3,.3));yap(e,e+don(.42,random.uniform(-.2,.3)),.2,yes(),.07)
        if i%2==0:gulcuk(p+ON*random.uniform(.35,.6)+YAN*random.uniform(-.3,.3)+Z*random.uniform(-.2,.2),random.uniform(.34,.46),random.choice(['#e4475c','#ff8fa8','#d8344a']))
def cesmegil(R,k1,k2):
    t=mat(k1,.7,.08,kab=.15);torna([(R,0),(R+.1,.3),(R-.1,.45),(R-.1,.95),(R+.15,1.05),(R+.15,1.3),(R-.35,1.3),(R-.4,.9)],t);su((0,0,1.08),R-.3);torna([(.75,.9),(.4,1.3),(.35,3.0),(.6,3.3)],mat(k2,.7,.08));torna([(.5,3.2),(1.5,3.7),(1.6,4.0),(1.35,4.0),(1.25,3.85)],t);su((0,0,3.9),1.3)
    torna([(.3,3.8),(.2,4.6),(.32,4.8),(.05,5.0)],mat(k2,.7,.08),n=20);w=mat('#c5eef8',.08,0,parla=1,isik=.12)
    for i in range(8):a=i*pi/4+.2;d=Vector((cos(a),sin(a),0));boru([Z*4.9,d*.6+Z*5.6,d*1.7+Z*5.1,d*(R*.72)+Z*2.6,d*(R*.76)+Z*1.1],.085,w);kure(d*R*.76+Z*1.1,(.3,.3,.08),w,alt=2)
@sus('cesme')
def cesme():cesmegil(3.2,'#cfd9dc','#b9c6cb')
@diger('havuz',160,130,80,94)
def havuz():cesmegil(6.6,'#e0d6c4','#cdbfa8')
@sus('cit',1)
def citsus():
    b=BE()
    for z in(.7,1.6):kP(-2.7,2.7,-.12,.02,z,z+.28,b,.04)
    for i in range(6):x=-2.35+i*.94;kP(x-.3,x+.3,0,.2,0,2.2,b,.07);kutuP(P(x,.1,2.2),(.21,.1,.21),b,.05,0,(0,pi/4,0))
@sus('korkuluk')
def korkuluk():
    s=mat('#e8c65a',.9,.1,3,kab=.4);cubuk((0,0,0),(0,0,4),.16,tahta());g=mat('#c4803c',.85,.12,2,kab=.2);kutuP(P(0,0,3.0),(.85,.45,.85),g,.25);kutuP(P(0,0,3.45),(2.0,.3,.33),g,.18);kutuP(P(0,0,2.05),(.78,.42,.45),mat('#1f9a90',.85,.1,2),.16)
    for x in(-2.0,2.0):
        for i in range(9):cubuk(P(x,0,3.45),P(x*1.28,random.uniform(-.3,.3),3.45+random.uniform(-.4,.4)),.06,s)
    for i in range(10):cubuk(P(random.uniform(-.5,.5),0,1.8),P(random.uniform(-.8,.8),random.uniform(-.2,.4),1.1),.06,s)
    kutuP(P(.4,.48,2.75),(.24,.04,.24),KIR(),.03);kure((0,0,4.7),(.82,.82,.85),mat('#f3dfae',.9,.06,3,kab=.2))
    for q in(-1,1):kure(P(q*.3,.75,4.85),.11,mat('#2a1d18'));kure(P(q*.48,.66,4.55),(.14,.1,.1),mat('#f0a08a'))
    boru([P(-.3,.72,4.45),P(0,.82,4.3),P(.3,.72,4.45)],.05,mat('#a03a2a'));silindir(P(0,.8,4.68),P(0,1.05,4.64),.1,mat('#f5872a'),.02);torna([(1.45,5.15),(1.4,5.28),(.75,5.35),(.62,6.3),(.4,6.45)],mat('#8a5a34',.85,.1,2,kab=.2));halka((0,0,5.5),.76,.13,KIR())
@sus('kusevi',1)
def kusevi():
    cubuk((0,0,0),(0,0,5),.18,tahta());kP(-.9,.9,-.75,.75,4.7,6.3,mat('#49b0cf',.6,.07,kab=.1),.08)
    for s in(-1,1):kutuP(P(s*.68,0,6.75),(.98,1.05,.11),KIR('#d8344a'),.07,0,(0,s*.68,0))
    kutuP(P(0,0,6.35),(.62,.7,.62),mat('#49b0cf',.6,.07),.04,0,(0,pi/4,0));silindir(P(0,.7,5.6),P(0,.8,5.6),.36,mat('#23211f',.9));kP(-1.0,1.0,.6,1.5,4.6,4.76,tahta(),.05)
    c=P(.55,1.15,5.05);kure(c,(.36,.3,.32),ALT());kure(c+P(.15,.1,.35),.24,ALT());silindir(c+P(.32,.2,.33),c+P(.62,.3,.28),.08,mat('#f08a24'),.01);kure(c+P(.24,.3,.42),.05,mat('#222'));kure(c+P(-.4,0,.05),(.25,.1,.1),ALT())
@sus('ruzgar')
def ruzgar():
    cubuk((0,0,0),(0,0,6),.13,BE());c=P(0,.35,6.0);M=yonM()
    for i,k in enumerate(['#e4475c','#ffc32e','#1f9a90','#ff8fb0']):
        a=i*pi/2+.35;R=M@Matrix.Rotation(a,3,'Y')
        for t,w in((.55,.42),(1.0,.62),(1.45,.55),(1.85,.32)):kure(c+R@Vector((t,-.05,.28*sin(t*1.5))),(.42,.1,w*.8),mat(k,.4,.05,parla=.5),R.to_euler())
    kure(c+ON*.15,.24,BE())
@sus('ortanca',1)
def ortanca():
    cali((0,0,.5),(2.1,1.9,1.1),70)
    for x,y,z,k in((-1.3,.7,1.2,'#8b9be8'),(0,1.2,1.0,'#e39be0'),(1.35,.6,1.2,'#9aa6ee'),(-.55,-.2,1.9,'#b58ae0'),(.75,-.3,1.8,'#7f93e6')):
        c=P(x,y,z);kure(c,.55,mat(k,.7))
        for i in range(38):z2=1-(i+.5)/38*1.7;a=i*2.4;q=math.sqrt(max(0,1-z2*z2));kure(c+Vector((cos(a)*q,sin(a)*q,z2))*.62,.15,mat(k,.6,.16,4),alt=1)
@sus('ates')
def ates():
    for i in range(10):a=i*2*pi/10;kure((cos(a)*1.55,sin(a)*1.55,.25),(random.uniform(.35,.5),.38,.35),mat(random.choice(['#9aa3a6','#7f898d','#b1b9bb']),.9,.1,kab=.3),Euler((0,0,a)),2)
    for i in range(5):a=i*1.257;cubuk((cos(a)*1.05,sin(a)*1.05,.2),(-cos(a)*.15,-sin(a)*.15,1.15),.2,mat(KOYU,.9,.15,kab=.5))
    kure((0,0,.1),(1.0,1.0,.15),mat('#ff5a1a',.6,0,isik=1.4))
    for x,y,h,r,k,e in((0,0,3.0,.62,'#f5620f',1.1),(-.45,.2,2.1,.45,'#f5620f',1.1),(.45,.15,2.3,.45,'#f77814',1.1),(0,.5,1.7,.42,'#ffc02a',1.15),(-.15,.65,1.1,.28,'#ffe27a',1.2)):torna([(.05,.2),(r,.55),(r*.9,.9),(r*.45,h*.65),(.02,h)],mat(k,.6,0,isik=e),P(x,y,0),20)
@sus('salincak',1)
def salincak():
    for x in(-2.4,2.4):
        for y in(-1.2,1.2):cubuk(P(x*1.08,y,0),P(x*.92,0,5.6),.2,tahta())
    silindir(P(-2.8,0,5.6),P(2.8,0,5.6),.22,tahta());ip=mat('#efe2c4',.9)
    for x in(-1.15,1.15):cubuk(P(x,0,5.5),P(x,.3,1.7),.06,ip)
    kP(-1.45,1.45,-.1,.75,1.5,1.72,KIR(),.08);[yap(P(-2.6+i*.35,.1,5.7),P(-2.45+i*.35,.5,5.3+random.uniform(-.2,.4)),.2,yes(),.06) for i in range(16)]
    for i in range(8):gulcuk(P(-2.45+i*.7,.28,5.8),.32,['#fff4f2','#ff9fb6'][i%2])
@diger('dkameriye',176,176,76,136,1,1)
def kameriye():
    torna([(4.3,0),(4.35,.35),(4.1,.55),(.02,.55)],mat('#c98f55',.7,.1,.8));halka((0,0,.5),4.2,.14,BE())
    for i in range(6):
        a=-pi/4+(i+.5)*pi/3;c=Vector((cos(a)*3.8,sin(a)*3.8,0));cubuk(c+Z*.5,c+Z*5.6,.2,BE())
        if abs(i-2.5)<2.6 and i not in(0,5):a2=a+pi/3;d=Vector((cos(a2)*3.8,sin(a2)*3.8,0));[cubuk(c+Z*z,d+Z*z,.1,BE()) for z in(1.1,1.9)]
    n=6;L=[(4.9,5.3),(3.4,6.5),(1.7,7.7),(.15,9.0)]
    for i in range(n*4):
        a0,a1=[-pi/4+j*2*pi/24 for j in(i,i+1)];k='#1f9a90' if(i//2)%2 else '#2fb5a8';v=[(cos(a)*r,sin(a)*r,z) for r,z in L for a in(a0,a1)]+[(cos(a)*4.92,sin(a)*4.92,4.85-.25*(i%2==0)) for a in(a0,a1)]
        me=bpy.data.meshes.new('c');me.from_pydata(v,[],[(0,1,3,2),(2,3,5,4),(4,5,7,6),(8,9,1,0)]);me.update();[setattr(p,'use_smooth',True) for p in me.polygons];o=koy(me,Matrix(),mat(k,.55,.07));so=o.modifiers.new('s','SOLIDIFY');so.thickness=.14
    kure((0,0,9.15),.35,ALT())
def camsus(kutular=1):
    silindir((0,0,0),(0,0,2),.42,mat(KOYU,.85,.15,kab=.5))
    for i in range(6):
        z=1.0+i*1.4;r=2.75*(1-i/6.7);silindir((0,0,z),(0,0,z+2.2*(1-i*.05)),r*.82,mat('#2f7d4a'),.05);n=int(15*(1-i/8))+4
        for h in range(3):
            for j in range(n):a=(j+h*.33)*2*pi/n;d=Vector((cos(a),sin(a),0));q=1-h*.3;p=d*r*q+Z*(z+.1+h*.56);e=d*.92-Z*(.62-h*.05);t=.56*(1-i*.09);o=kure(p,1,mat(random.choice(['#3a8f55','#48a565','#2f7d4a']),.6,.12,.6),alt=2);o.matrix_world=Matrix.Translation(p)@e.to_track_quat('X','Z').to_matrix().to_4x4()@Matrix.Diagonal((t*1.15,t*.6,t*.34,1))
        for j in range(max(2,5-i)):a=-pi/4+(j-(max(2,5-i)-1)/2)*.62+(i%2)*.2;kure((cos(a)*r*1.12,sin(a)*r*1.12,z-.1),.3-.015*i,mat(['#e4475c','#ffc32e','#ff8fb0','#49b0cf'][(i+j)%4],.12,.03,parla=1))
        L=[Vector((cos(a)*r*1.0,sin(a)*r*1.0,z+.75-.3*abs(sin(a*2.5)))) for a in[-2.4+j*.16 for j in range(22)]];boru(L,.055,mat('#ffe9a6',.4,0,isik=.7))
    yildizM(P(0,.1,10.0),.95,mat('#ffd24a',.3,0,isik=.45))
    if kutular:
        for x,k,b in((-2.5,'#e4475c','#ffc32e'),(2.5,'#1f9a90','#fff7ea')):kP(x-.75,x+.75,1.0,2.3,0,1.3,KIR(k),.08);kP(x-.16,x+.16,.98,2.34,0,1.34,mat(b,.5),.03);[kureP(P(x+q*.3,1.65,1.55),(.34,.16,.2),mat(b,.5),0,(0,q*-.4,0)) for q in(-1,1)]
@sus('yilagac',0,116,150)
def yilagac():camsus()
@diger('yilbasi',110,160,55,142,1.12)
def yilbasi():camsus()
def yol(tas):
    ZEMIN[0]=0;g,h=2.44,4.88
    if tas:
        kutuP(P(0,0,-.16),(g,h,.1),mat('#8d989c',.9),.05)
        for i in range(4):
            for j in range(4):t=random.uniform(.08,.11);kutuP(P(-g+(i+.5)*g/2,-h+(j+.5)*h/2,t-.18),(g/4-.05,h/4-.09,t),mat(random.choice(['#a3adb1','#929da2','#b2babd']),.85,.1,kab=.25),.09)
    else:
        kutuP(P(0,0,-.12),(g,h,.12),mat('#bf9259',.95,.12,.9,kab=.3),.05)
        for i in range(12):kureP(P(random.uniform(-2,2),random.uniform(-4,4),0),(random.uniform(.15,.35),.2,.05),mat(random.choice(['#a5773f','#d3a970']),.9),alt=2)
model('dtoprakyol',80,70,40,36)(lambda:yol(0));model('dtasyol',80,70,40,36)(lambda:yol(1))
@sus('saksi',1)
def saksi():
    torna([(.95,0),(1.35,1.7),(1.55,1.75),(1.55,2.15),(1.3,2.15),(1.25,1.9)],mat('#c9683f',.75,.1,kab=.15));cali((0,0,2.4),(1.35,1.35,1.0),44)
    for i in range(9):a=i*2.4;r=.42*math.sqrt(i);gulcuk((cos(a)*r,sin(a)*r,3.45-.12*i*.5),.36,['#ff8fa8','#ffd24a','#e4475c'][i%3])
@sus('hamak',0,130,110)
def hamak():
    for x in(-4.2,4.2):cubuk(P(x,0,0),P(x,0,4.6),.24,tahta())
    v=[];n=16;f=[]
    for i in range(n+1):
        t=i/n;x=-3.2+6.4*t;s=sin(pi*t)
        for j in range(7):q=j/6-.5;v.append(P(x,q*2.0*(.45+.55*s),3.3-1.7*s+q*q*2.2*(.4+.6*s)))
    for i in range(n):
        for j in range(6):f.append((i*7+j,i*7+j+1,i*7+j+8,i*7+j+7))
    for a in(0,1):
        me=bpy.data.meshes.new('h');me.from_pydata(v,[],[q for i,q in enumerate(f) if(i//6//2)%2==a]);me.update();[setattr(p,'use_smooth',True) for p in me.polygons];o=koy(me,Matrix(),mat(['#e4475c','#ffb3c0'][a],.85,.06,2,kab=.15));so=o.modifiers.new('s','SOLIDIFY');so.thickness=.1
    for x in(-1,1):[cubuk(P(x*3.2,q,3.35),P(x*4.1,0,4.1),.05,mat('#efe2c4')) for q in(-.45,0,.45)]
    kureP(P(-2.1,0,2.75),(.75,.7,.3),BE(),0,(0,.45,0));[cubuk(P(-2.4+i*.6,1.0-abs(i-4)*.06,2.6-1.0*sin(pi*(i+.8)/9.5)),P(-2.4+i*.6,1.05,2.0-1.0*sin(pi*(i+.8)/9.5)),.05,BE()) for i in range(9)]
@sus('isikkalp')
def isikkalp():
    for x in(-1,1):cubuk(P(x*1.3,0,0),P(x*.2,0,2.4),.17,BE())
    c=P(0,0,4.7);kalpM(c,2.55,mat('#c22f4c',.5,.06),.28);kalpM(c+ON*.18+Z*.05,1.95,mat('#7d1a33',.6),.2)
    for i in range(20):t=2*pi*i/20;kure(c+YAN*(16*sin(t)**3/17*2.45)+Z*((13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t)+2)/17*2.45)+ON*.35,.24,mat('#ffe9a6',.3,0,isik=1.2),alt=2)
@sus('ayicik',1)
def ayicik():
    silindir((0,0,0),(0,0,1),.3,mat('#8a5a34',.8,.15));K=('#4f9e3a','#6cbb48','#3f8a35')
    for c,r,n in(((0,0,2.0),(1.45,1.3,1.35),80),(P(-1.35,.3,2.5),(.6,.6,.7),26),(P(1.35,.3,2.5),(.6,.6,.7),26),(P(-.8,.6,.95),(.6,.6,.5),24),(P(.8,.6,.95),(.6,.6,.5),24),((0,0,4.2),(1.15,1.1,1.05),70),(P(-.9,0,5.1),(.45,.4,.45),18),(P(.9,0,5.1),(.45,.4,.45),18)):cali(c,r,n,K,0)
    for q in(-1,1):kure(P(q*.42,1.2,4.45),.15,mat('#1d1512',.15,0,parla=1));kureP(P(q*.42,1.35,3.15),(.42,.16,.28),KIR('#e23c4c'))
    kureP(P(0,1.2,4.0),(.45,.35,.35),mat('#b9dc8a',.7));kure(P(0,1.55,4.12),.14,mat('#1d1512',.2));kure(P(0,1.42,3.15),.18,KIR('#c22f4c'))
def balyam(c,w,d,h,a=0):
    n0=len(S.objects);s=mat('#e8bd4a',.95,.16,2.4,kab=.8);kP(-w,w,-d,d,0,h*2,s,.16)
    for x in(-w*.45,w*.45):kP(x-.06,x+.06,-d-.03,d+.03,-.02,h*2+.03,mat('#a8742a',.9),.02)
    for i in range(50):x=random.uniform(-w,w);z=random.uniform(.1,h*2);cubuk(P(x,d+.02,z),P(x+random.uniform(-.4,.4),d+.1,z+random.uniform(-.15,.15)),.035,mat(random.choice(['#f6d670','#cf9d34'])))
    kaydir(n0,Matrix.Translation(c)@Matrix.Rotation(a,4,'Z'))
@sus('balya',1)
def balya():balyam(P(-1.35,.3,0),1.25,.95,.75,-.5);balyam(P(1.35,.2,0),1.25,.95,.75,.45);balyam(P(0,0,1.5),1.2,.95,.72,-.1)
def teker(c,r,ic,m='#2f3338',gen=.35):
    """yandan görünen tekerlek"""
    c=Vector(c);silindir(c-ON*gen,c+ON*gen,r,mat(m,.85,.08,2,kab=.2));halka(c+ON*gen*.85,r*.86,r*.16,mat(m,.85),yonM()@Matrix.Rotation(pi/2,3,'X'));silindir(c+ON*gen,c+ON*(gen+.06),r*.55,mat(ic,.4,.05,parla=.6));kure(c+ON*(gen+.08),r*.2,mat('#8a5a34' if ic=='#ffc32e' else '#ffffff',.4))
def ahsapteker(c,r):
    c=Vector(c);M=yonM()@Matrix.Rotation(pi/2,3,'X');halka(c,r,.15,mat(KOYU),M);kure(c+ON*.1,.24,ALT())
    for i in range(4):a=i*pi/4;d=(YAN*cos(a)+Z*sin(a))*r;cubuk(c-d,c+d,.08,mat('#8a5a34'))
@sus('araba',0,126,120)
def araba():
    kP(-3.0,2.4,-1.2,1.2,1.5,1.75,tahta(),.05)
    for y in(-1.2,1.2):[kP(-3.1,2.5,y-.09,y+.09,1.75+i*.5,2.2+i*.5,tahta(),.05) for i in range(2)]
    for x in(-3.05,2.45):kP(x-.09,x+.09,-1.2,1.2,1.75,2.75,tahta(),.05)
    for x in(-1.7,1.3):ahsapteker(P(x,1.55,1.15),1.1)
    cubuk(P(2.4,.6,1.6),P(4.6,.6,.4),.13,mat(KOYU));cubuk(P(2.4,-.6,1.6),P(4.6,-.6,.4),.13,mat(KOYU))
    for i in range(22):kure(P(random.uniform(-2.6,2.0),random.uniform(-.8,.9),2.7+random.uniform(0,.45)),random.uniform(.42,.62),mat(random.choice(['#f5872a','#ffc32e','#7cc353','#e5352f','#ee7c1f']),.4,.1,parla=.5))
@sus('traktor',0,130,130)
def traktor():
    k=KIR('#d8344a');n0=len(S.objects);kP(-.4,3.5,-.85,.85,1.5,3.1,k,.25);kP(-2.6,-.2,-1.0,1.0,1.3,2.6,k,.2);[kP(.6,3.0,.84,.95,1.9+i*.32,2.02+i*.32,mat('#8f1f33'),.02) for i in range(3)]
    for x,y in((-2.4,-.9),(-2.4,.9),(-.3,-.9),(-.3,.9)):cubuk(P(x,y,2.5),P(x,y,5.1),.12,k)
    kP(-2.75,.05,-1.15,1.15,5.05,5.4,k,.15);kP(-2.35,-.35,-.85,.85,2.6,5.0,mat('#a8dcec',.1,.04,parla=1),.05);cubuk(P(2.0,.2,3.0),P(2.0,.2,4.6),.16,mat('#4b5358',.5));kure(P(2.0,.2,4.7),(.26,.26,.12),mat('#4b5358'));silindir(P(3.45,.5,2.7),P(3.62,.5,2.7),.27,mat('#ffe9a6',.2,0,isik=.6));silindir(P(3.45,-.4,2.7),P(3.62,-.4,2.7),.27,mat('#ffe9a6',.2,0,isik=.6))
    for y in(-1.25,1.25):teker(P(-1.7,y,1.5),1.5,'#ffc32e',gen=.42);teker(P(2.5,y,.95),.95,'#ffc32e')
    kaydir(n0,Matrix.Rotation(-.22,4,'Z'))
@sus('balon',0,120,170)
def balon():
    c=Vector((0,0,8.6));R=3.1;K=['#e4475c','#ffc32e','#e4475c','#fff7f2'];n=16
    for i in range(n):
        v=[];f=[];s=16
        for j in range(s+1):
            t=j/s*pi*.94;r=R*sin(t)*(1 if t<pi/2 else 1-.18*((t-pi/2)/(pi/2))**2);z=c.z+R*1.05*cos(t)*(1 if t<pi/2 else 1.25)
            for q in(0,.5,1):a=(i+q)*2*pi/n;e=1.03 if q==.5 else 1;v.append((cos(a)*r*e,sin(a)*r*e,z))
        for j in range(s):f+=[(j*3+q,j*3+q+1,j*3+q+4,j*3+q+3) for q in(0,1)]
        me=bpy.data.meshes.new('b');me.from_pydata(v,[],f);me.update();[setattr(p,'use_smooth',True) for p in me.polygons];koy(me,Matrix(),mat(K[i%4],.5,.05,parla=.4))
    torna([(.62,4.35),(.7,4.65)],mat('#a8324a'),n=24)
    for i in range(4):a=i*pi/2+pi/4;cubuk((cos(a)*.62,sin(a)*.62,4.5),(cos(a)*.85,sin(a)*.85,2.1),.06,mat('#8a5a34'))
    kutu((-.95,-.95,.05),(.95,.95,1.9),mat('#b87a45',.85,.18,4,kab=.7),.16);[kutu((-1.0,-1.0,z),(1.0,1.0,z+.2),mat('#8a5a34',.8),.08) for z in(.7,1.8)]
C6=['#e4475c','#ffc32e','#49b0cf','#6cbb48','#ff8fb0','#8a6cc9','#f5872a']
@sus('h_takiagaci',0,120,140)
def takiagaci():
    L=kemerP((0,0,0),2.75,8.2,36);[cubuk(a,b,.17,BE()) for a,b in zip(L,L[1:])]
    for i,p in enumerate(L):
        if i%2==0:[yap(p,p+don(.6,random.uniform(-.3,.4)),.2,yes(),.07) for _ in range(3)]
        if 9<i<27 or i%4==0:gulcuk(p+ON*.25,random.uniform(.38,.55),random.choice(['#ff8fa8','#fff4f2','#e4475c','#ffc4d0']))
    cubuk(P(0,.1,8.0),P(0,.1,6.4),.05,mat('#fff'));kalpM(P(0,.15,5.6),.95,KIR('#d8344a'),.25)
    for x in(-1,0,1):kure(P(x,1.1,.06),(.35,.22,.06),mat(['#ffb3c0','#fff'][x%2]),alt=2)
@sus('h_flama',0,130,120)
def flama():
    for x in(-4.1,4.1):cubuk(P(x,0,0),P(x,0,7.2),.2,tahta());kure(P(x,0,7.4),.4,ALT())
    bayrak(P(-4.1,.1,7.0),P(4.1,.1,7.0),C6,8,.44,.9);bayrak(P(-4.1,.15,4.9),P(4.1,.15,4.9),C6[3:]+C6[:3],8,.44,.9)
    kP(-1.9,1.9,.3,1.9,0,1.9,tahta(),.08);[kP(-2.0+i*.57,-1.45+i*.57,.2,2.0,1.85,2.3,KIR('#e4475c') if i%2==0 else BE(),.05) for i in range(7)]
    for x,k in((-1.1,'#d98f3f'),(0,'#c9793a'),(1.0,'#ff8fa8')):kure(P(x,1.0,2.65),(.5,.42,.42),mat(k,.6,.1))
@diger('dh_sofra',140,116,68,84)
def sofra():
    torna([(3.0,1.5),(3.2,1.6),(3.2,1.95),(.02,1.95)],tahta('#b87a45'));torna([(2.6,1.95),(2.6,2.02),(.02,2.02)],BE());[kure((cos(i*pi/10)*2.35,sin(i*pi/10)*2.35,2.05),(.14,.14,.05),KIR(),alt=2) for i in range(20)];silindir((0,0,0),(0,0,1.6),1.1,tahta())
    for i in range(5):a=-pi/4+(i-2)*1.25;c=Vector((cos(a)*4.4,sin(a)*4.4,0));torna([(.95,.05),(1.1,.3),(1.05,.6),(.7,.75),(.02,.78)],KIR('#d8344a'),c,28)
    torna([(.55,2.0),(.85,2.4),(.75,2.4)],mat('#1f9a90',.4,.05,parla=.6),n=28);kure((0,0,2.4),(.7,.7,.1),mat('#f0a84a',.4))
    for a,k in((.3,'#6cbb48'),(1.9,'#e5352f'),(3.4,'#d98f3f'),(5.0,'#ffc32e')):c=Vector((cos(a)*1.6,sin(a)*1.6,2.02));torna([(.4,0),(.55,.12),(.02,.1)],BE(),c,24);kure(c+Z*.2,(.33,.33,.2),mat(k,.5,.12))
@sus('h_kup',0,116,140)
def kup():
    torna([(1.1,0),(1.9,1.0),(2.2,2.2),(2.0,3.4),(1.2,4.3),(1.0,4.7),(1.35,5.0),(1.3,5.15),(.95,5.0),(.9,4.6)],mat('#c0683a',.7,.1,kab=.15))
    for z,r in((1.6,2.1),(3.0,2.1)):halka((0,0,z),r,.1,BE())
    for i in range(18):a=i*pi/9;kure((cos(a)*2.2,sin(a)*2.2,2.3),.17,ALT(),alt=2)
    for i in range(11):
        b=don(.3,4.6);t=b*4.2;t.z=random.uniform(6.8,7.8);t.x*=.8;sap(b,t,.07,mat('#d9a83a'));u=(t-b).normalized()
        for j in range(6):[kure(t+u*j*.25+YAN*q*.14,(.16,.14,.22),mat(random.choice(['#f2c040','#ffd65c'])),alt=2) for q in(-1,1)]
    kure(P(-2.4,1.4,.6),.62,mat('#d8241f',.25,.08,parla=.8));sap(P(-2.4,1.4,1.1),P(-2.3,1.4,1.5),.06,mat(KOYU));[kure(P(2.3+cos(i*1.05)*.4,1.4+sin(i*1.05)*.4,.65),(.5,.5,.65),mat('#ee7c1f',.4,.1)) for i in range(6)];sap(P(2.3,1.4,1.2),P(2.4,1.4,1.7),.1,yes())
@sus('h_kitaplik',1,116,130)
def kitaplik():
    kP(-2.4,2.4,-.9,-.7,.2,6.0,mat('#6d4025',.8),.03)
    for x in(-2.4,2.4):kP(x-.2,x+.2,-.9,.9,0,6.2,tahta('#8a5a34'),.06)
    for z in(.2,2.1,4.0,5.9):kP(-2.4,2.4,-.9,.9,z,z+.2,tahta('#9c6a3c'),.05)
    for r in range(3):
        x=-2.1
        while x<(1.2 if r==0 else 1.9):w=random.uniform(.17,.27);h=random.uniform(1.15,1.55);kP(x,x+w*1.7,-.4,.65,.42+r*1.9,.42+r*1.9+h,mat(random.choice(C6+['#fff7ea']),.6,.05),.03);x+=w*1.7+.03
    kure(P(1.65,.3,.85),.4,KIR('#e5352f'))
    for s in(-1,1):kutuP(P(s*1.5,0,7.0),(1.85,1.2,.14),KIR('#d8344a'),.08,0,(0,s*.52,0))
    kutuP(P(0,-.05,6.35),(1.5,.8,.55),tahta('#c68a53'),.05);silindir(P(0,.7,6.75),P(0,.85,6.75),.55,BE());cubuk(P(0,.9,6.75),P(0,.9,7.1),.05,mat('#333'));cubuk(P(0,.9,6.75),P(.25,.9,6.75),.05,mat('#333'))
@sus('h_ucurtma',0,120,150)
def ucurtma():
    cubuk(P(-1.7,0,0),P(-1.7,0,3.6),.2,tahta());kP(-2.6,-.8,.1,1.3,0,1.1,tahta(),.08);[kure(P(-2.2+i*.5,.7,1.25),.32,mat(C6[i])) for i in range(3)]
    c=P(1.6,0,8.4);M=yonM()@Matrix.Rotation(.45,3,'Y');q=[M@Vector(v) for v in((0,0,2.4),(1.6,0,.5),(0,0,-2.6),(-1.6,0,.5),(0,-.3,.5))]
    for i,k in enumerate(['#ffc32e','#6cbb48','#49b0cf','#e4475c']):me=bpy.data.meshes.new('u');me.from_pydata([c+q[4],c+q[i],c+q[(i+1)%4]],[],[(0,1,2)]);o=koy(me,Matrix(),mat(k,.6,.05));so=o.modifiers.new('s','SOLIDIFY');so.thickness=.12
    cubuk(c+q[0],c+q[2],.07,BE());cubuk(c+q[1],c+q[3],.07,BE());L=[c+q[2],P(.2,.2,5.2),P(1.0,.2,4.4),P(-.4,.2,3.9),P(-1.7,0,3.5)];boru(L,.05,BE());[kutuP(L[1+i%3]+P(0,.1,.1*i),(.34,.06,.16),mat(C6[i]),.03,0,(0,.6*(i-1),0)) for i in range(4)]
@sus('h_semaver',0,124,130)
def semaver():
    kP(-2.9,2.9,-1.2,1.2,1.0,1.3,tahta(),.1);[cubuk(P(x,y,0),P(x,y,1),.18,mat(KOYU)) for x in(-2.4,2.4) for y in(-.8,.8)];g=mat('#e2ae3a',.18,.06,parla=1)
    torna([(1.1,1.3),(1.15,1.5),(.7,1.7),(.75,2.0),(1.25,2.7),(1.55,3.9),(1.6,4.7),(1.35,4.9),(1.2,5.0),(.6,5.1),(.6,5.4),(.8,5.5)],g);[halka(P(s*1.65,0,4.0),.5,.12,g,yonM()@Matrix.Rotation(pi/2,3,'X')) for s in(-1,1)];silindir(P(0,1.2,2.7),P(0,2.0,2.7),.16,g);cubuk(P(0,1.7,2.7),P(0,1.7,3.2),.09,mat(KOYU))
    torna([(.6,5.5),(.95,5.9),(.9,6.4),(.5,6.7),(.02,6.75)],BE());halka((0,0,6.1),.94,.07,KIR());kure((0,0,6.9),.18,KIR());cubuk(P(.85,0,6.0),P(1.55,0,6.6),.13,BE())
    for x in(-2.2,2.2):torna([(.5,1.3),(.6,1.4),(.02,1.38)],BE(),P(x,.5,0),20);torna([(.22,1.4),(.18,1.75),(.3,2.2)],mat('#b8351c',.1,.04,parla=1),P(x,.5,0),18)
@sus('h_kalphavuz',0,130,110)
def kalphavuz():
    M=Matrix((YAN,-ON*-1,Z)).transposed()
    def kd(r,z0,z1,m):
        n=44;v=[(16*sin(2*pi*i/n)**3/17*r,-(13*cos(2*pi*i/n)-5*cos(4*pi*i/n)-2*cos(6*pi*i/n)-cos(8*pi*i/n)+2)/17*r) for i in range(n)];q=[P(a,b,z0) for a,b in v]+[P(a,b,z1) for a,b in v];me=bpy.data.meshes.new('k');me.from_pydata(q,[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]);me.update();import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();koy(me,Matrix(),m,.08)
    kd(4.0,0,.8,mat('#cdbfa8',.8,.08,kab=.2));kd(3.4,.5,.86,mat('#4bbcd8',.08,.1,1.5,parla=1));t=[P(16*sin(2*pi*i/26)**3/17*3.75,-(13*cos(2*pi*i/26)-5*cos(4*pi*i/26)-2*cos(6*pi*i/26)-cos(8*pi*i/26)+2)/17*3.75,.85) for i in range(26)]
    [tas(p,(.42,.36,.26),mat(random.choice(['#e0d6c4','#cdbfa8','#bcae96']),.85,.1,kab=.3)) for p in t];[gulcuk(t[i]+Z*.35,.36,['#ff8fa8','#e4475c'][i%2]) for i in(5,8,18,21)]
    boru([P(0,-.3,.8),P(.15,-.3,2.6),P(0,-.3,4.6)],.15,KIR('#e06a80'));kalpM(P(0,-.2,5.5),1.0,mat('#ff8fb0',.35,.05,parla=.6),.3);[kure(P(random.uniform(-2,2),random.uniform(-1,1.4),.9),(.17,.17,.05),ALT(),alt=2) for _ in range(8)]
# --- sabit eşyalar ---
@diger('mposta',90,90,45,76,1,1)
def posta():
    cubuk((0,0,0),(0,0,2.9),.24,tahta());r=KIR('#dc3a50');n0=len(S.objects);kP(-1.7,1.7,-.9,.9,2.8,4.1,r,.08);silindir(P(-1.7,0,4.1),P(1.7,0,4.1),.9,r);silindir(P(1.7,0,4.1),P(1.78,0,4.1),.8,KIR('#b9283e'));kP(1.68,1.78,-.8,.8,2.9,4.1,KIR('#b9283e'),.03);kalpM(P(-.5,.95,3.75),.52,BE(),.08);cubuk(P(.9,1.0,3.6),P(.9,1.0,5.3),.1,ALT());kP(.9,1.7,.93,1.07,4.75,5.4,ALT(),.04);kaydir(n0,Matrix.Rotation(-.3,4,'Z'))
@diger('mpano',90,110,45,96,1,1)
def pano():
    for x in(-2.6,2.6):cubuk(P(x,0,0),P(x,0,6),.26,tahta())
    kP(-3.2,3.2,-.1,.2,2.2,5.8,tahta('#b47a41'),.12);kP(-2.85,2.85,.15,.28,2.5,5.5,mat('#dda262',.85,.1,2),.05)
    for x,k in((-1.8,'#fffaf0'),(0,'#fff0c4'),(1.75,'#fffaf0')):kutuP(P(x,.33,4.1),(.75,.03,1.0),mat(k,.8),.02,0,(0,random.uniform(-.05,.05),0));[kutuP(P(x,.38,4.3-i*.35),(.5,.02,.05),mat('#9fb7b8'),.01) for i in range(3)];kure(P(x,.42,4.95),.17,KIR())
    for s in(-1,1):kutuP(P(s*1.85,.1,6.5),(2.15,.65,.15),mat('#d65a35',.6,.1),.08,0,(0,s*.36,0))
@diger('mtezgah',164,122,68,104,1,1)
def tezgah():
    for x in(-5,5):[cubuk(P(x,y,0),P(x,y,8.8),.24,tahta('#8a5a34')) for y in(-1.4,1.3)]
    kP(-5.3,5.3,-1.3,1.5,0,2.9,tahta('#a86c3a'),.1);[kP(-5.2+i*1.75,-3.55+i*1.75,1.45,1.62,.15,2.8,tahta(),.07) for i in range(6)];kP(-5.6,5.6,-1.5,1.9,2.9,3.25,tahta('#d79a5a'),.12)
    n=10;w=11.8/n
    for i in range(n):
        m=mat('#1f8f8d' if i%2==0 else '#fff8ee',.75,.05,kab=.08);x=-5.9+(i+.5)*w;v=[];L=[(-1.9,9.6),(-.6,9.65),(.9,9.3),(2.1,8.7),(2.6,8.3)]
        for y,z in L:v+=[P(x-w/2,y,z),P(x,y,z+.09),P(x+w/2,y,z)]
        v+=[P(x-w/2*.98,2.66,7.6),P(x,2.72,7.25),P(x+w/2*.98,2.66,7.6)];f=[(j*3+q,j*3+q+1,j*3+q+4,j*3+q+3) for j in range(5) for q in(0,1)];me=bpy.data.meshes.new('t');me.from_pydata(v,[],f);me.update();[setattr(p,'use_smooth',True) for p in me.polygons];o=koy(me,Matrix(),m);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.12
@diger('mcark',100,84,50,70,1,0)
def cark():
    for y in(-.7,.5):[cubuk(P(x,y+.3,.15),P(0,y,5.8),.24,tahta()) for x in(-2.4,2.4)]
    kP(-3.0,3.0,-1.0,1.2,0,.4,tahta(),.12);silindir(P(0,-.9,5.8),P(0,.8,5.8),.3,mat(KOYU))
@diger('mcy',76,76,38,38)
def carkyuz():
    ZEMIN[0]=0;K=Euler((radians(60),0,radians(45))).to_matrix();C=['#8a5bd0','#49b0cf','#d8344a','#ffc32e','#1f8f8d','#ff8fb0','#6cbb48','#f5872a'];t=mat('#8a5a34',.7,.12,kab=.2);halka((0,0,0),3.35,.3,t,K,60)
    for i in range(8):
        v=[K@Vector((0,0,.1))]+[K@Vector((cos((i+j/8)*pi/4)*3.25,sin((i+j/8)*pi/4)*3.25,.1)) for j in range(9)];me=bpy.data.meshes.new('d');me.from_pydata(v,[],[(0,j,j+1) for j in range(1,9)]);koy(me,Matrix(),mat(C[i],.45,.05,parla=.4));a=i*pi/4;cubuk(K@Vector((0,0,.12)),K@Vector((cos(a)*3.2,sin(a)*3.2,.12)),.06,BE());kure(K@Vector((cos(a)*3.35,sin(a)*3.35,.32)),.2,mat('#fff3c4',.3,0,isik=.5))
    n=K@Z;silindir(n*0,n*.4,.75,BE());kure(n*.4,(.45,.45,.45),ALT())
@diger('misk',84,180,42,160)
def iskele():
    ZEMIN[0]=0
    for y in range(0,28,6):[cubuk(P(x,-y-1,-1.6),P(x,-y-1,1.0 if y<20 else 1.9),.32,mat(KOYU,.85,.1)) for x in(-2.6,2.6)]
    for i in range(23):y=-i*1.24;kP(-2.75,2.75,y-1.15,y,.0,.32,tahta('#d39a5f','#c58a4e','#dfa96c'),.09)
    boru([P(-2.6,-25,1.7),P(0,-25,1.0),P(2.6,-25,1.7)],.1,mat('#efe2c4',.9))
@diger('mtek',160,130,76,106)
def tekne():
    ZEMIN[0]=0;n0=len(S.objects);v=[];f=[];n=18;L=[(-.2,.55),(.4,.8),(1.3,.95),(2.3,1.0)]
    for z,g in L:
        for i in range(n+1):
            t=i/n;x=-6+12*t;b=2.4*g*min(1,math.sqrt(max(0,(1-max(0,(t-.45)/.55)**2.2))))*(.86+.14*min(1,t*6));xx=x*(.84+.16*g)+(.5*z/2.3 if t>.8 else 0);v.append(P(xx,b,z+(.5*max(0,t-.6)*2.5)**2*(z>1)));v.append(P(xx,-b,z+(.5*max(0,t-.6)*2.5)**2*(z>1)))
    s=2*(n+1)
    def yuz(j,m):
        me=bpy.data.meshes.new('g');me.from_pydata(v,[],[(j*s+2*i+q,j*s+2*i+2+q,(j+1)*s+2*i+2+q,(j+1)*s+2*i+q) for i in range(n) for q in(0,1)]+[(j*s,j*s+1,(j+1)*s+1,(j+1)*s)]);me.update();[setattr(p,'use_smooth',True) for p in me.polygons];koy(me,Matrix(),m)
    yuz(0,KIR('#b9283e'));yuz(1,KIR('#d8344a'));yuz(2,BE());me=bpy.data.meshes.new('u');me.from_pydata([p-Z*.35 for p in v[3*s:]],[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]);koy(me,Matrix(),tahta('#c98f55'))
    kP(.2,3.4,-1.3,1.3,2.0,5.0,BE(),.12);kP(-.1,3.7,-1.6,1.6,5.0,5.4,mat('#1f8f9f',.5,.05),.12);[kP(x,x+.85,1.28,1.36,3.3,4.3,mat('#8fd3ea',.1,.03,parla=1),.05) for x in(.6,2.1)];kP(3.38,3.46,-.8,.8,3.3,4.3,mat('#8fd3ea',.1,.03,parla=1),.05)
    silindir(P(1.7,-.3,5.4),P(1.7,-.3,7.2),.55,KIR('#d8344a'));silindir(P(1.7,-.3,6.2),P(1.7,-.3,6.7),.58,BE());cubuk(P(-3.6,0,2),P(-3.6,0,7),.13,tahta());me=bpy.data.meshes.new('b');me.from_pydata([P(-3.55,0,6.9),P(-1.6,0,6.2),P(-3.55,0,5.5)],[],[(0,1,2)]);o=koy(me,Matrix(),ALT());o.modifiers.new('s','SOLIDIFY').thickness=.08
    for x,y,z in((-4.6,.4,2),(-2.6,.5,2),(-3.5,.6,3.2)):kP(x-.75,x+.75,y-.65,y+.65,z,z+1.15,tahta(),.07);kP(x-.78,x+.78,y+.62,y+.7,z+.45,z+.68,mat(KOYU),.02)
    halka(P(4.3,1.1,2.4),.45,.14,KIR(),yonM()@Matrix.Rotation(pi/2,3,'X'));kaydir(n0,Matrix.Rotation(-.16,4,'Z'))
@diger('mgol',126,96,51,70,1,1)
def golisk():
    ZEMIN[0]=0
    for x in(-3.2,0,3.0):[cubuk(P(x,y,-1.6),P(x,y,1.0),.26,mat(KOYU)) for y in(-1.4,1.4)]
    for i in range(11):kP(-3.9+i*.72,-3.23+i*.72,-1.6,1.6,.55,.85,tahta('#d39a5f','#c58a4e','#dfa96c'),.07)
    torna([(.55,.85),(.7,2.0),(.6,2.0),(.55,1.7)],mat('#aeb9be',.3,.04,parla=.8),P(-2.3,-.2,0),24);boru([P(2.6,.6,.8),P(3.8,.6,2.8),P(5.4,.6,5.2)],.12,mat('#8a5a34'));cubuk(P(5.4,.6,5.2),P(5.4,.6,1.6),.03,BE());kure(P(5.4,.6,1.4),.24,KIR());kure(P(5.4,.6,1.5),(.22,.22,.18),BE())
@diger('kam',126,86,62,70,1,1)
def kamyon():
    n0=len(S.objects);b=mat('#3b8fb4',.5,.06);k=KIR('#dc3a50');kP(-4.6,4.0,-1.4,1.4,1.0,1.5,mat('#3b444a'),.1);kP(-4.7,1.2,-1.7,1.7,1.4,1.7,b,.06)
    for y in(-1.7,1.6):[kP(-4.7+i*1.18,-3.6+i*1.18,y,y+.12,1.6,3.2,b,.06) for i in range(5)];kP(-4.8,1.2,y-.05,y+.17,3.05,3.3,mat('#2b6f8f'),.05)
    for x in(-4.75,1.1):kP(x,x+.14,-1.7,1.7,1.6,3.2,b,.05)
    for i in range(24):kure(P(random.uniform(-4.1,.6),random.uniform(-1.2,1.2),3.1+random.uniform(0,.5)),random.uniform(.5,.72),mat(random.choice(['#f3a23a','#7cc353','#e5352f','#ffc32e']),.4,.1,parla=.5))
    kP(1.4,3.6,-1.6,1.6,1.3,4.9,k,.35);kP(3.0,4.7,-1.55,1.55,1.3,3.0,k,.3);kP(1.9,3.3,1.55,1.66,3.1,4.4,mat('#a8dcec',.1,.03,parla=1),.05);kP(3.56,3.68,-1.25,1.25,3.15,4.45,mat('#a8dcec',.1,.03,parla=1),.05);[silindir(P(4.65,y,2.2),P(4.78,y,2.2),.3,mat('#ffe9a6',.2,0,isik=.7)) for y in(-1,1)];kP(4.55,4.85,-1.6,1.6,1.1,1.5,mat('#cfd8dc',.3),.08)
    for x in(-3.0,3.1):[teker(P(x,y,1.05),1.05,'#cfd8dc') for y in(-1.5,1.5)]
    kaydir(n0,Matrix.Rotation(-.2,4,'Z'))
@diger('motobus',150,98,75,80,1,1)
def otobus():
    n0=len(S.objects);t=mat('#1f8f8d',.45,.05,parla=.5);kP(-5.8,5.8,-1.7,1.7,1.0,3.6,t,.4);kP(-5.75,5.75,-1.65,1.65,3.0,6.2,BE(),.55);kP(-5.82,5.82,-1.72,1.72,2.9,3.25,ALT(),.1);c=mat('#8fd3ea',.1,.04,parla=1)
    for i in range(5):kP(-5.1+i*1.95,-3.5+i*1.95,1.6,1.7,3.6,5.3,c,.12)
    kP(4.9,5.5,1.6,1.7,3.6,5.3,c,.1);kP(5.7,5.82,-1.3,1.3,3.5,5.4,c,.1);kP(3.9,5.2,1.66,1.78,1.2,3.0,mat('#14696b'),.06);[silindir(P(5.75,y,1.9),P(5.9,y,1.9),.33,mat('#ffe9a6',.2,0,isik=.7)) for y in(-1.1,1.1)];kP(5.6,5.95,-1.7,1.7,.9,1.3,mat('#cfd8dc',.3),.08)
    for x in(-3.4,2.6):[teker(P(x,y,1.05),1.05,'#cfd8dc') for y in(-1.6,1.6)]
    kaydir(n0,Matrix.Rotation(-.18,4,'Z'))
@diger('kovan',64,76,32,64,1,1)
def kovan():
    from koy3 import prizma
    [cubuk(P(x,y,0),P(x,y,1),.2,tahta()) for x in(-1.1,1.1) for y in(-.8,.8)]
    for i in range(3):kP(-1.5+i*.08,1.5-i*.08,-1.2,1.2,.8+i*1.1,1.84+i*1.1,mat(['#ffd25c','#f0b93c'][i%2],.6,.06,kab=.1),.16);kP(-1.56+i*.08,1.56-i*.08,-1.26,1.27,.76+i*1.1,.92+i*1.1,mat('#fff3d2',.6,.03),.05)
    prizma([(-1.5,4.05),(1.5,4.05),(0,5.35)],-1.15,1.18,mat('#ffd25c',.6,.06),.05);silindir(P(0,1.15,4.55),P(0,1.26,4.55),.27,mat('#4a2c1a',.9))
    for s in(-1,1):
        for i in range(3):a,b=i/3,(i+1.18)/3;prizma([(s*(1.95-1.95*a),3.85+1.62*a+.06),(s*(1.95-1.95*b),3.85+1.62*b),(s*(1.95-1.95*b),3.85+1.62*b+.24),(s*(1.95-1.95*a),3.85+1.62*a+.3)],-1.5,1.55,mat(['#e4586a','#d8475a'][i%2],.55,.05),.06)
    cubuk(P(0,-1.45,5.86),P(0,1.5,5.86),.2,mat('#fff3d2',.5));kP(-.95,.95,1.2,1.85,.95,1.1,tahta('#c98a48'),.05);kP(-.55,.55,1.18,1.3,1.12,1.42,mat('#4a2c1a',.9),.1)
    for x,y,z in((-.95,1.45,2.55),(.85,1.45,3.35),(1.75,1.2,2.2),(.15,1.9,1.35)):
        kureP(P(x,y,z),(.27,.2,.2),ALT(),alt=3);[kureP(P(x+q,y+.02,z),(.06,.2,.205),mat('#33241a'),alt=2) for q in(-.06,.1)];[kureP(P(x+q,y-.02,z+.25),(.13,.06,.18),mat('#eef8ff',.2,parla=.8),0,(0,q*2,0),2) for q in(-.1,.12)]
@diger('ag_saman',74,70,37,56,1,1)
def saman():
    b=mat('#e8bd4a',.9,.16,2.4,kab=.7);silindir(P(-.3,-.9,1.4),P(.3,.9,1.4),1.45,b);o=P(.32,.95,1.4);u=(YAN*.95-ON*.3).normalized()
    for r in(1.2,.85,.5,.18):boru([o+u*cos(a)*r+Z*sin(a)*r for a in[i*pi/10 for i in range(22)]],.06,mat('#c9962e',.9))
@diger('ag_tas',74,70,37,56,1,1)
def tasM():[kure(P(x,y,z*.55),(a,b,z),mat(k,.85,.12,1.2,kab=.35),Euler((0,.1,.4)),3) for x,y,a,b,z,k in((0,0,1.25,.95,.95,'#9aa5aa'),(1.05,.5,.6,.5,.45,'#b1bbbf'),(-1.0,.6,.42,.38,.3,'#87939a'))]
def cicekler(v):
    K=[['#ff8fb0','#fff'],['#ffc32e','#fff3c4'],['#b58ae0','#e3c9ff'],['#ff8f6a','#ffd0b8']][v]
    for i in range(8):a=i*2.4+v;r=.62*math.sqrt(i+.3);b=Vector((cos(a)*r,sin(a)*r,0));t=b+Z*random.uniform(.8,1.5);sap(b,t,.055,yes());yap(b+Z*.2,b+don(.4,.6),.11,yes());cic(t,K[i%2],.36)
for _v in range(4):diger('ag_cicek%d'%_v,74,70,37,56)(lambda v=_v:cicekler(v))
@diger('ag_kutuk',74,70,37,56,1,1)
def kutuk():
    silindir((0,0,0),(0,0,1.6),1.15,mat('#8a5a34',.9,.15,kab=.7),1.05);silindir((0,0,1.6),(0,0,1.68),.98,mat('#e0b078',.8,.08));[halka((0,0,1.69),r,.04,mat('#b98550')) for r in(.3,.6,.85)];[cubuk((cos(a)*.9,sin(a)*.9,.3),(cos(a)*1.55,sin(a)*1.55,.05),.22,mat('#8a5a34',.9,.15,kab=.6)) for a in(-2,-.9,.2,1.6)];[kure(P(-.5+i*.4,1.1,.7+i%2*.4),(.3,.2,.1),mat('#6cbb48'),alt=2) for i in range(3)]
@diger('ag_cali',74,70,37,56,1,1)
def caliM():cali(P(-.95,.1,.7),(1.15,1.1,.95),46);cali(P(.95,.2,.65),(1.1,1.05,.9),44);cali(P(0,-.2,1.15),(1.25,1.15,1.15),56)
@diger('ag_ot',74,70,37,56)
def ot():
    for i in range(24):a=i*2.4;d=Vector((cos(a),sin(a),0));r=random.uniform(.5,1.35);h=random.uniform(.9,1.9);yap(d*.15,d*r+Z*h,.13,yes('#76bd52','#93d66c','#64ab46'),.05)
@diger('ag_gunebakan',84,84,42,68)
def gunebakan():
    from tarla import aycicegi
    for x,y,s in((-1.35,.1,.72),(1.3,.2,.75),(0,-.4,.95)):n0=len(S.objects);aycicegi(1);kaydir(n0,Matrix.Translation(P(x,y,0))@Matrix.Scale(s,4))
@diger('ag_mantar',74,70,37,56,1,1)
def mantar():
    for x,y,s in((-.4,0,1),(.85,.5,.62)):
        c=P(x,y,0);torna([(.42*s,0),(.32*s,.6*s),(.36*s,1.1*s)],mat('#f6ead4',.8,.05),c,20);torna([(1.0*s,1.0*s),(1.05*s,1.15*s),(.85*s,1.65*s),(.45*s,1.98*s),(.02,2.05*s)],KIR('#dc3a45'),c,28)
        for i in range(8):a=i*2.4;t=.45+.13*i;kure(c+Vector((cos(a)*sin(t)*.92*s,sin(a)*sin(t)*.92*s,(1.13+cos(t)*.92)*s)),.15*s,mat('#fff8ee'),alt=2)
@diger('fidan',64,66,32,54)
def fidan():
    kure((0,0,-.02),(1.7,1.7,.3),mat('#7a4a28',.95,.12,2,kab=.5));cubuk(P(.55,0,0),P(.55,0,2.6),.1,tahta());sap((0,0,.2),(0,0,2.4),.13,mat('#8a5a34'));cali((0,0,3.0),(.85,.85,.7),30,('#58ab40','#7cc95a','#4a9a38'),0);halka(P(.28,0,1.7),.32,.05,mat('#efe2c4'))
def tabela(c,w,h,k):kutuP(c,(w,.2,h),tahta(k),.16);kutuP(Vector(c)+ON*.12,(w-.25,.14,h-.25),mat('#e0a566',.7,.1,.8,kab=.15),.12)
@diger('mcarsitabela',100,106,50,92,1,1)
def carsitabela():
    cubuk((0,0,0),(0,0,8.2),.28,tahta())
    for z,s,k in((6.9,1,'#1f8f8d'),(4.2,-1,'#c68a53')):
        w=3.3;p=[(-w*s,-1.1),(w*.7*s,-1.1),(w*1.15*s,0),(w*.7*s,1.1),(-w*s,1.1)];q=[P(a,d,z+b) for d in(.1,.55) for a,b in p];me=bpy.data.meshes.new('t');me.from_pydata(q,[],[tuple(range(5)),tuple(range(9,4,-1))]+[(i,i+5,(i+1)%5+5,(i+1)%5) for i in range(5)]);import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();koy(me,Matrix(),mat(k,.6,.08,kab=.15),.1);[kure(P(a*s,.6,z),.13,ALT(),alt=2) for a in(-2.6,2.2)]
@diger('marazi',110,96,55,82,1,1)
def arazi():
    for x in(-3.4,3.4):cubuk(P(x,-.2,0),P(x,-.2,7.0),.28,tahta())
    tabela(P(0,.1,6.0),4.7,2.15,'#b47a41')
@model('arsa',240,150,120,92,ek=(0,27),kar=1)
def arsa():
    yer()
    for x in(-5.2,4.4):cubuk(P(x,1.8,0),P(x,1.8,4.8),.26,tahta())
    tabela(P(-.4,2,3.4),5.9,1.75,'#b47a41')
    for x,y,s in((-5.6,4.2,.9),(5.8,3.5,1.1),(4.4,4.6,.6),(-6.5,-1,.7)):kure(P(x,y,.4*s),(1.0*s,.8*s,.7*s),mat('#9aa5aa',.85,.12,1.2,kab=.35))
@diger('sokak',60,106,24,94,1,1)
def sokak():
    d=mat('#33505a',.4,.05,parla=.6);torna([(.7,0),(.6,.3),(.22,.6),(.17,8.6)],d,n=20);boru([P(0,0,8.4),P(0,0,9.8),P(1.1,0,10.1),P(1.9,0,9.6)],.15,d);torna([(.85,-.05),(.75,.2),(.2,.6)],d,P(1.9,0,9.1),20);torna([(.45,-.75),(.68,-.02)],mat('#ffe39a',.3,0,isik=1.1),P(1.9,0,9.1),20)
@diger('masa',96,110,48,94,1,1)
def masa():
    cubuk((0,0,0),(0,0,8),.15,tahta());torna([(2.0,2.5),(2.05,2.6),(2.0,2.75),(.02,2.75)],BE());[torna([(.6,1.4),(.7,1.55),(.02,1.6)],KIR(),P(x,.2,0),24) for x in(-3.0,3.0)];[cubuk(P(x,.2,0),P(x,.2,1.4),.16,tahta()) for x in(-3.0,3.0)]
    for x in(-.9,.9):torna([(.25,2.75),(.33,3.15),(.28,3.15)],mat('#1f9a90',.3),P(x,.6,0),18)
    n=12
    for i in range(n):
        a0,a1=i*2*pi/n,(i+1)*2*pi/n;v=[(cos(a)*r,sin(a)*r,z) for r,z in((.05,9.2),(1.8,8.6),(3.7,7.3)) for a in(a0,(a0+a1)/2,a1)]+[(cos(a)*3.72,sin(a)*3.72,6.85) for a in(a0,(a0+a1)/2,a1)];me=bpy.data.meshes.new('s');me.from_pydata(v,[],[(j*3+q,j*3+q+1,j*3+q+4,j*3+q+3) for j in range(3) for q in(0,1)]);me.update();[setattr(p,'use_smooth',True) for p in me.polygons];o=koy(me,Matrix(),mat(['#d8344a','#fff8ee'][i%2],.75,.04));o.modifiers.new('s','SOLIDIFY').thickness=.1
    kure((0,0,9.35),.24,ALT())
@diger('mhazine',76,70,38,56)
def hazine():
    n0=len(S.objects);t=tahta('#9c6233');kP(-2.0,2.0,-1.2,1.2,0,1.7,t,.1)
    m=16;v=[P(x,cos(pi*i/m)*1.25,1.8+sin(pi*i/m)*1.15) for x in(-2.05,2.05) for i in range(m+1)];me=bpy.data.meshes.new('k');me.from_pydata(v,[],[tuple(range(m+1)),tuple(range(2*m+1,m,-1)),(0,m,2*m+1,m+1)]+[(i,i+1,i+m+2,i+m+1) for i in range(m)]);me.update();koy(me,Matrix(),tahta('#a86c3a'))
    for x in(-1.45,1.45):kP(x-.17,x+.17,-1.28,1.28,0,1.8,ALT(),.05);boru([P(x,cos(pi*i/12)*1.3,1.8+sin(pi*i/12)*1.2) for i in range(13)],.17,ALT())
    kP(-2.1,2.1,1.15,1.32,1.62,1.9,ALT(),.05);kP(-.42,.42,1.25,1.5,1.2,2.2,ALT(),.1);kure(P(0,1.5,1.75),.14,mat('#5a3a1a'));kaydir(n0,Matrix.Rotation(-.25,4,'Z'))
@diger('mpaket',66,68,33,56)
def paketM():
    n0=len(S.objects);kP(-1.45,1.45,-1.3,1.3,0,2.3,KIR('#e4475c'),.1);kP(-1.6,1.6,-1.45,1.45,2.1,2.75,KIR('#d8344a'),.1);kP(-.28,.28,-1.47,1.47,0,2.8,ALT(),.04);kP(-1.62,1.62,-.28,.28,0,2.8,ALT(),.04);[kureP(P(q*.62,0,3.2),(.68,.25,.4),ALT(),0,(0,-q*.45,0)) for q in(-1,1)];kure(P(0,0,3.0),.28,ALT());kaydir(n0,Matrix.Rotation(-.5,4,'Z'))
@diger('yalak',66,40,33,26,1,1)
def yalak():
    kP(-2.2,2.2,-.75,.75,.15,.35,tahta(),.05);[kP(-2.3,2.3,y-.1,y+.1,.2,1.0,tahta('#b47a41'),.06) for y in(-.75,.75)];[kP(x-.1,x+.1,-.8,.8,0,1.0,tahta(),.06) for x in(-2.2,2.2)];kureP(P(0,0,.75),(2.0,.62,.35),mat('#e8c65a',.95,.15,3,kab=.8))
# --- harita kenarındaki çit parçaları: direk ve bir sonraki direğe uzanan kirişler (46 piksel) ---
def _direk(c=(0,0,0)):c=Vector(c);kutuP(c+Z*1.35,(.36,.3,1.5),tahta('#c08a50','#b57d44'),.12);[cubuk(c+P(q*.45,.35,0),c+P(q*.75,.4,.8),.07,yes()) for q in(-1,.2,1)]
@model('cityat',60,50,8,40,kar=1)
def cityat():[kP(-.2,4.8,-.32,-.12,z-.2,z+.2,tahta('#c4935a','#b8854b'),.07) for z in(1.0,2.1)];_direk()
@model('citdik',34,70,10,38,kar=1)
def citdik():[kP(-.12,.12,-.2,9.4,z-.2,z+.2,tahta('#c4935a','#b8854b'),.07) for z in(1.0,2.1)];_direk()
@diger('mtabela',150,84,64,70,1,1)
def tabelaM():
    for x in(-3.4,3.4):cubuk(P(x,-.2,0),P(x,-.2,5),.28,tahta())
    tabela(P(0,.1,4.75),5.4,1.95,'#b47a41')
