import os,glob
from PIL import Image
C='./capas/';O='./arte/'
caja=lambda m:m.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox()
for p in glob.glob(C+'m-*.png'):Image.open(p).convert('RGBA').resize((260,220),Image.LANCZOS).save(O+os.path.basename(p)[:-4]+'.webp','WEBP',quality=80,method=6)
for e in('clasico','neon','lujo'):
    if os.path.exists(C+f'sala-{e}.png'):
        m=Image.open(C+f'sala-{e}.png').convert('RGBA');m=m.crop(caja(m));k=min(256/m.width,216/m.height);m=m.resize((round(m.width*k),round(m.height*k)),Image.LANCZOS);T=Image.new('RGBA',(260,220));T.paste(m,((260-m.width)//2,(220-m.height)//2));T.save(O+f'm-obra-{e}.webp','WEBP',quality=80,method=6)
F=[C+'fach-0.png',C+'fach-1.png']
if all(map(os.path.exists,F)):
    M=[Image.open(f).convert('RGBA') for f in F];B=[caja(m) for m in M];b=(min(x[0] for x in B),min(x[1] for x in B),max(x[2] for x in B),max(x[3] for x in B))
    for i,m in enumerate(M):m=m.crop(b);m.resize((760,round(m.height*760/m.width)),Image.LANCZOS).save(O+f'fach-{i}.webp','WEBP',quality=80,method=6)
if os.path.exists(C+'ficha.png'):m=Image.open(C+'ficha.png').convert('RGBA');m=m.crop(caja(m));k=300/max(m.size);m.resize((round(m.width*k),round(m.height*k)),Image.LANCZOS).save(O+'ficha.webp','WEBP',quality=84,method=6)
print(len(os.listdir(O)),'archivos',sum(os.path.getsize(O+f) for f in os.listdir(O))>>10,'KB')
