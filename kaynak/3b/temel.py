# Oyunun 3B modellerinin ortak araçları. Kullanım: blender -b -P ciz.py -- çıkış ad[,ad] [örnek]; adın sonuna + gelirse karlı çizilir
import bpy,sys,math,random
from mathutils import Vector,Matrix,Euler
from math import pi,sin,cos,radians
KAT=4;ZEMIN=[1]  # yere gölge düşsün mü
KAR=[0,1]  # [karlı mı, malzeme kar tutar mı]
T={}
class Sahne:
    def __getattr__(s,k):return getattr(bpy.context.scene,k)
S=Sahne();_m={};_ms={}
def srgb(h):
    h=h.lstrip('#');h=h if len(h)==6 else ''.join(x*2 for x in h);c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return[(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4) for x in c]+[1]
def canli(h,k=1.16):
    """rengi canlandırır: doygunluk artar, griler ve ten renkleri neredeyse aynı kalır"""
    import colorsys
    h=h.lstrip('#');h=h if len(h)==6 else ''.join(x*2 for x in h);H,L_,D_=colorsys.rgb_to_hls(*[int(h[i:i+2],16)/255 for i in(0,2,4)]);D_=min(1,D_*(1+(k-1)*min(1,D_*2.2)))
    return'#%02x%02x%02x'%tuple(round(x*255) for x in colorsys.hls_to_rgb(H,L_,D_))
def mat(h,puruz=.62,oyna=.10,olcek=1.2,isik=0,kab=.0,parla=.25):
    k=(h,puruz,oyna,olcek,isik,kab,parla,KAR[0] and KAR[1])
    if k in _m:return _m[k]
    m=bpy.data.materials.new(h);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];c=srgb(canli(h))
    b.inputs['Roughness'].default_value=puruz;b.inputs['Specular IOR Level'].default_value=parla
    if .2<puruz<.8 and not isik and not kab:b.inputs['Coat Weight'].default_value=.18;b.inputs['Coat Roughness'].default_value=.28 # ince cila: oyuncak gibi ışıldar
    if oyna:
        t=n.new('ShaderNodeTexCoord');z=n.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=olcek;z.inputs['Detail'].default_value=4;oi=n.new('ShaderNodeObjectInfo')
        ge=n.new('ShaderNodeNewGeometry');l.new(ge.outputs['Position'],z.inputs['Vector'])
        a=n.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';l.new(z.outputs['Fac'],a.inputs[0]);a.inputs[1].default_value=oyna*2.4;a.inputs[2].default_value=1-oyna*1.2
        r=n.new('ShaderNodeMath');r.operation='MULTIPLY_ADD';l.new(oi.outputs['Random'],r.inputs[0]);r.inputs[1].default_value=oyna*1.5;l.new(a.outputs[0],r.inputs[2])
        h2=n.new('ShaderNodeHueSaturation');h2.inputs['Color'].default_value=c;l.new(r.outputs[0],h2.inputs['Value']);l.new(h2.outputs[0],b.inputs['Base Color'])
        if kab:
            bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=kab;bu.inputs['Distance'].default_value=.12;z2=n.new('ShaderNodeTexNoise');z2.inputs['Scale'].default_value=olcek*4;l.new(ge.outputs['Position'],z2.inputs['Vector']);l.new(z2.outputs['Fac'],bu.inputs['Height']);l.new(bu.outputs[0],b.inputs['Normal'])
    else:b.inputs['Base Color'].default_value=c
    if isik:b.inputs['Emission Color'].default_value=c;b.inputs['Emission Strength'].default_value=isik
    if k[-1] and not isik:
        # yukarı bakan yüzler kar tutar
        ge2=n.new('ShaderNodeNewGeometry');sx=n.new('ShaderNodeSeparateXYZ');l.new(ge2.outputs['Normal'],sx.inputs[0]);zz=n.new('ShaderNodeTexNoise');zz.inputs['Scale'].default_value=.42;zz.inputs['Detail'].default_value=3;l.new(ge2.outputs['Position'],zz.inputs['Vector'])
        t2=n.new('ShaderNodeMath');t2.operation='MULTIPLY_ADD';l.new(zz.outputs['Fac'],t2.inputs[0]);t2.inputs[1].default_value=1.1;l.new(sx.outputs['Z'],t2.inputs[2])
        mr=n.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=1.17;mr.inputs['From Max'].default_value=1.25;l.new(t2.outputs[0],mr.inputs[0])
        mx=n.new('ShaderNodeMix');mx.data_type='RGBA';l.new(mr.outputs[0],mx.inputs[0]);mx.inputs[7].default_value=(.86,.92,1,1)
        g=b.inputs['Base Color']
        if g.links:l.new(g.links[0].from_socket,mx.inputs[6])
        else:mx.inputs[6].default_value=c
        l.new(mx.outputs[2],g)
    _m[k]=m;return m
