KARA=(.20,.26,.38)
def y_(x,z,h=0): return yer(x,z)+h
def s1(t,T,D): # tek dal
    z=1.18+.09*sm(0,1.8,t); I=zemin((0,1.5,0),(6-.3*t,2.1,14),.42,T,(3.2,1.1,6.5),1.6,(.6,1),.75,bul=7)
    x,y=850,1275+20*sm(0,1.8,t); z*=.95; uc=(bilgi('s1')['uc'][min(int(t*12),bilgi('s1')['n']-1)]); fx=x+(uc[0]-600)*z*1.12; fy=y-(900-uc[1])*z*1.12; g=titre(T)
    kisi(I,'s1',t,x,y,z*1.12,(fx+10,fy-110,1.75*g),(.24,.30,.43),T=T); alevkoy(I,fx,fy+14,370,T,1,-.10); return I
def s2(t,T,D): # dron
    e=sm(-.3,2.3,t); F=(0,y_(0,60,1.9),60); c=(L(10,-34,e),L(13,78,e**1.25),L(26,-95,e)); b=(0,L(1.2,6,e),L(60,75,e)); I=zemin(c,b,.46,T,F,34*titre(T),(-.35,1),.62,.0011,1,0,.9,1.25,yari=False)
    P=[(0,60,'y1',1),(1.5,60.9,'y2',-1),(-1.5,61.1,'y3',1),(1.1,58.5,'y4',-1),(-1.3,58.6,'y5',1)]; q=[]
    for i,(x,z,ad,yn) in enumerate(P): X,Y,s=iz((x,y_(x,z),z),c,b,.46); q.append((-s,X,Y,ad,yn,s,i))
    fx,fy,fs=iz(F,c,b,.46)
    for _,X,Y,ad,yn,s,i in sorted(q,key=lambda q:q[2]): o=s*1.72/818; kisi(I,ad if i!=4 else 'y2',.0+.08*i,X,Y+41*o,o,(fx,fy,1.3),(.20,.25,.36),ayna=yn<0,dz=60)
    alevkoy(I,fx,fy+2,max(9,fs*1.0),T,1,0,halo=1.2); return I
def grup(I,t,T,fx,fy,g,liste):
    for ad,x,y,o,b in liste: kisi(I,ad,t,x,y,o,(fx,fy,g*titre(T+.03*len(ad))),(.22,.28,.41),bul=b,T=T)
def s3(t,T,D): # yuzler
    k=sm(0,2.8,t); I=zemin((0,1.4,0),(-3+1.5*k,1.9,12),.45,T,(0,.6,5),1.3,(-.4,1),.6,bul=8); fx,fy=960,900
    grup(I,t,T,fx,fy-120,1.75,[('g2',640-14*k,1120,.92,1.1),('g4',1320+14*k,1130,.90,1.1),('g1',300-34*k,1210,1.18+.03*k,0),('g3',1640+34*k,1230,1.16+.03*k,0)])
    alevkoy(I,fx,1175,560,T,1,.05); return I
def s4(t,T,D): # yagmur geliyor
    k=sm(0,1.3,t); c=(0,3.2,-14); b=(6,10+5*k,60); I=zemin(c,b,.62,T*1.6,(0,1.9,2),22,(-.5,1),.75,.0011,1,0,0,1.15,yari=False)
    p=(np.mgrid[0:270,0:480][1]/480).astype(f32); q=(np.mgrid[0:270,0:480][0]/270).astype(f32); u=p+q*.16; e=1.02-.62*sm(-.2,1.4,t); n=cv2.remap(G2,((u*300)%256).astype(f32),((q*20-T*160)%256).astype(f32),1,borderMode=cv2.BORDER_WRAP); v=np.clip((u-e)/.22,0,1)*np.clip((q-.12)/.25,0,1)*np.clip((.80-q)/.10,0,1)*(.62+.38*n); v=cv2.resize(cv2.GaussianBlur(v,(0,0),1.5),(W,H))[...,None]*.80
    I=I*(1-v)+f32([.115,.135,.175])*v; q=[]
    for i,(x,z,ad,yn) in enumerate([(0,2,'y1',1),(1.3,2.9,'y2',-1),(-1.6,2.6,'y3',1),(2.3,2.2,'y4',-1)]): X,Y,s=iz((x-3.2,y_(x-3.2,z),z),c,b,.62); q.append((Y,X,ad,yn,s,i))
    fx=fy=0
    for Y,X,ad,yn,s,i in sorted(q): 
        o=s*1.72/818; uc=kisi(I,ad,.08*i,X,Y+41*o,o,(q[0][1]+30*1.2,q[0][0]-s*1.7,1.5),(.17,.21,.31),ayna=yn<0,dz=90)
        if ad=='y1': fx,fy=uc
    alevkoy(I,fx,fy+2,70,T,1,-.35); yagmur(I,T,.16*sm(.7,1.3,t),None); return I
