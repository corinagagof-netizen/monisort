import os
from PIL import Image
B='./';O='./arte/'
G=[((('chica','corina'),('feliz','corina-feliz'),('preocupada','corina-preocupada'),('enfado','corina-enfado')),460),((('rival','natalia'),('natalia-enfado','natalia-enfado')),440),((('abuelo','mayoral'),('mayoral-feliz','mayoral-feliz')),440),((('luka-canela','luka'),),340),((('gato','duque'),),340)]
for L,w in G: # misma caja para todos los gestos de un personaje: al cambiar de cara no salta
    M=[Image.open(B+f+'.png').convert('RGBA') for f,_ in L];C=[m.getchannel('A').point(lambda v:255 if v>10 else 0).getbbox() for m in M];b=(min(c[0] for c in C),min(c[1] for c in C),max(c[2] for c in C),max(c[3] for c in C))
    for m,(f,n) in zip(M,L):
        m=m.crop(b);m=m.resize((w,round(m.height*w/m.width)),Image.LANCZOS) if m.width>w else m;m.save(O+n+'.webp','WEBP',quality=80,method=6);print(n,m.size,os.path.getsize(O+n+'.webp')>>10,'KB')