def koy(me,M,m,pah=0,yum=True):
    o=bpy.data.objects.new('o',me);S.collection.objects.link(o);o.matrix_world=M
    if not o.data.materials:o.data.materials.append(None)
    o.material_slots[0].link='OBJECT';o.material_slots[0].material=m
    if pah:
        b=o.modifiers.new('b','BEVEL');b.width=pah;b.segments=3;b.limit_method='ANGLE'
    return o
def temel(ad,f):
    if ad not in _ms:
        f();o=bpy.context.object;me=o.data;bpy.data.objects.remove(o);_ms[ad]=me
        for p in me.polygons:p.use_smooth=True
        me.use_fake_user=True
    return _ms[ad]
def kutu(a,b,m,pah=.06,R=None):
    """a,b köşeleri; R verilirse merkez etrafında döner. Her kutu kendi ölçüsünde ağ alır ki pah düzgün olsun."""
    c=[(a[i]+b[i])/2 for i in range(3)];s=[abs(b[i]-a[i])/2 for i in range(3)]
    v=[(x*s[0],y*s[1],z*s[2]) for x in(-1,1) for y in(-1,1) for z in(-1,1)];f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    me=bpy.data.meshes.new('k');me.from_pydata(v,[],f);me.update()
    for p in me.polygons:p.use_smooth=True
    return koy(me,Matrix.Translation(c)@(R.to_matrix().to_4x4() if R else Matrix()),m,min(pah,min(s)*.9))
def cokgen(p,eksen,a,b,m,pah=.05):
    """p: 2B kapalı çokgen; eksen boyunca a'dan b'ye uzar"""
    n=len(p);g=lambda u,w,t:{'x':(t,u,w),'y':(u,t,w),'z':(u,w,t)}[eksen];v=[g(*q,a) for q in p]+[g(*q,b) for q in p]
    me=bpy.data.meshes.new('c');me.from_pydata(v,[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]);me.update()
    import bmesh;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();return koy(me,Matrix(),m,pah)
def kure(c,r,m,R=None,alt=3):
    if not hasattr(r,'__len__'):r=(r,)*3
    me=temel('kure%d'%alt,lambda:bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=alt,radius=1))
    return koy(me,Matrix.Translation(c)@(R.to_matrix().to_4x4() if R else Matrix())@Matrix.Diagonal((*r,1)),m)
