# Ficha antigua de oro con una pica
from sala2 import *
reset();o1=mat('oro','#dba23a',.26,metal=1,bump=.35,bscale=5);o2=mat('oro2','#8a5a1c',.42,metal=1,bump=.5,bscale=7);o3=mat('oro3','#f2c65a',.18,metal=1);es=mat('esm','#5a0c16',.25,coat=.8)
ob0=set(bpy.data.objects);cyl((0,0,0),1,.20,o1,.035,160)
for i in range(16):
    a=i/16*2*math.pi;cube((math.cos(a)*.957,math.sin(a)*.957,0),(.10,.17,.215),o3 if i%2 else o2,.025,(0,0,math.degrees(a)))
for z,s in((.105,1),):
    cyl((0,0,z-.02),.80,.05,o2,.01,128);cyl((0,0,z-.005),.74,.05,es,.01,128)
    for r_,w in((.80,.030),(.72,.014)):bpy.ops.mesh.primitive_torus_add(major_radius=r_,minor_radius=w,major_segments=128,location=(0,0,z+.012));put(bpy.context.object,o3)
    for i in range(24):a=i/24*2*math.pi;ball((math.cos(a)*.90,math.sin(a)*.90,z-.005),.028,o3)
    texto('♠',(0,.0,z+.03),1.95,o3,(0,0,0),.03,bev=.022)
e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e)
for o in set(bpy.data.objects)-ob0-{e}:o.parent=e
e.rotation_euler=(math.radians(58),math.radians(10),math.radians(-22))
light((-2.5,-3,3.2),(0,0,0),1.6,190,'#fff4e0');light((3,-2.5,.8),(0,0,0),1.6,90,'#ffb888');light((.5,3,2.5),(0,0,0),1.5,160,'#ffd28a');light((0,-3.2,-2.2),(0,0,0),2,40,'#ff9a7a');world('#7a5a48',.9);cam((0,-8,.6),(0,0,0),50,ortho=2.35);render('./capas/ficha.png',420,420,40,threads=3)
