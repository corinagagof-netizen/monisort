from kit import *
import sys,random
from mathutils import Vector,Euler
DJ='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def put(o,m,bev=0,seg=3,sm=True):
    o.data.materials.clear();o.data.materials.append(m)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=seg;b.limit_method='ANGLE'
    if sm and hasattr(o.data,'polygons'):o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));w=o.modifiers.new('w','WEIGHTED_NORMAL') if bev else None
    return o
def cube(c,d,m,bev=.02,r=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.scale=d;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.location=c;o.rotation_euler=[math.radians(a) for a in r];return put(o,m,bev)
def cyl(c,r,h,m,bev=.01,n=48,r2=None,rt=(0,0,0)):
    bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r if r2 is None else r2,depth=h);o=bpy.context.object;o.location=c;o.rotation_euler=[math.radians(a) for a in rt];return put(o,m,bev)
def lathe(c,P,m,n=48):
    vs=[];fs=[]
    for r,z in P:vs+=[(r*math.cos(i/n*2*math.pi),r*math.sin(i/n*2*math.pi),z) for i in range(n)]
    for k in range(len(P)-1):fs+=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for i in range(n)]
    me=bpy.data.meshes.new('t');me.from_pydata(vs,[],fs);me.update();o=bpy.data.objects.new('t',me);bpy.context.collection.objects.link(o);o.location=c;put(o,m);s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=2;return o
def ball(c,r,m,sc=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=20,radius=r);o=bpy.context.object;o.location=c;o.scale=sc;return put(o,m)
def wire(P,r,m,cyc=False):
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=4;s=cu.splines.new('NURBS');s.points.add(len(P)-1)
    for q,p in zip(s.points,P):q.co=(*p,1)
    s.use_endpoint_u=not cyc;s.use_cyclic_u=cyc;s.order_u=3;o=bpy.data.objects.new('c',cu);bpy.context.collection.objects.link(o);cu.materials.append(m);return o
def texto(t,c,size,m,r=(90,0,0),ex=.02,font=DJ,bev=.004,al='CENTER'):
    bpy.ops.object.text_add();o=bpy.context.object;d=o.data;d.body=t;d.align_x=al;d.align_y='CENTER';d.size=size;d.extrude=ex;d.bevel_depth=bev;d.font=bpy.data.fonts.load(font,check_existing=True);o.location=c;o.rotation_euler=[math.radians(a) for a in r];d.materials.append(m);return o
EST={
 'clasico':dict(w='#7a1424',w2='#8f1b2d',wood='#5a2d18',wood2='#6f3a20',f1='#e9dcc3',f2='#4a1a1e',tela='#8f1426',met='#e8b23a',mr=.22,rug='#7c0f20',rug2='#e8b23a',luz='#ffd9a0',base='#3a1c10',mos='#5a2d18',top='#e9dcc3',hoja='#2f6b3a'),
 'neon':dict(w='#24163f',w2='#33205a',wood='#1b1630',wood2='#2a2248',f1='#3a3158',f2='#171226',tela='#c21f7a',met='#cfd6ee',mr=.12,rug='#1d1740',rug2='#ff3fa4',luz='#c8a8ff',base='#120e20',mos='#1f1938',top='#38e0ff',hoja='#1f7a6a'),
 'lujo':dict(w='#efe6d6',w2='#e2d5be',wood='#f3ede2',wood2='#d8c8a8',f1='#f6f1e7',f2='#1f3d33',tela='#17604a',met='#e3ac34',mr=.15,rug='#17604a',rug2='#e3ac34',luz='#fff0d0',base='#2a2622',mos='#f1ebdf',top='#1f3d33',hoja='#2f6b3a'),
 'ruina':dict(w='#5c4644',w2='#665050',wood='#4c3d33',wood2='#584739',f1='#8f8778',f2='#4d4440',tela='#6a5854',met='#7d6a48',mr=.6,rug='#5a4442',rug2='#7d6a48',luz='#b9c4d8',base='#2e2622',mos='#4c3d33',top='#8f8778',hoja='#6b5a34')}
