# anh.py -- <anh ra> <thu muc pose> : chup chinh luoi trong FBX V3_tam_giac (dinh trung thu tu voi Knight_Rig)
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys,runpy,pickle,os,numpy as np
a=sys.argv[sys.argv.index('--')+1:]; sys.argv=['x','--','none']; g=runpy.run_path(DVK+'/models/nhan-vat/script/a09_test.py',run_name='lib'); new=g['new']; import bpy; D_=bpy.data.objects
G=g['shot'].__globals__; G['SWO']=g['setup'](); o0=set(D_); bpy.ops.import_scene.fbx(filepath=DVK+'/models/nhan-vat/fbx/V3_tam_giac/SK_NuHiepSi.fbx',ignore_leaf_bones=False,automatic_bone_orientation=False); n=[o for o in D_ if o not in o0]; m=next(o for o in n if o.type=='MESH')
col={x.name.split('.')[0]:tuple(x.diffuse_color) for x in new.sk.data.materials}; me=m.data.copy()
for i,x in enumerate(me.materials): y=x.copy(); y.diffuse_color=col[x.name.split('.')[0]]; me.materials[i]=y
for o in n: bpy.data.objects.remove(o)
o=bpy.data.objects.new('Fnew',me); bpy.context.scene.collection.objects.link(o); assert len(me.vertices)==len(new.co)
if me.has_custom_normals:                                                # phap tuyen tu nghi khong con dung khi doi dang: de Blender tinh lai
    bpy.context.view_layer.objects.active=o; bpy.ops.mesh.customdata_custom_splitnormals_clear()
CL=DVK+'/models/nhan-vat/fbx/Hair_xuong/Anim_v3/pkl/clip_AS_Idle.pkl'; _,D,P,_=pickle.load(open(CL,'rb'))
def pose(q): return (D[0],P[0]) if q=='cam_kiem' else pickle.load(open(a[1]+'/pose_%s.pkl'%q,'rb'))[-2:]
b=new.BI['Sword_R']; I=new.BI
def cen(q,n_): d,p=pose(q); return p[I[n_]]
J=[]
for q in ('nghi','cam_kiem','gio_tay','xoay_hong','buoc_dai','gap_khuyu','goi_cao','co_trai','co_phai'):
    for az,t in ((0,'truoc'),(90,'trai'),(180,'sau')): J.append((q,t,az,4,(0,.05,.95 if q!='gio_tay' else 1.12),2.15 if q not in ('gio_tay','buoc_dai') else 2.55,(560,680)))
    if q in ('cam_kiem','gap_khuyu'):
        for h in ('r','l'):
            c=cen(q,'middle_01_'+h); 
            for az,t in ((0,'a'),(90 if h=='l' else -90,'b'),(180,'c')): J.append((q,'tay_%s_%s'%(h,t),az,8,tuple(c),.30,(560,560)))
    if q=='gio_tay':
        c=cen(q,'upperarm_r')
        for az,t in ((0,'a'),(-60,'b'),(180,'c')): J.append((q,'vai_r_'+t,az,8,tuple(c),.6,(560,560)))
    if q in ('co_trai','co_phai'):
        c=cen(q,'neck')
        for az,t in ((0,'a'),(90,'b'),(180,'c')): J.append((q,'canco_'+t,az,8,tuple(c+np.array([0,0,.06])),.55,(560,560)))
    if q=='buoc_dai':
        c=cen(q,'pelvis')
        for az,t in ((20,'a'),(-70,'b'),(160,'c')): J.append((q,'hong_'+t,az,4,tuple(c+np.array([0,0,-.05])),.75,(560,560)))
last=None
for q,t,az,el,c,s,res in J:
    d,p=pose(q)
    if q!=last: o.data.vertices.foreach_set('co',new.skin(new.fk(d,p),np.arange(len(new.co))).ravel()); o.data.update(); last=q
    g['shot'](a[0]+'/%s_%s.png'%(q,t),'Fnew',az,el,c,s,res,(d[b]@new.R[b],p[b]) if q=='cam_kiem' else None)
print('XONG ANH')
