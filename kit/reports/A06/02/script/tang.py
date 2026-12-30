import bpy,sys,glob,os,numpy as np,json
out=sys.argv[sys.argv.index('--')+1]
def g(c,k,w,t='f4'):
    a=np.empty(len(c)*w,t);c.foreach_get(k,a);return a.reshape(-1,w) if w>1 else a
R={}
def put(k,o):
    me=o.data
    if max(len(p.vertices) for p in me.polygons)>4:
        o=o.copy();o.data=me.copy();bpy.context.scene.collection.objects.link(o);o.modifiers.new('t','TRIANGULATE').keep_custom_normals=True;bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg);print('ngon ->tri',k)
    u=me.uv_layers.active.name;me.calc_tangents(uvmap=u);me.calc_loop_triangles();M=np.array(o.matrix_world);A=M[:3,:3];co=g(me.vertices,'co',3)@A.T+M[:3,3];s=np.sign(np.linalg.det(A));Rr=A/np.cbrt(abs(np.linalg.det(A)))
    x=dict(co=co,vi=g(me.loops,'vertex_index',1,'i4'),n=g(me.loops,'normal',3)@Rr.T,t=g(me.loops,'tangent',3)@Rr.T,s=g(me.loops,'bitangent_sign',1)*s,uv=g(me.uv_layers[u].data,'uv',2),tri=g(me.loop_triangles,'loops',3,'i4'),mi=g(me.loop_triangles,'material_index',1,'i4'),mats=np.array([m.name for m in me.materials]))
    for a,b in x.items():R[k+'|'+a]=b
for o in list(bpy.data.collections['LOW_v004_cuoi'].objects):put('N:'+o.name,o)
for f in sorted(glob.glob('E:/Model/Ghostblade fix new/02_GEO/Bake/Low/*.fbx')):
    b=set(bpy.data.objects);bpy.ops.import_scene.fbx(filepath=f);bpy.context.view_layer.update()
    for o in sorted(set(bpy.data.objects)-b,key=lambda o:o.name):
        if o.type=='MESH' and o.data.uv_layers.active:put('B:'+os.path.basename(f)+'/'+o.name,o);print('LOW',os.path.basename(f),o.name,len(o.data.vertices),[round(v,3) for v in o.dimensions])
np.savez(out,**R);print('OK')
