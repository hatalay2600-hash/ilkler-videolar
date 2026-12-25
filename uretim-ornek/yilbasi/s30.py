exec(open('/home/claude/y/lib.py').read())
R_=random.Random(7)
def gok(alt,ust,bulut=0,yildiz=0,y=90,h=95,g=1.0,z0=-4):
    m=bpy.data.materials.new('gok');m.use_nodes=True;t=m.node_tree;N=t.nodes;N.clear();o=N.new('ShaderNodeOutputMaterial');e=N.new('ShaderNodeEmission');t.links.new(e.outputs[0],o.inputs[0]);e.inputs[1].default_value=g
    tc=N.new('ShaderNodeTexCoord');sp_=N.new('ShaderNodeSeparateXYZ');t.links.new(tc.outputs['Generated'],sp_.inputs[0]);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(*alt,1);r.color_ramp.elements[1].color=(*ust,1);r.color_ramp.elements[0].position=.04;r.color_ramp.elements[1].position=.62;t.links.new(sp_.outputs[2],r.inputs[0]);son=r.outputs[0]
    def kat(sc,a,b,c,sx=1,sz=1,k=1):
        nonlocal son
        mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sx,1,sz);t.links.new(tc.outputs['Generated'],mp.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=10;t.links.new(mp.outputs[0],n.inputs['Vector']);q=N.new('ShaderNodeValToRGB');q.color_ramp.elements[0].position=a;q.color_ramp.elements[1].position=b;q.color_ramp.elements[1].color=(k,k,k,1);t.links.new(n.outputs[0],q.inputs[0]);x=N.new('ShaderNodeMix');x.data_type='RGBA';t.links.new(q.outputs[0],x.inputs[0]);t.links.new(son,x.inputs[6]);x.inputs[7].default_value=(*c,1);son=x.outputs[2]
    if bulut: kat(5,.50,.72,(1,1,1) if not yildiz else (.12,.14,.26),1.0,2.6,bulut)
    if yildiz: kat(420,.735,.76,(1,1,.9))
    t.links.new(son,e.inputs[0]);ob=mesh('gok',[(-110,y,z0),(110,y,z0),(110,y,z0+h),(-110,y,z0+h)],[(0,1,2,3)],m,False);ob.visible_shadow=False;ob.visible_diffuse=False;ob.visible_glossy=False;return ob
def arazi(x0,x1,y0,y1,nx,ny,h,m):
    V=[(x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny,h(x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny)) for j in range(ny+1) for i in range(nx+1)]
    return mesh('ar',V,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],m)
from mathutils import noise as NZ
gz=lambda x,y,s=1.:NZ.noise(Vector((x*s,y*s,3.1)))
def doseme(m1,m2,a=.92,x=7,y0=-4.2,y1=6,z0=0,kay=0,p=.33):
    j=0;y=y0
    while y<y1:
        for i in range(-x,x+1): kutu(i*a+(j%2)*a*kay,y,z0-.12,a-.015,a-.015,.12,m2 if R_.random()<p else m1,.012)
        y+=a;j+=1
def yaprak(x,y,z_,a,l,m,w=.11,sark=1.0,n=16):
    # palmiye yaprağı: orta damar + yaprakçıklar
    P=[Vector((x+l*u*math.cos(a),y+l*u*math.sin(a),z_+l*(.42*u-.95*sark*u*u))) for u in [i/n for i in range(n+1)]];boru(P,[.018*(1-i/n)+.004 for i in range(n+1)],m)
    yan=Vector((-math.sin(a),math.cos(a),0));V=[];F=[]
    for i in range(1,n+1):
        for k in range(2):
            p=P[i-1].lerp(P[i],k/2);u=(i-1+k/2)/n;b=l*.30*math.sin(math.pi*min(1,.12+u*.86));t=(P[i]-P[i-1]).normalized()
            for s in(-1,1):
                uc=p+yan*s*b+t*b*.55+Vector((0,0,-b*.45));q=len(V);V+=[p-t*.028,p+t*.028,uc];F.append((q,q+1,q+2))
    mesh('yp',V,F,m,False)
def palmiye(x,y,h,eg,m,g,l=1.6,n=13):
    P=[(x+eg*(u**1.8),y,h*u) for u in [i/14 for i in range(15)]];boru(P,[.17-.075*i/14 for i in range(15)],g)
    for i in range(1,28): u=i/28;torna([(.165-.07*u,0),(.18-.07*u,.03),(.16-.07*u,.06)],g,x+eg*(u**1.8),y,h*u,18)
    for i in range(n): yaprak(x+eg,y,h,i*2*math.pi/n+R_.uniform(-.15,.15),l*R_.uniform(.85,1.12),m,sark=R_.uniform(.7,1.2))
    for i in range(5): torna(yum([(0,-.11),(.08,-.07),(.10,0),(.07,.08),(0,.11)]),M('ceviz%d'%i,(.35,.42,.10),.5),x+eg+.12*math.cos(i*1.3),y+.12*math.sin(i*1.3),h-.12,24)
def cicekli(x,y,r,m,cm,n=70):
    for i in range(n):
        a,b=R_.uniform(0,6.28),R_.uniform(0,1.4);p=Vector((x+r*math.cos(a)*math.cos(b),y+r*math.sin(a)*math.cos(b),r*.95*math.sin(b)));d=(p-Vector((x,y,0))).normalized();s=Vector((-d.y,d.x,.1)).normalized();l=r*.38
        mesh('yf',[p-s*l*.3,p+d*l*.5-s*0+Vector((0,0,.05)),p+s*l*.3,p+d*l],[(0,1,3),(1,2,3)],m,False)
        if i%6==0:
            c=p+d*l*.7
            for k in range(5): q=k*1.257;torna([(0,0),(.045,.012),(.05,.02),(0,.014)],cm,c.x+.045*math.cos(q),c.y-.02,c.z+.045*math.sin(q),12)
def OL(o,sx,sy):
    # nesneyi kendi ekseninde ölçekle
    c=[v.co.copy() for v in o.data.vertices];cx=(min(v.x for v in c)+max(v.x for v in c))/2;cy=(min(v.y for v in c)+max(v.y for v in c))/2
    for v in o.data.vertices: v.co.x=cx+(v.co.x-cx)*sx;v.co.y=cy+(v.co.y-cy)*sy
def tepe(x,y,rx,ry,h,m,n=60):
    arazi(x-rx,x+rx,y-ry,y+ry,n,n,lambda a,b:h*max(0,1-((a-x)/rx)**2-((b-y)/ry)**2)**.9*(1+.55*gz(a,b,3/rx)+.25*gz(a,b,9/rx))-.05,m)
def standart(sy=.035): kamera((0,-6.3,1.55),(0,0,1.55),1500,2000,41,sy=sy)
def alev(x,y,z_,s=1,g=20,e=9):
    torna([(r*s,h*s) for r,h in yum([(.055,0),(.065,.06),(.03,.15),(0,.23)])],M('alev',(1,.42,.05),1,0,3,.25,0,em=e*.38),x,y,z_,24);isik('POINT',(x,y-.12*s,z_+.12*s),(0,0,0),g,(1,.58,.26))
def pencereli(x,y,w,d,h,duvar,nx,nz,z0=.6,ok=.62,on=True,yan=0,seed=1,cam=None,kr=None):
    q=random.Random(seed);kutu(x,y,0,w,d,h,duvar,.02)
    for i in range(nx):
        for j in range(nz):
            m=cam[0] if q.random()<ok else cam[1];zz=z0+(h-z0-.35)*(j+.12)/nz;hh=(h-z0-.35)/nz*.62
            if on: kutu(x-w/2+w*(i+.5)/nx,y-d/2-.005,zz,w/nx*.5,.05,hh,m,0)
            if on and kr: kutu(x-w/2+w*(i+.5)/nx,y-d/2-.02,zz-.06,w/nx*.62,.10,.05,kr,0)
            if yan: m=cam[0] if q.random()<ok else cam[1];kutu(x+yan*w/2,y-d/2+d*(i+.5)/nx,zz,.05,d/nx*.5,hh,m,0)
    if kr: kutu(x,y,h,w*1.05,d*1.05,.16,kr,.02);kutu(x,y,z0-.22,w*1.02,d*1.02,.10,kr,.02)
