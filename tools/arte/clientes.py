# Clientes del casino: cabeza de chica.py + ropa de gala propia. clientes.py <g1..g6|elena> [H]
from chica import *
SALA=__name__=='__main__';_ch=chica
def chica(**k): # cejas amables; en la sala miran hacia la cámara, que está en alto
    k['brow']=k.get('brow',0)*.4;k['brow2']=.040 if SALA else .022
    if SALA:g=k.get('gaze',(0,-1,0));k['gaze']=(g[0],-1,g[2]+.20)
    return _ch(**k)
def limpia(aros=True):
    for o in list(bpy.data.objects):
        p=o.parent
        if not aros and (o.name.split('.')[0]=='ficha' or p and p.name.split('.')[0]=='ficha'):bpy.data.objects.remove(o)
def gorro(H,hair,hairl,extra=(),largo=.62,moj=1):
    # pelo corto pegado a la cabeza, con volumen y piezas añadidas
    cap_=sub(.05,ell((0,.10,.16),(.525,.545,.53)),ell((.02,-.60,-.12),(.43,.50,.60)));cap_=sub(.03,cap_,box((0,0,-largo),(1,1,.35)));f_=su(.05,cap_,*extra) if extra else cap_
    gr=lambda p:f_(p)+.006*moj*np.sin(p[...,0]*46+p[...,1]*20)*stp(.0,.3,p[...,2])
    A_,B_=srgb(hair),srgb(hairl)
    def hc(v):w=.5+.5*np.sin(v[:,0]*44+v[:,1]*18+v[:,2]*8);return mixc(np.tile(A_,(len(v),1)),B_,w**2*.6)
    mesh('pelo',gr,(-.85,-.75,-1.3),(.85,1.0,1.0),H,mat('pelo',hair,.5,vcol=True,coat=.06),hc)
def rizos(H,hair,hairl,n=95,r=.13,lar=-.95,sem=3):
    rn=np.random.default_rng(sem);P=[]
    for i in range(n):
        z=1-2*(i+.5)/n;a=i*2.39996;q=A((math.cos(a)*math.sqrt(1-z*z)*.60,.10+math.sin(a)*math.sqrt(1-z*z)*.55,.12+z*.62))
        if q[1]<-.18 and q[2]<.42:continue
        if q[2]<-.1 and q[1]<-.05 and abs(q[0])<.45:continue
        P.append((q,r*(.85+.35*rn.random())))
    if lar<-.6:
        for i in range(34):
            a=rn.uniform(.05,.95)*math.pi;z=rn.uniform(lar,-.35);P.append((A((math.cos(a)*.60,.10+math.sin(a)*.36,z)),r*(.9+.3*rn.random())))
    def f(p):
        d=np.full(p.shape[:-1],1e9)
        for q,s in P:d=np.minimum(d,L(p-q)-s)
        e=ell((0,.12,.14),(.53,.52,.55))(p);h=np.clip(.5+.5*(d-e)/.05,0,1);return d*(1-h)+e*h-.05*h*(1-h)
    f2=sub(.03,f,ell((.0,-.60,-.12),(.37,.50,.56)));A_,B_=srgb(hair),srgb(hairl)
    def hc(v):w=.5+.5*np.sin(v[:,0]*30+v[:,2]*34+v[:,1]*21);return mixc(np.tile(A_,(len(v),1)),B_,w**2*.65)
    mesh('pelo',f2,(-.95,-.75,lar-.25),(.95,.95,.98),H,mat('pelo',hair,.5,vcol=True,coat=.06),hc)
def sombrero(H,col,cinta,ala=.86,copa=.40,alto=.42,z=.42,inc=(-9,0,-6),curva=.06,m=None):
    R=rot(*inc);c=A((0,.07,z));m=m or mat('fieltro',col,.75,sheen=.5,bump=.15,bscale=70)
    def f(p):
        q=(p-c)@R;rh=np.sqrt(q[...,0]**2+q[...,1]**2);al=np.maximum(np.abs(q[...,2]-curva*(rh/ala)**2*np.sign(curva)*1.2)-.018,rh-ala)*.7
        cp=ell((0,0,.02),(copa+.13,copa+.13,alto))(q);cp=np.maximum(cp,-q[...,2]);h=np.clip(.5+.5*(cp-al)/.05,0,1);return al*h*0+np.minimum(al,cp)-.004
    mesh('sombrero',f,c-(1.0,1.0,.45),c+(1.0,1.0,.65),H,m)
    def g(p):q=(p-c)@R;d=ell((0,0,.02),(copa+.145,copa+.145,alto+.015))(q);return np.maximum(d,np.abs(q[...,2]-.085)-.055)
    mesh('cinta',g,c-(.75,.75,.3),c+(.75,.75,.5),H*.9,mat('cinta',cinta,.4,sheen=.4));return c,R
