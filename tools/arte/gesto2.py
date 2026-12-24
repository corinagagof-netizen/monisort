# Cambia solo cejas y boca de un personaje ya guardado, para que el resto sea idéntico: gesto2.py enfado|natalia-enfado
from chica import *
from ojos import pinta
D={'enfado':('chica',dict(smile=3,brow=.55,brow2=-.062,gaze=(.0,-1,.02))),'natalia-enfado':('rival',dict(smile=3,brow=.85,brow2=-.072))}
n=sys.argv[1];b,x=D[n];o=dict(REPARTO[b]);o.update(x);reset();chica(**{**o,'estilo':'calva','body':False,'aro':'#000000'})
K=[q for q in bpy.data.objects if q.name.split('.')[0] in('ceja','lu','ld')]
bpy.data.libraries.write('gesto.blend',set(K),fake_user=True)
bpy.ops.wm.open_mainfile(filepath=b+'.blend')
for q in list(bpy.data.objects):
    if q.name.split('.')[0] in('ceja','lu','ld') or q.type in('LIGHT','CAMERA'):bpy.data.objects.remove(q)
with bpy.data.libraries.load('gesto.blend') as(a,c):c.objects=list(a.objects)
for q in c.objects:bpy.context.collection.objects.link(q)
escena();cam((.55,-6.2,.05),(0,0,-.42),82);render(f'./{n}.png',760,860,36,threads=2)
