import bpy,glob,os,collections,sys,numpy as np
R={}
for f in sorted(glob.glob('E:/Model/Ghostblade fix new/02_GEO/Bake/Low/*.fbx')):
    b=set(bpy.data.objects);bpy.ops.import_scene.fbx(filepath=f);bpy.context.view_layer.update()
    for o in sorted(set(bpy.data.objects)-b,key=lambda o:o.name):
        if o.type!='MESH':continue
        me=o.data;print('LF',os.path.basename(f),o.name,dict(collections.Counter(len(p.vertices) for p in me.polygons)))
        k='B:'+os.path.basename(f)+'/'+o.name;n=len(me.loops)
        def g(c,a,w,t='f4'):
            x=np.empty(len(c)*w,t);c.foreach_get(a,x);return x.reshape(-1,w) if w>1 else x
        A=np.array(o.matrix_world);M=A[:3,:3];Rr=M/np.cbrt(abs(np.linalg.det(M)))
        R[k+'|co']=g(me.vertices,'co',3)@M.T+A[:3,3];R[k+'|vi']=g(me.loops,'vertex_index',1,'i4');R[k+'|ls']=g(me.polygons,'loop_start',1,'i4');R[k+'|lt']=g(me.polygons,'loop_total',1,'i4');R[k+'|n']=g(me.corner_normals,'vector',3)@Rr.T
        if me.uv_layers.active:R[k+'|uv']=g(me.uv_layers.active.data,'uv',2)
        me.calc_loop_triangles();R[k+'|tri']=g(me.loop_triangles,'loops',3,'i4');R[k+'|tp']=g(me.loop_triangles,'polygon_index',1,'i4')
np.savez(sys.argv[-1],**R)
