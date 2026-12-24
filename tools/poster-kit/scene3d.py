"""scene3d: real 3D scenes for posters, rendered with Blender as a Python module (bpy). Phones, laptops, cut-out photos and CC0 models under studio light."""
import bpy,bmesh,math,os,sys,mathutils
from math import radians as R,sin,cos,pi
H=os.path.abspath(os.environ.get('MK_ASSETS',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motion-kit','assets-local')));V=mathutils.Vector
def reset(hdr='studio_small_08',st=.7,rot=0,bg=None):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;n=w.node_tree;b=n.nodes['Background'];b.inputs[1].default_value=st
    if hdr:
        e=n.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(f'{H}/ph/{hdr}.hdr');m=n.nodes.new('ShaderNodeMapping');c=n.nodes.new('ShaderNodeTexCoord');m.inputs['Rotation'].default_value=(0,0,R(rot));n.links.new(c.outputs['Generated'],m.inputs[0]);n.links.new(m.outputs[0],e.inputs[0]);n.links.new(e.outputs[0],b.inputs[0])
    else:b.inputs[0].default_value=(*(bg or (.05,.05,.06)),1)
    s.view_settings.view_transform='Standard';s.render.film_transparent=True;return s
def srgb(h):h=h.lstrip('#');return tuple((lambda v:v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))+(1,)
def mat(col='#FFFFFF',rough=.5,metal=0,coat=0,emit=0,trans=0,tex=None,alpha=False,etex=0,sss=0,bump=None,spec=.5,ior=1.45):
    m=bpy.data.materials.new('m');m.use_nodes=True;n=m.node_tree;p=n.nodes['Principled BSDF'];I=p.inputs
    I['Base Color'].default_value=srgb(col);I['Roughness'].default_value=rough;I['Metallic'].default_value=metal;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.05;I['Transmission Weight'].default_value=trans;I['IOR'].default_value=ior;I['Specular IOR Level'].default_value=spec
    if emit:I['Emission Color'].default_value=srgb(col);I['Emission Strength'].default_value=emit
    if tex:
        t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(tex if tex.startswith('/') else f'{H}/{tex}',check_existing=True);t.extension='EXTEND' if not etex=='rep' else 'REPEAT'
        if etex and etex!='rep':I['Base Color'].default_value=(0,0,0,1);n.links.new(t.outputs[0],I['Emission Color']);I['Emission Strength'].default_value=etex
        else:n.links.new(t.outputs[0],I['Base Color'])
        if alpha:n.links.new(t.outputs[1],I['Alpha'])
    if bump:
        z=n.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=bump[0];z.inputs['Detail'].default_value=6;b=n.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump[1];b.inputs['Distance'].default_value=.02;n.links.new(z.outputs[0],b.inputs['Height']);n.links.new(b.outputs[0],I['Normal'])
    return m
def ob(n,me,m=None,par=None,sm=True):
    o=bpy.data.objects.new(n,me);bpy.context.collection.objects.link(o)
    if m:me.materials.append(m)
    if par:o.parent=par
    if sm:
        for f in me.polygons:f.use_smooth=True
    return o
def empty(loc=(0,0,0),rot=(0,0,0),s=1):e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e);e.location=loc;e.rotation_euler=[R(a) for a in rot];e.scale=(s,s,s);return e
def rpts(w,h,r,k=10):
    P=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(k+1):a=R(a0+90*i/k);P.append((cx+r*cos(a),cy+r*sin(a)))
    return P
def slab(w,h,d,r,m,par=None,bev=.01,loc=(0,0,0),k=10,seg=4):
    """rounded box lying in XY, front face at +z"""
    bm=bmesh.new();P=rpts(w,h,r,k);f=bm.faces.new([bm.verts.new((x,y,-d/2)) for x,y in P]);e=bmesh.ops.extrude_face_region(bm,geom=[f]);bmesh.ops.translate(bm,vec=(0,0,d),verts=[v for v in e['geom'] if isinstance(v,bmesh.types.BMVert)]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if bev:
        ed=[x for x in bm.edges if abs(x.verts[0].co.z-x.verts[1].co.z)<1e-6];bmesh.ops.bevel(bm,geom=ed,offset=bev,segments=seg,profile=.5,affect='EDGES')
    me=bpy.data.meshes.new('s');bm.to_mesh(me);bm.free();o=ob('slab',me,m,par);o.location=loc;md=o.modifiers.new('w','WEIGHTED_NORMAL');md.keep_sharp=True;return o
def face(w,h,r,m,par=None,z=0,loc=None,k=10,uv=(0,0,1,1)):
    """flat rounded picture in XY facing +z"""
    bm=bmesh.new();L=bm.loops.layers.uv.new('u');P=rpts(w,h,r,k) if r else [(w/2,h/2),(-w/2,h/2),(-w/2,-h/2),(w/2,-h/2)];f=bm.faces.new([bm.verts.new((x,y,0)) for x,y in P])
    for l in f.loops:l[L].uv=(uv[0]+(l.vert.co.x/w+.5)*(uv[2]-uv[0]),uv[1]+(l.vert.co.y/h+.5)*(uv[3]-uv[1]))
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    me=bpy.data.meshes.new('f');bm.to_mesh(me);bm.free();o=ob('face',me,m,par,False);o.location=loc or (0,0,z);return o
def phone(scr,loc=(0,0,0),rot=(90,0,0),s=1,col='#1B1C20',glow=1.):
    """height 1.62 at s=1, faces +z before rotation; rot x=90 stands it up facing -y"""
    e=empty(loc,rot,s);w,h=.76,1.62;slab(w,h,.082,.115,mat(col,.28,1),e,.022);slab(w-.022,h-.022,.084,.105,mat('#050506',.12,0,1),e,.004)
    loc=(loc[0],loc[1],.812*s*sin(R(rot[0]))+.045*s*cos(R(rot[0]))+.006);e.location=loc;t=mat(tex=scr,etex=glow,rough=.35,spec=.12);im=bpy.data.images.load(scr if scr.startswith('/') else f'{H}/{scr}',check_existing=True);a=im.size[1]/im.size[0];sw,sh=w-.05,h-.05;q=sh/sw;v=(0,0,1,1) if a<=q else (0,1-q/a,1,1);face(sw,sh,.092,t,e,.0435,uv=v)
    i=slab(.2,.055,.003,.0274,mat('#000000',.2),e,0,(0,h/2-.085,.045));return e
def tablet(scr,loc=(0,0,0),rot=(90,0,0),s=1,col='#3A3C42'):
    im=bpy.data.images.load(f'{H}/{scr}',check_existing=True);a=im.size[1]/im.size[0];w=1.5;h=(w-.1)*a+.1;e=empty(loc,rot,s);slab(w,h,.07,.09,mat(col,.3,1),e,.02);slab(w-.02,h-.02,.072,.082,mat('#050506',.12,0,1),e,.004);face(w-.1,h-.1,.04,mat(tex=scr,etex=1.,rough=.35,spec=.12),e,.0375);return e
def laptop(scr,loc=(0,0,0),rot=(0,0,0),s=1,ang=108,col='#C9CCD2',keys=True):
    """sits on z=0, screen faces -y, width 3"""
    e=empty(loc,rot,s);w,d=3.0,2.05;M=mat(col,.3,1);slab(w,d,.09,.12,M,e,.02,(0,0,.045))
    if keys:
        slab(w*.88,d*.46,.01,.03,mat('#17181B',.5),e,.002,(0,.22,.088));K=mat('#26282D',.45)
        for r in range(5):
            for c in range(13):slab(.17,.145,.02,.03,K,e,.004,(-1.2+c*.2,.58-r*.18,.1),3,2)
        slab(1.0,.62,.004,.05,mat('#B9BCC3',.25,1),e,.001,(0,-.62,.091))
    l=empty((0,d/2-.02,.09),(ang,0,0));l.parent=e;H2=w*.655;slab(w,H2,.05,.12,M,l,.015,(0,H2/2,-.03));slab(w-.03,H2-.03,.05,.11,mat('#060607',.15,0,1),l,.004,(0,H2/2,-.027));im=bpy.data.images.load(f'{H}/{scr}',check_existing=True);a=im.size[1]/im.size[0];sw=w-.14;sh=min(sw*a,H2-.14);face(sw,sh,.03,mat(tex=scr,etex=1.,rough=.35,spec=.12),l,loc=(0,H2/2,-.0005),uv=(0,1-sh/(sw*a),1,1));return e
def cut(png,loc,h,rot=(90,0,0),em=.96,par=None,sh=.6,flat=False):
    """a photo cut-out standing in the scene, casts its own shadow. loc = bottom centre"""
    im=bpy.data.images.load(png if png.startswith('/') else f'{H}/{png}',check_existing=True);a=im.size[0]/im.size[1];e=empty(loc,rot);m=mat(tex=png,alpha=True,rough=sh,etex=em or 0,spec=.2);o=face(h*a,h,0,m,e,loc=(0,0 if flat else h/2,0))
    if par:e.parent=par
    return e
def model(n,loc=(0,0,0),rot=(0,0,0),s=1):
    b=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'{H}/ph/{n}/{n}.gltf');new=[o for o in bpy.data.objects if o not in b];e=empty()
    for o in new:
        if o.parent is None:o.parent=e
    bpy.context.view_layer.update();e.scale=(s,)*3;e.location=loc;e.rotation_euler=[R(a) for a in rot];return e,new
def dims(L):
    bpy.context.view_layer.update();P=[o.matrix_world@V(c) for o in L if o.type=='MESH' for c in o.bound_box];return tuple(round(min(p[i] for p in P),3) for i in range(3)),tuple(round(max(p[i] for p in P),3) for i in range(3))
def ground(m=None,catch=True,z=0,size=60):
    o=face(size,size,0,m or mat('#FFFFFF',.6),z=z);o.is_shadow_catcher=catch;return o
def area(loc,tgt=(0,0,0),e=300,size=2,col='#FFFFFF',sy=None):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=size;l.color=srgb(col)[:3]
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new('a',l);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
def spot(loc,tgt,e=800,ang=35,col='#FFFFFF',blend=.4):
    l=bpy.data.lights.new('s','SPOT');l.energy=e;l.spot_size=R(ang);l.spot_blend=blend;l.color=srgb(col)[:3];l.shadow_soft_size=.15;o=bpy.data.objects.new('s',l);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
def cam(loc,tgt,lens=50,roll=0,fstop=None,focus=None):
    c=bpy.data.cameras.new('c');c.lens=lens;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=loc;q=(V(tgt)-V(loc)).to_track_quat('-Z','Y');o.rotation_euler=(q@mathutils.Quaternion((0,0,1),R(roll))).to_euler();bpy.context.scene.camera=o
    if fstop:c.dof.use_dof=True;c.dof.aperture_fstop=fstop;c.dof.focus_distance=(V(focus or tgt)-V(loc)).length
    return o
def shot(name,w=1080,h=1350,n=64,q=1.):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=n;s.cycles.use_denoising=True;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.05;s.cycles.max_bounces=6;s.cycles.transparent_max_bounces=16;s.render.resolution_x=int(w*q);s.render.resolution_y=int(h*q);s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.filepath=f'{H}/3d/{name}.png'
    os.makedirs(f'{H}/3d',exist_ok=True);bpy.ops.render.render(write_still=True)
# ---- props
def stand(tex,loc,rz=0,s=1):
    """acrylic table sign on a wooden foot"""
    e=empty(loc,(0,0,rz),s);slab(.86,1.38,.04,.05,mat('#E9EEF5',.08,0,1),e,.01,(0,0,0)).rotation_euler=(R(84),0,0)
    f=face(.8,1.3,.046,mat(tex=tex,rough=.25,coat=.6),e);f.rotation_euler=(R(84),0,0);f.location=(0,-.024,0)
    for o in e.children:o.location.z+=.72
    slab(1.0,.42,.1,.05,mat('#B07A45',.55,bump=(9,.25)),e,.02,(0,0,.05));return e
def tray(m,w=4.2,d=2.7,loc=(0,0,0)):
    e=empty(loc);slab(w,d,.06,.28,m,e,.02,(0,0,.03));P=rpts(w,d,.28,8)
    c=bpy.data.curves.new('r','CURVE');c.dimensions='3D';c.bevel_depth=.055;c.bevel_resolution=4;s=c.splines.new('POLY');s.points.add(len(P)-1)
    for i,(x,y) in enumerate(P):s.points[i].co=(x,y,.13,1)
    s.use_cyclic_u=True;o=bpy.data.objects.new('rim',c);c.materials.append(m);bpy.context.collection.objects.link(o);o.parent=e;return e
def sheet(tex,w,h,fn,loc=(0,0,0),rot=(0,0,0),n=60,rough=.7,back='#F2F0E8'):
    """bendable paper: fn(u,v)->(x,y,z), u and v 0..1"""
    bm=bmesh.new();L=bm.loops.layers.uv.new('u');G=[[bm.verts.new(fn(i/12,j/n)) for i in range(13)] for j in range(n+1)]
    for j in range(n):
        for i in range(12):
            f=bm.faces.new((G[j][i],G[j][i+1],G[j+1][i+1],G[j+1][i]))
            for l,(a,b) in zip(f.loops,((i,j),(i+1,j),(i+1,j+1),(i,j+1))):l[L].uv=(a/12,b/n)
    me=bpy.data.meshes.new('p');bm.to_mesh(me);bm.free();o=ob('paper',me,mat(tex=tex,rough=rough,spec=.2));o.location=loc;o.rotation_euler=[R(a) for a in rot];return o
def sachet(tex,loc,rot=(0,0,0),s=1,puff=.13):
    w,h=1.0,1.5
    def fn(u,v):
        k=max(0,min(1,(min(v,1-v)-.075)/.2));e=max(0,1-abs(2*u-1)**3);import random;return ((u-.5)*w*(1-.05*k),0-puff*(math.sin(min(1,k)*pi/2)*e)-.012*sin(u*31+v*17)*k,(v-.5)*h)
    o=sheet(tex,w,h,fn,(0,0,0),(0,0,0),50,.22);o.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.6
    e=empty(loc,rot,s);o.parent=e;return e
def light(k=1,warm='#FFB980',cool='#9CC4FF'):area((-3.4,-4.2,5),(0,0,.8),380*k,3);area((4.2,1.8,3.2),(0,0,1),260*k,2,warm);area((-4.5,2.5,2.5),(0,0,1),160*k,2,cool)

