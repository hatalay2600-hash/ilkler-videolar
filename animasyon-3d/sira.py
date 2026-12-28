import subprocess,glob,cv2,sys,os,time
from concurrent.futures import ThreadPoolExecutor
os.chdir('/home/claude/toon')
L=[('kayik',a) for a in'yont cek mcek yuz'.split()]+[('fisek',a) for a in'kat kzip nzip czip ksev nsev csev dold syuz szip kiz fen kizz fenz mc mg'.split()]+[('lamba',a) for a in'polkol polel koku isli polkok kac surucu hbekle cbekle hanim cocuk muhyuru muhsev urk'.split()]+[('parasut',a) for a in'yut kes bagir bulan dizz hhy ffy mmy ccy hhs ffs mms ccs hhk ffk mmk cck'.split()]
if len(sys.argv)>1: L=[x for x in L if x[0] in sys.argv[1:]]
def is_(x):
    v,a=x
    for p in glob.glob(f'/home/claude/{v}/k2/{a}/*.png'):
        if cv2.imread(p,-1) is None: os.remove(p)
    for d in range(4):
        r=subprocess.run(['python3',v+'.py',a],capture_output=True,text=True)
        if 'tamam' in r.stdout: print('tamam',v,a,flush=True); return
        print('tekrar',v,a,r.returncode,r.stderr[-300:],flush=True); time.sleep(3)
with ThreadPoolExecutor(2) as h: list(h.map(is_,L))
print('HEPSI',flush=True)
