from kit import *
import sys
def chica(H=.016,skin='#d99a78',hair='#4a2317',hairl='#8a4a2a',iris='#482a1b',vest='#8f1426',gaze=(0,-1,.02),smile=1,body=True,brow=0,estilo='ondas',jaw=1,pest=True,labio='#b32634',camisa='#f3ece0',lazo='#17181b',bigote=None,gafas=False,sombra=.42,brow2=0,nariz=1,aro=None):
    sk=mat('piel',skin,.42,sss=.35,vcol=True,coat=.05);S0=srgb(skin)
    ex,ey,ez,er=.178,-.325,.02,.15
    hd=su(.14,ell((0,.05,.13),(.47,.5,.5)),ell((0,-.11,-.13),(.375*(1+(jaw-1)*.5),.36,.41)),ell((0,-.275,-.46),(.10*jaw**2,.09*jaw,.08*jaw)))
    ck=mirror(ell((.215,-.30,-.15),(.15,.13,.13)));hd=su(.10,hd,ck)
    hd=sub(.07,hd,mirror(ell((ex,-.50,ez+.01),(.15,.10,.12))))
    nose=su(.03,cap((0,-.43,.04),(0,-.515-.03*(nariz-1),-.115),.022*nariz,.043*nariz),mirror(ell((.036*nariz,-.475,-.128),(.028*nariz,.034*nariz,.024*nariz))));hd=su(.045,hd,nose)
    lid=sub(.012,mirror(ell((ex,ey,ez),er+.013)),mirror(ell((ex+.004,ey-.16,ez-.016),(.128,.14,.080),rot(0,-9,0))))
    face=su(.03,hd,lid)
    ears=mirror(su(.02,ell((.47,.06,-.03),(.045,.085,.12),rot(0,8,-18))));face=su(.03,face,ears)
    neck=cap((0,.06,-.40),(0,.09,-.95),.145,.165);full=su(.06,face,neck)
    LP=srgb('#c4525a')
    def fc(v):
        c=np.tile(S0,(len(v),1));b=np.exp(-((np.abs(v[:,0])-.27)**2/.012+(v[:,2]+.13)**2/.010))*(v[:,1]<-.1);c=mixc(c,srgb('#e0675a'),b*.42)
        n=np.exp(-(v[:,0]**2/.004+(v[:,2]+.115)**2/.004))*(v[:,1]<-.44);c=mixc(c,srgb('#dd6f5c'),n*.3)
        # sombra de ojos
        d=np.abs(v[:,0])-ex;s=np.exp(-(d*d/.012+(v[:,2]-ez-.10)**2/.0035))*(v[:,1]<-.25);c=mixc(c,srgb('#7a2f2c'),s*sombra);return c
    if smile==2: # sonrisa abierta
        mzz=-.275;hol=ell((0,-.47,mzz),(.150,.20,.085));full=sub(.012,full,inter(hol,plane((0,0,1),(0,0,mzz+.028)),.02));f1=fc
        def fc(v,f1=f1):
            return mixc(f1(v),srgb('#5a1218'),stp(.006,-.012,inter(ell((0,-.47,mzz),(.152,.21,.087)),plane((0,0,1),(0,0,mzz+.030)),.02)(v)))
    mesh('cara',full,(-.62,-.62,-1.0),(.62,.62,.70),H*.8,sk,fc)
    # ojos
    g=A(gaze,float);g/=np.linalg.norm(g);em=mat('ojo','#ffffff',.06,vcol=True,coat=1)
    for s in(-1,1):
        C=A((s*ex,ey,ez))
        def ec(v,C=C):
            n=v-C;n/=L(n)[:,None];a=np.arccos(np.clip(n@g,-1,1));I=srgb(iris);dn=n[:,2]
            c=np.tile(srgb('#f4ece4'),(len(v),1));up=stp(.0,.6,n[:,2]);c=mixc(c,srgb('#b9a49c'),up*.7)
            ring=stp(.66,.61,a);c=mixc(c,srgb('#22140c'),ring);inn=stp(.59,.50,a);ic=mixc(np.tile(I,(len(v),1)),np.clip(I*2.6+.05,0,1),stp(.25,-.35,dn));c=mixc(c,ic,inn);c=mixc(c,srgb('#060404'),stp(.31,.27,a));return c
        mesh('ojo',ell(C,er),C-er*1.1,C+er*1.1,.006,em,ec)
        w=mat('brillo','#ffffff',.3,emit=2.2);u=A((-.30,-1,.33));u/=np.linalg.norm(u);q=C+u*(er+.002);mesh('br',ell(q,(.022,.010,.026)),q-.04,q+.04,.003,w)
        # raya y pestañas
        ln=mat('raya','#120807',.35);P=[]
        for t in np.linspace(0,1,13):
            a=math.pi*(1.02-1.0*t);x=.126*math.cos(a);z=.080*math.sin(a);x,z=x*math.cos(.16)-z*math.sin(.16)*0,z+x*.16
            x*=1 if s>0 else 1;v=A((s*(ex+.004+x)-s*ex,0,z-.016));rr=er+.014;yy=-math.sqrt(max(rr*rr-v[0]**2-v[2]**2,.0001));P.append(C+A((v[0],yy,v[2])))
        
        for k,(t0,dx,dz) in enumerate(((.55,.004,.045),(.70,.016,.046),(.83,.030,.042)) if pest else ()):
            q=P[int(t0*12)];lo=A((s*dx,-.022,dz));Q=[q,q+lo*.55+A((0,-.006,-.004)),q+lo];mesh('pest',tube(Q,lambda t:.0075*(1-t)+.0012,10),A(Q).min(0)-.02,A(Q).max(0)+.02,.0035,ln)
        if pest:P.append(P[-1]+A((s*.034,.018,.036)));f=tube(P,lambda t:.005+.0105*min(1,t*1.7)*(1 if t<.93 else (1-t)/.07),60);lo=A(P).min(0)-.05;hi=A(P).max(0)+.05;mesh('raya',f,lo,hi,.0055,ln)
        # cejas
        bp=on(hd,[(s*.082,.222+brow*.02+brow2),(s*.16,.254+brow*.05),(s*.25,.258+brow*.05),(s*.33,.205)],.004);f=tube(bp,lambda t:(.020*(1-t)**.55)*(.75+.25*min(1,t*6))+.004,40);mesh('ceja',f,A(bp).min(0)-.06,A(bp).max(0)+.06,.007,mat('ceja',hair,.6))
    # boca
    lip=mat('labios',labio,.28,coat=.5,sss=.2);mz=-.285
    if smile==1:
        U=on(hd,[(-.135,mz+.035),(-.07,mz+.012),(-.022,mz+.018),(0,mz+.008),(.022,mz+.018),(.07,mz+.014),(.15,mz+.052)],.0);D_=on(hd,[(-.125,mz+.03),(-.07,mz-.016),(0,mz-.030),(.07,mz-.014),(.14,mz+.045)],.0)
        mesh('lu',tube(U,lambda t:.0045+.017*math.sin(math.pi*min(1,max(0,t)))**.8,40),A(U).min(0)-.05,A(U).max(0)+.05,.0055,lip);mesh('ld',tube(D_,lambda t:.0035+.0225*math.sin(math.pi*t)**1.1,40),A(D_).min(0)-.05,A(D_).max(0)+.05,.0055,lip)
    if smile==2:
        te=mat('dientes','#fbf6ee',.25,coat=.6);tt=inter(ell((0,-.40,mzz),(.140,.075,.075)),plane((0,0,1),(0,0,mzz+.024)),.01);tt=inter(tt,plane((0,0,-1),(0,0,mzz-.018)),.012);mesh('dientes',tt,(-.2,-.55,-.42),(.2,-.25,-.18),.006,te)
        ln_=mat('lengua','#d9606a',.4,coat=.3);mesh('leng',ell((0,-.385,mzz-.062),(.085,.07,.030)),(-.15,-.5,-.42),(.15,-.28,-.28),.006,ln_)
        U=on(hd,[(-.158,mzz+.040),(-.08,mzz+.030),(-.02,mzz+.034),(0,mzz+.026),(.02,mzz+.034),(.08,mzz+.030),(.158,mzz+.040)]);D_=on(hd,[(-.152,mzz+.030),(-.115,mzz-.038),(-.05,mzz-.082),(0,mzz-.092),(.05,mzz-.082),(.115,mzz-.038),(.152,mzz+.030)])
        mesh('lu',tube(U,lambda t:.005+.012*math.sin(math.pi*t)**.7,40),A(U).min(0)-.05,A(U).max(0)+.05,.0055,lip);mesh('ld',tube(D_,lambda t:.005+.015*math.sin(math.pi*t)**1.2,40),A(D_).min(0)-.05,A(D_).max(0)+.05,.0055,lip)
    if smile==3: # preocupada
        U=on(hd,[(-.085,mz-.010),(-.04,mz+.012),(0,mz+.012),(.05,mz+.014),(.10,mz-.004)]);D_=on(hd,[(-.07,mz-.016),(0,mz-.012),(.08,mz-.010)]);mesh('lu',tube(U,lambda t:.004+.013*math.sin(math.pi*t)**.8,40),A(U).min(0)-.05,A(U).max(0)+.05,.0055,lip);mesh('ld',tube(D_,lambda t:.004+.018*math.sin(math.pi*t)**1.1,40),A(D_).min(0)-.05,A(D_).max(0)+.05,.0055,lip)
    if bigote:
        bm=mat('bigote',bigote,.6)
        for s in(1,-1):P=on(hd,[(s*.004,-.195),(s*.07,-.200),(s*.15,-.235),(s*.215,-.215),(s*.235,-.165)],.012);mesh('bigote',tube(P,lambda t:.040*(1-t)**.6+.006,40,groove=(.10,5,1,4)),A(P).min(0)-.07,A(P).max(0)+.07,.007,bm)
    if gafas:
        gm=mat('montura','#d9a63a',.2,metal=1);gl_=mat('cristal','#ffffff',.02,trans=1,ior=1.05,alpha=.18)
        for s in(1,-1):
            C=A((s*.185,-.565,-.005));R_=.148;wp=[C+A((math.cos(a)*R_,s*0+abs(math.cos(a))*.02,math.sin(a)*R_*.92)) for a in np.linspace(0,2*math.pi,33)];mesh('gafa',tube(wp,.0085,64),C-.2,C+.2,.0055,gm);T=[C+A((s*R_,.02,.02)),A((s*.46,-.25,.03)),A((s*.50,.0,.02))];mesh('pat',tube(T,.0075,20),A(T).min(0)-.04,A(T).max(0)+.04,.0055,gm)
        T=[A((-.042,-.560,.005)),A((0,-.575,.022)),A((.042,-.560,.005))];mesh('pte',tube(T,.0075,20),A(T).min(0)-.04,A(T).max(0)+.04,.0055,gm)
    # pelo
    HB,HLt=srgb(hair),srgb(hairl)
    hm=mat('pelo',hair,.42,vcol=True,coat=.08)
    if estilo is None:HB=None
    cap_=sub(.05,ell((0,.10,.16),(.525,.545,.53)),ell((.02,-.60,-.12),(.43,.50,.60)));cap_=sub(.03,cap_,box((0,0,-.62),(1,1,.35)))
    st=[]
    def s_(P,r0,r1,r2):st.append(tube(P,lambda t:(r0+(r1-r0)*min(1,t*3)) if t<.34 else r1+(r2-r1)*((t-.34)/.66)**1.6,30,groove=(.085,5,len(st)*1.7,5)))
    if estilo=='ondas':
        # lado ancho: sale de la raya, cruza la frente y cae en ondas
        s_([(.13,-.34,.60),(-.12,-.47,.50),(-.36,-.38,.30),(-.51,-.18,.02),(-.60,-.15,-.26),(-.48,-.26,-.50),(-.58,-.22,-.74),(-.44,-.30,-.94),(-.52,-.26,-1.10)],.05,.115,.025)
        s_([(.14,-.28,.63),(-.15,-.38,.60),(-.42,-.26,.38),(-.58,-.04,.05),(-.71,-.02,-.26),(-.60,-.12,-.52),(-.74,-.06,-.78),(-.60,-.16,-1.0),(-.68,-.10,-1.18)],.06,.135,.025)
        s_([(.14,-.18,.66),(-.18,-.22,.66),(-.46,-.08,.42),(-.62,.12,.05),(-.76,.14,-.28),(-.66,.06,-.58),(-.80,.10,-.84),(-.68,.02,-1.06),(-.74,.02,-1.2)],.06,.145,.03)
        s_([(.13,-.02,.68),(-.2,.0,.68),(-.46,.16,.42),(-.56,.30,.0),(-.60,.30,-.4),(-.52,.26,-.8)],.07,.15,.05)
        # lado corto: detrás de la oreja
        s_([(.13,-.34,.60),(.28,-.40,.46),(.42,-.28,.27),(.505,-.08,.12),(.55,.10,-.10),(.62,.12,-.36),(.52,.02,-.60),(.60,-.02,-.82),(.50,-.10,-1.02)],.04,.085,.025)
        s_([(.13,-.24,.64),(.33,-.28,.52),(.49,-.10,.30),(.58,.12,.02),(.72,.16,-.28),(.62,.06,-.56),(.76,.04,-.82),(.62,-.04,-1.02),(.68,-.02,-1.18)],.05,.125,.025)
        s_([(.12,-.08,.67),(.36,-.06,.56),(.52,.12,.28),(.58,.28,-.05),(.60,.28,-.45),(.55,.22,-.85)],.06,.14,.05)
        back=su(.1,ell((0,.34,-.1),(.50,.28,.62)),ell((0,.34,-.65),(.52,.22,.42)))
        hf=su(.022,cap_,back,*st)
        def hc(v):
            a=np.arctan2(v[:,1]-.05,v[:,0]-.1);w=.5+.5*np.sin(v[:,0]*38+v[:,2]*9+np.sin(v[:,2]*7)*2+v[:,1]*22);c=mixc(np.tile(HB,(len(v),1)),HLt,(w**2*.5)*stp(-1.2,.5,v[:,2])+.12);tip=stp(-.55,-1.15,v[:,2]);return mixc(c,HLt,tip*.45)
        mesh('pelo',hf,(-1.0,-.62,-1.32),(.98,.72,.82),H*.8,hm,hc)
    elif estilo=='bob':
        out=su(.05,ell((0,.08,.17),(.555,.565,.53)),ell((0,.13,-.12),(.575,.50,.46)));out=inter(out,plane((0,-.28,-1),(0,0,-.42)),.03);out=sub(.035,out,su(.06,ell((.02,-.62,-.20),(.375,.46,.56)),ell((.02,-.6,-.55),(.36,.55,.4))))
        fl=[tube(P,lambda t:.030+.085*math.sin(math.pi*min(1,t*.80+.12))**.7,30,groove=(.035,4,q,1)) for q,P in enumerate(([(-.14,-.32,.62),(.10,-.50,.47),(.32,-.44,.24),(.46,-.33,.0),(.50,-.29,-.22),(.44,-.33,-.42)],[(-.14,-.22,.67),(.18,-.36,.57),(.42,-.28,.30),(.55,-.16,.0),(.57,-.13,-.24),(.52,-.16,-.46)],[(-.14,-.30,.62),(-.30,-.40,.46),(-.44,-.32,.20),(-.51,-.24,-.05),(-.52,-.24,-.26),(-.46,-.28,-.43)]))]
        f_=su(.05,out,*fl);gr=lambda p:f_(p)+.0035*np.sin(np.arctan2(p[...,1]-.08,p[...,0])*34)*stp(.6,.3,p[...,2])
        def hc(v):w=.5+.5*np.sin(np.arctan2(v[:,1]-.08,v[:,0])*30+np.sin(v[:,2]*6));return mixc(np.tile(HB,(len(v),1)),HLt,w**2*.6)
        mesh('pelo',gr,(-.75,-.62,-.62),(.75,.72,.82),H*.7,hm,hc)
    elif estilo=='abuelo':
        sd=su(.05,mirror(ell((.44,.14,.08),(.085,.27,.21),rot(0,-10,0))),ell((0,.38,.06),(.45,.22,.30)),*[mirror(tube([(.415,-.17,.02+.08*q),(.505,.04,.05+.10*q),(.49,.28,.02+.10*q)],.050,12,groove=(.12,5,q,3))) for q in range(3)]);tp_=[tube([(-.44+.012*q,.02+.10*q,.36+.01*q),(-.28,-.12+.12*q,.555-.01*q),(.02,-.14+.13*q,.635-.012*q),(.34,-.02+.12*q,.50-.01*q)],lambda t:.052*math.sin(math.pi*min(1,t*.85+.13))**.6+.004,20,groove=(.12,5,q,3)) for q in range(5)]
        def hc(v):w=.5+.5*np.sin(v[:,0]*40+v[:,2]*30);return mixc(np.tile(HB,(len(v),1)),HLt,w*.5)
        mesh('pelo',su(.02,sd,*tp_),(-.75,-.62,-.5),(.75,.72,.82),.010,hm,hc)
    # horquilla dorada con una pica
    if body:
        gold=mat('oro','#e8b23a',.22,metal=1)
        sh=uni(cap((-.42,.12,-1.17),(.42,.12,-1.17),.17));tor=su(.12,sh,ell((0,.09,-1.45),(.46,.27,.55)),cap((0,.09,-.9),(0,.1,-1.15),.17,.24));arm=mirror(cap((.50,.12,-1.20),(.60,.14,-1.9),.155,.13));tb=su(.08,tor,arm)
        white=mat('camisa',camisa,.7,sheen=.3,bump=.15,bscale=25)
        col=mirror(box((.115,-.13,-.86),(.105,.022,.075),.02,rot(28,-26,22)));mesh('camisa',tb,(-.85,-.4,-1.9),(.85,.6,-.92),H,white);mesh('cuello',uni(col,inter(sub(.01,cap((0,.08,-.5),(0,.08,-1.05),.205,.23),cap((0,.08,-.4),(0,.08,-1.2),.175,.19)),plane((0,-.25,1),(0,.08,-.80)),.012)),(-.4,-.4,-1.1),(.4,.4,-.7),.009,white)
        vb=lambda p:tor(p)-.028
        vv=sub(.015,vb,lambda p:np.maximum(np.abs(p[...,0])-(p[...,2]+1.52)*.40,p[...,1]-.1));vv=sub(.02,vv,mirror(ell((.60,.12,-1.22),(.20,.5,.30))));vv=inter(vv,plane((0,0,1),(0,0,-1.03)),.02)
        mesh('chaleco',vv,(-.62,-.4,-1.9),(.62,.6,-.9),.012,mat('chaleco',vest,.55,sheen=.5,bump=.25,bscale=90))
        E=[(s*x,z) for s in(1,) for x,z in((.205,-1.02),(.11,-1.24),(.004,-1.515))]
        for s in(1,-1):
            P=on(vb,[(s*x,z) for x,z in((.225,-1.0),(.17,-1.10),(.09,-1.29),(.004,-1.51))],.004);mesh('ribete',tube(P,.0095,40),A(P).min(0)-.03,A(P).max(0)+.03,.006,gold)
        for z in(-1.60,-1.74):
            q=on(vb,[(0,z)],.008)[0];mesh('boton',ell(q,(.026,.014,.026)),q-.05,q+.05,.005,gold)
        # pajarita
        bt=mat('pajarita',lazo,.32,coat=.4,sheen=.4);y=-.235;w=lambda p:np.maximum(np.abs(p[...,2]+.945)-(.030+np.abs(p[...,0])*.42),np.maximum(np.abs(p[...,0])-.155,np.abs(p[...,1]-y)-.03+np.abs(p[...,0])*.05))*.8-.012
        mesh('pajarita',su(.012,w,ell((0,y-.012,-.945),(.036,.036,.040))),(-.25,-.36,-1.1),(.25,-.12,-.8),.007,bt)
    if estilo!='abuelo':
      for s in(1,-1):chip((s*.505,.01,-.235),.062,.02,(s*.45,-1,.05),aro or vest)
