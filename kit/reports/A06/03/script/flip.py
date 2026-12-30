import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,sys,re,numpy as np
from mathutils.bvhtree import BVHTree
s=open(DVK+'/kit/reports/A06/03/script/bake_ao.py',encoding='utf8').read();exec(re.search(r"H='E:.*?(?=\n)",s).group(0));exec(re.search(r"^HI=.*$",s,re.M).group(0));from mathutils import Matrix
TF=Matrix.Translation((-5e-5,.3062,.94973))@Matrix.Scale(10,4)
g=lambda c,k,w,t:(lambda a:(c.foreach_get(k,a),a.reshape(-1,w) if w>1 else a)[1])(np.empty(len(c)*w,t))
for n in list(HI)[:11]:
    lo=bpy.data.objects[n+'_low'];M=lo.matrix_world;b=set(bpy.data.objects);bpy.ops.import_scene.fbx(filepath=H+HI[n]);bpy.context.view_layer.update();hs=[o for o in set(bpy.data.objects)-b if o.type=='MESH']
    T=BVHTree.FromPolygons([M@v.co for v in lo.data.vertices],[p.vertices[:] for p in lo.data.polygons]);r=[]
    for h in hs:
        m=h.data;X=TF@h.matrix_world;P=g(m.polygons,'center',3,'f4');Q=g(m.polygons,'normal',3,'f4');K=g(m.corner_normals,'vector',3,'f4') if len(m.loops)<2e7 else None;ls=g(m.polygons,'loop_start',1,'i4');X3=np.array(X)[:3,:3];det=np.linalg.det(X3);i=np.random.default_rng(0).choice(len(P),min(4000,len(P)),False);a=[];c=[]
        from mathutils import Vector
        for j in i:
            q,nn,_,d=T.find_nearest(X@Vector(P[j]))
            if d<.003:a.append(np.dot(X3@Q[j],nn));c.append(np.dot(X3@K[ls[j]],nn))
        r.append((h.name,len(P),'det %+.0e'%det,'mat cung huong low %.1f%%'%(np.mean(np.array(a)>0)*100),'phap tuyen luu trong tep cung huong %.1f%%'%(np.mean(np.array(c)>0)*100)))
    print('LAT',n,r,flush=True)
    for h in hs:bpy.data.objects.remove(h)
