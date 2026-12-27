# Su kuyusu, kova ve üç boy su deposu
from susler import *
def SU(c,r,k):
    KAR[1]=0;su(c,r,k);KAR[1]=1 # suyun üstü kar tutmaz
GRI=['#c9bca6','#b8ab95','#d6cab4']
def tasSira(R,z,n,h=.62,kay=0,g=.42):
    for i in range(n):a=(i+kay)*2*pi/n;c=Vector((cos(a)*R,sin(a)*R,z+h/2));kutu(c-Vector((.32,g,h/2-.02)),c+Vector((.32,g,h/2-.02)),mat(random.choice(GRI),.85,.12,kab=.35),.13,Euler((0,0,a)))
def zeminTas(R,n):
    for i in range(n):a=i*2*pi/n+random.uniform(-.1,.1);q=R+random.uniform(-.12,.2);kure((cos(a)*q,sin(a)*q,.05),(random.uniform(.36,.5),random.uniform(.3,.4),.14),mat(random.choice(GRI),.9,.12,kab=.3),alt=2)
@diger('mkuyu',150,150,75,124,1,1)
def kuyuM():
    zeminTas(3.45,24)
    for h in range(3):tasSira(2.6,.02+h*.64,18,.64,h%2*.5,.44)
    torna([(1.2,1.5),(2.25,1.5)],mat('#3f3a36',.9));SU((0,0,1.55),2.25,'#2f93b8');halka((0,0,2.0),2.6,.26,mat('#e0d5c0',.8,.1))
    for x in(-2.55,2.55):
        cubuk(P(x,0,.4),P(x,0,6.5),.24,tahta());cubuk(P(x,0,5.2),P(x*.62,0,6.45),.13,tahta())
    silindir(P(-2.95,0,5.35),P(3.0,0,5.35),.18,mat(KOYU));silindir(P(-.8,0,5.35),P(.8,0,5.35),.42,mat('#e3cda0',.9,.15,5,kab=.5))
    d=mat('#48575e',.4,.05,parla=.6);cubuk(P(3.0,0,5.35),P(3.0,.75,4.75),.1,d);cubuk(P(3.0,.75,4.75),P(3.5,.75,4.75),.13,tahta())
    for s in(-1,1):
        for i in range(5):
            for j in range(8):kutuP(P(-3.15+j*.9,s*(2.3-i*.54),6.15+i*.44),(.43,.4,.08),mat(random.choice(['#1f8f96','#27a3a6','#1a8288']),.55,.1),.06,0,(s*.68,0,0))
    silindir(P(-3.7,0,8.25),P(3.7,0,8.25),.2,mat('#176d73'))
    for x,y in((-3.4,1.6),(3.2,1.9)):
        for q in range(6):b=P(x+random.uniform(-.3,.3),y+random.uniform(-.2,.2),0);yap(b,b+don(.5,1.1),.13,yes())
        for q in range(3):cicek(P(x+random.uniform(-.4,.4),y+random.uniform(-.2,.3),.85),.22,random.choice(['#ff8fa8','#fff','#ffd24a']))
@diger('mkova',30,40,15,30)
def kovaM():
    ZEMIN[0]=0;torna([(.62,0),(.82,1.25),(.74,1.25),(.7,1.08)],tahta('#b87a45'),n=24);halka(Z*.3,.68,.07,mat('#48575e',.4,parla=.6));halka(Z*1.0,.79,.07,mat('#48575e',.4,parla=.6));su((0,0,1.14),.72,'#5cc9e6');halka(Z*1.2,.78,.06,mat('#48575e',.4),yonM()@Matrix.Rotation(pi/2,3,'X'),n=20,s=pi)
def fici(c,R,h,n,renk,cem):
    """çıtalı yuvarlak depo"""
    c=Vector(c);silindir(c+Z*.02,c+Z*(h-.1),R-.12,mat('#7a4a28',.8))
    for i in range(n):a=i*2*pi/n;q=c+Vector((cos(a)*R,sin(a)*R,h/2));kutu(q-Vector((.14,pi*R/n-.02,h/2)),q+Vector((.14,pi*R/n-.02,h/2)),mat(random.choice(renk),.7,.12,1.2,kab=.2),.07,Euler((0,0,a)))
    for z in cem:halka(c+Z*z,R+.16,.1,mat('#48575e',.4,.05,parla=.6))