def casco(e):
    q=EST[e];ru=e=='ruina';ne=e=='neon';lu=e=='lujo';rnd=random.Random(7);W=6.0;HT=3.7
    wall=mat('pared',q['w'],.8,bump=.12 if not ru else .5,bscale=30 if not ru else 9);wall2=mat('pared2',q['w2'],.8);wood=mat('madera',q['wood'],.42 if not ru else .9,coat=.25 if not ru else 0);wood2=mat('madera2',q['wood2'],.4 if not ru else .9,coat=.25 if not ru else 0)
    met=mat('metal',q['met'],q['mr'],metal=1);tela=mat('tela',q['tela'],.75,sheen=.8,bump=.15,bscale=60);f1=mat('s1',q['f1'],.18 if not ru else .85,coat=.4 if not ru else 0);f2=mat('s2',q['f2'],.18 if not ru else .85,coat=.4 if not ru else 0);iv=mat('marfil','#f3e8d0',.5)
    luz=mat('luz',q['luz'],.4,emit=9 if not ru else 0);mg=mat('mag','#ff3fa4',.3,emit=9);cy=mat('cian','#38e0ff',.3,emit=8);osc=mat('osc','#17110f',.9)
    # peana, suelo
    cube((W/2,W/2,-.20),(W+.34,W+.34,.30),mat('peana',q['base'],.45,coat=.3),.05);cube((W/2,W/2,-.045),(W,W,.03),osc,0)
    n=10;s=W/n
    for i in range(n):
        for j in range(n):
            if ru and rnd.random()<.07:continue
            t=(rnd.uniform(-3,3),rnd.uniform(-3,3),rnd.uniform(-4,4)) if ru and rnd.random()<.22 else (0,0,0);cube((s*(i+.5),s*(j+.5),-.02),(s*.985,s*.985,.05),f1 if (i+j)%2 else f2,.008,t)
    # paredes
    th=.16
    def pared(ax):
        def P(u,z,dep,du,dz,m,bev=.01):  # u a lo largo de la pared
            y=W+th/2-dep
            return cube((u,y,z) if ax=='y' else (y,u,z),(du,.05 if dep else th,dz) if ax=='y' else (.05 if dep else th,du,dz),m,bev)
        P(W/2+(th/2 if ax=='y' else 0),HT/2,0,W+(th if ax=='y' else 0),HT,wall)
        k=6
        for i in range(k):P(W/k*(i+.5),.62,.10,W/k*.90,.86,wood);P(W/k*(i+.5),.62,.125,W/k*.62,.52,wood2,.03)
        P(W/2,.12,.12,W,.24,wood,.02);P(W/2,1.12,.13,W,.09,met if not ru else wood,.02);P(W/2,HT-.10,.12,W,.20,wood if not lu else met,.03);P(W/2,HT-.27,.13,W,.05,met,.015)
        if ne:P(W/2,1.20,.15,W,.028,cy if ax=='y' else mg,.01);P(W/2,HT-.36,.15,W,.028,mg if ax=='y' else cy,.01)
        # papel pintado con palos de la baraja
        g=mat('dib',q['met'],.45,metal=.8 if not ru else 0,alpha=1);
        for r_ in range(4):
            for i in range(9):
                u=.36+i*.66+(r_%2)*.33;z=1.50+r_*.50
                if u>W-.2 or ru and rnd.random()<.45:continue
                x=texto('♠♥♣♦'[(i+r_)%4],(u,W-.004,z) if ax=='y' else (W-.004,u,z),.17,g,(90,0,0) if ax=='y' else (90,0,-90),.002,bev=0)
        if ru:
            for _ in range(5):
                u=rnd.uniform(.5,5.5);z=rnd.uniform(1.6,3.2);me=su(.05,*[ell((u+rnd.uniform(-.25,.25),W-.0,z+rnd.uniform(-.3,.3)) if ax=='y' else (W-.0,u+rnd.uniform(-.25,.25),z+rnd.uniform(-.3,.3)),(rnd.uniform(.1,.25),.012,rnd.uniform(.08,.3)) if ax=='y' else (.012,rnd.uniform(.1,.25),rnd.uniform(.08,.3))) for _ in range(4)]);c=(u,W,z) if ax=='y' else (W,u,z);mesh('des',me,A(c)-(.7,.7,.8),A(c)+(.7,.7,.8),.02,mat('yeso','#a59a86',.95,bump=.5,bscale=20))
    pared('y');pared('x')
    # puerta doble en la pared izquierda
    dx=1.75;y=W-.06
    cube((dx,y,1.42),(2.05,.16,2.84),met if not ru else wood,.03);
    for k in(-1,1):
        cube((dx+k*.46,y-.06,1.28),(.88,.12,2.44),wood2,.03)
        for z,h in((.62,.75),(1.75,1.15)):cube((dx+k*.46,y-.13,z),(.62,.03,h),wood if z<1 else mat('vid','#ffe2a8' if not ru else '#59616b',.12,coat=1,emit=1.5 if not ru else 0),.03)
        for zz in(1.55,1.95):cube((dx+k*.46,y-.15,zz),(.62,.02,.03),met,.005)
        cyl((dx+k*.10,y-.19,1.18),.028,.50,met)
    if ru:
        for a,z in((14,1.0),(-11,1.65),(8,2.2)):cube((dx,y-.24,z),(2.2,.05,.20),mat('tabla','#8a6a44',.9,bump=.4,bscale=14),.008,(0,a,0))
    my=2.35
    # llaves detrás y cuadro de la abuela
    cube((W-.10,my,2.25),(.12,2.1,.95),wood,.03)
    for i in range(6):
        for j in range(3):
            cube((W-.17,my-.86+i*.345,1.95+j*.30),(.03,.29,.24),osc,.01)
            if not ru or (i+j)%3==0:cyl((W-.20,my-.86+i*.345,1.97+j*.30),.035,.02,met,.004,rt=(0,90,0));cube((W-.20,my-.86+i*.345,1.91+j*.30),(.012,.02,.09),met,.003)
    # alfombra redonda
    if 1:
        rx,ry=2.35,2.75
        if ru:cyl((rx+.1,ry,.012),1.35,.02,tela,.004);cyl((4.55,.42,.14),.13,1.9,tela,.03,rt=(90,0,84))
        else:
            cyl((rx,ry,.02),1.62,.03,mat('alf2',q['rug2'],.9,sheen=.5),.01,96);cyl((rx,ry,.027),1.52,.03,mat('alf',q['rug'],.95,sheen=.8,bump=.4,bscale=70),.01,96);cyl((rx,ry,.032),1.12,.03,mat('alf2',q['rug2'],.9),.004,96);cyl((rx,ry,.036),1.08,.03,mat('alf3',q['rug'],.95,sheen=.8),.004,96)
            for i in range(12):
                an=i/12*2*math.pi;texto('♠♥♣♦'[i%4],(rx+math.cos(an)*1.32,ry+math.sin(an)*1.32,.046),.26,mat('alf2',q['rug2'],.9),(0,0,math.degrees(an)-90),.002,bev=0)
            if ne:wire([(rx+math.cos(i/40*2*math.pi)*1.62,ry+math.sin(i/40*2*math.pi)*1.62,.03) for i in range(40)],.022,mg,True)
