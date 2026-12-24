# Taller: formas suaves (SDF) -> malla -> Blender
import bpy,numpy as np,math,time
from skimage.measure import marching_cubes
A=np.array
EXPO=.45
def rot(rx=0,ry=0,rz=0):
    a,b,c=map(math.radians,(rx,ry,rz));X=A([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]);Y=A([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]]);Z=A([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]]);return Z@Y@X
L=lambda v:np.sqrt((v*v).sum(-1))
def ell(c,r,R=None):
    c=A(c,float);r=A(r if hasattr(r,'__len__') else (r,)*3,float)
    def f(p):
        q=p-c
        if R is not None:q=q@R
        k0=L(q/r);k1=L(q/(r*r));return np.where(k1>1e-9,k0*(k0-1)/np.maximum(k1,1e-9),-r.min())
    return f
def cap(a,b,ra,rb=None):
    a=A(a,float);b=A(b,float);rb=ra if rb is None else rb
    def f(p):
        ab=b-a;t=np.clip(((p-a)@ab)/(ab@ab),0,1);return L(p-a-t[...,None]*ab)-(ra+(rb-ra)*t)
    return f
def box(c,h,r=.02,R=None):
    c=A(c,float);h=A(h,float)
    def f(p):
        q=p-c
        if R is not None:q=q@R
        d=np.abs(q)-h+r;return L(np.maximum(d,0))+np.minimum(d.max(-1),0)-r
    return f
