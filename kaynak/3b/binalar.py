# Binalar
from temel import *
@model('ev',280,250,150,206,kar=1)
def ev():
    L,W,H,T=13.3,9.6,5.6,10.3;temelTas(L,W);d=mat('#fdeccb',.75,.05,.5,kab=.12)
    cokgen([(0,.7),(W,.7),(W,H),(W/2,T-.35),(0,H)],'x',-L,0,d,.05)
    for x in(-L+.0,-.0):kutu((x-.17,-.1,.7),(x+.17,.17,H),mat('#c98d56',.7,.12),.06)
    kutu((-.17,-.02,.7),(.1,.3,H),mat('#c98d56',.7,.12),.06);kutu((-.17,W-.3,.7),(.1,W+.02,H),mat('#c98d56',.7,.12),.06);kutu((-.17,0,H-.2),(.12,W,H+.12),mat('#c98d56',.7,.12),.06)
    k=(T-H)/(W/2);ey=-.8;ez=H+k*ey+.1
    cokgen([(ey,ez-.05),(W/2,T),(W-ey,ez-.05),(W-ey,ez-.3),(W/2,T-.3),(ey,ez-.3)],'x',-L-.6,.75,mat('#8d4a2c'),.04)
    kiremit(-L-.72,.82,ey-.12,ez-.02,W/2,T,9,15,['#c9482a','#d65a35','#bd3f24','#de6c42']);
    for i in range(16):
        x=-L-.75+i*(L+1.6)/16;silindir((x,W/2,T+.12),(x+(L+1.6)/16+.06,W/2,T+.12),.33,mat(random.choice(['#bd3f24','#c9482a']),.6,.1),.29)
    b=mat(BEY,.5,.04)
    for s in(1,-1):
        p0=Vector((.86,W/2-s*(W/2-ey),ez-.12));p1=Vector((.86,W/2,T-.02));dd=p1-p0;a=math.atan2(dd.z,dd.y);c=(p0+p1)/2;kutu((c.x-.12,c.y-dd.length/2-.05,c.z-.24),(c.x+.12,c.y+dd.length/2+.05,c.z+.24),b,.07,Euler((a,0,0)))
    pencere(-10.8,1.95,1.9,2.1,'y');pencere(-3.0,1.95,1.9,2.1,'y');pencere(W/2,2.0,2.1,1.95,'x')
    kure((.02,W/2,7.3),(.14,.78,.78),mat('#8fd3ea',.12,.05,parla=.9));
    for i in range(20):
        a=i*pi/10;kure((.12,W/2+cos(a)*.85,7.3+sin(a)*.85),.17,b,alt=2)
    # kapı
    x=-6.9;t=mat('#1b8a92',.45,.06);cokgen([(x-.95,.75),(x+.95,.75),(x+.95,3.4),(x+.66,3.95),(x,4.2),(x-.66,3.95),(x-.95,3.4)],'y',-.2,.1,b,.08);cokgen([(x-.75,.78),(x+.75,.78),(x+.75,3.35),(x+.5,3.78),(x,3.95),(x-.5,3.78),(x-.75,3.35)],'y',-.3,.0,t,.05)
    for i in range(3):kutu((x-.68+i*.47,-.38,.9),(x-.27+i*.47,-.2,3.3),mat('#23a0a6',.45,.08),.06)
    kure((x+.5,-.46,2.1),.13,mat('#ffc83d',.25,0,parla=.9));kutu((x-1.25,-1.5,0),(x+1.25,-.1,.42),mat('#cfc3ae',.8,.1,kab=.3),.14);kutu((x-1.5,-2.2,0),(x+1.5,-1.2,.2),mat('#bdb19c',.8,.1,kab=.3),.09)
    # baca
    for i in range(7):
        for q in range(2):
            z=7.2+i*.62;kutu((-9.6+q*.8+(.0 if i%2 else -.0),5.6,z),(-9.6+q*.8+.76,7.0,z+.58),mat(random.choice(['#c9b8a0','#b9a78f','#d8c9b2']),.8,.12,kab=.3),.1)
    kutu((-9.85,5.4,11.5),(-7.75,7.2,11.95),mat('#a5937c',.8,.1),.12)
    for x,y,r in((-13.2,-1.0,.95),(-12.1,-1.3,.7),(-1.1,-1.15,.85),(1.2,1.2,.8),(1.2,8.6,.95)):
        cali((x,y,r*.45),(r,r,r*.85),46)
        for i in range(4):cicek((x+random.uniform(-.5,.5)*r+.1,y-random.uniform(.2,.6)*r,r*random.uniform(.8,1.15)),.17,random.choice(['#fff','#ffd0dc','#ff8fa8']))
    onden(0,'y',(-L/2,W/2,0))