def mano(P,H,sk,ab=0):
    # P: codo, muñeca, punta de los dedos
    e,w,t=(A(q,float) for q in P);d=(t-w)/np.linalg.norm(t-w);lat=np.cross(d,(0,1,.2));lat/=np.linalg.norm(lat);u=(w-e)/np.linalg.norm(w-e)
    pal=w+d*.13;f=su(.05,cap(w-u*.12,w,.078,.060),cap(w,pal,.058,.066),ell(pal,(.075,.055,.075)))
    ded=uni(*[cap(pal+d*.05+lat*(.052-.035*i),pal+d*.20+lat*(.060-.040*i)*(1+ab),.024,.018) for i in range(4)],cap(pal+lat*.06,pal+lat*.13+d*.08,.026,.02))
    q=np.stack([w,t,pal]);mesh('mano',su(.022,f,ded),q.min(0)-.26,q.max(0)+.26,max(.010,H*.55),sk)
def brazos(J,r=(.155,.122,.100)):return [su(.05,cap(a,b,r[0],r[1]),cap(b,c,r[1],r[2])) for a,b,c,_ in J]
def torso(an=1,bar=0):
    return su(.13,cap((-.42*an,.12,-1.04),(.42*an,.12,-1.04),.165),ell((0,.08,-1.34),(.43*an,.265+bar*.4,.40)),ell((0,.10-bar*.7,-1.80),(.315*an+bar*.9,.21+bar,.34+bar*.3)),cap((0,.09,-.78),(0,.1,-1.02),.17,.24))
def lazo(c,z=-.815,y=-.21):
    bt=mat('pajarita',c,.32,coat=.4,sheen=.4);w=lambda p:np.maximum(np.abs(p[...,2]-z)-(.030+np.abs(p[...,0])*.42),np.maximum(np.abs(p[...,0])-.155,np.abs(p[...,1]-y)-.03+np.abs(p[...,0])*.05))*.8-.012
    mesh('pajarita',su(.012,w,ell((0,y-.012,z),(.036,.036,.040))),(-.25,y-.12,z-.16),(.25,y+.12,z+.14),.009,bt)
