import bpy,sys,json,math,mathutils
args=sys.argv[sys.argv.index('--')+1:]
blend,out,res,samples=args[0],args[1],int(args[2]),int(args[3])
bpy.context.preferences.filepaths.use_scripts_auto_execute=False
bpy.ops.wm.open_mainfile(filepath=blend, load_ui=False, use_scripts=False)
SKIP=('fascia','bursa','sheath','retinaculum','aponeurosis','septum','.j','.g','.t','ligament','tendinous arch','synovial')
def want(o):
    n=o.name.lower()
    return o.type=='MESH' and not any(s in n for s in SKIP)
def cz_(o):
    zs=[(o.matrix_world@mathutils.Vector(v)).z for v in o.bound_box];return (min(zs)+max(zs))/2,min(zs)
HEADZ=1.555
JAW=('digastric','mylohyoid','geniohyoid','stylohyoid','masseter','buccinator','depressor','mentalis','risorius','zygomatic','orbicularis','levator labii')
mus=[o for o in bpy.data.collections['4: Muscular system'].all_objects if want(o) and cz_(o)[0]<1.525 and not any(j in o.name.lower() for j in JAW)]
bones=[o for o in bpy.data.collections['1: Skeletal system'].all_objects if want(o) and cz_(o)[0]<1.50]
# smooth skin head from the atlas's skin-region surfaces, instead of skull and face muscles
# smooth mannequin head sized to the skull
sk=[o for o in bpy.data.collections['1: Skeletal system'].all_objects if want(o) and cz_(o)[0]>=HEADZ]
hm=mathutils.Vector((1e9,)*3);hx=mathutils.Vector((-1e9,)*3)
for o in sk:
    for v in o.bound_box:
        w_=o.matrix_world@mathutils.Vector(v);hm=mathutils.Vector(map(min,hm,w_));hx=mathutils.Vector(map(max,hx,w_))
import bmesh
me=bpy.data.meshes.new('Head');bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=160,v_segments=120,radius=1.0)
import math as M
def G(x,z,cx,cz,sx,sz):return M.exp(-((x-cx)**2/(2*sx*sx)+(z-cz)**2/(2*sz*sz)))
for v in bm.verts:
    x,y,z=v.co
    f=max(0.0,min(1.0,(-y-0.15)/0.45))           # front of the face
    d=0.0
    d+=f*0.22*G(x,z,0,-0.12,0.075,0.16)          # nose ridge
    d+=f*0.10*G(x,z,0,-0.30,0.11,0.06)           # nose tip and wings
    d+=f*0.07*(G(x,z,-0.32,0.14,0.2,0.05)+G(x,z,0.32,0.14,0.2,0.05))   # brow
    d-=f*0.07*(G(x,z,-0.32,0.0,0.12,0.07)+G(x,z,0.32,0.0,0.12,0.07))    # soft eye hollows
    d+=f*0.04*(G(x,z,-0.5,-0.18,0.12,0.1)+G(x,z,0.5,-0.18,0.12,0.1))    # cheekbones
    d+=f*0.045*G(x,z,0,-0.47,0.17,0.04)          # upper lip
    d+=f*0.04*G(x,z,0,-0.56,0.15,0.035)          # lower lip
    d-=f*0.02*G(x,z,0,-0.515,0.16,0.012)         # mouth line
    d+=f*0.07*G(x,z,0,-0.74,0.14,0.08)           # chin
    side=max(0.0,abs(x)-0.9)/0.1
    d+=0.05*min(1,side)*G(abs(x),z,1.0,-0.04,0.06,0.15)*(1 if -0.2<y<0.35 else 0.3)  # ears
    co=mathutils.Vector((x,y,z));co=co*(1+d)
    x,y,z=co
    t=max(0.0,-z)
    k=1-0.30*t**1.4
    yk=1-0.18*t
    v.co=mathutils.Vector((x*k,y*yk,z))
bm.to_mesh(me);bm.free()
for p in me.polygons:p.use_smooth=True
head=bpy.data.objects.new('Head',me)
c=(hm+hx)/2;sz=hx-hm
head.location=(0,c.y+0.012,1.592);head.scale=(0.073,0.094,0.106)
print('HEAD',tuple(c),tuple(sz))
bones=bones+[head]
sc=bpy.data.scenes.new('Keel');bpy.context.window.scene=sc
col=bpy.data.collections.new('K');sc.collection.children.link(col)
mat=bpy.data.materials.new('KMus');mat.use_nodes=True
nt=mat.node_tree;b=nt.nodes['Principled BSDF']
b.inputs['Base Color'].default_value=(0.42,0.46,0.52,1);b.inputs['Roughness'].default_value=0.48
b.inputs['Subsurface Weight'].default_value=0.15;b.inputs['Subsurface Radius'].default_value=(0.02,0.02,0.02)
# fine bump for fibre feel
tex=nt.nodes.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=900;tex.inputs['Detail'].default_value=2
bump=nt.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=0.12
nt.links.new(tex.outputs['Fac'],bump.inputs['Height']);nt.links.new(bump.outputs['Normal'],b.inputs['Normal'])
matb=mat.copy();matb.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.36,0.38,0.42,1)
idx={};i=1
mn=mathutils.Vector((1e9,)*3);mx=mathutils.Vector((-1e9,)*3)
for o in mus+bones:
    col.objects.link(o);o.hide_render=False;o.hide_viewport=False;o.hide_set(False) if False else None
    o.data.materials.clear();o.data.materials.append(mat if o in mus else matb)
    o.pass_index=i;idx[i]=o.name;i+=1
    for v in (o.bound_box if o.name!='Head' else []):
        w=o.matrix_world@mathutils.Vector(v)
        mn=mathutils.Vector(map(min,mn,w));mx=mathutils.Vector(map(max,mx,w))
