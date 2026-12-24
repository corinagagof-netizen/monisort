# Segundo acto de la Entrada: formas propias para neón y lujo, y seis piezas nuevas
import os
from sala2 import *
import sala2 as R2
D=os.path.dirname(os.path.abspath(__file__))+'/'
NUEVAS=('retrato','camita','mesa','musica','fuente','vitrina')
POS=dict(retrato=(3.55,5.92,2.17),camita=(3.42,.98,0),mesa=(.50,2.20,0),musica=(.42,4.32,0),fuente=(1.52,.52,0),vitrina=(5.74,.52,0))
def grupo(fn,pos,rz=0,s=1):
    b=set(bpy.data.objects);fn();e=bpy.data.objects.new('g',None);bpy.context.collection.objects.link(e)
    for o in set(bpy.data.objects)-b-{e}:
        if o.parent is None:o.parent=e
    e.location=pos;e.rotation_euler=(0,0,math.radians(rz));e.scale=(s,)*3;return e
def prisma(P,z0,z1,m,bev=.02,seg=3):
    n=len(P);vs=[(x,y,z0) for x,y in P]+[(x,y,z1) for x,y in P];ar=sum(P[i][0]*P[(i+1)%n][1]-P[(i+1)%n][0]*P[i][1] for i in range(n));fs=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    if ar<0:fs=[f[::-1] for f in fs]
    me=bpy.data.meshes.new('pr');me.from_pydata([tuple(map(float,v)) for v in vs],[],fs);me.update();o=bpy.data.objects.new('pr',me);bpy.context.collection.objects.link(o);return put(o,m,bev,seg)
def marco(w,d,z,rr=.02):
    q=[];C=[(-w,-d),(w,-d),(w,d),(-w,d)]
    for i in range(4):
        (a,b),(c,e)=C[i],C[(i+1)%4];l=math.hypot(c-a,e-b);k=rr/l;q+=[(a+(c-a)*k,b+(e-b)*k,z),(a+(c-a)*(1-k),b+(e-b)*(1-k),z)]
    return q
def frontal(P,y0,y1,m,bev=.02): # polígono en x,z con grueso en y
    o=prisma([(x,z) for x,z in P],0,y1-y0,m,bev);o.rotation_euler=(math.radians(90),0,0);o.location=(0,y1,0);return o
