"""Gun 13 kapaklari (4 kapisma videosu). python3 kapak_g13.py -> <konu>/kapak.png ve /tmp/kutu_<konu>.json"""
import sys,json,os
os.environ.setdefault('DIL','tr')
from kapis_en import *
from kalem import Kagit
import skia
def _k(n,b,**a): I.KADRO[n]=dict(I.KADRO[b],**a)
_k('ciftci','kazici',sac='kasket',srenk='#5a3218',isik='#b87a45',biyik=1,kravat='#3a3a44',pant='#4a4a3c')
_k('musteri','kadin',sac='dalga',srenk='#2a1a14',isik='#7a5a45',kazakr=('#7a3a8a','#4f2260'),pant='#2a2a3a')
_k('kahve1','genc27',sac='kabarik',srenk='#2a1c18',isik='#7a5a45',kazakr=('#4f8f5a','#2f6040'))
_k('kahve2','kazici',sac='kasket',srenk='#8f8f96',isik='#d8d8de',biyik=1,kravat='#2b5fa8')
FONT={'anton':'/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf','archivo':'/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'}
def yazi(k,satirlar,y,font):
    if not hasattr(Kagit,'_kalin'): Kagit(1).yaz('A',0,0,10)
    eski=Kagit._kalin; Kagit._kalin=skia.Typeface.MakeFromFile(FONT[font])
    try: return baslik(k,satirlar,y)
    finally: Kagit._kalin=eski
def kaydet(k,ad,kutu_):
    q=k.y.makeImageSnapshot(); q.save(f'{ad}/kapak.png'); json.dump(kutu_,open(f'/tmp/kutu_{ad}.json','w'))
def rozet(k,s,c,yy=1500): etiket(k,540,yy,s,None,70,1,-2,c)
def mandalina():
    k=Kagit(2); R(k,0,0,W/2,H,'#5f9a48'); R(k,W/2,0,W,H,'#f4ead8'); k.nokta((0,0,W/2,H),22,lambda x,y:.25,'#3f7a30',.8); k.nokta((W/2,0,W,H),22,lambda x,y:.15,'#d9c8a8',.6)
    k.cizgi([(W/2,0),(W/2,H)],14,.9,.9)
    insan(k,'ciftci',290,1420,.62,dict(yaw=.4,I=dict(gul=.8),sag=(200,-100),sol=(-130,200)),on=elde(el_mand))
    insan(k,'musteri',800,1420,.62,dict(yon=-1,yaw=-.4,I=dict(sok=1,agiz=.9),sag=(200,-100),sol=(-130,200)),on=elde(el_mand))
    fiyat(k,300,700,'10 ₺',b=120,ac=-5); fiyat(k,790,700,'50 ₺',b=120,ac=5)
    kb=yazi(k,[('DALINDA 10','#ffffff'),('MARKETTE 50','#ffde3a')],400,'anton'); rozet(k,'40 ₺ NEREDE?','#ff8f1f'); kaydet(k,'mandalina',kb)
def asgari():
    k=Kagit(2); isin(k,W/2,900,'#6b2a1a','#8a3a22',26,'#e08a5a',1000)
    insan(k,'kahve1',300,1430,.62,dict(yaw=.5,I=dict(kizgin=.9,agiz=.7),sag=(280,-120),sol=(-130,200)))
    insan(k,'kahve2',790,1430,.62,dict(yon=-1,yaw=-.5,I=dict(kizgin=.9,agiz=.7),sag=(280,-120),sol=(-130,200)))
    etiket(k,300,1050,'TÜİK',None,74,1,-6,'#bfe3f2'); etiket(k,790,1050,'ENAG',None,74,1,6,'#ffd0e0')
    kb=yazi(k,[('36.521 LİRA','#ffde3a'),('YETİYOR MU?','#ffffff')],330,'archivo'); rozet(k,'ASGARİ ÜCRET 2027','#ffffff'); kaydet(k,'asgari',kb)
def redblue():
    k=Kagit(2); R(k,0,0,W/2,H,'#2f5fb8'); R(k,W/2,0,W,H,'#c9281e'); k.nokta((0,0,W/2,H),22,lambda x,y:.25,'#1f4590',.8); k.nokta((W/2,0,W,H),22,lambda x,y:.25,'#8a1a14',.8)
    k.cizgi([(W/2,0),(W/2,H)],14,.9,.9)
    insan(k,'mavi',290,1430,.62,dict(yaw=.5,I=dict(kizgin=.7,agiz=.6),sag=(280,-140),sol=(-130,200)))
    insan(k,'kirmizi',800,1430,.62,dict(yon=-1,yaw=-.5,I=dict(kizgin=.7,agiz=.6),sag=(280,-140),sol=(-130,200)))
    dolar(k,545,1060,1.1,ac=-8)
    kb=yazi(k,[('WHICH STATES','#ffffff'),('PAY THE BILL?','#ffde3a')],400,'anton'); rozet(k,'RED vs BLUE','#ffffff'); kaydet(k,'redblue',kb)
def taxrich():
    k=Kagit(2); isin(k,W/2,900,'#5a2a7a','#7a3a9a',26,'#ffde3a',1000)
    insan(k,'protestocu',300,1430,.6,dict(yaw=.5,I=dict(kizgin=.8,agiz=.6),sag=(170,-160),sol=(-130,200)),on=elde(el_tabela('TAX THE RICH')))
    insan(k,'takimli',800,1430,.6,dict(yon=-1,yaw=-.5,I=dict(kizgin=.6,agiz=.4),sag=(220,-120),sol=(-130,200)),on=elde(el_form_a))
    kb=yazi(k,[('TAX THE RICH:','#ffde3a'),('FAIR SHARE?','#ffffff')],360,'archivo'); rozet(k,'BOTH NUMBERS ARE REAL','#ffde3a'); kaydet(k,'taxrich',kb)
for f in sys.argv[1:] or ['mandalina','asgari','redblue','taxrich']: globals()[f]()
