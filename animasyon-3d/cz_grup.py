import cv2,numpy as np
b=cv2.imread('cz_carsi.png')[...,:3].astype(np.float32)/255; W,H=1920,1440
b=cv2.resize(b[790:1600],(W,H),interpolation=cv2.INTER_CUBIC)
for a,x in(('usta',400),('cirak',960),('bilge',1530)):
    im=cv2.imread(f'ck_{a}.png',-1).astype(np.float32)/255; al=im[...,3]; alt=np.nonzero(al.max(1)>.5)[0][-1]; Y=1370
    G=np.float32([[1,-.6,0],[0,.13,0]]); G[0,2]=x-(450-.6*alt); G[1,2]=Y-18-alt*.13; g=cv2.warpAffine(al,G,(W,H)); b*=1-g[...,None]*np.float32([.28,.45,.40])
    A=np.float32([[1,0,x-450],[0,1,Y-alt]]); m=cv2.warpAffine(al,A,(W,H))[...,None]; c=cv2.warpAffine(im[...,:3]*im[...,3:],A,(W,H)); b=b*(1-m)+c
cv2.imwrite('/home/claude/Cizgi Film Uc Kisi.jpg',(b.clip(0,1)*255).astype(np.uint8),[1,93])
