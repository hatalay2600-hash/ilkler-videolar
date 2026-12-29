"""Pantomim denemesi: polis kutugun ustunde. t saniye, tek surekli oyun."""
import sys; DN_=sys.argv[1:]; sys.argv=['x']
import kayik as KY
BEL=((2.30,4.20,-.30),(1,.1,-.7),(-.75,-.45,.35),(.3,.1,-1))
from kayik import *
KY.OUT='/home/claude/kayik/k2'
kk=lambda t,*p:float(np.interp(t,[a for a,_ in p],[b for _,b in p]))
def yum(t,*p):
    "anahtar pozlar arasi yumusak gecis + durus"
    for (a,u),(b,v) in zip(p,p[1:]):
        if t<=b: return u+(v-u)*S(a,b,t)
    return p[-1][1]
def hiz(t): return kk(t,(0,0),(1.25,0),(1.7,70),(2.4,210),(3.3,400),(3.62,400),(3.95,-60),(4.3,-400),(4.75,-380),(5.15,0),(7.72,0),(8.10,230),(8.7,330),(8.84,250),(9.04,0),(99,0))   # derece/sn
_T=np.arange(0,14,1/240); _H=np.cumsum([hiz(t)/240 for t in _T])
def aci(t): return float(np.interp(t,_T,_H))
def faz(t): return math.radians(aci(t))*190/330*2*pi/1.0*.95
def egim(t0):
    "butun govdenin kutuk ustunde yatmasi (derece, + ileri)"
    t=t0 if t0<6.55 else max(6.55,t0-.95)
    d=yum(t,(0,0),(2.5,0),(2.8,-5),(3.05,3),(3.3,6),(3.7,-15),(4.05,15),(4.6,-8),(5.05,17),(5.4,-13),(5.7,8),(5.95,-3),(6.15,0),(7.75,0),(7.95,-9),(8.2,13),(8.48,-17),(8.78,20),(9.05,-15),(9.4,0))
    return d
dn_=lambda t:S(3.0,3.4,t)
def govde(t0):
    "govdenin toplam egilmesi: x one, y donus, z yana (derece)"
    t=t0 if t0<6.55 else max(6.55,t0-.95); f=faz(t); g=min(1,abs(hiz(t))/260); q=t-5.0
    x=yum(t0,(0,-15),(1.0,-15),(1.2,9),(1.6,9),(1.85,-13),(2.9,-13),(3.2,8),(4.95,4),(5.1,0),(5.95,0),(6.2,-20),(6.45,-6),(7.3,-6),(7.5,-19),(7.95,-19),(8.1,27),(8.42,27),(8.56,-3),(8.72,-3),(8.9,4),(9.72,4),(9.99,-22)); y=-20*S(6.42,6.6,t0)*(1-S(7.2,7.4,t0)); z=11*S(6.42,6.6,t0)*(1-S(7.2,7.4,t0))
    m=S(3.0,3.4,t)*(1-S(4.95,5.05,t)); x+=m*13*sin(f*.55+.5); z+=m*11*sin(f*.55*.5)
    m=S(7.75,7.95,t)*(1-S(8.8,9.0,t)); x+=m*30*sin((t-7.75)*10.8+pi); z+=m*16*sin((t-7.75)*8)
    m=(5.0<t<6.2)*math.exp(-1.6*max(0,q)); x+=m*30*sin(q*11.5); z+=m*17*sin(q*8+1)
    x+=3*sin(f*2)*g; return x,y,z