def malla(name,f,lo,hi,h,m):return mesh(name,f,lo,hi,h,m)
def marmol(n,c,v,rough=.14):
    m=mat(n,c,rough,coat=.6);nt=m.node_tree;b=nt.nodes['Principled BSDF'];co=nt.nodes.new('ShaderNodeTexCoord');t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=2.2;t.inputs['Detail'].default_value=8;t.inputs['Distortion'].default_value=2.4
    r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.46;e[0].color=(*srgb(c),1);e[1].position=.56;e[1].color=(*srgb(c),1);k=e.new(.51);k.color=(*srgb(v),1);nt.links.new(co.outputs['Object'],t.inputs['Vector']);nt.links.new(t.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Base Color']);return m
def MT(e):
    q=EST[e];ne=e=='neon'
    return dict(met=mat('metal',q['met'],q['mr'],metal=1),tela=mat('tela',q['tela'],.75,sheen=.8,bump=.15,bscale=60),wood=mat('madera',q['wood'],.42,coat=.25),wood2=mat('madera2',q['wood2'],.4,coat=.25),luz=mat('luz',q['luz'],.4,emit=9),mg=mat('mag','#ff2f9c',.3,emit=2.6),cy=mat('cian','#22d4ff',.3,emit=2.4),am=mat('amar','#ffc83a',.3,emit=2.2),ve=mat('verd','#2dff8a',.3,emit=1.7),osc=mat('osc','#17110f',.9),neg=mat('neg','#17122a',.22,coat=.7),oro=mat('oro','#e8b23a',.22,metal=1),mar=marmol('marm','#f4efe6','#b9b0a4'),mve=marmol('marv','#1f4a3b','#7fa08c'),iv=mat('marfil','#f3e8d0',.5),cri=mat('cristal','#eef8fa',.03,coat=1,alpha=.30),dia=mat('diam','#fff6e6',.03,coat=1,metal=.35),hoja=mat('hoja','#2f6b3a',.6,sheen=.4,bump=.9,bscale=34),glow=mat('glow','#fff0c8',.4,emit=2.0))
def cilz(a,b,r,m,n=24): # cilindro entre dos puntos
    a=Vector(a);b=Vector(b);bpy.ops.mesh.primitive_cylinder_add(vertices=n,radius=r,depth=(b-a).length);o=bpy.context.object;o.location=(a+b)/2;o.rotation_mode='QUATERNION';o.rotation_quaternion=(b-a).to_track_quat('Z','Y');return put(o,m)
def corona(c,r,m,joya,h=.16,n=7):
    x,y,z=c;cyl((x,y,z),r,.05,m,.01,48)
    for i in range(n):
        a=i/n*2*math.pi+.3;p=(x+math.cos(a)*r*.96,y+math.sin(a)*r*.96);cyl((p[0],p[1],z+h*.45),r*.20,h*.85,m,.004,4,r2=.006);ball((p[0],p[1],z+h*.95),r*.10,joya)
def ficha_oro(c,r,m,m2,eje='y',s=1):
    rt=(90,0,0) if eje=='y' else (0,0,0);cyl(c,r,r*.24,m,.01,48,rt=rt);d=(0,-r*.13,0) if eje=='y' else (0,0,r*.13);cyl(tuple(A(c)+A(d)),r*.74,.012,m2,.003,48,rt=rt);texto('♠',tuple(A(c)+A(d)*1.35),r*1.75,m,(90,0,0) if eje=='y' else (0,0,0),.006,bev=.003)
def bezx(P,n=40):return [tuple(p) for p in bez(P,n)]
# ---------------- formas nuevas para lo que ya había
def mostrador(e):
    M=MT(e);my=2.35;mx=4.55
    if e=='neon':
        # barra curva de discoteca, con bandas de luz
        n=40;L_=2.86
        def plan(off,ov=0):
            f=[]
            for i in range(n+1):
                t=i/n;y=my-L_/2-ov+(L_+2*ov)*t;f.append((4.17-.42*math.sin(math.pi*t)-off,y))
            k=[(4.98+ov,my+L_/2+ov-.0),(4.98+ov,my-L_/2-ov)];return f+k
        prisma(plan(0),.0,1.02,M['neg'],.03);prisma(plan(.05,.03),0,.12,M['met'],.02);prisma(plan(.13,.10),1.04,1.13,mat('tapa','#241a52',.06,coat=1),.02)
        for z,m,o in((.30,M['cy'],.02),(.54,M['mg'],.02),(.78,M['cy'],.02),(1.085,M['mg'],.145)):wire([(x,y,z) for x,y in plan(o,.10 if z>1 else 0)[:n+1]],.024 if z<1 else .017,m)
        for i in range(9): # costillas verticales
            t=(i+.5)/9;y=my-L_/2+L_*t;x=4.17-.42*math.sin(math.pi*t)-.012;cube((x,y,.54),(.03,.035,.80),M['met'],.008)
        # martini de neón, campana y fichas
        x0,y0=4.35,my+.35;z0=1.13;cyl((x0,y0,z0+.02),.17,.03,M['met'],.005);wire([(x0,y0,z0+.03),(x0,y0,z0+.30)],.014,M['mg']);d=.707
        for s in(1,-1):wire([(x0,y0,z0+.30),(x0+s*.18*d,y0-s*.18*d,z0+.52)],.014,M['mg'])
        wire([(x0+.18*d,y0-.18*d,z0+.52),(x0-.18*d,y0+.18*d,z0+.52)],.014,M['mg']);ball((x0-.04,y0+.04,z0+.47),.045,M['ve'])
        lathe((4.36,my+1.00,1.14),[(0,0),(.13,0),(.13,.02),(.05,.05),(.11,.09),(.12,.13),(.08,.18),(.02,.20),(0,.20)],M['met'])
        for i in range(5):chip((4.30,my-.80,1.15+i*.036),.12,.034,(0,0,1),['#ff3fa4','#38e0ff','#7a3aff','#17181b','#ffc83a'][i])
        for i in range(3):chip((4.56,my-.62,1.15+i*.036),.12,.034,(0,0,1),['#38e0ff','#ff3fa4','#7a3aff'][i])
    else:
        # mostrador de mármol con columnas y dos pilares
        L_=2.7;cube((mx+.05,my,.55),(.52,L_-.5,1.02),M['mve'],.02);cube((mx,my,.07),(.86,L_+.10,.14),M['mar'],.03);cube((mx,my,.16),(.80,L_+.04,.05),M['oro'],.012)
        for i in range(5):
            y=my-.95+i*.475;x=mx-.30;lathe((x,y,.18),[(0,0),(.105,0),(.105,.04),(.075,.07),(.070,.12),(.062,.66),(.075,.70),(.105,.74),(.105,.78),(0,.78)],M['mar']);cyl((x,y,.245),.085,.022,M['oro'],.004);cyl((x,y,.90),.088,.022,M['oro'],.004)
        cube((mx-.02,my,1.03),(.86,L_-.30,.10),M['oro'],.02);cube((mx-.04,my,1.12),(.98,L_-.20,.10),M['mar'],.03)
        for s in(1,-1):
            y=my+s*(L_/2-.06);cube((mx,y,.62),(.84,.40,1.10),M['mar'],.03);cube((mx,y,1.21),(.94,.50,.10),M['oro'],.02);cube((mx,y,1.29),(.86,.42,.07),M['mar'],.02);cube((mx-.425,y,.62),(.02,.24,.72),M['mve'],.01);texto('♠' if s>0 else '♦',(mx-.44,y,.63),.34,M['oro'],(90,0,-90),.012)
        ball((mx,my-L_/2+.06,1.50),.17,M['oro']);cyl((mx,my-L_/2+.06,1.34),.09,.05,M['oro'],.01) # globo dorado
        y=my+L_/2-.06;lathe((mx,y,1.32),[(0,0),(.10,0),(.10,.02),(.04,.06),(.13,.18),(.15,.28),(.11,.34),(.13,.36),(0,.36)],M['oro'])
        rn=random.Random(3)
        for i in range(16):
            a=i*2.4;r=.05+.14*(i/16)**.5;ball((mx+math.cos(a)*r,y+math.sin(a)*r,1.76+.10*(1-i/16)+rn.uniform(-.02,.02)),.062,mat('rosa',('#f4ede2','#e9b9b0','#f4ede2')[i%3],.6,sheen=.5))
        lathe((mx-.10,my+.62,1.17),[(0,0),(.13,0),(.13,.02),(.05,.05),(.11,.09),(.12,.13),(.08,.18),(.02,.20),(0,.20)],M['oro'])
        lathe((mx+.08,my+.12,1.17),[(0,0),(.12,0),(.12,.025),(.03,.05),(.022,.30),(.03,.32)],M['oro']);cube((mx+.02,my+.12,1.52),(.17,.40,.11),mat('pant2','#1f7a55',.25,coat=.8,emit=.35),.05)
        for i in range(5):chip((mx-.12,my-.55,1.19+i*.036),.12,.034,(0,0,1),['#17604a','#e2a51d','#17181b','#c8232f','#17604a'][i])
        for i in range(3):chip((mx+.12,my-.36,1.19+i*.036),.12,.034,(0,0,1),['#e2a51d','#17604a','#17181b'][i])
def sofa(e):
    M=MT(e);sx,sy=4.45,5.28
    if e=='neon':
        ro=mat('labio','#e0207f',.20,coat=.9,sheen=.3)
        lab=lambda P,r:tube(P,r,44)
        inf=lab([(3.50,5.20,.52),(3.85,5.02,.40),(4.45,4.95,.35),(5.05,5.02,.40),(5.40,5.20,.52)],lambda t:.10+.22*math.sin(math.pi*min(1,max(0,t)))**.55)
        sup=lab([(3.42,5.30,.56),(3.74,5.50,.88),(4.10,5.54,1.10),(4.45,5.53,.96),(4.80,5.54,1.10),(5.16,5.50,.88),(5.48,5.30,.56)],lambda t:.09+.18*math.sin(math.pi*min(1,max(0,t)))**.6)
        rel=box((4.45,5.42,.62),(.66,.12,.24),.10);g=su(.05,sup,rel);malla('lab1',inf,(3.2,4.5,-.02),(5.7,5.7,.95),.022,ro);malla('lab2',g,(3.1,5.0,.2),(5.8,5.9,1.5),.022,ro)
        for a in(-1,1):
            for b in(4.98,5.42):cyl((sx+a*.55,b,.07),.045,.14,M['met'],r2=.03)
        wire([(3.75,4.92,.05),(4.1,4.78,.05),(4.45,4.74,.05),(4.8,4.78,.05),(5.15,4.92,.05)],.020,M['mg'])
    else:
        ta=mat('tapiz','#17604a',.6,sheen=.9,bump=.2,bscale=80);o=M['oro'];y=5.46
        # respaldo ovalado con marco dorado y capitoné
        bk=ell((sx,y,1.02),(.80,.15,.46));
        def cap_(p):
            d=bk(p);u=(p[...,0]-sx)/.27;v=(p[...,2]-1.02)/.21;return d+.018*(np.exp(-((((u+.5)%1)-.5)**2+(((v+.5)%1)-.5)**2)/.018))*(p[...,1]<y)
        malla('resp',cap_,(3.5,5.1,.4),(5.4,5.8,1.6),.020,ta)
        for i in range(-2,3):
            for j in(-1,0,1):
                X=sx+i*.27;Z=1.02+j*.21
                if ((X-sx)/.80)**2+((Z-1.02)/.46)**2<.66:ball((X,y-.15*math.sqrt(max(.05,1-((X-sx)/.80)**2-((Z-1.02)/.46)**2))+.012,Z),.022,o)
        wire([(sx+math.cos(i/36*2*math.pi)*.86,y-.02,1.02+math.sin(i/36*2*math.pi)*.52) for i in range(36)],.050,o,True)
        ball((sx,y-.05,1.60),.085,o,(1.5,.6,1));texto('♥',(sx,y-.12,1.64),.24,o,(90,0,0),.03,bev=.012)
        for s in(1,-1):ball((sx+s*.16,y-.04,1.585),.05,o,(1.6,.6,.8))
        cube((sx,5.22,.42),(1.78,.76,.11),o,.05);cube((sx,5.20,.53),(1.70,.72,.16),ta,.075)
        for s in(1,-1):
            wire(bezx([(sx+s*.80,5.46,.92),(sx+s*.96,5.30,.98),(sx+s*.98,5.02,.92),(sx+s*.93,4.90,.80),(sx+s*.88,4.96,.66),(sx+s*.86,4.92,.46)]),.036,o);ball((sx+s*.94,4.88,.80),.055,o);cube((sx+s*.95,5.18,.99),(.10,.30,.07),ta,.03)
            for yy in(4.92,5.50):wire(bezx([(sx+s*.80,yy,.40),(sx+s*.90,yy-.03,.26),(sx+s*.82,yy,.12),(sx+s*.88,yy-.03,.03)]),.034,o);ball((sx+s*.88,yy-.03,.035),.045,o)
        cyl((sx-.55,5.14,.68),.075,.46,M['oro'],.02,rt=(0,90,8)) if 0 else None
def lampara(e):
    if e=='neon':return R2.pieza('neon',('lampara',))
    # cascada de cristal en cinco pisos
    M=MT(e);lx,ly,lz=2.6,2.9,3.55;o=M['oro'];cr=M['dia'];cyl((lx,ly,lz+.42),.016,1.0,o,0);lathe((lx,ly,lz-.10),[(0,.10),(.10,.08),(.05,.02),(.03,0),(0,0)],o)
    gota=mat('gota','#fff3dc',.05,coat=1,metal=.2,emit=.55);lathe((lx,ly,lz-.62),[(0,0),(.05,.02),(.09,.10),(.04,.20),(.03,.42),(.06,.50),(.03,.60),(.03,.86),(.07,.93),(.02,1.0),(0,1.0)],o)
    T=[(.24,.30,.13,14),(.48,.09,.15,26),(.72,-.13,.17,38),(.50,-.36,.17,26),(.29,-.56,.16,16),(.11,-.73,.13,7)]
    for k,(r,z,l,n) in enumerate(T):
        for dz in(0,.05) if k<3 else (0,):wire([(lx+math.cos(i/40*2*math.pi)*r,ly+math.sin(i/40*2*math.pi)*r,lz+z+dz) for i in range(40)],.018,o,True)
        for i in range(4):a=i*math.pi/2+.4;wire([(lx,ly,lz+z+(.10 if k<3 else .06)),(lx+math.cos(a)*r*.55,ly+math.sin(a)*r*.55,lz+z+.07),(lx+math.cos(a)*r,ly+math.sin(a)*r,lz+z)],.011,o)
        for i in range(n):a=i/n*2*math.pi+k*.2;x,y=lx+math.cos(a)*r,ly+math.sin(a)*r;cyl((x,y,lz+z-.02-l/2),.011,l,gota,0,6,r2=.027);ball((x,y,lz+z-.02-l),.024,cr,(1,1,1.4))
        if k<3:
            m=(5,8,12)[k]
            for i in range(m):a=i/m*2*math.pi+k*.3;x,y=lx+math.cos(a)*r,ly+math.sin(a)*r;cyl((x,y,lz+z+.09),.020,.08,M['iv'],.003,16);ball((x,y,lz+z+.155),.030,M['luz'],(1,1,1.5))
    ball((lx,ly,lz-.90),.055,cr,(1,1,1.5))
def plantas(e):
    M=MT(e);sit=[(5.45,4.20,.92),(.42,5.45,1.0),(3.12,5.52,.80)];pts=[(1.02,4.55),(1.02,5.40)],[(2.50,4.55),(2.50,5.40)]
    if e=='neon':
        # cactus de tubo luminoso en macetas facetadas
        cu=mat('cactus','#14795a',.25,coat=.8)
        for x,y,s in sit:
            cyl((x,y,.17*s),.20*s,.34*s,M['neg'],.015,6,r2=.28*s);cyl((x,y,.35*s),.285*s,.03,M['met'],.005,6);wire([(x+math.sin(i/6*2*math.pi)*.300*s*(1 if 1 else 0)+math.cos(i/6*2*math.pi)*k*.0,y+math.cos(i/6*2*math.pi)*.300*s,.35*s) for i in range(6) for k in(1,)],.012,M['mg'],True)
            d=.707;br=[(0,0,.34,1.28)];cilz((x,y,.3*s),(x,y,1.22*s),.120*s,cu);ball((x,y,1.22*s),.120*s,cu)
            for sg,z0,z1,a in((1,.66,1.06,.27),(-1,.52,.86,.25)):
                P=[(x+sg*.05*s*d,y-sg*.05*s*d,z0*s),(x+sg*a*s*d*.8,y-sg*a*s*d*.8,z0*s),(x+sg*a*s*d,y-sg*a*s*d,(z0+.10)*s),(x+sg*a*s*d,y-sg*a*s*d,z1*s)];wire(P,.078*s,cu);ball(P[-1],.078*s,cu);wire([(p[0]-.062*s*(i>0)*d-.03*s,p[1]-.062*s*(i>0)*d-.03*s,p[2]) for i,p in enumerate(P)],.012,M['ve'])
            for k in(-.6,0,.6):ox=(-.707-.707*k)*.118*s/math.hypot(1,k*0+.0) if 0 else -math.cos(math.radians(45+k*50))*.122*s;oy=-math.sin(math.radians(45+k*50))*.122*s;wire([(x+ox,y+oy,.36*s),(x+ox,y+oy,1.22*s),(x+ox*.6,y+oy*.6,1.31*s),(x,y,1.345*s)],.012,M['ve'])
            for a in range(5):t=a*1.257;ball((x+math.cos(t)*.05*s,y+math.sin(t)*.05*s,1.37*s),.045*s,M['mg'])
        for a,b in pts:
            for x,y_ in(a,b):cyl((x,y_,.03),.13,.06,M['met'],.015);cyl((x,y_,.46),.042,.80,M['cy'],.01);cyl((x,y_,.88),.055,.05,M['met'],.01)
            for z in(.42,.70):wire([(a[0],a[1],z),(b[0],b[1],z)],.016,M['mg'])
    else:
        # boj recortado en copas de piedra, y balaustres con cordón
        def bola(c,r,sem):
            rn=random.Random(sem);bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=28,radius=r);o=bpy.context.object;o.location=c;me=o.data
            for v in me.vertices:v.co*=1+rn.uniform(-.055,.055)
            put(o,M['hoja'])
        for i,(x,y,s) in enumerate(sit):
            cube((x,y,.05*s),(.40*s,.40*s,.10*s),M['mar'],.015);lathe((x,y,.10*s),[(0,0),(.13*s,0),(.13*s,.03*s),(.05*s,.07*s),(.05*s,.11*s),(.20*s,.22*s),(.25*s,.33*s),(.28*s,.36*s),(.24*s,.36*s),(0,.34*s)],M['mar']);cyl((x,y,.43*s),.262*s,.022,M['oro'],.005)
            cyl((x,y,.80*s),.030*s,.9*s,M['wood2'] if 0 else mat('tronco','#6a4a2c',.8),0);bola((x,y,.68*s),.255*s,i+1);bola((x,y,1.06*s),.190*s,i+7);bola((x,y,1.35*s),.130*s,i+13);ball((x,y,1.51*s),.040*s,M['oro'])
        ve=mat('cordon','#17604a',.6,sheen=.8)
        for a,b in pts:
            for x,y_ in(a,b):cube((x,y_,.04),(.24,.24,.08),M['mar'],.01);lathe((x,y_,.08),[(0,0),(.09,0),(.09,.03),(.05,.07),(.085,.24),(.055,.44),(.04,.60),(.075,.66),(.075,.70),(0,.70)],M['mar']);ball((x,y_,.84),.075,M['oro'])
            P=[(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,.72-.22*4*t*(1-t)) for t in np.linspace(0,1,12)];wire(P,.036,ve);m=P[6];cyl((m[0],m[1],m[2]-.08),.035,.12,M['oro'],.005,r2=.018)