print('BOUNDS',tuple(mn),tuple(mx),len(mus),len(bones))
mx.z=max(mx.z,1.592+0.112);cx,cz=(mn.x+mx.x)/2,(mn.z+mx.z)/2;H=(mx.z-mn.z)*1.04
r=sc.render;r.dither_intensity=0;r.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=samples;sc.cycles.use_denoising=True
r.resolution_x=res;r.resolution_y=res*2;r.film_transparent=True
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
vl=sc.view_layers[0];vl.use_pass_object_index=True
w=bpy.data.worlds.new('W');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs['Strength'].default_value=0.05
def light(name,loc,energy,size,color=(1,1,1)):
    L=bpy.data.lights.new(name,'AREA');L.energy=energy;L.size=size;L.color=color
    ob=bpy.data.objects.new(name,L);sc.collection.objects.link(ob);ob.location=loc
    d=mathutils.Vector((cx,0,cz))-ob.location;ob.rotation_euler=d.to_track_quat('-Z','Y').to_euler();return ob
def cam(name,y):
    C=bpy.data.cameras.new(name);C.type='ORTHO';C.ortho_scale=H
    ob=bpy.data.objects.new(name,C);sc.collection.objects.link(ob);ob.location=(cx,y,cz)
    ob.rotation_euler=(math.radians(90),0,0 if y<0 else math.radians(180));return ob
# compositor: save index pass
sc.use_nodes=True
views={'front':-4,'back':4}
for v,y in views.items():
    for o in list(sc.collection.objects):
        if o.type in('LIGHT','CAMERA'):bpy.data.objects.remove(o)
    s=1 if y<0 else -1
    light('key',(cx+1.6*s*-1,y*0.9,cz+1.4),110,2.0)
    light('fill',(cx-1.8*s*-1,y*0.8,cz+0.2),22,3.0,(0.85,0.9,1))
    light('rimL',(cx-1.2,-y*0.7,cz+0.8),160,1.2,(0.8,0.9,1))
    light('rimR',(cx+1.2,-y*0.7,cz+0.8),160,1.2,(0.8,0.9,1))
    sc.camera=cam('cam',y)
    tree=sc.compositing_node_group if hasattr(sc,'compositing_node_group') else None
    r.filepath=f'{out}/{v}_beauty.png';r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA'
    bpy.ops.render.render(write_still=True)
    # index render: flat emission colour per object, no filtering
    saved={o.name:list(o.data.materials) for o in mus+bones}
    for o in mus+bones:
        m=bpy.data.materials.get('ID%d'%o.pass_index)
        if not m:
            m=bpy.data.materials.new('ID%d'%o.pass_index);m.use_nodes=True;n=m.node_tree
            for x in list(n.nodes):n.nodes.remove(x)
            e=n.nodes.new('ShaderNodeEmission');k=o.pass_index;lin=lambda c: c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4
            e.inputs['Color'].default_value=(lin((k%256)/255),lin((k//256)/255),0,1)
            ou=n.nodes.new('ShaderNodeOutputMaterial');n.links.new(e.outputs[0],ou.inputs[0])
        o.data.materials.clear();o.data.materials.append(m)
    vt=sc.view_settings.view_transform;sc.view_settings.view_transform='Standard';sc.view_settings.look='None'
    smp=sc.cycles.samples;sc.cycles.samples=1;sc.cycles.use_denoising=False;sc.cycles.filter_width=0.01
    for L in [o for o in sc.collection.objects if o.type=='LIGHT']:L.hide_render=True
    r.filepath=f'{out}/{v}_index.png';bpy.ops.render.render(write_still=True)
    for o in mus+bones:
        o.data.materials.clear();[o.data.materials.append(m) for m in saved[o.name]]
    sc.view_settings.view_transform=vt;sc.view_settings.look='AgX - Medium High Contrast';sc.cycles.samples=smp;sc.cycles.use_denoising=True;sc.cycles.filter_width=1.5
    # index pass from render result via viewer is awkward; re-render index with emission trick below
json.dump(idx,open(f'{out}/index.json','w'))