def traje(J,H,chaq,pant,zap,skin,an=1,bar=0,camisa='#f3ece0',chal=None,solapa=None,corb='#17181b',boton='#e8b23a',falda=-2.42,ab=0,pie=0,estampado=None):
    sk=mat('mano',skin,.45,sss=.35);tor=torso(an,bar);wh=mat('camisa',camisa,.7,sheen=.3,bump=.15,bscale=25)
    hip=su(.12,ell((0,.11-bar*.3,-2.16),(.415*an+bar*.5,.275+bar*.6,.28)),ell((0,.10-bar*.5,-1.88),(.33*an+bar*.7,.225+bar*.8,.2)));mesh('camisa',tor,(-1,-.6-bar,-2.1),(1,.7,-.78),H,wh)
    if corb:mesh('cuello',inter(sub(.01,cap((0,.08,-.4),(0,.08,-1.0),.205,.25),cap((0,.08,-.3),(0,.08,-1.1),.172,.19)),plane((0,-.25,1),(0,.08,-.70)),.012),(-.4,-.4,-1.0),(.4,.4,-.55),.012,wh)
    if chal:
        vb=lambda p:tor(p)-.022;vv=sub(.015,vb,lambda p:np.maximum(np.abs(p[...,0])-(p[...,2]+1.34)*.40,p[...,1]-.1));mesh('chaleco',inter(vv,plane((0,0,1),(0,0,-.92)),.02),(-.8,-.7-bar,-2.2),(.8,.7,-.8),H*.8,mat('chaleco',chal,.6,sheen=.5,bump=.2,bscale=90))
    cu=su(.10,tor,hip);br=brazos(J);ja=su(.06,lambda p:cu(p)-.045,*br);zv=-1.50 if chal else -1.78
    ja=sub(.02,ja,lambda p:np.maximum(np.maximum(np.abs(p[...,0])-np.maximum((p[...,2]-zv)*.36,(-p[...,2]+zv-.06)*.16),p[...,1]-.05),-(p[...,2]+2.6)));ja=sub(.03,ja,cap((0,.05,-.3),(0,.05,-.93),.27,.25));ja=inter(ja,plane((0,0,-1),(0,0,falda)),.02)
    lo=np.min([A(q)[:3] for q in J],(0,1))-.25;hi=np.max([A(q)[:3] for q in J],(0,1))+.25;lo=np.minimum(lo,(-.85,-.65-bar,falda-.1));hi=np.maximum(hi,(.85,.75,-.75))
    # el corte de las muñecas
    mc=mat('chaqueta',chaq,.55,sheen=.55,bump=.12,bscale=70,vcol=bool(estampado));mesh('chaqueta',ja,lo,hi,H,mc,estampado)
    sb=lambda p:cu(p)-.050;so=mat('solapa',solapa or chaq,.3,sheen=.3,coat=.25)
    for s in(1,-1):
        P=on(sb,[(s*x,z) for x,z in((.20,-.93),(.235,-1.06),(.13,-1.34 if not chal else -1.26),(.012,zv))],.0);mesh('solapa',tube(P,lambda t:.012+.050*math.sin(math.pi*min(1,t*.8+.12))**1.2,30),A(P).min(0)-.09,A(P).max(0)+.09,.011,so)
    for z in((zv-.05,zv-.22) if not chal else (zv+.14,zv-.02,zv-.18)):q=on(sb if not chal else (lambda p:tor(p)-.024),[(.02 if not chal else 0,z)],.008)[0];mesh('boton',ell(q,(.028,.016,.028)),q-.06,q+.06,.007,mat('oro',boton,.25,metal=1))
    if corb:lazo(corb)
    for (a,b,c,d) in J:
        u=(A(c)-A(b))/np.linalg.norm(A(c)-A(b));c=A(c,float);mesh('puno',cap(c-u*.03,c+u*.045,.092),c-.18,c+.18,.012,wh);mano((b,c+u*.03,d),H,sk,ab)
    leg=mirror(su(.08,cap((.205*an,.12,-2.25),(.235,.10,-3.25),.205+bar*.25,.150),cap((.235,.10,-3.25),(.255,.15,-4.24),.150,.132)));mesh('pantalon',inter(su(.06,hip,leg),plane((0,0,1),(0,0,-1.95)),.02),(-.85,-.6-bar,-4.45),(.85,.75,-1.7),H,mat('pantalon',pant,.7,sheen=.4,bump=.1,bscale=80))
    zapatos(zap)
def zapatos(z,dy=0,dz=0):
    zp=mirror(su(.05,ell((.262,-.055+dy,-4.415+dz),(.100,.185,.075)),ell((.262,.10+dy,-4.34+dz),(.09,.12,.11))));mesh('zapato',inter(zp,plane((0,0,-1),(0,0,-4.50+dz)),.01),(-.45,-.35+dy,-4.55+dz),(.45,.4+dy,-4.15+dz),.013,mat('zapato',z,.25,coat=.7))
