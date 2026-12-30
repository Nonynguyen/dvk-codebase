"""Xuat clip cam giao cho Unreal: blender -b <Source/x.blend> -P u1_xuat.py -- Danh|DiChay|Ne|Nghi
Khong luu blend. Clip dung tai cho; quang di (truoc, phai; cm; 60 khung/giay) ghi vao anims/giao/fbx/<nhom>.json. Giao ghi vao xuong Sword_R."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,sys,json,math,numpy as np
from mathutils import Matrix as Mx,Vector as V
NH=sys.argv[sys.argv.index('--')+1]; OUT=DVK+'/anims/giao/fbx/'
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; gi=bpy.data.objects['SM_GiaoVong']; PB=arm.pose.bones; TEN=[b.name for b in PB]
for o in list(bpy.data.objects):
    if o not in(arm,gi): bpy.data.objects.remove(o)
arm.data.pose_position='POSE'; gi.hide_viewport=False
REST={b.name:b.matrix_local.copy() for b in arm.data.bones}; cha={b.name:b.parent.name if b.parent else None for b in arm.data.bones}
SREL=REST[cha['Sword_R']].inverted()@REST['Sword_R']
def lay(ten,a=0,b=None):                                         # -> danh sach khung: {xuong:(loc,quat)}, pelvis xy, mui giao
    A=bpy.data.actions[ten]; G=bpy.data.actions['Giao_'+ten]; arm.animation_data.action=A; arm.animation_data.action_slot=A.slots[0]; gi.animation_data.action=G; gi.animation_data.action_slot=G.slots[0]
    b=int(A.frame_range[1]) if b is None else b; R=[]
    for f in range(a,b+1):
        sc.frame_set(f); K={}
        for n in TEN: l,q,_=PB[n].matrix_basis.decompose(); K[n]=[l,q]
        g=gi.matrix_world.copy(); bs=(PB[cha['Sword_R']].matrix@SREL).inverted()@g; l,q,_=bs.decompose(); K['Sword_R']=[l,q]
        R.append(dict(K=K,p=PB['pelvis'].matrix.copy(),mui=(g@V((0,0,1.0016))),duoi=(g@V((0,0,-1.8485))),chan={s:(PB['ball_'+s].matrix.translation.copy()) for s in 'lr'}))
    return R
def gauss(P,s):
    r=int(3*s); w=np.exp(-.5*(np.arange(-r,r+1)/s)**2); w/=w.sum(); return np.stack([np.convolve(np.pad(P[:,i],r,'edge'),w,'valid') for i in range(2)],1)
sm=lambda x:(lambda u:u*u*(3-2*u))(np.clip(x,0,1))
def du(P,s=5.,n=12):                                             # phan du giu lai trong clip; 0 o hai dau
    m=len(P); t=np.arange(m); return (P-gauss(P,s))*(sm(t/n)*sm((m-1-t)/n))[:,None]
xy=lambda R:np.array([r['p'].translation[:2] for r in R])
INFO={}
def ghi(ten,R,res=None,xoay=0,**kw):
    m=len(R); P=xy(R)
    if res is None: duong=np.zeros((m,2))
    else: duong=P-res; duong=duong-duong[0]*0
    goc=duong[0].copy(); act=bpy.data.actions.new(ten); arm.animation_data.action=act
    X={n:np.zeros((m,7)) for n in TEN}; IR=REST['pelvis'].inverted(); Z=Mx.Rotation(math.radians(xoay),4,'Z')
    for i,r in enumerate(R):
        for n in TEN:
            l,q=r['K'][n]
            if n=='pelvis':
                M=r['p'].copy(); M.translation.x-=duong[i][0]; M.translation.y-=duong[i][1]; M=Z@M; l,q,_=(IR@M).decompose()      # cha la root, dung yen o goc
            v=[*(x*100 for x in l),*q]
            if i and sum(a*b for a,b in zip(v[3:],X[n][i-1][3:]))<0: v[3:]=[-a for a in v[3:]]
            X[n][i]=v
    for n in TEN:
        PB[n].rotation_mode='QUATERNION'
        for k,(dp,c) in enumerate([('location',j) for j in range(3)]+[('rotation_quaternion',j) for j in range(4)]):
            fc=act.fcurve_ensure_for_datablock(arm,f'pose.bones["{n}"].{dp}',index=c); fc.keyframe_points.add(m); co=np.zeros(m*2); co[::2]=np.arange(m); co[1::2]=X[n][:,k]; fc.keyframe_points.foreach_set('co',co)
            for kp in fc.keyframe_points: kp.interpolation='LINEAR'
            fc.update()
    D=duong-goc; T=np.array([r['mui'] for r in R]); T2=np.array([r['duoi'] for r in R]); tv=np.linalg.norm(np.diff(T,axis=0),axis=1)*60
    INFO[ten]=dict(khung=m-1,dai=(m-1)/60,duong=[[round(float(-y*100),2),round(float(-x*100),2)] for x,y in D] if res is not None else [],mui_nhanh=int(tv.argmax()),mui_v=round(float(tv.max()),1),**kw)
    XU.append((ten,m-1)); print('CLIP',ten,m-1,'khung, di',INFO[ten]['duong'][-1] if res is not None else '-','mui nhanh nhat khung',int(tv.argmax()),round(float(tv.max()),1),'m/s; top',[int(i) for i in np.argsort(-tv)[:6]])
XU=[]
if NH=='Danh':
    DS=['Danh1','Danh2','Danh3','Danh4','Thu']; C=[]; moc=[]
    for d in DS: L=lay(d); moc.append(len(C)-(1 if C else 0)); C+=L if not C else L[1:]
    res=du(xy(C)); print('CLIP moc',moc,len(C))
    for i in range(3):
        a,b=moc[i],moc[i+1]; Ve=lay(f'Ve{i+1}'); n=len(Ve)-1; r=np.concatenate([res[a:b+1],[res[b]*(1-sm(k/n)) for k in range(1,n+1)]]); ghi(f'AS_G_Danh{i+1}',C[a:b+1]+Ve[1:],r,noi=b-a)
    Va=lay('Vao4'); n=len(Va)-1; a=moc[3]; r=np.concatenate([[res[a]*sm(k/n) for k in range(n)],res[a:]]); ghi('AS_G_Danh4',Va[:-1]+C[a:],r,vao=n,noi=n+82)
    G0=C[0]; I=[]                                                # the thu: tho nhe
    for f in range(241):
        s=math.sin(2*math.pi*f/240); s2=math.sin(2*math.pi*f/240-.7); K={n:[l.copy(),q.copy()] for n,(l,q) in G0['K'].items()}
        for b,g in(('spine_01',.35*s),('spine_02',.5*s),('chest',.7*s2),('neck',-.6*s2)):
            ax=(REST[b].to_3x3().inverted()@V((1,0,0))); K[b][1]=K[b][1]@Mx.Rotation(math.radians(g),4,ax).to_quaternion()
        for sg in 'lr': ax=(REST['clavicle_'+sg].to_3x3().inverted()@V((0,1,0))); 
        I.append(dict(G0,K=K))
    ghi('AS_G_Idle',I,None,lap=1)
elif NH=='DiChay':
    for a,b in(('Di_lap','AS_G_Walk'),('Chay_lap','AS_G_Run')):
        R=lay(a); fy={s:np.array([r['chan'][s].y for r in R]) for s in 'lr'}; z={s:np.array([r['chan'][s].z for r in R]) for s in 'lr'}
        k=int((fy['l'][:-1]).argmin()); m=len(R)-1; R=[R[(k+i)%m] for i in range(m)]; R.append(R[0]); print('CLIP',a,'chan trai dat truoc nhat o khung',k,'phai',int(fy['r'][:-1].argmin()),'cao mui',round(z['l'].min(),3)); ghi(b,R,None,lap=1)      # pha 0 = chan trai buoc toi
elif NH=='Ne':
    for d,b in(('toi','F'),('phai','R'),('lui','B'),('trai','L')): R=lay('Ne_'+d); ghi('AS_G_Ne_'+b,R,du(xy(R)))
else:
    for a in('vao','lap','ra'): ghi('AS_G_Nghi_'+a,lay('Nghi_'+a),None,xoay=-40)
# ---- xuat FBX, don vi cm
bpy.data.objects.remove(gi); arm.data.transform(Mx.Scale(100,4)); sc.unit_settings.scale_length=.01; sc.render.fps=60; sc.render.fps_base=1
bpy.context.view_layer.update()
for o in bpy.data.objects: o.select_set(False)
arm.hide_set(False); arm.hide_viewport=False; arm.select_set(True); bpy.context.view_layer.objects.active=arm
for t,n in XU:
    a=bpy.data.actions[t]; arm.animation_data.action=a; arm.animation_data.action_slot=a.slots[0]; sc.frame_start,sc.frame_end=0,n; sc.frame_set(0)
    bpy.ops.export_scene.fbx(filepath=OUT+t+'.fbx',object_types={'ARMATURE'},use_selection=True,apply_unit_scale=True,apply_scale_options='FBX_SCALE_NONE',global_scale=1.0,axis_forward='-Z',axis_up='Y',add_leaf_bones=False,primary_bone_axis='Y',secondary_bone_axis='X',use_armature_deform_only=False,armature_nodetype='NULL',bake_anim=True,bake_anim_use_all_actions=False,bake_anim_use_nla_strips=False,bake_anim_use_all_bones=True,bake_anim_force_startend_keying=True,bake_anim_step=1,bake_anim_simplify_factor=0)
json.dump(INFO,open(OUT+NH+'.json','w'),indent=0); print('CLIP XONG',NH)