def kisi(x,y,q,s=1):
    c=M('ks%d'%q.randrange(9),[(.05,.05,.09),(.22,.11,.07),(.08,.14,.28),(.36,.06,.07),(.30,.26,.22),(.06,.20,.14),(.42,.28,.13),(.18,.09,.26),(.50,.44,.36)][q.randrange(9)],.8,bump=0);h=q.uniform(.92,1.06)*s
    torna([(r*s,z_*h) for r,z_ in yum([(.16,0),(.19,.4),(.17,.9),(.23,1.25),(.20,1.42),(.07,1.48),(0,1.49)],4)],c,x,y,0,16)
    torna([(r*s,z_*h) for r,z_ in yum([(0,1.45),(.10,1.52),(.115,1.62),(.08,1.72),(0,1.75)],4)],M('tn',(.75,.50,.36),.6,bump=0),x,y,0,14)
    if q.random()<.6: torna([(r*s,z_*h) for r,z_ in ((0,1.66),(.21,1.66),(.21,1.68),(.115,1.69),(.11,1.80 if q.random()<.6 else 1.95),(0,1.82 if 1 else 0))],c,x,y,0,16)
    else: torna([(r*s,z_*h) for r,z_ in yum([(.125,1.60),(.13,1.68),(.08,1.77),(0,1.79)],3)],M('sc%d'%q.randrange(3),[(.06,.03,.02),(.25,.13,.05),(.02,.02,.02)][q.randrange(3)],.6,bump=0),x,y,0,14)
gun=lambda:M('camA',(1,.70,.30),.4,0,3,.35,0,em=2.6);kar_=lambda:M('camK',(.03,.04,.07),.15,0,3,.2,0)
if z=='ada':
    kum=M('kum',(.90,.76,.53),.95,0,1.2,.16,.35,14);den=M('den',(.02,.42,.50),.08,0,.25,.45,.25,1.6);yp=M('yp',(.10,.33,.06),.5,0,3,.45,.05);gv=M('gv',(.42,.31,.20),.9,0,6,.4,.5,20);sz=M('sz',(.55,.38,.17),.9,0,9,.45,.9,34);ahs=M('ahs',(.36,.20,.10),.6,0,4,.4,.3,25)
    gok((.62,.86,.95),(.10,.40,.82),.85)
    arazi(-14,14,-6,8.5,110,60,lambda x,y:.05*gz(x,y,1.2)+.015*gz(x,y,5)-max(0,y-5.6+.7*gz(x,1,.35))*.16,kum);arazi(-110,110,5,89,60,60,lambda x,y:-.08+.03*gz(x,y,.9),den)
    kp=M('kp',(1,1,1),.8,0,8,.05,.5,30)
    for k,(yy,r) in enumerate(((6.1,.07),(6.9,.05),(9.5,.05))): boru([(x*.4,yy+.55*gz(x*.4,k,.35)+.1*gz(x,k,1),-.05) for x in range(-32,33)],[r*(.5+.9*abs(gz(x,k+5,.7))+.2) for x in range(-32,33)],kp)
    ad=M('adm',(.10,.28,.12),.9,0,.35,.5,.3,3);tepe(-22,62,20,8,9,ad);tepe(26,72,26,8,6.5,ad)
    # fale: oval, duvarsız ev
    fx,fy=1.75,2.6;o=torna([(0,.0),(1.75,0),(1.75,.26),(0,.26)],tas,fx,fy,0,60);o=torna([(0,.26),(1.62,.26),(1.62,.30),(0,.30)],M('hasir',(.80,.62,.33),.9,0,14,.3,.5,60),fx,fy,0,60)
    for i in range(12): a=i*2*math.pi/12+.13;boru([(fx+1.5*math.cos(a),fy+1.5*math.sin(a),.28),(fx+1.5*math.cos(a),fy+1.5*math.sin(a),1.95)],.05,ahs)
    torna([(1.5+.05*math.cos(a*.785),1.93+.05*math.sin(a*.785)) for a in range(9)],ahs,fx,fy,0,60);torna(yum([(1.95,1.72),(1.82,2.05),(1.45,2.62),(.95,3.10),(.45,3.36),(0,3.45)]),sz,fx,fy,0,160,f=lambda a,h:1+.012*math.sin(a*70)+.008*math.sin(h*40));torna([(1.95,1.72),(1.55,1.95)],sz,fx,fy,0,80)
    palmiye(-2.45,1.2,4.5,.75,yp,gv,1.9);palmiye(-3.5,4.2,5.6,-.5,yp,gv,2.0);palmiye(3.85,4.6,5.2,.5,yp,gv,1.9)
    ck=M('ck',(.90,.06,.10),.5);cicekli(-2.7,.2,.62,yp,ck);cicekli(3.0,.5,.55,yp,ck);cicekli(-3.4,1.3,.7,yp,ck)
    kn=M('kn',(.75,.16,.08),.4)
    k=mesh('kano',[(-1.05+2.1*i/20*1.0,3.9+ (j-3)*.09*math.sin(math.pi*min(1,max(0,.03+i/20*.94))),.05+.30*((j-3)/3)**2*1+.30*abs(i/10-1)**3) for i in range(21) for j in range(7)],[(i*7+j,i*7+j+1,i*7+j+8,i*7+j+7) for i in range(20) for j in range(6)],kn);k.location=(-.75,0,.02);k.modifiers.new('s','SOLIDIFY').thickness=.03
    dunya((.55,.75,.95),.75);isik('SUN',(-4,-5,7),(0,0,0),3.8,(1,.92,.78),.03);standart()
