import json,re
T=["Parayı atıyorsun, su akıyor.","Bu otomat iki bin yıllık!","İskenderiyeli Heron kitabında çizmiş, yeri de tapınağın girişi.","Beş drahmiyi delikten bırakıyorsun.","Para içerideki kolun ucuna düşüyor, kol eğiliyor, kapak açılıyor.","Kutsal su avucunda!","Para kayıp düşünce kapak kapanıyor, su kesiliyor.","Fiş yok, pil yok!","Yani kimse parasından fazlasını alamıyor.","Bugünkü otomat bazen paranı yutuyor, bu onu bile düşünmüş gibi.","Senin paranı en son hangi otomat yuttu?"]
Z=".08 .32,.4 1.12,1.2 1.28,1.36 2.08,2.12 2.16,2.24 2.64,2.72 2.88,2.96 3.12,3.16 3.6,3.96 4.64,4.68 4.88,4.96 5.36,5.44 6.08,6.16 6.32,6.4 6.48,6.56 6.88,6.96 7.7,7.84 7.96,8 8.48,8.56 8.88,8.96 9.7,9.88 10,10.08 10.56,10.64 10.88,10.96 11.2,11.24 11.84,11.96 12.08,12.16 12.8,12.88 13.04,13.12 13.76,14 14.32,14.4 14.56,14.64 15.2,15.52 15.68,15.76 16,16.08 16.4,16.48 16.8,16.84 17.44,17.52 17.6,17.68 18.24,18.8 18.96,19 19.44,19.48 19.6,19.68 20,20.24 20.56,20.68 20.88,20.96 21.44,21.52 22,22.12 22.64,23.2 23.6,23.68 24,24.08 24.4,24.48 24.8,24.853 25.44,25.52 25.6,25.68 25.84,25.893 26,26.08 26.48,26.56 26.88,27.408 27.52,27.6 27.92,28 28.08,28.16 28.32,28.4 28.64,28.72 29.04,29.12 29.6"
Z=[tuple(map(float,x.split())) for x in Z.split(',')]
# sessizlik kısaltma: (bas,son) çıkar
KES=[(3.72,3.92),(20.02,20.17),(26.92,27.2)]
def yeni(t): return t-sum(min(max(t-a,0),b-a) for a,b in KES)
i=0;K=[];H=[]
for s,c in enumerate(T):
    for w in c.split(): a,b=Z[i];K.append({'w':w,'s':round(yeni(a),3),'satir':s});H.append([w,round(yeni(a),3),round(yeni(b),3)]);i+=1
assert i==len(Z),(i,len(Z))
open('video/src/kelimeler.ts','w').write("export type Kelime = {w: string; s: number; satir: number};\nexport const KELIMELER: Kelime[] = "+json.dumps(K,ensure_ascii=False)+";\nexport const KIM: string[] = "+json.dumps(['A']*len(T))+";\nexport const HKEL: [string, number, number][] = "+json.dumps(H,ensure_ascii=False)+";\n")
sure=round(yeni(29.649),2);z=open('video/src/zaman.ts').read();open('video/src/zaman.ts','w').write(re.sub(r'SURE_SN = [\d.]+',f'SURE_SN = {sure}',z));json.dump(K,open('mix/k.json','w'),ensure_ascii=False)
import subprocess
p=[0]+[x for k in KES for x in k]+[29.649];seg=[(p[j],p[j+1]) for j in range(0,len(p),2)]
fl=';'.join(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.008,afade=t=out:st={b-a-.008}:d=0.008[s{j}]" for j,(a,b) in enumerate(seg))+';'+''.join(f'[s{j}]' for j in range(len(seg)))+f'concat=n={len(seg)}:v=0:a=1[o]'
subprocess.run(['ffmpeg','-v','error','-y','-i','ses/ham.mp3','-filter_complex',fl,'-map','[o]','-ar','48000','-ac','1','ses/ses.wav'],check=True);print(sure)
