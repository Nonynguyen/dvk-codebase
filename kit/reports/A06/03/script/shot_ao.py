import bpy,sys,math,os,re,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
W=sys.argv[-1];src=open(W+'/shot.py',encoding='utf8').read().split("sc.world=D.worlds.new")[0];sys.argv=['x','--',W+'/shots','tex','truoc'];exec(src)
sc.world=D.worlds.new('w');sc.world.use_nodes=True;bg=sc.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.55,.6,.68,1);suns=[]
for r,e in(((50,0,35),1.2),):
    d=D.lights.new('l','SUN');d.energy=e;d.angle=.05;o=D.objects.new('l',d);o.rotation_euler=[math.radians(x) for x in r];sc.collection.objects.link(o);suns.append(d)
cam=D.objects.new('c',D.cameras.new('c'));sc.collection.objects.link(cam);sc.camera=cam;cam.data.type='ORTHO';sc.render.engine='BLENDER_EEVEE';sc.eevee.taa_render_samples=16;sc.render.image_settings.file_format='OPEN_EXR';sc.view_settings.view_transform='Raw';sc.render.resolution_x=sc.render.resolution_y=640
ob=[o for o in D.collections['LOW_v004_cuoi'].objects if o.type=='MESH'];V=[];F=[];own=[]
for o in ob:
    b=len(V);V+=[o.matrix_world@v.co for v in o.data.vertices]
    for p in o.data.polygons:F.append([b+i for i in p.vertices]);own.append(o.name)
T=BVHTree.FromPolygons(V,F);views=[]
def look(names,z):
    fs=[i for i,n in enumerate(own) if n in names];side=max((1,-1),key=lambda s:sum(1 for i in fs if s*sum(V[k].x for k in F[i])>0) + (s==-1)*.5);fs=[i for i in fs if side*sum(V[k].x for k in F[i])>0] or fs
    cs=[sum((V[k] for k in F[i]),Vector())/len(F[i]) for i in fs];best=None
    for az in range(0,360,20):
        for el in(-5,15,35,60):
            a,e=math.radians(az),math.radians(el);d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)));vis=[c for c in cs if T.ray_cast(c+d*1e-3,d)[0] is None]
            if best is None or len(vis)>best[0]:best=(len(vis),d,sum(vis,Vector())/max(1,len(vis)),az,el)
    print('GOC',names,best[0],len(cs),best[3:]);return best[1],best[2],z
views=[look(['giap_mu_ban_tay_00%d_low'%i for i in(1,2,3,4)],.26),look(['giap_mui_chan1_low'],.3),look(['phan_V_low'],.34),look(['vong_tay_da_low'],.2)]
def rd(tag):
    sc.render.filepath=W+'/shots/_'+tag+'.exr';bpy.ops.render.render(write_still=True);i=D.images.load(sc.render.filepath);i.colorspace_settings.name='Non-Color';a=np.empty(640*640*4,'f4');i.pixels.foreach_get(a);D.images.remove(i);return a.reshape(640,640,4)[::-1,:,:3].copy()
res=[]
def cams(v):
    d,p,z=v;cam.location=p+d*3;cam.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=z
A=[]
for v in views:
    cams(v);bg.inputs[1].default_value=0;suns[0].energy=1.2;s=rd('s');suns[0].energy=0;bg.inputs[1].default_value=1;w=rd('w');A.append([s,w])
bg.inputs[1].default_value=0
for m in D.materials:
    if m.name not in('ArmorUpper','ArmorLower','Cloth','PK','Head','Body','Eye'):continue
    t=m.node_tree;out=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL');sep=next(n for n in t.nodes if n.type=='SEPARATE_COLOR');e=t.nodes.new('ShaderNodeEmission');t.links.new(next(n for n in t.nodes if n.type=='TEX_IMAGE' and n.image.filepath.endswith('ORM.png')).outputs[0],e.inputs[0]);t.links.new(e.outputs[0],out.inputs[0])
hm.node_tree.nodes.clear();e=hm.node_tree.nodes.new('ShaderNodeEmission');o=hm.node_tree.nodes.new('ShaderNodeOutputMaterial');hm.node_tree.links.new(e.outputs[0],o.inputs[0])
for tag in('cu','moi'):
    if tag=='moi':
        for i in D.images:
            q=i.filepath.replace('\\','/')
            if q.endswith('ORM.png') and os.path.exists(q.replace('/Knight/','/ORM_ao_moi/')):i.filepath=q.replace('/Knight/','/ORM_ao_moi/');i.reload();print('DOI',i.filepath)
    for k,v in enumerate(views):cams(v);A[k].append(rd(tag)[:,:,0:1])
np.savez(W+'/shots/ao4.npz',**{'%d_%d'%(i,j):x for i,a in enumerate(A) for j,x in enumerate(a)});print('XONG')
