import sys; sys.argv=['x']; src=open('/home/claude/ates/kur.py').read().split("if __name__")[0]; exec(src)
FONT=sys.argv[1] if len(sys.argv)>1 else 'Archivo Black'
K='/tmp/kp/'; T=3.35; _b['a']=json.load(open(K+'a/bilgi.json'))
I=zemin((0,1.3,0),(1.5,2.5,12),.50,4.,(-.3,1.4,3.2),1.2,(.7,1),.06,bul=5,E=.62)
I=np.clip(I,0,1.2)*f32([.42,.98,1.22])
q=(np.mgrid[0:H,0:W][0]).astype(f32)[...,None]; I*=1-.80*np.clip((q-600)/210,0,1)
# karanlikta gozler
for ex,ey,S,b in((1225,885,104,1.),(1500,805,70,.9),(1700,900,120,1.),(1850,790,54,.8),(1075,775,48,.75)):
    for sg in(-1,1):
        x,y=ex+sg*.46*S,ey+sg*4; g=cv2.resize(hale(x,y,S*.42),(W,H))[...,None]; I+=g*f32([.28,.62,.40])*.55*b
        for w,c in((.21,(.40,.80,.42)),(.16,(.80,1.,.66)),(.09,(1.,1.,.94))): cv2.ellipse(I,(int(x*8),int(y*8)),(int(w*S*8),int(w*.82*S*8)),float(-18*sg),0,360,tuple(q*b for q in c),-1,cv2.LINE_AA,3)
z=.95; x,y=590,1100; fx=x+(1027.4-750)*z; fy=y-(1080-348.4)*z
I+=cv2.resize(hale(fx,fy-140,330),(W,H))[...,None]*f32([.95,.34,.07])*.8
u=kisi(I,'a',0,x,y,z,(fx-10,fy-130,2.0),(.46,.55,.70),isla=.5,dz=230)
alevkoy(I,u[0],u[1]+22,410,T,1,-.06,halo=.45,gen=1.02)
yagmur(I,T,.55,(fx,fy,1.2,1))
VG2=1-.35*np.clip(((np.mgrid[0:H,0:W][1]/W-.42)*2)**2*.6+((np.mgrid[0:H,0:W][0]/H-.5)*2)**2*.35,0,1).astype(f32)[...,None]
I=np.maximum(I,0)*VG2; I=np.where(I>.82,.82+.18*(1-np.exp(-(I-.82)*3)),I).astype(f32)
def yaz(s,cx,cy,boy,renk,k):
    su=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(su); c.select_font_face(FONT); c.set_font_size(boy); e=c.text_extents(s); c.move_to(cx-e[2]/2-e[0],cy-e[3]/2-e[1]); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(.01,.03,.05,1); c.set_line_width(k); c.stroke_preserve(); c.set_source_rgb(*renk); c.fill(); a=np.frombuffer(su.get_data(),np.uint8).reshape(H,W,4).astype(f32)/255; a=a[...,[2,1,0,3]]
    g=cv2.GaussianBlur(np.roll(a[...,3],(10,6),(0,1)),(0,0),12)[...,None]; I[:]=I*(1-.65*g); I[:]=I*(1-a[...,3:])+a[...,:3]
yaz('LAST',1455,300,272,(1.,.97,.90),30); yaz('ONE',1455,535,272,(1.,.52,.16),30)
o=cv2.convertScaleAbs(I,alpha=255)[...,::-1]; cv2.imwrite('/home/claude/ates/Dont_Let_the_Fire_Go_Out_kapak.png',o); cv2.imwrite('/tmp/kk.jpg',cv2.resize(o,(320,180),interpolation=cv2.INTER_AREA))
