from insan import *
import struct, io
from PIL import Image
out={}
def koy(k,a,t='f4'): a=np.asarray(a,dtype=t);out[k]={'t':t,'s':list(a.shape),'d':base64.b64encode(a.tobytes()).decode()}
def ucgen(Fq): 
    r=[]
    for f in Fq: 
        for i in range(1,len(f)-1): r.append([f[0],f[i],f[i+1]])
    return r
P={'upperarm01.L':[('z',-33),('x',-6)],'upperarm01.R':[('z',30),('x',-22)],'lowerarm01.L':[('x',-16)],'lowerarm01.R':[('x',-62)],'clavicle.L':[('z',-4)],'clavicle.R':[('z',4)],'upperleg01.L':[('z',-3)],'upperleg01.R':[('z',3),('x',-7)],'lowerleg01.R':[('x',9)]}
for s,sg in(('L',1),('R',-1)):
    hj=lambda n:J0[B[n+'.'+s]['head']];tj=lambda n:J0[B[n+'.'+s]['tail']]
    yan=hj('finger5-1')-hj('finger2-1')
    for d in range(1,6):
        f=tj(f'finger{d}-3')-hj(f'finger{d}-1');ax=yan-f*(yan@f)/(f@f)
        ic=np.array([-sg*1.,-.35,0]);
        if np.cross(ax,f)@ic<0: ax=-ax
        for q in(1,2,3):
            ac=({1:58,2:72,3:45} if s=='R' else {1:16,2:22,3:14})[q]
            if d==1: ac*=.45
            P[f'finger{d}-{q}.{s}']=[(ax,ac)]
    if s=='R':
        ft=tj('finger1-3')-hj('finger1-1');fi=tj('finger2-1')-hj('finger2-1')+np.array([.35*-sg,0,0]);P['finger1-1.R'].append((np.cross(ft,fi),42))
X,m=poz(R,P);K,_=poz(R+kp,P);K-=X
hd=kol('head');wh=sum(W[b] for b in hd);wn=sum(W[b] for b in('neck01','neck02','neck03'))
A=np.c_[wh,wn]
Fb=F['body'];F1,(X1,K1,A1)=cc(Fb,[X,K,A])
# ic agiz vs kalsin
ust=[f for f in F1 if X1[f][:,1].mean()>6.0];alt=[f for f in F1 if X1[f][:,1].mean()<=6.15]
Fu,(Xu,Ku,Au),_=sik(ust,[X1,K1,A1]);F2,(X2,K2,A2)=cc(Fu,[Xu,Ku,Au])
Fa,(Xa,),_=sik(alt,[X1])
koy('bas_i',ucgen(F2),'u4');koy('bas_p',X2*.1);koy('bas_k',K2*.1);koy('bas_w',A2)
koy('gov_i',ucgen(Fa),'u4');koy('gov_p',Xa*.1)
# etek (deri tunik)
Fs,(Xs,),_=sik(F['helper-skirt'],[X]);Fs,(Xs,)=cc(Fs,[Xs]);Fs,(Xs,)=cc(Fs,[Xs]);koy('etek_i',ucgen(Fs),'u4');koy('etek_p',Xs*.1);print('etek y',Xs.min(0),Xs.max(0))
# tunik govdesi: tights yardimci
Ft=[f for f in F['helper-tights'] if -1.0<X[f][:,1].mean()<6.6 and abs(X[f][:,0].mean())<2.25];Ft,(Xt,),_=sik(Ft,[X]);Ft,(Xt,)=cc(Ft,[Xt]);Ft,(Xt,)=cc(Ft,[Xt]);koy('tun_i',ucgen(Ft),'u4');koy('tun_p',Xt*.1);print('tunik',len(Xt),Xt.min(0),Xt.max(0))
for e in 'lr':
    q=X[np.unique(np.array(F[f'helper-{e}-eye']))];koy('goz_'+e,np.r_[(q.max(0)+q.min(0))/2,(q.max(0)-q.min(0))/2]*.1)
kk=[]
for e in 'lr':
    ec=X[np.unique(np.array(F[f'helper-{e}-eye']))].mean(0)
    for g_ in ('1','2'):
        for f in F[f'helper-{e}-eyelashes-{g_}']:
            f=sorted(f,key=lambda i:np.linalg.norm(X[i]-ec));a,b_,c_,d_=f
            if np.linalg.norm(X[a]-X[c_])+np.linalg.norm(X[b_]-X[d_])>np.linalg.norm(X[a]-X[d_])+np.linalg.norm(X[b_]-X[c_]): c_,d_=d_,c_
            kk.append(np.r_[X[a],X[b_],X[c_],X[d_],K[a],K[b_]]*.1)