def vestido(J,H,col,skin,an=1,bar=0,vuelo=.62,manga=True,cint=None,pliegues=14,giro=0,guante=None,col2=None,bajo=-4.42,sentada=False,escote=-.93):
    sk=mat('mano',guante or skin,.45,sss=0 if guante else .35);tor=torso(an,bar);tl=mat('vestido',col,.42,sheen=.7,bump=.10,bscale=50,coat=.12);cu=lambda p:tor(p)-.030
    if sentada:
        falda=su(.16,ell((0,.08,-2.18),(.47*an,.33,.36)),mirror(su(.12,cap((.17,.0,-2.22),(.17,-.82,-2.20),.27,.215),cap((.17,-.84,-2.24),(.20,-.90,-3.55),.225,.27))));fb=lambda p,fa=falda:fa(p)+.010*np.sin(p[...,0]*34+p[...,1]*3);falda=inter(fb,plane((0,0,-1),(0,0,-3.62)),.02);lo_,hi_=(-.85,-1.4,-3.75),(.85,.75,-.75)
    else:
        def falda(p):
            z=p[...,2];t=np.clip((-1.88-z)/(-1.88-bajo),0,1);x=p[...,0]-giro*t*t*.5;y=p[...,1]-.10;rh=np.sqrt(x*x+y*y);th=np.arctan2(y,x);r=(.32*an+bar*.8)+(.16*np.sin(np.minimum(t*4,1)*math.pi/2))+(vuelo-.16)*t**1.35;r=r*(1+.055*t*np.sin(th*pliegues+t*2));return np.maximum(np.maximum((rh-r)*.80,z+1.70),bajo-z)
        lo_,hi_=(-1.25,-1.15,bajo-.06),(1.25,1.3,-.75)
    P=[lambda p:inter(cu,plane((0,0,1),(0,0,escote)),.03)(p),falda];br=brazos(J,(.150,.112,.085))
    if manga:P+=br
    v=su(.07,*P);jj=A([[A(q) for q in j[:3]] for j in J]).reshape(-1,3);lo=np.minimum(lo_,jj.min(0)-.22);hi=np.maximum(hi_,jj.max(0)+.22)
    c1,c2=srgb(col),srgb(col2 or col);mesh('vestido',v,lo,hi,H,mat('vestido',col,.42,sheen=.7,bump=.10,bscale=50,coat=.12,vcol=bool(col2)),(lambda q:mixc(np.tile(c1,(len(q),1)),c2,stp(-2.2,bajo+.3,q[:,2]))) if col2 else None)
    pe=mat('piel2',skin,.45,sss=.35);mesh('hombros',su(.05,tor,*([] if manga else br)),lo,hi,H,pe if not guante or manga else pe)
    for (a,b,c,d) in J:mano((b,c,d),H,sk)
    if guante and not manga:
        for (a,b,c,d) in J:mesh('guante',cap(b,c,.125,.092),np.minimum(b,c)-.2,np.maximum(b,c)+.2,.014,sk)
    if cint:
        g=lambda p:np.maximum((lambda q:su(.07,cu,falda)(q)-.016)(p),np.abs(p[...,2]+1.86)-.055);mesh('cinturon',g,(-.8,-.8,-2.0),(.8,.8,-1.72),H*.8,mat('cint',cint,.25,metal=1))
def perlas(m,n=26,r=.026,z=-.80,ra=.235,cae=.16):
    for i in range(n):
        a=i/n*2*math.pi;x=math.cos(a)*ra;y=.075+math.sin(a)*(ra*.98);zz=z-cae*(.5-.5*math.sin(a));bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=r,location=(x,y-.03*(math.sin(a)<0),zz));o=bpy.context.object;o.name='perla';o.data.materials.append(m)
PERLA=lambda:mat('perla','#f6eee2',.18,coat=.8,sss=.1)
def g1(H,busto=False):
    # señor mayor: bombín, bigote blanco, traje de cuadros y reloj de bolsillo
    chica(H=H*.75,estilo='abuelo',hair='#e6e2da',hairl='#ffffff',skin='#e0ac8c',iris='#4a6a86',jaw=1.42,pest=False,labio='#b0635a',bigote='#f1eee8',sombra=0,nariz=1.35,body=False,brow=.5,smile=1,gaze=(.02,-1,.0))
    sombrero(.0085 if busto else H*.8,'#3b2a22','#7a1f2a',ala=.66,copa=.42,alto=.50,z=.44,inc=(-6,3,0),curva=.09)
    c0,c1,c2=srgb('#8b7250'),srgb('#6b5338'),srgb('#b9a076')
    def cuad(v):
        c=np.tile(c0,(len(v),1));fx=np.abs(((v[:,0]*4.4)%1)-.5);fz=np.abs(((v[:,2]*4.4)%1)-.5);c=mixc(c,c1,(fx<.13)*.75);c=mixc(c,c1,(fz<.13)*.75);return mixc(c,c2,((np.abs(fx-.36)<.03)|(np.abs(fz-.36)<.03))*.6)
    J=[((-.47,.12,-1.08),(-.80,.02,-1.60),(-.46,-.44,-1.52),(-.30,-.60,-1.50)),((.47,.12,-1.08),(.70,.12,-1.70),(.72,-.06,-2.16),(.70,-.12,-2.44))]
    if busto:J=[((-.45,.12,-1.08),(-.66,-.04,-1.74),(-.45,-.50,-1.47),(-.36,-.64,-1.22)),((.45,.12,-1.08),(.60,.10,-1.66),(.58,.0,-2.2),(.56,-.05,-2.5))]
    traje(J,H,'#8b7250','#4a3a30','#2a1a14','#e0ac8c',an=1.04,bar=.13,chal='#a8782a',corb='#7a1f2a',solapa='#6b5338',estampado=cuad)
    oro=mat('oro2','#f2c65a',.18,metal=1);es=mat('esfera','#fbf6ea',.3,coat=.6)
    c=A((-.34,-.78,-1.00) if busto else (-.30,-.66,-1.42));R=rot(12,0,14);mesh('reloj',lambda p:np.maximum(L(((p-c)@R)*A((1,0,1)))-.150,np.abs(((p-c)@R)[...,1])-.035)-.012,c-.25,c+.25,.009,oro);u=c+R@A((0,-.045,0));mesh('esf',lambda p:np.maximum(L(((p-u)@R)*A((1,0,1)))-.125,np.abs(((p-u)@R)[...,1])-.012),u-.2,u+.2,.008,es)
    for a,l in((35,.095),(-80,.065)):d=R@A((math.sin(math.radians(a)),0,math.cos(math.radians(a))));q=u+R@A((0,-.016,0));mesh('aguja',cap(q,q+d*l,.009),q-.14,q+.14,.006,mat('ag','#1a1210',.4))
    w=u+R@A((0,.04,.175));mesh('corona',ell(w,(.03,.03,.035)),w-.06,w+.06,.007,oro);P=[w,w+A((.10,.05,-.14)),A((.05,-.42,-1.80)),A((.20,-.36,-1.72))];mesh('cadena',tube(P,.012,40),A(P).min(0)-.05,A(P).max(0)+.05,.008,oro)
