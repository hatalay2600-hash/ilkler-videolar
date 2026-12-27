"""Karakterleri zeminli kartlara ve sayfalara dizer: python3 kartlar.py"""
import re,math,numpy as np,cv2,os,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import karakterler as KR
slug=lambda s:re.sub('[^a-z0-9]+','-',s.lower().translate(str.maketrans('çğıöşüâî','cgiosuai')).replace('i̇','i')).strip('-')
W,H=620,460; hx=lambda h:tuple(int(h.lstrip('#')[i:i+2],16) for i in(0,2,4)); mu=lambda c,k:tuple(int(max(0,min(255,v*k))) for v in(hx(c) if isinstance(c,str) else c)); kar=lambda a,b,t:tuple(int(x*(1-t)+y*t) for x,y in zip(a,b))
FN='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
BK=(58,40,44)
def grad(a,b,rad=False):
    y,x=np.mgrid[0:H*2,0:W*2]; t=(np.hypot((x-W)/W,(y-H)/H)/1.41 if rad else y/(H*2))[...,None]; return Image.fromarray((np.array(a)*(1-t)+np.array(b)*t).clip(0,255).astype(np.uint8))
def nokta_(im,k=.10,aci=.5):
    a=np.asarray(im).astype(np.float32); y,x=np.mgrid[0:H*2,0:W*2]; u=(x*math.cos(aci)+y*math.sin(aci))/13; v=(-x*math.sin(aci)+y*math.cos(aci))/13; r=.18+.30*np.hypot((x-W)/W,(y-H)/H)/1.41; m=np.hypot(np.mod(u,1)-.5,np.mod(v,1)-.5); m=np.clip((r-m)*8,0,1)[...,None]; return Image.fromarray((a*(1-k*m)).clip(0,255).astype(np.uint8))
def agac(d,x,y,s,c,r):
    d.polygon([(x-10*s,y),(x+10*s,y),(x+5*s,y-90*s),(x-5*s,y-90*s)],fill=(110,84,62),outline=BK)
    for i in range(9): a=r.uniform(0,6.28); q=r.uniform(0,55)*s; w=r.uniform(38,60)*s; X,Y=x+q*math.cos(a)*1.3,y-130*s+q*math.sin(a)*.8; d.ellipse([X-w,Y-w*.8,X+w,Y+w*.8],fill=mu(c,r.uniform(.88,1.12)))
def bulut(d,x,y,s,c=(250,250,248)): [d.ellipse([x+dx*s-w*s,y+dy*s-w*.7*s,x+dx*s+w*s,y+dy*s+w*.7*s],fill=c) for dx,dy,w in((-60,8,42),(-15,-12,56),(40,-4,48),(82,12,32))]
def dukkan(d,r,c,x0,x1,taban,cizgi=2):
    x=x0
    while x<x1:
        w=r.integers(130,240); h=r.integers(330,620); k=mu(c,r.uniform(.82,1.12)); d.rectangle([x,taban-h,x+w,taban],fill=k,outline=mu(c,.5),width=cizgi+1)
        for yy in range(int(taban-h+30),int(taban-60),74):
            for xx in range(int(x+20),int(x+w-36),52): d.rectangle([xx,yy,xx+30,yy+44],fill=mu(c,.70) if r.random()<.7 else (250,232,180),outline=mu(c,.5),width=cizgi)
        x+=w
