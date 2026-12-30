"""dump lưới -> npz. args: out.npz mode"""
import bpy,sys,json,numpy as np
out,mode=sys.argv[sys.argv.index('--')+1:][:2]
def g(c,k,w,t='f8'):
    a=np.empty(len(c)*w,t);c.foreach_get(k,a);return a.reshape(-1,w) if w>1 else a
def d(me,M=None):
    me.calc_loop_triangles();co=g(me.vertices,'co',3)
    if M is not None:M=np.array(M);co=co@M[:3,:3].T+M[:3,3]
    r=dict(co=co,vi=g(me.loops,'vertex_index',1,'i4'),ls=g(me.polygons,'loop_start',1,'i4'),lt=g(me.polygons,'loop_total',1,'i4'),mi=g(me.polygons,'material_index',1,'i4'),tri=g(me.loop_triangles,'loops',3,'i4'),tp=g(me.loop_triangles,'polygon_index',1,'i4'),n=g(me.corner_normals,'vector',3))
    if len(me.uv_layers):r['uv']=g(me.uv_layers.active.data,'uv',2)
    r['mats']=np.array([m.name if m else '' for m in me.materials]);r['uvn']=np.array([l.name for l in me.uv_layers]);return r
R={}
def put(k,x):
    for a,b in x.items():R[k+'|'+a]=b
bpy.context.view_layer.update()
if mode=='rig':
    sc=bpy.context.scene;sk=bpy.data.objects['SK_NuHiepSi'];x=d(sk.data);x['part']=g(sk.data.attributes['part'].data,'value',1,'i4');put('SK',x);R['part_names']=np.array(list(sc['part_names']));R['shift']=np.array(list(sc['shift']))
    print('SK matrix',sk.matrix_world,'mods',[m.type for m in sk.modifiers],'cols',[(c.name,len(c.objects)) for c in bpy.data.collections])
    for o in bpy.data.collections['PARTS'].objects:put('P:'+o.name,d(o.data,o.matrix_world))
    for m in bpy.data.meshes:
        if m.name.endswith('_goc') or m.name in('khan_cu','body_tho'):put('M:'+m.name,d(m))
    print('MESHES',[(m.name,len(m.vertices),m.users) for m in bpy.data.meshes])
elif mode=='v004':
    for o in bpy.data.collections['LOW_v004'].objects:put('V:'+o.name,d(o.data,o.matrix_world))
    print('COLS',[(c.name,len(c.all_objects)) for c in bpy.data.collections])
elif mode=='fbx':
    f=sys.argv[-1];bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.fbx(filepath=f);bpy.context.view_layer.update()
    for o in bpy.data.objects:
        if o.type=='MESH':
            put('F',d(o.data,o.matrix_world));print('FBX',o.name,len(o.data.vertices),[m.name for m in o.data.materials])
np.savez(out,**R);print('OK',len(R))