def g2(H,sentada=True):
    # señora elegante con pamela, vestido turquesa y perlas
    chica(H=H*.75,estilo='calva',hair='#1f1614',hairl='#5a4a44',skin='#7d4c33',iris='#3a2015',labio='#8e1f3a',body=False,brow=.25,smile=1,gaze=(-.06,-1,-.02),aro='#e8b23a',nariz=1.12,sombra=.5)
    gorro(H*.8,'#241a18','#5d4d47',(ell((0,.52,-.16),(.24,.22,.22)),))
    c,R=sombrero(H*.8 if sentada else .0085,'#0f6f73','#f1e3c2',ala=.98 if sentada else .76,copa=.40,alto=.36,z=.40,inc=(-13,9,0),curva=.10)
    fl=mat('flor','#f3d9c8',.6,sheen=.5);cc=c+R@A((.46,-.27,-.05) if not sentada else (.50,-.24,-.07))
    for i in range(6):a=i*math.pi/3;q=cc+R@A((math.cos(a)*.085,-.02,math.sin(a)*.085));mesh('petalo',ell(q,(.072,.045,.072)),q-.1,q+.1,.012,fl)
    q=cc+R@A((0,-.05,0));mesh('petalo',ell(q,(.045,.04,.045)),q-.07,q+.07,.01,mat('oro2','#f2c65a',.2,metal=1))
    J=[((-.46,.12,-1.08),(-.66,-.02,-1.66),(-.24,-.52,-1.92),(-.02,-.66,-1.98)),((.46,.12,-1.08),(.66,.0,-1.66),(.30,-.50,-1.98),(.10,-.68,-2.02))] if sentada else [((-.46,.12,-1.08),(-.66,.10,-1.66),(-.36,-.30,-1.90),(-.16,-.38,-1.92)),((.46,.12,-1.08),(.66,.10,-1.66),(.36,-.30,-1.95),(.16,-.38,-1.98))]
    vestido(J,H,'#12868a','#7d4c33',an=.98,bar=.03,sentada=sentada,cint='#e8b23a',col2='#0b5c66');perlas(PERLA(),n=24,ra=.205,z=-.70,cae=.10)
    if sentada:zapatos('#e8b23a',dy=-1.02,dz=.72)
def g3(H):
    # él: esmoquin color marfil, piel oscura
    chica(H=H*.75,estilo='calva',hair='#17100e',hairl='#33251f',skin='#5f3a28',iris='#2a160e',jaw=1.32,pest=False,labio='#7a3f38',body=False,brow=.35,smile=2,gaze=(.10,-1,0),nariz=1.35,sombra=0);limpia(False)
    gorro(H*.8,'#17100e','#2c201b',(ell((0,-.02,.56),(.40,.36,.16)),),largo=.36,moj=2);bm=mat('barba','#1a120f',.7)
    J=[((-.50,.12,-1.08),(-.74,.10,-1.68),(-.52,-.30,-1.86),(-.36,-.46,-1.84)),((.50,.12,-1.08),(.78,.02,-1.62),(.62,-.42,-1.42),(.58,-.58,-1.30))]
    traje(J,H,'#efe4cd','#1c1a22','#111015','#5f3a28',an=1.10,solapa='#1c1a22',corb='#7a1426');copa(A((.55,-.64,-1.20)),'#e9b84a')
