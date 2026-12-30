import json,subprocess,glob,numpy as np
SR=48000
def oku(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
tr=json.load(open(glob.glob('/tmp/claude-tool-results/*/toolu_0132*')[0]))['transcripts'][0]['words']; en=json.load(open('en_w.json'))['words']
def yap(ad,W,kes,ek,hiz):
    x=oku(ad+'.mp3'); W=[[w['text'],w['start'],w['end']] for w in W if w['type']=='word']; T=[w[0] for w in W]
    op=[]; SIL=set()
    for k0,k1 in kes:
        i=(len(T)-1-T[::-1].index(k0)); i-=(k0=='walls'); j=next(q for q in range(i,len(T)) if T[q]==k1); a=(W[i-1][2]+W[i][1])/2; b=(W[j][2]+W[j+1][1])/2; op.append((a,-(b-a))); SIL|=set(range(i,j+1))
    for k,d in ek: q=next(z for z in range(1,len(T)) if ' '.join(T[z:z+len(k.split())])==k); op.append(((W[q-1][2]+W[q][1])/2,d))
    op.sort(); out=[]; son=0
    fd=lambda s:(lambda s:(s.__setitem__(slice(0,200),s[:200]*np.linspace(0,1,200)),s.__setitem__(slice(-200,None),s[-200:]*np.linspace(1,0,200)),s)[2])(s.copy())
    for t,d in op:
        k=max(son,int(t*SR)); (out.append(fd(x[son:k])) if k-son>500 else None); son=k
        if d>0: out.append(np.zeros(int(d*SR),np.float32))
        else: son=k+int(-d*SR)
    out.append(fd(x[son:])); y=np.concatenate(out); f=lambda t:t+sum(d for q,d in op if q<=t+.001)
    W=[w for z,w in enumerate(W) if z not in SIL]; W=[[w,round(f(s)/hiz,3),round(f(e)/hiz,3)] for w,s,e in W]
    y.tofile('_.raw'); subprocess.run(f'ffmpeg -y -v error -f f32le -ar 48000 -ac 1 -i _.raw -af atempo={hiz},highpass=f=70 -ar 48000 {ad}.wav',shell=True); json.dump(W,open(ad+'.json','w'),ensure_ascii=False)
    print(ad,round(len(y)/SR/hiz,2)); s=[]
    for w,a_,b_ in W:
        s.append(w)
        if len(s)==1: bas=a_
        if w[-1] in '.?': print(bas,b_,' '.join(s)); s=[]
yap('tr',tr,[('Duvarının','çukur.'),('etraf','kum.')],[('Peki bu',.25),('Ben olsam',.3)],1.07); yap('en',en,[('walls','underneath.'),('sand','everywhere.')],[('So where',.2),('I would',.25)],1.08)