@model('ambar',270,270,125,226,kar=1)
def ambar():
    L,W=10.5,11.0;H=5.0;pr=[(0,H),(1.9,8.9),(W/2,11.5),(W-1.9,8.9),(W,H)];temelTas(L,W,.65);R=['#d8402f','#cf3a2b','#e04a37']
    cokgen([(.15,.6),(W-.15,.6)]+[(y*(1 if y<W/2 else 1)+(.15 if y==0 else -.15 if y==W else 0),z-.2) for y,z in reversed(pr)],'x',-L+.1,-.12,mat('#a52c20'),.02)
    n=14
    for i in range(n):kutu((-L+i*L/n+.02,-.1,.6),(-L+(i+1)*L/n-.02,.2,H+.4),mat(random.choice(R),.7,.1,.8,kab=.2),.07)
    def ust(y):
        for (a,b),(c,d) in zip(pr,pr[1:]):
            if a<=y<=c:return b+(d-b)*(y-a)/(c-a)
    n=15
    for i in range(n):
        y0,y1=i*W/n+.02,(i+1)*W/n-.02;cokgen([(y0,.6),(y1,.6),(y1,ust(y1)-.15),(y0,ust(y0)-.15)],'x',-.2,.1,mat(random.choice(R),.7,.1,.8,kab=.2),.05)
    b=mat(BEY,.5,.04)
    for x in(-L,0):kutu((x-.2,-.2,.55),(x+.2,.12,H),b,.07)
    kutu((-.05,-.2,.55),(.22,.25,H),b,.07);kutu((-.05,W-.25,.55),(.22,W+.1,H),b,.07);kutu((0,0,H-.15),(.24,W,H+.2),b,.07)
    # çatı: dikişli saç
    P=[(-.5,H-.55),(1.55,9.15),(W/2,11.95),(W-1.55,9.15),(W+.5,H-.55)];C=['#5b7383','#667f8f','#526a79']
    for q,((y0,z0),(y1,z1)) in enumerate(zip(P,P[1:])):
        d=Vector((0,y1-y0,z1-z0));a=math.atan2(d.z,d.y);u=d.length;c0=Vector((0,(y0+y1)/2,(z0+z1)/2));m=13;g=(L+1.7)/m
        for i in range(m):
            x=-L-.8+(i+.5)*g;c=c0+Vector((x,0,0));s=(g/2-.01,u/2+.05,.12);kutu(c-Vector(s),c+Vector(s),mat(random.choice(C),.42,.08,.7,parla=.5),.05,Euler((a,0,0)))
            c=c0+Vector((x+g/2,0,0))+Vector((0,-sin(a),cos(a)))*.17;s=(.07,u/2+.05,.1);kutu(c-Vector(s),c+Vector(s),mat('#8ba3b1',.4,.05,parla=.5),.04,Euler((a,0,0)))
        c=c0+Vector((.98,0,-.1));s=(.13,u/2+.12,.26);kutu(c-Vector(s),c+Vector(s),b,.07,Euler((a,0,0)))
    silindir((-L-.85,W/2,11.98),(1.0,W/2,11.98),.3,mat('#8ba3b1',.4,.05,parla=.5))
    # kapı
    kutu((.05,3.0,.55),(.2,8.0,4.75),mat('#8f2318',.7,.08),.04)
    for i in range(8):kutu((.12,3.05+i*.615,.65),(.3,3.05+i*.615+.58,4.65),mat('#b5301f',.7,.1),.05)
    for y in(3.0,5.5,8.0):kutu((.2,y-.17,.5),(.46,y+.17,4.85),b,.06)
    for z in(.65,4.7):kutu((.2,2.9,z-.17),(.46,8.1,z+.17),b,.06)
    for y0 in(3.0,5.5):
        for s in(1,-1):
            a=math.atan2(4.0,2.5)*s;c=Vector((.33,y0+1.25,2.68));u=math.hypot(4.0,2.5)/2-.15;kutu((c.x-.1,c.y-u,c.z-.14),(c.x+.1,c.y+u,c.z+.14),b,.05,Euler((a,0,0)))
    kutu((.0,4.6,6.3),(.12,6.4,8.3),mat('#3a2417',.9),.02)
    for i in range(60):
        a=Vector((random.uniform(.05,.3),random.uniform(4.75,6.25),random.uniform(6.35,7.15)));boru([a,a+Vector((random.uniform(0,.2),random.uniform(-.3,.3),random.uniform(-.25,.2)))]+[a+Vector((.25,random.uniform(-.4,.4),-.3))],.035,mat('#f0c64a',.7,.1))
    for y in(4.6,6.4):kutu((.05,y-.15,6.1),(.32,y+.15,8.5),b,.06)
    for z in(6.25,8.35):kutu((.05,4.45,z-.15),(.32,6.55,z+.15),b,.06)
    pencere(-7.9,2.0,1.7,1.9,'y',kepenk=False,cicekli=False);pencere(-3.0,2.0,1.7,1.9,'y',kepenk=False,cicekli=False)
    # kubbe ve horoz
    x,y=-5.2,W/2;kutu((x-.95,y-.95,11.6),(x+.95,y+.95,13.6),b,.08);kutu((x-.6,y-1.0,12.3),(x+.6,y+1.0,13.3),mat('#a52c20'),.04);kutu((x-1.0,y-.6,12.3),(x+1.0,y+.6,13.3),mat('#a52c20'),.04)
    me=temel('piramit',lambda:bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=1,radius2=0,depth=1))
    for p in me.polygons:p.use_smooth=False
    koy(me,Matrix.Translation((x,y,14.5))@Euler((0,0,pi/4)).to_matrix().to_4x4()@Matrix.Diagonal((1.9,1.9,1.9,1)),mat('#6f8796',.42,.08,parla=.5));silindir((x,y,15.2),(x,y,16.7),.08,mat('#47545c',.4));u=Vector((1,1,0)).normalized();c=Vector((x,y,16.9));g=mat('#ffc233',.3,.04,parla=.8)
    cubuk(c-u*.9-Vector((0,0,.6)),c+u*.9-Vector((0,0,.6)),.07,mat('#47545c',.4));kure(c,(.55,.55,.4),g);kure(c+u*.55+Vector((0,0,.45)),.27,g);
    for i in range(3):kure(c-u*(.55+i*.13)+Vector((0,0,.25+i*.2)),(.26,.26,.3),g)
    kure(c+u*.58+Vector((0,0,.75)),(.14,.14,.16),mat('#e23c33'))
    # saman balyaları
    for p in((-7.6,-1.7,.95),(-5.5,-1.9,.95)):
        silindir((p[0]-.75,p[1],p[2]),(p[0]+.75,p[1],p[2]),.95,mat('#e8bd4a',.9,.16,2.4,kab=.7));o=.78
        for r in(.75,.52,.3):
            L2=[(p[0]+o,p[1]+cos(a)*r,p[2]+sin(a)*r) for a in[i*pi/8 for i in range(18)]];boru(L2,.05,mat('#c9962e',.9))
    for y in(1.0,10.2):
        cali((1.1,y,.4),(.85,.85,.75),44)
        for i in range(4):cicek((1.3+random.uniform(-.3,.4),y+random.uniform(-.5,.5),random.uniform(.8,1.1)),.17,random.choice(['#fff','#ffe07a']))
    onden(0,'x',(-L/2,W/2,0))
