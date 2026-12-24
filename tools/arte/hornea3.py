# Hornea las capas del segundo acto: hornea3.py <c|n> <spp> [filtros]  (salta lo ya hecho si no hay filtros)
import sala3 as R
from sala3 import *
G=sys.argv[1];SPP=int(sys.argv[2]);SO=sys.argv[3].split(',') if len(sys.argv)>3 else None;OUT=D+'capas3/';W,HH=1000,890;LUZ={'c':'clasico','n':'neon'}[G]
jobs=[(f'p-{p}-{e}-{G}',(lambda p=p,e=e:pon(p,e))) for p in list(FN)+list(VIEJAS) for e in(('clasico','neon','lujo') if p in FN else('neon','lujo'))]+[(f'p-g{i}-{G}',(lambda i=i:gente(f'g{i}'))) for i in range(1,7)]
reset();sc=bpy.context.scene;casco(LUZ);cas=list(bpy.data.objects);luces(LUZ);camara().data.shift_y=.047;base=set(bpy.data.objects);gris=mat('gris','#8c8c8c',.9);VL=sc.view_layers[0]
def sombra(n,obs):
    for o in obs:o.visible_camera=False
    VL.material_override=gris;render(OUT+n+'.s.png',W//2,HH//2,40,threads=3);VL.material_override=None
    for o in obs:o.visible_camera=True
for n,f in jobs:
    if SO:
        if not any(s in n for s in SO):continue
    elif os.path.exists(OUT+n+'.o.png') and os.path.exists(OUT+n+'.s.png'):continue
    f();obs=[o for o in bpy.data.objects if o not in base];sombra(n,obs)
    extra=[light((-2.2,-4,4.2),(2.6,2,1.1),2,200,'#ffe0ee')] if G=='n' and '-g' in n else []
    if '-retrato-' in n or '-vitrina-' in n:extra.append(light((1.6,1.6,3.2),POS['retrato' if 'retrato' in n else 'vitrina'][:2]+(1.9,),1.2,(70 if G=='c' else 90)*(.35 if 'retrato-lujo' in n else 1),'#ffe6c4'))
    for o in cas:o.is_holdout=True
    render(OUT+n+'.o.png',W,HH,SPP,threads=3)
    for o in cas:o.is_holdout=False
    for o in obs+extra:bpy.data.objects.remove(o)
print('GRUPO',G,'LISTO',flush=True)
