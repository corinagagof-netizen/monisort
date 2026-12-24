# Retratos de busto (hora = g1, dama = g2) con el encuadre de Mayoral (440x756), y Elena para el cuadro: retratos3.py <hora|dama|elena> <spp>
from clientes import *
from PIL import Image
n=sys.argv[1];reset()
{'hora':lambda:g1(.0175,True),'dama':lambda:g2(.0175,False),'elena':lambda:elena(.019)}[n]()
escena('#4a2a30' if n!='elena' else '#5a3a24')
if n=='elena':cam((.0,-6.2,.10),(0,0,-.36),88);bpy.ops.wm.save_as_mainfile(filepath=D+'c-elena.blend');render(D+'elena.png',760,900,int(sys.argv[2]),threads=2);sys.exit()
cam((.55,-6.2,.05),(0,0,-.72 if n=='dama' else -.50),68);render(D+f'capas3/{n}.png',660,1040,int(sys.argv[2]),threads=3)
m=Image.open(D+f'capas3/{n}.png').convert('RGBA');b=m.getchannel('A').point(lambda v:255 if v>10 else 0).getbbox();w=b[2]-b[0]+6;h=round(w*756/440);x=b[0]-3;y=b[1]-3;print('caja',b,'corte',(x,y,x+w,y+h),m.size)
m.crop((x,y,x+w,y+h)).resize((440,756),Image.LANCZOS).save(f'./arte/{n}.webp',quality=80,method=6)