@model('firin',240,230,120,172,ek=(0,27),kar=1)
def firin():
    f=Vector((1,-1,0)).normalized();s=Vector((1,1,0)).normalized();O=Vector((0,0,0));z=Vector((0,0,1))
    T=['#d8ccb6','#c7baa3','#b9ac95','#e2d7c3']
    yer()
    silindir((0,0,0),(0,0,1.7),5.75,mat('#a99c87'))
    for h,n in((0,26),(1,26)):
        for i in range(n):
            a=(i+h*.5)*2*pi/n;c=Vector((cos(a)*5.75,sin(a)*5.75,.48+h*.88));kutu(c-Vector((.42,.64,.42)),c+Vector((.42,.64,.42)),mat(random.choice(T),.85,.12,kab=.35),.16,Euler((0,0,a)))
    silindir((0,0,1.6),(0,0,1.95),5.95,mat('#d8ccb6',.85,.1,kab=.3))
    B=['#e08a52','#d67b45','#e99a63','#cc7040'];R=4.75;zb=1.9;kure((0,0,zb),(R-.22,R-.22,(R-.22)*1.12),mat('#a85c36'),alt=4)
    for i in range(11):
        t=(i+.5)*(pi/2)/11.4;r=cos(t)*R;h=sin(t)*R*1.12;n=max(5,round(2*pi*r/1.25))
        for j in range(n):
            a=(j+(i%2)*.5)*2*pi/n;d=Vector((cos(a),sin(a),0));yan=d.dot(s)*r;on=d.dot(f)
            if on>0 and abs(yan)<1.75 and h<2.7+math.sqrt(max(0,1.75**2-yan**2))*.75:continue
            c=d*r+Vector((0,0,zb+h));w=pi*r/n-.05;Rt=Matrix.Rotation(a,3,'Z')@Matrix.Rotation(-t*.96,3,'Y');q=Vector((.3,w,.27));kutu(c-q,c+q,mat(random.choice(B),.75,.12,kab=.3),.12,Rt.to_euler())
    # ağız
    kr=mat('#fbe9cc',.7,.06,kab=.2);on=f*4.45
    for i in range(11):
        a=pi*i/10;c=on+s*cos(a)*1.75+z*(zb+1.6+sin(a)*1.75);M=Matrix((s,-f,z)).transposed()@Matrix.Rotation(-(a-pi/2)*1,3,'Y');q=Vector((.29,.55,.36));kutu(c-q,c+q,kr,.1,M.to_euler())
    M=Matrix((s,-f,z)).transposed()
    for q in(-1,1):
        for i in range(2):
            c=on+s*q*1.75+z*(zb+.38+i*.72);v=Vector((.36,.55,.35));kutu(c-v,c+v,kr,.1,M.to_euler())
    ic=mat('#35170c',1,0);kure(on-f*1.3+z*(zb+1.55),(1.9,1.9,1.9),ic);c=on-f*.8+z*(zb+.75);v=Vector((1.6,.4,.75));kutu(c-v,c+v,ic,.02,M.to_euler())
    for x,h,r,k,e in((-.8,1.5,.5,'#f2600c',1.1),(.75,1.7,.52,'#f2600c',1.1),(0,2.2,.6,'#f56f12',1.1),(-.3,1.0,.38,'#ffc02a',1.1),(.32,.85,.34,'#ffc02a',1.1)):
        c=on+f*(.35 if k=='#ffd23d' else .0)+s*x+z*(zb+.1);silindir(c+z*r*.6,c+z*(h+r),r*.93,mat(k,.6,0,isik=e),.02);kure(c+z*r*.55,r,mat(k,.6,0,isik=e))
    for i in(-1,0,1):cubuk(on+f*.35+s*(i*.8-.5)+z*(zb+.15),on+f*.5+s*(i*.8+.4)+z*(zb+.2),.2,mat('#6d4025',.8))
    # ekmek nişanı
    c=f*3.35+z*(zb+4.35);M2=(f*.72+z*.7).normalized();Rq=M2.to_track_quat('Z','Y').to_euler();kure(c,(1.05,1.05,.25),mat('#fff3dc',.6,.04),Rq);p=c+M2*.25
    for i in range(4):kure(p+s*(-.45+i*.3)-z*.02,(.3,.42,.3),mat('#dc9440',.55,.1),Rq,2)
    # baca
    nb=len(S.objects)
    b=s*3.1-f*2.3
    for i in range(9):
        for q in range(4):
            a=q*pi/2+(i%2)*.0;d=Vector((cos(a),sin(a),0))*.52;c=b+d+z*(4.2+i*.72);v=Vector((.3,.62,.33));kutu(c-v,c+v,mat(random.choice(['#b9553c','#a94a34','#c9664a']),.75,.1,kab=.3),.09,Euler((0,0,a)))
    kutu(b+Vector((-1.15,-1.15,10.6)),b+Vector((1.15,1.15,11.1)),mat('#8a3a2a',.75,.1),.14);onden(nb,'y',b)
    # odunlar ve ekmekler
    for sat,n in((0,4),(1,3),(2,2)):
        for i in range(n):
            c=-s*6.6+f*3.7+s*(i-n/2+.5)*1.02+z*(.52+sat*.88);silindir(c-f*1.1,c+f*.9,.5,mat('#8a5a34',.85,.15,kab=.5));silindir(c+f*.9,c+f*.96,.44,mat('#e3b57c',.8,.08));silindir(c+f*.96,c+f*.99,.2,mat('#c48f55',.8,.08))
    c=s*6.3+f*3.6;kutu(c-Vector((1.5,1.5,-1.15)),c+Vector((1.5,1.5,1.4)),mat('#b77f4a',.7,.12),.09,Euler((0,0,pi/4)))
    for x in(-1.1,1.1):
        for y in(-1.1,1.1):cubuk(c+s*x+f*y+z*.1,c+s*x+f*y+z*1.2,.14,mat('#8a5a34'))
    for x,y in((-.65,.4),(.55,.55),(0,-.55)):
        p=c+s*x+f*y+z*1.75;kure(p,(.72,.55,.42),mat('#d98f3f',.5,.12),Euler((0,0,.8)))
        for q in(-1,0,1):cubuk(p+s*(q*.26-.1)+z*.36-f*.18,p+s*(q*.26+.1)+z*.36+f*.18,.045,mat('#ffe2a8',.7))
def bina(ad,h=230):return model(ad,240,h,120,h-58,ek=(0,27),kar=1)
@model('kumes',130,110,70,84,kar=1)
def kumes():
    L,W,H,T=5.6,5.0,3.0,5.2;d=mat('#f0c878',.75,.08,.8,kab=.12)
    for x,y in((-L+.4,.4),(-.4,.4),(-.4,W-.4),(-L+.4,W-.4)):kutu((x-.22,y-.22,0),(x+.22,y+.22,.9),mat('#8a5a34',.8,.1))
    cokgen([(0,.7),(W,.7),(W,H),(W/2,T-.3),(0,H)],'x',-L,0,d,.05);b=mat(BEY,.5,.04)
    for i in range(7):kutu((-L+i*L/7+.03,-.08,.7),(-L+(i+1)*L/7-.03,.1,H+.1),mat(random.choice(['#f4cf80','#e9bd68']),.75,.08,kab=.15),.05)
    for x in(-L,0):kutu((x-.14,-.16,.65),(x+.14,.12,H),b,.05)
    k=(T-H)/(W/2);ey=-.7;ez=H+k*ey+.1;cokgen([(ey,ez-.05),(W/2,T),(W-ey,ez-.05),(W-ey,ez-.25),(W/2,T-.25),(ey,ez-.25)],'x',-L-.45,.5,mat('#8d4a2c'),.03)
    kiremit(-L-.5,.55,ey-.1,ez-.02,W/2,T,5,8,['#c9482a','#d65a35','#bd3f24','#de6c42']);silindir((-L-.55,W/2,T+.12),(.6,W/2,T+.12),.24,mat('#c9482a',.6,.1))
    for s in(1,-1):
        p0=Vector((.6,W/2-s*(W/2-ey),ez-.1));p1=Vector((.6,W/2,T));dd=p1-p0;c=(p0+p1)/2;kutu((c.x-.09,c.y-dd.length/2,c.z-.17),(c.x+.09,c.y+dd.length/2,c.z+.17),b,.05,Euler((math.atan2(dd.z,dd.y),0,0)))
    cokgen([(W/2-.8,.75),(W/2+.8,.75),(W/2+.8,2.1),(W/2+.4,2.6),(W/2-.4,2.6),(W/2-.8,2.1)],'x',-.1,.12,mat('#4a2c1a',.9),.03)
    c=Vector((1.4,W/2,.42));kutu(c-Vector((1.55,.6,.07)),c+Vector((1.55,.6,.07)),mat('#b87a45',.8,.12),.04,Euler((0,.27,0)))
    for i in range(5):kutu((.2+i*.6,W/2-.6,.83-i*.17),(.32+i*.6,W/2+.6,.93-i*.17),mat('#8a5a34'),.03)
    pencere(-L/2,1.5,1.3,1.0,'y',kepenk=False,cicekli=False)
    onden(0,'x',(-L/2,W/2,0))