def cartel(e):
    M=MT(e);dx=1.75;W=6.0
    if e=='neon':
        # rótulo de tubo: letra corrida sobre una placa en cápsula y un disco con la copa
        LS='/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf';y=W-.24;zc=3.03;x0=dx-.40;hw=.52;R_=.34;cx=dx+.80;rc=.42;pl=mat('placa_n','#150f2c',.35,coat=.4)
        cap_=[(x0+hw+math.cos(t)*R_,zc+math.sin(t)*R_) for t in np.linspace(-math.pi/2,math.pi/2,20)]+[(x0-hw+math.cos(t)*R_,zc+math.sin(t)*R_) for t in np.linspace(math.pi/2,1.5*math.pi,20)]
        frontal(cap_,W-.16,W-.03,pl,.01);frontal([(cx+math.cos(i/48*2*math.pi)*rc,zc+.03+math.sin(i/48*2*math.pi)*rc) for i in range(48)],W-.19,W-.03,pl,.01)
        ne=mat('tubo','#ff3fa4',.3,emit=3.0);cy=mat('tubo2','#38e0ff',.3,emit=2.7);am=mat('tubo3','#ffd24a',.3,emit=2.4)
        wire([(x,W-.175,z) for x,z in cap_],.020,cy,True);wire([(cx+math.cos(i/40*2*math.pi)*(rc-.01),W-.205,zc+.03+math.sin(i/40*2*math.pi)*(rc-.01)) for i in range(40)],.022,am,True)
        t=texto('Casino',(x0-.02,W-.21,zc),.60,ne,(90,0,0),0,font=LS,bev=.017);t.data.fill_mode='NONE';t.data.bevel_resolution=3
        q=lambda *P:[(cx+x,y,zc+.03+z) for x,z in P]
        wire(q((-.22,.20),(-.215,.20),(.215,.20),(.22,.20),(.01,-.05),(-.01,-.05)),.018,ne,True);wire(q((0,-.05),(0,-.27)),.018,ne);wire(q((-.13,-.28),(.13,-.28)),.018,ne);wire([(cx-.03,y-.01,zc+.12),(cx+.13,y-.01,zc+.36)],.012,am);ball((cx-.03,y-.02,zc+.15),.048,M['ve'])
    else:
        # cartela ovalada esmeralda, letras doradas, corona y laureles
        o=mat('oro3','#f0bb42',.25,metal=1,emit=.14);ol=mat('oro5','#ffcf5a',.35,metal=.5,emit=.34);y=W-.20;zc=3.02;ve=mat('esmv','#0f4a38',.35,coat=.5)
        frontal([(dx+math.cos(i/64*2*math.pi)*1.10,zc+math.sin(i/64*2*math.pi)*.33) for i in range(64)],W-.20,W-.02,ve,.02);wire([(dx+math.cos(i/64*2*math.pi)*1.10,W-.20,zc+math.sin(i/64*2*math.pi)*.33) for i in range(64)],.040,o,True)
        LB='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf';t=texto('CASINO',(dx,W-.235,zc),.41,ol,(90,0,0),.022,font=LB if os.path.exists(LB) else DJ,bev=.008);t.data.space_character=1.13
        for i in range(22):a=i/22*2*math.pi;ball((dx+math.cos(a)*1.02,W-.215,zc+math.sin(a)*.265),.021,M['luz'])
        z=zc+.33;ball((dx,W-.17,z+.07),.17,mat('terc','#a3162c',.6,sheen=.8),(1.15,.5,.75));cube((dx,W-.18,z+.01),(.46,.16,.08),o,.02)
        for i,(x,h) in enumerate(((-.20,.15),(-.10,.11),(0,.20),(.10,.11),(.20,.15))):cyl((dx+x,W-.24,z+.05+h/2),.045,h,o,0,4,r2=.004);ball((dx+x,W-.24,z+.07+h),.028,mat('rubi','#c21f3a' if i%2==0 else '#e9dcc0',.1,coat=1))
        for s in(1,-1):
            C=bez([(dx+s*.12,y-.02,zc-.38),(dx+s*.55,y-.02,zc-.38),(dx+s*.98,y-.02,zc-.24),(dx+s*1.13,y-.02,zc-.02)],9);wire([tuple(q) for q in C],.012,o)
            for i,c in enumerate(C):
                for k in(1,-1):q=ball((c[0]+k*.03,y-.03,c[2]+k*.045),.052,o,(.95,.30,.38));q.rotation_euler=(0,math.radians(-s*(i*9)+k*s*-28),0)
