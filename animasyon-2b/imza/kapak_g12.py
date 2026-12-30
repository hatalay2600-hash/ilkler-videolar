import sys,os; os.environ['DIL']='tr'
import film_hannibal as Hn; from film_hannibal import *; import cv2
import film_dikis as Dk
def yaz_(k,ad): cv2.imwrite(ad,cv2.cvtColor(k.y.makeImageSnapshot().resize(W,H,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)).toarray(colorType=skia.kRGBA_8888_ColorType),cv2.COLOR_RGBA2BGR))
def han(dil):
    k=Kagit(2); f_alpler(k)
    if dil=='tr': k.dol([(0,0),(W,0),(W,H),(0,H)],'#1c2a55',.45)
    else:
        k.dol([(0,0),(W,0),(W,H),(0,H)],'#120d36',.62); k.c.drawCircle(860,330,95,k.boya('#fff3c4',1))
        for q in range(70): k.c.drawCircle((q*151)%W,(q*263)%1500+200,5+q%3*2,k.boya('#ffffff',.85))
        
    yo=1 if dil=='tr' else -1; x=380 if dil=='tr' else 700
    golge(k,x,1450,320); fil(k,x,1450,1.0,.2,yo)
    a,b=(('FİLLERLE','ALPLERİ AŞTI'),('ELEPHANTS','OVER THE ALPS'))[dil=='en']
    k.yaz(a,540,360 if dil=='tr' else 560,150,'#ffffff',38,ac=-3); k.yaz(b,540,520 if dil=='tr' else 720,112 if dil=='tr' else 104,'#ffe03a' if dil=='tr' else '#7fe3ff',32,ac=-3); etiket(k,540,1590,'MÖ 218' if dil=='tr' else '218 BC',None,80,1,-2,'#e0503a' if dil=='tr' else '#7a5cff'); yaz_(k,f'hannibal{"_en" if dil=="en" else ""}/kapak.png')
def dik(dil):
    k=Kagit(2)
    if dil=='tr':
        isin(k,W/2,900,'#b3201a','#d8432e',28,'#ffcf6a',1000)
        for j,x in enumerate((210,870)): k.c.save(); k.c.translate(x,1330); k.c.rotate(-28+56*j); Dk.makine(k,0,0,.7,0,'thimo'); k.c.restore(); Dk.parca(k,x,1060,.5+j*.3,14,1.6)
        golge(k,540,1520,260); insan(k,'terzi2',540,1520,.62,dict(yaw=.2,I=dict(kizgin=1,kas=1,agiz=.7),sag=(220,-200),sol=(-160,240),dirsek=(1,1)),on={1:Dk.cekic})
        k.yaz('80 MAKİNE',540,360,140,'#ffffff',38,ac=-3); k.yaz('PARAMPARÇA',540,520,120,'#ffe03a',34,ac=-3); etiket(k,540,1600,'PARİS · 1831',None,74,1,2,'#1f2d5a')
    else:
        isin(k,W/2,900,'#127a6a','#1f9a84',26,'#d9ffe9',1000)
        golge(k,300,1520,200); insan(k,'howe',300,1520,.55,dict(yaw=.5,I=dict(kizgin=.8,kas=.9,agiz=.4),sag=(280,40),sol=(260,90),dirsek=(1,1),elt=('yumruk','yumruk')))
        golge(k,790,1520,200); insan(k,'singer',790,1520,.55,dict(yaw=-.5,yon=-1,I=dict(kizgin=.8,kas=.9,agiz=.4),sag=(280,40),sol=(260,90),dirsek=(1,1),elt=('yumruk','yumruk')))
        golge(k,545,1300,150); Dk.makine(k,545,1250,.5,0,'singer')
        k.yaz('THE STOLEN',540,360,140,'#ffe03a',38,ac=3); k.yaz('STITCH',540,530,170,'#ffffff',40,ac=3); etiket(k,540,1620,'BOSTON · 1846',None,72,1,2,'#c9281e')
    yaz_(k,f'dikis{"_en" if dil=="en" else ""}/kapak.png')
for d in('tr','en'): han(d); dik(d)
cv2.imwrite('/tmp/b.jpg',np.hstack([cv2.resize(cv2.imread(q),(400,711)) for q in('hannibal/kapak.png','hannibal_en/kapak.png','dikis/kapak.png','dikis_en/kapak.png')]))
