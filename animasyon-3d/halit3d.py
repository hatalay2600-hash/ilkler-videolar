"""HALIT ANLATICI: gercek yuz portresi (5 ifade + agiz sekilleri) + yeni govde, canli kol, bilek, parmak (oyun.py/canli.py).
python3 halit3d.py plan.json cikti   plan: {"fps":24,"cekim":[{"id":"h","sure":8,"kelimeler":[["Bak",.2,.4]],"ifade":[[0,"duz"],[2,"saskin"]],"jest":[[0,"sarkik","sarkik"],[.4,"anlat","sarkik"]],
 "tisort":"#3f3a40"}]}   ifade: duz gulen saskin uzgun merakli. Cikti: cikti/<id>/0000.webp 1500x1300, seffaf, belden yukari (HIZLI=1: 750x650, 3 kat hizli, yatay kosede fark gorunmez). Kare atlama/TERS cekim.py gibi."""
import sys,os,json,math; A=sys.argv[1:]; sys.argv=['x']
from tip3 import *; from tip3 import _olcu; import canli,oyun,karakterler as KR; from PIL import Image
import glob; Y=[q for q in [os.path.join(os.path.dirname(os.path.abspath(__file__)),'halit/')]+glob.glob('/root/.claude/skills/synced/*/animasyon-uret/sablon/video/public/halit/') if os.path.exists(q+'kafa_duz.png')][0]   # portreler becerinin icinden gelir, depoya konmaz
oku=lambda f:cv2.imread(Y+f,-1).astype(np.float32)
CENE=dict(duz=0,gulen=9,saskin=16,uzgun=0,merakli=0); W,H=(750,650) if os.environ.get('HIZLI') else (1500,1300); BAS=1.20   # bas buyuklugu
def maske(ad,sh):
    d=CENE[ad]; P=np.array([(0,0),(700,0),(700,150),(610,330),(588,470),(541,474),(512,555),(484,600),(446,636),(405,664),(365,682),(330,681),(290,664),(258,636),(225,600),(198,555),(163,474),(118,470),(88,330),(0,150)],float); P[6:16,1]+=d*np.clip((P[6:16,1]-540)/120,0,1); m=np.zeros(sh[:2],np.float32); cv2.fillPoly(m,[np.int32(P)],1.,cv2.LINE_AA); return cv2.GaussianBlur(m,(0,0),1.2)
YUZ={}
for a_ in CENE: q_=oku(f'kafa_{a_}.png'); q_=q_[:804]; ic=cv2.erode((q_[...,3]>200).astype(np.uint8),np.ones((3,3)),iterations=9); kn=(ic==0)&(np.arange(len(q_))[:,None]<330); l_=q_[...,:3].min(2); q_[...,:3]=np.where((kn&(l_>95)&(q_[...,:3].max(2)-l_<42))[...,None],np.float32([34,28,30]),q_[...,:3]); q_[...,3]*=maske(a_,q_.shape); YUZ[a_]=q_   # sac kenarindaki beyaz kirinti
AG={k:oku(f+'.png') for k,f in dict(A='v_A',a='v_yarim',O='v_O',U='v_U',M='v_M',gO='gulen_O',gU='gulen_U',gM='gulen_M').items()}
def vis(h): return 'M' if h in'mbp' else 'O' if h in'oö' else 'U' if h in'uüfv' else 'A' if h in'aeıi' else 'a'
def visem(sn,K):
    for w,a,b in K or []:
        if a-.04<=sn<=b+.02:
            h=[q for q in w.replace('I','ı').replace('İ','i').lower() if q.isalpha()]
            if h: return vis(h[min(len(h)-1,int(min(.999,max(0,(sn-a+.04)/(b-a+.04)))*len(h)))])
def ust(o,s,x,y): h,w=s.shape[:2]; r=o[y:y+h,x:x+w]; al=s[...,3:]/255; r[...,:3]=r[...,:3]*(1-al)+s[...,:3]*al
def kapak(o,g,ad): # goz kirpma: ust kapak iner
    ac={'saskin':1.35}.get(ad,1.); 
    for cx in(251,447):
        cy=346; ten=np.median(o[cy+34:cy+58,cx-30:cx+30,:3].reshape(-1,3),0); kp=o.copy(); m=np.zeros(o.shape[:2],np.float32); cz=m.copy()
        for x in range(-46,47):
            e=math.sqrt(max(0,1-(x/46.5)**2)); y0=int(cy-23*ac*e-1); y1=int(cy+16*e+1); yb=int(round(y0+(y1-y0)*g))
            if yb>y0: m[y0:yb,cx+x]=1; cz[max(y0,yb-3):yb+1,cx+x]=1
        yy=np.arange(o.shape[0])[:,None,None]; kp[...,:3]=ten*np.clip(.80+.20*(yy-(cy-24))/40,.8,1.); m=cv2.GaussianBlur(m,(0,0),1.6)[...,None]; cz=cv2.GaussianBlur(cz,(0,0),.8)[...,None]; o[...,:3]=o[...,:3]*(1-m)+kp[...,:3]*m; o[...,:3]=o[...,:3]*(1-cz*.9)+np.float32([40,32,36])*cz*.9