# ---------------- piezas nuevas (el frente mira a -y)
def retrato(e):
    M=MT(e);o=M['oro']
    if e=='clasico':
        pic=mat('oleo','#ffffff',.38,coat=.25);nt=pic.node_tree;t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(D+'elena-oleo.png');nt.links.new(t.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
        n=64;a,b=.37,.47;vs=[(0,0,0)]+[(math.cos(i/n*2*math.pi)*a,0,math.sin(i/n*2*math.pi)*b) for i in range(n)];me=bpy.data.meshes.new('ov');me.from_pydata(vs,[],[(0,1+(i+1)%n,1+i) for i in range(n)]);uv=me.uv_layers.new()
        for l in me.loops:v=me.vertices[l.vertex_index].co;uv.data[l.index].uv=(.5+v.x/a*.46,.52+v.z/b*.46)
        ob=bpy.data.objects.new('ov',me);bpy.context.collection.objects.link(ob);me.materials.append(pic);ob.location=(0,-.05,0)
        for k,(dr,r,m) in enumerate(((.015,.028,o),(.075,.052,mat('oro4','#b9822a',.3,metal=1)),(.135,.026,o))):wire([(math.cos(i/40*2*math.pi)*(a+dr),-.05-.02*(k==1),math.sin(i/40*2*math.pi)*(b+dr)) for i in range(40)],r,m,True)
        for i in range(28):an=i/28*2*math.pi;ball((math.cos(an)*(a+.075),-.115,math.sin(an)*(b+.075)),.020,o)
        ball((0,-.08,b+.17),.07,o,(1.7,.5,.9));texto('♠',(0,-.12,b+.22),.24,o,(90,0,0),.02,bev=.01);cube((0,-.09,-b-.20),(.34,.03,.09),o,.012);texto('Elena',(0,-.11,-b-.20),.085,M['osc'],(90,0,0),.002,bev=0)
        cube((0,-.20,b+.34),(.40,.05,.05),o,.02);cube((0,-.215,b+.315),(.36,.03,.02),M['glow'],.004);wire([(0,0,b+.28),(0,-.12,b+.40),(0,-.20,b+.34)],.012,o)
    elif e=='neon':
        w,h=.47,.60;cube((0,-.02,0),(2*w,.06,2*h),M['neg'],.03)
        for k,(d,m) in enumerate(((.03,M['mg']),(.075,M['cy']))):wire([(x,-.06,z) for x,z in [(-w-d,-h),(-w-d,0),(-w-d,h-.02),(-w-d+.03,h+d),(0,h+d),(w+d-.03,h+d),(w+d,h-.02),(w+d,0),(w+d,-h+.02),(w+d-.03,-h-d),(0,-h-d),(-w-d+.03,-h-d)]],.017,m,True)
        lin=mat('lin','#ffe9f4',.3,emit=2.2);pel=mat('pel','#c9a8ff',.3,emit=2.4);lab=mat('lab','#ff3f6a',.3,emit=3);y=-.075;S=.78
        W_=lambda P,m,r=.012:wire([(x*S,y,z*S) for x,z in P],r,m)
        # cara, cuello y hombros
        W_([(-.27,.18),(-.27,.0),(-.22,-.18),(-.08,-.31),(0,-.33),(.08,-.31),(.22,-.18),(.27,.0),(.27,.16)],lin);W_([(-.08,-.31),(-.09,-.46),(-.22,-.53),(-.44,-.60)],lin);W_([(.08,-.31),(.09,-.46),(.22,-.53),(.44,-.60)],lin)
        # melena ondulada con raya al lado
        W_([(.10,.44),(-.14,.42),(-.34,.24),(-.40,.0),(-.33,-.16),(-.45,-.30),(-.36,-.46),(-.46,-.56)],pel,.015);W_([(.10,.44),(.30,.40),(.42,.20),(.36,.02),(.46,-.14),(.36,-.30),(.46,-.46),(.40,-.56)],pel,.015);W_([(.10,.44),(-.02,.30),(-.20,.22),(-.27,.06)],pel);W_([(.10,.44),(.22,.30),(.28,.12)],pel);W_([(.06,.56),(-.22,.50),(-.46,.28),(-.50,.02)],pel)
        for s in(1,-1):W_([(s*.04+0,.045),(s*.10,.085),(s*.17,.075),(s*.20,.05)],lin,.012);W_([(s*.05,.03),(s*.11,.005),(s*.18,.04)],lin,.007);ball((s*.115*S,y,.042*S),.022,M['cy']);W_([(s*.05,.145),(s*.12,.175),(s*.20,.14)],lin,.010);ball((s*.29*S,y,-.10*S),.028,M['cy'])
        W_([(.01,.0),(.035,-.09),(-.01,-.105)],lin,.008);W_([(-.09,-.18),(-.03,-.165),(0,-.175),(.03,-.165),(.09,-.18)],lab,.011);W_([(-.09,-.18),(0,-.225),(.09,-.18)],lab,.011)
        for i in range(7):t=i/6;ball(((-.11+.22*t)*S,y-.01,(-.42-.07*math.sin(math.pi*t))*S),.018,M['am'])
    else:
        # busto de mármol en una hornacina dorada con rayos
        cyl((0,.0,.02),.44,.05,mat('fondo','#17604a',.6,sheen=.4),.01,64,rt=(90,0,0));wire([(math.cos(i/40*2*math.pi)*.46,-.03,.02+math.sin(i/40*2*math.pi)*.46) for i in range(40)],.042,o,True)
        for i in range(20):an=i/20*2*math.pi;l=.14 if i%2 else .08;c=.52+l/2;q=cube((math.cos(an)*c,-.01,.02+math.sin(an)*c),(l,.035,.050),o,.008,(0,-math.degrees(an),0))
        cube((0,-.20,-.44),(.40,.36,.06),M['mar'],.015);lathe((0,-.20,-.655),[(0,0),(.03,.0),(.05,.05),(.16,.18),(.19,.19),(0,.19)],o)
        with bpy.data.libraries.load(D+'c-elena.blend') as(a,b):b.objects=[x for x in a.objects if x.split('.')[0] in('cara','pelo','vestido','hombros','perla','lu','ld','ojo','ceja','pest','raya')]
        r=bpy.data.objects.new('bus',None);bpy.context.collection.objects.link(r);mb=mat('marb','#e9e0d2',.38,coat=.3);mp=mat('marp','#b9a88f',.45,coat=.2);og=mat('ojob','#d2c7b4',.45);lb=mat('labm','#c79f8c',.45);cj=mat('cejm','#a08e74',.5)
        for q in b.objects:
            if q is None or q.type!='MESH':continue
            bpy.context.collection.objects.link(q);q.data=q.data.copy();q.data.materials.clear();q.data.materials.append({'perla':o,'pelo':mp,'ojo':og,'ceja':cj,'lu':lb,'ld':lb,'pest':cj,'raya':cj}.get(q.name.split('.')[0],mb));q.parent=r
            if q.name.split('.')[0] in('vestido','hombros'): # corta el busto por debajo del pecho
                v=np.empty(len(q.data.vertices)*3,np.float32);q.data.vertices.foreach_get('co',v);v=v.reshape(-1,3);lim=-1.36;k=v[:,2]<lim;v[k,2]=lim;v[k,0]*=.25;v[k,1]*=.25;ar=(np.abs(v[:,0])>.50);v[ar,0]=np.sign(v[ar,0])*.50;q.data.vertices.foreach_set('co',v.ravel());q.data.update()
        r.scale=(.36,)*3;r.location=(0,-.24,.15);r.rotation_euler=(math.radians(-14),0,math.radians(-40));lathe((0,-.22,-.41),[(0,0),(.12,0),(.12,.02),(.06,.05),(.07,.10),(0,.10)],M['mve'])
def camita(e):
    M=MT(e);o=M['oro']
    if e=='clasico':
        mi=mat('mimbre','#b98548',.75,bump=.6,bscale=30);mi2=mat('mimbre2','#9a6a35',.8,bump=.5,bscale=30)
        for k in range(7):
            r=.36+.012*k;z=.045+k*.046;wire([(math.cos(i/36*2*math.pi)*r*1.12,math.sin(i/36*2*math.pi)*r*.98,z+(.07*max(0,math.sin(i/36*2*math.pi))*k/6)+.010*math.sin(i*1.5*2+k*math.pi)) for i in range(36)],.031,mi if k%2 else mi2,True)
        wire([(math.cos(i/40*2*math.pi)*.45*1.12,math.sin(i/40*2*math.pi)*.45*.98,.37+.09*max(0,math.sin(i/40*2*math.pi))+.012*math.sin(i*math.pi)) for i in range(40)],.045,mi,True)
        ball((0,0,.22),.40,M['tela'],(1.08,.95,.42));ball((.02,-.02,.31),.24,mat('coj','#e8c987',.8,sheen=.5),(1.15,1,.35))
        hu=mat('hueso','#f6efe0',.5);cilz((-.13,-.10,.44),(.12,-.02,.45),.032,hu)
        for x,y in((-.15,-.13),(-.16,-.07),(.14,-.05),(.13,.02)):ball((x,y,.445),.044,hu)
        cube((0,-.475,.20),(.40,.03,.15),mat('placa','#7a1424',.4,coat=.4),.02);texto('LUKA',(0,-.495,.20),.12,o,(90,0,0),.006,bev=.002)
    elif e=='neon':
        # cápsula: media esfera abierta con aro de luz
        c=A((0,.02,.46));ou=ell(c,(.50,.46,.47));inn=ell(c+(0,-.05,.03),(.43,.41,.40));f=sub(.02,ou,inn);f=sub(.02,f,ell(c+(0,-.50,.10),(.36,.30,.34)))
        k1,k2=srgb('#e9e6ff'),srgb('#6a2ab8');mesh('capsula',f,(-.55,-.52,-.05),(.55,.55,1.0),.013,mat('caps2','#e9e6ff',.14,coat=.9,vcol=True),lambda v:mixc(np.tile(k1,(len(v),1)),k2,(inn(v)<.018)*1.0))
        P=[(c[0]+math.cos(i/36*2*math.pi)*.350,0,c[2]+.10+math.sin(i/36*2*math.pi)*.330) for i in range(36)];Q=[]
        for x,_,z in P:v=1-((x-c[0])/.50)**2-((z-c[2])/.47)**2;Q.append((x,c[1]-.46*math.sqrt(max(v,.02))-.008,z))
        wire(Q,.024,M['cy'],True);ball((0,-.10,.20),.33,mat('cojn','#ff3fa4',.7,sheen=.6),(1.05,1,.36));cyl((0,0,.03),.34,.06,M['met'],.015);wire([(math.cos(i/30*2*math.pi)*.37,math.sin(i/30*2*math.pi)*.37,.035) for i in range(30)],.018,M['mg'],True)
        texto('♥',(0,-.47,.10),.0001,M['mg']) if 0 else None;wire([(.0,.02,.93),(.0,.02,1.04)],.012,M['met']);ball((0,.02,1.07),.045,M['mg'])
        for s in(1,-1):cilz((s*.24,.06,.82),(s*.33,.06,1.04),.055,mat('caps','#e9e6ff',.12,coat=1));ball((s*.335,.06,1.05),.057,M['cy'])
    else:
        # cama con dosel en miniatura, en forma de tienda
        ve=mat('dosel','#17604a',.6,sheen=.9);w,d=.42,.34;zt=.74;cube((0,0,.13),(2*w,2*d,.10),o,.03);cube((0,0,.22),(2*w-.06,2*d-.06,.14),M['iv'],.06);cube((-.06,-.0,.285),(2*w-.24,2*d-.03,.07),ve,.03);cube((.27,.0,.33),(.18,.44,.11),mat('almo','#f6efe0',.7,sheen=.5),.05,(0,-18,0))
        for x in(-w,w):
            for y in(-d,d):lathe((x,y,0),[(0,0),(.040,0),(.045,.04),(.022,.09),(.030,.18),(.017,.28),(.017,zt-.06),(.030,zt-.02),(0,zt)],o);ball((x,y,zt+.03),.032,o)
        wire([(-w,-d,zt-.02),(-w*.98,-d,zt-.02),(w*.98,-d,zt-.02),(w,-d,zt-.02),(w,-d*.98,zt-.02),(w,d*.98,zt-.02),(w,d,zt-.02),(w*.98,d,zt-.02),(-w*.98,d,zt-.02),(-w,d,zt-.02),(-w,d*.98,zt-.02),(-w,-d*.98,zt-.02)],.018,o,True)
        n=56;K=9;vs=[];fs=[] # tela que cae de la corona al marco, con pliegues
        for k in range(K):
            t=k/(K-1);q=t**1.9
            for i in range(n):
                a=i/n*2*math.pi;ca,sa=math.cos(a),math.sin(a);R_=1/max(abs(ca)/w,abs(sa)/d);X,Y=ca*R_,sa*R_;r0=.07;pl=1+.05*t*math.cos(a*14);vs.append(((r0*ca*(1-q)+X*q)*pl,(r0*sa*(1-q)+Y*q)*pl,1.10-(1.10-zt)*t**.62-(.10*(.6+.4*math.cos(a*28)) if k==K-1 else 0)))
        for k in range(K-1):fs+=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for i in range(n)]
        me=bpy.data.meshes.new('tela');me.from_pydata(vs,[],fs);me.update();ob=bpy.data.objects.new('tela',me);bpy.context.collection.objects.link(ob);put(ob,ve);s=ob.modifiers.new('s','SUBSURF');s.levels=s.render_levels=2;s=ob.modifiers.new('g','SOLIDIFY');s.thickness=.014
        for x,y in((-w,-d),(w,-d),(-w,d),(w,d)):
            for k in range(2):wire(bezx([(x*(.99-.10*k),y,zt-.03),(x*(.96-.04*k),y,.52),(x*.98,y,.42),(x*(.96-.05*k),y,.24)]),.026,ve)
            cyl((x*.97,y,.43),.044,.035,o,.008)
        corona((0,0,1.10),.10,o,mat('rubi','#c21f3a',.1,coat=1),.11,6);cube((0,-d-.045,.135),(.32,.02,.09),M['mve'],.01);texto('LUKA',(0,-d-.06,.135),.09,o,(90,0,0),.005,bev=.002)
