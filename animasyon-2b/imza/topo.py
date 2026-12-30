"""Gercek kiyi ve sinir verisi (world-atlas countries-50m.json) -> [(ulke adi,[halka,...]),...]"""
import json,glob
def kara(f=None):
    f=f or (glob.glob('/home/claude/imza/countries-50m.json')+glob.glob('/home/claude/*/video/node_modules/world-atlas/countries-50m.json')+glob.glob('/tmp/wa/package/countries-50m.json'))[0]; d=json.load(open(f)); sx,sy=d['transform']['scale']; tx,ty=d['transform']['translate']; Y=[]
    for a in d['arcs']:
        x=y=0; L=[]
        for p in a: x+=p[0]; y+=p[1]; L.append((x*sx+tx,y*sy+ty))
        Y.append(L)
    def hal(r): L=[]; [L.extend((Y[i] if i>=0 else Y[~i][::-1])[1 if L else 0:]) for i in r]; return L
    return [(g['properties'].get('name'),[hal(r) for p in ([g['arcs']] if g['type']=='Polygon' else g['arcs']) for r in p]) for g in d['objects']['countries']['geometries'] if g.get('arcs')]
