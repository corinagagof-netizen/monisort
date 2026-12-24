# Gestos nuevos: enfado de Corina y de Natalia, Mayoral contento
from chica import *
D={'enfado':('chica',dict(smile=3,brow=.55,brow2=-.062,gaze=(.0,-1,.0))),'natalia-enfado':('rival',dict(smile=3,brow=.85,brow2=-.072,gaze=(.04,-1,0))),'mayoral-feliz':('abuelo',dict(smile=2,brow=.9,brow2=.012))}
n=sys.argv[1];b,x=D[n];o=dict(REPARTO[b]);o.update(x);t=time.time();reset();chica(**o);sube();print('modelo',round(time.time()-t,1),flush=True);escena();cam((.55,-6.2,.05),(0,0,-.42),82);render(f'./{n}.png',760,860,36,threads=3)
