# Fachada con ambiente: gente en la puerta y la planta baja encendida. fachada3.py <spp> [ancho]
import glob,sys
import fachada2 as F
from sala3 import *
F.PO=(glob.glob('*.ttf')+[F.DJ])[0];reset();F.fachada(('entrada',))
S=.285;pon_=lambda f,x,y,g,z=0,s=S:trae(D+f,s,(x,y,z+4.5*s+.01),g)
trae(D+'persona.blend',S,(.74,-2.06,.27+4.5*S),-20);trae(D+'luka.blend',.36,(1.22,-2.80,.03),-20)
pon_('c-g3.blend',-.98,-3.0,14);pon_('c-g4.blend',-.36,-3.12,-26);pon_('c-g1.blend',2.42,-2.95,-30);pon_('c-g5.blend',-2.55,-3.0,24);pon_('c-g6.blend',3.40,-3.0,-46)
light((-6,-9,9),(0,0,3.5),4,1500,'#c9c2ff');light((7,-8,5),(0,0,3),4,650,'#ffb98a');light((3,8,9),(0,0,5),4,900,'#8a7bff');light((0,-5,1.2),(0,-1,2.2),2,150,'#ffcf8a')
light((-1.2,-6.5,2.6),(0,-2.6,.8),2,120,'#ffdcb0')
for x in(-3.1,3.1):light((x,-2.6,1.6),(x,-1.6,.6),.6,22,'#ffc470')
world('#2c2648',.9);cam((-6.5,-21,6.2),(.30,-.4,4.28),54);w=int(sys.argv[2]) if len(sys.argv)>2 else 900
render(D+'capas3/fach-2.png',w,round(w*1120/900),int(sys.argv[1]),threads=3)
