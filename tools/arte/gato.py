from kit import *
def gato(H=.0125,a='#efe9e2',c='#cfc4ba'):
    O=A((0,-.12,1.16));fur=mat('pelaje',a,.75,vcol=True,sheen=.55,bump=.5,bscale=42)
    sk=ell(O,(.325,.29,.265));ck=mirror(ell((.20,-.20,1.06),(.16,.17,.13)));mz=su(.03,mirror(ell((.050,-.385,1.075),(.068,.060,.050))),ell((0,-.37,1.02),(.055,.055,.040)));hd=su(.05,su(.08,sk,ck),mz)
    cq=lambda a,b,ra,rb,k=.5:(lambda f:lambda p:f(np.stack([p[...,0],(p[...,1]+.06)/k-.06,p[...,2]],-1))*k)(cap(a,b,ra,rb));e1=sub(.02,cq((.190,-.06,1.33),(.285,-.06,1.545),.125,.018),cq((.196,-.16,1.345),(.278,-.16,1.505),.080,.008));hd=su(.03,hd,mirror(e1));hd=sub(.04,hd,mirror(ell((.128,-.44,1.185),(.080,.06,.066))))
    ch=ell((0,.0,.55),(.23,.22,.36));bk=ell((0,.18,.36),(.27,.29,.34));hip=mirror(ell((.21,.20,.24),(.17,.27,.22)));leg=mirror(su(.04,cap((.095,-.14,.50),(.095,-.215,.08),.078,.062),ell((.095,-.255,.050),(.074,.095,.050))))
    tuft=su(.03,*[ell((x,-.205,z),(.06,.05,.11),rot(16,x*70,0)) for x,z in((-.11,.76),(0,.70),(.11,.76),(-.06,.60),(.06,.60))]);tail=tube([(.10,.42,.10),(.42,.36,.07),(.52,.02,.08),(.36,-.26,.09),(.16,-.36,.10)],lambda t:.075+.035*math.sin(math.pi*t),40)
    f=su(.04,su(.07,ch,bk,hip,cap((0,.0,.76),(0,-.06,1.02),.19,.17)),leg,tuft,hd,tail);A0,C0=srgb(a),srgb(c)
    def col(v):
        n=.02*np.sin(v[:,0]*31+v[:,2]*23);w=np.maximum(stp(1.36,1.50,v[:,2]+n),stp(.35,.55,np.abs(v[:,0])+n)*(v[:,2]<.3));o=mixc(np.tile(A0,(len(v),1)),C0*.55,w*.8);p=(np.abs(np.abs(v[:,0])-.225)<.07)*(v[:,2]>1.36)*(v[:,1]<-.075);return mixc(o,srgb('#e8a9a0'),p*.75)
    mesh('gato',f,(-.62,-.60,-.02),(.68,.62,1.72),H,fur,col)
    mesh('nariz',su(.015,ell((0,-.440,1.112),(.030,.020,.018)),ell((0,-.440,1.098),(.016,.018,.016))),(-.06,-.5,1.05),(.06,-.38,1.16),.004,mat('nariz','#d98a86',.3,coat=.5));bo=mat('boca','#6d3a38',.5)
    for s in(1,-1):
        P=on(f,[(0,1.085),(s*.012,1.055),(s*.050,1.034),(s*.092,1.048)],.001);mesh('b',tube(P,.0045,20),A(P).min(0)-.02,A(P).max(0)+.02,.003,bo)
        for k in range(3):
            p=A((s*.075,-.425,1.075-.012*k));Q=[p,p+A((s*.16,-.05,.030-.035*k)),p+A((s*.33,-.02,.005-.065*k))];cu=bpy.data.curves.new('v','CURVE');cu.dimensions='3D';cu.bevel_depth=.0028;q=cu.splines.new('NURBS');q.points.add(2)
            for pt,z in zip(q.points,Q):pt.co=(*z,1)
            q.use_endpoint_u=True;q.order_u=3;o=bpy.data.objects.new('v',cu);bpy.context.collection.objects.link(o);cu.materials.append(mat('big','#ffffff',.4))
        C=A((s*.128,-.330,1.185));g=A((0,-1,.0))
        def ec(v,C=C):
            n=v-C;n/=L(n)[:,None];a_=np.arccos(np.clip(n@g,-1,1));sl=np.sqrt((n[:,0]/.20)**2+(n[:,2]/.62)**2);o=mixc(np.tile(srgb('#e2b53a'),(len(v),1)),srgb('#7fae4a'),stp(.5,.2,a_));o=mixc(o,srgb('#1a120a'),stp(.80,.92,a_));return mixc(o,srgb('#050303'),stp(1.05,.9,sl))
        mesh('ojo',ell(C,.072),C-.09,C+.09,.004,mat('ojog','#ffffff',.05,vcol=True,coat=1),ec);u=A((-.32,-1,.42));u/=np.linalg.norm(u);q=C+u*.072;mesh('b',ell(q,(.015,.006,.017)),q-.03,q+.03,.0025,mat('brillo','#ffffff',.3,emit=2.4))
        # párpado altivo
        pr=sub(.008,ell(C,.080),ell(C+A((0,-.07,-.040)),(.085,.09,.066),rot(0,s*10,0)));mesh('parp',inter(pr,plane((0,0,-1),(0,0,1.175)),.01),C-.1,C+.1,.006,fur,lambda v:np.tile(C0*.8,(len(v),1)))
    import math as m;P=[(m.sin(i/40*2*m.pi)*.222,-.035-m.cos(i/40*2*m.pi)*.205,.865-.03*m.cos(i/40*2*m.pi)) for i in range(41)];mesh('collar',tube(P,.026,160),(-.3,-.3,.75),(.3,.25,.96),.008,mat('col','#3b1d55',.45,sheen=.4));mesh('gema',ell((0,-.275,.785),(.045,.024,.055)),(-.08,-.33,.7),(.08,-.2,.87),.006,mat('gema','#e8b23a',.1,metal=1))
if __name__=='__main__':
    reset();gato();bpy.ops.wm.save_as_mainfile(filepath='gato.blend');light((-2.2,-3.4,2.8),(0,0,.8),2.2,150,'#fff1e0');light((2.6,-2.4,1.4),(0,0,.8),2.4,60,'#ffd0b8');light((1.6,2.6,3),(0,0,.8),1.4,220,'#ffc46a');light((-2.4,2.2,2),(0,0,.8),1.4,100,'#7fb0ff');world('#4a2a30',.75);cam((1.5,-5.6,1.45),(0,0,.80),78);render('./gato.png',620,760,36,threads=2)
