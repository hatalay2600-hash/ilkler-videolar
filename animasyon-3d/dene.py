import sys; from toon import *
S=bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
k=Kisi(); P=rahat(k); k.koy(P,dict(gul=.35,kkalk=.15),bak=(-6,2),don=0)
def isik(loc,e,col,size,t=(0,0,1.2)):
    d=bpy.data.lights.new('i','AREA'); d.energy=e; d.color=col; d.size=size; o=bpy.data.objects.new('i',d); S.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(t)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
isik((-2.2,-3,3),95,(1,.86,.7),1.6); isik((3,-2,2),26,(.6,.75,1),2.5); isik((1.8,2.4,2.8),150,(1,.8,.55),1.2); isik((-2.4,2,2.4),100,(.5,.7,1),1.2)
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.16,.22,.36,1); w.node_tree.nodes['Background'].inputs[1].default_value=.45
def kam(o,h,f):
    d=bpy.data.cameras.new('k'); c=bpy.data.objects.new('k',d); S.collection.objects.link(c); S.camera=c; c.location=o; d.lens=f; c.rotation_euler=(Vector(h)-Vector(o)).to_track_quat('-Z','Y').to_euler()
def ciz(y,w,h,n):
    S.render.engine='CYCLES'; c=S.cycles; c.samples=n; c.use_denoising=True; c.max_bounces=5; S.render.resolution_x=w; S.render.resolution_y=h; S.view_settings.view_transform='AgX'
    try: S.view_settings.look='AgX - Medium High Contrast'
    except Exception: pass
    S.view_settings.exposure=.32; S.render.filepath=y; bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    import time; t=time.time(); kam((0,-5.2,1.0),(0,0,.80),95); ciz('/home/claude/toon/a.png',560,900,24); print('sn',time.time()-t); kam((-.5,-2.3,1.45),(0,0,1.34),85); ciz('/home/claude/toon/b.png',800,900,24); print('sn',time.time()-t)