koy('kirpik',np.array(kk))
koy('boyun',J0[B['neck01']['head']]*.1);koy('basj',J0[B['head']['head']]*.1)
koy('elR',X[np.unique(np.concatenate([np.where(W[b]>.3)[0] for b in W if b.startswith('finger') and b[6] in '2345' and b.endswith('.R')]))].mean(0)*.1);print('el',np.round(X[np.unique(np.concatenate([np.where(W[b]>.3)[0] for b in W if b.startswith('finger') and b[6] in '2345' and b.endswith('.R')]))].mean(0),2))
koy('yer',[X[np.unique(np.array(Fb))][:,1].min()*.1])
# ---- tilki
b=open('v/fox.glb','rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);bn=b[28+n:]
C={5126:'f4',5123:'u2',5121:'u1',5125:'u4'};N={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def acc(i):
    a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];o=v.get('byteOffset',0)+a.get('byteOffset',0);c=N[a['type']];d=np.dtype(C[a['componentType']]);st=v.get('byteStride',0)
    if st and st!=c*d.itemsize: return np.array([np.frombuffer(bn,d,c,o+k*st) for k in range(a['count'])])
    return np.frombuffer(bn,d,a['count']*c,o).reshape(-1,c)
pr=j['meshes'][0]['primitives'][0]['attributes'];p=acc(pr['POSITION']).astype(float);uv=acc(pr['TEXCOORD_0']);ji=acc(pr['JOINTS_0']);jw=acc(pr['WEIGHTS_0']);
v=j['bufferViews'][j['images'][0]['bufferView']];im=np.array(Image.open(io.BytesIO(bn[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']])).convert('RGB'))/255.
Image.fromarray((im*255).astype('u1')).save('v/fox.png')
nj=len(j['skins'][0]['joints']);w=np.zeros((len(p),nj));
for a in range(4): np.add.at(w,(np.arange(len(p)),ji[:,a]),jw[:,a])
h,wd=im.shape[:2]
# renk: ucgen icine dogru ornekle (dikis tasmasin)
c=np.zeros((len(p),3));
for t in range(0,len(p),3):
    u0=uv[t:t+3];m0=u0.mean(0)
    for q in range(3): z=u0[q]*.8+m0*.2;c[t+q]=im[min(int(z[1]%1*h),h-1),min(int(z[0]%1*wd),wd-1)]
key={};idx=[];
for x in np.round(p,3): idx.append(key.setdefault(tuple(x),len(key)))
idx=np.array(idx);nn=len(key);cnt=np.bincount(idx);av=lambda a:np.stack([np.bincount(idx,a[:,q])/cnt for q in range(a.shape[1])],1)
Pf,Wf,Cf=av(p),av(w),av(c);Ff=[list(q) for q in idx.reshape(-1,3) if len(set(q))==3]
for lv in range(2):
    Fo,no=Ff,len(Pf);P0=Pf;Ff,(P1,Wf,Cf)=cc(Ff,[Pf,Wf,Cf])
    if lv==0: P1[:no]=.62*P0+.38*P1[:no]
    else: P1[:no]=.35*P0+.65*P1[:no]
    Pf=P1
print('tilki',len(Pf),Pf.min(0),Pf.max(0))
nd=j['nodes'];par={c:i for i,x in enumerate(nd) for c in x.get('children',[])};ib=acc(j['skins'][0]['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1);jt=j['skins'][0]['joints']
def qm(q): x,y,z,w=q;return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def anim(ad,fps=24):
    a=[x for x in j['animations'] if x['name']==ad][0];S=[(acc(s['input'])[:,0],acc(s['output'])) for s in a['samplers']];T=max(s[0][-1] for s in S);nf=max(2,round(T*fps));O=[]
    for f in range(nf):
        t=T*f/nf;L=[{k:np.array(x[k],float) for k in('translation','rotation','scale') if k in x} for x in nd]
        for ch in a['channels']:
            ts,o=S[ch['sampler']];i=int(np.clip(np.searchsorted(ts,t,'right')-1,0,len(ts)-2));u=np.clip((t-ts[i])/(ts[i+1]-ts[i]),0,1);q0,q1=o[i].astype(float),o[i+1].astype(float);pt=ch['target']['path']
            if pt=='rotation' and q0@q1<0:q1=-q1
            q=q0*(1-u)+q1*u
            if pt=='rotation': q/=np.linalg.norm(q)
            L[ch['target']['node']][pt]=q
        G={}
        def gm(i):
            if i in G:return G[i]
            x=L[i];M=np.eye(4);M[:3,:3]=qm(x.get('rotation',[0,0,0,1]))*x.get('scale',np.ones(3));M[:3,3]=x.get('translation',np.zeros(3));G[i]=(gm(par[i])@M) if i in par else M;return G[i]
        Ms=np.array([gm(q)@ib[k] for k,q in enumerate(jt)]);Hh=np.c_[Pf,np.ones(len(Pf))];q=np.einsum('vk,kab,vb->va',Wf,Ms,Hh)[:,:3]/Wf.sum(1)[:,None];O.append(q)
    print(ad,T,nf);return np.array(O)*.0056
koy('tf_i',ucgen(Ff),'u4');koy('tf_w',anim('Walk'));koy('tf_s',anim('Survey'));koy('tf_c',Cf)
for q in('tf_w','tf_s'):
    a=np.frombuffer(base64.b64decode(out[q]['d']),'f4').reshape(out[q]['s']);print(q,a.shape,a.min((0,1)),a.max((0,1)))
    if q=='tf_w':
        fe=np.argsort(a[0][:,1])[:400];v=[]
        for f in range(17):
            d=(a[(f+1)%17]-a[f]);g=a[f][:,1]<.012;v.append(np.median(d[g][:,2])*24)
        print('ayak hizi',np.round(v,2))
json.dump(out,open('veri.json','w'));print(sum(len(x['d']) for x in out.values())/1e6,'MB')