elif z=='ofis':
    dv=M('dv',(.42,.62,.58),.9,0,2,.08,.12,30);al=M('al',(.86,.84,.78),.8,0,2,.06,.05);ahs=M('ahs',(.46,.27,.13),.45,0,3,.4,.2,25);by=M('by',(.92,.91,.88),.5,0,2,.05,.0);koyu=M('koyu',(.03,.03,.035),.35,0,2,.1,0);yp=M('yp',(.08,.32,.09),.5,0,4,.4,.05)
    kutu(0,1.8,0,14,.2,1.0,al,0);kutu(0,1.8,1.0,14,.2,8,dv,0);kutu(0,1.67,.98,14,.05,.07,by,.01);kutu(0,1.67,0,14,.05,.14,by,.01)
    for i in range(-9,10):
        for j in range(0,16): kutu(i*.42*1.0+(j%2)*.21,-4+j*.42,-.05,.412,.412,.05,M('kr%d'%((i+j)%2),[(.78,.70,.58),(.62,.50,.38)][(i+j)%2],.3,0,3,.1,.02),.004)
    g=gok((.60,.88,.95),(.12,.45,.85),.8,y=1.69,h=1.75,g=1.5,z0=1.2);g.scale=(1.9/220,1,1);g.location=(-1.45,0,0)
    den=M('den',(.03,.45,.55),.2,0,3,.3,.0,em=.7);kutu(-1.45,1.685,1.2,1.9,.01,.55,den,0)
    for a,b,c,d in((-1.45,1.15,2.1,.09),(-1.45,2.93,2.1,.09)): kutu(a,1.64,b,c,.12,d,by)
    for x in(-2.44,-1.45,-.46): kutu(x,1.64,1.2,.08,.12,1.75,by)
    kutu(-1.45,1.56,1.09,2.25,.25,.06,by)
    # perde
    pd=M('pd',(.93,.62,.22),.85,0,5,.2,.1,40)
    for s,x0 in((-1,-2.75),(1,-.35)):
        V=[(x0+(i/24-.5)*.55,1.5+.05*math.sin(i*1.3),h) for i in range(25) for h in(.75,3.1)];mesh('pd',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(24)],pd)
    boru([(-3.1,1.5,3.12),(0,1.5,3.12)],.022,altin)
    kutu(1.25,1.68,1.35,1.72,.05,1.62,ahs,.02);kutu(1.25,1.66,1.42,1.58,.04,1.48,M('pano',(.95,.94,.90),.7,0,2,.03,0),.005)
    # masa
    kutu(.95,1.05,.72,2.1,.8,.06,ahs,.02);kutu(.95,1.38,.1,1.9,.04,.62,ahs,.01)
    for x in(.05,1.85): kutu(x,1.05,0,.34,.7,.72,ahs,.015)
    for j in range(3): kutu(1.85,.69,.08+j*.21,.30,.03,.18,by,.01);kutu(1.85,.665,.15+j*.21,.10,.03,.025,koyu,.005)
    kutu(.62,1.15,.80,.62,.05,.40,koyu,.02);kutu(.62,1.122,.825,.57,.01,.345,M('ekr',(.10,.45,.75),.3,0,3,.3,0,em=1.3),0);kutu(.62,1.17,.78,.10,.08,.06,koyu);kutu(.62,.86,.78,.46,.16,.02,koyu,.008)
    for i in range(5): kutu(1.35+.01*i,1.0,.78+.018*i,.30,.40,.016,by if i%2 else M('dos',(.85,.25,.12),.6),.003)
    torna(yum([(0,0),(.045,0),(.05,.10),(.045,.10),(.04,.01)]),M('fn',(.85,.12,.10),.3),1.72,.86,.78)
    torna(yum([(0,0),(.16,0),(.22,.32),(.24,.38),(.2,.38)]),M('sak',(.72,.34,.18),.7),2.6,1.2)
    for i in range(16): yaprak(2.6,1.2,.38,i*.7,R_.uniform(.45,.8),yp,sark=.5,n=9)
    kutu(-1.9,1.35,.42,1.3,.5,.12,M('kol',(.75,.28,.16),.8,0,4,.2,.2,50),.05);kutu(-1.9,1.58,.5,1.3,.12,.5,M('kol',(.75,.28,.16),.8,0,4,.2,.2,50),.05)
    for x in(-2.45,-1.35): kutu(x,1.35,0,.06,.4,.42,ahs)
    isik('AREA',(-1.2,-2.2,4.4),(0,.8,.8),230,(1,.95,.86),3);isik('AREA',(3,-3,2.5),(0,.8,1),90,(.85,.92,1),2);dunya((.75,.80,.88),.5);standart()
elif z=='forum':
    tra=M('tra',(.78,.70,.58),.6,0,2,.2,.2,30);tr2=M('tr2',(.66,.57,.45),.65,0,2,.2,.2,30);tug=M('tug',(.62,.30,.18),.85,0,3,.35,.3,22);kir=M('kir',(.55,.18,.09),.8,0,3,.3,.4,18);golge=M('golge',(.10,.07,.06),.9);yes=M('yes',(.05,.13,.045),.9,0,5,.5,.9,12)
    gok((.80,.88,.94),(.17,.42,.80),.9);doseme(tra,tr2,1.02,9,-4.2,12,p=.4)
    # tapınak solda
    tx,ty=-2.3,8.0
    for i in range(6): kutu(tx,ty+i*.16,i*.15,6.2-i*.18,4,.15,mermer,.01)
    for i in range(6): sutun(tx-2.35+i*.94,ty-1.0+.55,.21,3.9);
    for o in list(S.collection.objects)[-0:]: pass
    kutu(tx,ty+1.6,.9,4.6,2.6,3.2,M('cella',(.80,.66,.48),.8,0,2,.2,.2),0);kutu(tx,ty+.25,.9,1.0,.1,2.5,M('kapi',(.20,.10,.04),.5),.02)
    kutu(tx,ty-.45,3.9,5.5,.7,.5,mermer);kutu(tx,ty-.45,4.4,5.8,.95,.13,mermer)
    mesh('al',[(tx-2.9,ty-.75,4.53),(tx+2.9,ty-.75,4.53),(tx,ty-.75,5.75),(tx-2.9,ty+3,4.53),(tx+2.9,ty+3,4.53),(tx,ty+3,5.75)],[(0,1,2),(0,2,5,3),(1,4,5,2)],kir,False);mesh('al2',[(tx-2.5,ty-.80,4.60),(tx+2.5,ty-.80,4.60),(tx,ty-.80,5.60)],[(0,1,2)],mermer,False)
    boru([(tx-2.95,ty-.80,4.55),(tx,ty-.80,5.80),(tx+2.95,ty-.80,4.55)],.09,mermer)
    # bazilika sağda
    bx=5.2
    for k in range(2):
        kutu(bx,7.2,k*2.2,3.6,3,2.2,tug if k else tra,.02);kutu(bx,7.2,2.1+k*2.2,3.8,3.2,.15,mermer)
        for i in range(3):
            X=bx-1.15+i*1.15;kutu(X,5.69,.25+k*2.2,.62,.06,1.05,golge,0);torna([(0,0),(.31,0)],golge,X,5.66,0,40).rotation_euler=(math.pi/2,0,0);S.collection.objects[-1].location=(X,5.66,1.30+k*2.2);boru([(X+.35*math.cos(math.pi*t/16),5.63,1.30+k*2.2+.35*math.sin(math.pi*t/16)) for t in range(17)],.05,mermer);[boru([(X+u*.35,5.63,.2+k*2.2),(X+u*.35,5.63,1.30+k*2.2)],.05,mermer) for u in(-1,1)]
            torna([(r*.9,h) for r,h in((.10,0),(.09,1.75),(.13,1.80))],mermer,X+.575,5.62,.15+k*2.2,24)
    # heykel sütunu
    kaide(2.35,3.6,.62,.8);sutun(2.35,3.6,.2,3.3);torna(yum([(0,0),(.16,0),(.13,.2),(.2,.55),(.17,.75),(.05,.82),(.09,.92),(.08,1.02),(0,1.05)]),bronz,2.35,3.6,3.3,30)
    for x,y,h in((-6.5,9,4.6),(1.2,13,4.2),(1.9,14,5),(8.0,11,5.2),(-7.6,12,5.4)): torna(yum([(.1,0),(.1,.3),(.5,.7),(.55,1.6),(.35,h*.75),(0,h)]),yes,x,y,0,30,f=lambda a,q:1+.09*math.sin(a*9+q*5)+.06*math.sin(a*17-q*9))
    tepe(0,60,60,20,9,M('tp',(.26,.36,.16),.95,0,.2,.4,.2));kaide(-2.75,1.2,.55,.62);torna(yum([(.12,0),(.2,.1),(.34,.4),(.38,.5),(.34,.5),(.1,.2),(0,.2)]),mermer,-2.75,1.2,.62);cicekli(-2.75,1.2,.30,yes,M('gul',(.85,.10,.18),.5),60)
    for o in S.collection.objects:
        if o.name.startswith('yf') or (o.name.startswith('t') and o.data.materials[0].name.startswith('gul')): o.location.z+=1.05
    dunya((.50,.66,.92),.75);isik('SUN',(-5,-5,6),(0,0,0),3.8,(1,.88,.70),.03);standart()