def cascotes():
    q=EST['ruina'];rnd=random.Random(11);f1=mat('s1',q['f1'],.85)
    for _ in range(26):cube((rnd.uniform(.3,5.6),rnd.uniform(.3,5.5),.03),(rnd.uniform(.05,.16),rnd.uniform(.05,.14),.05),f1 if rnd.random()<.5 else mat('yeso','#a59a86',.95),.01,(rnd.uniform(-20,20),rnd.uniform(-20,20),rnd.uniform(0,90)))
def cajas():
    if 1:
        cx=mat('caja','#9a8064',.9,bump=.4,bscale=14)
        for c,d,r_ in(((.80,3.45,.32),(.64,.64,.64),12),((.72,2.72,.22),(.44,.44,.44),-18),((.83,3.47,.84),(.42,.42,.40),30)):cube(c,d,cx,.015,(0,0,r_));cube(c,(d[0]*1.02,d[1]*.16,d[2]*1.02),mat('cinta','#c2ab88',.8),.005,(0,0,r_))

def pieza(e,piezas):
    dx=1.75
    q=EST[e];ru=e=='ruina';ne=e=='neon';lu=e=='lujo';rnd=random.Random(7);W=6.0;HT=3.7
    wall=mat('pared',q['w'],.8,bump=.12 if not ru else .5,bscale=30 if not ru else 9);wall2=mat('pared2',q['w2'],.8);wood=mat('madera',q['wood'],.42 if not ru else .9,coat=.25 if not ru else 0);wood2=mat('madera2',q['wood2'],.4 if not ru else .9,coat=.25 if not ru else 0)
    met=mat('metal',q['met'],q['mr'],metal=1);tela=mat('tela',q['tela'],.75,sheen=.8,bump=.15,bscale=60);f1=mat('s1',q['f1'],.18 if not ru else .85,coat=.4 if not ru else 0);f2=mat('s2',q['f2'],.18 if not ru else .85,coat=.4 if not ru else 0);iv=mat('marfil','#f3e8d0',.5)
    luz=mat('luz',q['luz'],.4,emit=9 if not ru else 0);mg=mat('mag','#ff2f9c',.3,emit=2.6);cy=mat('cian','#22d4ff',.3,emit=2.4);osc=mat('osc','#17110f',.9)
    # cartel
    if 'cartel' in piezas:
        z=3.16
        if ru:
            texto('CASINO',(dx,W-.16,z),.46,mat('apag','#9a8a76',.7),(90,-4,0),.04,bev=.01)
        else:
            cube((dx,W-.13,z),(2.5,.10,.62),mat('fondo','#1c0a10' if not lu else '#17382d',.75),.05);cube((dx,W-.11,z),(2.62,.08,.74),met,.05);texto('CASINO',(dx,W-.22,z-.01),.44,mat('letr','#ff3fa4' if ne else '#ffd27a',.4,emit=1.5 if ne else .95),(90,0,0),.02,bev=.004).data.space_character=1.14
            for i in range(15):
                u=dx-1.24+i*2.48/14
                for zz in(z-.31,z+.31):ball((u,W-.20,zz),.030,cy if ne else luz)
            for i in range(1,4):
                for u in(dx-1.25,dx+1.25):ball((u,W-.20,z-.31+i*.155),.030,cy if ne else luz)
    # mostrador en la pared derecha
    if 'mostrador' in piezas:
        my=2.35;mx=4.55;L_=2.7;mw=mat('mos',q['mos'],.35 if not ru else .9,coat=.3 if not ru else 0);tp=mat('top',q['top'],.12 if not ru else .8,coat=.6 if not ru else 0)
        cube((mx,my,.52),(.72,L_,1.04),mw,.05);cube((mx-.02,my,1.10),(.92,L_+.18,.10),tp,.03);cube((mx,my,.07),(.80,L_+.08,.14),met if not ru else mw,.02)
        for i in range(4):
            u=my-L_/2+L_/4*(i+.5);cube((mx-.375,u,.56),(.03,L_/4*.80,.70),wood2,.03);cube((mx-.395,u,.56),(.02,L_/4*.84,.74),met,.02) if False else None;texto('♠♥♣♦'[i],(mx-.40,u,.57),.36,met,(90,0,-90),.012)
        if ne:cube((mx-.40,my,1.02),(.03,L_,.03),mg,.01)
        if not ru:
            lathe((mx-.05,my+.85,1.15),[(0,0),(.13,0),(.13,.02),(.05,.05),(.11,.09),(.12,.13),(.08,.18),(.02,.20),(0,.20)],met);ball((mx-.05,my+.85,1.37),.025,met)
            for i in range(5):chip((mx-.12,my-.75,1.17+i*.036),.12,.034,(0,0,1),['#c8232f','#1f4fa3','#e2a51d','#17181b','#1f8a52'][i])
            for i in range(3):chip((mx+.12,my-.52,1.17+i*.036),.12,.034,(0,0,1),['#7a3a94','#2fa5c4','#d9588f'][i])
            lathe((mx+.12,my+.25,1.15),[(0,0),(.12,0),(.12,.025),(.03,.05),(.022,.36),(.03,.38)],met);lathe((mx+.12,my+.25,1.44),[(.19,0),(.12,.20),(.07,.21)],mat('pant',q['tela'],.5,emit=1.2))
    # sofá
    if 'sofa' in piezas:
        sx,sy=4.45,5.28;tw=1.75
        if ru:
            st=su(.18,box((sx,sy,.36),(tw/2,.42,.34),.12),box((sx,sy+.28,.72),(tw/2,.16,.42),.12),mirror(lambda p:p[...,0]*0+9));nf=lambda p:st(p)+.018*np.sin(p[...,0]*17+p[...,2]*6)+.014*np.sin(p[...,0]*31-p[...,2]*13+p[...,1]*9);mesh('sab',nf,(3.2,4.5,-.02),(5.8,6,1.4),.03,mat('sabana','#c9c1b2',.95,bump=.3,bscale=16))
        else:
            cube((sx,sy,.34),(tw,.80,.22),tela,.09);cube((sx,sy+.30,.78),(tw+.12,.24,.80),tela,.11)
            for k in(-1,1):cube((sx+k*(tw/2+.08),sy-.02,.50),(.24,.84,.54),tela,.11)
            for k in(-1,1):cube((sx+k*tw/4,sy-.06,.50),(tw/2-.02,.70,.18),tela,.08)
            for i in range(5):
                for j in range(2):ball((sx-tw/2+tw/5*(i+.5),sy+.175,.80+j*.20),.022,met)
            for a in(-1,1):
                for b in(-1,1):cyl((sx+a*tw*.45,sy+b*.32,.11),.035,.22,met,r2=.055)
            cube((sx-.5,sy-.02,.70),(.36,.13,.34),mat('coj',q['rug2'],.7,sheen=.5),.06,(-18,8,0))
    # plantas
    if 'plantas' in piezas:
        def planta(x,y,s,seca):
            lathe((x,y,0),[(0,0),(.20*s,0),(.22*s,.03),(.17*s,.08),(.27*s,.34*s),(.29*s,.42*s),(.25*s,.42*s),(.23*s,.36*s),(0,.36*s)],met if not ru else mat('barro','#7a5a48',.9));hj=mat('hoja',q['hoja'],.45,sheen=.2,coat=.15);r2=random.Random(int(x*10))
            for k in range(11 if not seca else 6):
                an=k*2.4+r2.uniform(-.2,.2);ln=(1.05+.35*(k%3)/2)*s*(1 if not seca else .8);h0=.42*s;up=.75+.5*((k*7)%5)/5;P=[(x,y,h0)]
                for t in(.33,.66,1):P.append((x+math.cos(an)*ln*.62*t,y+math.sin(an)*ln*.62*t,h0+ln*(up*t*1.5-(1.05 if not seca else 1.75)*t*t)))
                C=bez(P,14);vs=[];fs=[]
                for i,c in enumerate(C):
                    u=i/(len(C)-1);w=.13*s*math.sin(math.pi*min(1,u*.92+.08))**.7*(1 if not seca else .5);sd=A((-math.sin(an),math.cos(an),0))
                    vs+=[tuple(c-sd*w+A((0,0,-w*.35))),tuple(c),tuple(c+sd*w+A((0,0,-w*.35)))]
                for i in range(len(C)-1):
                    for a in(0,1):fs.append((i*3+a,i*3+a+1,i*3+a+4,i*3+a+3))
                me=bpy.data.meshes.new('hoja');me.from_pydata([tuple(map(float,v)) for v in vs],[],fs);me.update();o=bpy.data.objects.new('hoja',me);bpy.context.collection.objects.link(o);put(o,hj);z=o.modifiers.new('g','SOLIDIFY');z.thickness=.012;z=o.modifiers.new('s','SUBSURF');z.levels=z.render_levels=1
        planta(5.45,4.20,.92,ru);planta(.42,5.45,1.0,ru);planta(3.12,5.52,.80,ru) if not ru else None
        if not ru:
            pts=[(.75,4.35),(.75,3.55)] and [(1.02,4.55),(1.02,5.40)],[(2.50,4.55),(2.50,5.40)]
            for a,b in pts:
                for x,y_ in(a,b):lathe((x,y_,0),[(0,0),(.15,0),(.15,.03),(.04,.06),(.028,.12),(.028,.86),(.05,.90),(.06,.95),(.03,1.0),(0,1.01)],met)
                wire([(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,.86-.26*4*t*(1-t)) for t in np.linspace(0,1,12)],.034,tela)
    # lámpara de araña
    if 'lampara' in piezas:
        lx,ly,lz=2.6,2.9,3.55;g=met;tilt=0
        if ne:
            for r_,z,m in((.85,lz-.45,mg),(.60,lz-.20,cy),(.36,lz+.02,mg)):wire([(lx+math.cos(i/32*2*math.pi)*r_,ly+math.sin(i/32*2*math.pi)*r_,z) for i in range(32)],.035,m,True)
            for i in range(3):
                an=i*2.09;wire([(lx+math.cos(an)*.85,ly+math.sin(an)*.85,lz-.45),(lx,ly,lz+.6)],.008,met)
        else:
            ob=set(bpy.data.objects);lathe((lx,ly,lz-.62),[(0,0),(.05,.02),(.10,.09),(.05,.16),(.03,.30),(.07,.36),(.03,.44),(.02,1.3)],g)
            for i in range(8):
                an=i/8*2*math.pi;c,s_=math.cos(an),math.sin(an);wire([(lx+c*r_,ly+s_*r_,lz+z) for r_,z in((.04,-.42),(.25,-.62),(.55,-.60),(.78,-.38),(.80,-.28))],.020,g)
                if ru and i in(2,5,6):continue
                cyl((lx+c*.80,ly+s_*.80,lz-.26),.075,.025,g);cyl((lx+c*.80,ly+s_*.80,lz-.16),.030,.17,iv);ball((lx+c*.80,ly+s_*.80,lz-.03),.055,luz if not ru else iv,(1,1,1.35))
            cr=mat('cristal','#fff4e0',.03,trans=.0,coat=1,metal=.35)
            if not ru:
                for ring,(r_,z,k) in enumerate(((.80,-.36,24),(.50,-.70,16),(.25,-.84,10))):
                    for i in range(k):
                        an=i/k*2*math.pi;ball((lx+math.cos(an)*r_,ly+math.sin(an)*r_,lz+z),.034,cr,(1,1,1.7))
            if ru:
                e_=bpy.data.objects.new('p',None);bpy.context.collection.objects.link(e_);e_.location=(lx,ly,lz+.7)
                for o in set(bpy.data.objects)-ob-{e_}:o.parent=e_;o.matrix_parent_inverse=e_.matrix_world.inverted() if False else __import__('mathutils').Matrix.Translation((-lx,-ly,-lz-.7))
                e_.rotation_euler=(math.radians(9),math.radians(-7),0)