def silindir(a,b,r,m,r2=None,pah=0):
    a,b=Vector(a),Vector(b);d=b-a;ad='sil%.3f'%((r2 if r2 is not None else r)/r)
    me=temel(ad,lambda:bpy.ops.mesh.primitive_cone_add(vertices=28,radius1=1,radius2=(r2 if r2 is not None else r)/r,depth=1))
    o=koy(me,Matrix.Translation((a+b)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((r,r,d.length,1)),m)
    e=o.modifiers.new('e','EDGE_SPLIT');e.split_angle=radians(40);return o
def cubuk(a,b,r,m):silindir(a,b,r,m);kure(a,r,m);kure(b,r,m)
def boru(L,r,m):
    c=bpy.data.curves.new('b','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=4;c.use_fill_caps=True;s=c.splines.new('NURBS');s.points.add(len(L)-1);s.use_endpoint_u=True;s.order_u=4 if len(L)>3 else 3
    for p,q in zip(s.points,L):p.co=(*q,1)
    c.materials.append(m);o=bpy.data.objects.new('b',c);S.collection.objects.link(o)
def cicek(p,r,renk):
    for i in range(5):
        a=i*2*pi/5+random.random();kure((p[0]+cos(a)*r*.55,p[1]+sin(a)*r*.55,p[2]+random.uniform(-.1,.2)*r),r*.55,mat(renk,.6,.12),alt=2)
    kure((p[0],p[1],p[2]+r*.4),r*.36,mat('#ffd24a',.5),alt=2)
def cali(c,r,n=70,renk=('#4f9e3a','#6cbb48','#3f8a35'),kok=1):
    kure(c,[r[0]*.86,r[1]*.86,r[2]*.86],mat(renk[2]),alt=2)
    for i in range(n):
        z=1-(i+.5)/n*(1.55 if kok else 2);a=i*2.39996;q=math.sqrt(max(0,1-z*z));d=Vector((cos(a)*q,sin(a)*q,z));p=Vector(c)+Vector((d.x*r[0],d.y*r[1],d.z*r[2]))*random.uniform(.88,1.02);s=(r[0]+r[1])/2*random.uniform(.24,.34)
        o=kure(p,(s,s*.78,s*.42),mat(random.choice(renk),.55,.12,.6),alt=2);o.matrix_world=Matrix.Translation(p)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Euler((random.uniform(-.5,.5),random.uniform(-.5,.5),random.uniform(0,6))).to_matrix().to_4x4()@Matrix.Diagonal((s,s*.72,s*.36,1))
BEY='#fff7ea';AHS='#a06a3a'
def pencere(x,z,g,h,yuz,renk='#1f8f96',kepenk=True,cicekli=True):
    """yuz 'y': y=0 duvarı (−Y'ye bakar), 'x': x=0 duvarı (+X'e bakar)"""
    def K(u0,u1,w0,w1,d0,d1,m,pah=.05):
        return kutu((u0,-d0,w0),(u1,-d1,w1),m,pah) if yuz=='y' else kutu((d0,u0,w0),(d1,u1,w1),m,pah)
    K(x-g/2,x+g/2,z,z+h,-.1,.06,mat('#8fd3ea',.12,.06,parla=.9),.02);b=mat(BEY,.5,.04)
    for u in(x-g/2,x+g/2):K(u-.13,u+.13,z-.13,z+h+.13,0,.24,b)
    for w in(z,z+h):K(x-g/2-.13,x+g/2+.13,w-.13,w+.13,0,.24,b)
    K(x-.06,x+.06,z,z+h,0,.16,b,.03);K(x-g/2,x+g/2,z+h*.55-.06,z+h*.55+.06,0,.16,b,.03)
    if kepenk:
        for q in(-1,1):
            u=x+q*(g/2+.5);K(u-.34,u+.34,z-.1,z+h+.1,0,.16,mat(renk,.5,.06))
            for i in range(5):K(u-.24,u+.24,z+.1+i*h/5,z+.1+i*h/5+h/5-.12,.1,.24,mat(renk,.45,.08),.04)
    if cicekli:
        K(x-g/2-.2,x+g/2+.2,z-.62,z-.16,.05,.62,mat('#b87a45',.7,.12));P=lambda u,w,d:(u,-d,w) if yuz=='y' else (d,u,w)
        for i in range(9):kure(P(x-g/2+i*g/8,z-.12+random.uniform(-.04,.08),random.uniform(.25,.5)),.22,mat('#56a53f'),alt=2)
        for i in range(6):cicek(P(x-g/2+.05+i*g/5.2,z+.1+random.uniform(-.05,.12),random.uniform(.34,.58)),.24,random.choice(['#ef4d63','#ff8fa8','#ff6f86']))
def kiremit(x0,x1,ey,ez,ry,rz,sat,sut,renk):
    d=Vector((0,ry-ey,rz-ez));u=d.length;aci=math.atan2(d.z,d.y);ad=u/sat;g=(x1-x0)/sut
    for i in range(sat):
        for j in range(-1 if i%2 else 0,sut):
            a=max(x0,x0+(j+(.5 if i%2 else 0))*g);b=min(x1,x0+(j+1+(.5 if i%2 else 0))*g)
            if b-a<.15:continue
            t=(i+.5)*ad;c=Vector(((a+b)/2,ey+cos(aci)*t,ez+sin(aci)*t));n=Vector((0,-sin(aci),cos(aci)));c+=n*.16
            s=((b-a)/2-.025,ad*.64,.11);kutu(c-Vector(s),c+Vector(s),mat(random.choice(renk),.6,.12,.8,kab=.15),.09,Euler((aci-.07+random.uniform(-.012,.012),0,random.uniform(-.01,.01))))
def tas(c,r,m):
    o=kure(c,r,m,Euler((0,0,random.uniform(0,3))),2);return o
def temelTas(L,W,h=.75):
    R=['#c9bca6','#b8ab95','#d6cab4','#a99d8a']
    kutu((-L-.02,.02,0),(.02,W-.02,h),mat('#a89b86'),.05)
    x=-L-.05
    while x<.05:
        g=min(random.uniform(.8,1.4),.12-x)
        if g>.3:kutu((x+.03,-.16,.02),(x+g-.03,.2,h+random.uniform(-.03,.05)),mat(random.choice(R),.8,.14,kab=.3),.13)
        x+=g
    y=-.1
    while y<W:
        g=min(random.uniform(.8,1.4),W+.1-y)
        if g>.3:kutu((-.2,y+.03,.02),(.16,y+g-.03,h+random.uniform(-.03,.05)),mat(random.choice(R),.8,.14,kab=.3),.13)
        y+=g
Z=Vector((0,0,1));ON=Vector((1,-1,0)).normalized();YAN=Vector((1,1,0)).normalized()
def P(a,b,c):
    """ekrana göre nokta: a sağa, b öne (kameraya), c yukarı"""
    return YAN*a+ON*b+Z*c
def yonM(aci=0):
    """yerel x: sağ, y: arka, z: yukarı; aci dikey eksende döndürür"""
    return Matrix((YAN,-ON,Z)).transposed()@Matrix.Rotation(aci,3,'Z')
def kutuP(c,h,m,pah=.06,aci=0,ek=None):
    R=yonM(aci)
    if ek:R=R@Euler(ek).to_matrix()
    c=Vector(c);h=Vector(h);return kutu(c-h,c+h,m,pah,R.to_euler())
def kureP(c,r,m,aci=0,ek=None,alt=3):
    R=yonM(aci)
    if ek:R=R@Euler(ek).to_matrix()
    return kure(c,r,m,R.to_euler(),alt)
def halka(c,R,r,m,M=None,n=36,b=0,s=2*pi):
    """c merkezli çember boru; M'nin xy düzleminde"""
    M=M or Matrix.Identity(3);cu=bpy.data.curves.new('h','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=4;tam=abs(s-2*pi)<.01;sp=cu.splines.new('POLY');sp.points.add(n-1);sp.use_cyclic_u=tam;cu.use_fill_caps=True
    for i,p in enumerate(sp.points):
        a=b+s*i/(n if tam else n-1);p.co=(*(Vector(c)+M@Vector((cos(a)*R,sin(a)*R,0))),1)
    sp.use_smooth=True;cu.materials.append(m);o=bpy.data.objects.new('h',cu);S.collection.objects.link(o);return o
def torna(L,m,c=(0,0,0),n=48,M=None,yivli=0):
    """profil [(yarıçap,z)] dikey eksende döner; yivli>0 ise çevresi dilimli olur"""
    M=M or Matrix.Identity(3);v=[];f=[]
    for r,z in L:
        for j in range(n):
            a=2*pi*j/n;q=r*(1-yivli*(.5+.5*cos(a*yivliN[0]))**3) if yivli else r;v.append(Vector(c)+M@Vector((cos(a)*q,sin(a)*q,z)))
    for i in range(len(L)-1):
        for j in range(n):f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    f.append(tuple(range(n-1,-1,-1)));f.append(tuple((len(L)-1)*n+j for j in range(n)))
    me=bpy.data.meshes.new('t');me.from_pydata(v,[],f);me.update()
    for p in me.polygons:p.use_smooth=True
    o=koy(me,Matrix(),m);e=o.modifiers.new('e','EDGE_SPLIT');e.split_angle=radians(42);return o
yivliN=[10]
def onden(n0,yuz,c=(0,0,0)):
    """n0'dan sonra eklenenleri c'nin çevresinde döndürür: 'y' ya da 'x' duvarı tam karşıdan görünür"""
    c=Vector(c);kaydir(n0,Matrix.Translation(c)@Matrix.Rotation(pi/4 if yuz=='y' else -pi/4,4,'Z')@Matrix.Translation(-c))
def kaydir(n0,v):
    """n0'dan sonra eklenen her şeyi taşır"""
    bpy.context.view_layer.update();M=v if isinstance(v,Matrix) else Matrix.Translation(v)
    for o in list(S.objects)[n0:]:o.matrix_world=M@o.matrix_world
def yer(r=9.0):
    """binanın altındaki kare toprak"""
    e=KAR[1];KAR[1]=0;kutuP(P(0,0,-.08),(8.3,9.5,.13),mat('#b5874e',.95,.1,.7,kab=.4),.1);kutuP(P(0,0,-.05),(8.05,9.05,.15),mat('#caa068',.95,.12,.7,kab=.4),.1)
    for i in range(22):
        t=random.uniform(-1,1);p=[P(t*8.2,-9.4,0),P(8.2,t*9.4,0),P(t*8.2,9.4,0),P(-8.2,t*9.4,0)][i%4]
        for q in range(4):cubuk(p+Vector((random.uniform(-.2,.2),random.uniform(-.2,.2),0)),p+Vector((random.uniform(-.5,.5),random.uniform(-.5,.5),random.uniform(.7,1.2))),.09,mat(random.choice(['#4f9e3a','#6cbb48'])))
    for i in range(16):
        a=random.uniform(0,6.28);q=random.uniform(5,r-.6);tas((cos(a)*q,sin(a)*q,.16),(random.uniform(.12,.25),random.uniform(.12,.2),.1),mat(random.choice(['#d2ab76','#9c7443']),.9))
    KAR[1]=e
def kapi(r,g,h,renk,cerceve='#fff7ea',z=.4,a=0):
    """yuvarlak binanın önünde kemerli kapı; r: ön yüzün uzaklığı, a: yana açı"""
    M=Matrix.Rotation(a,4,'Z');n0=len(S.objects);k=mat(cerceve,.5,.05);n=9
    def kemer(w,hh,m,d0,d1):
        p=[(-w,0),(w,0),(w,hh-w)]+[(cos(pi*i/12)*w,hh-w+sin(pi*i/12)*w) for i in range(1,12)]+[(-w,hh-w)]
        v=[YAN*x+ON*(r+d)+Z*(z+y) for d in(d0,d1) for x,y in p];q=len(p);me=bpy.data.meshes.new('k');me.from_pydata(v,[],[tuple(range(q)),tuple(range(2*q-1,q-1,-1))]+[(i,i+q,(i+1)%q+q,(i+1)%q) for i in range(q)]);me.update();import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();koy(me,Matrix(),m,.07)
    kemer(g+.32,h+.32,k,-.8,.22);kemer(g,h,mat(renk,.5,.07),-.7,.34)
    for i in(-1,1):kutuP(P(i*g*.33,r+.35,z+h*.42),(.05,.05,h*.36),mat(renk,.6,.1),.03)
    kure(P(g*.55,r+.5,z+h*.42),.17,mat('#ffc83d',.25,0,parla=.9));kaydir(n0,M)
def yuvPen(c,r,cam='#ffe9a0',cerceve='#fff7ea',yon=None,isik=.25):
    """yuvarlak pencere; yon: baktığı yön"""
    y=Vector(yon or ON).normalized();M=y.to_track_quat('Z','Y').to_matrix();c=Vector(c);b=mat(cerceve,.5,.04)
    silindir(c-y*.4,c+y*.08,r,mat(cam,.25,.05,isik=isik));halka(c+y*.08,r,.17,b,M)
    for v in(M@Vector((1,0,0)),M@Vector((0,1,0))):cubuk(c+y*.1-v*r,c+y*.1+v*r,.075,b)
def nisan(c,r,yon):
    y=Vector(yon).normalized();c=Vector(c);silindir(c-y*.5,c+y*.12,r,mat('#fff3dc',.6,.03));halka(c+y*.12,r,.16,mat('#a06a3a',.6,.08),y.to_track_quat('Z','Y').to_matrix());return c+y*.2
def model(ad,w,h,ox,oy,ol=1,ek=None,kar=0):
    """oyundaki ad, resim boyu, tutma noktası; ek: çizim ile oyun arasındaki tutma farkı"""
    if not ad.startswith('ic'):w+=60;h+=20;ox+=14;oy+=8 # gölgeler kesilmesin; boş kenarı paketle.py atar
    def k(f):T[ad]=(f,w,h,ox,oy,ol,ek or (0,0),kar);return f
    return k
def kur(ad0,CIK,ORN):
    ad=ad0.rstrip('+');KAR[0]=ad0.endswith('+');KAR[1]=1;ZEMIN[0]=1
    bpy.ops.wm.read_factory_settings(use_empty=True);_m.clear();_ms.clear();random.seed(ad.rstrip('0123456789'))
    f,w,h,ox,oy,ol,_,_=T[ad];f();S=bpy.context.scene
    me=bpy.data.meshes.new('z');me.from_pydata([(-99,-99,0),(99,-99,0),(99,99,0),(-99,99,0)],[],[(0,1,2,3)]);z=bpy.data.objects.new('z',me);S.collection.objects.link(z);z.is_shadow_catcher=True;z.hide_render=not ZEMIN[0]
    S.render.engine='CYCLES';C=S.cycles;C.samples=ORN;C.use_denoising=True;C.max_bounces=5
    pr=bpy.context.preferences.addons['cycles'].preferences
    for t in('OPTIX','CUDA'):
        try:
            pr.compute_device_type=t;pr.get_devices();v=[d for d in pr.devices if d.type==t]
            if v:
                for d in pr.devices:d.use=d.type==t
                C.device='GPU';C.denoiser='OPTIX' if t=='OPTIX' else 'OPENIMAGEDENOISE';break
        except Exception as e:print('cihaz',t,e)
    S.view_settings.view_transform='Standard';S.view_settings.look='None';S.view_settings.exposure=0;S.render.film_transparent=True
    S.render.resolution_x=w*KAT;S.render.resolution_y=h*KAT;S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA'
    W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;bg=W.node_tree.nodes['Background'];bg.inputs[0].default_value=(.62,.80,1,1);bg.inputs[1].default_value=.62
    g=bpy.data.lights.new('g','SUN');g.energy=3.6;g.angle=radians(6);g.color=(1,.90,.72);o=bpy.data.objects.new('g',g);S.collection.objects.link(o);d=Vector((-.5,-1.15,2.5));o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    # arkadan vuran ikinci ışık kenarları parlatır, gölge düşürmez
    g=bpy.data.lights.new('g2','SUN');g.energy=.8;g.specular_factor=.15;g.angle=radians(25);g.color=(.80,.90,1);g.use_shadow=False;o=bpy.data.objects.new('g2',g);S.collection.objects.link(o);o.rotation_euler=Vector((-1.6,.9,1.5)).to_track_quat('Z','Y').to_euler()
    k=bpy.data.cameras.new('k');k.type='ORTHO';k.ortho_scale=max(w,h)/10/ol;k.clip_end=500;o=bpy.data.objects.new('k',k);S.collection.objects.link(o);e=Euler((radians(60),0,radians(45)));o.rotation_euler=e;M=e.to_matrix();o.location=M@Vector(((w/2-ox)/10/ol,(oy-h/2)/10/ol,100));S.camera=o
    S.render.filepath=f'{CIK}/{ad0}.png';bpy.ops.render.render(write_still=True);golge(S.render.filepath)
def golge(p):
    # yalnız gölge olan pikseller: silik kenarı at, koyuluğu azalt
    import numpy as np
    i=bpy.data.images.load(p);i.alpha_mode='STRAIGHT';a=np.empty(len(i.pixels),dtype=np.float32);i.pixels.foreach_get(a);a=a.reshape(-1,4);g=(a[:,:3].max(1)<.12)&(a[:,3]<.93);a[g,3]=np.clip((a[g,3]-.07)/.93,0,1)*.62;a[g,:3]=(.07,.16,.12);i.pixels.foreach_set(a.ravel());i.filepath_raw=p;i.file_format='PNG';i.save()
