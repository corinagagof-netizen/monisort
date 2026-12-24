from kit import *
import sys
RAZAS={'canela':dict(a='#b5662c',b='#f4ece0',c='#8a4a1e',ear='caida'),'negro':dict(a='#2a2524',b='#f1ebe2',c='#1b1716',ear='caida'),'crema':dict(a='#dcb27a',b='#f6ead6',c='#c08d52',ear='caida'),'gris':dict(a='#77716e',b='#ece8e2',c='#4e4947',ear='tiesa')}
def luka(raza='canela',H=.0125,boca=1):
    r=RAZAS[raza];a,b,c=srgb(r['a']),srgb(r['b']),srgb(r['c']);O=A((0,-.15,1.24))
    fur=mat('pelaje',r['a'],.75,vcol=True,sheen=.55,bump=.55,bscale=38)
    sk=ell(O,(.335,.315,.295));sn=su(.06,ell((0,-.47,1.135),(.135,.20,.105)),mirror(ell((.062,-.545,1.115),(.085,.10,.078))))
    ck=mirror(ell((.17,-.30,1.10),(.16,.17,.15)));hd=su(.09,sk,ck);hd=su(.07,hd,sn);jaw=ell((0,-.43,1.000),(.092,.155,.048),rot(-12))
    hd=su(.035,hd,jaw)
    if boca:hd=sub(.015,hd,su(.02,ell((0,-.55,1.040),(.088,.16,.036),rot(-8)),mirror(tubo([(.02,-.62,1.052),(.09,-.55,1.050),(.142,-.43,1.085)],.012))))
    hd=sub(.05,hd,mirror(ell((.142,-.50,1.30),(.085,.07,.08))))
    hd=su(.03,hd,mirror(ell((.135,-.408,1.385),(.062,.04,.03),rot(0,14,0))))
    if r['ear']=='caida':
        e=mirror(su(.05,ell((.33,-.10,1.42),(.13,.10,.075),rot(0,24,0)),ell((.425,-.17,1.24),(.068,.135,.205),rot(8,-10,14))))
    else:
        cq=lambda a,b,ra,rb,k=.5:(lambda f:lambda p:f(np.stack([p[...,0],(p[...,1]+.10)/k-.10,p[...,2]],-1))*k)(cap(a,b,ra,rb));e=mirror(sub(.02,cq((.20,-.10,1.40),(.315,-.10,1.66),.135,.022),cq((.208,-.21,1.42),(.306,-.21,1.61),.085,.010)))
    hd=su(.035,hd,e)
    ch=ell((0,-.02,.60),(.265,.245,.36));hip=mirror(ell((.21,.20,.27),(.195,.30,.255)));bk=ell((0,.18,.42),(.25,.29,.36));bd=su(.10,ch,bk,hip,cap((0,.0,.78),(0,-.10,1.08),.235,.21))
    leg=mirror(su(.05,cap((.145,-.14,.55),(.150,-.235,.10),.092,.076),ell((.150,-.295,.060),(.092,.125,.060))))
    toes=mirror(uni(cap((.127,-.44,.09),(.127,-.36,.09),.006),cap((.175,-.44,.09),(.175,-.36,.09),.006)));leg=sub(.018,leg,toes)
    hp=mirror(su(.05,ell((.315,-.10,.062),(.088,.17,.062)),ell((.29,.12,.16),(.13,.18,.16))));tuft=su(.03,*[ell((x,-.245,z),(.05,.045,.095),rot(18,x*60,0)) for x,z in((-.09,.74),(0,.70),(.09,.74),(-.05,.60),(.05,.60))])
    tail=tubo([(.04,.44,.16),(.20,.62,.20),(.40,.62,.42),(.46,.55,.70),(.38,.50,.86)],lambda t:.055+.05*math.sin(math.pi*min(1,t*1.05))**.8)
    f=su(.045,su(.06,bd,leg,hp,tuft),tail,hd)
    def col(v):
        x,y,z=np.abs(v[:,0]),v[:,1],v[:,2];n=.02*np.sin(v[:,0]*31+z*19)+.02*np.sin(z*41+y*23);w=np.zeros(len(v))
        w=np.maximum(w,stp(.05,.0,x-(.045+.16*stp(1.36,1.16,z))+n)*(y<-.22)*(z>1.02))        # careto y hocico
        w=np.maximum(w,stp(.03,-.03,((x/.20)**2+((y+.50)/.27)**2+((z-1.08)/.14)**2)-1+n*6))
        w=np.maximum(w,stp(.05,-.02,x-.17+n)*(y<-.06)*(z<1.02)*(z>.30));w=np.maximum(w,stp(.27,.21,z+n*1.5)*(y<.08));w=np.maximum(w,stp(.74,.80,z+n)*(y>.35))
        o=mixc(np.tile(a,(len(v),1)),b,w);d=(x>.29)*(z>1.0)*(y<.2)*stp(.29,.36,x);o=mixc(o,c,d*(1-w)*.8);o=mixc(o,c,stp(.25,.5,y)*(z<.8)*(1-w)*.3)
        k=np.exp(-((x-.142)**2/.006+(z-1.29)**2/.005))*(y<-.28);o=mixc(o,c*.6,k*.7*(1-w*.4))
        if boca:o=mixc(o,srgb('#5a1a1c'),stp(.012,-.004,ell((0,-.52,1.035),(.080,.17,.040),rot(-10))(v)))
        return o
    mesh('luka',f,(-.62,-.80,-.02),(.62,.86,1.86),H,fur,col)
    bl=mat('trufa','#171112',.22,coat=.7);mesh('trufa',su(.02,ell((0,-.655,1.195),(.066,.045,.043)),ell((0,-.65,1.165),(.034,.04,.035))),(-.1,-.75,1.08),(.1,-.55,1.28),.006,bl)
    ey=mat('ojo','#241008',.05,coat=1,vcol=True);w=mat('brillo','#ffffff',.3,emit=2.4)
    for s in(-1,1):
        C=A((s*.142,-.405,1.292))
        def ec(v,C=C):
            q=v-C;q/=L(q)[:,None];an=np.arccos(np.clip(q@(A((0,-1,.03))/1.0005),-1,1));o=mixc(np.tile(srgb('#120806'),(len(v),1)),srgb('#7a4018'),stp(.95,.6,an)*stp(.35,-.4,q[:,2]));return mixc(o,srgb('#050303'),stp(.42,.36,an))
        mesh('ojo',ell(C,.066),C-.08,C+.08,.004,ey,ec);u=A((-.32,-1,.42));u/=np.linalg.norm(u);q=C+u*.066;mesh('b',ell(q,(.017,.007,.019)),q-.03,q+.03,.0025,w)
    if boca:
        t=mat('lengua','#e2606b',.35,sss=.3,coat=.4);mesh('lengua',su(.03,ell((0,-.50,1.040),(.050,.12,.018),rot(-6)),ell((.002,-.602,1.000),(.049,.022,.050),rot(16)),ell((.004,-.612,.955),(.046,.020,.046),rot(6))),(-.12,-.78,.88),(.12,-.38,1.1),.006,t)
    # collar con pajarita y medalla
    bu=mat('collar','#8f1426',.45,sheen=.4);go=mat('oro','#e8b23a',.22,metal=1)
    from math import cos,sin,pi
    base=su(.10,bd,tuft);P=[]
    for i in range(41):
        an=i/40*2*pi;d=A((sin(an),-cos(an),0));o=A((0,-.045,.875+.045*-cos(an)*-1*0))-A((0,0,.03*cos(an)));t=.6
        for _ in range(60):
            e=float(base(A([o+d*t]))[0]);t-=e*.7
            if abs(e)<.001:break
        P.append(o+d*(t+.006))
    cc=tubo(P,.030,160);mesh('collar',cc,A(P).min(0)-.06,A(P).max(0)+.06,.008,bu)
    f0=P[0];chip((f0[0],f0[1]-.055,f0[2]-.125),.108,.026,(0,-1,.18),'#8f1426')
    bpy.ops.object.text_add();tx=bpy.context.object;tx.data.body='L';tx.data.align_x='CENTER';tx.data.align_y='CENTER';tx.data.size=.135;tx.data.extrude=.003
    tx.data.font=bpy.data.fonts.load(FONT);tx.rotation_euler=(math.radians(80),0,0);tx.location=(f0[0],f0[1]-.072,f0[2]-.125);tx.data.materials.append(mat('l','#6d0e1c',.4))
tubo=lambda P,r,n=40:tube(P,r,n)
import glob
FONT=(glob.glob('/usr/share/fonts/**/*Bold.ttf',recursive=True)+[''])[0]
if __name__=='__main__':
    from chica import escena
    reset();t=time.time();z=sys.argv[1] if len(sys.argv)>1 else 'canela';luka(z,H=float(sys.argv[2]) if len(sys.argv)>2 else .0125);bpy.ops.wm.save_as_mainfile(filepath='luka.blend' if z=='canela' else f'luka-{z}.blend');print('modelo',round(time.time()-t,1));light((-2.2,-3.4,2.8),(0,0,.8),2.2,170,'#fff1e0');light((2.6,-2.4,1.4),(0,0,.8),2.4,60,'#ffd0b8');light((1.6,2.6,3),(0,0,.8),1.4,220,'#ffc46a');light((-2.4,2.2,2),(0,0,.8),1.4,100,'#7fb0ff');world('#4a2a30',.75)
    cam((-1.5,-5.6,1.55),(0,0,.86),78);render(f'./luka-{z}.png',620,760,36)
