"""YouTube profil fotografi (1000x1000) ve banner (2560x1440, guvenli alan x 507-2053, y 508-931)."""
import film_seker as SK, film_tugla as T, film_jilet as J
from motor import *
import cv2,numpy as np
q=math.sin; pi=math.pi
def isn(k,w,h,cx,cy,c0,c1,n,nk,nr,a=.55):
    R(k,0,0,w,h,c0); L=w+h
    for i in range(n): z=2*pi*i/n; k.dol([(cx,cy),(cx+L*math.cos(z),cy+L*q(z)),(cx+L*math.cos(z+pi/n),cy+L*q(z+pi/n))],c1,ham=True)
    k.nokta((-60,-60,w+60,h+60),28 if w>1500 else 24,lambda x,y:max(0,.42*(math.hypot((x-cx)*(h/w if w>h else 1),y-cy)/nr-.45)),nk,a)
def koy(k,im,x,y,w,ak=0,siyah=0,asin=1):
    "BGRA resmi cikartma gibi koyar: beyaz ve siyah kontur"
    im=im.copy(); pay=80; im=cv2.copyMakeBorder(im,pay,0,pay,pay,cv2.BORDER_CONSTANT,value=(0,0,0,0)); al=im[...,3]
    if asin: al=cv2.erode(al,np.ones((3,3),np.uint8),iterations=asin); al=cv2.GaussianBlur(al,(3,3),0); im[...,3]=al
    m=(al>90).astype(np.uint8)*255
    # kucuk kopuk parcalari at
    n,lb,st,_=cv2.connectedComponentsWithStats(m); b=1+int(np.argmax(st[1:,4])); m=np.where(lb==b,255,0).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
    def kat(r,c): e=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); d=cv2.GaussianBlur(cv2.dilate(m,e),(0,0),1.6); o=np.zeros_like(im); o[...,:3]=c; o[...,3]=np.clip((d.astype(float)-90)*3,0,255); return o
    s=(w)/(im.shape[1]-2*pay)
    for o in ([kat(ak+siyah,(20,13,18))] if siyah else [])+([kat(ak,(255,255,255))] if ak else [])+[im]:
        i=skia.Image.fromarray(cv2.cvtColor(o,cv2.COLOR_BGRA2RGBA).copy(order='C'),colorType=skia.kRGBA_8888_ColorType) if 1 else 0
        k.c.save(); k.c.translate(x-pay*s,y-pay*s); k.c.scale(s,s); k.c.drawImage(i.withDefaultMipmaps(),0,0,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); k.c.restore()
def kay(k,ad,w,h): im=k.y.makeImageSnapshot().resize(w,h,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); im.save(ad,skia.kPNG)
def profil(yuz,ad):
    N=1000; k=Kagit(2,(N,N)); isn(k,N,N,500,470,'#ffb81c','#ffd04a',16,'#f07a12',560,.9)
    k.dol([(60,1040),(110,930),(250,850),(500,820),(750,850),(890,930),(940,1040)],'#3a3432'); im=cv2.imread(f'/home/claude/toon/halit/{yuz}.png',-1); koy(k,im,72,86,856,17,15,2); kay(k,ad,N,N)
