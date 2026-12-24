# Une objeto + sombra, recorta y guarda en WebP: junta.py [calidad]
import glob,json,os,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
D='./';C=D+'capas/';O=D+'arte/';W,H=1000,890;Q=int(sys.argv[1]) if len(sys.argv)>1 else 82
lee=lambda p:np.asarray(Image.open(p).convert('RGBA'),np.float32)/255
R=json.load(open(O+'capas.json')) if os.path.exists(O+'capas.json') else {}
R['canvas']=[W,H]
def sombra(n,g):
    if 'lampara-neon' not in n:n=n.replace('-neon-','-clasico-').replace('-lujo-','-clasico-')
    a=lee(C+n+'.s.png');b=lee(C+f'vacio-{g}.s.png');la=gaussian_filter(a[...,:3].mean(-1)*a[...,3],.8);lb=gaussian_filter(b[...,:3].mean(-1)*b[...,3],.8);ok=b[...,3]>.98
    s=np.where(ok,1-la/np.maximum(lb,.02),0);s=np.clip((s-.025)/.975,0,.8);return np.asarray(Image.fromarray(s.astype(np.float32),'F').resize((W,H),Image.BICUBIC)).clip(0,1)
def guarda(im,n,q=Q):im.save(O+n+'.webp','WEBP',quality=q,method=6,alpha_quality=80)
for p in sorted(glob.glob(C+'p-*.o.png')):
    n=os.path.basename(p)[:-6];g={'c':'c','n':'n','r':'r'}[n[-1]]
    o=lee(p);a=o[...,3];s=sombra(n,g)
    if 'lampara' in n:s=s*.5
    A=a+s*(1-a);rgb=np.where(A[...,None]>.001,o[...,:3]*(a/np.maximum(A,.001))[...,None],0)
    A[A<.012]=0;ys,xs=np.where(A>.02);x0,x1,y0,y1=max(0,xs.min()-1),min(W,xs.max()+2),max(0,ys.min()-1),min(H,ys.max()+2)
    im=Image.fromarray((np.dstack([rgb,A])*255+.5).astype(np.uint8),'RGBA').crop((x0,y0,x1,y1));guarda(im,n);R[n]=[int(x0),int(y0),int(x1-x0),int(y1-y0)]
for p in glob.glob(C+'sala-*.png'):
    guarda(Image.open(p).convert('RGBA'),os.path.basename(p)[:-4],Q)
json.dump(R,open(O+'capas.json','w'),separators=(',',':'))