def s5(t,T,D): # kime vereceksin
    k=sm(0,1.5,t); I=zemin((0,1.4,0),(1.2*k,2.1,12),.45,T,(-1.2,1.8,4),2.2,(.3,1),.5,bul=9); x,o=1010,1.30+.05*k; y=1300; B=bilgi('sirt'); uc=B['uc'][min(int(t*12),B['n']-1)]; fx=x+(uc[0]-600)*o; fy=y-(900-uc[1])*o; tt=2.95+t
    grup(I,tt,T,fx+80,fy,1.7,[('g2',640+10*k,1010,.86,0),('g4',1395-10*k,1015,.84,0),('g1',250+16*k,1090,1.04,0),('g3',1730-16*k,1100,1.02,0)])
    alevkoy(I,fx,fy+14,330,T,1,.12); kisi(I,'sirt',t,x,y,o,(fx+130,fy-250,.55),(.10,.13,.20),T=T); yagmur(I,T,.30+.15*k,(fx,fy,1,1)); return I
def s6(t,T,D): # kolun yoruldu
    k=sm(0,3.2,t); z=1.12+.16*k; I=zemin((0,1.4,0),(-2.5+.5*k,2.0,12),.42,T,(1.6,1.0,4.5),1.5,(-.5,1),.45,bul=8); x,y=800-40*k,1160+70*k; B=bilgi('s6'); uc=B['uc'][min(int(t*12),B['n']-1)]; fx=x+(uc[0]-600)*z; fy=y-(900-uc[1])*z; g=1.75-.35*k
    kisi(I,'s6',t,x,y,z,(fx+20,fy-110,g*titre(T)),KARA,isla=.45,T=T); alevkoy(I,fx,fy+14,L(380,300,k),T,L(1,.80,k),-.28-.15*sin(T*3)); yagmur(I,T,.55,(fx,fy,1,1)); return I
def s7(t,T,D): # uzatiyorsun
    k=sm(0,1.6,t); I=zemin((0,1.4,0),(.8*k,2.0,12),.45,T,(0,1.1,4.6),1.6,(.4,1),.5,bul=8); o=1.0; y=1110; xa,xb=560+60*k,1420-75*k; B=bilgi('s7a'); uc=B['uc'][min(int(t*12),B['n']-1)]; fx=xa+(uc[0]-600)*o; fy=y-(900-uc[1])*o
    kisi(I,'s7a',t,xa,y,o,(fx,fy-60,1.7*titre(T)),KARA,isla=.45,T=T); alevkoy(I,fx,fy+12,290,T,.92,-.30-.12*sin(T*3)); kisi(I,'s7b',t,xb,y+8,o,(fx-10,fy-60,1.7*titre(T)),KARA,isla=.45,T=T); yagmur(I,T,.75,(fx,fy,1,1)); return I