def banner(ad):
    BW,BH=2560,1440; k=Kagit(1.5,(BW,BH)); c=k.c; isn(k,BW,BH,1280,700,'#1f5fc4','#2f78e0',30,'#123c86',620,.9)
    # tezgah
    kutu(k,-40,1010,2600,1460,'#a8693a',None,16); [k.cizgi([(x,1064),(x,1440)],10,.95,.95,ham=True,c='#744322') for x in range(560,2100,250)]; k.nokta((0,1060,BW,BH),26,lambda x,y:.30*(y-1060)/380,'#5f3418',.8)
    # yan paneller
    def panel(P,f):
        k.kes(yol(P)); f(); k.bit(); k.cizgi(P+[P[0]],34,.98,.98,ham=True); k.cizgi(P+[P[0]],15,.98,.98,ham=True,c='#ffffff')
    def sol():
        R(k,-60,-60,700,200,'#7a4a2a'); c.save(); c.translate(-250,0); c.scale(.95,.95); SK.f_mut(k); c.restore(); SK.kulah(k,395,1330,.98,0,0,1); a=-40; s=.86; X,Y=120,1375; hx,hy=X+30,Y-1040*s
        insan(k,'jul',X,Y,s,dict(yaw=.45,egim=-6,bas=-3,I=dict(kizgin=1,goz=-.3,kas=.1,agiz=.25,bakis=(.8,-.1)),sol=(40,200),sag=((X+118*s-X)/s,-215),aysol=(-80,0),aysag=(90,0),elt=('acik','yumruk')),{1:lambda k,z:SK.cekic(k,float(z[0][0]),float(z[0][1]),18,.95,200)})
    panel([(-60,-60),(585,-60),(465,1500),(-60,1500)],sol)
    def sag():
        R(k,1900,-60,2620,120,'#6fb0a0'); c.save(); c.translate(1900,70); c.scale(.95,.95); T.f_yatak(k); c.restore(); X,Y,s=2262,1385,.88; T.pen(k,2395,430,300,560,.62,wn=12)
        insan(k,'ing',X,Y,s,dict(yaw=.35,bas=2,I=dict(gul=1,kas=.4,goz=-.2,agiz=.1,bakis=(.6,0)),sol=(-110,250),sag=(150,40),elt=('yumruk','acik')),{1:lambda k,z:T.tek(k,float(z[0][0])+20,float(z[0][1])-36,1.0,-6),0:lambda k,z:T.mala(k,float(z[0][0]),float(z[0][1])-10,-16,.9)})
    panel([(2105,-60),(2620,-60),(2620,1500),(2010,1500)],sag)
    # ust ve alt sus (yalniz televizyonda gorunur)
    SK.fincan(k,860,360,.85,.3); [SK.kup_(k,x,y,.9,a,*(SK.PEM if i%2 else ())) for i,(x,y,a) in enumerate(((1090,300,-14),(1215,390,10)))]; T.tek(k,1400,250,1.5,-12); J.jil(k,1640,350,1.05,16); J.ustura(k,1850,190,.62,28); T.para(k,700,210,58)
    SK.fincan(k,1960-40,1230+0,.01) if 0 else None
    for i,x in enumerate((650,892,1134,1376,1618,1860)): kutu(k,x-92,1110,x+92,1390,['#ffd23a','#ff7a5c','#5fc3d6','#8fd86a','#ff9db0','#b79af0'][i],None,13)
    SK.kulah(k,650,1370,.30); T.pen(k,849,1150,86,200,1,wn=8); J.jil(k,1134,1250,.78,-20); SK.kup_(k,1374,1300,1.05); T.para(k,1618,1250,66); SK.fincan(k,1852,1310,.44,.2,buhar=0)
    # Halit
    im=cv2.imread('/home/claude/imza/jilet/hal/h/0320.webp',-1); w=1500*.425; bb=im[...,:3].astype(int); ust=np.array([34,138,222]); O=bb[1000:1150,700:760].reshape(-1,3); ana=np.median(O,0); M=(np.abs(bb-ana).sum(2)>60)&(bb[...,2]>bb[...,0]+60)&(bb[...,2]<190)&(im[...,3]>200); M[:,:470]=0; M[:,760:]=0; M[:795]=0; M=cv2.dilate(M.astype(np.uint8),np.ones((5,5),np.uint8))>0; M[:,:470]=0; print(ana,M.sum()); im[M,:3]=ana; c.save(); c.clipRect(skia.Rect(0,0,2560,1012)); koy(k,im,748-760*.425,508-135*.425+4,w,14,16,1); c.restore(); k.cizgi([(522,1012),(2026,1012)],16,.98,.98,ham=True)
    # yazi
    X=1455; k.yaz('HOW WAS',X,590,168,'#ffffff',36); k.yaz('IT MADE?',X,742,196,'#ffd23a',42)
    c.save(); c.translate(X,882); c.rotate(-1.5); g=skia.Font(Kagit._kalin,50); t='by Halit  •  true stories, drawn daily'; w=g.measureText(t); kutu(k,-w/2-34,-40,w/2+34,40,'#e0342c',None,11); k.yaz(t,0,0,50,'#ffffff'); c.restore(); kay(k,ad,BW,BH)
if __name__=='__main__':
    profil('duz','teslim/YouTube_Profil.png'); profil('gulen','teslim/YouTube_Profil_Gulen.png'); banner('teslim/YouTube_Banner.png')
    b=cv2.imread('teslim/YouTube_Banner.png'); tv=cv2.resize(b,(1280,720),interpolation=3); ms=cv2.resize(b[508:932],(1280,212),interpolation=3); mb=cv2.resize(b[508:931,507:2053],(1280,350),interpolation=3)
    P=[]
    for a in('YouTube_Profil','YouTube_Profil_Gulen'):
        p=cv2.resize(cv2.imread(f'teslim/{a}.png'),(400,400),interpolation=3); m=np.zeros((400,400,1)); cv2.circle(m,(200,200),200,1,-1,cv2.LINE_AA); P.append((p*m+255*(1-m)).astype('uint8'))
    kc=np.full((400,480,3),255,np.uint8); kc[150:246,40:136]=cv2.resize(P[0],(96,96),interpolation=3); kc[150:246,200:296]=cv2.resize(P[1],(96,96),interpolation=3); kc[180:220,350:390]=cv2.resize(P[0],(40,40),interpolation=3)
    cv2.imwrite('/tmp/kg.jpg',np.vstack([tv,ms,mb,np.hstack(P+[kc])]))
