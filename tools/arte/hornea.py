# Hornea la sala por capas: hornea.py <grupo c|l|n|r> <spp> [sólo,estas]
import sys,time,os
import sala2 as R
from kit import *
G=sys.argv[1];SPP=int(sys.argv[2]);SOLO=sys.argv[3].split(',') if len(sys.argv)>3 else None
OUT='./capas/';W,HH=1000,890
R.CY=0.0
LUZ={'c':'clasico','l':'lujo','n':'neon','r':'ruina'}[G]
def bombilla():
    R.wire([(2.6,2.9,4.23),(2.6,2.9,3.25)],.012,mat('cable','#1a1412',.8));R.cyl((2.6,2.9,3.27),.045,.12,mat('casq','#3a2c22',.5),.01);R.ball((2.6,2.9,3.14),.09,mat('bomb','#ffe2a8',.4,emit=9))
def corina():R.trae('persona.blend',.40,(2.0,2.15,4.5*.40+.05),-42)
def luka():R.trae('luka.blend',.50,(2.95,1.45,.05),-36)
def viejo(p):
    if p=='lampara':return bombilla
    if p=='plantas':return lambda:(R.pieza('ruina',('plantas',)),R.cajas())
    return lambda:R.pieza('ruina',(p,))
PZ=('cartel','sofa','plantas','mostrador','lampara')
jobs=[]
if G=='c':jobs=[(f'p-{p}-{e}-c',viejo(p) if e=='viejo' else (lambda p=p,e=e:R.pieza(e,(p,)))) for p in PZ for e in('viejo','clasico','neon')]+[('p-corina-c',corina),('p-luka-c',luka)]
if G=='l':jobs=[(f'p-{p}-lujo-c',(lambda p=p:R.pieza('lujo',(p,)))) for p in PZ]
if G=='n':jobs=[(f'p-{p}-{e}-n',viejo(p) if e=='viejo' else (lambda p=p,e=e:R.pieza(e,(p,)))) for p in PZ for e in('viejo','clasico','neon','lujo')]+[('p-corina-n',corina),('p-luka-n',luka)]
if G=='r':jobs=[('p-corina-r',corina),('p-luka-r',luka)]
reset();sc=bpy.context.scene;R.casco(LUZ);casco=list(bpy.data.objects)
R.luces(LUZ);R.camara().data.shift_y=.047;base=set(bpy.data.objects);gris=mat('gris','#8c8c8c',.9)
VL=sc.view_layers[0]
# sombras aparte, sobre un casco gris: así valen para cualquier estilo
def sombra(n,obs):
    for o in obs:o.visible_camera=False
    for o in casco:o.visible_camera=True
    VL.material_override=gris;render(OUT+n+'.s.png',W//2,HH//2,48,threads=3);VL.material_override=None
    for o in obs:o.visible_camera=True
hace=lambda n:SOLO is None or any(s in n for s in SOLO)
if hace('casco'):
    if G=='r':R.pieza('ruina',('cartel','sofa','plantas','mostrador','lampara'));R.cajas();R.cascotes()
    render(OUT+f'sala-{LUZ}.png',W,HH,SPP,threads=3)
    for o in set(bpy.data.objects)-base:bpy.data.objects.remove(o)
if G!='l':sombra('vacio-'+G,[])
for n,f in jobs:
    if not hace(n):continue
    t=time.time();f();obs=[o for o in bpy.data.objects if o not in base]
    # la sombra no depende del estilo: se comparte entre los nuevos
    if n.startswith(('p-corina','p-luka')) or '-viejo-' in n or '-clasico-' in n or 'lampara-neon' in n:sombra(n,obs)
    extra=light((-2.2,-4,4.2),(2.2,2,1.1),2,200,'#ffe0ee') if G=='n' and n in('p-corina-n','p-luka-n') else None
    for o in casco:o.is_holdout=True # lo que quede bajo el suelo o tras la pared se recorta
    render(OUT+n+'.o.png',W,HH,SPP,threads=3)
    for o in casco:o.is_holdout=False
    if extra:bpy.data.objects.remove(extra)
    for o in obs:bpy.data.objects.remove(o)
    bpy.data.orphans_purge(do_recursive=True) if 0 else None
print('GRUPO',G,'LISTO',flush=True)