def s8(t,T,D): # uzerine kapaniyor
    k=sm(0,4,t); z=1.16+.10*k; I=zemin((0,1.3,0),(3-.6*k,1.6,12),.42,T,(1.4,.8,4),1.1,(-.6,1),.4,bul=8); x,y=860-20*k,1120+60*k; B=bilgi('s8'); uc=B['uc'][min(int(t*12),B['n']-1)]; fx=x+(uc[0]-600)*z; fy=y-(900-uc[1])*z; _at[:]=[fx,fy]
    kisi(I,'s8',t,x,y,z,(fx-60,fy-70,1.85*titre(T)),(.20,.26,.38),isla=.75,T=T,cep=True); alevkoy(I,fx-6,fy+10,250,T,.92,-.22-.06*sin(T*4)); yagmur(I,T,1.05,(fx,fy,.8,1)); sicra(I,T,'s8',(x-330*z,x+190*z),70,.9*sm(.2,1,t),.9); return I
YUR=[('y1',0),('y2',-1.5),('y4',-2.7),('y3',-4.0),('y5',-5.4)]
def yuruyen(t,T,kx,mes,h,bx,fov,liste,isik,gun,gg,E,g,X0=0,z0=0,hiz=1.35):
    c=(X0+kx+hiz*t*.9,y_(X0+kx,z0-mes)*.0+h,z0-mes); b=(c[0]+bx,h*.95+.25,z0); on=liste[0][1]; F=[X0+hiz*t+on+.55,y_(X0,z0,1.9),z0]; I=zemin(c,b,fov,T,F,2.6*titre(T),gun,gg,.0011,1,0,0,E,yari=False); Q=[]
    for i,(ad,dx) in enumerate(liste): x=X0+hiz*t+dx; Q.append((iz((x,(y_(round(x*2)/2,z0)+y_(math.floor(x*2)/2,z0))/2*0+yumus(x,z0),z0),c,b,fov),ad,i))
    fx,fy=iz(F,c,b,fov)[:2]
    for (X,Y,s),ad,i in Q:
        gl=np.zeros((60,300),f32); cv2.ellipse(gl,(150,30),(int(.62*s*.32),max(2,int(.05*s))),0,0,360,.62,-1); gl=cv2.GaussianBlur(gl,(0,0),6)[...,None]; X0_,Y0_=int(X-150-.12*s),int(Y-30)
        if 0<=X0_ and X0_+300<W and Y0_+60<H: I[Y0_:Y0_+60,X0_:X0_+300]*=1-gl
    uc=None
    for (X,Y,s),ad,i in Q[::-1]: o=s*(1.74 if ad in('y1','y3') else 1.62)/818; u=kisi(I,ad,t+i*.21,X,Y+41*o,o,(fx,fy,1.55*titre(T)),isik,dongu=True,isla=.3,dz=200); uc=u if i==0 else uc
    return I,uc,Q[0][0][2]
def yumus(x,z): a=np.floor(x); f=x-a; q=[(yer(float(a+i),z)) for i in(-1,0,1,2)]; k=[(1-f)**3/6,(3*f**3-6*f*f+4)/6,(-3*f**3+3*f*f+3*f+1)/6,f**3/6]; return sum(p*w for p,w in zip(q,k))
def s9(t,T,D): I,u,s=yuruyen(t,T,-2.4,7.4,1.15,.15,.42,YUR,(.30,.35,.46),(-.3,1),.95,1.35,.5,X0=20); alevkoy(I,*u,s*.55,T,1,-.45); yagmur(I,T,.45,(*u,.8,.8)); return I
def s10(t,T,D): # yakamiyorduk
    k=sm(0,1.4,t); z=1.18+.06*k; I=zemin((0,1.4,0),(-1+.4*k,1.7,12),.42,T,(0,0,0),0,(.5,1),.75,bul=8,E=1.3); kisi(I,'s10',t,960,1150+30*k,z,(400,300,.0),(.62,.60,.62),isla=.3,T=T); yagmur(I,T,.35); return I
