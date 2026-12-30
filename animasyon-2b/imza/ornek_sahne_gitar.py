from motor import *
KADRO['genc_a']=dict(KADRO['memur'],gozluk=0,ust='onluk',palto=('#34466f','#1f2c4c'),kravat='#c9281e',pant='#3a3a42',sac='kabarik',srenk='#1f1614',isik='#6b5a78')
KADRO['genc_b']=dict(KADRO['genc_a'],sac='kisa',srenk='#7a3f1c',isik='#c98350'); KADRO['genc_c']=dict(KADRO['genc_a'],sac='yatik',srenk='#5a2c18',isik='#b8683a')
KADRO.update({a:dict(KADRO[a],ust='yelek') for a in('genc_a','genc_b','genc_c')})
import sys
T0=float(sys.argv[1]) if len(sys.argv)>1 else 0
def ciz(k,T):
  R(k,0,0,W,1240,'#3a2a48'); k.nokta((0,0,W,1240),26,lambda x,y:max(0,.45*(math.hypot(x-540,y-600)/900)),'#1f1430',.9)
  [k.dol([(540+a*260,-40),(540+a*320,-40),(540+a*200+170,1160),(540+a*200-170,1160)],'#ffe9a0',.16,ham=True) for a in(-1,0,1)]
  for a in(-1,1): X=lambda q:540+a*q; Q=[(X(600),-20),(X(330),-20),(X(360),500),(X(440),900),(X(600),1010)]; k.dol(Q,'#a8283a',ham=True); [k.dol([(X(400+60*i),-20),(X(424+60*i),-20),(X(470+50*i),900)],'#74182a',ham=True) for i in range(3)]; k.cizgi(Q,15,.9,.9,ham=True)
  kutu(k,250,70,830,190,'#fffaf0','#ddd0b4',14); k.yaz('KAFADARLAR',540,132,70,'#c9281e')
  R(k,0,1130,W,1240,'#a86a3e'); k.cizgi([(0,1130),(W,1130)],14,.9,.9,ham=True); [k.cizgi([(q,1134),(q,1240)],8,.9,.9,ham=True) for q in range(60,1080,120)]; R(k,0,1240,W,H,'#241a30')
  for ad,x,s,t in(('genc_b',165,.70,T+.3),('genc_c',932,.70,T+1.1),('genc_a',500,.86,T)): golge(k,x,1150,150); insan(k,ad,x,1150,s,gitar_pozu(t,P=dict(yaw=.15,egim=2+2*math.sin(t*4.5),bas=4*math.sin(t*4.5),I=dict(gul=1,agiz=.7 if ad=='genc_a' else .2,kas=.6,mutlu=ad=='genc_c'))))
  r=np.random.default_rng(5); TN=[('#fbd0ae','#e39c78','#c0705a'),('#f6c39a','#d98d66','#b5654a'),('#ffd9b4','#f0ae84','#c9805c')]
  for sira in range(3):
      for i in range(6-sira%2):
          x=60+i*190+(95 if sira%2 else 0)+r.uniform(-16,16); y=1470+sira*170; c1=['#3a2418','#7a3f1c','#c98a2e','#1f1614','#9a4a22'][int(r.integers(5))]
          kol=(i+sira)%2==0; kol and kalkan_kol(k,x+66,y+70,240,r.uniform(-10,10)+9*math.sin(T*7+i*1.3+sira),TN[int(r.integers(3))],('#34466f','#8f5fb0','#4f9a86')[int(r.integers(3))],('#1f2c4c','#653f80','#2f6c5c')[0],.72)
          B=[(x-100,y+260),(x-96,y+110),(x-40,y+70),(x+40,y+70),(x+96,y+110),(x+100,y+260)]; g=['#34466f','#8f5fb0','#4f9a86','#d9433a'][int(r.integers(4))]; k.dol(B,g); k.cizgi(B,13); K_=[(x-62,y+40),(x-70,y-30),(x-40,y-84),(x,y-98),(x+42,y-84),(x+70,y-28),(x+62,y+40),(x,y+74)]; k.dol(K_,c1); k.kes(K_); k.dol([(x+20,y-110),(x+90,y-110),(x+90,y+90),(x+10,y+90),(x+40,y)],koyu(c1,.65)); [k.cizgi([(x-44+q*22,y-60),(x-50+q*24,y+10)],7,.2,.1,c='#ffffff30' if 0 else koyu(c1,1.5) if 0 else '#d9a06a') for q in range(2)]; k.bit(); k.cizgi(K_,13,kapali=True)


if __name__=='__main__':
    import subprocess
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart','teslim/Kol_Duzeltme.mp4'],stdin=subprocess.PIPE)
    for f in range(96):
        k=Kagit(1); ciz(k,f/24); k.kaydet('/tmp/f.png'); q=cv2.imread('/tmp/f.png'); p.stdin.write(q.tobytes())
        if f in(6,14): cv2.imwrite(f'/tmp/s{f}.png',q)
    p.stdin.close(); p.wait()
