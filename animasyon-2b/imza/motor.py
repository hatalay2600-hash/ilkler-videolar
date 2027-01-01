"""Ortak film motoru: altyazi, kosede Halit (halkasiz), gecis, filigran, hatirlatma. Film dosyasi AYAR(...) cagirir."""
import sys,os,json,subprocess,cv2,glob
from mekan2 import *
F=24
class M: pass
A=M()
def ayar(klasor,sari,dil='tr',halit=True):
    A.d=klasor; A.KW=json.load(open(f'{klasor}/kelime.json')); A.SURE=A.KW[-1][2]+(.35 if klasor!='yavru' else .8); A.sari=set(sari); A.FON={}; A.h={}; A.halit=halit; A.dil=dil; A.FIL=['Halit ATALAY','ABONE OL','TAKİP ET'] if dil=='tr' else ['Halit ATALAY','SUBSCRIBE','FOLLOW']; A.HT=.56; A.HX=1600 if YATAY else 270
def sozsuz(sure): 'konusmasiz film: Halit yok, altyazi yok, yalniz silik ad'; A.d='.'; A.KW=[]; A.SURE=sure; A.sari=set(); A.FON={}; A.h={}; A.halit=False; A.FIL=['Halit ATALAY']*3; A.HT=9; A.HX=0
def bs(s,n=0): KW=A.KW; return [KW[i][1] for i in range(len(KW)) if ' '.join(q[0] for q in KW[i:i+len(s.split())])==s][n]
def fon(k,ad,f,*a,dx=0):
    if ad not in A.FON: q=Kagit(1.5 if YATAY else 2); f(q,*a); A.FON[ad]=q.y.makeImageSnapshot()
    k.c.save(); z=1.5 if YATAY else 2; k.c.scale(1/z,1/z); k.c.drawImage(A.FON[ad],dx*z,0,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); k.c.restore()
def kam(k,z,cx=W/2,cy=900,dx=0,dy=0,ac=0): k.c.translate(cx+dx,cy+dy); k.c.rotate(ac); k.c.scale(z,z); k.c.translate(-cx,-cy)
kirp=lambda t,*L:any(a<=t<a+.12 for a in L)
def golge(k,x,y,w,a=.45): k.c.save(); k.c.translate(x,y); k.c.scale(1,.16); k.c.drawCircle(0,0,w,k.boya(k.mur,a)); k.c.restore()
def dunya(c):
    if YATAY: c.scale(.72,.72); c.translate(0,-190)
def halit(k,t):
    "kosede, arkasinda daire yok; govde karenin sol alt kosesine oturur"
    L=sorted(glob.glob(f'{A.d}/hal/h/*.webp')) if 'L' not in A.__dict__ else A.L; A.L=L
    if not L or not A.halit: return
    i=min(int(t*12),len(L)-1)
    if i not in A.h: A.h.clear(); q=cv2.imread(L[i],-1); A.h[i]=skia.Image.fromarray(cv2.cvtColor(q,cv2.COLOR_BGRA2RGBA),colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kUnpremul_AlphaType)
    c=k.c; z=.42 if YATAY else .52; c.save(); c.translate((190 if YATAY else 205)-750*z,PH-1300*z+14); c.scale(z,z); c.drawImage(A.h[i],0,0,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); c.restore()
def baslik(k,satirlar,y=360,ac=-2,cx=540,genis=740,enb=190,ara=.98):
    '''KAPAK YAZISI: satirlar=[(yazi,renk),...]. Her satir kendiliginden sigar: kontur dahil x 150-930, ortali. kapak.json icin yazi_kutu dondurur.'''
    X0,X1,Y0,Y1=9e9,-9e9,9e9,-9e9; f=lambda s,b:skia.Font(Kagit._kalin,b).measureText(s); en(' ',10); yy=None
    for s,c in satirlar:
        b=min(enb,genis*100/f(s,100)); w=f(s,b); kn=b*.21; ust=.17*b*any(q in s for q in'İÖÜĞ'); alt=.17*b*any(q in s for q in'ÇŞ,'); yy=y+ust*.6 if yy is None else yy+b*ara*.5+ust; k.yaz(s,cx,yy,b,c,kn,ac=ac); r=math.radians(abs(ac)); h=b*.40+kn/2; gw=(w/2+kn/2)*math.cos(r)+h*math.sin(r); gh=h+(w/2)*math.sin(r); X0,X1,Y0,Y1=min(X0,cx-gw),max(X1,cx+gw),min(Y0,yy-gh-ust),max(Y1,yy+gh+alt); yy+=b*ara*.5+10+alt
    return [round(X0),round(Y0),round(X1),round(Y1)]
