# Knight_Rig.blend + 3 LOD toc co trong so (SK_Hair*.fbx) + vat lieu toc cua Knight_Hair.blend -> Knight_v007.blend; mo lai kiem
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy, numpy as np
R=DVK+'/'; O=R+'models/nhan-vat/blender/Knight_v007.blend'; D=bpy.data.objects; arm=D['Armature']; ten0=set(b.name for b in arm.data.bones)
with bpy.data.libraries.load(R+'models/nhan-vat/blender/Knight_Hair.blend') as (f,t): t.objects=['hair_mesh']
goc=t.objects[0]; mat=goc.data.materials[0]; col=bpy.data.collections.new('A13_Toc'); bpy.context.scene.collection.children.link(col)
for i,s in enumerate(('','_LOD1','_LOD2')):
    a=set(D); bpy.ops.import_scene.fbx(filepath=R+'models/nhan-vat/fbx/Hair_xuong/SK_Hair%s.fbx'%s,ignore_leaf_bones=False,automatic_bone_orientation=False); moi=[o for o in D if o not in a]; m=next(o for o in moi if o.type=='MESH')
    W=m.matrix_world.copy(); me=m.data.copy(); me.transform(W); vg=[g.name for g in m.vertex_groups]; [D.remove(o) for o in moi]
    o=D.new('SK_Hair'+s,me); [o.vertex_groups.new(name=n) for n in vg]; col.objects.link(o); me.materials.clear(); me.materials.append(mat); o.modifiers.new('Armature','ARMATURE').object=arm; o.hide_render=i>0; o.hide_set(i>0)
D.remove(goc); bpy.ops.wm.save_as_mainfile(filepath=O,compress=True); bpy.ops.wm.open_mainfile(filepath=O); D=bpy.data.objects; arm=D['Armature']
for s in ('','_LOD1','_LOD2'):
    o=D['SK_Hair'+s]; me=o.data; g={x.index:x.name for x in o.vertex_groups}; w=[[(g[q.group],q.weight) for q in v.groups if q.weight>1e-4] for v in me.vertices]; dung=sorted({n for x in w for n,_ in x}); uv=np.array([l.uv[:] for l in me.uv_layers[0].data]); co=np.array([v.co for v in me.vertices])
    print('V007',o.name,'dinh',len(me.vertices),'tam giac',sum(len(p.vertices)-2 for p in me.polygons),'xuong',dung,'thieu xuong',[n for n in dung if n not in arm.data.bones],'dinh khong trong so',sum(not x for x in w),'tong lech max %.4f'%max(abs(sum(y for _,y in x)-1) for x in w),'head tb %.3f'%np.mean([dict(x).get('head',0) for x in w]),'uv',uv.min(0).round(3).tolist(),uv.max(0).round(3).tolist(),'z %.3f..%.3f'%(co[:,2].min(),co[:,2].max()),'vat lieu',me.materials[0].name)
print('V007 so xuong',len(arm.data.bones))