def oyun(k,i,n):
    t0=i/12; t=t0 if t0<6.55 else max(6.55,t0-.95)   # .95 sn ek durus: ustunu silkeler
    P=rahat(k); f=faz(t); g=min(1,abs(hiz(t))/260); a=2*pi*t; k.serbest=0
    k.donek=yum(t0,(0,66),(6.02,66),(6.3,24),(7.95,24),(8.12,58),(8.36,58),(8.52,30),(8.9,30),(9.0,62),(9.9,62),(10.1,58))
    # bacaklar: hiz arttikca adim buyur
    for q,o_ in(('L',0),('R',pi)):
        s_,c_=sin(f+o_),cos(f+o_); up=(-10+34*s_)*g; kn=(26+34*c_)*g; bacak(P,q,up,kn,3+2*g)
    # denge ani: tek ayak
    d=S(5.02,5.18,t)*(1-S(5.72,5.98,t))
    if d>0: w=sin((t-5.0)*15); bacak(P,'L',-52*d+10*w*d,62*d,6); bacak(P,'R',-10*d,20*d,3)
    # omurga: kalca once, omuz ve bas sonra (her omur biraz gec kalir)
    for no,(b,pay) in enumerate((('spine01',.16),('spine02',.22),('spine03',.26),('spine04',.20),('spine05',.16))):
        x_,y_,z_=govde(t0-no*.042); P[b]=[('z',z_*pay),('x',x_*pay),('y',y_*pay)]
    nx,ny,nz=govde(t0-.26); mx,my,mz=govde(t0-.10); P['neck02']=[('x',(mx-nx)*-.35),('z',(mz-nz)*-.4)]
    om=9*S(6.25,6.45,t0)*(1-S(7.95,8.1,t0))+7*abs(sin(f))*g*dn_(t); P['clavicle.L']=[('z',om*(1.6 if 6.4<t0<7.4 else 1))]; P['clavicle.R']=[('z',-om)]
    # kollar
    bel=BEL; tek=S(2.45,2.75,t); ac_=S(3.0,3.25,t); dn2=S(7.78,8.0,t)*(1-S(9.0,9.15,t)); dn=max(S(3.3,3.75,t)*(1-S(5.0,5.12,t)),dn2); de=S(5.0,5.15,t)*(1-S(5.95,6.2,t)); selam=S(7.30,7.5,t0)*(1-S(7.75,7.9,t0)); silk=S(6.40,6.6,t0)*(1-S(7.22,7.4,t0)); kask=S(.35,.6,t)*(1-S(.95,1.15,t))
    for q,sg in(('L',1),('R',-1)):
        th=f*.55*(1 if sg>0 else 1)+(0 if sg>0 else pi); x,y,z=bel[0]
        A=np.array([x,y,z]); E=np.array(bel[2]); U=np.array(bel[3]); y_=.3; dr=np.array(bel[1],float)
        A2=np.array([2.6,3.0+.35*sin(a*2.4+sg),.6]); E2=np.array([.85,-.25,.35]); U2=np.array([.0,.3,1.])
        A3=np.array([2.3,.6-2.7*cos(th),2.5*sin(th)]); E3=np.array([.35,cos(th),-sin(th)*-1+.2]); U3=np.array([-.6,.3,.5])
        w=sin((t-5.0)*13+(sg>0)*2.1); A4=np.array([1.9,.9-1.2*w,3.1 if sg>0 else -2.5]); E4=np.array([.15,.5*w+.15,1. if sg>0 else -1.]); U4=np.array([0,.3,1.])
        for m,(p,e,u,yy) in((ac_,(A2,E2,U2,.05)),(dn,(A3,E3,U3,.05)),(de,(A4,E4,U4,.0)),(S(6.1,6.35,t)*(1-S(7.72,7.86,t)),(np.array(bel[0]),np.array(bel[2]),np.array(bel[3]),.3)) if t>6.05 else (0,(A,E,U,.3))):
            A=A*(1-m)+p*m; E=E*(1-m)+e*m; U=U*(1-m)+u*m; y_=y_*(1-m)+yy*m
        if q=='R' and t<3.3: # once tek el: havada zarifce denge arar
            m=tek*(1-ac_); A=A*(1-m)+np.array([2.9,2.0+.5*sin(t*11),1.2])*m; E=E*(1-m)+np.array([.7,.35+.35*sin(t*11-.8),.5])*m; U=U*(1-m)+np.array([-.2,.8,.4])*m; y_=y_*(1-m)+.02*m
        if q=='R': # omzunu silkeler
            m=silk; vur=(t0-6.6)*2.6; p_=vur%1 if vur>0 else 0; dok=1 if p_<.55 else 0; su_=S(0,.55,p_) if p_<.55 else 1-S(.55,1,p_); kal=sin(pi*s01(.55,1,p_)); k.serbest=m>.5; OM=k.J[B['upperarm01.L']['head']]; hx_,hy_,hz_=OM[0]+.78+.70*su_,OM[1]+.50-.75*su_+.55*kal,OM[2]+.62+.30*su_
            e_=np.array([.88,-.10-.55*su_,-.18]); e_/=np.linalg.norm(e_); W_=np.array([hx_,hy_,hz_])-e_*1.55; A=A*(1-m)+np.array([-W_[0],k.yb-W_[1],W_[2]])*m; E=E*(1-m)+np.array([-e_[0],e_[1],e_[2]])*m; U=U*(1-m)+np.array([.1,.9,-.5])*m; y_=y_*(1-m)+(.10+.22*su_)*m; dr=dr*(1-m)+np.array([.5,-.9,.5])*m
        if q=='R':
            for m,p_ in((kask,(2.35,-2.05,-.15)),(selam,(2.75,-1.75,1.25))):
                A=A*(1-m)+np.array(p_)*m; E=E*(1-m)+np.array([-.25,1,.15])*m; U=U*(1-m)+np.array([-.7,-.1,.7])*m; y_=y_*(1-m)+.08*m
        m=S(9.72,9.98,t0) # dususun ilk pozuna akar
        A=A*(1-m)+np.array([2.9,.9,2.9 if sg>0 else -2.3])*m; E=E*(1-m)+np.array([.2,.8,.7 if sg>0 else -.7])*m; U=U*(1-m)+np.array([-.2,.4,.8])*m; y_=y_*(1-m); dr=dr*(1-m)+np.array([1,-.6,-.3])*m; dn=dn*(1-m)
        du=0; A=A*(1-du)+np.array([1.9,5.0,.4])*du; E=E*(1-du)+np.array([.1,-1,.1])*du; U=U*(1-du)+np.array([-.2,.1,1])*du
        elle(k,P,q,*A,tuple(dr*(1-dn)+np.array([1,-.3,-.2])*dn),tuple(E),tuple(U),y_); k.serbest=0
    # bas: once kafa, sonra beden. hx - asagi bakar, hy kameraya donus
    hy=yum(t0,(0,-44),(.95,-44),(1.18,0),(5.98,0),(6.18,-20),(7.9,-14),(8.05,14),(8.36,14),(8.52,-22),(8.74,-22),(8.9,0),(10.2,0)); hx=yum(t,(0,-4),(1.0,-4),(1.2,26),(1.6,26),(1.8,4),(2.4,20),(2.8,0),(5.0,2),(5.15,24),(5.6,20),(6.0,0),(6.3,-7),(6.98,-7),(7.12,22),(7.42,22),(7.58,0),(7.85,0),(8.0,18),(8.3,-6),(8.6,16),(9.0,-10)); sb=S(6.42,6.6,t0)*(1-S(7.15,7.3,t0)); hy=hy*(1-sb)+22*sb; hx=hx*(1-sb)+16*sb; m=S(9.75,9.98,t0); hx=hx*(1-m)-10*m; P['head']=[('x',hx-9*g*dn_(t)),('y',hy),('z',6*sin(f)*g*.4*dn_(t))]
    kr=1. if any(c<t<c+.12 for c in(.72,1.72,6.7,7.66,7.86)) else 0
    pan=S(2.6,3.3,t)*(1-S(5.9,6.1,t)); gur=(1-S(.95,1.15,t))+S(6.05,6.25,t)*(1-S(6.98,7.05,t)); fark=S(1.05,1.2,t)*(1-S(1.7,1.9,t))+S(7.0,7.15,t)
    tel=max(S(3.0,3.4,t)*(1-S(5.95,6.12,t)),S(7.8,7.95,t)); ort=S(1.7,2.0,t)*(1-S(2.8,3.1,t)); sasi=S(1.05,1.17,t)*(1-S(1.62,1.8,t)); ord_=S(8.05,8.16,t0)*(1-S(8.42,8.52,t0)); caresiz=S(8.5,8.6,t0)*(1-S(8.75,8.9,t0))
    yz=dict(gul=1.25*gur-.5*tel-.7*caresiz+.25*ort,kis=.62*gur+.35*ort,acik=1.7*tel+1.3*sasi+1.6*ord_+.6*caresiz,kkalk=1.0*gur+1.7*tel+1.5*sasi+1.7*ord_+1.1*caresiz-.5*ort,ac=1.25*tel*(.75+.25*sin(f))+.25*gur,dis=1 if tel>.5 else 0,o=.75*ord_+.55*sasi,genis=.7*tel,kin=.35*ort,kir=kr); bk=(0,-14) if 8.05<t0<8.44 else (8,-10) if sasi>.5 else (6*math.sin(t0*9),0) if tel>.6 else (7,-8) if 6.42<t0<7.3 else (-3,0); return P,yz,bk,.0
