"""nhap lai FBX moi va ban V3 dang dung, so tung thu; thu clip. -- <moi.fbx> <cu.fbx> <thu muc clip> <ra.json> <ra.npz>"""
import bpy,sys,json,collections,numpy as np
A,B,AN,OJ,OZ=sys.argv[sys.argv.index('--')+1:];bpy.ops.wm.read_factory_settings(use_empty=True);D=bpy.data.objects
def imp(p):
    o=set(D);bpy.ops.import_scene.fbx(filepath=p,ignore_leaf_bones=False,automatic_bone_orientation=False);n=[x for x in D if x not in o];return next(x for x in n if x.type=='ARMATURE'),next((x for x in n if x.type=='MESH'),None)
aN,mN=imp(A);aO,mO=imp(B);bpy.context.view_layer.update()
def g(c,k,w,t='f8'):
    a=np.empty(len(c)*w,t);c.foreach_get(k,a);return a.reshape(-1,w) if w>1 else a
def d(o):
    m=o.data;return dict(co=g(m.vertices,'co',3),vi=g(m.loops,'vertex_index',1,'i4'),ls=g(m.polygons,'loop_start',1,'i4'),lt=g(m.polygons,'loop_total',1,'i4'),mi=g(m.polygons,'material_index',1,'i4'),n=g(m.corner_normals,'vector',3),uv=g(m.uv_layers[0].data,'uv',2))
x,y=d(mN),d(mO);gn=lambda o:{v.index:v.name for v in o.vertex_groups}
def W(o):
    G=gn(o);return [{G[q.group]:q.weight for q in v.groups if q.weight>0} for v in o.data.vertices]
wx,wy=W(mN),W(mO);r={};nmm=lambda o:[m.name.split('.')[0] for m in o.data.materials]
r['slot_moi'],r['slot_cu']=nmm(mN),nmm(mO);r['tam_giac_moi']=len(x['lt']);r['tam_giac_cu']=int((y['lt']-2).sum());r['tu_giac_con']=int((x['lt']!=3).sum())
r['tam_giac_slot_moi']={n:int((x['mi']==i).sum()) for i,n in enumerate(r['slot_moi'])};r['tam_giac_slot_cu']={n:int((y['lt'][y['mi']==i]-2).sum()) for i,n in enumerate(r['slot_cu'])}
r['dinh']=[len(x['co']),len(y['co'])];r['lech_dinh_max_cm']=float(np.linalg.norm(x['co']-y['co'],axis=1).max());r['lech_trong_so_max']=float(max(max(abs(p.get(k,0)-q.get(k,0)) for k in set(p)|set(q)) for p,q in zip(wx,wy)));r['max_anh_huong']=[max(map(len,wx)),max(map(len,wy))]
r['bounds_moi']=[x['co'].min(0).tolist(),x['co'].max(0).tolist()];r['bounds_cu']=[y['co'].min(0).tolist(),y['co'].max(0).tolist()]
bx,by=aN.data.bones,aO.data.bones;r['so_xuong']=[len(bx),len(by)];r['ten_va_thu_tu_xuong_giong']=[b.name for b in bx]==[b.name for b in by];r['cha_giong']=all((b.parent.name if b.parent else None)==(by[b.name].parent.name if by[b.name].parent else None) for b in bx)
r['bind_pose_lech_max']=float(max(np.abs(np.array(b.matrix_local)-np.array(by[b.name].matrix_local)).max() for b in bx));r['nut_scale']=[list(aN.scale),list(aO.scale),list(mN.scale),list(mO.scale)]
# UV + phap tuyen: tung goc (dinh, mat cu chua no)
key=collections.defaultdict(list)
for f in range(len(y['lt'])):
    s=y['ls'][f]
    for l in range(s,s+y['lt'][f]):key[int(y['vi'][l])].append(l)
du=0;dn=[];bad=0;v2f=collections.defaultdict(set);yv=[set(y['vi'][s:s+t].tolist()) for s,t in zip(y['ls'],y['lt'])]
for f,s in enumerate(yv):
    for v in s:v2f[v].add(f)
par=np.empty(len(x['lt']),'i4');lo=np.empty(len(x['vi']),'i4')
for f in range(len(x['lt'])):
    s=x['ls'][f];vs=x['vi'][s:s+3].tolist();c=v2f[vs[0]]&v2f[vs[1]]&v2f[vs[2]]
    c=[q for q in c if y['mi'][q]==x['mi'][f]]
    if len(c)!=1:
        bad+=1
        if not c:continue
    q=min(c);par[f]=q;L={int(y['vi'][l]):l for l in range(y['ls'][q],y['ls'][q]+y['lt'][q])}
    for i in range(3):lo[s+i]=L[vs[i]]
r['tam_giac_khong_ro_mat_goc']=bad;r['lech_UV_max']=float(np.abs(x['uv']-y['uv'][lo]).max());e=np.linalg.norm(x['n']-y['n'][lo],axis=1);cl=np.repeat(x['mi'],3)==r['slot_moi'].index('M_Cloth' if 'M_Cloth' in r['slot_moi'] else 'Cloth');r['phap_tuyen_lech_max_ngoai_Cloth']=float(e[~cl].max());r['goc_doi_phap_tuyen_trong_Cloth']=int((e[cl]>.02).sum())
# chieu mat: khong tam giac nao lat so voi mat goc
nx=np.cross(x['co'][x['vi'][1::3]]-x['co'][x['vi'][0::3]],x['co'][x['vi'][2::3]]-x['co'][x['vi'][0::3]]);nm=x['n'].reshape(-1,3,3).sum(1);r['tam_giac_nguoc_phap_tuyen']=int(((nx*nm).sum(1)<-1e-9).sum())
E=collections.Counter(tuple(sorted((int(a),int(b)))) for t in x['vi'].reshape(-1,3) for a,b in((t[0],t[1]),(t[1],t[2]),(t[2],t[0])));r['canh_hon_2_mat']=sum(c>2 for c in E.values())
# clip
sc=bpy.context.scene;clip={};dg=lambda:bpy.context.evaluated_depsgraph_get()
def ev(o):
    e=o.evaluated_get(dg());m=e.to_mesh();c=g(m.vertices,'co',3);e.to_mesh_clear();return c
for c in('AS_Idle','AS_Run','AS_Slash','AS_Jump','AS_Combo3'):
    a,_=imp(AN.rstrip('/')+'/'+c+'.fbx');act=a.animation_data.action
    for t in(aN,aO):
        t.animation_data_create();t.animation_data.action=act
        if act.slots:t.animation_data.action_slot=act.slots[0]
    fr=[int(act.frame_range[0]+(act.frame_range[1]-act.frame_range[0])*k) for k in(.1,.35,.6,.85)];m=[];mv=0
    for f in fr:sc.frame_set(f);p,q=ev(mN),ev(mO);m.append(float(np.linalg.norm(p-q,axis=1).max()));mv=max(mv,float(np.linalg.norm(p-x['co'],axis=1).max()))
    clip[c]=dict(khung=fr,lech_dinh_max_cm=max(m),di_chuyen_max_cm=mv,xuong_clip=len(a.data.bones),ten_xuong_khop=[b.name for b in a.data.bones]==[b.name for b in bx])
r['clip']=clip;json.dump(r,open(OJ,'w',encoding='utf8'),indent=1,ensure_ascii=False);print('KIEM',json.dumps(r,ensure_ascii=False));np.savez(OZ,**x)
