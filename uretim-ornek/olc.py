import sys
z=sys.argv[1];sys.argv=['s.py',z,'8','1'];src=open('s.py').read().replace("bpy.ops.render.render(write_still=True)","");exec(src)
from bpy_extras.object_utils import world_to_camera_view as w
bpy.context.view_layer.update()
W,H=S.render.resolution_x,S.render.resolution_y
P={'otomat':[('YY',(0,0,2.0)),('M',(0,-.565,.885)),('T',(0,-.60,.45))],'tapinak':[('M',(1.12,-.365,1.0)),('B',(1.12,-.40,.645)),('S',(1.12,.1,1.90)),('ayak',(0,-1.6,0))],'modern':[('O',(1.48,.85,1.23)),('ayak',(0,-1.2,0))],'atolye':[('ayak',(0,-1.2,0))]}[z]
for n,p in P:
    q=w(S,S.camera,Vector(p));x,y=q.x*W,(1-q.y)*H
    if W==1500: x-=210;y-=40
    print(z,n,round(x),round(y))
