# python3 yeniden_sure.py <konu> '<plan json>'
# plan: {"tempo":[[ham_t_baslangic, tempo],...], "kes":[[kelime_i, kelime_j],...] (k0 indeksleri, j dahil), "bosluk":[[k0_kelime_i, saniye],...] (o kelimeden sonra sessizlik)}
import json, sys, os, subprocess, difflib
k = sys.argv[1]; P = json.loads(sys.argv[2])
k0 = json.load(open(f'{k}/k0.json'))
ham = f'{k}/ses_ham.mp3'
D = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',ham]))
kes = set(i for a,b in P.get('kes',[]) for i in range(a,b+1))
bos = {i:s for i,s in P.get('bosluk',[])}
def orta(i):  # i. kelimeden sonraki boslugun ortasi
    return D if i >= len(k0)-1 else (k0[i][2]+k0[i+1][1])/2
# parcalari kur: kesilen kelimeler atilir, bosluk eklenir
sinir=[0.0]; tip=[]
i=0; parca=[]  # (t0,t1,sonra_bosluk)
t0=0.0
while i < len(k0):
    if i in kes:
        a=i
        while i in kes: i+=1
        t1 = orta(a-1) if a>0 else 0.0
        if t1>t0: parca.append([t0,t1,0])
        t0 = orta(i-1)
        continue
    if i in bos:
        t1=orta(i); parca.append([t0,t1,bos[i]]); t0=t1
    i+=1
if D>t0: parca.append([t0,D,0])
TP=sorted(P['tempo'])
def tempo(t):
    v=TP[0][1]
    for a,b in TP:
        if t>=a: v=b
    return v
# tempo sinirlarinda parcalari bol
P2=[]
for a,b,g in parca:
    kes_=[x for x,_ in TP if a<x<b]
    nok=[a]+kes_+[b]
    for j in range(len(nok)-1): P2.append([nok[j],nok[j+1],g if j==len(nok)-2 else 0])
# ses
os.makedirs(f'{k}/tmp',exist_ok=True); L=[]; ofs=0.0; M=[]
for n,(a,b,g) in enumerate(P2):
    tp=tempo((a+b)/2); f=f'{k}/tmp/p{n}.wav'
    subprocess.run(['ffmpeg','-y','-v','error','-ss',f'{a:.3f}','-to',f'{b:.3f}','-i',ham,'-af',f'atempo={tp}','-ar','44100','-ac','1',f],check=True)
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
    M.append((a,b,tp,ofs)); L.append(f); ofs+=d
    if g>0:
        s=f'{k}/tmp/s{n}.wav'; subprocess.run(['ffmpeg','-y','-v','error','-f','lavfi','-i','anullsrc=r=44100:cl=mono','-t',str(g),s],check=True); L.append(s); ofs+=g
open(f'{k}/tmp/l.txt','w').write(''.join(f"file '{os.path.abspath(x)}'\n" for x in L))
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'{k}/tmp/l.txt',f'{k}/ses.wav'],check=True)
subprocess.run(['ffmpeg','-y','-v','error','-i',f'{k}/ses.wav','-b:a','192k',f'{k}/ses.mp3'],check=True)
def es(t):
    for a,b,tp,o in M:
        if a-1e-6<=t<=b+1e-6: return round(o+(t-a)/tp,3)
    return None
eski=json.load(open(f'{k}/kelime.json'))
yeni=[]; yer={}
for i,(w,a,b) in enumerate(k0):
    if i in kes: continue
    yer[i]=len(yeni); yeni.append([w,es(a),es(min(b,orta(i)))])
json.dump(yeni,open(f'{k}/kelime.json','w'),ensure_ascii=False)
# eski kelime -> k0 eslestir, h.json olaylarini tasi
sm=difflib.SequenceMatcher(None,[x[0] for x in eski],[x[0] for x in k0],autojunk=False)
e2k={}
for bl in sm.get_matching_blocks():
    for q in range(bl.size): e2k[bl.a+q]=bl.b+q
def tasi(t):
    j=min(range(len(eski)),key=lambda q:abs(eski[q][1]-t))
    i=e2k.get(j)
    while i is not None and i in kes: i+=1
    if i is None or i not in yer: return None
    return yeni[yer[i]][1]
H=json.load(open(f'{k}/h.json')); c=H['cekim'][0]
c['kelimeler']=yeni; sure=round(ofs,3); c['sure']=sure
for a in ('ifade','jest'):
    z=[]
    for e in c[a]:
        t=0 if e[0]==0 else tasi(e[0])
        if t is not None and (not z or t>z[-1][0]): z.append([t]+e[1:])
    c[a]=z
json.dump(H,open(f'{k}/h.json','w'),ensure_ascii=False)
print(k,'sure',sure)
print(' '.join(w+('|%.1f'%b if w[-1] in '.?!' else '') for w,a,b in yeni))
