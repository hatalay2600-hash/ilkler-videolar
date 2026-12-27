from dene import *; from hareket import *; import cizgi,time,os,cv2
NO={'ten':1,'helper':2,'kirpik':3,'gozl':4,'gozr':4,'kas':5,'burun':5,'sac':6,'kapak':6,'perc':6,'sakal':7,'gomlek':8,'tunik':9,'etek':9,'serit':10,'kusak':11,'pant':12,'bot':13}
def hazir(k):
    cizgi.goz_isik(k); cizgi.no(NO)
    for o in bpy.data.objects:
        if o.name.startswith('kor'): o.hide_render=True
        if o.name.startswith('burun'): o.hide_render=False
def cz(y,w,h): cizgi.ham('/tmp/a%d.exr'%os.getpid(),w*2,h*2); a,_=cizgi.boya('/tmp/a%d.exr'%os.getpid(),2,isikli=(4,),yumusak=(1,),sac=(6,7)); cv2.imwrite(y,a)
if __name__=='__main__':
    cizgi.kur(); hazir(k); kam((-.9,-5.1,1.05),(0,0,.82),90)
    UZ=dict(yuru=24,selam=40,konus=44,sasir=34,gul=36)
    for a in sys.argv[1:] or UZ:
        os.makedirs(f'arsiv_cz/usta/{a}',exist_ok=True)
        for f in range(0,UZ[a],2):
            g=HZ[a][0]; k.koy(don=68 if a=='yuru' else 0,**(g(k,f) if a=='yuru' else g(k,f,UZ[a]))); cz(f'arsiv_cz/usta/{a}/{f:03d}.png',620,900)
    print('BITTI')