def copa(c,liq,s=1):
    cr=mat('cristal','#eaf4f6',.05,coat=1,alpha=.55);R=.075*s
    mesh('copa',lambda p:np.minimum(np.maximum(np.sqrt((p[...,0]-c[0])**2+(p[...,1]-c[1])**2)-(R*.55+(p[...,2]-c[2])*.18),np.abs(p[...,2]-c[2]-.11)-.13),cap(c-(0,0,.02),c-(0,0,.20),.012)(p)),c-.25*s,c+.32*s,.012,cr);mesh('liq',lambda p:np.maximum(np.sqrt((p[...,0]-c[0])**2+(p[...,1]-c[1])**2)-(R*.60+(p[...,2]-c[2])*.19),np.abs(p[...,2]-c[2]-.07)-.075),c-.2,c+.25,.012,mat('champ',liq,.15,coat=1,emit=.25))
def g4(H):
    # ella: pelirroja de rizos, vestido esmeralda, con curvas
    chica(H=H*.75,estilo='calva',hair='#7a2c14',hairl='#c8602c',skin='#f0c8ae',iris='#3f7a52',labio='#b32634',body=False,brow=.35,smile=2,gaze=(-.12,-1,0),aro='#1f6b4a',jaw=1.12);rizos(H*.8,'#8a3416','#d8713a',lar=-.80)
    J=[((-.49,.12,-1.08),(-.80,.06,-1.62),(-.62,-.38,-1.44),(-.56,-.54,-1.30)),((.49,.12,-1.08),(.76,.12,-1.68),(.46,-.24,-1.94),(.28,-.36,-1.96))]
    vestido(J,H,'#14704f','#f0c8ae',an=1.16,bar=.08,vuelo=.56,cint='#e8b23a',col2='#0c4a3a');copa(A((-.53,-.62,-1.20)),'#e9b84a')
def g5(H):
    # la que baila: melena negra corta, vestido dorado con vuelo y los brazos arriba
    chica(H=H*.75,estilo='bob',hair='#120f14',hairl='#3a3444',skin='#e2b48c',iris='#2e1c12',labio='#c0302c',body=False,brow=.55,smile=2,gaze=(.05,-1,.05),aro='#d9a63a')
    J=[((-.45,.12,-1.06),(-.88,.10,-.72),(-.74,-.02,-.08),(-.66,-.04,.20)),((.45,.12,-1.06),(.92,.10,-1.18),(1.22,-.06,-.72),(1.34,-.10,-.46))]
    vestido(J,H,'#e2a32c','#e2b48c',an=.95,vuelo=.74,cint='#7a1426',pliegues=11,giro=.55,col2='#b8541c',bajo=-4.12);zapatos('#7a1426')
    pe=mat('piel3','#e2b48c',.45,sss=.3);mesh('tobillo',mirror(cap((.24,.10,-3.9),(.262,.12,-4.34),.085,.06)),(-.45,-.1,-4.45),(.45,.35,-3.8),.014,pe)