def mesa(e):
    # mesa en el centro y dos asientos a los lados (eje y de la sala)
    M=MT(e);o=M['oro'];d=.62
    def cartas(z):
        for i,(x,y,a) in enumerate(((-.10,-.05,20),(-.02,-.10,-5),(.06,-.13,-30))):cube((x,y,z+.006+i*.004),(.10,.145,.006),M['iv'],.002,(0,0,a));texto('♥♠♦'[i],(x,y,z+.012+i*.004),.09,mat('rj' if i!=1 else 'ng','#c2202c' if i!=1 else '#17181b',.5),(0,0,a),.001,bev=0)
        for i in range(4):chip((.14,.10,z+.02+i*.030),.062,.028,(0,0,1),['#c8232f','#1f4fa3','#1f8a52','#e2a51d'][i])
        for i in range(2):chip((.02,.16,z+.02+i*.030),.062,.028,(0,0,1),['#17181b','#c8232f'][i])
    if e=='clasico':
        lathe((0,0,0),[(0,0),(.20,0),(.20,.03),(.07,.08),(.05,.14),(.08,.28),(.045,.42),(.05,.62),(.14,.68),(0,.69)],M['wood']);cyl((0,0,.71),.36,.05,M['wood2'],.015,64);cyl((0,0,.735),.315,.012,mat('tapete','#1d6b4c',.95,sheen=.6),.003,64);wire([(math.cos(i/36*2*math.pi)*.325,math.sin(i/36*2*math.pi)*.325,.737) for i in range(36)],.010,o,True);cartas(.74)
        for s in(1,-1):
            def silla():
                w=M['wood'];cyl((0,0,.46),.21,.05,w,.015,48);cyl((0,0,.488),.175,.02,M['tela'],.008,48)
                for a in(45,135,225,315):r=math.radians(a);wire(bezx([(math.cos(r)*.15,math.sin(r)*.15,.45),(math.cos(r)*.18,math.sin(r)*.18,.22),(math.cos(r)*.23,math.sin(r)*.23,.0)],10),.020,w)
                wire([(math.cos(i/24*2*math.pi)*.165,math.sin(i/24*2*math.pi)*.165,.24) for i in range(24)],.012,w,True)
                wire(bezx([(-.18,.10,.46),(-.21,.20,.72),(-.17,.25,.98),(0,.27,1.06),(.17,.25,.98),(.21,.20,.72),(.18,.10,.46)]),.021,w);wire(bezx([(-.10,.14,.47),(-.12,.21,.70),(-.08,.245,.86),(0,.25,.90),(.08,.245,.86),(.12,.21,.70),(.10,.14,.47)]),.015,w)
            grupo(silla,(0,s*d,0),0 if s>0 else 180) if 0 else grupo(silla,(0,s*d,0),0 if s>0 else 180)
    elif e=='neon':
        # mesa reloj de arena y dos cubos de luz
        lathe((0,0,0),[(0,0),(.27,0),(.27,.03),(.10,.24),(.06,.35),(.10,.46),(.28,.68),(0,.69)],M['neg']);cyl((0,0,.71),.37,.035,mat('vidr','#2a1f66',.05,coat=1),.012,64)
        for r,z,m in((.375,.71,M['mg']),(.075,.35,M['cy']),(.275,.025,M['mg'])):wire([(math.cos(i/36*2*math.pi)*r,math.sin(i/36*2*math.pi)*r,z) for i in range(36)],.017,m,True)
        cartas(.732)
        for s,c_,b in((1,'#ff5fb4',M['mg']),(-1,'#5fe2ff',M['cy'])):
            def cubo():
                cube((0,0,.25),(.40,.40,.42),mat('cubo'+c_,c_,.25,emit=.85,coat=.6),.05);cube((0,0,.48),(.38,.38,.07),mat('asi','#f3f0ff',.5,sheen=.4),.03);cube((0,0,.025),(.34,.34,.05),M['met'],.01)
                for x in(-1,1):
                    for y in(-1,1):cyl((x*.20,y*.20,.25),.016,.42,M['met'],.003)
            grupo(cubo,(0,s*d,0),20*s)
    else:
        # mármol sobre tulipán dorado y dos butacas de terciopelo
        lathe((0,0,0),[(0,0),(.24,0),(.23,.03),(.10,.08),(.045,.20),(.04,.42),(.09,.58),(.20,.67),(0,.68)],o);cyl((0,0,.71),.38,.055,M['mar'],.022,64);wire([(math.cos(i/36*2*math.pi)*.38,math.sin(i/36*2*math.pi)*.38,.705) for i in range(36)],.012,o,True);cartas(.738)
        ta=mat('tercio','#17604a',.6,sheen=.95,bump=.15,bscale=80)
        for s in(1,-1):
            def butaca():
                f=lambda p:np.maximum(np.abs(np.sqrt(p[...,0]**2+(p[...,1]-.0)**2)-.245)-.040,np.maximum(np.maximum(p[...,2]-(.56+.34*np.clip((p[...,1]+.22)/.42,0,1)**1.3),.20-p[...,2]),-(p[...,1]+.12)))*.75-.018
                malla('tub',f,(-.36,-.36,.1),(.36,.36,1.0),.017,ta);cyl((0,-.02,.42),.235,.16,ta,.05,48);cyl((0,0,.215),.27,.05,o,.012,48)
                for a in(45,135,225,315):r=math.radians(a);cyl((math.cos(r)*.20,math.sin(r)*.20,.10),.013,.20,o,.002,r2=.026)
            grupo(butaca,(0,s*d,0),0 if s>0 else 180)
