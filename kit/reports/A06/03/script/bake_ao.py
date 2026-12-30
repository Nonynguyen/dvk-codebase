"""AO: high cua tung mesh -> UV luoi cuoi; ca nhan vat (luoi cuoi) lam vat che. blend = Knight_v004_cuoi.blend, khong luu.
-- <thu muc ra> <mesh,mesh,...>; ra <mesh>.npy (N,N) AO, nan = tia khong trung high"""
import bpy,bmesh,sys,time,numpy as np,os
from mathutils import Matrix
OUT,names=sys.argv[-2:];os.makedirs(OUT,exist_ok=True);t0=time.time();N=2048;H='E:/Model/Ghostblade fix new/02_GEO/Bake/High/';U='Armor/armor upper/';L='Armor/armor downper/'
HI={**{'giap_mu_ban_tay_00%d'%i:U+'giap mu ban tay 00%d high.fbx'%i for i in(1,2,3,4)},'giap_mui_chan1':L+'giap mui chan.fbx','phan_V':L+'phan V.fbx','vong_tay_da':'PK/vong tay da.fbx','finger_armor_02':U+'finger_armor_02 high.fbx','finger_armor_03':U+'finger_armor_03 high.fbx','giap_co_chan':L+'giap co chan.fbx','than_cao_got':L+'phan cao got.fbx','giap_canh_tay_01':U+'giap canh tay 01 high.fbx','giap_gang_tay':U+'giap gang tay high.fbx'}
LAT={'giap_mu_ban_tay_001','giap_mu_ban_tay_002','giap_mu_ban_tay_003','giap_mu_ban_tay_004','giap_mui_chan1','phan_V','vong_tay_da'}  # high co mat quay vao trong: lat trong bo nho
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=128;sc.cycles.use_denoising=False;sc.world=sc.world or bpy.data.worlds.new('w');sc.world.light_settings.distance=2
TF=Matrix.Translation((-5e-5,.3062,.94973))@Matrix.Scale(10,4);em=bpy.data.materials.new('em');em.use_nodes=True;t=em.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeEmission');o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(e.outputs[0],o.inputs[0])
for o in bpy.data.objects:o.hide_render=o.type!='MESH' or o.name not in bpy.data.collections['LOW_v004_cuoi'].objects
for n in names.split(','):
    lo=bpy.data.objects[n+'_low'];b=set(bpy.data.objects);bpy.ops.import_scene.fbx(filepath=H+HI[n]);bpy.context.view_layer.update();hs=[o for o in set(bpy.data.objects)-b if o.type=='MESH']
    for h in hs:
        M=TF@h.matrix_world;h.parent=None;h.matrix_world=M;(h.data.flip_normals() if n in LAT else None);h.data.materials.clear();h.data.materials.append(em)
    bm=bmesh.new();bm.from_mesh(lo.data);bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)==4],quad_method='SHORT_EDGE');bm.to_mesh(lo.data);bm.free()
    im=bpy.data.images.new(n,N,N,float_buffer=True);m=bpy.data.materials.new('t');m.use_nodes=True;x=m.node_tree.nodes.new('ShaderNodeTexImage');x.image=im;m.node_tree.nodes.active=x;lo.data.materials.clear();lo.data.materials.append(m)
    for p in lo.data.polygons:p.material_index=0
    bpy.ops.object.select_all(action='DESELECT')
    for h in hs:h.select_set(True)
    lo.hide_set(False);lo.select_set(True);bpy.context.view_layer.objects.active=lo;R={}
    for ty in('EMIT','AO'):
        px=np.full(N*N*4,-1,'f4');im.pixels.foreach_set(px);sc.cycles.samples=1 if ty=='EMIT' else 512
        bpy.ops.object.bake(type=ty,margin=0,use_clear=False,use_selected_to_active=True,cage_extrusion=.004,max_ray_distance=.012);im.pixels.foreach_get(px);R[ty]=px.reshape(N,N,4)[::-1,:,0].copy()
    a=R['AO'];cov=R['EMIT']>=0;hit=R['EMIT']>.5;a=np.where(hit,a,np.nan);np.savez_compressed(OUT+'/'+n+'.npz',ao=a.astype('f4'),cov=cov)
    print('AO',n,'phu',int(cov.sum()),'truot %.2f%%'%((cov&~hit).sum()/cov.sum()*100),'tb %.3f'%np.nanmean(a),round(time.time()-t0,1),flush=True)
    for h in hs:bpy.data.objects.remove(h)