@bina('degirmen',250)
def degirmen():
    yer();D=['#f3e6cc','#e8d8ba','#fbf1dc','#dccba9'];zb=0
    for i in range(3):
        n=16
        for j in range(n):
            a=(j+i%2*.5)*2*pi/n;r=3.75-i*.08;c=Vector((cos(a)*r,sin(a)*r,.35+i*.66));kutu(c-Vector((.3,.72,.31)),c+Vector((.3,.72,.31)),mat(random.choice(['#c9bca6','#b8ab95','#d6cab4']),.85,.12,kab=.35),.14,Euler((0,0,a)))
    silindir((0,0,0),(0,0,2),3.6,mat('#b8ab95'))
    torna([(3.6,1.9),(3.45,2.6),(3.1,5),(2.75,8.3),(2.7,8.9)],mat('#efe0c2',.8,.07,.6,kab=.25))
    for z,r in((4.6,3.2),(7.0,2.92)):halka((0,0,z),r,.13,mat('#b98a5a',.7,.08))
    for i in range(26):
        a=random.uniform(-2.4,.8);z=random.uniform(2.6,8);r=3.62-(z-2)*.14;c=Vector((cos(a)*r,sin(a)*r,z));kutu(c-Vector((.12,.42,.2)),c+Vector((.12,.42,.2)),mat(random.choice(D),.8,.1,kab=.2),.08,Euler((0,-.12,a)))
    silindir((0,0,8.8),(0,0,9.3),3.3,mat('#a06a3a',.7,.1),3.2)
    # koni çatı: kiremit sıraları
    for i in range(9):
        z=9.25+i*.52;r=3.35*(1-i/9.6);n=max(5,int(22*(1-i/10)))
        for j in range(n):
            a=(j+i%2*.5)*2*pi/n;c=Vector((cos(a)*r,sin(a)*r,z));w=pi*r/n*.96;kutu(c-Vector((.1,w,.42)),c+Vector((.1,w,.42)),mat(random.choice(['#c9482a','#d65a35','#bd3f24','#de6c42']),.6,.1,kab=.15),.08,Euler((0,-.62,a)))
    silindir((0,0,9.2),(0,0,14),3.1,mat('#a83a22'),.05);kure((0,0,14),.32,mat('#ffc233',.3,.04,parla=.8))
    kapi(3.95,1.0,2.7,'#a8583a','#f6e7c8',z=.35,a=-.55);yuvPen(P(1.45,2.75,5.6),.62,yon=P(.45,1,.1),cerceve='#a06a3a',cam='#8fd3ea',isik=0)
    silindir(P(0,2.2,7.85),P(0,4.1,7.85),.42,mat('#6d4025',.7,.1))
    for x,y,s in((4.9,2.6,1),(6.4,2.2,.95),(5.7,3.6,.9)):
        kureP(P(x,y,.85*s),(1.0*s,.85*s,.95*s),mat('#e2cfa9',.9,.08,kab=.35));kureP(P(x,y,1.75*s),(.42*s,.38*s,.3*s),mat('#d3bd93',.9,.08,kab=.35));halka(P(x,y,1.62*s),.36*s,.07,mat('#a06a3a'))
@model('kanat',110,110,55,55)
def kanat():
    """düz karşıdan görünür: kameraya dönük"""
    ZEMIN[0]=0
    K=Euler((radians(60),0,radians(45))).to_matrix();w=mat('#fbf4e6',.75,.05);t=mat('#7a4a28',.7,.1)
    for q in range(4):
        R=K@Matrix.Rotation(q*pi/2+pi/4,3,'Z');g=lambda x,y,z:R@Vector((x,y,z))
        cubuk(g(0,0,.3),g(0,5.3,.3),.16,t)
        for i in range(7):cubuk(g(-.75,1.5+i*.6,.2),g(1.1,1.5+i*.6,.2),.07,t)
        for x in(-.75,1.1):cubuk(g(x,1.4,.2),g(x,5.2,.2),.09,t)
        for i in range(6):
            for a,b in((-.68,-.1),(.1,1.03)):c=g((a+b)/2,1.8+i*.6,.12);h=Vector(((b-a)/2,.25,.05));kutu(c-h,c+h,w,.03,R.to_euler())
    n=K@Vector((0,0,1));silindir(n*-.1,n*.75,.62,mat('#8a5a34',.6,.1));kure(n*.75,(.4,.4,.4),mat('#ffc233',.3,.04,parla=.8))