def musica(e):
    M=MT(e);o=M['oro']
    if e=='clasico':
        w,w2=M['wood'],M['wood2'];cube((0,0,.40),(.62,.46,.70),w,.02);cube((0,0,.775),(.70,.54,.05),w2,.015);cube((0,0,.05),(.68,.50,.07),w2,.015)
        for s in(1,-1):cube((s*.145,-.235,.40),(.25,.03,.56),w2,.02);ball((s*.04,-.265,.42),.018,o);texto('♠♥'[s>0],(s*.15,-.255,.41),.20,o,(90,0,0),.006,bev=.003)
        cube((0,.02,.875),(.46,.40,.15),w,.02);cube((0,.02,.80),(.50,.44,.03),w2,.01);cyl((0,0,.965),.19,.03,M['osc'],.005,64);cyl((0,0,.985),.175,.012,mat('disco','#141217',.18,coat=.8),.003,64);cyl((0,0,.993),.055,.008,mat('eti','#c2202c',.5),.001,48);cyl((0,0,1.0),.010,.03,o,0)
        # bocina: tubo curvo y campana abierta hacia delante
        P=bez([(.0,.20,.94),(.0,.26,1.16),(.0,.16,1.34),(-.04,-.02,1.42)],20);wire([tuple(p) for p in P],.026,o);dirx=A((-.12,-.86,.36));dirx/=L(dirx);h0=A((-.03,.02,1.40));br=mat('laton','#e0a838',.24,metal=1);f_=mat('dentro','#a8501f',.3,metal=.7)
        def camp():
            n=48;ps=[(.022,0),(.034,.10),(.055,.20),(.095,.30),(.165,.39),(.265,.45),(.345,.475)];vs=[];fs=[]
            for r,z in ps:vs+=[(r*(1+.055*(r/.345)**2*math.cos(8*i/n*2*math.pi))*math.cos(i/n*2*math.pi),r*(1+.055*(r/.345)**2*math.cos(8*i/n*2*math.pi))*math.sin(i/n*2*math.pi),z) for i in range(n)]
            for k in range(len(ps)-1):fs+=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for i in range(n)]
            me=bpy.data.meshes.new('camp');me.from_pydata(vs,[],fs);me.update();ob=bpy.data.objects.new('camp',me);bpy.context.collection.objects.link(ob);put(ob,br);s=ob.modifiers.new('s','SUBSURF');s.levels=s.render_levels=2;s=ob.modifiers.new('g','SOLIDIFY');s.thickness=.012;return ob
        ob=camp();ob.location=h0;ob.rotation_mode='QUATERNION';ob.rotation_quaternion=Vector(dirx).to_track_quat('Z','Y');wire([(.16,.02,.99),(.13,-.02,1.03),(.06,-.05,1.0)],.012,o);wire([(.23,.05,.88),(.30,.05,.88),(.30,.05,.80)],.012,o);ball((.30,.05,.79),.022,w2)
    elif e=='neon':
        # máquina de discos
        def arco(w,h,n=24):return [(-w,0),(w,0)]+[(math.cos(i/n*math.pi)*w,h+math.sin(i/n*math.pi)*w) for i in range(n+1)]
        frontal(arco(.42,1.08),-.24,.24,M['neg'],.03);frontal([(x,z+.10) for x,z in arco(.30,.92)],-.275,-.22,mat('jcuer','#3a1f7a',.2,coat=.8),.01);cube((0,0,.05),(.90,.54,.10),M['met'],.02)
        for r,m in((.415,M['mg']),(.365,M['am']),(.315,M['cy'])):wire([(-r,-.27,.16),(-r,-.27,.62)]+[(math.cos(math.pi-i/18*math.pi)*r,-.27,1.08+math.sin(i/18*math.pi)*r) for i in range(19)]+[(r,-.27,.62),(r,-.27,.16)],.021,m)
        cyl((0,-.285,1.10),.235,.03,mat('vent','#1a1036',.1,coat=1),.004,64,rt=(90,0,0));cyl((0,-.305,1.10),.190,.02,mat('vin','#0d0b14',.15,coat=1),.003,64,rt=(90,0,0));cyl((0,-.318,1.10),.070,.012,M['mg'],.001,48,rt=(90,0,0));wire([(math.cos(i/36*2*math.pi)*.24,-.30,1.10+math.sin(i/36*2*math.pi)*.24) for i in range(36)],.014,M['met'],True)
        cube((0,-.29,.74),(.50,.06,.13),M['met'],.02)
        for i in range(8):cube((-.196+i*.056,-.325,.74),(.040,.02,.075),[M['am'],M['cy'],M['mg'],M['ve']][i%4],.006)
        for i in range(7):wire([(-.21+i*.07,-.285,.16),(-.21+i*.07,-.285,.62)],.013,M['met'])
        cube((0,-.282,.39),(.46,.012,.46),mat('rej','#ff7ac0',.4,emit=.7),.004);texto('♪',(.0,-.31,.40),.34,M['cy'],(90,0,0),.008,bev=.004)
    else:
        # arpa dorada
        o=mat('oroa','#e8b23a',.20,metal=1);cube((0,0,.06),(.66,.36,.12),M['mar'],.03);cube((0,0,.14),(.58,.28,.05),o,.015)
        a=(-.27,0,.16);b=(-.29,0,1.62);lathe((a[0],0,.16),[(0,0),(.07,0),(.07,.04),(.04,.08),(.036,.70),(.036,1.26),(.06,1.32),(.075,1.38),(.04,1.42),(0,1.42)],o)
        for k in range(8):t=k/8;wire([(a[0]+.043*math.cos(k*.785),.043*math.sin(k*.785),.26),(a[0]+.043*math.cos(k*.785),.043*math.sin(k*.785),1.40)],.006,o)
        cu=bez([(-.27,0,1.62),(-.12,0,1.76),(.05,0,1.60),(.17,0,1.40),(.33,0,1.42),(.38,0,1.30)],40);wire([tuple(p) for p in cu],.050,o);ball((-.28,0,1.66),.085,o);ball((-.36,0,1.64),.050,o);ball((.385,0,1.27),.055,o)
        sb=[(.36,0,1.28),(.27,0,.90),(.12,0,.45),(-.10,0,.18)];S_=bez(sb,40);
        f=tube(sb,lambda t:.050+.045*t,30);malla('caja',f,(-.35,-.2,.0),(.6,.2,1.45),.014,mat('cajar','#c98f2e',.28,metal=.9));st=mat('cuerda','#fff4d6',.3,metal=.3,emit=.35)
        for i in range(13):
            t=(i+1)/14;p=cu[int(8+t*(len(cu)-12))];q=S_[int((1-t)*0+ (len(S_)-3)*(1-t)+1)];wire([(p[0],-.0,p[2]-.03),(q[0],-.0,q[2]+.03)],.0055,st)
        corona((-.27,0,1.74),.07,o,mat('rubi','#c21f3a',.1,coat=1),.10,6);wire(bezx([(-.31,-.05,.30),(-.36,-.06,.60),(-.30,-.06,.90),(-.34,-.06,1.20)]),.010,o)
