"""Ses sonucundan ses.wav + kelime.json + h.json. kes>0: uzun duraklari toplam kes saniye kisaltir (kelimeye dokunmaz)."""
import json,glob,subprocess,sys
import numpy as np
def hazir(ad,dosya,tisort,I,J,Z=1.06,kes=0):
    d=json.load(open(glob.glob(f'/tmp/claude-tool-results/*/{dosya}*')[0])); m=d['media'][0]
    subprocess.run(['curl','-s','-o',f'{ad}/ses.mp3',m['url']]); x=np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',f'{ad}/ses.mp3','-af',f'atempo={Z}','-ar','48000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
    K=[[w['text'],w['start']/Z,w['end']/Z] for w in m['words'] if w.get('type','word')=='word' and w['text'].strip()]
    if kes:
        g=[(i,K[i+1][1]-K[i][2]) for i in range(len(K)-1)]; u=[(i,a-.16) for i,a in g if a>.30]; top=sum(a for _,a in u); o=min(1,kes/top); print('duraklar',round(top,2),'oran',round(o,2)); P=[]; son=0; kay=0; Y=[list(q) for q in K]; c={i:a*o for i,a in u}
        for i in range(len(K)):
            Y[i][1]-=kay; Y[i][2]-=kay
            if i in c: orta=(K[i][2]+K[i+1][1])/2; a=int((orta-c[i]/2)*48000); b=int((orta+c[i]/2)*48000); s=x[son:a].copy(); n=240; s[-n:]*=np.linspace(1,0,n); son and s.__setitem__(slice(0,n),s[:n]*np.linspace(0,1,n)); P.append(s); son=b; kay+=(b-a)/48000
        s=x[son:].copy(); s[:240]*=np.linspace(0,1,240); P.append(s); x=np.concatenate(P); K=Y
    K=[[w,round(a,3),round(b,3)] for w,a,b in K]; subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-',f'{ad}/ses.wav'],input=x.astype('<f4').tobytes())
    json.dump(K,open(f'{ad}/kelime.json','w')); print(ad,K[-1],len(x)/48000); print(' '.join(f"{w}@{a:.1f}" for w,a,b in K))
    b=lambda s,n=0:[K[i][1] for i in range(len(K)) if ' '.join(q[0] for q in K[i:i+len(s.split())])==s][n]
    json.dump(dict(fps=12,cekim=[dict(id='h',sure=round(K[-1][2]+.35,3),kelimeler=K,tisort=tisort,ifade=[[0 if i==0 else b(a),e] for i,(a,e) in enumerate(I)],jest=[[max(0,round(b(a)-.15,2)),x_,y] for a,x_,y in J])]),open(f'{ad}/h.json','w'))
if __name__=='__main__':
    hazir('egik','toolu_01JPfXCQwxhLoagyoA2768ja','#3f8f5a',
     [('You','duz'),('Bad','gulen'),('The stairs','duz'),('And outside,','saskin'),('So who','merakli'),('Look','duz'),('Merchants','duz'),('Everything','saskin'),('But a','merakli'),('So builders','duz'),('In','saskin'),('So nobody','gulen'),('But the','merakli'),("That's",'duz'),('giving','gulen')],
     [('You','anlat','bel'),('Bad','dur','sarkik'),('The stairs','isaret','bel'),('And outside,','sarkik','bel'),('So who','omuzsilk','omuzsilk'),('Look','isaret','bel'),('Merchants','anlat','bel'),('Cheese,','say','bel'),('Everything','isaret','sarkik'),('But a','dur','sarkik'),('So builders','anlat','bel'),('In','say','bel'),('So nobody','omuzsilk','omuzsilk'),('Your piano','anlat','bel'),('But the','isaret','sarkik'),('Nobody planned','dur','sarkik'),("That's",'sarkik','bel')],Z=.985)
    hazir('percin','toolu_01Tjds2RyfmJczw2V5kHLyPx','#c9462c',
     [('Look','duz'),('Those','saskin'),('Reno,','duz'),('so his','merakli'),('Make','duz'),('But how','merakli'),('Jacob sews','duz'),('Then','saskin'),('So he','duz'),('It works.','gulen'),('Jacob needs','duz'),('His','saskin'),('They get','duz'),('The back','merakli'),('They were','saskin'),('That poor','gulen')],
     [('Look','isaret','bel'),('Those','dur','sarkik'),('Reno,','anlat','bel'),('so his','sarkik','bel'),('Make','say','bel'),('But how','omuzsilk','omuzsilk'),('Jacob sews','sarkik','bel'),('Then','isaret','bel'),('So he','anlat','sarkik'),('It works.','sarkik','bel'),('Soon','anlat','bel'),('Jacob needs','say','bel'),('His','isaret','bel'),('They get','anlat','sarkik'),('The back','dur','sarkik'),('They were','isaret','bel'),('That poor','omuzsilk','omuzsilk')],Z=1.08,kes=2.35)
