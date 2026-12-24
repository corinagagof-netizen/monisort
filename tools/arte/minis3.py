# Miniaturas del segundo acto: minis3.py <spp> [pieza-estilo,...]
import sala3 as R
from sala3 import *
from PIL import Image
O='./arte/'
V={'sofa':((4.45,5.28,.72),2.75),'lampara':((2.6,2.9,3.36),2.45),'cartel':((1.75,5.85,3.10),2.75),'mostrador':((4.50,2.35,.80),3.8),'plantas':((.80,5.02,.68),2.45),'retrato':((0,-.1,.06),1.95),'camita':((0,0,.52),1.85),'mesa':((0,0,.46),2.30),'musica':((0,0,.88),2.45),'fuente':((0,0,.40),1.62),'vitrina':((0,0,1.20),3.15)}
SPP=int(sys.argv[1]);SO=sys.argv[2].split(',') if len(sys.argv)>2 else None
for p in V:
    for e in(('clasico','neon','lujo') if p in FN else ('neon','lujo')):
        if SO and f'{p}-{e}' not in SO and p not in SO:continue
        reset();c,o=V[p]
        if p in FN:FN[p](e) if p!='mesa' else grupo(lambda:mesa(e),(0,0,0),62)
        else:VIEJAS[p](e)
        if p=='plantas':
            for q in list(bpy.data.objects):
                if q.location.x>1.75 or(q.type=='CURVE' and q.data.splines and(lambda b:(b[0].co.x if len(b) else 0))(q.data.splines[0].bezier_points or q.data.splines[0].points)>1.75):bpy.data.objects.remove(q)
        P=A(c);light(P+A((-2.5,-3,3)),c,2,270,'#fff0dc');light(P+A((2.5,-3,1)),c,2,90,'#ffd0b0');light(P+A((1,3,2)),c,1.5,160,'#ffc88a');world('#5a4a4a',1.0)
        cam(P+(A((-7,-9,5.2)) if p not in FN else A((-5,-10.3,4.6))),c,50,ortho=o);f=f'{D}capas3/m-{p}-{e}.png';render(f,390,330,SPP,threads=3)
        Image.open(f).convert('RGBA').resize((260,220),Image.LANCZOS).save(O+f'm-{p}-{e}.webp',quality=80,method=6)
