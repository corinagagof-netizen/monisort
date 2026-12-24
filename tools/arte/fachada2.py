from sala import *
def ventana(x,z,w,h,on,y=-1.62,arco=True,tabla=False):
    fr=M['crema'];v=M['vidon'] if on else M['vidoff']
    cube((x,y,z),(w+.18,.12,h+.18),fr,.03);cube((x,y-.052,z),(w,.06,h),v,0)
    if arco:cyl((x,y+.006,z+h/2),(w+.18)/2,.12,fr,.02,96,rt=(90,0,0));cyl((x,y-.047,z+h/2),w/2,.06,v,0,96,rt=(90,0,0))
    cube((x,y-.09,z+(w/4 if arco else 0)),(.035,.03,h+(w/2 if arco else 0)),fr,.005);cube((x,y-.09,z+.08),(w,.03,.035),fr,.005);cube((x,y-.10,z-h/2-.10),(w+.34,.22,.09),fr,.02)
    if tabla:
        for a,dz in((13,.12),(-11,-.16)):cube((x,y-.13,z+dz),(w+.22,.04,.13),M['tabla'],.006,(0,a,0))
M={}
def fachada(on=('entrada',)):
    O=lambda k:k in on
    M.update(muro=mat('muro','#8a2233',.75,bump=.2,bscale=22),muro2=mat('muro2','#6d1826',.75,bump=.2,bscale=22),crema=mat('crema','#efe0c4',.55),oro=mat('oro','#e8b23a',.22,metal=1),vidon=mat('von','#ffd98c',.3,emit=3.2),vidoff=mat('voff','#26324a',.45),tabla=mat('tabla','#8a6a44',.9,bump=.4,bscale=14),luz=mat('luz','#ffe2a8',.4,emit=8),osc=mat('osc','#241015',.8),rojo=mat('rojo','#9a1528',.8,sheen=.5),acera=mat('acera','#57424a',.8,bump=.2,bscale=18),hoja=mat('hoja','#2f6b3a',.5))
    m=M;cube((0,-.9,-.13),(10.4,5.2,.26),m['acera'],.08)
    cube((0,0,1.35),(8.6,3.1,2.70),m['muro'],.05);cube((0,.12,3.85),(7.0,2.7,2.30),m['muro'],.05);cube((0,.24,6.0),(4.6,2.3,2.0),m['muro'],.05)
    for z,w,d,y in((2.74,8.86,3.36,0),(5.04,7.26,2.96,.12),(7.04,4.86,2.56,.24)):cube((0,y,z),(w,d,.16),m['crema'],.04);cube((0,y,z+.12),(w-.16,d-.16,.08),m['oro'],.02)
    cube((0,-.02,.18),(8.72,3.2,.36),m['crema'],.03)
    # pilastras
    for x in(-4.18,-2.02,2.02,4.18):cube((x,-1.58,1.5),(.26,.14,2.3),m['crema'],.03)
    for x in(-3.38,-1.18,1.18,3.38):cube((x,-1.26,3.95),(.22,.12,2.0),m['crema'],.03)
    for x in(-2.18,2.18):cube((x,-.94,6.05),(.20,.12,1.8),m['crema'],.03)
    # bajo: bar (izq), entrada (centro), tragaperras (dcha)
    for x in(-3.55,-2.65):ventana(x,1.28,.62,1.0,O('bar'),tabla=not O('bar'))
    for x in(2.65,3.55):ventana(x,1.28,.62,1.0,O('tragaperras'),tabla=not O('tragaperras'))
    cube((0,-1.60,1.25),(1.75,.16,2.45),m['oro'],.04)
    for k in(-1,1):cube((k*.40,-1.70,1.12),(.74,.08,2.12),m['osc'],.03);cube((k*.40,-1.75,1.32),(.54,.04,1.45),m['vidon'] if O('entrada') else m['vidoff'],.02);cyl((k*.10,-1.80,1.05),.026,.5,m['oro'])
    for i in range(3):cube((0,-1.85-.24*i,.24-.09*i),(2.3+.28*i,.40,.10+.0*i),m['crema'],.02)
    cube((0,-2.75,.025),(1.15,1.55,.03),m['rojo'],.008)
    # marquesina y letrero
    cube((0,-2.05,2.62),(3.3,1.10,.16),m['oro'],.05);cube((0,-2.05,2.86),(3.1,1.0,.40),m['muro2'],.05)
    cube((0,-2.40,3.42),(4.3,.16,.92),m['oro'],.08);cube((0,-2.46,3.42),(4.12,.12,.76),m['osc'],.07);texto('MONISORT',(0,-2.56,3.41),.60,mat('le','#ffd27a',.4,emit=2.0),(90,0,0),.03,font=PO,bev=.008)
    for i in range(21):
        for z in(3.00,3.84):ball((-2.0+i*.2,-2.51,z),.036,m['luz'])
    for i in range(1,4):
        for x in(-2.06,2.06):ball((x,-2.51,3.0+i*.21),.036,m['luz'])
    for i in range(12):ball((-1.45+i*2.9/11,-2.60,2.62),.035,m['luz'])
    # primera planta: ruleta y póker
    for x in(-2.75,-1.80):ventana(x,4.10,.60,.85,O('ruleta'),y=-1.29)
    for x in(1.80,2.75):ventana(x,4.10,.60,.85,O('poker'),y=-1.29)
    ventana(0,4.45,.60,.45,O('poker') and O('ruleta'),y=-1.29,arco=False)
    # segunda: escenario
    for x in(-1.35,0,1.35):ventana(x,5.85,.72,.85,O('escenario'),y=-.97)
    # azotea: cúpula y pica
    cyl((0,.24,7.42),1.10,.60,m['muro2'],.05);cyl((0,.24,7.74),1.24,.10,m['oro'],.03);bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=1.08);d=bpy.context.object;d.location=(0,.24,7.76);d.scale=(1,1,.92);put(d,m['oro'])
    for i in range(8):
        an=i/8*2*math.pi;cyl((math.cos(an)*1.11,.24+math.sin(an)*1.11,7.42),.12,.42,m['vidon'] if O('azotea') else m['vidoff'],.01)
    texto('♠',(0,.24,9.02),.95,m['oro'],(90,0,0),.08,bev=.03);cyl((0,.24,8.72),.05,.25,m['oro'])
    for x in(-1.9,1.9):lathe((x,-.55,7.16),[(0,0),(.14,0),(.17,.05),(.08,.12),(.20,.36),(.23,.42),(0,.42)],m['crema']);ball((x,-.55,7.74),.24,m['hoja'],(1,1,.9))
    # farolas y setos
    for x in(-4.7,4.7,-1.75,1.75):
        yy=-2.95 if abs(x)>2 else -3.15;lathe((x,yy,0),[(0,0),(.16,0),(.16,.06),(.06,.12),(.035,.4),(.035,1.45),(.07,1.50),(.05,1.55),(0,1.55)],m['oro']);ball((x,yy,1.70),.15,m['luz'] if O('entrada') else mat('ap','#8a8078',.4))
    for x in(-3.6,-2.8,2.8,3.6):cube((x,-2.05,.26),(.66,.42,.40),m['hoja'],.12)