def otur(k,i,n):
    """u=0: ayaklari kayar; .33 kut diye oturur; 1.05-3.55 kutukle doner; sonra islak bakakalir, el sallar"""
    u=i/12; P=rahat(k); s_=S(0,.30,u); q=max(0,u-.33); zp=math.exp(-5.5*q)*sin(q*21)*(u>.33); don_=S(1.0,1.25,u)*(1-S(3.4,3.6,u)); isl=S(3.45,3.6,u); el_=S(4.35,4.6,u)
    k.donek=yum(u,(0,58),(.33,60),(.62,40),(1.0,40),(1.2,60),(3.4,60),(3.65,34),(4.6,26),(5.6,24))
    for q_,sg in(('L',1),('R',-1)): sl=3.5*sin(u*7+sg)*(1-don_)*(u>.5); bacak(P,q_,(-90-16*zp+sl)*s_-20*sin(pi*s_)*(sg>0),(16+26*max(0,zp)+10*don_)*s_,7+3*s_,(-14*s_+12*zp))
    x=yum(u,(0,-22),(.2,-34),(.36,30),(.55,-4),(.9,6),(1.3,24),(3.3,24),(3.6,16),(4.4,16),(5.6,20))+13*zp; z=8*sin(u*2.6)*(u>.6)
    for no,(b,pay) in enumerate((('spine01',.18),('spine02',.22),('spine03',.24),('spine04',.20),('spine05',.16))): P[b]=[('z',z*pay),('x',x*pay)]
    om=10*isl+6*max(0,zp); P['clavicle.L']=[('z',om)]; P['clavicle.R']=[('z',-om)]
    for q_,sg in(('L',1),('R',-1)):
        w0=1-S(.28,.5,u); A=np.array([2.9,.9-1.5*s_*w0,2.9 if sg>0 else -2.3]); E=np.array([.2,.8,.7 if sg>0 else -.7]); U=np.array([-.2,.4,.8]); y_=.0
        yer=S(.30,.52,u); m=yer; A=A*(1-m)+np.array([1.55,4.55,1.9])*m; E=E*(1-m)+np.array([-.1,-.35,1])*m; U=U*(1-m)+np.array([-.9,.4,.1])*m; y_=.15*m   # eller dizlerde
        m=don_; A=A*(1-m)+np.array([2.0,5.3,.7])*m; E=E*(1-m)+np.array([.1,-1,.3])*m; U=U*(1-m)+np.array([-.2,.2,1])*m; y_=y_*(1-m)+.55*m   # kutuge yapisir
        if q_=='R': m=el_; w=sin((u-4.5)*13); A=A*(1-m)+np.array([3.7+.4*w,-1.0,.1])*m; E=E*(1-m)+np.array([.45*w,1,.15])*m; U=U*(1-m)+np.array([-1,.1,.1])*m; y_=y_*(1-m)+.02*m
        elle(k,P,q_,*A,(1,-.6,-.3),tuple(E),tuple(U),y_)
    P['head']=[('x',yum(u,(0,-10),(.2,-18),(.38,22),(.6,-4),(1.0,0),(1.2,16),(3.4,10),(3.6,-4),(5.6,-4))+10*zp),('y',yum(u,(0,0),(.55,0),(.7,-26),(.98,-26),(1.12,18),(3.4,0),(3.6,-22),(5.6,-26))),('z',7*isl)]
    pu=S(3.85,3.95,u)*(1-S(4.3,4.4,u)); kr_=1. if any(c<u<c+.13 for c in(.75,3.62,4.45,4.9)) else 0; sok=S(.05,.2,u)*(1-S(.8,1.0,u)); kor=S(1.05,1.2,u)*(1-S(3.4,3.5,u))
    return P,dict(acik=1.8*sok+1.6*kor+.3*isl,kkalk=1.7*sok+1.6*kor+.9*isl,ac=1.1*S(0,.15,u)*(1-S(.45,.6,u))+.9*kor+.75*pu,o=.7*sok*S(.45,.6,u)+1.2*pu,gul=-.5*sok-.8*kor-.9*isl*(1-pu),kis=.35*isl*(1-pu),kir=kr_),((0,0) if u<1.05 else (0,-10) if u<3.4 else (-3,0)),0