def zemin(t,no):
    r=np.random.default_rng(no+7); tp,c=t[0],t[1]; c2=t[2] if len(t)>2 else None; w,h=W*2,H*2; A=hx(c)
    if tp=='isin':
        im=grad(hx(c2),A,True); d=ImageDraw.Draw(im); 
        for i in range(46): a=i/46*6.283+r.normal(0,.03); q=r.uniform(.004,.03); R0=r.uniform(330,520); d.polygon([(w/2+R0*math.cos(a),h/2+R0*math.sin(a)*.8),(w/2+1500*math.cos(a-q),h/2+1500*math.sin(a-q)),(w/2+1500*math.cos(a+q),h/2+1500*math.sin(a+q))],fill=mu(c,.80) if i%3 else (255,250,232))
        return nokta_(im,.08)
    if tp=='degrade': return nokta_(grad(A,hx(c2)),.10)
    if tp in('nokta','duz','leke'):
        im=grad(kar(A,(255,250,240),.38),mu(c,.84),True); d=ImageDraw.Draw(im)
        if tp=='leke':
            for i in range(26): q=[(232,71,140),(242,194,48),(53,182,201),(122,180,80)][i%4]; x,y,s=r.uniform(0,w),r.uniform(0,h),r.uniform(12,70); d.polygon([(x+s*(1+.45*math.sin(5*a+i))*math.cos(a),y+s*(1+.45*math.sin(5*a+i))*math.sin(a)) for a in np.linspace(0,6.28,40)],fill=q)
            for y in range(0,h,92): d.line([0,y,w,y],fill=mu(c,.8),width=3)
        return nokta_(im,.13)
    if tp in('cayir','savan','bugday','col'):
        im=grad(A,kar(A,(255,250,235),.6)); d=ImageDraw.Draw(im); [bulut(d,r.uniform(0,w),r.uniform(60,250),r.uniform(.8,1.5),kar(A,(255,255,255),.75)) for _ in range(4)]
        z={'cayir':(150,184,96),'savan':(222,186,100),'bugday':(226,182,82),'col':(226,164,96)}[tp]
        for j,(y,k) in enumerate(((560,.72),(620,.86))): d.polygon([(0,h),*[(x,y-46*math.sin(x/170+j*2+no)-20*math.sin(x/71+no)) for x in range(0,w+20,20)],(w,h)],fill=kar(mu(z,k),A,.28*(1-j)))
        if tp=='col': [d.polygon([(x,640),(x+14,640-q),(x+170,640-q-10),(x+200,640)],fill=(204,128,76),outline=BK,width=3) for x,q in((90,220),(930,280))]; d.ellipse([900,90,1040,230],fill=(255,240,190))
        if tp=='savan':
            for x,s in((170,1.1),(1050,1.4),(860,.7)): 
                d.polygon([(x-7*s,690),(x+7*s,690),(x+4*s,690-150*s),(x-4*s,690-150*s)],fill=(120,88,60),outline=BK); [d.line([x,690-120*s,x+q*s,690-170*s],fill=(120,88,60),width=int(7*s)) for q in(-60,60)]; [d.ellipse([x+(q-80)*s,690-(205+abs(q)*-.1)*s,x+(q+80)*s,690-150*s],fill=(132,152,84)) for q in(-60,0,60)]
        if tp=='cayir': [agac(d,x,650,s,(128,166,84),r) for x,s in((90,1.3),(1150,1.5),(980,.8))]
        d.rectangle([0,690,w,h],fill=z)
        for i in range(620): x,y=r.uniform(0,w),r.uniform(690,h); q=r.uniform(20,64)*(1.9 if tp=='bugday' else 1); (d.line([x,y,x+r.normal(0,10),y-q],fill=mu(z,r.uniform(.72,1.14)),width=4),tp=='bugday' and d.ellipse([x-6,y-q-18,x+6,y-q+12],fill=mu(z,1.08))) if tp!='col' else d.line([x,y,x+q,y],fill=mu(z,.9),width=3)
        return nokta_(im,.06)
    if tp=='orman':
        im=grad(A,kar(A,(240,245,225),.5)); d=ImageDraw.Draw(im)
        for k,(s,y) in enumerate(((1.4,560),(2.0,700),(2.7,880))):
            for x in np.arange(-60,w+120,250-20*k): 
                if k==2 and 260<x<w-260: continue
                agac(d,x+r.uniform(-60,60),y,s,kar((92,138,76),A,.55-.25*k),r)
        d.rectangle([0,860,w,h],fill=(120,146,84)); return nokta_(im,.07)
    if tp in('deniz','gok'):
        im=grad(A,kar(A,(255,252,240),.7)); d=ImageDraw.Draw(im); [bulut(d,r.uniform(0,w),r.uniform(70,h-100 if tp=='gok' else 380),r.uniform(1,2.4)) for _ in range(8 if tp=='gok' else 4)]
        if tp=='deniz':
            d.rectangle([0,520,w,h],fill=(74,142,178)); [d.arc([x,y,x+q,y+20],190,350,fill=(168,214,228),width=4) for x,y,q in zip(r.uniform(-50,w,90),r.uniform(530,h,90),r.uniform(50,130,90))]
        return nokta_(im,.06)
    if tp=='sehir':
        im=grad(kar(A,(235,240,245),.5),A); d=ImageDraw.Draw(im); dukkan(d,r,kar(A,(255,255,255),.30),-40,w,700); d.polygon([(0,h),(0,100),(250,190),(250,740)],fill=mu(c,.86),outline=BK,width=4); d.polygon([(w,h),(w,60),(w-240,180),(w-240,740)],fill=mu(c,.78),outline=BK,width=4)
        for sx,q in((0,1),(w,-1)):
            for y in(230,380,530): d.polygon([(sx+q*50,y),(sx+q*110,y+14),(sx+q*110,y+100),(sx+q*50,y+100)],fill=(250,232,186),outline=BK,width=3); d.polygon([(sx+q*145,y+20),(sx+q*200,y+32),(sx+q*200,y+104),(sx+q*145,y+102)],fill=mu(c,.62),outline=BK,width=3)
        d.rectangle([0,740,w,h],fill=mu(c,.74)); return nokta_(im,.08)
    if tp in('oda','raf','kitaplik','tezgah','notlar'):
        im=grad(kar(A,(255,250,240),.42),A); d=ImageDraw.Draw(im)
        if tp in('oda','notlar'):
            if tp=='oda':
                d.rectangle([70,110,370,520],fill=(214,234,242),outline=BK,width=7); d.line([220,110,220,520],fill=BK,width=6); d.line([70,310,370,310],fill=BK,width=6); d.polygon([(90,130),(200,130),(90,290)],fill=(240,248,252)); d.rectangle([880,140,1110,330],fill=mu(c,1.12),outline=BK,width=6); d.rectangle([905,165,1085,305],fill=mu(c,.86),outline=BK,width=3); d.rectangle([860,560,1240,920],fill=mu(c,.70),outline=BK,width=6); [d.rectangle([890,q,1210,q+90],outline=BK,width=4) for q in(600,720)]
            else:
                d.rectangle([40,40,w-40,700],fill=(200,166,120),outline=BK,width=8); P=[(r.uniform(70,w-220),r.uniform(60,560)) for _ in range(20)]
                for x,y in P: q=[(250,244,220),(246,226,150),(226,236,244)][r.integers(3)]; d.rectangle([x,y,x+130,y+110],fill=q,outline=BK,width=3); [d.line([x+16,y+30+i*20,x+r.uniform(70,112),y+30+i*20],fill=(140,130,130),width=4) for i in range(4)]; d.ellipse([x+56,y-6,x+74,y+12],fill=(200,50,50))
                [d.line([P[i][0]+65,P[i][1]+4,P[i+3][0]+65,P[i+3][1]+4],fill=(200,50,50),width=4) for i in range(0,16)]
        else:
            S=[(0,w)] if tp!='kitaplik' else [(0,400),(860,w)]
            for a,b in S:
                d.rectangle([a-10,0,b+10,h],fill=mu(c,.72 if tp=='kitaplik' else .92),outline=BK,width=5)
                for y in(230,460,690,920):
                    x=a+18
                    while x<b-40:
                        if tp=='kitaplik': q=r.uniform(22,46); hh=r.uniform(120,180); d.rectangle([x,y-hh,x+q,y],fill=[(156,74,62),(74,112,98),(196,148,74),(76,96,140),(120,84,120)][r.integers(5)],outline=BK,width=3); x+=q
                        elif tp=='tezgah' and y<=460: u=r.uniform(120,170); d.polygon([(x+30,y-u),(x+46,y-u),(x+54,y-50),(x+38,y-20),(x+22,y-50)],fill=(204,146,66),outline=BK,width=3); d.line([x+38,y-u-20,x+38,y-u],fill=BK,width=4); x+=96
                        else: q=r.uniform(50,84); hh=r.uniform(70,150); k=[(214,220,214),(188,128,80),(150,170,160),(206,190,150)][r.integers(4)] if tp=='raf' else [(188,104,62),(204,126,76),(170,92,56)][r.integers(3)]; d.rounded_rectangle([x,y-hh,x+q,y],18,fill=k,outline=BK,width=4); d.rectangle([x+q*.2,y-hh-16,x+q*.8,y-hh+4],fill=mu(k,.7),outline=BK,width=3); x+=q+26
                    d.rectangle([a-10,y,b+10,y+18],fill=mu(c,.55),outline=BK,width=4)
            if tp=='kitaplik': d.rectangle([500,90,780,520],fill=(236,242,236),outline=BK,width=7); d.line([640,90,640,520],fill=BK,width=5); d.line([500,300,780,300],fill=BK,width=5)
        return nokta_(im,.07).filter(ImageFilter.GaussianBlur(1.2))
    if tp=='neon':
        im=grad(hx(c2),A); d=ImageDraw.Draw(im); P=[(90,230,210),(240,110,190),(130,150,250)]
        for x,y,q,e in((30,60,330,230),(880,40,330,250),(20,360,280,220),(930,360,290,230)): d.rectangle([x,y,x+q,y+e],fill=mu(c2,.8),outline=P[0],width=6); [d.line([x+24,y+30+i*28,x+r.uniform(80,q-30),y+30+i*28],fill=P[r.integers(3)],width=6) for i in range(int(e/28)-1)]
        g_=im.filter(ImageFilter.GaussianBlur(16)); return nokta_(Image.blend(im,g_,.45),.10)
    if tp in('ates','magara'):
        im=grad(kar(A,(255,170,90),.30),mu(c,.55),True); d=ImageDraw.Draw(im)
        if tp=='magara': [d.line([(x,0),(x+r.normal(0,60),200),(x+r.normal(0,120),430)],fill=mu(c,.55),width=6) for x in range(40,w,130)]; [d.polygon([(x,h),(x+r.uniform(60,140),h-r.uniform(120,300)),(x+260,h)],fill=mu(c,r.uniform(.6,.95)),outline=BK,width=5) for x in list(range(-80,260,120))+list(range(900,w,120))]
        else:
            for x0 in(150,1090):
                for s,k in((1.,(232,96,36)),(.68,(250,168,50)),(.38,(255,232,140))): d.polygon([(x0+s*q*1.35,900-s*e*1.5) for q,e in((-120,0),(-130,120),(-70,90),(-80,230),(-10,160),(10,330),(60,180),(100,230),(90,110),(135,140),(120,0))],fill=k)
            [d.ellipse([x,y,x+q,y+q],fill=(255,190,90)) for x,y,q in zip(r.uniform(0,w,70),r.uniform(0,h,70),r.uniform(3,10,70))]
        return nokta_(im,.12)
    if tp in('yildiz','duman','yagmur'):
        im=grad(mu(c,.62),A); d=ImageDraw.Draw(im)
        if tp=='yildiz': [d.ellipse([x,y,x+q,y+q],fill=(250,246,220)) for x,y,q in zip(r.uniform(0,w,150),r.uniform(0,h,150),r.uniform(2,8,150))]; [bulut(d,x,y,2.6,kar(A,(235,230,250),.62)) for x,y in((110,830),(1130,800),(620,930))]; [d.polygon([(x+(26 if i%2==0 else 6)*math.cos(i*math.pi/4),y+(26 if i%2==0 else 6)*math.sin(i*math.pi/4)) for i in range(8)],fill=(255,250,225)) for x,y in((180,180),(1040,240),(980,90))]
        if tp=='duman': 
            for i in range(15): x=i*95-20; d.line([(x+44*math.sin(y/70+i),y) for y in range(h,int(r.uniform(150,420)),-16)],fill=mu(c,1.45),width=int(r.uniform(14,36)),joint='curve')
            im=im.filter(ImageFilter.GaussianBlur(9))
        if tp=='yagmur': [d.line([x,y,x-16,y+q],fill=kar(A,(230,240,255),.55),width=3) for x,y,q in zip(r.uniform(0,w,240),r.uniform(-50,h,240),r.uniform(40,120,240))]
        return nokta_(im,.09)
    raise ValueError(tp)