def bez(P,n=24):
    P=[A(q,float) for q in P];t=np.linspace(0,1,n)[:,None]
    if len(P)==4:return (1-t)**3*P[0]+3*(1-t)**2*t*P[1]+3*(1-t)*t*t*P[2]+t**3*P[3]
    if len(P)==3:return (1-t)**2*P[0]+2*(1-t)*t*P[1]+t*t*P[2]
    # Catmull-Rom para más puntos
    Q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]];o=[]
    for i in range(1,len(Q)-2):
        for u in np.linspace(0,1,max(4,n//(len(P)-1)),endpoint=False):
            a,b,c,d=Q[i-1:i+3];o.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    o.append(P[-1]);return A(o)
def tube(P,r,n=24,flat=None,groove=None):
    # tubo por una curva; r = función de t (0..1) o número
    C=bez(P,n);m=len(C);rr=[r(i/(m-1)) if callable(r) else r for i in range(m)]
    # marcos sin torsión, para poder labrar mechones a lo largo
    T=np.diff(C,axis=0);T/=L(T)[:,None];U=[np.cross(T[0],(.3,.2,1.) if abs(T[0][2])<.9 else (1.,0,0))]
    for i in range(1,m-1):U.append(U[-1]-T[i]*(U[-1]@T[i]))
    U=A(U);U/=L(U)[:,None];W=np.cross(T,U)
    def f(p):
        d=np.full(p.shape[:-1],1e9)
        for i in range(m-1):
            a,b=C[i],C[i+1];ab=b-a;t=np.clip(((p-a)@ab)/max(ab@ab,1e-12),0,1);q=p-a-t[...,None]*ab;R=rr[i]+(rr[i+1]-rr[i])*t
            if groove:
                th=np.arctan2(q@W[i],q@U[i]);u=(i+t)/(m-1);R=R*(1+groove[0]*(.65*np.sin(groove[1]*th+groove[2]+u*groove[3])+.35*np.sin((groove[1]*2+1)*th+groove[2]*3-u*groove[3])))
            d=np.minimum(d,L(q)-R)
        return d*(.8 if groove else 1)
    lo=C.min(0)-max(rr)-.12;hi=C.max(0)+max(rr)+.12
    def g(p):
        s=p.shape[:-1];q=p.reshape(-1,3);o=np.maximum(np.maximum(lo-q,q-hi).max(-1),0)+.12;k=((q>lo)&(q<hi)).all(-1)
        if k.any():o[k]=f(q[k])
        return o.reshape(s)
    return g
def su(k,*fs):
    def f(p):
        d=fs[0](p)
        for g in fs[1:]:
            e=g(p);h=np.clip(.5+.5*(e-d)/k,0,1);d=e*(1-h)+d*h-k*h*(1-h)
        return d
    return f
def uni(*fs):return lambda p:np.min([f(p) for f in fs],0)
def sub(k,a,b):
    def f(p):
        d=a(p);e=-b(p);h=np.clip(.5-.5*(d-e)/k,0,1);return d*(1-h)+e*h+k*h*(1-h)
    return f
def inter(a,b,k=.01):return lambda p:-su(k,lambda q:-a(q),lambda q:-b(q))(p)
def plane(n,o):
    n=A(n,float);n/=np.linalg.norm(n);o=A(o,float);return lambda p:(p-o)@n
def mirror(f):return lambda p:f(np.concatenate([np.abs(p[...,:1]),p[...,1:]],-1))
def mesh(name,f,lo,hi,h,mat,col=None,smooth=0):
    lo=A(lo,float);hi=A(hi,float);n=np.ceil((hi-lo)/h).astype(int)+1
    ax=[lo[i]+h*np.arange(n[i]) for i in range(3)];V=np.empty(n,np.float32);s=24
    for i in range(0,n[0],s):
        P=np.stack(np.meshgrid(ax[0][i:i+s],ax[1],ax[2],indexing='ij'),-1);V[i:i+s]=f(P)
    v,t,nn,_=marching_cubes(V,0,spacing=(h,h,h));v=v+lo
    for _ in range(2): # acerca los vértices a la superficie exacta
        e=h*.5;G=np.stack([f(v+d)-f(v-d) for d in np.eye(3)*e],-1)/(2*e);v=v-(f(v)/np.maximum((G*G).sum(-1),.05))[:,None]*G
    m=bpy.data.meshes.new(name);m.from_pydata(v.tolist(),[],t[:,::-1].tolist());m.update()
    m.polygons.foreach_set('use_smooth',[True]*len(m.polygons));o=bpy.data.objects.new(name,m);bpy.context.collection.objects.link(o);m.materials.append(mat)
    if m.polygons and (A(m.polygons[0].normal)@(A(m.polygons[0].center)-v.mean(0)))*0:pass
    if col is not None:
        c=np.clip(col(v),0,1);a=m.color_attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.concatenate([c,np.ones((len(c),1))],1).astype(np.float32).ravel())
    return o
def srgb(h):
    h=h.lstrip('#');c=A([int(h[i:i+2],16)/255 for i in(0,2,4)]);return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def mat(name,c='#ffffff',rough=.5,metal=0,sss=0,coat=0,vcol=False,emit=0,sheen=0,bump=0,bscale=60,srad=(1,.35,.2),alpha=1,trans=0,ior=1.45,aniso=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;b=nt.nodes.get('Principled BSDF');I=b.inputs;rgb=(*srgb(c),1);I['Base Color'].default_value=rgb
    I['Roughness'].default_value=rough;I['Metallic'].default_value=metal;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.08;I['Sheen Weight'].default_value=sheen*.35;I['Sheen Tint'].default_value=(*(rgb[i]*.6+.12 for i in range(3)),1);I['Sheen Roughness'].default_value=.4;I['IOR'].default_value=ior;I['Transmission Weight'].default_value=trans;I['Alpha'].default_value=alpha;I['Anisotropic'].default_value=aniso
    if sss:I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=srad;I['Subsurface Scale'].default_value=.05
    if emit:I['Emission Color'].default_value=rgb;I['Emission Strength'].default_value=emit
    if vcol:
        a=nt.nodes.new('ShaderNodeVertexColor');a.layer_name='Col';nt.links.new(a.outputs[0],I['Base Color'])
    if bump:
        n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=bscale;n.inputs['Detail'].default_value=4;q=nt.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=bump;q.inputs['Distance'].default_value=.01;nt.links.new(n.outputs[0],q.inputs['Height']);nt.links.new(q.outputs[0],I['Normal'])
    return m
def reset():bpy.ops.wm.read_factory_settings(use_empty=True)
def light(loc,to,size,power,c='#ffffff'):
    d=bpy.data.lights.new('l','AREA');d.shape='DISK';d.size=size;d.energy=power;d.color=srgb(c);o=bpy.data.objects.new('l',d);o.location=loc;bpy.context.collection.objects.link(o);aim(o,to);return o
def aim(o,to):
    from mathutils import Vector
    o.rotation_euler=(Vector(to)-Vector(o.location)).to_track_quat('-Z','Y').to_euler()
def cam(loc,to,lens=70,ortho=0):
    d=bpy.data.cameras.new('c');d.lens=lens
    if ortho:d.type='ORTHO';d.ortho_scale=ortho
    o=bpy.data.objects.new('c',d);o.location=loc;bpy.context.collection.objects.link(o);aim(o,to);bpy.context.scene.camera=o;return o
def world(c='#403038',s=.6):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(*srgb(c),1);b.inputs[1].default_value=s
def render(path,w,h,spp=48,clear=True,threads=0):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=spp;s.cycles.use_denoising=True;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.03;s.cycles.max_bounces=6;s.render.film_transparent=clear;s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if clear else 'RGB'
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=EXPO
    if threads:s.render.threads_mode='FIXED';s.render.threads=threads
    s.render.filepath=path;t=time.time();bpy.ops.render.render(write_still=True);print('render',path.split('/')[-1],round(time.time()-t,1),'s',flush=True)

def surf(f,x,z,y0=-1.2,y1=.6):
    # primer punto de la superficie mirando desde delante
    y=y0
    for _ in range(200):
        d=float(f(A([[x,y,z]],float))[0]);y+=max(d*.8,.0008)
        if d<.0008 or y>y1:break
    return A([x,y,z])
def on(f,pts,out=0):
    o=[]
    for x,z in pts:
        q=surf(f,x,z);e=.004;g=A([f(A([q+d]))[0]-f(A([q-d]))[0] for d in np.eye(3)*e]);o.append(q+g/np.linalg.norm(g)*out)
    return o
def mixc(a,b,t):return a*(1-t[:,None])+b*t[:,None]
def stp(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def chip(c,r,h,axis,col,iv='#f6ecd2'):
    # ficha de póker como las del juego
    from mathutils import Vector
    n=48;vs=[];cs=[];o=[]
    bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=r,depth=h);b=bpy.context.object;bv=b.modifiers.new('b','BEVEL');bv.width=h*.18;bv.segments=3;b.data.materials.append(mat('f',col,.35,coat=.5))
    m=mat('iv',iv,.4,coat=.4);parts=[b]
    for i in range(8):
        a=i*math.pi/4;bpy.ops.mesh.primitive_cube_add(size=1);q=bpy.context.object;q.scale=(r*.26,r*.3,h*1.03);q.location=(math.cos(a)*r*.885,math.sin(a)*r*.885,0);q.rotation_euler=(0,0,a);q.data.materials.append(m);parts.append(q)
    for z in(1,-1):
        bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r*.6,depth=h*.1);q=bpy.context.object;q.location=(0,0,z*h*.5);q.data.materials.append(m);parts.append(q)
    e=bpy.data.objects.new('ficha',None);bpy.context.collection.objects.link(e)
    for q in parts:q.parent=e
    e.location=c;e.rotation_mode='QUATERNION';e.rotation_quaternion=Vector(axis).to_track_quat('Z','Y');return e
