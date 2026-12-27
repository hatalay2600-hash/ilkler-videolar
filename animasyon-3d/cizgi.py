"""Cizgi film gorunumu: tek gunes + gecisler (renk, isik, normal, derinlik, nesne no) -> duz boya, iki ton golge, murekkep cizgi"""
import bpy,numpy as np,cv2,OpenEXR,os
S=bpy.context.scene
def kur(yon=(.42,1.0,-.55),spp=4,duz=True):
    for o in list(bpy.data.objects):
        if o.type=='LIGHT': bpy.data.objects.remove(o)
    from mathutils import Vector
    d=bpy.data.lights.new('g','SUN'); d.energy=np.pi; d.angle=0; o=bpy.data.objects.new('g',d); S.collection.objects.link(o); o.rotation_euler=Vector(yon).to_track_quat('-Z','Y').to_euler()
    if S.world: S.world.use_nodes=True; [n.inputs[1].__setattr__('default_value',0) for n in S.world.node_tree.nodes if n.type=='BACKGROUND']
    v=bpy.context.view_layer; v.use_pass_diffuse_color=v.use_pass_diffuse_direct=v.use_pass_normal=v.use_pass_z=v.use_pass_object_index=True
    S.render.engine='CYCLES'; c=S.cycles; c.samples=spp; c.use_denoising=False; c.use_adaptive_sampling=False; c.max_bounces=0; c.transparent_max_bounces=4; c.pixel_filter_type='BOX'; c.filter_width=1
    S.render.film_transparent=True; S.render.image_settings.media_type='MULTI_LAYER_IMAGE' if hasattr(S.render.image_settings,'media_type') else 'IMAGE'; S.render.image_settings.file_format='OPEN_EXR_MULTILAYER'
    for m in bpy.data.materials:
        for n in m.node_tree.nodes if m.node_tree else []:
            if n.type=='BSDF_PRINCIPLED':
                for k in('Subsurface Weight','Sheen Weight','Coat Weight','Metallic','Specular IOR Level'): n.inputs[k].default_value=0
                for l in list(m.node_tree.links):
                    if l.to_node==n and (l.to_socket.name=='Normal' or (duz and l.to_socket.name=='Base Color' and l.from_node.type!='ATTRIBUTE')): m.node_tree.links.remove(l)
def goz_isik(k):
    """goze sabit parlama ve daha acik iris"""
    for e in'lr':
        o=k.goz[e][0]; X=k.goz[e][2]; u=X/np.linalg.norm(X,axis=1)[:,None]; a=o.data.color_attributes['renk']; c=np.zeros(len(u)*4,'f4'); a.data.foreach_get('color',c); c=c.reshape(-1,4)
        rr=np.arctan2(np.hypot(u[:,0],u[:,1]),u[:,2]); iris=(rr<.62)&(rr>.34); v=c[iris,:3]; c[iris,:3]=v*min(1.9,.30/max(1e-4,float(np.median(v.max(1)))))+.004; c[rr>.66,:3]=.95
        for x,y,r in((-.30,.30,.17),(.20,-.24,.085)): d=np.hypot(u[:,0]-x,u[:,1]-y); c[(d<r)&(u[:,2]>0),:3]=1
        a.data.foreach_set('color',c.ravel())
def no(ad_no):
    """nesne adina gore cizgi grubu"""
    for o in bpy.data.objects:
        for a,i in ad_no.items():
            if o.name.startswith(a): o.pass_index=i
def oku(y):
    f=OpenEXR.File(y); C=f.channels(); 
    def g(a):
        for k in C:
            if k.endswith(a) : return C[k].pixels
    return g
def ham(y,w,h):
    S.render.resolution_x=w; S.render.resolution_y=h; S.render.filepath=y; bpy.ops.render.render(write_still=True)
