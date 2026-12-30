"""Gercek kiyi verisiyle (world-atlas land-10m) cizgi roman harita. harita_ciz(k, merkez_lon, lat0, lat1): ekrani tam doldurur. P(lon,lat)->(x,y)"""
import os,subprocess
import json,math,numpy as np
from mekan2 import *
_T=None
def _halkalar():
    global _T
    if _T is None:
        Y='/home/claude/harita/node_modules/world-atlas/land-10m.json'
        if not os.path.exists(Y): os.makedirs('/home/claude/harita',exist_ok=True); subprocess.run('cd /home/claude/harita && npm i -s world-atlas topojson-client',shell=True)
        T=json.load(open(Y)); sc,tr=T['transform']['scale'],T['transform']['translate']; A=[]
        for a in T['arcs']:
            x=y=0; P=[]
            for dx,dy in a: x+=dx; y+=dy; P.append((x*sc[0]+tr[0],y*sc[1]+tr[1]))
            A.append(P)
        R_=[]
        for g in T['objects']['land']['geometries']:
            polys=g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]
            for poly in polys:
                for ring in poly:
                    pts=[]
                    for i in ring: s=A[i] if i>=0 else A[~i][::-1]; pts+=s
                    R_.append(np.array(pts))
        _T=R_
    return _T
def projeksiyon(lon0,lat0,lat1,w=W,h=H):
    m=lambda la:math.log(math.tan(math.pi/4+math.radians(la)/2)); s=h/(m(lat1)-m(lat0)); y1=m(lat1)
    return lambda lo,la:(w/2+(lo-lon0)*math.pi/180*s,(y1-m(la))*s)
def harita_ciz(k,lon0,lat0,lat1,kara='#f2dfb0',karag='#d9c08a',deniz='#5fb0d6'):
    P=projeksiyon(lon0,lat0,lat1); R(k,0,0,W,H,deniz); k.nokta((0,0,W,H),20,lambda x,y:.28,'#3f8fbf',.8)
    lon_span=W/2/(H/(math.log(math.tan(math.pi/4+math.radians(lat1)/2))-math.log(math.tan(math.pi/4+math.radians(lat0)/2))))*180/math.pi
    for r in _halkalar():
        if r[:,0].max()<lon0-lon_span-3 or r[:,0].min()>lon0+lon_span+3 or r[:,1].max()<lat0-3 or r[:,1].min()>lat1+3: continue
        if len(r)<4: continue
        Q=[P(a,b) for a,b in r]; k.dol(Q,kara,ham=True); k.cizgi(Q,7,.9,.9,ham=True)
    return P
