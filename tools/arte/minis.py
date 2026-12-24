# Miniaturas de cada pieza en cada estilo
import sala2 as R,sys
from kit import *
V={'sofa':((4.45,5.28,.55),2.75),'lampara':((2.6,2.9,3.30),2.45),'cartel':((1.75,5.85,3.16),2.75),'mostrador':((4.55,2.35,.72),3.7),'plantas':((.80,5.02,.56),2.35)}
SO=sys.argv[1].split(',') if len(sys.argv)>1 else V
for e in('clasico','neon','lujo'):
    for pz,(c,o) in V.items():
        if pz not in SO:continue
        reset();R.pieza(e,(pz,))
        bpy.context.view_layer.update()
        if pz=='plantas':
            for q in list(bpy.data.objects):
                bb=[q.matrix_world@__import__('mathutils').Vector(k) for k in q.bound_box]
                if q.type!='LIGHT' and min(k.x for k in bb)>1.75:bpy.data.objects.remove(q)
        bpy.context.view_layer.update();p=A(c);light(p+(-2.5,-3,3),c,2,270,'#fff0dc');light(p+(2.5,-3,1),c,2,90,'#ffd0b0');light(p+(1,3,2),c,1.5,160,'#ffc88a');world('#5a4a4a',1.0);cam(p+(-7,-9,5.2),c,50,ortho=o);render(f'./capas/m-{pz}-{e}.png',390,330,20,threads=3)
