"""Vung nhin thay tu ngoai (36 goc) va AO chuan cua luoi cuoi (mat ngoai, mat trong). -- <thu muc ra> <nhin|ao|ao_trong>
nhin: nhin.npz, moi slot dem pixel man hinh roi vao tung o UV 2048, tach mat truoc / mat sau. ao: ao_ngoai_<slot>.npy, ao_trong_<slot>.npy (2048)"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,sys,math,os,time,numpy as np
from mathutils import Vector
OUT,VIEC=sys.argv[-2:];os.makedirs(OUT,exist_ok=True);N=2048;t0=time.time();bpy.ops.wm.read_factory_settings(use_empty=True);D=bpy.data;sc=bpy.context.scene
bpy.ops.import_scene.fbx(filepath=DVK+'/models/nhan-vat/fbx/V3/SK_NuHiepSi.fbx',ignore_leaf_bones=False);bpy.context.view_layer.update()
ob=[o for o in D.objects if o.type=='MESH'];print([(o.name,len(o.data.polygons),[s.material.name for s in o.material_slots]) for o in ob])
S=['ArmorUpper','ArmorLower','Cloth','PK','Head','Body','Eye'];sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.use_denoising=False;sc.world=D.worlds.new('w');MA={}
for o in ob:
    for s in o.material_slots:
        n=s.material.name.split('.')[0].replace('M_','')
        if n not in MA:
            m=D.materials.new('z_'+n);m.use_nodes=True;t=m.node_tree;t.nodes.clear();A=t.nodes.new;L=t.links.new;MA[n]=m;u=A('ShaderNodeUVMap');x=A('ShaderNodeSeparateXYZ');L(u.outputs[0],x.inputs[0]);g=A('ShaderNodeNewGeometry');h=A('ShaderNodeMath');h.operation='MULTIPLY_ADD';L(g.outputs['Backfacing'],h.inputs[0]);h.inputs[1].default_value=.5;h.inputs[2].default_value=S.index(n)+1
            c=A('ShaderNodeCombineXYZ');L(x.outputs[0],c.inputs[0]);L(x.outputs[1],c.inputs[1]);L(h.outputs[0],c.inputs[2]);e=A('ShaderNodeEmission');L(c.outputs[0],e.inputs[0]);q=A('ShaderNodeOutputMaterial');L(e.outputs[0],q.inputs[0])
        s.material=MA[n]
if VIEC=='nhin':
    sc.cycles.samples=1;sc.cycles.pixel_filter_type='BOX';sc.cycles.filter_width=.01;sc.render.resolution_x=sc.render.resolution_y=2000;sc.view_settings.view_transform='Raw';f=sc.render.image_settings;f.file_format='OPEN_EXR';f.color_depth='32';sc.world.use_nodes=True;sc.world.node_tree.nodes['Background'].inputs[1].default_value=0
    P=np.concatenate([np.array([o.matrix_world@Vector(c) for c in o.bound_box]) for o in ob]);ct=Vector((P.min(0)+P.max(0))/2);R=float(np.linalg.norm(P.max(0)-P.min(0)));cam=D.objects.new('c',D.cameras.new('c'));sc.collection.objects.link(cam);sc.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=R*.82
    V=np.zeros((7,2,N,N),'u2')
    for el in(-10,15,45):
        for az in range(0,360,30):
            a,b=math.radians(az),math.radians(el);d=Vector((math.sin(a)*math.cos(b),-math.cos(a)*math.cos(b),math.sin(b)));cam.location=ct+d*4;cam.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();sc.render.filepath=OUT+'/v.exr';bpy.ops.render.render(write_still=True)
            i=D.images.load(OUT+'/v.exr');i.colorspace_settings.name='Non-Color';p=np.empty(len(i.pixels),'f4');i.pixels.foreach_get(p);D.images.remove(i);p=p.reshape(-1,4)[:,:3];p=p[p[:,2]>.9];k=np.floor(p[:,2]+.01).astype(int)-1;sau=(p[:,2]-k-1>.25).astype(int);x=np.clip(p[:,0]*N,0,N-1).astype(int);y=np.clip((1-p[:,1])*N,0,N-1).astype(int);np.add.at(V,(k,sau,y,x),1)
    np.savez_compressed(OUT+'/nhin.npz',V=V);print('NHIN xong',int(V.sum()),round(time.time()-t0,1))
else:
    sc.world.light_settings.distance=2;sc.cycles.samples=64;IM={}
    for n,m in MA.items():
        i=D.images.new(n,N,N,float_buffer=True);x=m.node_tree.nodes.new('ShaderNodeTexImage');x.image=i;m.node_tree.nodes.active=x;IM[n]=i
    for h in(['trong'] if VIEC=='ao_trong' else ['ngoai']):
        for o in ob:
            if h=='trong':o.data.flip_normals()
        for i in IM.values():i.pixels.foreach_set(np.full(N*N*4,-1,'f4'))
        for o in ob:
            bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.bake(type='AO',margin=0,use_clear=False)
        for n,i in IM.items():p=np.empty(N*N*4,'f4');i.pixels.foreach_get(p);np.save(OUT+'/ao_%s_%s.npy'%(h,n),p.reshape(N,N,4)[::-1,:,0])
        print('AO',h,round(time.time()-t0,1),flush=True)
