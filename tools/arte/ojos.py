# Cambia el color de ojos en un personaje ya guardado y lo fotografía
from kit import *
import sys
from chica import escena
def pinta(iris,g):
    g=A(g,float);g/=np.linalg.norm(g)
    for o in bpy.data.objects:
        if o.name.split('.')[0]!='ojo' or o.type!='MESH':continue
        m=o.data;v=np.empty(len(m.vertices)*3,np.float32);m.vertices.foreach_get('co',v);v=v.reshape(-1,3);C=(v.min(0)+v.max(0))/2;n=v-C;n/=L(n)[:,None];a=np.arccos(np.clip(n@g,-1,1));I=srgb(iris);dn=n[:,2]
        c=np.tile(srgb('#f4ece4'),(len(v),1));c=mixc(c,srgb('#b9a49c'),stp(0,.6,dn)*.7);c=mixc(c,srgb('#1c0e08'),stp(.66,.61,a));ic=mixc(np.tile(I,(len(v),1)),np.clip(I*1.55+A((.012,.007,.004)),0,1),stp(.22,-.38,dn));c=mixc(c,ic,stp(.59,.50,a));c=mixc(c,srgb('#060404'),stp(.31,.27,a))
        m.color_attributes['Col'].data.foreach_set('color',np.concatenate([c,np.ones((len(c),1))],1).astype(np.float32).ravel())
if __name__=='__main__':
    n=sys.argv[1];bpy.ops.wm.open_mainfile(filepath=n+'.blend');pinta('#482a1b',{'preocupada':(-.12,-1,-.02)}.get(n,(0,-1,.02)));bpy.ops.wm.save_as_mainfile(filepath=n+'.blend')
    if n=='persona':sys.exit()
    for o in list(bpy.data.objects):
        if o.type in('LIGHT','CAMERA'):bpy.data.objects.remove(o)
    escena();cam((.55,-6.2,.05),(0,0,-.42),82);render(f'./{n}.png',760,860,40,threads=2)