def musluk(c):
    a=ALT();silindir(Vector(c)-ON*.3,Vector(c)+ON*.55,.15,a);cubuk(Vector(c)+ON*.5,Vector(c)+ON*.5-Z*.4,.13,a);cubuk(Vector(c)+ON*.25+Z*.1,Vector(c)+ON*.25+Z*.42,.07,a);cubuk(Vector(c)+ON*.25+Z*.42-YAN*.28,Vector(c)+ON*.25+Z*.42+YAN*.28,.08,KIR())
def damla(c,r):
    M=yonM();n=30;v=[]
    for i in range(n):t=2*pi*i/n;v.append((sin(t)*(sin(t/2)**1.4)*r*.95,cos(t)*r))
    q=[Vector(c)+M@Vector((a,d,b)) for d in(-.12,.12) for a,b in v];me=bpy.data.meshes.new('d');me.from_pydata(q,[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]);me.update();import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();koy(me,Matrix(),mat('#3aa5e0',.15,.03,parla=1,isik=.15),.05)
MESE=['#c08a50','#b57d44','#cb9860']
@diger('mdepo0',130,130,65,106,1,1)
def depo0():
    zeminTas(3.1,20);tasSira(2.6,0,18,.55);fici((0,0,.5),2.7,4.0,26,MESE,(.5,2.0,3.5));SU((0,0,4.47),2.5,'#4bbcd8');halka((0,0,4.5),2.7,.2,mat(KOYU,.7));musluk(P(0,2.75,1.35));damla(P(0,3.0,3.1),.75)
@diger('mdepo1',150,170,75,142,1,1)
def depo1():
    zeminTas(3.4,22)
    for a in range(4):
        q=a*pi/2+pi/4;p=Vector((cos(q)*2.5,sin(q)*2.5,0));kutu(p-Vector((.45,.45,0)),p+Vector((.45,.45,.5)),mat(GRI[0],.85,.1,kab=.3),.1);cubuk(p+Z*.4,p*.96+Z*3.0,.27,tahta())
    for a in range(4):
        q=a*pi/2+pi/4;p=Vector((cos(q)*2.5,sin(q)*2.5,0));r=Vector((-p.y,p.x,0));cubuk(p+Z*.7,r+Z*2.7,.11,tahta())
    silindir((0,0,2.85),(0,0,3.2),3.25,tahta('#8a5a34'));fici((0,0,3.2),3.0,4.4,30,MESE,(.5,2.2,3.9));torna([(3.45,7.55),(3.4,7.75),(.3,9.5),(.02,9.6)],mat('#d65a35',.6,.12,2,kab=.3),n=14);kure((0,0,9.7),.26,ALT())
    boru([P(1.0,2.95,3.6),P(1.0,3.5,3.4),P(1.0,3.5,1.5),P(1.0,3.5,.6)],.17,mat('#48575e',.4,parla=.6));musluk(P(-.6,3.0,3.9));damla(P(0,3.3,5.8),.85)
@diger('mdepo2',210,190,80,160,1,1)
def depo2():
    zeminTas(3.9,26)
    for h in range(5):tasSira(3.0-h*.05,h*.66,20,.66,h%2*.5,.46)
    silindir((0,0,0),(0,0,3.3),2.8,mat('#a89b86'));kapi(3.0,.75,2.3,'#1f8f96',z=.05);torna([(3.0,3.2),(3.6,3.45),(3.6,3.75),(3.2,3.85)],mat('#e0d5c0',.75,.08));m=mat('#7fc4d6',.32,.06,parla=.9)
    torna([(3.2,3.8),(3.3,4.0),(3.3,8.3),(3.2,8.45)],m)
    for z in(4.3,6.1,7.9):halka(Z*z,3.33,.12,mat('#fff7ea',.45))
    for i in range(16):
        a=i*2*pi/16
        for z in(4.3,7.9):kure((cos(a)*3.46,sin(a)*3.46,z),.09,mat('#48575e',.4,parla=.6),alt=2)
    torna([(3.75,8.35),(3.7,8.6),(.35,10.5),(.02,10.6)],mat('#d8344a',.55,.1,2,kab=.2),n=16);kure((0,0,10.75),.32,ALT());damla(P(0,3.45,6.1),1.15)
    for i in range(7):cubuk(P(2.35,2.55,3.9+i*.62),P(2.95,2.0,3.9+i*.62),.06,mat('#48575e',.4))
    for x in((2.35,2.55),(2.95,2.0)):cubuk(P(*x,3.8),P(*x,8.4),.08,mat('#48575e',.4))