def sudan(k,i,n):
    "sudan cikar, su puskurtur"
    t=i/12; P=rahat(k); kr=1. if t<.35 or .62<t<.74 or 1.5<t<1.6 else 0; pu=S(.8,.9,t)*(1-S(1.3,1.4,t)); P['head']=[('x',-6*pu),('y',yum(t,(0,0),(1.5,0),(1.7,26),(2.2,26),(2.35,0)))]
    return P,dict(kir=kr,gul=-.8,kkalk=1.0,acik=.5,o=.9*pu,kis=.1),(0,0),0
import karakterler as KR_
e,D,pn=KR_.e,KR_.D,KR_.pn; KR_.K['deneme']=[('Kasıntı Polis',e(yas=.42,kas=.55,kilo=1.,sac='#c05a28',goz='#3f8a5a',sactip='kisa',ten='#f6c2a0',kafa=3.15,yuz=D(uzun=(1.04,1.26,1.04),burun=.12,burunw=.066,gw=.094,gh=.074,gy=.415,cene=.5,kulak=1.3,kas=.028),kiyafet=[('gomlek','#5b8fd6'),('ceket','#4f83cc',D(yaka='dik',kapali=0,dugme='#ffd860')),('kemer','#ffffff',D(toka='#ffd860')),pn('#f0e4c8','#3a2a24')],aksesuar=[('bobi','#3b6ab4')],poz=D(),ifade=D(),don=14))]
KY.C.clear(); KY.C.update(den=('Kasıntı Polis',[],(1100,1060),66,lambda k,i:oyun(k,i,122),122), otur=('Kasıntı Polis',[],(1100,1060),58,lambda k,i:otur(k,i,68),68), sudan=('Kasıntı Polis',[],(860,960),-8,lambda k,i:sudan(k,i,32),32))
if __name__=='__main__': KY.bir(DN_[0],[int(q) for q in DN_[1:]] or None); print('tamam',DN_[0])