def yazi(im,xy,s,boy,renk,kon=0,ank='mm',krenk=(24,18,20)): d=ImageDraw.Draw(im); d.text(xy,s,font=ImageFont.truetype(FN,boy),fill=renk,anchor=ank,stroke_width=kon,stroke_fill=krenk)
LAT=('Boudica','Arminius','Marcus','Vercingetorix','Horatius','Livia','anthropus','Orrorin','pithecus')
BUY=lambda s:(s if any(q in s for q in LAT) else s.replace('i','İ')).upper()
def kart(png,ark,no,ad,g):
    im=zemin(ark,no).resize((W,H),Image.LANCZOS).convert('RGB'); k=Image.open(png).convert('RGBA'); im.paste(k,(0,0),k); c=Image.new('RGB',(W+12,H+44),g['kagit']); d=ImageDraw.Draw(c); d.rectangle([3,3,W+8,H+8],fill=BK); c.paste(im,(6,6)); t=f'{no:02d}. {BUY(ad)}'; f=ImageFont.truetype(FN,38); w=int(d.textlength(t,font=f))+44; x0=(W+12-w)//2; d.rectangle([x0,H-24,x0+w,H+38],fill=(252,247,232),outline=BK,width=5); d.text((W//2+6,H+6),t,font=f,fill=(26,20,22),anchor='mm'); return c