srgb=lambda x:np.where(x<=.0031308,12.92*x,1.055*np.clip(x,1e-6,None)**(1/2.4)-.055)
def boya(y,kucult=2,kal=1.0,isikli=(),yumusak=(),golge=(.62,.50,.66),sac=(),icz=.12,duz=0,debug=False,yuzcizim=None):
    import re
    f=OpenEXR.File(y); C={q:c for p in f.parts for q,c in p.channels.items()}
    if debug: print(list(C)); 
    def g(n):
        ks=[k for k in C if n in k]; 
        a=C[ks[0]].pixels
        if a.ndim==2 and len(ks)>1: a=np.stack([C[k].pixels for k in sorted(ks,key=lambda k:'RGBXYZ'.index(k[-1]) if k[-1] in 'RGBXYZ' else 9)[:3]],-1)
        return a.astype(np.float32)
    col=g('Diffuse Color' if any('Diffuse Color' in k for k in C) else 'DiffCol'); dr=g('Diffuse Direct' if any('Diffuse Direct' in k for k in C) else 'DiffDir'); N=g('Normal'); 
    Z=g('Depth'); Z=Z if Z.ndim==2 else Z[...,0]; ID=[k for k in C if 'Object Index' in k or 'IndexOB' in k][0]; ID=C[ID].pixels; ID=(ID if ID.ndim==2 else ID[...,0]).astype(np.float32); K=[k for k in C if 'Combined' in k]; al=C[K[0]].pixels[...,3] if C[K[0]].pixels.ndim==3 else C[[k for k in K if k.endswith('A')][0]].pixels
    col=col[...,:3];dr=dr[...,:3];N=N[...,:3]; H,W=ID.shape; al=np.clip(al,0,1).astype(np.float32); bos=al<.5; Z=np.where(bos,60,np.clip(Z,0,60))
    isik=cv2.GaussianBlur(dr.max(2).astype(np.float32),(0,0),1.6*kucult); ys=cv2.GaussianBlur(dr.max(2).astype(np.float32),(0,0),9*kucult); isik=np.where(ID.round()==7,ys*1.5,isik); ton=np.clip((isik-.30)/.035,0,1)[...,None]; par=np.clip((isik-.90)/.02,0,1)[...,None]
    ii=ID.round(); tt=ton.copy(); tt[np.isin(ii,list(isikli))]=1; G=np.tile(np.float32(golge),(H,W,1)); G[np.isin(ii,list(yumusak))]=np.float32([.86,.66,.66]); c=srgb(np.clip(col,0,1)); l=c.mean(2,keepdims=True); c=np.clip(l+(c-l)*1.12,0,1); r=c*(tt+(1-tt)*G); hp=np.isin(ii,list(sac))[...,None]*par; r=r*(1-hp)+np.clip(r*1.35+.05,0,1)*hp
    # cizgiler
    e=lambda a:np.maximum(np.abs(np.diff(a,axis=0,prepend=a[:1])),np.abs(np.diff(a,axis=1,prepend=a[:,:1])))
    idk=e(ID)>.4; z=e(Z)/np.maximum(Z,.5); zk=z>.012*2/kucult; dN=np.maximum(1-(N*np.roll(N,1,0)).sum(2),1-(N*np.roll(N,1,1)).sum(2)); nk=(dN>icz)&~bos
    sm=cv2.dilate(np.isin(ID.round(),list(sac)).astype(np.uint8),np.ones((3,3)))>0; skl=cv2.dilate((ID.round()==7).astype(np.uint8),np.ones((3,3)))>0; dis=(e(bos.astype(np.float32))>0)
    w=2.0*kucult*kal; k=lambda t:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(max(1,int(round(t)))|1,)*2); u8=lambda m:m.astype(np.uint8)*255
    L1=cv2.dilate(u8(dis),k(w*1.55)); L2=cv2.dilate(u8((idk|zk)&~sm),k(w*.95)); L3=cv2.dilate(u8(nk&~sm),k(w*.55)); L4=cv2.dilate(u8((zk|(dN>.35))&sm&~bos&~skl),k(w*.40))
    L=np.maximum.reduce([L1/255.,L2/255.,L3/255.*.85,L4/255.*.55]).astype(np.float32); L=cv2.GaussianBlur(L,(0,0),.5*kucult)[...,None]
    if yuzcizim is not None:
        b_=np.isin(ii,list(sac)); n1=N[...,2]*.86+N[...,0]*-.18-N[...,1]*.30; hh=((n1>.70)&(n1<.86)&b_)[...,None]*tt; r=r*(1-hh*.75)+np.clip(r*1.55+.09,0,1)*hh*.75
        r=r.astype(np.float32); 
    r=r*(1-L)+np.float32([.10,.05,.07])*L
    if yuzcizim is not None: r=r.astype(np.float32); yuzcizim(r,Z)
    r=r*1.0; A=np.maximum(al,cv2.GaussianBlur(L1/255.,(0,0),.5*kucult).astype(np.float32))[...,None]
    o=np.concatenate([np.clip(r,0,1)*A,A],2).astype(np.float32); o=cv2.resize(o,(W//kucult,H//kucult),interpolation=cv2.INTER_AREA); A=np.maximum(o[...,3:],1e-4); o[...,:3]/=A
    return (np.clip(o,0,1)*255).astype(np.uint8)[...,[2,1,0,3]], sm