CY=0
def luces(e):
    ru=e=='ruina';ne=e=='neon'
    if ru:light((-3,-1.5,6.5),(3,3,.3),2.2,760,'#c6d4ec');light((2.6,-4,3),(3,3,1),4,240,'#d9c8b4');light((1.75,5.2,2.6),(3.2,1.5,0),.5,90,'#ffd9a0');world('#59606e',1.0)
    elif ne:light((-3,-2.5,6.5),(3,3,.5),3,480,'#b9a0ff');light((4,-4,4),(3,3,1),4,190,'#ff8ad0');light((2.6,2.9,2.9),(2.6,2.9,0),1.0,70,'#d0b0ff');world('#2a2052',1.35)
    else:light((-3,-2.5,6.8),(3,3,.5),3,640,'#fff0dc');light((4,-5,4),(3,3,1),5,240,'#ffd9b8');light((2.6,2.9,2.8),(2.6,2.9,0),1.0,90,'#ffcf8a');world('#5a3a34' if e!='lujo' else '#6a6052',.9)
def trae(f,e,pos,giro,sin=()):
    # trae un personaje guardado, a escala de la sala
    with bpy.data.libraries.load(f) as(a,b):b.objects=list(a.objects)
    r=bpy.data.objects.new('r',None);bpy.context.collection.objects.link(r)
    for o in b.objects:
        if o is None or o.type in('LIGHT','CAMERA'):continue
        bpy.context.collection.objects.link(o)
        if o.parent is None:o.parent=r
    r.scale=(e,)*3;r.location=pos;r.rotation_euler=(0,0,math.radians(giro));return r
def camara():return cam((-9.2,-9.2,9.4+CY),(2.86,2.86,1.22+CY),50,ortho=9.06)