def fuente(e):
    M=MT(e);o=M['oro']
    if e=='clasico':
        pi=mat('piedra','#b9a68c',.75,bump=.4,bscale=22);ag=mat('agua','#4fb0c8',.05,coat=1,emit=.12)
        lathe((0,0,0),[(0,0),(.46,0),(.48,.04),(.44,.08),(.47,.22),(.52,.25),(.52,.30),(.45,.30),(.43,.20),(0,.20)],pi);cyl((0,0,.235),.435,.03,ag,0,64)
        lathe((0,0,.18),[(0,0),(.12,0),(.10,.10),(.06,.18),(.07,.30),(.10,.34),(.22,.38),(.27,.43),(.25,.45),(.20,.42),(0,.40)],pi);cyl((0,0,.60),.225,.02,ag,0,48);lathe((0,0,.58),[(0,0),(.05,0),(.035,.10),(.06,.14),(.03,.18),(0,.18)],pi);ball((0,0,.79),.05,o)
        ch=mat('chorro','#d6f2f8',.05,coat=1,alpha=.75,emit=.25)
        for i in range(8):a=i/8*2*math.pi+.2;c,s=math.cos(a),math.sin(a);wire([(c*.25,s*.25,.62),(c*.31,s*.31,.60),(c*.35,s*.35,.44),(c*.36,s*.36,.25)],.012,ch)
        for i in range(5):a=i/5*2*math.pi;c,s=math.cos(a),math.sin(a);wire([(0,0,.82),(c*.08,s*.08,.90),(c*.15,s*.15,.80),(c*.17,s*.17,.61)],.009,ch)
        rn=random.Random(4)
        for i in range(17):a=rn.uniform(0,6.28);r=rn.uniform(.29,.41);cyl((math.cos(a)*r,math.sin(a)*r,.252+rn.uniform(0,.008)),.036,.012,o,.002,24,rt=(rn.uniform(-12,12),rn.uniform(-12,12),0))
        for x,y in((-.40,-.52),(.30,-.56)):cyl((x,y,.010),.036,.012,o,.002,24)
    elif e=='neon':
        # cubo de agua con luz
        w=.33;cube((0,0,.05),(.82,.82,.10),M['neg'],.02);cube((0,0,.115),(.76,.76,.03),M['met'],.008);wire(marco(.415,.415,.055),.015,M['mg'],True)
        agu=mat('agua2','#1fc8ff',.05,coat=1,emit=.9);cube((0,0,.40),(2*w-.03,2*w-.03,.50),agu,.015)
        rn=random.Random(8);bu=mat('burb','#e6fbff',.1,emit=2.0)
        for i in range(34):
            u=rn.uniform(-w+.04,w-.04);z=rn.uniform(.19,.63);r=rn.uniform(.012,.030)
            ball((u,-w+.005,z) if i%2 else (-w+.005,u,z),r,bu,(1,.4,1) if i%2 else (.4,1,1))
        for a in(-1,1):
            for b in(-1,1):cube((a*w,b*w,.42),(.035,.035,.60),M['met'],.006)
            cube((a*w,0,.72),(.035,2*w,.035),M['met'],.006);cube((0,a*w,.72),(2*w,.035,.035),M['met'],.006)
        wire(marco(w,w,.745),.014,M['cy'],True)
        cr=mat('chor','#c8f6ff',.05,emit=1.2,alpha=.85)
        for i in range(6):a=i/6*2*math.pi+.3;c,s=math.cos(a),math.sin(a);wire([(0,0,.64),(c*.07,s*.07,.92),(c*.16,s*.16,.90),(c*.22,s*.22,.66)],.012,cr)
    else:
        # torre de copas de champán
        lathe((0,0,0),[(0,0),(.36,0),(.36,.03),(.12,.08),(.09,.15),(.14,.20),(.46,.23),(.48,.25),(0,.26)],o);cyl((0,0,.265),.46,.025,M['mar'],.008,64)
        vi=mat('vid','#f4fbff',.04,coat=1,alpha=.42);ch=mat('champ','#d98a14',.10,coat=1,emit=.35);r=.112
        def cop(x,y,z):
            lathe((x,y,z),[(0,0),(.060,0),(.055,.008),(.010,.015),(.009,.095),(.030,.110),(.095,.140),(.110,.180),(.106,.182),(.088,.145),(0,.118)],vi);cyl((x,y,z+.160),.098,.026,ch,.004,28,r2=.104)
        for lv,an in enumerate((((.345,9),(.15,4)),((.235,6),),((.125,3),),((0,1),))):
            for R_,n in an:
                for i in range(n):a=i/n*2*math.pi+lv*.5-.9;cop(math.cos(a)*R_,math.sin(a)*R_,.28+lv*.182)