def en(s,b):
    if not hasattr(Kagit,'_kalin'): Kagit(1).yaz('A',0,0,10)
    return skia.Font(Kagit._kalin,b).measureText(s)
buyuk=lambda s:(s.upper() if getattr(A,'dil','tr')=='en' else s.replace('i','İ').replace('ı','I').upper()).strip('.,?!')
def kare(SB,t,kk=2):
    k=Kagit(kk,(PW,PH)); c=k.c; j=max(i for i,(f,a) in enumerate(SB) if a<=t+1e-6); G=.24; S_=A.SURE; KW=A.KW
    def ciz(j): f,a=SB[j]; b=SB[j+1][1] if j+1<len(SB) else S_; c.save(); dunya(c); f(k,t-a,b-a); c.restore()
    d=t-SB[j][1]
    if d<G and j>0:
        f,a=SB[j-1]; c.save(); dunya(c); f(k,t-a,SB[j][1]-a); c.restore(); u=S(0,G,d); x=-420+(PW+840)*u; Q=[(-900,-10),(x,-10),(x-420,PH+10),(-900,PH+10)]; Q=[(PW-q,y) for q,y in Q] if j%2 else Q; c.save(); c.clipPath(yol(Q),True); ciz(j); c.restore(); e=[Q[1],Q[2]]; k.cizgi(e,60,1,1,ham=True); k.cizgi(e,40,1,1,c='#fffdf5',ham=True)
    else: ciz(j)
    q=int(t//2); s=A.FIL[q%3]; x,y=[(1640,60),(1560,1030),(960,50),(1700,540),(620,60)][q%5] if YATAY else [(860,80),(800,1790),(240,80),(830,1860),(560,70)][q%5]; tm=S_*A.HT; a=.34*S(0,.25,t%2)*(1-S(1.75,2,t%2)); a=0 if tm-.1<t<tm+2.2 else a
    if a>.01: c.saveLayerAlpha(None,int(a*255)); k.yaz(s,x,y,42,'#ffffff',7); c.restore()
    halit(k,t); g=S(tm,tm+.2,t)*(1-S(tm+1.9,tm+2.1,t))
    if g>0: [k.yaz(s,A.HX,110+76*i-50*(1-g),56,cc,16) for i,(s,cc) in enumerate(((A.FIL[1],'#ff5c48'),(A.FIL[2],'#ffd64a')))]
    for i,(w,a,b) in enumerate(KW):
        nx=KW[i+1][1] if i+1<len(KW) else 99
        if a-.04<=t<min(b+.16,nx-.04): s=buyuk(w); z=.84+.16*S(a-.04,a+.08,t); f=min(1,(1100 if YATAY else 630)/en(s,112)); k.yaz(s,*((1010,965) if YATAY else ((725 if A.halit else 540),1600)),112*z*f,'#ffe03a' if s in A.sari else '#ffffff',30*max(.75,f),ac=-1.5)
    return k
def dizi(SB,t): im=kare(SB,t).y.makeImageSnapshot().resize(PW,PH,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); return cv2.cvtColor(im.toarray(colorType=skia.kRGBA_8888_ColorType),cv2.COLOR_RGBA2BGR)
def calis(SB):
    if sys.argv[1]=='dene':
        L=[cv2.resize(dizi(SB,float(q)),(768,432) if YATAY else (432,768),interpolation=cv2.INTER_AREA) for q in sys.argv[2].split(',')]; n=int(sys.argv[3]) if len(sys.argv)>3 else 6; L+=[L[0]*0]*((-len(L))%n); cv2.imwrite('/tmp/a.jpg',np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]))
    elif sys.argv[1]=='sure': print(round(A.SURE*F))
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]); p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{PW}x{PH}','-r',str(F),'-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE); [p.stdin.write(dizi(SB,i/F).tobytes()) for i in range(a,min(b,round(A.SURE*F)))]; p.stdin.close(); p.wait()
