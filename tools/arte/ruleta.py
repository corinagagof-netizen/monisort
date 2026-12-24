# Ruleta de casino por capas: cuenco (inclinado), disco (visto desde arriba, para girarlo en el juego) y eje. ruleta.py cuenco|disco|eje|todo [ancho] [muestras]
from sala2 import *
EL=64;T2=2*math.pi
def madera(n,a,b,c,rough=.2,sx=.42,sy=13):
    m=mat(n,b,rough,coat=1);nt=m.node_tree;N=nt.nodes;bs=N['Principled BSDF'];uv=N.new('ShaderNodeUVMap');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sx,sy,1);no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=5;no.inputs['Detail'].default_value=7;no.inputs['Distortion'].default_value=.5;r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.33;e[0].color=(*srgb(a),1);e[1].position=.68;e[1].color=(*srgb(c),1);q=e.new(.5);q.color=(*srgb(b),1)
    nt.links.new(uv.outputs[0],mp.inputs[0]);nt.links.new(mp.outputs[0],no.inputs[0]);nt.links.new(no.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],bs.inputs['Base Color']);return m
def torno(P,m,a0=0,a1=T2,n=256,dens=6):
    # perfil suavizado (r,z) que gira de a0 a a1; con UV (ángulo, largo) para que la veta siga la curva
    P=[A((r,0,z),float) for r,z in P];Q=bez(P,len(P)*dens)[:,[0,2]];s=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];k=len(Q);t=np.linspace(a0,a1,n+1)
    V=[(r*math.cos(a),r*math.sin(a),z) for a in t for r,z in Q];F=[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(n) for j in range(k-1)]
    me=bpy.data.meshes.new('t');me.from_pydata(V,[],F);u=me.uv_layers.new();ix=[v for f in F for v in f];u.data.foreach_set('uv',A([(abs(t[v//k]-math.pi),s[v%k]) for v in ix],np.float32).ravel());me.update();o=bpy.data.objects.new('t',me);bpy.context.collection.objects.link(o);return put(o,m)
def aro(r,z,g,m):bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=g,major_segments=256,minor_segments=20,location=(0,0,z));return put(bpy.context.object,m)
def cuenco():
    oro=mat('oro','#e9b640',.2,metal=1);ca=madera('caoba','#2a0b06','#5e1c0e','#8a3517');no=madera('nogal','#4a1f0c','#8a4a1e','#b87434',sx=.5,sy=17)
    torno([(.99,-.13),(1.035,-.10),(1.045,-.02),(1.035,.07),(1.0,.125),(.955,.14),(.925,.132),(.912,.112)],ca)
    torno([(.905,.108),(.87,.088),(.83,.074),(.79,.066)],no);torno([(.79,.066),(.779,.055),(.776,.0),(.776,-.08)],ca)
    aro(.909,.113,.0085,oro);aro(.784,.066,.0075,oro);aro(1.036,-.04,.010,oro);aro(.985,.134,.0045,oro)
    for i in range(8):
        a=(i+.5)*T2/8;d=i%2;bpy.ops.mesh.primitive_uv_sphere_add(segments=4,ring_count=2,radius=1);o=bpy.context.object;o.scale=(.056,.021,.020) if d else (.021,.050,.020);o.location=(.846*math.cos(a),.846*math.sin(a),.088);o.rotation_euler=(0,-.17 if 0 else 0,a);put(o,oro,.004,3,False)
    cyl((0,0,-.09),.785,.02,mat('hondo','#120705',.8),0,128)
COL=dict(n='#17141a',r='#b3101f',v='#0f7a45',o='#b26a00');ORD='nrvnonvr'
def disco():
    oro=mat('oro','#efbd48',.24,metal=1);ca=madera('caoba','#2a0b06','#5e1c0e','#8a3517');M={k:mat('esm'+k,c,.5,coat=.15) for k,c in COL.items()};O={k:mat('pozo'+k,{'n':'#0b0a0d','r':'#6d0912','v':'#074a29','o':'#9a640c'}[k],.55) for k,c in COL.items()}
    for i,c in enumerate(ORD): # el sector 0 queda arriba y siguen en el sentido del reloj
        a=math.pi/2-i*T2/8;g=(a-T2/16,a+T2/16);torno([(.488,.0),(.56,.010),(.66,.024),(.768,.042)],M[c],*g,40);torno([(.292,-.028),(.30,-.045),(.39,-.05),(.47,-.045),(.481,-.028),(.486,.0)],O[c],*g,40)
        b=a+T2/16;q=cube((.635*math.cos(b),.635*math.sin(b),.026),(.275,.011,.03),oro,.004,(0,-8.6,math.degrees(b)));cube((.387*math.cos(b),.387*math.sin(b),-.012),(.20,.013,.07),oro,.005,(0,0,math.degrees(b)))
    aro(.7685,.043,.0075,oro);aro(.4865,.004,.0065,oro);aro(.291,-.004,.009,oro);torno([(.292,-.02),(.28,.0),(.2,.03),(.0,.06)],ca)
def eje():
    oro=mat('oro','#efbd48',.17,metal=1);ca=madera('caoba','#2a0b06','#5e1c0e','#8a3517')
    torno([(.287,.004),(.27,.014),(.22,.036),(.17,.060),(.125,.084),(.108,.098)],ca);aro(.287,.004,.0085,oro);aro(.196,.052,.0045,oro)
    torno([(.112,.092),(.112,.108),(.092,.120),(.058,.128),(.044,.150),(.050,.176),(.072,.196),(.078,.220),(.066,.244),(.040,.258),(.028,.278),(.032,.296),(.046,.312),(.048,.330),(.036,.350),(.014,.362),(.0,.365)],oro,dens=10)
    aro(.078,.220,.005,oro);ball((0,0,.385),.026,oro)
def luzcasa():light((-2.6,-2.2,4.6),(0,0,0),2.2,190,'#fff0dc');light((3.2,-1.2,2.6),(0,0,0),1.6,70,'#ffc890');light((.4,3.4,3.0),(0,0,0),1.8,110,'#ffd9a0');world('#6a4a42',.75)
def inclinada(o=2.32):e=math.radians(EL);return cam((0,-9*math.cos(e),9*math.sin(e)),(0,0,0),50,ortho=o)
if __name__=='__main__':
    q=sys.argv[1];w=int(sys.argv[2]) if len(sys.argv)>2 else 500;s=int(sys.argv[3]) if len(sys.argv)>3 else 16;reset()
    if q=='disco':disco();[light((3.6*math.cos(a),3.6*math.sin(a),3.2),(0,0,0),1.4,42,'#fff2e0') for a in(i*T2/8+T2/16 for i in range(8))];world('#6a5a52',.8);cam((0,0,8),(0,0,0),50,ortho=1.56);bpy.context.object.rotation_euler=(0,0,0);render('./capas/disco.png',w,w,s,threads=2)
    else:
        if q in('cuenco','todo'):cuenco()
        if q in('disco','todo'):disco()
        if q in('eje','todo'):eje()
        luzcasa();inclinada();render(f'./capas/{q}.png',w,w,s,threads=2)
