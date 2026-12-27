from an_dene import *
for ad,don,h,f in(('usta',16,'selam',18),('kiz',-14,'gul',4)):
    sil(); k=Anime(**KIS[ad]); sahne_hazir(); zc=(k.C0[1]+.42*k.HH-k.yer)*.1; kam((0,-3.0,zc-.05),(0,0,zc-.13),118); g=HZ[h][0]; q=g(k,f); 
    if ad=='kiz': q=dict(P=rahat(k),yuz=dict(gul=1.,ac=.30,kkalk=.45),bak=(-3,1))
    else: q['P']=rahat(k); q['yuz'].update(gul=.9,ac=.0,kir=0,kkalk=.2); q['bak']=(3,0)
    k.koy(don=don,**q); cv2.imwrite(f'/tmp/y_{ad}.png',kare(k,q['yuz'],q['bak'],900,1100))
b=cv2.imread('an_carsi.png').astype(np.float32)/255; W,H=1500,1200; b=cv2.resize(b[230:1094],(1500,1200),interpolation=cv2.INTER_CUBIC); b=cv2.GaussianBlur(b,(0,0),5)
for ad,x in(('usta',-70),('kiz',650)):
    im=cv2.imread(f'/tmp/y_{ad}.png',-1).astype(np.float32)/255; h0=min(1100,H-100); A=im[:h0,:,3:]; x0=max(0,x); x1=min(W,x+900); s=slice(x0,x1); t=slice(x0-x,x1-x); b[100:100+h0,s]=b[100:100+h0,s]*(1-A[:,t])+im[:h0,t,:3]*A[:,t]
cv2.imwrite('/home/claude/Anime Karakterler.jpg',(b.clip(0,1)*255).astype(np.uint8),[1,93])
