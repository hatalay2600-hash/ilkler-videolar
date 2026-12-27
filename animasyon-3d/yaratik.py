from tip3 import *
class Yaratik(E):
    """gövdesi küre/yol parçalarından; Tip ile aynı çizim aşaması"""
    def __init__(s): s.k=s; s.t={}; s.rk=dict(ten=np.array([.8,.6,.5])); s.no=60; s.sayi=0; s.kem='head'; s.r=np.random.default_rng(1)
    def yer(s,P): return np.asarray(P,float)
    def mz(s,ad,c,r): m=bpy.data.materials.new(ad); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*c,1); return m
    def ek(s,ad,P,Q,renk,no,kem,sub,sol):
        P=np.asarray(P)*.1; P=np.c_[P[:,0],-P[:,2],P[:,1]]; me=bpy.data.meshes.new(ad); me.from_pydata(P.tolist(),[],[list(map(int,q)) for q in Q]); me.materials.append(s.mz(ad,lin(renk),.5)); me.shade_smooth(); o=bpy.data.objects.new(ad,me); bpy.context.scene.collection.objects.link(o); o.pass_index=no
        q=o.modifiers.new('b','SUBSURF'); q.levels=q.render_levels=2 if ad!='d' else 0
    def goz(s,x,y,z,r,renk): s.top(r,(x,y,z),'#fbfaf6',(1,1.15,.5)); s.top(r*.74,(x*.97,y,z+r*.32),renk,(1,1.15,.4)); s.top(r*.42,(x*.95,y,z+r*.50),'#17131a',(1,1.15,.4)); s.top(r*.20,(x*.95-r*.25,y+r*.35,z+r*.66),'#ffffff',(1,1,.5))
    def ciz_yuz(s,*a): pass
def maskot(e,r='#f4d8b0',r2='#fff6e6',kan='#a8d0ee'):
    e.top(1.25,(0,2.2,0),r,(1.15,.95,1)); e.top(.62,(0,1.85,.92),r2,(1.15,.75,.7)); e.goz(.62,2.45,.98,.30,'#8a4a3a'); e.goz(-.62,2.45,.98,.30,'#8a4a3a'); e.top(.10,(0,2.12,1.42),'#5a3030',(1.3,.9,.7)); e.yol([[-.24,1.86,1.32],[-.12,1.76,1.36],[0,1.86,1.40],[.12,1.76,1.36],[.24,1.86,1.32]],.028,'#5a3030')
    for sg in(1,-1):
        e.top(.62,(sg*1.05,3.75,-.1),r,(.62,1.7,.4)); e.top(.42,(sg*1.05,3.70,.12),'#f0a0a0',(.6,1.6,.3)); e.top(.14,(sg*.92,2.02,.98),'#f2a0a0',(1.2,.8,.4)); e.top(.30,(sg*.85,.45,.35),r,(1.0,.7,.7)); e.top(.32,(sg*.42,-1.0,.15),r,(.9,.8,1.2))
        for i,(x,y,rr) in enumerate(((1.35,.75,.42),(1.85,1.05,.36),(2.25,1.45,.28),(1.6,.35,.32))): e.top(rr,(sg*x,y,-.5),kan if i%2 else '#dcecf8',(1.35,.75,.35))
    e.top(.98,(0,.12,0),r,(.92,1.1,.85)); e.top(.62,(0,-.05,.42),r2,(.9,1.1,.7)); [e.top(.24,(.24*(i-2),.72-.05*abs(i-2),.55),r2,(1,1.2,.7)) for i in range(5)]; e.yol([[.5,-.7,-.6],[1.3,-.6,-.8],[1.8,.1,-.8],[1.7,.8,-.7]],[.22,.42,.50,.10],r)
def yoldas(e,r='#8fbe5a',r2='#d4e8a8'):
    e.top(1.2,(0,2.2,0),r,(1.25,.90,1)); e.goz(.60,2.45,.92,.42,'#d87a2a'); e.goz(-.60,2.45,.92,.42,'#d87a2a'); e.yol([[-.60,1.72,1.02],[-.25,1.55,1.16],[.25,1.55,1.16],[.62,1.75,1.02]],.030,'#3f5a2a'); [e.top(.05,(sg*.12,1.98,1.22),'#3f5a2a') for sg in(1,-1)]; [e.top(.09,(x,y,z),koy_(r,.8),(1,1,.5)) for x,y,z in((-.2,3.05,.72),(.25,3.12,.62),(.0,2.85,.98),(1.2,2.0,.62),(-1.18,2.05,.62))]
    for sg in(1,-1):
        e.yassi([(sg*1.2,2.5),(sg*2.3,3.15),(sg*2.15,2.55),(sg*1.75,2.2),(sg*1.25,2.0)],.16,r); e.yassi([(sg*1.35,2.42),(sg*2.05,2.90),(sg*1.95,2.52),(sg*1.4,2.15)],.20,'#e8a08a'); e.yol([[sg*.6,.75,.1],[sg*1.1,.2,.45],[sg*1.0,-.35,.8]],[.16,.14,.15],r); e.top(.20,(sg*1.0,-.42,.86),r); e.yol([[sg*.4,-.5,.1],[sg*1.0,-.55,.75],[sg*.95,-1.35,.65]],[.26,.22,.15],r); e.top(.30,(sg*.98,-1.45,.85),r,(1,.45,1.5))
    e.top(.88,(0,.36,0),r,(.85,1.2,.8)); e.top(.58,(0,.08,.32),r2,(.85,1.2,.7)); e.yol([[-.72,.85,.25],[-.2,.35,.74],[.5,-.25,.62]],.07,'#7a4a28'); e.kutu(.62,.52,.34,'#a8683a',(.78,-.35,.45)); e.kutu(.64,.20,.38,'#7a4a28',(.78,-.18,.45)); e.yol([[-.4,-.6,-.4],[-1.4,-.7,-.5],[-2.0,.1,-.5],[-1.75,.75,-.5],[-1.45,.55,-.5]],[.20,.15,.11,.08,.05],r)
    e.yol([[-1.2,3.05,.35],[0,3.35,.62],[1.2,3.05,.35]],.09,'#6a4226'); [(e.top(.34,(sg*.45,3.38,.60),'#c9963e',(1,.9,.5)),e.top(.25,(sg*.45,3.40,.74),'#8fd4e4',(1,.9,.4))) for sg in(1,-1)]
def yaratik(fn,W=620,H=460,don=0):
    temizle(); e=Yaratik(); fn(e); kur_isik(); kam((-.35,-5,.24),(0,0,.16),5*36/.72*H/max(W,H)); return cila(e,{},(0,0),W,H)
if __name__=='__main__':
    import os; os.makedirs('arsiv_tip/yaratik',exist_ok=True)
    for n,f in(('maskot',maskot),('sevimli-yoldas',yoldas)): cv2.imwrite(f'arsiv_tip/yaratik/{n}.png',yaratik(f))