SAYFA=[('modern','MODERN KARAKTERLER',4,'#f2b84a',None),('antik','ANTİK ÇAĞ · 2000 YIL ÖNCE',3,'#e2b45c',('nokta','#d8c49a')),('tunc','TUNÇ ÇAĞI · 4000 YIL ÖNCE',3,'#dc9a54',('nokta','#d8bc8a')),('ilk insanlar','İLK İNSANLAR',3,'#e6b45a',('nokta','#d2a868')),('anime 1','ANİME KARAKTERLERİ 1',4,'#f08a7a',None),('anime 2','ANİME KARAKTERLERİ 2',4,'#7ac4d8',None),('anime 3','ANİME KARAKTERLERİ 3',4,'#a8c86a',None)]
YAR=[('Maskot','maskot',('isin','#f2b84a','#fce8b0')),('Sevimli Yoldaş','sevimli-yoldas',('nokta','#e0a85a'))]
if __name__=='__main__':
    top=0; no=1; os.makedirs('/home/claude/sayfalar',exist_ok=True)
    for g,bas,n,rk,ark0 in SAYFA:
        L=[(ad,f'arsiv_tip/{slug(g)}/{slug(ad)}.png',t.get('ark') or ark0) for ad,t in KR.K[g]]+([(a,f'arsiv_tip/yaratik/{p}.png',q) for a,p,q in YAR] if g=='anime 3' else [])
        G=dict(kagit=(246,238,218)); K=[]
        for ad,p,a in L: K.append(kart(p,a,no,ad,G)); no+=1
        cw,ch=K[0].size; gp=26; rr=math.ceil(len(K)/n); S=Image.new('RGB',(n*cw+(n+1)*gp,250+rr*(ch+gp)),G['kagit']); yazi(S,(S.width//2,128),bas,132,hx(rk),9)
        for i,c in enumerate(K):
            r_=i//n; son=len(K)-r_*n; kay=(n-min(n,son))*(cw+gp)//2; S.paste(c,(gp+(i%n)*(cw+gp)+kay,236+r_*(ch+gp)))
        S.save(f'/home/claude/sayfalar/{slug(g)}.jpg',quality=90); print(g,len(K),S.size)