elif z=='tarla':
    top=M('top',(.30,.18,.095),.95,0,1.5,.4,.6,16);sa=M('sa',(.72,.56,.24),.8);dal=M('dal',(.22,.16,.11),.9,0,6,.4,.5,20);ot=M('ot',(.52,.37,.22),.95,0,1,.30,.5,14)
    gok((.86,.84,.80),(.42,.56,.72),1.0)
    arazi(-12,12,-6,1.1,240,60,lambda x,y:.03*gz(x,y,2)+.012*gz(x,y,8),ot)
    arazi(-26,26,1.0,30,520,90,lambda x,y:.13*abs(math.sin(x*4.2))**.8*min(1,(y-1)*2)+.05*gz(x,y,3)+.02*gz(x,y,9)+max(0,y-8)*.02,top)
    tepe(-20,60,34,14,11,M('t1',(.38,.40,.22),.95,0,.25,.35,.3,3));tepe(24,66,36,12,8,M('t2',(.45,.44,.27),.95,0,.25,.35,.3,3))
    def agac(p,d,l,r,k):
        q=p+d*l;m_=p.lerp(q,.5)+Vector((R_.uniform(-1,1),R_.uniform(-1,1),0))*l*.07;boru([p,m_,q],[r,r*.85,r*.68],dal)
        if k:
            for i in range(3 if k>2 else 2): agac(q,(d+Vector((R_.uniform(-.8,.8),R_.uniform(-.6,.6),R_.uniform(-.05,.4)))).normalized(),l*R_.uniform(.62,.82),r*.62,k-1)
    agac(Vector((-2.35,2.2,0)),Vector((.06,0,1)),1.25,.16,6);agac(Vector((4.2,9,0)),Vector((-.05,0,1)),1.3,.15,5)
    for i in range(26): kutu(-5+i*.40+R_.uniform(-.05,.05),1.15+R_.uniform(-.05,.05),0,.40,.30,R_.uniform(.18,.30),tas,.05) if not 9<i<16 else None
    for i in range(24): kutu(-5+i*.43,1.17,.22,.40,.26,R_.uniform(.12,.2),tas,.05) if not 8<i<16 else None
    # bayram sunağı: boş sepetler, bir demet
    kaide(1.55,.55,.85,.80)
    sp2=M('sp2',(.60,.40,.18),.8,0,16,.4,.7,50)
    for x in(1.32,1.80): torna(yum([(0,.0),(.13,0),(.19,.12),(.21,.22),(.19,.22),(.12,.03),(0,.03)]),sp2,x,.5,.80,40,f=lambda a,h:1+.03*math.sin(a*22+h*60))
    for i in range(9): a=i*.7;boru([(1.32+.03*math.cos(a),.5+.03*math.sin(a),.84),(1.32+.13*math.cos(a),.5+.13*math.sin(a),1.32)],[.006,.004],sa);boru([(1.32+.13*math.cos(a),.5+.13*math.sin(a),1.30),(1.32+.17*math.cos(a),.5+.17*math.sin(a),1.42)],[.022,.006],sa)
    for i in range(0):
        x,y=R_.uniform(-6,6),R_.uniform(-3.6,.8)
        for k in range(3): boru([(x,y,0),(x+R_.uniform(-.05,.05),y,R_.uniform(.06,.17))],[.006,.001],ot if k else sa)
    dunya((.72,.76,.84),.95);isik('SUN',(-5,-5,5),(0,0,0),2.2,(1,.90,.76),.12);standart()
