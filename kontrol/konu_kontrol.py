"""Konu daha önce yapıldı mı? python3 kontrol/konu_kontrol.py köpek Bonn
Her kelimeyi konular.md'de arar. Eşleşme varsa çıkış kodu 1: konu yapılmaz."""
import sys, re, os
def k(t): return t.replace('I','ı').replace('İ','i').lower().replace('â','a').replace('î','i')
def ara(kelime):
    p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','konular.md'); out=[]
    for l in open(p,encoding='utf8'):
        if not l.startswith('- '): continue
        m=re.search(r'(?<!\w)'+re.escape(k(kelime)),k(l))
        if m: out.append(l.strip() if len(l)<200 else '…'+l[max(0,m.start()-40):m.end()+40].strip()+'…')
    return out
if __name__=='__main__':
    if len(sys.argv)<2: sys.exit(__doc__)
    kotu=0
    for w in sys.argv[1:]:
        r=ara(w); kotu+=bool(r)
        print(('YAPILMIŞ ' if r else 'temiz    ')+w); [print('    ',x) for x in r[:5]]
    sys.exit(1 if kotu else 0)
