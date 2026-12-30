# toc co xuong (SK_Hair.fbx) o tu the quay co trai, phai, ngua, cui: do lun vao giap co / vai / xich va chup
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys,runpy,pickle,numpy as np,bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector as V
a=sys.argv[sys.argv.index('--')+1:]; sys.argv=['x','--','none']; g=runpy.run_path(DVK+'/models/nhan-vat/script/a09_test.py',run_name='lib'); new,S,E3,AZ=g['new'],g['S'],g['E3'],g['AZ']; G=g['shot'].__globals__; G['SWO']=g['setup'](); D_=bpy.data.objects
o0=set(D_); bpy.ops.import_scene.fbx(filepath=DVK+'/models/nhan-vat/fbx/Hair_xuong/SK_Hair.fbx',ignore_leaf_bones=False,automatic_bone_orientation=False); m=next(o for o in D_ if o not in o0 and o.type=='MESH'); W=np.array(m.matrix_world); me=m.data.copy(); co=np.array([v.co[:] for v in me.vertices])@W[:3,:3].T+W[:3,3]; gn={x.index:new.BI[x.name] for x in m.vertex_groups}; n=len(co); wi=np.zeros((n,4),int); wv=np.zeros((n,4))
for v in me.vertices:
    for k,q in enumerate(sorted(v.groups,key=lambda q:-q.weight)[:4]): wi[v.index,k]=gn[q.group]; wv[v.index,k]=q.weight
[bpy.data.objects.remove(o) for o in [o for o in D_ if o not in o0]]
for i,x in enumerate(me.materials): y=bpy.data.materials.new('toc'); y.diffuse_color=(.55,.58,.64,1); me.materials[i]=y
o=D_.new('TOC',me); bpy.context.scene.collection.objects.link(o)
if me.has_custom_normals: bpy.context.view_layer.objects.active=o; bpy.ops.mesh.customdata_custom_splitnormals_clear()
def co_(e1,e2):
    def f(P): P.trunk(E3(),E3(),E3(2),E3(2),e1,e2,(0,0,-.004)); g['feet'](P,(.16,.055,AZ,0,0,0),(.16,.055,AZ,0,0,0)); g['down'](P)
    return f
PS=dict(nghi=co_(E3(),E3()),trai=co_(E3(4,0,28),E3(4,0,45)),phai=co_(E3(4,0,-28),E3(4,0,-45)),ngua=co_(E3(-12),E3(-22)),cui=co_(E3(14),E3(24)))
SOLID=['vong_co.001','giap_ba_vai','giap_body','giap_canh_chim_01']; ids,F=new.sub(SOLID); bi,bF=new.sub(['body_low1'])
def lun(Q,ids,F,A):
    q=new.skin(A,ids); t=BVHTree.FromPolygons(q.tolist(),F); d=np.zeros(len(Q))
    for i,p in enumerate(Q):
        x=t.find_nearest(V(p),.03)
        if x[0] is not None: d[i]=-(V(p)-x[0]).dot(x[1])
    return d
base=None
for n_,f in PS.items():
    D3,P3=g['pose_v3'](f); Dn,Pn,_=S.simulate(new,*g['to_new'](*g['ramp'](D3,P3)),False,0,False); A=new.fk(Dn[-1],Pn[-1]); Q=np.einsum('vk,vkij,vj->vi',wv,A[wi],np.c_[co,np.ones(n)]); g_=lun(Q,ids,F,A); b=lun(Q,bi,bF,A)
    if base is None: base=(g_,b)
    print('CO',n_,'giap co/vai: dinh lun >2mm %d, sau nhat %.1f mm'%((g_>.002).sum(),g_.max()*1000),'| da, tang so voi nghi: dinh >2mm %d, max %.1f mm'%(((b-np.maximum(base[1],0))>.002).sum(),(b-np.maximum(base[1],0)).max()*1000))
    g['freeze'](new,Dn[-1],Pn[-1],'Fnew'); o.data.vertices.foreach_set('co',Q.ravel()); o.data.update(); c=Pn[-1][new.BI['neck']]
    for az in (30,-30,180): g['shot'](a[0]+'/co_%s_%d.png'%(n_,az),'Fnew',az,6,(c[0],c[1],c[2]+.09),.5,(480,480))
