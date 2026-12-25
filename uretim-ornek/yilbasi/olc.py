import sys
OLC=1;_ad=sys.argv[1];sys.argv=['x',_ad,'4','1'];exec(open('/home/claude/y/s30.py').read())
from bpy_extras.object_utils import world_to_camera_view as w
bpy.context.view_layer.update()
P={'ofis':[('panosol',(.46,1.65,2.9)),('panosag',(2.04,1.65,1.42)),('ekran',(.62,1.12,1.0)),('masaust',(1.35,1,.88))],'kule':[('direkalt',(.95,1.35,.7)),('direkust',(.95,1.35,5)),('r',(1.75,1.35,2)),('r0',(.95,1.35,2))],'demirci':[('stand',(1.3,.62,.56)),('ocak',(-1.75,1.3,.95)),('ors',(-.42,.95,.8))],'meydan':[('uc',(.35,20,15.4)),('taban',(.35,20,12.6)),('kr',(1.15,20,14))],'esagila':[('heykel',(0,2.5,2.0)),('dip',(0,2.3,.5))],'tarla':[('sunak',(1.55,.5,1.0))],'salon':[('masa',(1.0,.6,.86))],'ada':[('fale',(1.75,1.1,.3))]}.get(_ad,[])
for n,p in P:
    q=w(S,S.camera,Vector(p));print(_ad,n,round(q.x*1500-210),round((1-q.y)*2000-40))
