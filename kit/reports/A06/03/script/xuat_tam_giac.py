"""Knight_Rig.blend + tri_plan.npz -> SK_NuHiepSi.fbx tam giac hoa co dinh. Khong luu blend. -- <thu muc ra> (tu choi ghi de)"""
import bpy,bmesh,sys,os,json,numpy as np
from mathutils import Matrix
H=os.path.dirname(os.path.abspath(__file__))+'/';OUT=sys.argv[sys.argv.index('--')+1].rstrip('/\\')+'/';F=OUT+'SK_NuHiepSi.fbx';assert not os.path.exists(F),'da co, khong ghi de';os.makedirs(OUT,exist_ok=True)
D=bpy.data.objects;sc=bpy.context.scene;vl=bpy.context.view_layer;arm,sk=D['Armature'],D['SK_NuHiepSi'];arm.animation_data_clear()
for pb in arm.pose.bones:pb.matrix_basis.identity()
me=sk.data;P=np.load(H+'tri_plan.npz');tris,src,N=P['tris'],P['src'],P['n'];vi=np.array([l.vertex_index for l in me.loops]);ls=[p.loop_start for p in me.polygons];lt=[p.loop_total for p in me.polygons];assert len(N)==len(vi) and src.max()+1==len(ls)
TV=vi[tris];want={}
for t,p in zip(TV.tolist(),src.tolist()):want.setdefault(p,[]).append(t)
nl={(p,int(vi[l])):l for p in range(len(ls)) for l in range(ls[p],ls[p]+lt[p])}
S=Matrix.Scale(100,4);arm.data.transform(S);me.transform(S);sc.unit_settings.scale_length=.01
bm=bmesh.new();bm.from_mesh(me);bm.verts.ensure_lookup_table();bm.faces.ensure_lookup_table();L=bm.faces.layers.int.new('a06_src')
for f in bm.faces:f[L]=f.index
fs=list(bm.faces);co=0
for p,T in want.items():
    if len(T)==1:continue
    E={}
    for t in T:
        for i in range(3):e=frozenset((t[i],t[i-1]));E[e]=E.get(e,0)+1
    cur=[fs[p]]
    for e in [e for e,c in E.items() if c==2]:
        a,b=(bm.verts[i] for i in e);co+=bm.edges.get((a,b)) is not None
        f=next(f for f in cur if a in f.verts and b in f.verts);g,_=bmesh.utils.face_split(f,a,b);cur.append(g)
    assert len(cur)==len(T) and {frozenset(v.index for v in f.verts) for f in cur}=={frozenset(t) for t in T},p
bm.faces.sort(key=lambda f:f[L]);bm.faces.index_update();bm.to_mesh(me);bm.free()
at=me.attributes['a06_src'].data;fs_=[a.value for a in at];nn=[N[nl[(fs_[p.index],me.loops[l].vertex_index)]].tolist() for p in me.polygons for l in p.loop_indices];me.attributes.remove(me.attributes['a06_src']);
# vector tu do (Blender 5.x): khong qua ma hoa 16 bit theo cum mat muot
if 'custom_normal' in me.attributes:me.attributes.remove(me.attributes['custom_normal'])
a=me.attributes.new('custom_normal','FLOAT_VECTOR','CORNER');a.data.foreach_set('vector',np.array(nn,'f4').ravel());me.update()
got=np.array([c.vector[:] for c in me.corner_normals]);print('canh cheo trung canh co san',co,'mat',len(me.polygons),'tu giac',sum(p.loop_total!=3 for p in me.polygons),'lech phap tuyen sau dat',float(np.linalg.norm(got-np.array(nn),axis=1).max()))
for x in vl.objects:x.select_set(False)
for x in(arm,sk):x.hide_set(False);x.select_set(True)
vl.objects.active=arm;vl.update()
bpy.ops.export_scene.fbx(filepath=F,bake_anim=False,object_types={'ARMATURE','MESH'},use_selection=True,apply_unit_scale=True,apply_scale_options='FBX_SCALE_NONE',global_scale=1.0,axis_forward='-Z',axis_up='Y',mesh_smooth_type='FACE',add_leaf_bones=False,primary_bone_axis='Y',secondary_bone_axis='X',use_armature_deform_only=False,armature_nodetype='NULL')
print('XONG',F,os.path.getsize(F))