elif z=='salon':
    kr=M('kr',(.48,.07,.045),.7,0,2.5,.25,.15,25);sr=M('sr',(.82,.60,.30),.8,0,2,.2,.2,22);ahs=M('ahs',(.28,.13,.06),.4,0,3,.45,.25,25);par=M('par',(.90,.78,.54),.85,0,5,.15,.1,40);koyu=M('koyu',(.07,.05,.05),.6)
    kutu(0,1.8,0,14,.2,.55,mermer,0);kutu(0,1.8,.55,14,.2,3.0,kr,0);kutu(0,1.68,3.5,14,.22,.14,altin,.02);kutu(0,1.8,3.6,14,.2,5,sr,0);kutu(0,1.67,.53,14,.06,.07,altin,.01)
    for x in(-2.9,-1.45,0,1.45,2.9):
        for a,b,c,d in((x,.75,1.2,.03),(x,3.30,1.2,.03)): kutu(a,1.69,b,c,.03,d,altin,.005)
        for k in(-.6,.6): kutu(x+k,1.69,.75,.03,.03,2.58,altin,.005)
    for i in range(-9,10):
        for j in range(0,16): kutu(i*.46,-4+j*.46,-.05,.452,.452,.05,[mermer,koyu,sr][0 if (i+j)%2 else (1 if (i%4) else 2)],.004)
    sutun(-2.75,.9,.2,4.6);sutun(2.75,.9,.2,4.6)
    kutu(1.05,.85,.76,1.9,.72,.09,mermer,.02)
    for x in(.35,1.75): kutu(x,.85,0,.16,.6,.76,mermer,.02);OL(torna(yum([(.05,0),(.12,.1),(.08,.3),(.1,.5),(.05,.6)]),altin,x,.52,.05,24),1,.4)
    for i in range(7): boru([(.35+i*.075,.62,.88+.045*(i%2)),(.55+i*.075,1.0,.88+.045*(i%2))],.034,par)
    kutu(1.42,.72,.85,.5,.34,.012,par,.003);torna(yum([(0,0),(.05,0),(.06,.05),(.04,.08),(.03,.08)]),bronz,1.78,.75,.85);boru([(1.78,.75,.9),(1.86,.72,1.16)],[.006,.012],par)
    # tomar dolabı
    kutu(-1.35,1.45,.0,1.15,.42,1.95,ahs,.02)
    for i in range(3):
        for j in range(4):
            kutu(-1.71+i*.36,1.235,.12+j*.46,.31,.02,.40,koyu,.005)
            for k in range(5): boru([(-1.81+i*.36+(k%3)*.10,1.18,.17+j*.46+(k//3)*.10),(-1.81+i*.36+(k%3)*.10,1.4,.17+j*.46+(k//3)*.10)],.045,par)
    kaide(2.05,1.35,.4,1.1);torna(yum([(0,0),(.14,0),(.10,.07),(.2,.13),(.17,.26),(.07,.31),(.075,.36),(.115,.45),(.11,.58),(.05,.66),(0,.67)]),mermer,2.05,1.35,1.1,40)
    for x in(-.42,): torna(yum([(.16,0),(.18,.03),(.05,.08),(.035,.3),(.045,.75),(.035,1.35),(.10,1.42),(.17,1.47),(.15,1.475),(0,1.45)]),altin,x,1.2);alev(x,1.2,1.47,1,16)
    isik('AREA',(-2.0,-2.2,4.2),(0,.8,1),230,(1,.90,.74),1.6);isik('AREA',(2.8,-3.0,2.4),(0,.6,1.2),75,(.80,.86,1),2.2);dunya((.6,.5,.42),.45);standart()
elif z=='kapi':
    mv=M('mv',(.015,.10,.42),.22,0,3,.5,.12,26);mv2=M('mv2',(.02,.16,.55),.22,0,3,.4,.12,26);sari=M('sari',(.85,.58,.16),.35,0,5,.25,.1);bej=M('bej',(.72,.55,.34),.85,0,2,.2,.3,18);be2=M('be2',(.60,.44,.27),.85,0,2,.2,.3,18);ahs=M('ahs',(.30,.15,.07),.5,0,3,.4,.3,25);by=M('by',(.92,.90,.84),.4)
    gok((.90,.86,.74),(.25,.52,.86),.55);doseme(bej,be2,.8,9,-4.2,4,p=.4)
    def rozet(x,y,z_,r=.13):
        for i in range(8): a=i*math.pi/4;o=torna(yum([(0,0),(.35*r,.02),(.38*r,.03),(0,.04)],3),by,0,0,0,14);o.location=(x+.55*r*math.cos(a),y,z_+.55*r*math.sin(a));o.rotation_euler=(math.pi/2,0,0);o.scale=(1.0,1.0,1)
        o=torna([(0,.05),(.28*r,.045),(.32*r,0)],sari,0,0,0,18);o.location=(x,y-.01,z_);o.rotation_euler=(math.pi/2,0,0)
    def duvar(x,y,w,d,h):
        kutu(x,y,0,w,d,h,mv,.01);f=y-d/2
        # tuğla derzleri: ince yatay çizgiler
        for j in range(int(h/.17)): kutu(x,f-.002,.17*j,w,.012,.012,mv2,0)
        for zz in(.28,h-.52): 
            kutu(x,f-.01,zz-.05,w,.04,.045,sari,.004);kutu(x,f-.01,zz+.36,w,.04,.045,sari,.004);n=max(1,int(w/.42))
            for i in range(n): rozet(x-w/2+w*(i+.5)/n,f-.02,zz+.18)
        n=int(w/.62)
        for i in range(n):
            X=x-w/2+w*(i+.5)/n
            for k,(ww,hh) in enumerate(((.42,.16),(.28,.14),(.14,.12))): kutu(X,y-d/2+.14,h+[0,.16,.30][k],ww,.28,hh,mv,.006)
        kutu(x,f-.03,h-.02,w,.1,.05,sari,.005)
    duvar(-2.35,2.3,1.75,1.6,5.0);duvar(1.95,2.3,1.75,1.6,5.0)
    # orta kemer
    kx=-.2;kutu(kx,3.2,2.95,2.7,1.0,1.55,mv,.01)
    for j in range(9): kutu(kx,2.69,2.98+.17*j,2.6,.012,.012,mv2,0)
    for i in range(6): rozet(kx-1.05+i*.42,2.67,4.15)
    kutu(kx,2.68,3.93,2.6,.04,.045,sari,.004);kutu(kx,2.68,4.33,2.6,.04,.045,sari,.004)
    for s in(-1,1): kutu(kx+s*1.13,3.2,0,.5,1,2.95,mv,.01)
    N_=24;ic=[(kx+.88*math.cos(math.pi*i/N_),2.07+.88*math.sin(math.pi*i/N_)) for i in range(N_+1)]
    mesh('kem',[(a,2.69,b) for a,b in ic]+[(a,2.69,2.96) for a,b in ic],[(i,i+1,N_+2+i,N_+1+i) for i in range(N_)],mv,False);mesh('kem2',[(a,2.69,b) for a,b in ic]+[(a,3.4,b) for a,b in ic],[(i,i+1,N_+2+i,N_+1+i) for i in range(N_)],mv2,False)
    boru([(a,2.67,b) for a,b in ic],.045,sari);kutu(kx,3.45,0,1.8,.08,3.0,ahs,.01);kutu(kx,3.40,0,.03,.04,2.95,M('kk',(.05,.03,.02)),0)
    for j in range(5): kutu(kx,3.395,.35+j*.5,1.76,.03,.09,altin,.01)
    for s in(-1,1): boru([(kx+s*.12+.08*math.cos(t*.4),3.35,1.3+.08*math.sin(t*.4)) for t in range(17)],.014,altin)
    # yan surlar
    for s in(-1,1): kutu(s*6.0,3.4,0,5.6,1.2,3.4,bej,.01);[kutu(s*6.0-2.4+i*.8,3.0,3.4,.45,.3,.35,bej,.02) for i in range(7)]
    # altın aslan yerine sarı tuğla şerit panoları
    for X in(-2.35,1.95):
        for k in range(3): 
            o=torna(yum([(0,0),(.20,.01),(.27,.03),(.30,.05),(0,.06)],4),sari,0,0,0,40,f=lambda a,h:1+.12*math.cos(a*8));o.location=(X,1.475,1.35+k*1.05);o.rotation_euler=(math.pi/2,0,0);o=torna(yum([(0,.09),(.10,.08),(.13,.03)],4),mv2,0,0,0,24);o.location=(X,1.47,1.35+k*1.05);o.rotation_euler=(math.pi/2,0,0)
    gv=M('gv',(.42,.31,.20),.9,0,6,.4,.5,20);yp=M('yp',(.12,.32,.08),.5,0,3,.45,.05);palmiye(-4.4,1.6,3.6,-.2,yp,gv,1.6);palmiye(4.3,1.3,3.9,.25,yp,gv,1.7)
    for x in(-1.35,.98): torna(yum([(.16,0),(.18,.04),(.06,.1),(.05,.6),(.2,.72),(.24,.82),(.2,.82),(0,.75)]),bronz,x,1.1);alev(x,1.1,.80,1.2,6)
    dunya((.60,.70,.90),.7);isik('SUN',(-5,-6,6),(0,0,0),3.8,(1,.86,.66),.03);standart()
elif z=='esagila':
    mv=M('mv',(.012,.075,.32),.25,0,3,.5,.12,26);sari=M('sari',(.80,.52,.14),.4,0,5,.25,.1);bej=M('bej',(.50,.36,.22),.8,0,2,.25,.25,18);ahs=M('ahs',(.20,.09,.04),.5,0,3,.4,.3,25);kizil=M('kizil',(.42,.045,.05),.8,0,4,.3,.2,30);by=M('by',(.90,.86,.76),.5);ten=altin
    kutu(0,3.4,0,14,.3,1.25,mv,0);kutu(0,3.4,1.25,14,.3,8,bej,0);kutu(0,3.22,1.22,14,.08,.09,sari,.01);kutu(0,3.22,.12,14,.08,.07,sari,.01)
    for i in range(-14,15):
        for q in range(8): a=q*math.pi/4;o=torna([(0,0),(.05,.01),(0,.02)],by,0,0,0,10);o.location=(i*.45+.09*math.cos(a),3.235,.70+.09*math.sin(a));o.rotation_euler=(math.pi/2,0,0)
        o=torna([(0,.02),(.045,.015),(.05,0)],sari,0,0,0,12);o.location=(i*.45,3.225,.70);o.rotation_euler=(math.pi/2,0,0)
    doseme(M('d1',(.40,.29,.20),.35,0,2,.2,.05),M('d2',(.28,.17,.12),.35,0,2,.2,.05),.7,9,-4.2,4)
    # niş ve Marduk
    X=.0
    for i,(w,h) in enumerate(((3.4,.16),(2.9,.16),(2.4,.16))): kutu(X,2.6+i*.12,i*.16,w,1.9-i*.3,h,M('bs%d'%i,(.62,.50,.36),.4),.012)
    kutu(X,3.2,.48,2.1,.1,3.2,mv,.01)
    for s in(-1,1): kutu(X+s*1.12,3.0,.48,.24,.5,3.2,sari,.02);kutu(X+s*1.33,3.1,.48,.18,.4,3.35,mv,.02)
    kutu(X,3.0,3.68,2.6,.55,.22,sari,.02);kutu(X,3.02,3.9,2.9,.5,.12,mv,.02)
    for i in range(9): kutu(X-1.2+i*.3,2.95,4.02,.17,.2,.2,sari,.02)
    kutu(X,2.75,.48,1.0,.7,.75,ahs,.02);kutu(X,3.02,.48,1.05,.12,1.9,ahs,.02);kutu(X,2.36,.48,.8,.35,.16,altin,.02)
    torna(yum([(.36,0),(.38,.1),(.30,.55),(.27,.62)]),altin,X,2.5,.60,60,f=lambda a,h:1+.03*math.sin(a*26))
    OL(torna(yum([(.30,1.18),(.30,1.35),(.27,1.55),(.33,1.82),(.30,1.93),(.12,1.99),(.10,2.05)]),altin,X,2.72,0,60),1.1,.75)
    OL(torna([(.31,1.33),(.33,1.36),(.31,1.39)],M('lap',(.03,.12,.5),.2),X,2.72,0,50),1.12,.8)
    for s in(-1,1): boru([(X+s*.33,2.7,1.86),(X+s*.40,2.62,1.60),(X+s*.34,2.42,1.38),(X+s*.18,2.30,1.36)],[.09,.075,.06,.055],altin);torna(yum([(0,-.06),(.06,-.03),(.06,.03),(0,.06)],4),altin,X+s*.16,2.28,1.36,18)
    torna(yum([(0,1.98),(.11,2.02),(.15,2.14),(.145,2.28),(.08,2.38),(0,2.4)]),altin,X,2.66,0,40);torna(yum([(0,1.78),(.09,1.84),(.13,2.0),(.14,2.12)]),altin,X,2.60,0,50,f=lambda a,h:1+.05*math.sin(a*16+h*50))
    torna(yum([(.155,2.27),(.17,2.32),(.19,2.62),(.20,2.66),(0,2.68)]),altin,X,2.66,0,60,f=lambda a,h:1+.03*math.cos(a*14))
    for k in range(3):
        for s in(-1,1): boru([(X+s*.03,2.50,2.34+k*.09),(X+s*.13,2.50,2.34+k*.09),(X+s*.19,2.52,2.40+k*.09)],[.02,.018,.004],altin)
    koy=M('koy',(.02,.01,.01),.2);
    for s in(-1,1): torna(yum([(0,-.022),(.03,0),(0,.022)],4),koy,X+s*.055,2.522,2.19,14)
    boru([(X-.02,2.52,2.17),(X,2.47,2.09),(X+.02,2.50,2.08)],[.018,.03,.02],altin)
    boru([(X+.36,2.35,.9),(X+.36,2.35,2.2)],.022,altin);torna(yum([(0,0),(.07,.05),(.05,.15),(0,.2)]),altin,X+.36,2.35,2.2,20)
    # sütunlar, perde, mangallar
    for x in(-2.75,2.75):
        torna([(.30,0),(.30,.18),(.23,.24),(.21,3.6),(.27,3.8),(.36,4.1),(.36,4.3)],sari,x,1.3,0,60);[torna([(.235,h),(.245,h+.05),(.235,h+.1)],mv,x,1.3,0,60) for h in(.6,1.4,2.2,3.0)]
    kutu(0,1.3,4.3,14,.6,.4,ahs,.02)
    for s in(-1,1):
        V=[(s*(1.75+i/30*.75),2.35+.06*math.sin(i*1.1),h) for i in range(31) for h in(0,4.3)];mesh('pr',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(30)],kizil)
    for x in(-1.45,1.45): torna(yum([(.20,0),(.22,.04),(.07,.1),(.05,.6),(.2,.78),(.27,.92),(.23,.92),(0,.82)]),bronz,x,1.35);alev(x,1.35,.90,1.6,34);alev(x+.08,1.40,.90,1.1,4);alev(x-.09,1.32,.90,1.0,4)
    isik('AREA',(-2.0,-3.2,4.2),(0,1.5,1),240,(1,.82,.58),1.6);isik('AREA',(2.8,-3.6,2.2),(0,1,1.2),70,(.70,.78,1),2.2);isik('AREA',(0,1.0,4.2),(0,2.6,1.8),60,(1,.80,.5),.8);dunya((.5,.40,.36),.32);standart()
elif z in('meydan','kule'):
    G,Kk=gun(),kar_();tas2=M('tas2',(.50,.44,.38),.85,0,2,.2,.25,20);tg=M('tg',(.36,.14,.09),.85,0,3,.3,.3,22);tg2=M('tg2',(.28,.20,.16),.85,0,3,.3,.3,22);krn=M('krn',(.60,.54,.46),.7,0,2,.2,.15);kar=M('kar',(.88,.90,.96),.8,0,2,.10,.45,9);dem=M('dem',(.03,.03,.035),.4,.6)
    gok((.17,.13,.24),(.012,.022,.075),.7,1,g=1.0)
    def kuleb(x,y,s,m=tas2):
        pencereli(x,y,2.4*s,2.0*s,9*s,m,4,12,.9*s,.7,seed=3,cam=(G,Kk),kr=krn);pencereli(x,y,1.5*s,1.4*s,12.2*s,m,3,16,.9*s,.75,seed=5,cam=(G,Kk),kr=krn);torna([(.72*s,0),(.60*s,.5*s),(.2*s,.95*s),(0,1.0*s)],krn,x,y,12.35*s,8);boru([(x,y,13.2*s),(x,y,16.2*s)],.045*s,dem)
    if z=='meydan':
        arazi(-16,16,-6,40,120,160,lambda x,y:.035*gz(x,y,1.4)+.014*gz(x,y,5)-.03*math.exp(-((x-.75)/.13)**2)-.03*math.exp(-((x+.75)/.13)**2),kar)
        kuleb(.35,20,.95)
        q=random.Random(5)
        for i,(x,y,w,h,m,n) in enumerate(((-4.3,3.4,2.6,5.0,tg,4),(-4.6,7.2,3.0,6.4,tas2,4),(-4.9,11.5,3.2,5.2,tg2,4),(-5.2,16,3.4,7.2,tg,5),(4.35,3.4,2.6,5.6,tg2,4),(4.7,7.4,3.0,4.8,tg,4),(5.0,11.6,3.2,6.8,tas2,4),(5.6,16.5,3.6,5.6,tg,5))):
            pencereli(x,y,w,3.4,h,m,n,max(4,int(h)),1.1,.62,yan=1 if x<0 else -1,seed=i+11,cam=(G,Kk),kr=krn);s=1 if x<0 else -1
            kutu(x+s*w/2+s*.03,y,.15,.06,3.0,.72,G,0);kutu(x+s*(w/2+.25),y,1.0,.55,3.1,.05,M('tn%d'%i,[(.5,.05,.05),(.05,.25,.12),(.06,.10,.32)][i%3],.8),.01);kutu(x,y,h+.16,w*1.04,3.5,.06,kar,.02)
        for x,y in((-2.45,1.6),(2.45,1.6),(-2.45,5.6),(2.45,5.6),(-2.5,9.6),(2.5,9.6)):
            torna(yum([(.12,0),(.13,.1),(.05,.2),(.04,1.0),(.035,2.3),(.06,2.35)]),dem,x,y,0,20);torna(yum([(0,2.36),(.12,2.42),(.15,2.55),(.09,2.70),(0,2.73)]),M('lmb',(1,.80,.50),.4,0,3,.1,0,em=9),x,y,0,24);torna([(.11,2.68),(.13,2.72),(0,2.84)],dem,x,y,0,20);isik('POINT',(x,y-.25,2.5),(0,0,0),45,(1,.72,.42))
        isik('AREA',(-1.5,1.2,3.6),(0,6,.8),150,(1,.78,.52),2.4)
        for i in range(0): 
            y=q.uniform(4.4,16);kisi(q.uniform(-2.3,2.3),y,q)
        isik('AREA',(-2.5,-3.5,4.6),(0,0,.8),190,(1,.80,.58),2);isik('AREA',(3,-3,3),(0,1,1),80,(.55,.66,1),2.4);dunya((.16,.20,.42),.8);standart()
    else:
        q=random.Random(9)
        for i in range(46):
            y=q.uniform(16,70);x=q.uniform(-1,1)*(5+y*.42);h=q.uniform(4,10)*(.6+y/60)-9;w=q.uniform(2.2,4.2);m=[tg,tas2,tg2][i%3]
            o0=len(S.collection.objects);pencereli(x,y,w,w,h+9,m,5,int((h+9)/1.0)+2,.5,.5,seed=i+40,cam=(G,Kk),kr=krn)
            for o in list(S.collection.objects)[o0:]: o.location.z-=9
        doseme(tas2,M('ts3',(.40,.35,.31),.85,0,2,.2,.2),.9,8,-4.2,3.0);arazi(-9,9,-5,2.6,130,60,lambda x,y:.045+.03*gz(x,y,.9)+.014*gz(x,y,4),kar)
        kutu(0,2.4,0,16,.36,.80,krn,.03);kutu(0,2.4,.80,16,.52,.12,tas2,.03);arazi(-8,8,2.16,2.64,160,6,lambda x,y:.93+.05*(1+gz(x,y,2)),kar)
        for i in range(-10,11): torna(yum([(.09,0),(.10,.06),(.06,.12),(.11,.32),(.05,.55),(.09,.66)]),mermer,i*.42,2.12,.08,20)
        # direk ve makara
        dx=.95;kutu(dx,1.35,0,.62,.62,.34,krn,.03);kutu(dx,1.35,.34,.40,.40,.30,krn,.03);boru([(dx,1.35,.6),(dx,1.35,9)],.05,M('bdr',(.80,.80,.78),.35,0,4,.1,.05));kutu(dx+.34,1.1,0,.40,.36,.46,dem,.02);boru([(dx+.18,.95,.52),(dx+.52,.95,.52)],.09,M('ip',(.62,.48,.28),.9,0,20,.3,.6,70))
        for x in(-2.6,2.7): torna(yum([(.12,0),(.13,.1),(.05,.2),(.04,1.0),(.035,1.7),(.06,1.75)]),dem,x,1.7,0,20);torna(yum([(0,1.76),(.12,1.82),(.15,1.95),(.09,2.10),(0,2.13)]),M('lmb',(1,.80,.50),.4,0,3,.1,0,em=9),x,1.7,0,24);isik('POINT',(x,1.4,1.95),(0,0,0),45,(1,.72,.42))
        isik('AREA',(-2.5,-3.5,4.6),(0,.6,.8),190,(1,.80,.58),2);isik('AREA',(3,-3,3),(0,1,1),80,(.55,.66,1),2.4);dunya((.16,.20,.42),.8);standart()
elif z=='demirci':
    tg=M('tg',(.42,.17,.10),.9,0,4,.35,.35,22);tg2=M('tg2',(.32,.13,.08),.9,0,4,.35,.35,22);drz=M('drz',(.22,.17,.14),.95);ahs=M('ahs',(.34,.19,.095),.6,0,3,.45,.35,25);dem=M('dem',(.08,.08,.09),.45,.8,6,.3,.15,40);bet=M('bet',(.36,.33,.30),.85,0,2,.25,.2,20)
    kutu(0,1.95,0,14,.2,9,drz,0);w,h=.36,.125;q=random.Random(1)
    for j in range(38):
        for i in range(-11,12): kutu(i*w+(j%2)*w/2,1.85,j*h,w-.018,.06,h-.018,tg if q.random()<.62 else tg2,.008)
    doseme(bet,M('be2',(.29,.26,.235),.85,0,2,.25,.2,20),1.1,7,-4.2,3)
    # ocak
    X=-1.75;kutu(X,1.4,0,1.35,.85,.82,tg2,.02);kutu(X,1.4,.82,1.5,.95,.09,bet,.02);kor=M('kor',(1,.26,.03),.9,0,14,.85,.5,30,em=5)
    for i in range(70): a,r=q.uniform(0,6.28),q.uniform(0,.42);kutu(X+r*math.cos(a),1.3+r*.55*math.sin(a),.91,.10,.09,q.uniform(.05,.13),kor if q.random()<.65 else dem,.02)
    alev(X-.1,1.32,1.0,1.7,40);alev(X+.13,1.36,1.0,1.3,8);alev(X+.02,1.25,1.0,1.1,6);torna([(.78,0),(.30,.85),(.22,3.6)],dem,X,1.45,2.0,4).rotation_euler=(0,0,math.pi/4)
    S.collection.objects[-1].location=(X-0,1.45,0);S.collection.objects.unlink(S.collection.objects[-1]);mesh('dvl',[(X-.72,1.0,2.0),(X+.72,1.0,2.0),(X+.72,1.85,2.0),(X-.72,1.85,2.0),(X-.22,1.35,2.85),(X+.22,1.35,2.85),(X+.22,1.8,2.85),(X-.22,1.8,2.85),(X-.22,1.35,6),(X+.22,1.35,6),(X+.22,1.8,6),(X-.22,1.8,6)],[(0,1,5,4),(1,2,6,5),(3,0,4,7),(4,5,9,8),(5,6,10,9),(7,4,8,11)],dem,False)
    # örs
    torna([(.24,0),(.26,.5),(.24,.52),(0,.52)],ahs,-.42,.95,0,30);kutu(-.42,.95,.52,.34,.2,.07,dem,.02);kutu(-.42,.95,.59,.16,.13,.10,dem,.02);kutu(-.42,.95,.69,.46,.19,.11,dem,.02);boru([(-.65,.95,.755),(-.93,.95,.77)],[.055,.01],dem)
    boru([(-.55,.85,.83),(-.18,.80,.83)],.018,ahs);kutu(-.55,.85,.80,.08,.17,.08,dem,.01)
    # alet panosu + tezgâh
    kutu(1.35,1.78,1.45,2.0,.05,1.15,ahs,.01)
    for i in range(8):
        x=.55+i*.23;boru([(x,1.72,2.45),(x,1.72,1.95-.04*(i%3))],.016,ahs if i%2 else dem);kutu(x,1.71,1.82-.04*(i%3),.13 if i%2 else .06,.05,.11,dem,.01)
    kutu(1.4,1.45,.80,2.2,.6,.08,ahs,.015)
    for x in(.42,2.38): kutu(x,1.45,0,.12,.5,.80,ahs)
    amp=M('amp',(1,.86,.6),.15,0,3,.1,0,em=1.6)
    for i in range(9): x=.55+i*.20;torna(yum([(0,.0),(.035,.0),(.035,.05),(.05,.10),(.045,.15),(0,.18)]),amp if i%3==0 else M('cm',(.85,.88,.90),.08,0,3,.05,0),x,1.35,.88,18)
    kutu(1.3,.62,0,.75,.75,.10,ahs,.02);torna([(.07,.10),(.05,.14),(.05,.46),(.20,.52),(.24,.56),(.20,.56)],dem,1.3,.62,0,24)
    kutu(-3.2,1.6,0,.8,.5,1.0,ahs,.02);kutu(-3.2,1.55,1.0,.7,.4,.45,ahs,.02)
    boru([(.3,.6,6),(.3,.6,3.35)],.012,dem);torna(yum([(.05,0),(.09,-.05),(.26,-.18),(.24,-.18),(.05,-.06)]),dem,.3,.6,3.35,30);torna(yum([(0,-.27),(.055,-.22),(.05,-.12),(0,-.1)]),M('am2',(1,.8,.5),.3,em=14,bump=0),.3,.6,3.35,18);isik('POINT',(.3,.45,3.0),(0,0,0),95,(1,.76,.48))
    isik('AREA',(-2.2,-2.8,3.8),(0,.8,.9),200,(1,.84,.66),1.8);isik('AREA',(2.9,-3,2.6),(0,.8,1),75,(.68,.78,1),2);dunya((.42,.42,.50),.42);standart()
elif z=='lokanta':
    kd=M('kd',(.42,.03,.05),.85,0,5,.3,.25,40);kd2=M('kd2',(.52,.05,.07),.8,0,5,.3,.25,40);ahs=M('ahs',(.26,.11,.05),.3,0,3,.45,.2,25);ortu=M('ortu',(.95,.94,.92),.8,0,3,.05,.1,50);by=M('by',(.95,.93,.88),.25);krs=M('krs',(.95,.97,1),.02,0,3,.02,0,tr=.7);fr1=M('fr1',(.80,.76,.68),.18,0,2,.1,.02);fr2=M('fr2',(.07,.06,.07),.18,0,2,.1,.02)
    kutu(0,1.9,0,14,.2,9,kd,0)
    for i in range(-14,15): kutu(i*.34,1.795,1.2,.17,.02,8,kd2,.004)
    kutu(0,1.78,0,14,.08,1.16,ahs,0);kutu(0,1.74,1.14,14,.12,.08,altin,.02);kutu(0,1.76,0,14,.1,.16,ahs,.02)
    for i in range(-7,8): kutu(i*.62,1.735,.28,.46,.03,.72,ahs,.02);kutu(i*.62,1.72,.36,.34,.02,.56,M('ah2',(.34,.16,.07),.3,0,3,.45,.2,25),.02)
    for i in range(-10,11):
        for j in range(0,16): kutu(i*.44,-4+j*.44,-.05,.435,.435,.05,fr1 if (i+j)%2 else fr2,.004)
    # aynalar
    ay=M('ay',(.70,.72,.76),.04,1,3,.05,0)
    for x in(-1.55,1.55):
        kutu(x,1.74,1.55,1.05,.06,1.75,altin,.04);kutu(x,1.70,1.64,.87,.03,1.57,ay,.01);OL(torna(yum([(0,0),(.3,.02),(.22,.10),(.1,.2),(0,.22)]),altin,x,1.72,3.28,40),1,.25)
    def avize(x,y,z_,s=1):
        boru([(x,y,z_+2.5),(x,y,z_+.1)],.018,altin);torna([(r*s,h*s) for r,h in yum([(0,-.32),(.06,-.26),(.03,-.18),(.10,-.05),(.04,.06),(.07,.14),(0,.2)])],altin,x,y,z_,30)
        for k,(R0,n,h0) in enumerate(((.52,10,-.02),(.30,6,.18))):
            for i in range(n):
                a=i*2*math.pi/n+k*.3;boru([(x+s*u*R0*math.cos(a),y+s*u*R0*math.sin(a),z_+s*(h0-.16*math.sin(u*math.pi)+.05*u)) for u in [t/8 for t in range(9)]],.011*s,altin);cx,cy,cz=x+s*R0*math.cos(a),y+s*R0*math.sin(a),z_+s*(h0+.05);torna([(0,0),(.04*s,.01),(.045*s,.03)],altin,cx,cy,cz,14);torna([(r*s,h*s) for r,h in yum([(.02,.03),(.045,.09),(.035,.15),(0,.18)],4)],M('mum',(1,.82,.52),.4,0,3,.1,0,em=11),cx,cy,cz,14)
                for g in range(3): torna(yum([(0,0),(.016,.03),(0,.07)],4),krs,cx-.05*g*math.cos(a)*s,cy-.05*g*math.sin(a)*s,cz-.09-.03*g,8)
        isik('POINT',(x,y-.1,z_-.15),(0,0,0),110,(1,.80,.52))
    avize(0,.9,3.75,1.15)
    def masa(x,y,s=1):
        n=120;V=[];P=[(0,.76),(.52,.76),(.55,.745),(.57,.70),(.60,.50),(.64,.22)];torna([(r*s,h) for r,h in P],ortu,x,y,0,120,f=lambda a,h:1+(.045*math.sin(a*11)*max(0,(.74-h)/.5) if h<.74 else 0));torna([(.06,0),(.05,.3)],ahs,x,y)
        for i in range(3): a=i*2.1+.6;px,py=x+.32*s*math.cos(a),y+.32*s*math.sin(a);torna([(0,.765),(.09,.765),(.13,.785),(.12,.785),(.09,.772)],by,px,py,0,30);torna(yum([(0,0),(.035,.003),(.006,.015),(.006,.09),(.035,.12),(.042,.2),(.038,.2),(.03,.13),(0,.105)]),krs,x+.2*s*math.cos(a+.7),y+.2*s*math.sin(a+.7),.765,20)
        torna(yum([(.05,0),(.055,.02),(.02,.05),(.015,.16),(.03,.18)]),altin,x,y,.765,20);torna([(.016,.18),(.016,.36),(0,.36)],by,x,y,.765,12);alev(x,y,1.12,.35,5,12)
    def sand(x,y,d):
        c=math.cos(d);s=math.sin(d);kutu(x,y,.42,.42,.42,.08,kd2,.03)
        for a in(-.17,.17):
            for b in(-.17,.17): boru([(x+a,y+b,0),(x+a,y+b,.42)],.018,altin)
        kutu(x-.0+.2*c,y+.2*s,.5,.42 if abs(s)>.5 else .05,.05 if abs(s)>.5 else .42,.52,kd2,.03)
    masa(-1.95,1.0);masa(1.95,1.0);masa(.0,1.25,.8);sand(-1.15,1.05,0);sand(1.15,1.05,math.pi);sand(-2.75,1.0,math.pi);sand(2.75,1.0,0)
    for x in(-2.95,2.95): torna(yum([(.2,0),(.22,.05),(.12,.12),(.2,.5),(.24,.62),(.2,.62)]),altin,x,1.5);[yaprak(x,1.5,.6,i*.75,R_.uniform(.6,1.0),M('yp',(.07,.27,.08),.5,0,4,.4,.05),sark=.55,n=10) for i in range(14)]
    isik('AREA',(-2.2,-2.8,4.2),(0,.8,.9),210,(1,.86,.68),1.8);isik('AREA',(2.9,-3,2.6),(0,.8,1),70,(.80,.84,1),2);dunya((.5,.40,.36),.42);standart()
elif z=='topsp':
    ahs=M('ahs',(.34,.19,.095),.55,0,3,.45,.35,18);dem=M('dem',(.10,.10,.11),.35,.85,6,.3,.15,40);amp=M('amp',(1,.84,.50),.2,0,3,.06,0,em=7)
    torna([(.80*math.sin(math.pi*i/40),-.80*math.cos(math.pi*i/40)) for i in range(41)],ahs)
    for k in range(6): o=torna([(.80+.035*math.cos(a*.785),.035*math.sin(a*.785)) for a in range(9)],dem,n=90);o.rotation_euler=(math.pi/2,0,k*math.pi/6)
    for t in(-60,-30,0,30,60): c,s=math.cos(math.radians(t)),math.sin(math.radians(t));torna([(.80*c+.032*math.cos(a*.785),.80*s+.032*math.sin(a*.785)) for a in range(9)],dem,n=90)
    for t,n in((-75,6),(-45,12),(-15,18),(15,18),(45,12),(75,6)):
        for i in range(n):
            a=2*math.pi*(i+.5)/n;c=math.cos(math.radians(t));d=Vector((c*math.cos(a),c*math.sin(a),math.sin(math.radians(t))));o=torna(yum([(.035,0),(.035,.04),(.062,.10),(.058,.15),(0,.185)],4),amp,0,0,0,16);o.location=d*.80;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();o=torna([(.048,-.01),(.048,.045),(.03,.045)],altin,0,0,0,16);o.location=d*.80;o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    isik('AREA',(-2,-3,2.5),(0,0,0),130,(1,.88,.7),1.4);isik('AREA',(2.6,-2.6,-.5),(0,0,0),45,(.6,.72,1),2);dunya((.4,.42,.55),.4);kamera((0,-8,0),(0,0,0),800,800,50,orto=2.15);S.render.film_transparent=True;S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA'
if __name__=='__main__' and not globals().get('OLC'): bpy.ops.render.render(write_still=True)
