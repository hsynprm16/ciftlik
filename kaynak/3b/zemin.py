# Arazi: döşenen dokular (kenarları birbirine uyar), ufuk, deniz, yol, göl ve yere serpilen küçük parçalar. Adları z ile başlar
from temel import *
def doku(ad,w,h,kar=0):
    """w x h oyun pikseli; yere bakan nokta: P(a,b): a 0..w/10, b 0..h/5"""
    def k(f):
        def g():ZEMIN[0]=0;f(w/10,h/5)
        T[ad]=(g,w,h,0,0,1,(0,0),kar);return f
    return k
def halkaMat(A,B,renk,olcek=3,kab=.3,kabO=9,puruz=.95,ramp=None):
    """A x B birimde kendini yineleyen gürültü; renk: [(konum,renk)]"""
    m=bpy.data.materials.new('h');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];b.inputs['Roughness'].default_value=puruz;b.inputs['Specular IOR Level'].default_value=.1
    g=n.new('ShaderNodeNewGeometry')
    def don(v,T_):
        d=n.new('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';l.new(g.outputs['Position'],d.inputs[0]);d.inputs[1].default_value=v;return d.outputs['Value']
    a_,b_=don(YAN,A),don(ON,B)
    def tri(o,T_,f):
        x=n.new('ShaderNodeMath');x.operation='MULTIPLY';l.new(o,x.inputs[0]);x.inputs[1].default_value=2*pi/T_;y=n.new('ShaderNodeMath');y.operation=f;l.new(x.outputs[0],y.inputs[0]);z=n.new('ShaderNodeMath');z.operation='MULTIPLY';l.new(y.outputs[0],z.inputs[0]);z.inputs[1].default_value=T_/(2*pi)/10;return z.outputs[0]
    c=n.new('ShaderNodeCombineXYZ');l.new(tri(a_,A,'SINE'),c.inputs[0]);l.new(tri(a_,A,'COSINE'),c.inputs[1]);l.new(tri(b_,B,'SINE'),c.inputs[2]);w_=tri(b_,B,'COSINE')
    def gur(s,det):
        z=n.new('ShaderNodeTexNoise');z.noise_dimensions='4D';z.inputs['Scale'].default_value=s;z.inputs['Detail'].default_value=det;l.new(c.outputs[0],z.inputs['Vector']);l.new(w_,z.inputs['W']);return z.outputs['Fac']
    r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements
    while len(e)<len(renk):e.new(.5)
    for q,(k,h) in zip(e,renk):q.position=k;q.color=srgb(h)
    if ramp: # rengi gürültü değil b yönü belirler; gürültü kenarları dalgalandırır
        x=n.new('ShaderNodeMath');x.operation='MULTIPLY_ADD';l.new(b_,x.inputs[0]);x.inputs[1].default_value=1/B;x.inputs[2].default_value=-ramp/2;y=n.new('ShaderNodeMath');y.operation='MULTIPLY_ADD';l.new(gur(olcek,3),y.inputs[0]);y.inputs[1].default_value=ramp;l.new(x.outputs[0],y.inputs[2]);l.new(y.outputs[0],r.inputs[0])
    else:l.new(gur(olcek,5),r.inputs[0])
    l.new(r.outputs[0],b.inputs['Base Color'])
    if kab:bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=kab;bu.inputs['Distance'].default_value=.3;l.new(gur(kabO,4),bu.inputs['Height']);l.new(bu.outputs[0],b.inputs['Normal'])
    return m
def duzlem(a0,a1,b0,b1,m,z=0):
    me=bpy.data.meshes.new('d');me.from_pydata([P(a0,b0,z),P(a1,b0,z),P(a1,b1,z),P(a0,b1,z)],[],[(0,1,2,3)]);return koy(me,Matrix(),m)
def yinele(a,b,A,B,f,p=2.5):
    """kenara yakın parçayı karşı kenarda da çizer; f(a,b) her seferinde aynı şeyi çizmeli"""
    s=random.getstate()
    for x in(-1,0,1):
        for y in((-1,0,1) if B else(0,)):
            a2=a+x*A;b2=b+y*(B or 0)
            if -p<a2<A+p and(not B or -p<b2<B+p*1.6):random.setstate(s);f(a2,b2)
class Ot:
    """binlerce ot yaprağını renk başına tek ağda toplar"""
    def __init__(s,renk):s.r=renk;s.v=[[] for _ in renk];s.f=[[] for _ in renk]
    def yaprak(s,p,h,g,eg,k):
        v,f=s.v[k],s.f[k];n=len(v);y=Vector((random.gauss(0,1),random.gauss(0,1),0)).normalized();d=Vector((eg[0],eg[1],0))
        for t,w in((0,1),(.5,.8)):c=p+Z*h*t+d*h*t*t;v+= [c-y*g*w,c+y*g*w]
        v.append(p+Z*h*.94+d*h);f+=[(n,n+1,n+3,n+2),(n+2,n+3,n+4)]
    def bitir(s,puruz=.7):
        for v,f,r in zip(s.v,s.f,s.r):
            if v:me=bpy.data.meshes.new('o');me.from_pydata(v,[],f);me.update();[setattr(q,'use_smooth',True) for q in me.polygons];koy(me,Matrix(),mat(r,puruz,.12,.5,parla=.1))
YS=['#58a034','#69b63f','#48902f','#86c94c'];YK=['#8dbb78','#a9cf95','#79a968','#c6dfb8']
def tutam(o,p,n=6,h=.9,g=.07,ac=.3):
    for i in range(n):q=random.uniform(0,6.28);o.yaprak(p+Vector((cos(q),sin(q),0))*random.uniform(0,ac),h*random.uniform(.6,1.1),g,(cos(q)*random.uniform(.1,.6),sin(q)*random.uniform(.1,.6)),random.randrange(len(o.r)))
@doku('zcim',512,512,1)
def _(A,B):
    K=KAR[0];KAR[1]=0;duzlem(-3,A+3,-3,B+3,halkaMat(A,B,[(.3,'#9db3cc'),(.5,'#b0c3d8'),(.7,'#c3d1e1')] if K else [(.3,'#4c9432'),(.5,'#5ea73a'),(.7,'#76ba45')],2.2,.25,14));o=Ot(YK if K else YS)
    for i in range(1500 if K else 5200):a,b=random.uniform(0,A),random.uniform(0,B);yinele(a,b,A,B,lambda a,b:tutam(o,P(a,b,0),2,random.uniform(.3,.55),.05,.2),1.2)
    for i in range(70 if K else 150):a,b=random.uniform(0,A),random.uniform(0,B);yinele(a,b,A,B,lambda a,b:tutam(o,P(a,b,0),7,.75,.06,.3),1.6)
    o.bitir()
def cakil(A,B,n,renk,r0,r1):
    for i in range(n):
        a,b=random.uniform(0,A),random.uniform(0,B)
        def f(a,b):r=random.uniform(r0,r1);kureP(P(a,b,r*.1),(r*random.uniform(1,1.5),r,r*.55),mat(random.choice(renk),.9,.1),random.uniform(0,3),alt=2)
        yinele(a,b,A,B,f,1)
TOP=[(.28,'#a8783f'),(.5,'#bd8f55'),(.72,'#cda268')]
@doku('ztop',256,256)
def _(A,B):duzlem(-2,A+2,-2,B+2,halkaMat(A,B,TOP,4,.55,16));cakil(A,B,130,['#b98d58','#d2ab76','#9c7443','#c9b79a'],.08,.24)
@doku('zkum',256,256)
def _(A,B):duzlem(-2,A+2,-2,B+2,halkaMat(A,B,[(.3,'#cfae6c'),(.5,'#dcbe80'),(.7,'#e5ca90')],3.4,.4,20));cakil(A,B,40,['#d9bd84','#f0dcae','#b89c68'],.05,.13)
@doku('ztarla',252,126)
def _(A,B):
    m=halkaMat(A,B,[(.3,'#6d4222'),(.5,'#80502b'),(.7,'#925f36')],5,.8,18);duzlem(-2,A+2,-2,B+2,m)
    for i in range(-1,8):kureP(P(A/2,(i+.5)*B/6,-.1),(A*4,B/16,.75),m,alt=4)
    cakil(A,B,90,['#5d381c','#9a6638','#a87a4a'],.1,.24)
@doku('zmeydan',264,132)
def _(A,B):
    duzlem(-3,A+3,-3,B+3,mat('#8f7f62',.95,.05));R=['#c6b48f','#cdbb97','#c0ad87','#c9b792','#c3b08b']
    for i in range(6):
        for j in range(12):
            def f(a,b):kutuP(P(a,b,random.uniform(-.06,.0)),(1.49,1.49,.2),mat(random.choice(R),.85,.0),.1,pi/4,(random.uniform(-.012,.012),random.uniform(-.012,.012),0))
            yinele((i+(j%2)*.5+.5)*4.4,(j+.5)*2.2,A,B,f,3)
    cakil(A,B,26,['#b7a27a','#e8d9b6'],.05,.1)
@doku('zyol',400,96)
def _(A,B):
    ZEMIN[0]=0;C=B/2;ken=lambda a,s:6.7+.16*sin(a*2*pi*3/A+s)+.13*sin(a*2*pi*7/A+s*2)+.08*sin(a*2*pi*17/A+s*3);n=300;L=26;v=[];f=[];m=halkaMat(A,40,TOP,4,.6,18)
    def yuk(t):return -.14*math.exp(-((abs(t)-.44)/.12)**2)+.12*math.exp(-(t/.16)**2)+.1*max(0,abs(t)-.8)
    for i in range(-10,n+11):
        a=i*A/n
        for j in range(L+1):t=j/L*2-1;w=ken(a,0 if t<0 else 2);v.append(P(a,C+t*w,.12*(1-abs(t)**8)+yuk(t)))
    q=L+1
    for i in range(n+20):
        for j in range(L):f.append((i*q+j,i*q+j+1,(i+1)*q+j+1,(i+1)*q+j))
    me=bpy.data.meshes.new('y');me.from_pydata(v,[],f);me.update();[setattr(x,'use_smooth',True) for x in me.polygons];koy(me,Matrix(),m)
    for i in range(170):
        a,b=random.uniform(0,A),C+random.uniform(-6.2,6.2);yinele(a,b,A,0,lambda a,b:tas(P(a,b,.12),(random.uniform(.08,.26),random.uniform(.08,.2),.1),mat(random.choice(['#b98d58','#d2ab76','#94703f','#cbbda2']),.9)),1)
    o=Ot(YS)
    for i in range(250):a=random.uniform(0,A);b=C+random.gauss(0,.5);yinele(a,b,A,0,lambda a,b:tutam(o,P(a,b,.15),5,.6,.06,.25),1.4)
    for i in range(460):
        a=random.uniform(0,A);s=random.choice((0,2));b=C+(ken(a,s)+random.uniform(-.25,.4))*(1 if s else -1);yinele(a,b,A,0,lambda a,b:tutam(o,P(a,b,0),6,.95,.07,.3),1.6)
    o.bitir()
@doku('zdeniz',640,180)
def _(A,B):
    m=halkaMat(A,B,[(.0,'#1a7fb4'),(.3,'#1f97c4'),(.62,'#36b6d0'),(.86,'#6fd8d2'),(1,'#aeeadb')],5,.3,14,.22,.12);m.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.6;duzlem(-2,A+2,-2,B+2,m)
    for i in range(64):
        b=random.uniform(.4,B*.86);a=random.uniform(0,A);q=.35+.9*b/B
        def f(a,b):
            g=random.uniform(.9,2.2)*q;kureP(P(a,b,0),(g,.17*q,.09*q),mat('#a8dbe2',.4,.04),random.uniform(-.05,.05))
        yinele(a,b,A,0,f,4)
@doku('zufuk',1600,130,1)
def _(A,B):
    ZEMIN[0]=0;YER_=12.4/.866 # ufuk çizgisi resmin altından 6 px yukarıda
    def T2(a,z,b=0):return P(a,b,z-YER_+b*.5774)
    def tepe(a,r,h,b,k):
        for x in(-A,0,A):kureP(T2(a+x,0,b),(r,2.5,h),mat(k,.95,.05,.06),alt=4)
    random.seed(4)
    for i in range(11):tepe(i*A/11+random.uniform(-3,3),random.uniform(12,17),random.uniform(6.5,10.5),-24,random.choice(['#7fb2bf','#8bbcc6','#78aab9']))
    for i in range(13):tepe(i*A/13+random.uniform(-3,3),random.uniform(9,14),random.uniform(4,6.6),-14,random.choice(['#5f9f86','#6aab8c','#57977f']))
    for i in range(17):tepe(i*A/17+random.uniform(-2,2),random.uniform(7,11),random.uniform(1.8,3.4),-5,random.choice(['#77b04e','#8bbc55','#c9b457','#6aa64b','#a8bf5a']))
    for i in range(120):
        a=random.uniform(0,A);b=random.uniform(-3,-1.5);h=random.uniform(.7,1.5);c=random.random()<.4;k=mat(random.choice(['#3f8a45','#4f9c48','#3a7f4a']),.85,.1)
        for x in(-A,0,A):
            if -2<a+x<A+2:
                p=T2(a+x,1.0+.9*sin(a*.7),b)
                if c:silindir(p,p+Z*h*2.2,h*.62,k,.02)
                else:kure(p+Z*h*.7,(h*.8,h*.8,h*.85),k)
    for i,a in enumerate((19,39,61,83,104,131,148)):
        n0=len(S.objects);k=mat(['#fff3dc','#d9584b','#f6e3bd'][i%3],.8);kutuP((0,0,.9),(1.25,.9,.95),k,.05);kutuP((0,0,1.95),(1.0,1.0,.5),mat('#b9503f' if i%3!=1 else '#6d7d88',.8),.4)
        if i%2:silindir(P(1.8,0,0),P(1.8,0,2.8),.45,mat('#dfe7ea'));kure(P(1.8,0,2.8),.46,mat('#8fa7b3'))
        kutuP(P(-.4,.95,.75),(.22,.08,.35),mat('#7a4a2a'));kaydir(n0,T2(a,.9,.6))
def sert(ad,w,h,ox,oy,kar=0,ol=1):return model(ad,w,h,ox,oy,ol,kar=kar)
def _kur():
    for i in range(3):
        @sert(f'zbulut{i}',130,64,65,44)
        def _(i=i):
            ZEMIN[0]=0;random.seed(i+3);m=mat('#ffffff',.95,.0,isik=.22)
            for j in range(13):a=random.uniform(-4.6,4.6);r=(1.9-abs(a)*.24)*random.uniform(.8,1.15);kureP(P(a,random.uniform(-.5,.5),r*.55+random.uniform(0,.9)*(1-abs(a)/5)),(r*1.15,r,r*.92),m)
        @sert(f'zot{i}',34,30,17,22)
        def _(i=i):
            random.seed(i);o=Ot(YS)
            for j in range(2+i):tutam(o,P(random.uniform(-.6,.6),random.uniform(-.4,.4),0),8,1.0+.15*i,.075,.3)
            o.bitir()
        @sert(f'ztas{i}',30,24,15,14,1)
        def _(i=i):
            random.seed(i+9)
            for j in range(1+i%2*2):r=random.uniform(.34,.6);tas(P(j*.8-.6*(i%2),random.uniform(-.3,.3),r*.3),(r*1.25,r,r*.72),mat(['#b9b4a8','#a8aeb0','#cbbfa6'][(i+j)%3],.9,.12,kab=.3))
        @sert(f'zkar{i}',120,60,60,36)
        def _(i=i):
            random.seed(i+20);m=mat('#cddceb',.8,.02,parla=.3)
            for j in range(6):a=random.uniform(-3.2,3.2);r=random.uniform(1.3,2.3)*(1-abs(a)*.12);kureP(P(a,random.uniform(-.9,.9),-.06),(r*1.35,r*1.15,.42+r*.09),m,alt=4)
        @sert(f'zyelken{i}',60,72,30,62)
        def _(i=i):
            ZEMIN[0]=0;k=['#e4475c','#ffb92e','#7a5bd0'][i];levh([(-2.0,1.0),(2.3,1.0),(1.5,0),(-1.5,0)],'#fffaf0',-.6,.6);levh([(-1.9,.72),(2.05,.72),(1.98,.5),(-1.8,.5)],k,-.66,.66);cubuk(P(0,0,.8),P(0,0,6.2),.09,mat('#8a5a2e'));levh([(.18,1.5),(.18,6.0),(2.1,1.6)],k,-.05,.05);levh([(-.18,1.5),(-.18,5.3),(-1.7,1.6)],'#fff7ea',-.05,.05);kureP(P(0,.7,0),(2.3,.5,.12),mat('#dff5f5',.4))
    for i,k in enumerate(('#ffffff','#ffd23d','#ff93b0','#b995f2')):
        @sert(f'zcic{i}',34,28,17,18)
        def _(i=i,k=k):
            random.seed(i+40);o=Ot(YS)
            for a,b,h,r in((0,0,.9,.36),(.75,.35,.65,.3),(-.65,.45,.7,.28)):cubuk(P(a,b,0),P(a,b,h),.05,mat('#4f9a34'));cicek(P(a,b,h),r,k);tutam(o,P(a,b,0),4,.55,.07,.25)
            o.bitir()
    @sert('zkabuk0',24,20,12,12)
    def _():
        for i in range(5):a=(i-2)*.42;cubuk(P(0,.35,.1),P(sin(a)*.7,.35-cos(a)*.75,.22),.15,mat('#ffb9a0',.5,.06))
    @sert('zkabuk1',24,20,12,12)
    def _():
        for i in range(5):a=i*1.257;cubuk(P(0,0,.16),P(sin(a)*.72,cos(a)*.72,.1),.17,mat('#ff8a5c',.8,.1));kure(P(0,0,.2),.27,mat('#ff9d70',.8))
    @sert('zkabuk2',24,20,12,12)
    def _():torna([(.05,0),(.35,.1),(.42,.3),(.3,.55),(.16,.8),(.04,1.0)],mat('#fff0dc',.5,.08),P(0,0,.3),20,Matrix.Rotation(1.3,3,'Y'))
    @sert('zgol',400,210,200,100,1)
    def _():
        k0=KAR[1];KAR[1]=0;random.seed(8);E_=lambda r,z,h,m:kureP(P(0,0,z),(r,r*.9,h),m,alt=5)
        E_(18.8,-.05,.14,mat('#5f9e36',.9,.1,.5));E_(18.0,0,.16,mat('#b9935a',.95,.1,.7,kab=.4))
        w=halkaMat(40,40,[(0,'#58bcd0'),(1,'#58bcd0')],5,.16,12,.16);n=w.node_tree.nodes;l=w.node_tree.links;g=n.new('ShaderNodeNewGeometry');s=n.new('ShaderNodeVectorMath');s.operation='LENGTH';l.new(g.outputs['Position'],s.inputs[0]);q=n.new('ShaderNodeMath');q.operation='DIVIDE';l.new(s.outputs['Value'],q.inputs[0]);q.inputs[1].default_value=17;r=n.new('ShaderNodeValToRGB');l.new(q.outputs[0],r.inputs[0]);e=r.color_ramp.elements;e.new(.5);e.new(.8)
        for x,(p,c) in zip(e,((0,'#1576a8'),(.5,'#1f98c4'),(.8,'#45bfd2'),(1,'#92e2da'))):x.position=p;x.color=srgb(c)
        l.new(r.outputs[0],n['Principled BSDF'].inputs['Base Color']);n['Principled BSDF'].inputs['Specular IOR Level'].default_value=.6;E_(16.9,.06,.16,w);KAR[1]=k0
        for i in range(62):a=i*2*pi/62+random.uniform(-.02,.02);r=random.uniform(.55,.95);tas(P(cos(a)*17.4,sin(a)*15.7,.25),(r*1.15,r,r*.7),mat(random.choice(['#b9c0bf','#a3adb0','#cdc4b0','#8f9a9c']),.85,.12,kab=.3))
        for i in range(24):a=i*2*pi/24+random.uniform(-.1,.1);tas(P(cos(a)*18.5,sin(a)*16.6,.1),(random.uniform(.2,.45),random.uniform(.2,.4),.22),mat('#c9bfae',.9))
        KAR[1]=0;o=Ot(YS)
        for i in range(150):a=random.uniform(0,6.28);tutam(o,P(cos(a)*18.9,sin(a)*17.1,0),6,.9,.08,.35)
        o.bitir()
        for a,b,c in((10,3,1),(7.6,6,0),(-8,6.4,1),(12,-2.4,0),(-4.5,9.8,1),(9,5.6,0)):
            for u,v,r in((0,0,1.15),(1.5,.9,.75)):kureP(P(a+u,b+v,.24),(r,r,.09),mat('#4f9f3f',.5,.1));kutuP(P(a+u+r*.7,b+v+r*.6,.26),(r*.4,.1,.09),mat('#3f8a35'),.02,.6)
            if c:
                for j in range(8):q=j*.785;kureP(P(a+cos(q)*.42,b+sin(q)*.42,.55),(.34,.2,.34),mat('#ff9fc0',.5,.05),-q,alt=2)
                kure(P(a,b,.7),.22,mat('#ffd24a'))
        for a0,b0 in((16.2,-6.4),(17,-4.6),(-16.4,6.6)):
            for j in range(6):
                a,b,h=a0+random.uniform(-.9,.9),b0+random.uniform(-.7,.7),random.uniform(2.4,3.7);cubuk(P(a,b,0),P(a+.1,b,h),.07,mat('#5c9a3c'));cubuk(P(a+.1,b,h-.1),P(a+.12,b,h+.75),.2,mat('#7a4a26',.9))
                boru([P(a,b,0),P(a+random.uniform(-.5,.5),b,h*.6),P(a+random.uniform(-1.4,1.4),b,h*.75)],.07,mat('#6aab44'))
    for no,g in((0,.62),(1,.48)):
        @sert(f'pf{no}',160,116,80,58)
        def _(no=no,g=g):
            ZEMIN[0]=0;random.seed(5);A=30;m=halkaMat(A,A,[(g-.17,'#6aa53d' if no==0 else '#7db04a'),(g-.09,'#8f9a4c'),(g-.02,'#b98b50'),(.8,'#c79c62')],3.2,.5,16);kutuP(P(0,0,-.1),(7.1,9.5,.1),m,.02);o=Ot(YS)
            ic_=lambda a,b:abs(a)<6.9 and abs(b)<9.2
            for i in range(330):
                a,b=random.uniform(-10,10),random.uniform(-10,10)
                if ic_(a,b) and max(abs(a)/7,abs(b)/9.4)>random.uniform(.3,.95):tutam(o,P(a,b,0),4,.5,.055,.25)
            o.bitir()
            for i in range(46):
                a,b=random.uniform(-6,6),random.uniform(-8,8)
                if ic_(a,b):q=random.uniform(0,3);cubuk(P(a,b,.06),P(a+cos(q)*.7,b+sin(q)*.7,.1),.045,mat(random.choice(['#e8c65a','#d9b04a'])))
def levh(p,h,b0,b1):
    n=len(p);v=[P(a,b,c) for b in(b0,b1) for a,c in p];me=bpy.data.meshes.new('l');me.from_pydata(v,[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]);me.update();import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();return koy(me,Matrix(),mat(h,.7,.05),.05)
_kur()