def kafa(sn,I,K,to):
    j=max([0]+[i for i,u in enumerate(I) if u[0]<=sn]); ad=I[j][1]; o=YUZ[ad].copy()
    v=visem(sn,K)
    if v:
        s=AG[{'M':'gM','U':'gU'}.get(v,'gO')] if ad=='gulen' else AG[v]
        if ad=='gulen' and v=='a': s=cv2.resize(s,(275,95)); s=cv2.copyMakeBorder(s,27,36,0,0,cv2.BORDER_CONSTANT)
        ust(o,s,212,487)
    g=max(0,1-abs((sn+to)%3.1-2.7)/.085); g=max([g]+[1.15*max(0,1-abs(sn-u[0]-.02)/.12) for u in I[1:] if u[1]!=I[max(0,I.index(u)-1)][1]])   # yuz, goz kapaliyken degisir
    if g>.25: kapak(o,min(1,g*1.25),ad)
    return o
_yy,_xx=np.mgrid[:H,:W]; HALKA=(_yy<1179)|(np.hypot(_xx-741,_yy-816.5)<472.5)   # HalitHalka.tsx kesimi, kare olcusunde
def temizle(o):
    "halka kesince govdeden kopan parca (parmak ucu) havada kalmasin"
    n,lb,st,_c=cv2.connectedComponentsWithStats(((o[...,3]>30)&HALKA).astype(np.uint8),connectivity=8)
    if n>2: b=1+int(st[1:,4].argmax()); kop=cv2.dilate(((lb>0)&(lb!=b)).astype(np.uint8),np.ones((7,7)))>0; o=o.copy(); o[kop&(lb!=b),3]=0
    return o
def uret(c,cik,fps):
    t=KR.e(sac='#1d1a1c',ten='#f0bd97',kiyafet=[('tisort',c.get('tisort','#4a4550')),('pantolon','#34506e') if 0 else KR.pn('#34506e','#2b2b2b')],yas=.36,kas=.66,kilo=1.04,don=0); t['kadraj']=1.5; k,_=portre(t,W//5,H//5,False,1); k.ciz_yuz=lambda *a,**z:None
    sc=bpy.context.scene; cam=sc.camera; from bpy_extras.object_utils import world_to_camera_view as wc; from mathutils import Vector
    cam.location.z+=.235; [setattr(o,'hide_render',True) for o,X,w,u in k.parc if isinstance(w,str) and w=='bas']
    c0,r0,*_x=_olcu(k); d=f"{cik}/{c['id']}"; os.makedirs(d,exist_ok=True); n=round(c['sure']*fps); to=sum(map(ord,c['id'])); K=c.get('kelimeler'); I=c.get('ifade') or [[0,'duz']]; fn=oyun.sahne(c['sure'],'konus',K,c.get('jest'),to)
    for i in (range(n) if not int(os.environ.get('TERS','0')) else range(n-1,-1,-1)):
        y=f'{d}/{i:04d}.webp'
        if os.path.exists(y) or ('kare' in c and i not in c['kare']): continue
        sn=i/fps; P,_,_,_=canli.poz(k,fn,sn*12,c['sure']*12); bas=dict(P['head']); P['head']=[('y',bas['y']*.35),('x',bas['x']*.6),('z',bas['z'])]
        k.koy(don=c.get('don',0),P=P,yuz={},bak=(0,0)); bpy.context.view_layer.update(); a=cila(k,{},(0,0),W,H,1.25).astype(np.float32)
        M=k.mat(P)[1]['head']; pr=lambda v:(lambda u:np.array([u.x*W,(1-u.y)*H]))(wc(sc,cam,Vector(map(float,k.son[0]((M@np.r_[v,1])[None,:3])[0])))); ce=pr(c0-[0,r0[1]*.92,-r0[2]*.5]); te=pr(c0+[0,r0[1]*.9,r0[2]*.5]); v=te-ce; an=math.atan2(v[0],-v[1]); s=np.linalg.norm(v)/520*BAS
        bx,by=int(ce[0]),int(ce[1]); b_=a[by+4:by+60,bx-60:bx+60]; kr_=((b_[...,:3].max(2)<120)&(b_[...,3]>200)).astype(np.uint8); nn,lb,st,_c=cv2.connectedComponentsWithStats(kr_)
        for z in range(1,nn): # boyundaki minik lekeler
            if st[z,4]<150: mk=cv2.dilate((lb==z).astype(np.uint8),np.ones((9,9))); b_[...,:3]=cv2.inpaint(b_[...,:3].clip(0,255).astype(np.uint8),mk,5,cv2.INPAINT_TELEA)
        q=kafa(sn,I,K,to%7*.4); q[...,:3]*=q[...,3:]/255; ca,sa=math.cos(an)*s,math.sin(an)*s; cx,cy=350,672; M2=np.float32([[ca,-sa,ce[0]-ca*cx+sa*cy],[sa,ca,ce[1]+c.get('cene',-6)-sa*cx-ca*cy]]); q=np.clip(cv2.warpAffine(q,M2,(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC),0,255)
        go=cv2.GaussianBlur(np.roll(q[...,3],26,0),(0,0),2)/255; go[:max(0,by-60)]=0; go=go[...,None]; a[...,:3]*=1-go*np.float32([.34,.32,.17])
        al=q[...,3:]/255; A_=a[...,3:]/255; oa=al+A_*(1-al); rgb=(q[...,:3]+a[...,:3]*A_*(1-al))/np.maximum(oa,1e-4); o=np.concatenate([rgb,oa*255],2).clip(0,255).astype(np.uint8); o=temizle(o); Image.fromarray(o[...,[2,1,0,3]]).save(y,quality=92,method=3)
    return dict(id=c['id'],kare=n,fps=fps,w=W,h=H)
if __name__=='__main__':
    P=json.load(open(A[0])); B=[uret(c,A[1],P.get('fps',24)) for c in P['cekim']]; json.dump(B,open(f'{A[1]}/bilgi.json','w')); print('tamam')