PO=''
if __name__=='__main__':
    import glob
    PO=(glob.glob('*.ttf')+[DJ])[0]
    on=tuple(x for x in sys.argv[1].split(',') if x!='nada');reset();fachada(on);ap=not on
    if ap: # cerrado: bombillas y letrero apagados, sin farolas
        for m in bpy.data.materials:
            if m.name.startswith(('luz','le')):
                I=m.node_tree.nodes['Principled BSDF'].inputs;I['Emission Strength'].default_value=0;I['Base Color'].default_value=(*srgb('#8d8375' if m.name.startswith('luz') else '#9a8a68'),1)
        for a,z in((12,1.55),(-9,.85)):cube((0,-1.83,z),(1.75,.05,.16),M['tabla'],.008,(0,a,0))
    light((-6,-9,9),(0,0,3.5),4,1500 if not ap else 1150,'#c9c2ff' if not ap else '#b9bcff');light((7,-8,5),(0,0,3),4,650 if not ap else 330,'#ffb98a' if not ap else '#c9b4c4');light((3,8,9),(0,0,5),4,900,'#8a7bff')
    if not ap:light((0,-5,1.2),(0,-1,2.2),2,150,'#ffcf8a')
    world('#2c2648',.9);cam((-6.5,-21,6.2),(.30,-.4,4.28),54);render(f'./capas/{sys.argv[2]}.png',900,1120,int(sys.argv[3]),threads=3)
