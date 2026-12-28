#!/usr/bin/env python3
"""Seslendirmede cumle aralarini elle ayarlar (sakin anlatim, 29 Ara 2026).
python3 durak.py giris.wav cikis.wav plan.json
plan.json: {"durak":[[onceki_kelime_bitis, sonraki_kelime_baslangic, degisim_sn], ...], "kelimeler":[["Bilinen",0.0,0.48],...]}
degisim: + uzatir (espriden/surprizden once 0.4-0.6), - kisaltir (baglanan cumleler -0.1/-0.2). kelimeler verilirse
yeni zamanlar cikis.wav yanina .json olarak yazilir: agiz, altyazi ve jest BU zamanlarla kurulur."""
import sys,json,wave,subprocess,numpy as np
g,c_,p_=sys.argv[1:4]; subprocess.run(['ffmpeg','-y','-loglevel','error','-i',g,'-ac','1','-ar','48000','-c:a','pcm_s16le','/tmp/_d.wav'],check=True); P=json.load(open(p_)); sr=48000; h=240
w=wave.open('/tmp/_d.wav'); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float); r=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); o=[]; son=0; kay=[]
def yumusat(a,bas,bit):
    a=a.copy(); n=min(240,len(a))
    if bas: a[:n]*=np.linspace(0,1,n)
    if bit: a[-n:]*=np.linspace(1,0,n)
    return a
for a,b,d in P['durak']:
    i,j=max(0,int(a*sr/h)-12),min(len(r),int(b*sr/h)+10); s=np.convolve(r[i:j],np.ones(8)/8,'same'); k=(i+int(s[4:-4].argmin())+4)*h
    if d>0: o+=[yumusat(x[son:k],son>0,1),np.zeros(int(d*sr))]; son=k
    else: q=int(-d*sr/2); o+=[yumusat(x[son:k-q],son>0,1)]; son=k+q
    kay.append((k/sr,d))
o.append(yumusat(x[son:],1,0)); y=np.concatenate(o); v=wave.open(c_,'w'); v.setparams((1,2,sr,0,'NONE','')); v.writeframes(y.clip(-32767,32767).astype(np.int16).tobytes()); v.close()
if P.get('kelimeler'):
    f=lambda t:round(t+sum(d for k,d in kay if k<=t+.02),3); json.dump([[q,f(s),f(max(s,e-.02))] for q,s,e in P['kelimeler']],open(c_.rsplit('.',1)[0]+'.json','w'),ensure_ascii=False)
print('sure',round(len(y)/sr,2))