def sube(d=.13):
    for o in bpy.data.objects:
        if o.name.split('.')[0] in('camisa','cuello','chaleco','ribete','boton','pajarita'):o.location.z+=d
def escena(w='#4a2a30'):
    light((-2.2,-3.4,1.8),(0,0,-.3),2.4,230,'#fff1e0');light((2.8,-2.6,.4),(0,0,-.3),2.6,90,'#ffd0b8');light((1.6,2.6,2.2),(0,0,0),1.4,260,'#ffc46a');light((-2.4,2.2,1.2),(0,0,0),1.4,120,'#7fb0ff');world(w,.75)
REPARTO={'chica':{},'feliz':dict(smile=2,brow=.4),'preocupada':dict(smile=3,brow=-.1,brow2=.035,gaze=(-.12,-1,-.02)),
'rival':dict(estilo='bob',hair='#cdbb98',hairl='#f5ead0',skin='#ecc4a8',iris='#3d6f9e',vest='#3b1d55',camisa='#1c1524',lazo='#d9a63a',labio='#6d1238',brow2=-.030,brow=.35,sombra=.75,gaze=(.10,-1,-.03),aro='#3b1d55'),
'abuelo':dict(estilo='abuelo',hair='#cfcac2',hairl='#f4f1ea',skin='#c98d6a',iris='#6b4a2a',jaw=1.35,pest=False,labio='#b0635a',bigote='#dcd7ce',gafas=True,sombra=0,nariz=1.45,vest='#1f3d33',brow=.3)}
if __name__=='__main__':
    n=sys.argv[1] if len(sys.argv)>1 else 'chica';reset();t=time.time();chica(**REPARTO[n]);sube();bpy.ops.wm.save_as_mainfile(filepath=f'{n}.blend');print('modelo',round(time.time()-t,1));escena();cam((.55,-6.2,.05),(0,0,-.42),82);render(f'./{n}.png',760,860,40)