def agac():
    su=cairo.ImageSurface(cairo.FORMAT_ARGB32,900,1000); c=cairo.Context(su); c.set_line_cap(cairo.LINE_CAP_ROUND); r=np.random.default_rng(12); U=[]
    def dal(x,y,a,l,w,d):
        n=5
        for i in range(n): a+=r.normal(0,.10); X,Y=x+sin(a)*l/n,y-cos(a)*l/n; c.set_line_width(w*(1-i*.07)); c.set_source_rgba(.045,.035,.035,1); c.move_to(x,y); c.line_to(X,Y); c.stroke(); c.set_line_width(max(.6,w*.22)); c.set_source_rgba(.30,.15,.07,.7); c.move_to(x-w*.28,y); c.line_to(X-w*.28,Y); c.stroke(); x,y=X,Y
        if d>=2: U.append((x,y,d))
        if d<7 and w>1.2:
            for s in((-1,1) if d<5 or r.random()<.7 else (1,)): dal(x,y,a+s*r.uniform(.25,.62),l*r.uniform(.66,.84),w*.64,d+1)
    dal(450,990,.03,250,52,0); a=np.frombuffer(su.get_data(),np.uint8).reshape(1000,900,4).astype(f32)/255; return a[...,[2,1,0,3]].copy(),U
AG=agac()
def s11(t,T,D): # yildirim, yanan agac (flas yok: isik yumusak artar)
    c=(0,1.7,-13); b=(1,4.6,10); ax,az=2.6,6; gy=yumus(ax,az); X,Y,s=iz((ax,gy,az),c,b,.50); g=sm(.18,.95,t); I=zemin(c,b,.50,T,(ax,gy+3.2,az-.7),30*g*titre(T),(-.5,1),.45,.0012,1,0,0,1.15,yari=False)
    r=np.random.default_rng(5); p=[(X-210,-20)]; N=26
    for i in range(1,N+1): q=i/N; p.append((L(X-210,X+4,q)+r.normal(0,13)*(q<1)+34*sin(q*9)*(1-q),L(-20,Y-s*5.2,q)))
    o=sm(0,.10,t)*(1-sm(.22,.75,t))
    if o>0:
        B=np.zeros((H,W),f32); P=(np.array(p)*8).astype(np.int32); cv2.polylines(B,[P],False,1,5,cv2.LINE_AA,3)
        for j in(7,12,17): q=np.array(p[j]); w=[q]; dr=r.choice([-1,1]); [w.append(w[-1]+[dr*r.uniform(12,46),r.uniform(18,44)]) for _ in range(6)]; cv2.polylines(B,[(np.array(w)*8).astype(np.int32)],False,.7,2,cv2.LINE_AA,3)
        h=cv2.resize(cv2.GaussianBlur(cv2.resize(B,(480,270),interpolation=cv2.INTER_AREA),(0,0),7),(W,H)); I+=o*(B[...,None]*f32([.85,.92,1.1])+h[...,None]*f32([.55,.75,1.2])*1.5)
    k=s*7.2/1000; A=cv2.resize(AG[0],None,fx=k,fy=k,interpolation=cv2.INTER_AREA); h_,w_=A.shape[:2]; x0,y0=int(X-450*k),int(Y-985*k); a,bb,cc,d=max(0,x0),max(0,y0),min(W,x0+w_),min(H,y0+h_); S=A[bb-y0:d-y0,a-x0:cc-x0]; I[bb:d,a:cc]=I[bb:d,a:cc]*(1-S[...,3:])+S[...,:3]*(1+f32([3.2,1.5,.5])*g)
    gl=np.zeros((H,W),f32); cv2.ellipse(gl,(int(X),int(Y-4)),(int(s*.75),int(s*.13)),0,0,360,.75,-1); I*=1-cv2.GaussianBlur(gl,(0,0),s*.09)[...,None]*(1-.45*g)
    U=AG[1]; sec=sorted(range(len(U)),key=lambda i:(i*7919)%101)[:26]
    for j,i in enumerate(sorted(sec,key=lambda i:U[i][1])): 
        ux,uy,_=U[i]; q=sm(.15+.025*j,.7+.03*j,t)
        if q>.02: alevkoy(I,x0+ux*k,y0+uy*k+14,s*(1.7+1.0*((j*37)%10)/10)*q,T+j*.7,1,-.3,s=j,halo=.16,gen=1.25)
    yagmur(I,T,.35,(X,Y-s*4,1.6,.7*g)); return I
