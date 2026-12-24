# Une objeto y sombra (cada estilo la suya) y guarda en arte2/: junta3.py
import glob,json,os,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,label,binary_dilation
C='./capas3/';V='./capas/';O='./arte/';W,H=1000,890
lee=lambda p:np.asarray(Image.open(p).convert('RGBA'),np.float32)/255
R={'canvas':[W,H]}
ORDEN=[l for l in open('sala3.py') if l.startswith('ORDEN=')][0].split('=',1)[1]
def sombra(n,g):
    a=lee(C+n+'.s.png');b=lee(V+f'vacio-{g}.s.png');la=gaussian_filter(a[...,:3].mean(-1)*a[...,3],.8);lb=gaussian_filter(b[...,:3].mean(-1)*b[...,3],.8);ok=b[...,3]>.98
    s=np.where(ok,1-la/np.maximum(lb,.02),0);s=np.clip((s-.03)/.97,0,.8);
    # fuera el grano suelto de la sombra: solo quedan las manchas de verdad
    L_,k=label(gaussian_filter(s,2.5)>.03);t=np.bincount(L_.ravel());t[0]=0;m=np.isin(L_,np.where(t>260)[0]);s=s*gaussian_filter(binary_dilation(m,iterations=5).astype(np.float32),2)
    return np.asarray(Image.fromarray(s.astype(np.float32),'F').resize((W,H),Image.BICUBIC)).clip(0,1)
for p in sorted(glob.glob(C+'p-*.o.png')):
    n=os.path.basename(p)[:-6];o=lee(p);a=o[...,3];s=sombra(n,n[-1])
    if 'lampara' in n:s=s*.5
    A=a+s*(1-a);rgb=np.where(A[...,None]>.001,o[...,:3]*(a/np.maximum(A,.001))[...,None],0)
    A[A<.012]=0;ys,xs=np.where(A>.025);x0,x1,y0,y1=max(0,xs.min()-1),min(W,xs.max()+2),max(0,ys.min()-1),min(H,ys.max()+2)
    Image.fromarray((np.dstack([rgb,A])*255+.5).astype(np.uint8),'RGBA').crop((x0,y0,x1,y1)).save(O+n+'.webp','WEBP',quality=82,method=6,alpha_quality=80);R[n]=[int(x0),int(y0),int(x1-x0),int(y1-y0)]
R['orden']=eval(ORDEN);json.dump(R,open(O+'capas.json','w'),separators=(',',':'));print(len(R)-2,'capas')