def g6(H):
    # turista: sombrero de paja, camisa de flores bajo la americana y cámara al cuello
    chica(H=H*.75,estilo='calva',hair='#8a5a2c',hairl='#c98f4a',skin='#eab08e',iris='#4a7a9a',jaw=1.30,pest=False,labio='#b8655a',body=False,brow=.7,smile=2,gaze=(-.10,-1,0),nariz=1.25,sombra=0);limpia(False)
    gorro(H*.8,'#8a5a2c','#c98f4a',largo=.40,moj=2);sombrero(H*.8,'#e5c98a','#1f6b8a',ala=.80,copa=.40,alto=.40,z=.42,inc=(-14,0,0),curva=.07,m=mat('paja','#e5c98a',.85,bump=.8,bscale=26))
    rn=np.random.default_rng(5);F=[(rn.uniform(-.5,.5),rn.uniform(-2.0,-.9),rn.integers(3)) for _ in range(46)];K=[srgb(c) for c in('#d8413a','#f2b63a','#f6efe0')];b0=srgb('#1f7f8f')
    J=[((-.50,.12,-1.08),(-.80,.02,-1.62),(-.30,-.52,-1.56),(-.16,-.62,-1.48)),((.50,.12,-1.08),(.80,.02,-1.62),(.30,-.52,-1.56),(.16,-.62,-1.48))]
    traje(J,H,'#d9c7a2','#8a7a5c','#6b4426','#eab08e',an=1.12,bar=.10,camisa='#1f7f8f',corb=None,solapa='#cbb68c')
    for o in bpy.data.objects:
        if o.name.split('.')[0] in('camisa','cuello'):
            v=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',v);v=v.reshape(-1,3);c=np.tile(b0,(len(v),1))
            for x,z,k in F:c=mixc(c,K[k],stp(.075,.06,np.sqrt((v[:,0]-x)**2+(v[:,2]-z)**2)*(1+.25*np.sin(5*np.arctan2(v[:,2]-z,v[:,0]-x)))))
            a=o.data.color_attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.concatenate([c,np.ones((len(c),1))],1).astype(np.float32).ravel());o.data.materials.clear();o.data.materials.append(mat('flores','#1f7f8f',.7,vcol=True,sheen=.2))
    neg=mat('camara','#1d1d22',.35,coat=.4);pl=mat('plata','#d6d6dc',.2,metal=1);c=A((0,-.66,-1.44));mesh('camara',su(.01,box(c,(.20,.085,.125),.03),box(c+(0,0,.14),(.07,.06,.045),.02)),c-.35,c+.35,.011,neg);mesh('camara2',box(c+(0,0,.105),(.203,.088,.028),.01),c-.35,c+.35,.011,pl)
    mesh('objetivo',cap(c+(0,-.08,-.01),c+(0,-.19,-.01),.090),c-(.2,.35,.2),c+(.2,.1,.2),.010,neg);mesh('lente',ell(c+(0,-.265,-.01),(.072,.03,.072)),c-(.15,.36,.15),c+(.15,-.15,.15),.008,mat('lente','#2a4a7a',.05,coat=1))
    for s in(1,-1):P=[c+(s*.19,.0,.06),A((s*.24,-.42,-1.12)),A((s*.22,-.20,-.88)),A((s*.16,.16,-.78))];mesh('correa',tube(P,.018,24),A(P).min(0)-.05,A(P).max(0)+.05,.012,mat('correa','#7a3a1c',.6))
def elena(H,busto=False):
    # la abuela: la cara de Corina con canas recogidas en ondas, perlas y vestido oscuro
    chica(H=H*.75,hair='#b9b2aa',hairl='#f4f1ec',skin='#e0ac90',labio='#a02238',body=False,brow=.15,smile=1,gaze=(.04,-1,.01),aro='#7a1426',sombra=.55)
    J=[((-.46,.12,-1.08),(-.68,.10,-1.68),(-.4,-.2,-1.95),(-.2,-.3,-1.95)),((.46,.12,-1.08),(.68,.10,-1.68),(.4,-.2,-1.95),(.2,-.3,-1.95))]
    vestido(J,H,'#4a0f22','#e0ac90',cint='#e8b23a',escote=-.98);perlas(PERLA(),n=24,ra=.205,z=-.66,cae=.09);perlas(PERLA(),n=28,ra=.225,z=-.75,cae=.13)
QUIEN=dict(g1=g1,g2=g2,g3=g3,g4=g4,g5=g5,g6=g6,elena=elena)
D=__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/'
if __name__=='__main__':
    n=sys.argv[1];H=float(sys.argv[2]) if len(sys.argv)>2 else .024;t=time.time();reset();QUIEN[n](H);bpy.ops.wm.save_as_mainfile(filepath=D+f'c-{n}.blend');print('modelo',n,round(time.time()-t,1),flush=True)
    if len(sys.argv)>3:sys.exit()
    light((-2.6,-5,1.5),(0,0,-1.8),3,520,'#fff1e0');light((3.4,-4,0),(0,0,-1.8),3,200,'#ffd0b8');light((1.8,3.4,2.2),(0,0,-1.5),2,420,'#ffc46a');light((-2.6,3,1.2),(0,0,-1.5),2,200,'#7fb0ff');world('#4a2a30',.75)
    cam((2.2,-13,-1.2),(0,0,-1.93),62);render(D+f'c-{n}.png',420,620,10,threads=2)