def s12(t,T,D): I,u,s=yuruyen(t,T,-.6,3.9,1.25,.1,.42,[('y5',0),('y4',-1.35),('y2',-2.6)],(.22,.27,.38),(.4,1),.6,1.2,.5,X0=60); alevkoy(I,*u,s*.55,T,1,-.45); yagmur(I,T,.6,(*u,1,1)); return I
def s13(t,T,D): # uyuyakaldi
    k=sm(0,3.6,t); z=1.14+.12*k; s=1-sm(1.15,2.15,t); kor=sm(1.2,2.0,t)*(1-sm(2.8,3.8,t)); g=max(.0,s); I=zemin((0,1.4,0),(2-.4*k,1.8,12),.42,T,(1.2,1,4.4),1.4*g,(.6,1),.32,bul=8,E=L(1.05,.72,1-s)); x,y=820,1150+55*k; B=bilgi('s12'); uc=B['uc'][min(int(t*12),B['n']-1)]; fx=x+(uc[0]-600)*z; fy=y-(900-uc[1])*z
    am=np.array([.125,.165,.26]); kisi(I,'s12',t,x,y,z,(fx+10,fy-90,1.75*g*titre(T)+.16*kor),tuple(am+.06*s),isla=.25,T=T)
    if kor>0: q=cv2.resize(hale(fx,fy+16,52),(W,H))[...,None]*kor*(.8+.2*sin(T*5)); I+=q*f32([.75,.20,.04]); cv2.circle(I,(int(fx),int(fy+18)),9,(1.1*kor,.38*kor,.08*kor),-1,cv2.LINE_AA)
    if g>.03: alevkoy(I,fx,fy+14,330*g**.6,T,max(.35,g),-.25)
    du=sm(1.6,2.3,t)*.30 # duman
    if du>0:
        a=np.zeros((H//4,W//4),f32)
        for i in range(26): p=((T*.38+i/26)%1); cv2.circle(a,(int((fx+sin(p*6+i*.2+T)*46*p-p*90)/4),int((fy-p*560)/4)),int(3+p*17),float((1-p)*.55),-1,cv2.LINE_AA)
        a=cv2.resize(cv2.GaussianBlur(a,(0,0),6),(W,H))[...,None]*du*1.6; I=I*(1-a)+f32([.36,.40,.48])*a
    yagmur(I,T,.40,(fx,fy,1,g)); return I
def et():
    su=cairo.ImageSurface(cairo.FORMAT_ARGB32,1100,620); c=cairo.Context(su); K_=(.07,.04,.05)
    def yol(p,r,w=9,kp=True):
        c.new_path(); c.move_to(*p[0]); [c.curve_to(*q) for q in p[1:]]; 
        if kp: c.close_path()
        if r: c.set_source_rgb(*r); c.fill_preserve() if w else c.fill()
        if w: c.set_source_rgb(*K_); c.set_line_width(w); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    yol([(690,330),(770,300,840,262,880,232),(872,190,925,170,945,205),(985,205,985,262,940,266),(880,300,790,360,720,392)],(.90,.85,.74)); yol([(300,430),(240,330,330,190,480,200),(620,190,740,280,735,350),(730,430,620,470,520,468),(420,480,330,475,300,430)],(.50,.20,.16)); yol([(320,430),(420,470,640,455,725,360),(715,430,615,462,520,460),(430,470,350,465,320,430)],(.34,.12,.12),0); yol([(360,300),(400,235,470,220,530,228),(470,245,410,270,385,325)],(.70,.36,.28),0)
    for a,b in(((430,330),(470,300)),((520,360),(575,322)),((590,390),(640,350))): c.move_to(*a); c.line_to(*b); c.set_line_width(6); c.set_source_rgb(*K_); c.stroke()
    a=np.frombuffer(su.get_data(),np.uint8).reshape(620,1100,4).astype(f32)/255; return a[...,[2,1,0,3]].copy()
ET=et()
def s14(t,T,D): # soguk yemek
    k=sm(-.2,1.2,t); I=zemin((30,y_(30,30,1.25),28.2-.1*k),(30,y_(30,30),30.6),.42,T,(0,0,0),0,(.3,1),.25,E=.95,yari=False); gl=np.zeros((H,W),f32); cv2.ellipse(gl,(930,735),(330,44),0,0,360,.8,-1); I*=1-cv2.GaussianBlur(gl,(0,0),16)[...,None]; a=ET.copy(); a[...,:3]*=f32([.40,.50,.72]); bas(I,a,960,560,1.02+.05*k); x0,y0=960-561,560-316; r=np.random.default_rng(int(T*24)//2)
    for i in range(16):
        x,y=r.uniform(300,1620),r.uniform(300,960); 
        for j in range(5): an=r.uniform(-1.2,1.2); v=r.uniform(6,30); cv2.circle(I,(int((x+sin(an)*v)*8),int((y-cos(an)*v)*8)),int(r.uniform(1,2.4)*8),(.42,.50,.64),-1,cv2.LINE_AA,3)
    yagmur(I,T,.85); return I
GOZ=[(960,600,1.25,.05),(610,560,.85,.30),(1370,548,.9,.5),(330,655,1.05,.75),(1610,640,1.1,.9),(770,505,.5,.65),(1180,498,.48,.95),(480,480,.36,1.05),(1490,474,.38,1.15),(1800,540,.62,1.2),(150,530,.6,1.1)]
def s15(t,T,D): # karanlikta gozler
    k=sm(0,2.2,t); I=zemin((0,1.0,.9*k),(-3,1.45,12),.46,T,(0,0,0),0,(.3,1),.10,bul=4,E=.42)*f32([.70,.88,1.15])
    q=(np.mgrid[0:H,0:W][0]/H).astype(f32)[...,None]; I*=1-.72*np.clip((q-.36)/.10,0,1)*sm(-.4,.5,t)
    for i,(x,y,o,b) in enumerate(sorted(GOZ,key=lambda q:q[2])):
        o=o*(1+.16*k); x=W/2+(x-W/2)*(1+.07*k)+9*o*sin(T*1.3+i*2); y=y+14*k*o+6*o*sin(T*2.1+i*2); v=sm(b,b+.16,t); kp=1-max(0,1-abs(((T+i*.7)%1.9)-1.2)/.08); S=o*62; eg=.10*sin(i*3+T*.8)
        for sg in(-1,1):
            ex,ey=x+sg*.44*S,y+sg*eg*S; h=.13*S*v*kp
            if h<.5: continue
            g=cv2.resize(hale(ex,ey,S*.34),(W,H))[...,None]*.40*v*kp; I+=g*f32([.62,.72,.22])
            for w_,c in((.17,(.62,.66,.20)),(.13,(.92,.95,.48)),(.07,(1.,1.,.86))): cv2.ellipse(I,(int(ex*8),int(ey*8)),(int(w_*S*8),int(h*w_/.17*8)),float(-16*sg),0,360,c,-1,cv2.LINE_AA,3)
    yagmur(I,T,.24); I*=1-sm(2.05,2.35,t); return I
SAHNE=[(0,1.72,s1),(1.72,3.80,s2),(3.80,6.50,s3),(6.50,7.80,s4),(7.80,9.15,s5),(9.15,12.40,s6),(12.40,14.0,s7),(14.0,18.20,s8),(18.20,22.0,s9),(22.0,23.36,s10),(23.36,24.60,s11),(24.60,25.58,s12),(25.58,29.28,s13),(29.28,30.20,s14),(30.20,32.6,s15)]
