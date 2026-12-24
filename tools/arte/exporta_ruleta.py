from PIL import Image
import os
H='./arte/';Z=960/2.32
def g(im,n,w,h,q=84):im=im.resize((w,h),Image.LANCZOS);im.save(H+n+'.webp','WEBP',quality=q,method=6,alpha_quality=85);print(n,im.size,os.path.getsize(H+n+'.webp')>>10,'KB')
c=Image.open('capas/cuenco.png').convert('RGBA');x,y=480-1.055*Z,480-.985*Z;g(c.crop((round(x),round(y),round(x+2.11*Z),round(y+1.975*Z))),'rul-base',800,749)
e=Image.open('capas/eje.png').convert('RGBA');print('eje',[round((v-480)/Z,3) for v in e.getchannel('A').point(lambda v:255 if v>6 else 0).getbbox()])
g(e.crop((round(480-.32*Z),round(480-.29*Z),round(480+.32*Z),round(480+.31*Z))),'rul-eje',265,248)
g(Image.open('capas/disco.png').convert('RGBA'),'rul-disco',700,700)
t=Image.open('capas/todo.png').convert('RGBA');t=t.crop(t.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox());l=max(t.size);T=Image.new('RGBA',(l,l));T.paste(t,((l-t.width)//2,(l-t.height)//2));T.resize((128,128),Image.LANCZOS).save('icono.webp','WEBP',quality=82,method=6);print('icono',os.path.getsize('icono.webp'))