def ahir(L,W,H,pr,duvar,cati,dikis,b):
    """tahta duvarlı, saç çatılı yapı; ön köşesi (0,0)"""
    kutu((-L-.02,.02,0),(.02,W-.02,.6),mat('#a89b86'),.05)
    n=round(L/.75)
    for i in range(n):kutu((-L+i*L/n+.02,-.1,.6),(-L+(i+1)*L/n-.02,.2,H+.3),mat(random.choice(duvar),.7,.05,.8,kab=.15),.07)
    def ust(y):
        for(a,q),(c,d) in zip(pr,pr[1:]):
            if a<=y<=c:return q+(d-q)*(y-a)/(c-a)
    cokgen([(.15,.6),(W-.15,.6)]+[(min(max(y,.15),W-.15),z-.2) for y,z in reversed(pr)],'x',-L+.1,-.12,mat(duvar[0]),.02);n=round(W/.75)
    for i in range(n):y0,y1=i*W/n+.02,(i+1)*W/n-.02;cokgen([(y0,.6),(y1,.6),(y1,ust(y1)-.12),(y0,ust(y0)-.12)],'x',-.2,.1,mat(random.choice(duvar),.7,.05,.8,kab=.15),.05)
    for x in(-L,0):kutu((x-.18,-.18,.55),(x+.18,.12,H),b,.06)
    kutu((-.05,W-.22,.55),(.2,W+.1,H),b,.06)
    Q=[(-.5,H-.45)]+[(y,z+.28) for y,z in pr[1:-1]]+[(W+.5,H-.45)]
    for(y0,z0),(y1,z1) in zip(Q,Q[1:]):
        d=Vector((0,y1-y0,z1-z0));a=math.atan2(d.z,d.y);u=d.length;c0=Vector((0,(y0+y1)/2,(z0+z1)/2));m=round((L+1.4)/.85);g=(L+1.4)/m
        for i in range(m):
            c=c0+Vector((-L-.7+(i+.5)*g,0,0));s=Vector((g/2-.01,u/2+.05,.11));kutu(c-s,c+s,mat(random.choice(cati),.42,.07,.7,parla=.5),.05,Euler((a,0,0)))
            c+=Vector((g/2,-sin(a)*.15,cos(a)*.15));s=Vector((.06,u/2+.05,.09));kutu(c-s,c+s,mat(dikis,.4,.05,parla=.5),.04,Euler((a,0,0)))
        c=c0+Vector((.8,0,-.1));s=Vector((.11,u/2+.1,.23));kutu(c-s,c+s,b,.06,Euler((a,0,0)))
    silindir((-L-.75,W/2,Q[len(Q)//2][1]+.05),(.85,W/2,Q[len(Q)//2][1]+.05),.26,mat(dikis,.4,.05,parla=.5))
def capraz(y0,y1,z0,z1,m,b):
    """x=0 duvarında çapraz süslü kapı"""
    kutu((.05,y0,z0),(.26,y1,z1),m,.04);n=6
    for i in range(n):kutu((.1,y0+i*(y1-y0)/n+.03,z0+.1),(.32,y0+(i+1)*(y1-y0)/n-.03,z1-.1),m,.05)
    for y in(y0,(y0+y1)/2,y1):kutu((.2,y-.14,z0-.1),(.45,y+.14,z1+.1),b,.05)
    for z in(z0,z1):kutu((.2,y0-.1,z-.14),(.45,y1+.1,z+.14),b,.05)
    g=(y1-y0)/2
    for i in(0,1):
        for s in(1,-1):
            c=Vector((.32,y0+g*(i+.5),(z0+z1)/2));u=math.hypot(g,z1-z0)/2-.12;kutu((c.x-.08,c.y-u,c.z-.11),(c.x+.08,c.y+u,c.z+.11),b,.04,Euler((math.atan2(z1-z0,g)*s,0,0)))
@bina('sut',260)
def sut():
    yer();n0=len(S.objects);b=mat(BEY,.5,.04);L,W,H=8.2,7.4,4.1
    ahir(L,W,H,[(0,H),(1.3,6.7),(W/2,8.4),(W-1.3,6.7),(W,H)],['#f4f1ea','#eae6dd','#fbf9f4'],['#2f86b0','#3a94bf','#2a789f'],'#62b3d6',mat('#f8f6f0',.5,.03))
    k=mat('#4d3a33',.7,.05)
    for x,z,r in((-6.9,1.6,.6),(-4.2,1.3,.75),(-1.1,2.6,.55),(-7.3,3.1,.4),(-3.6,3.2,.4)):
        kure((x,-.12,z),(r*1.2,.06,r*.85),k);kure((x+r*.8,-.12,z+r*.45),(r*.7,.06,r*.5),k)
    for y,z,r in((.9,1.7,.45),(6.6,2.8,.5),(5.9,5.2,.4)):kure((.12,y,z),(.06,r*1.1,r*.85),k)
    capraz(2.0,5.4,.75,3.75,mat('#3a94bf',.5,.07),mat('#1f6385',.5,.05));pencere(-5.6,1.6,1.3,1.4,'y',kepenk=False,cicekli=False);pencere(-2.5,1.6,1.3,1.4,'y',kepenk=False,cicekli=False)
    p=nisan((.12,W/2,5.7),.95,(1,0,0));kure(p+Z*-.12,(.12,.3,.42),mat('#ffffff',.3,.02));kure(p+Z*.42,(.1,.17,.18),mat('#2f86b0',.4,.02))
    kaydir(n0,(L/2,-W/2,0));onden(n0,'x');kaydir(n0,P(1.5,0,0))
    c=P(-6.0,-1.6,0);torna([(2.0,0),(2.0,9.6)],mat('#eceff0',.45,.04,parla=.5),c)
    for i in range(7):halka(c+Z*(.4+i*1.5),2.02,.09,mat('#b9c4c8',.4,.03,parla=.6))
    torna([(2.1,9.5)]+[(2.1*cos(i*pi/22),9.6+2.0*sin(i*pi/22)) for i in range(11)]+[(.02,11.6)],mat('#3a94bf',.4,.06,parla=.6),c);kure(c+Z*11.7,.26,mat('#cfd8dc',.4))
    u=c+Vector((1.45,-1.45,0));v=Vector((.35,.35,0))
    for q in(-1,1):cubuk(u+v*q,u+v*q+Z*9.4,.06,mat('#8a979c',.4))
    for i in range(15):cubuk(u-v+Z*(.5+i*.62),u+v+Z*(.5+i*.62),.045,mat('#8a979c',.4))
    for x,y in((-2.9,5.5),(-1.5,6.0)):torna([(.62,.1),(.66,.3),(.66,1.6),(.4,2.0),(.38,2.3),(.5,2.35),(.5,2.55),(.1,2.62)],mat('#aeb9be',.25,.03,parla=.9),P(x,y,0),28);halka(P(x,y,1.5),.68,.05,mat('#87949a',.3))
@bina('recel',250)
def recel():
    yer();R=4.75;cam=mat('#d42a4a',.16,.08,.5,parla=1)
    torna([(R-.6,.05),(R-.1,.3),(R,.9),(R,7.2),(R-.25,7.8),(R-.6,8.0)],cam);halka((0,0,.35),R-.02,.28,mat('#f3a9b8',.2,.03,parla=1));halka((0,0,7.6),R-.15,.25,mat('#f3a9b8',.2,.03,parla=1))
    for i in range(26):
        a=random.uniform(-2.5,.95);z=random.uniform(3.9,7)
        kure((cos(a)*(R-.3),sin(a)*(R-.3),z),(random.uniform(.38,.55),)*3,mat(random.choice(['#a5152f','#b81d3a','#e8506a']),.25,.05,parla=.9))
    # parıltı
    for a,h in((-1.95,2.4),(-1.78,1.1)):kure((cos(a)*R,sin(a)*R,5.0),(.14,.14,h),mat('#ffd6de',.2,0,isik=.15))
    kapi(R-.25,1.1,2.9,'#8b1f3f');
    for q in(-1,1):
        a=-pi/4+q*.72;yuvPen((cos(a)*R,sin(a)*R,2.5),.72,yon=(cos(a),sin(a),0))
    # kareli örtü kapak
    n=40;top=8.0
    for i in range(5):
        r0,r1=i*1.0,(i+1)*1.0
        for j in range(n):
            a=(j+.5)*2*pi/n;r=(r0+r1)/2;w=pi*r/n+.012
            if r<.4 and j%5:continue
            c=Vector((cos(a)*r,sin(a)*r,top+.45-.02*i*i));kutu(c-Vector((.51,w,.12)),c+Vector((.51,w,.12)),mat('#e0405c' if((j//2)+i)%2 else '#fff4f2',.75,.04),.02,Euler((0,0,a)))
    for j in range(n):
        a=(j+.5)*2*pi/n;d=abs(sin(j*pi/4))*.55
        for q in range(2):c=Vector((cos(a)*(5.05+q*.12),sin(a)*(5.05+q*.12),top-.1-q*.75-d*q*.5));w=pi*5.2/n;kutu(c-Vector((.11,w,.48+d*q*.6)),c+Vector((.11,w,.48+d*q*.6)),mat('#e0405c' if((j//2)+q)%2 else '#fff4f2',.75,.04),.05,Euler((0,-.1,a)))
    halka((0,0,7.55),5.2,.16,mat('#1f9a90',.5,.05))
    # çilek
    c=Vector((0,0,8.5));torna([(.05,0),(.6,.35),(1.2,1.2),(1.55,2.2),(1.4,3.0),(.8,3.4),(.05,3.5)],mat('#e5263f',.28,.08,parla=.8),c)
    for i in range(34):
        t=random.uniform(.6,2.9);a=random.uniform(0,6.28);r=[(.35,.6),(1.2,1.2),(2.2,1.55),(3.0,1.4)];q=1.55-abs(t-2.2)*.42 if t<2.2 else 1.55-(t-2.2)*.2;kure(c+Vector((cos(a)*q*.99,sin(a)*q*.99,t)),(.09,.09,.14),mat('#ffe08a',.5))
    for i in range(7):a=i*2*pi/7;kure(c+Vector((cos(a)*.75,sin(a)*.75,3.5)),(.75,.3,.12),mat('#4f9e3a',.6,.1),Euler((0,.25,a)))
    cubuk(c+Z*3.5,c+Z*4.3+YAN*.2,.13,mat('#4f9e3a'))
    kutuP(P(6.2,3.0,.6),(1.2,.7,.5),mat('#b87a45',.8,.12),.08)
    for x in(-.7,0,.7):
        for y in(-.25,.3):kure(P(6.2+x,3.0+y,1.2),(.36,.36,.4),mat('#e5263f',.3,.08,parla=.7))
@bina('dokuma',240)
def dokuma():
    yer();n0=len(S.objects);L,W,H=8.6,8.6,4.7;b=mat('#f7f3fb',.6,.03)
    kutu((-L-.05,-.05,0),(.05,W+.05,.75),mat('#9b87b0',.8,.08,kab=.25),.12);kutu((-L,0,.7),(0,W,H),mat('#efe8f7',.7,.04,.6,kab=.12),.08);m=mat('#6a4fa8',.55,.06)
    for x,y in((-L,0),(0,0),(0,W)):kutu((x-.17,y-.17,.7),(x+.17,y+.17,H),mat('#c9b6e6',.6,.05),.06)
    kutu((-L-.6,-.6,H),(.6,W+.6,H+.75),m,.16);kutu((-L-.35,-.35,H+.6),(.35,W+.35,H+.95),mat('#8a6cc9',.55,.06),.14)
    for i in range(1,8):kutu((-L-.35+i*(L+.7)/8-.04,-.3,H+.92),(-L-.35+i*(L+.7)/8+.04,W+.3,H+1.0),mat('#7a5dba'),.02)
    pencere(-6.6,1.9,1.5,1.6,'y','#8a6cc9',False,False);pencere(-3.0,1.9,1.5,1.6,'y','#8a6cc9',False,False)
    # kapı ve kumaş vitrini
    kutu((-.05,.8,.7),(.22,3.0,3.9),b,.06);kutu((0,1.0,.7),(.32,2.8,3.7),mat('#7a5dba',.5,.06),.06);kure((.42,2.5,2.1),.14,mat('#ffc83d',.25,0,parla=.9))
    kutu((-.05,4.0,1.5),(.2,7.6,3.9),b,.06);kutu((0,4.25,1.7),(.24,7.35,3.7),mat('#4a3568',.6),.03)
    for i,c in enumerate(['#e4475c','#ffc32e','#1f9a90','#ff8fb0']):silindir((.3,4.35,1.95+i*.48),(.3,7.25,1.95+i*.48),.22,mat(c,.8,.08))
    # flamalar
    C=['#1f9a90','#ffc32e','#e4475c','#8a6cc9']
    for i in range(9):
        t=(i+.5)/9;z=H-.15-sin(t*pi*3%pi)*.25
        for yz in(0,1):
            q=(lambda u,w:(-L*(1-t)+u,-.14,z+w)) if yz==0 else (lambda u,w:(.16,W*t+u,z+w))
            me=bpy.data.meshes.new('f');me.from_pydata([q(-.38,0),q(.38,0),q(0,-.8)],[],[(0,1,2)]);o=koy(me,Matrix(),mat(C[i%4],.7,.04));so=o.modifiers.new('s','SOLIDIFY');so.thickness=.08
    # yün yumağı ve şişler
    c=Vector((-L/2,W/2,H+3.0));R=2.6;y=mat('#ee7fae',.85,.08,2,kab=.3);kure(c,R-.12,mat('#d9608f'))
    for k in range(5):
        M=Euler((random.uniform(0,3),random.uniform(0,3),k*.7)).to_matrix()
        for i in range(-7,8):h=i*.3;halka(c+M@Z*h,math.sqrt(R*R-h*h),.17,mat(random.choice(['#ee7fae','#f595bd','#e66c9f']),.85,.08,2,kab=.3),M,40)
    for a,k in((-1,'#e4475c'),(1,'#1f9a90')):
        t=c+YAN*a*2.9+Z*2.4;cubuk(c-YAN*a*2.4-Z*1.6,t,.16,mat('#e2b77e',.5,.08));kure(t,.5,mat(k,.4,.05,parla=.6))
    boru([c+Vector((2.0,-1.4,-.8)),c+Vector((3.4,-1.0,-1.9)),Vector((.5,W/2-1,H+1)),Vector((.9,W/2-.6,H-.4)),Vector((.5,W/2-.2,2.6)),Vector((1.4,W/2-.4,.7)),Vector((2.0,W/2+1,.3))],.15,y)
    kaydir(n0,(L/2,-W/2,0));onden(n0,'x');kaydir(n0,P(-1.6,0,0))
    # çamaşır ipi
    a,e=P(3.4,4.6,0),P(7.6,4.6,0);t=mat('#8a5a34',.8,.1)
    for p in(a,e):cubuk(p,p+Z*3,.17,t)
    boru([a+Z*2.8,(a+e)/2+Z*2.5,e+Z*2.8],.05,mat('#efe6d4'))
    for i,k in enumerate(['#e4475c','#ffc32e']):
        p=a+(e-a)*(.28+i*.44)+Z*1.75;h=Vector((.75,.06,.8));kutu(p-h,p+h,mat(k,.85,.08,kab=.2),.05,Euler((0,0,math.atan2((e-a).y,(e-a).x))));h=Vector((.75,.075,.09));kutu(p-h,p+h,mat('#fff6e6',.85),.02,Euler((0,0,math.atan2((e-a).y,(e-a).x))))
def kubbe(c,r,k,n=8):
    torna([(r*1.08,0),(r*1.08,.35),(r,.4)]+[(r*cos(i*pi/24),.4+r*1.02*sin(i*pi/24)) for i in range(1,12)]+[(.02,.4+r*1.02)],mat(k,.35,.08,.6,parla=.6),c)
    halka(Vector(c)+Z*.2,r*1.08,.12,mat('#ffe39a',.4,.04))
    for j in range(2):
        for i in range(n):
            a=(i+j*.5)*2*pi/n;t=.42+j*.42;kure(Vector(c)+Vector((cos(a)*cos(t)*r,sin(a)*cos(t)*r,.4+sin(t)*r*1.02)),r*.095,mat('#fff3c4',.3,0,isik=.25))
    t=Vector(c)+Z*(.4+r);cubuk(t,t+Z*.9,.09,mat('#e0a52a',.3));kure(t+Z*1.0,.3,mat('#ffc233',.25,.03,parla=.9))
@bina('sabun',240)
def sabun():
    yer();n0=len(S.objects);L,W,H=8.8,8.8,3.9;d=mat('#f8efe0',.7,.05,.6,kab=.12);b=mat(BEY,.5,.03);t=mat('#2f9c88',.5,.06)
    kutu((-L-.1,-.1,0),(.1,W+.1,.65),mat('#c3b49c',.85,.1,kab=.3),.12);kutu((-L,0,.6),(0,W,H),d,.1);kutu((-L-.12,-.12,H-.75),(.12,W+.12,H-.3),t,.06);kutu((-L-.35,-.35,H-.1),(.35,W+.35,H+.32),b,.12);kutu((-L+.1,.1,H),(-.1,W-.1,H+.4),mat('#e9b98a',.85,.1,kab=.25),.05)
    for i in range(9):
        for j in range(9):kutu((-L+.18+i*.95,.18+j*.95,H+.3),(-L+1.05+i*.95,1.05+j*.95,H+.46),mat(['#f0c79a','#e6b283','#f5d3aa'][(i*2+j)%3],.8,.07,kab=.15),.04)
    for i in range(10):
        for q,w in((-L-.2+i*(L+.4)/9,-.2),(-L-.2+i*(L+.4)/9,W+.2)):kure((q,w,H+.55),.2,t,alt=2)
        for q,w in((-L-.2,-.2+i*(W+.4)/9),(.2,-.2+i*(W+.4)/9)):kure((q,w,H+.55),.2,t,alt=2)
    def kem(u,w,h,yz,m,c2):
        p=[(u-w,.9),(u+w,.9),(u+w,.9+h-w)]+[(u+cos(pi*i/12)*w,.9+h-w+sin(pi*i/12)*w) for i in range(1,12)]+[(u-w,.9+h-w)];cokgen(p,yz,-.25 if yz=='y' else 0,0 if yz=='y' else .25,b,.05);p=[(u+(a-u)*.72,.9+(z-.9)*.86) for a,z in p];cokgen(p,yz,-.32 if yz=='y' else 0,0 if yz=='y' else .32,c2,.03)
    g=mat('#8fd3ea',.12,.05,parla=.9)
    for u in(-7.6,-1.4):kem(u,.72,2.0,'y',b,g)
    kem(-4.5,1.15,2.7,'y',b,t);kure((-3.95,-.42,2.0),.14,mat('#ffc83d',.25,0,parla=.9))
    for u in(1.6,4.4,7.2):kem(u,.75,2.1,'x',b,g)
    kubbe((-L/2,W/2,H+.35),3.1,'#5fcfb6',12);kubbe((-L+1.6,1.8,H+.35),1.5,'#5fcfb6');kubbe((-1.6,W-1.8,H+.35),1.5,'#5fcfb6');kubbe((-1.5,1.5,H+.35),1.15,'#7addc6',6)
    kaydir(n0,(L/2,-W/2,0));onden(n0,'y')
    for x,y in((-5.0,4.0),(-3.6,5.0),(-6.4,3.0)):
        for i in range(16):
            a=i*2.4;r=.25+.05*i;p=P(x+cos(a)*r*.5,y+sin(a)*r*.5,0);q=P(x+cos(a)*r*1.2,y+sin(a)*r*1.2,random.uniform(1.5,2.2));cubuk(p,q,.05,mat('#6f9a5a'))
            for j in range(4):kure(q+Z*j*.2,(.17,.17,.14),mat(random.choice(['#8a5bd0','#a77ee6','#7748bd']),.7,.1),alt=2)
    kab=mat('#eaf6ff',.05,.0,parla=1)
    for x,y,z,r in((5.0,4.0,.8,.8),(6.2,3.2,.65,.65),(5.8,4.5,.45,.45),(5.4,3.6,1.9,.5),(6.7,2.6,1.7,.36),(6.0,3.4,2.8,.3)):
        kure(P(x,y,z),r,kab);kure(P(x-r*.4,y+r*.6,z+r*.55),r*.16,mat('#ffffff',.2,0,isik=.6),alt=2)
    kutuP(P(4.0,5.4,.35),(.75,.5,.32),mat('#c9a2ee',.4,.05,parla=.6),.2,.2)
def krema(r,z,k,n,uz=1.0,kal=.3):
    """kenardan akan krema"""
    m=mat(k,.35,.05,parla=.5);torna([(r-.1,z-.35),(r+.18,z-.2),(r+.2,z+.05),(r-.05,z+.28),(.02,z+.34)],m)
    for i in range(n):
        a=i*2*pi/n;d=uz*(.55+.45*abs(sin(i*1.9)));p=Vector((cos(a)*(r+.08),sin(a)*(r+.08),z));cubuk(p,p-Z*d,kal*(r*2*pi/n)/.62*.55,m)
@bina('tatlici',260)
def tatlici():
    yer();kek=mat('#f3cf96',.8,.1,1.4,kab=.35)
    torna([(5.2,.05),(5.35,.3),(5.35,4.2)],kek);halka((0,0,.35),5.3,.32,mat('#f58fb4',.4,.05,parla=.5),n=48);krema(5.35,4.3,'#f58fb4',22,1.3)
    torna([(3.75,4.4),(3.75,7.6)],mat('#fff0d6',.75,.06,kab=.2));krema(3.75,7.6,'#fffaf0',18,1.0)
    torna([(2.15,7.8),(2.15,10.2)],mat('#f79ac0',.6,.05));krema(2.15,10.2,'#7a4024',12,1.1)
    for i in range(16):a=i*2*pi/16;kure((cos(a)*4.6,sin(a)*4.6,4.85),.42,mat(['#ffd24a','#fff6ea'][i%2],.4,.04,parla=.5))
    for i in range(14):a=i*2*pi/14;c=(cos(a)*3.1,sin(a)*3.1,8.15);kure(c,(.36,.36,.42),mat('#e5263f',.28,.05,parla=.8))
    for i in range(30):a=random.uniform(-2.4,.8);z=random.uniform(8.2,9.2);kure((cos(a)*2.2,sin(a)*2.2,z),.09,mat(random.choice(['#ffd24a','#6fd0e0','#fff','#8a5bd0']),.4),alt=1)
    kure((0,0,11.4),1.05,mat('#d6183a',.12,.05,parla=1));kure(P(-.35,.65,11.95),(.2,.2,.24),mat('#ffd0d8',.2,0,isik=.4));boru([(0,0,12.3),(.1,.2,13.1),(.6,.7,13.9)],.12,mat('#5a8a34'))
    kapi(5.1,1.15,2.9,'#c04a80')
    for q in(-1,1):a=-pi/4+q*.66;yuvPen((cos(a)*5.32,sin(a)*5.32,2.3),.75,yon=(cos(a),sin(a),0))
    K=Euler((radians(62),0,radians(45))).to_matrix()
    for x,k in((-6.9,'#e4475c'),(6.9,'#8a5bd0')):
        c=P(x,2.4,4.2);cubuk(P(x,2.4,0),c,.15,mat('#fff7ea'));silindir(c-K@Z*.25,c+K@Z*.25,1.25,mat('#fff7f2',.3,.03,parla=.6))
        L=[c+K@Vector((cos(t)*t*.085,sin(t)*t*.085,.3)) for t in[i*.35 for i in range(39)]];boru(L,.17,mat(k,.3,.05,parla=.6))
@bina('serbetci',270)
def serbetci():
    yer();t=['#b87a45','#a86c3a','#c68a53']
    for i in range(26):
        a=i*2*pi/26;c=Vector((cos(a)*4.3,sin(a)*4.3,1.75));kutu(c-Vector((.2,.5,1.7)),c+Vector((.2,.5,1.7)),mat(random.choice(t),.75,.1,kab=.25),.1,Euler((0,0,a)))
    silindir((0,0,.1),(0,0,3.3),4.2,mat('#7a4a28'));torna([(4.75,3.35),(4.85,3.5),(4.85,3.75),(4.6,3.85),(.02,3.85)],mat('#e0b27a',.55,.08,.8))
    for i in range(6):a=-pi/4+(i+.5)*pi/3;c=Vector((cos(a)*4.1,sin(a)*4.1,0));cubuk(c+Z*3.8,c+Z*9.2,.24,mat('#8a5a34',.7,.1))
    C=['#d6183a','#8a3fb0','#ffcf3a','#f0569a','#4fae4a']
    for i,k in enumerate(C):
        x=-2.9+i*1.45;p=P(x,3.55-abs(i-2)*.38,3.85)
        if i==2:torna([(.5,0),(.68,1.7)],mat(k,.12,.05,parla=1),p,28);cubuk(p+Z*1,p+Z*2.6+YAN*.4,.08,mat('#e4475c'));kure(p+Z*1.75+YAN*-.5,(.42,.14,.42),mat('#ffe04a',.4))
        else:torna([(.42,0),(.45,.15),(.45,1.25),(.2,1.6),(.18,1.95)],mat(k,.12,.05,parla=1),p,28);silindir(p+Z*1.95,p+Z*2.2,.22,mat('#fff7ea'))
    # dilimli tente
    n=16;R=5.6
    for i in range(n):
        a0,a1=i*2*pi/n,(i+1)*2*pi/n;m=mat('#ffcf2e' if i%2 else '#fffaf0',.7,.04,.6,kab=.08);v=[];f=[];s=6;H2=[(0,11.9),(1.5,11.4),(2.9,10.6),(4.3,9.6),(R,8.7)]
        for r,z in H2:
            for j in range(s+1):a=a0+(a1-a0)*j/s;v.append((cos(a)*r*(1+.03*sin(pi*j/s)),sin(a)*r*(1+.03*sin(pi*j/s)),z+.12*sin(pi*j/s)))
        for j in range(s+1):a=a0+(a1-a0)*j/s;v.append((cos(a)*R*1.01,sin(a)*R*1.01,8.0-.45*sin(pi*j/s)))
        for i2 in range(len(H2)):
            for j in range(s):q=i2*(s+1)+j;f.append((q,q+1,q+s+2,q+s+1))
        me=bpy.data.meshes.new('t');me.from_pydata(v,[],f);me.update()
        for p in me.polygons:p.use_smooth=True
        o=koy(me,Matrix(),m);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.14
    # limon
    K=Euler((radians(68),0,radians(45))).to_matrix();c=Vector((0,0,13.4));silindir(c-K@Z*.45,c+K@Z*.45,1.8,mat('#f2b91f',.4,.05));silindir(c+K@Z*.4,c+K@Z*.52,1.62,mat('#fff8d8',.5,.02))
    for i in range(8):
        a=(i+.5)*pi/4;q=c+K@Vector((cos(a)*.9,sin(a)*.9,.55));kure(q,(.58,.32,.1),mat('#ffd93a',.25,.05,parla=.7),(K@Matrix.Rotation(a,3,'Z')).to_euler())
    q=c+K@Vector((1.5,1.9,0));kure(q,(1.15,.5,.14),mat('#4f9e3a',.5,.1),(K@Matrix.Rotation(.6,3,'Z')).to_euler())
    for x,k in((-6.4,'#ffd93a'),(6.4,'#d6183a')):
        kutuP(P(x,3.6,.75),(1.0,.75,.7),mat('#a86c3a',.8,.12,kab=.2),.1)
        for i in range(-1,2):
            for j in(-.3,.3):kure(P(x+i*.58,3.6+j,1.6),.42,mat(k,.35,.06,parla=.6))
@bina('kuruyemis',250)
def kuruyemis():
    yer();yivliN[0]=14
    torna([(3.4,.05),(4.3,.8),(4.75,2.2),(4.7,3.8),(4.2,5.8),(3.2,7.6),(1.9,8.9),(.8,9.6),(.35,10.4),(.03,11.4)],mat('#b8722f',.38,.12,.7,kab=.1,parla=.6),n=112,yivli=.055)
    # yapraklı kılıf
    for i in range(13):
        a=-pi/4+(i+.5)*2*pi/13+.0;y=mat(random.choice(['#4f9e3a','#6cbb48','#3f8a35']),.6,.12,.7,kab=.1);h=random.uniform(3.0,4.4);
        if abs(i-6)>5.4 :h*=.75
        d=Vector((cos(a),sin(a),0));T2=Vector((-sin(a),cos(a),0));v=[];f=[];n=9
        for j in range(n+1):
            t=j/n;w=1.25*math.sqrt(max(0,1-t**1.6));r=3.6+sin(min(1,t*1.2)*pi/2)*1.35+(t**3)*.9
            for q in(-1,0,1):v.append(d*(r+(.0 if q else .22))+T2*w*q+Z*(.05+t*h))
        for j in range(n):
            for q in(0,1):f.append((j*3+q,j*3+q+1,j*3+q+4,j*3+q+3))
        if abs(((a+pi/4+pi)%(2*pi))-pi)<.36:continue
        me=bpy.data.meshes.new('y');me.from_pydata(v,[],f);me.update()
        for p in me.polygons:p.use_smooth=True
        o=koy(me,Matrix(),y);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.16
    kapi(4.45,1.15,3.0,'#7a4a28','#f6e0b8')
    for q in(-1,1):a=-pi/4+q*.62;yuvPen((cos(a)*4.6,sin(a)*4.6,4.9),.78,yon=(cos(a),sin(a),.12),cerceve='#f6e0b8')
    p=nisan(P(0,4.0,6.2),1.05,P(0,1,.35));kureP(p+Z*-.1,(.48,.3,.48),mat('#b8722f',.4,.1));
    for i in(-1,0,1):kureP(p+Z*.4+YAN*i*.3,(.2,.15,.3),mat('#5fae44'))
    for x,k in((-5.9,'#c98a4a'),(5.9,'#8fa65a')):
        c=P(x,3.4,0);torna([(.8,.05),(1.05,.4),(1.05,1.3),(.9,1.7),(1.0,1.95),(.75,1.95),(.7,1.75)],mat('#dcc7a0',.9,.08,kab=.4),c,28)
        for i in range(12):a=i*2.4;kure(c+Vector((cos(a)*.16*math.sqrt(i),sin(a)*.16*math.sqrt(i),2.0-.02*i)),.26,mat(k,.5,.1),alt=2)