def vitrina(e):
    # siete huecos; solo una ficha puesta. Fondo en y=+.0, frente en -y
    M=MT(e);o=M['oro'];rojo=mat('esm','#8f1426',.25,coat=.8);SL=[(-.13,1.62),(.13,1.62),(-.24,1.28),(0,1.28),(.24,1.28),(-.13,.94),(.13,.94)]
    if e=='clasico':
        w,w2=M['wood'],M['wood2'];cube((0,0,.31),(.90,.44,.50),w,.02);cube((0,0,.05),(.96,.48,.10),w2,.02);cube((0,-.21,.32),(.70,.03,.34),w2,.02);texto('♠',(0,-.23,.32),.26,o,(90,0,0),.008,bev=.004);cube((0,0,.585),(.98,.50,.06),w2,.015)
        cube((0,.16,1.28),(.86,.08,1.36),w,.01);cube((0,-.02,1.28),(.76,.26,1.26),mat('fondov','#8f1426',.8,sheen=.8),0)
        for s in(1,-1):cube((s*.41,0,1.28),(.07,.40,1.36),w,.015);cube((s*.41,-.205,1.28),(.022,.012,1.24),o,.003)
        cube((0,0,1.98),(.98,.50,.08),w2,.02);frontal([(-.47,2.02),(.47,2.02),(.36,2.09),(.20,2.13),(0,2.26),(-.20,2.13),(-.36,2.09)],-.22,-.08,w,.012);texto('♠',(0,-.235,2.12),.17,o,(90,0,0),.012,bev=.005);yb=-.155;br=o;cube((0,-.17,1.925),(.74,.03,.02),M['glow'],.003)
        ap=mat('apag2','#3f0a14',.8);sz=.098
    elif e=='neon':
        cyl((0,.02,.10),.46,.20,M['met'],.02,8);cyl((0,.02,.24),.40,.08,M['neg'],.015,8);cube((0,.12,1.23),(.86,.10,1.98),M['neg'],.10)
        for r,m in((.0,M['mg']),(.045,M['cy'])):wire([(-.43-r,.05,.32),(-.43-r,.05,1.9),(-.40-r,.05,2.14+r),(0,.05,2.24+r),(.40+r,.05,2.14+r),(.43+r,.05,1.9),(.43+r,.05,.32)],.018,m)
        yb=.06;br=M['cy'];ap=mat('apag3','#0d0a1c',.3,coat=.5);sz=.098;texto('7',(0,.045,.56),.30,M['am'],(90,0,0),.008,bev=.006)
        for x,z in SL[1:]:pass
    else:
        # templete de mármol con frontón dorado
        cube((0,0,.07),(1.0,.52,.14),M['mar'],.02);cube((0,0,.33),(.90,.44,.40),M['mar'],.02);cube((0,-.222,.33),(.66,.012,.24),M['mve'],.005);texto('♠',(0,-.235,.33),.22,o,(90,0,0),.008,bev=.004);cube((0,0,.56),(1.06,.50,.07),o,.015)
        cube((0,.06,1.30),(.84,.30,1.42),M['mve'],.01)
        for s in(1,-1):lathe((s*.46,-.10,.595),[(0,0),(.085,0),(.085,.04),(.055,.08),(.050,.60),(.046,1.24),(.075,1.29),(.09,1.34),(.09,1.38),(0,1.38)],M['mar']);cyl((s*.46,-.10,.70),.062,.022,o,.004);cyl((s*.46,-.10,1.88),.066,.022,o,.004)
        cube((0,0,2.02),(1.08,.52,.10),M['mar'],.02);cube((0,0,2.08),(1.06,.54,.03),o,.008);frontal([(-.52,2.10),(.52,2.10),(0,2.42)],-.22,.02,M['mar'],.012);wire([(-.52,-.23,2.11),(-.51,-.23,2.115),(-.01,-.23,2.42),(.01,-.23,2.42),(.51,-.23,2.115),(.52,-.23,2.11)],.020,o);cyl((0,-.235,2.22),.075,.03,o,.005,40,rt=(90,0,0));ball((0,-.10,2.48),.055,o)
        yb=-.095;br=o;ap=mat('apag4','#0f2a20',.7);sz=.098;cube((0,-.10,1.955),(.66,.03,.02),M['glow'],.003)
    for i,(x,z) in enumerate(SL):
        cyl((x,yb-.004,z),sz*.92,.02,ap,.002,48,rt=(90,0,0));wire([(x+math.cos(k/24*2*math.pi)*sz,yb-.018,z+math.sin(k/24*2*math.pi)*sz) for k in range(24)],.013 if e!='neon' else .011,br,True)
    ficha_oro((SL[0][0],yb-.045,SL[0][1]),.097,mat('orof','#ffc94a',.2,metal=1,emit=.25),rojo)
    if e!='neon':
        for z in(1.105,1.45):cube((0,yb-.02,z),(.72,.05,.014),o,.003)
    light((0,-.6,1.75),(0,.1,1.3),.3,3.5,'#ffe2b0')
VIEJAS=dict(mostrador=mostrador,sofa=sofa,lampara=lampara,plantas=plantas,cartel=cartel)
GIRO=dict(retrato=0,camita=-45,mesa=0,musica=-45,fuente=-20,vitrina=-90)
FN=dict(retrato=retrato,camita=camita,mesa=mesa,musica=musica,fuente=fuente,vitrina=vitrina)
def pon(p,e):
    if p in FN:return grupo(lambda:FN[p](e),POS[p],GIRO[p])
    if e=='clasico':return R2.pieza('clasico',(p,))
    return VIEJAS[p](e)
def gente(n,ex=None):
    P=dict(g1=((4.75,.44),.415,-52),g2=((3.84,4.94),.38,-32),g3=((.92,3.16),.42,-34),g4=((1.36,2.66),.40,-52),g5=((1.02,4.02),.40,-40),g6=((3.78,.20),.42,-58))[n];(x,y),s,g=P
    z=4.50*s if n!='g2' else 1.47;return trae(D+f'c-{n}.blend',s,(x,y,z),g)
ORDEN=['cartel','retrato','sofa','g2','plantas','mostrador','vitrina','musica','g5','g3','g4','corina','mesa','camita','luka','g1','g6','fuente','lampara']
