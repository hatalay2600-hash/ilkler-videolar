import numpy as np, json, base64, sys
D='/home/claude/makehumancommunity/makehuman/makehuman/data/'
V=[];VT=[];F={};g=None
for l in open(D+'3dobjs/base.obj'):
    t=l.split()
    if not t: continue
    if t[0]=='v': V.append([float(x) for x in t[1:4]])
    elif t[0]=='g': g=t[1]
    elif t[0]=='f': F.setdefault(g,[]).append([int(x.split('/')[0])-1 for x in t[1:]])
V=np.array(V)
def tg(p):
    d=np.zeros_like(V)
    for l in open(D+'targets/'+p+'.target'):
        t=l.split()
        if len(t)==4 and t[0][0]!='#': d[int(t[0])]=[float(x) for x in t[1:]]
    return d
R=V.copy(); M='macrodetails/'
for p,w in [(M+'caucasian-male-old',.55),(M+'caucasian-male-young',.45),(M+'universal-male-old-averagemuscle-averageweight',.35),(M+'universal-male-young-maxmuscle-averageweight',.35),(M+'universal-male-young-averagemuscle-averageweight',.30),
 ('nose/nose-hump-incr',.45),('nose/nose-width2-incr',.25),('nose/nose-scale-vert-incr',.25),('head/head-rectangular',.35),('head/head-age-incr',.6),('eyebrows/eyebrows-trans-down',.35),('cheek/l-cheek-bones-incr',.4),('cheek/r-cheek-bones-incr',.4),
 ('expression/units/caucasian/eyebrows-left-down',.25),('expression/units/caucasian/eyebrows-right-down',.25),('expression/units/caucasian/eye-left-opened-up',.45),('expression/units/caucasian/eye-right-opened-up',.45),('expression/units/caucasian/eye-left-slit',.04),('expression/units/caucasian/eye-right-slit',.04)]:
    try: R+=w*tg(p)
    except FileNotFoundError: print('yok',p)
kp=tg('expression/units/caucasian/eye-left-closure')+tg('expression/units/caucasian/eye-right-closure')
sk=json.load(open(D+'rigs/default.mhskel'));wt=json.load(open(D+'rigs/default_weights.mhw'))['weights'];B=sk['bones'];J=sk['joints']
W={b:np.zeros(len(V)) for b in B}
for b,l in wt.items():
    for i,w in l: W[b][i]=w
J0={k:R[v].mean(0) for k,v in J.items()}
def rot(ax,a):
    if not isinstance(ax,str):
        k=np.array(ax)/np.linalg.norm(ax);t=np.radians(a);Kx=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]);return np.eye(3)+np.sin(t)*Kx+(1-np.cos(t))*Kx@Kx
    a=np.radians(a);c,s=np.cos(a),np.sin(a);return {'x':np.array([[1,0,0],[0,c,-s],[0,s,c]]),'y':np.array([[c,0,s],[0,1,0],[-s,0,c]]),'z':np.array([[c,-s,0],[s,c,0],[0,0,1]])}[ax]
def poz(X,P):
    mats={}
    def m(b):
        if b in mats: return mats[b]
        par=B[b]['parent'];A=m(par) if par else np.eye(4)
        L=np.eye(4)
        if b in P:
            r=np.eye(3)
            for ax,a in P[b]: r=rot(ax,a)@r
            h=J0[B[b]['head']];L[:3,:3]=r;L[:3,3]=h-r@h
        mats[b]=A@L;return mats[b]
    H=np.c_[X,np.ones(len(X))];o=np.zeros_like(X);s=np.zeros(len(X))
    for b in B:
        w=W[b]
        if w.any(): o+=w[:,None]*(H@m(b).T)[:,:3];s+=w
    z=s<1e-4;o[~z]/=s[~z,None];o[z]=X[z];return o,m
def cc(F,X): # Catmull-Clark
    n=X[0].shape[0];ed={};ef=[];
    fp=len(F);E=[]
    for fi,f in enumerate(F):
        for k in range(len(f)):
            e=tuple(sorted((f[k],f[(k+1)%len(f)])))
            if e not in ed: ed[e]=len(E);E.append(e);ef.append([])
            ef[ed[e]].append(fi)
    out=[]
    E_=np.array(E)
    val=np.bincount(E_.ravel(),minlength=n);bnd=np.array([len(x)<2 for x in ef]);bv=np.zeros(n,bool);bv[E_[bnd].ravel()]=True
    for x in X:
        fc=np.array([x[f].mean(0) for f in F]);em=x[E_].mean(1);ep=np.array([em[i] if len(q)<2 else (x[E_[i]].sum(0)+fc[q].sum(0))/4 for i,q in enumerate(ef)])
        Fa=np.zeros_like(x);nf=np.zeros(n)
        for fi,f in enumerate(F): Fa[f]+=fc[fi];nf[f]+=1
        Ea=np.zeros_like(x);np.add.at(Ea,E_[:,0],em);np.add.at(Ea,E_[:,1],em)
        vv=np.maximum(val,1)[:,None];q=Fa/np.maximum(nf,1)[:,None];r=Ea/vv;v=(q+2*r+(vv-3)*x)/vv
        bm=np.zeros_like(x);be=E_[bnd]
        if len(be): np.add.at(bm,be[:,0],em[bnd]);np.add.at(bm,be[:,1],em[bnd]);v[bv]=.5*x[bv]+.25*bm[bv]
        v[val==0]=x[val==0]
        out.append(np.vstack([v,fc,ep]))
    NF=[]
    for fi,f in enumerate(F):
        for k in range(len(f)):
            a=f[k];b=f[(k+1)%len(f)];z=f[k-1];NF.append([a,n+fp+ed[tuple(sorted((a,b)))],n+fi,n+fp+ed[tuple(sorted((z,a)))]])
    return NF,out
def sik(F,X):
    u=np.unique(np.array(F));m=-np.ones(X[0].shape[0],int);m[u]=np.arange(len(u));return [[m[i] for i in f] for f in F],[x[u] for x in X],u
def kol(b):
    s=set()
    def t(x):
        s.add(x)
        for c in B:
            if B[c]['parent']==x: t(c)
    t(b);return s
if __name__=='__main__':
    P={'upperarm01.L':[('z',-32)],'upperarm01.R':[('z',32)],'lowerarm01.L':[('x',-14)],'lowerarm01.R':[('x',-14)],'clavicle.L':[('z',-4)],'clavicle.R':[('z',4)]}
    X,m=poz(R,P);K,_=poz(R+kp,P);K-=X
    hd=kol('head');wh=sum(W[b] for b in hd);wn=sum(W[b] for b in('neck01','neck02','neck03'))
    print('boy',X[np.unique(np.array(F['body']))][:,1].min(),X[np.unique(np.array(F['body']))][:,1].max())
    print('bas eklemi',J0[B['head']['head']],'boyun',J0[B['neck01']['head']])
    for e in('l','r'):
        q=X[np.unique(np.array(F[f'helper-{e}-eye']))];print('goz',e,(q.max(0)+q.min(0))/2,(q.max(0)-q.min(0))/2)
    b=X[np.unique(np.array(F['body']))];pr=b[(abs(b[:,0])<.02)&(b[:,1]>5.4)&(b[:,2]>.3)];pr=pr[np.argsort(-pr[:,1])]
    print('profil',[(round(y,2),round(z,2)) for _,y,z in pr])
