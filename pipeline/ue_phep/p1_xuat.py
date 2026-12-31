"""Xuat clip mode phep: blender -b <canh.blend> -P p1_xuat.py -- <ten clip> <khung dau> <so khung> [chay|mot]   (mot: chieu danh mot lan, khong khep vong)
Lay vong lap dung tai cho, 60 khung/giay, khep vong bang tron 5 khung cuoi. Canh goc 30 khung/giay, 142 xuong nhu trong game."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,sys,json,numpy as np
from mathutils import Matrix as Mx
ar=sys.argv[sys.argv.index('--')+1:]; TEN,A0,DAI,CHAY=ar[0],float(ar[1]),float(ar[2]),'chay' in ar; MOT='mot' in ar; OUT=DVK+'/anims/phep/fbx/'
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; PB=arm.pose.bones; TB=[b.name for b in PB]; IR=arm.data.bones['pelvis'].matrix_local.inverted()
def lay(f):
    sc.frame_set(int(f//1),subframe=f%1); return {n:PB[n].matrix_basis.decompose()[:2] for n in TB},PB['pelvis'].matrix.copy(),{s:PB['ball_'+s].matrix.translation.copy() for s in 'lr'}
if CHAY:                                                                 # tim diem noi khop nhat quanh khung cho san
    D=lambda a,m:sum(lay(a)[0][n][1].rotation_difference(lay(a+m)[0][n][1]).angle for n in('thigh_l','thigh_r','calf_l','calf_r','foot_l','foot_r'))
    L=[(D(A0,m/2),m/2) for m in range(int(DAI*2)-8,int(DAI*2)+9)]; print('PHEP do lech chu ky',[(m,round(d,2)) for d,m in L]); DAI=min(L)[1]
    y=[lay(A0+i/2)[2]['l'].y-lay(A0+i/2)[1].translation.y for i in range(int(DAI*2))]; A0+=int(np.argmin(y))/2            # pha 0: chan trai buoc toi (truoc = -Y)
m=int(round(DAI*2)); R=[lay(A0+i/2) for i in range(m+1)]; T=5; Tr=[lay(A0-(T*2-i)/2) for i in range(T*2+1)]
di=(R[m][1].translation-R[0][1].translation) if CHAY else R[0][1].translation*0; di.z=0; goc=R[0][1].translation.copy(); goc.z=0
if not CHAY: goc*=0
X={n:np.zeros((m+1,7)) for n in TB}
def khung(r,t):
    K,p,_=r; K=dict(K); M=p.copy(); M.translation-=goc+di*t; l,q,_=(IR@M).decompose(); K['pelvis']=(l,q); return K
for i in range(m+1):
    K=khung(R[i],i/m); j=i-(m-T*2); w=0
    if j>0 and not MOT: w=j/(T*2); w=w*w*(3-2*w); K2=khung(Tr[j],(i-m)/m)
    for n in TB:
        l,q=K[n]
        if w: l,q=l.lerp(K2[n][0],w),q.slerp(K2[n][1],w)
        v=[*l,*q]
        if i and np.dot(v[3:],X[n][i-1][3:])<0: v[3:]=[-a for a in v[3:]]
        X[n][i]=v
khep=max(float(np.degrees(2*np.arccos(min(1,abs(np.dot(X[n][0][3:],X[n][m][3:])))))) for n in TB); act=bpy.data.actions.new(TEN); arm.animation_data.action=act
for n in TB:
    PB[n].rotation_mode='QUATERNION'
    for k,(dp,c) in enumerate([('location',j) for j in range(3)]+[('rotation_quaternion',j) for j in range(4)]):
        fc=act.fcurve_ensure_for_datablock(arm,f'pose.bones["{n}"].{dp}',index=c); fc.keyframe_points.add(m+1); co=np.zeros(m*2+2); co[::2]=np.arange(m+1); co[1::2]=X[n][:,k]; fc.keyframe_points.foreach_set('co',co)
        for kp in fc.keyframe_points: kp.interpolation='LINEAR'
        fc.update()
v=float(np.hypot(di.x,di.y))/(m/60); json.dump(dict(khung=m,dai=m/60,toc_do=round(v,1),khep=round(khep,2)),open(OUT+TEN+'.json','w')); print('PHEP',TEN,'tu khung',A0,'dai',m/60,'s, toc do',round(v,1),'cm/s, ho vong do',round(khep,2),'huong',[round(a,1) for a in di],'hong cao',round(R[0][1].translation.z,1))
for o in list(bpy.data.objects):
    if o!=arm: bpy.data.objects.remove(o)
arm.scale=(1,1,1); sc.unit_settings.scale_length=.01; sc.render.fps=60; sc.render.fps_base=1; sc.frame_start,sc.frame_end=0,m; sc.frame_set(0)
arm.hide_set(False); arm.hide_viewport=False; arm.select_set(True); bpy.context.view_layer.objects.active=arm; bpy.context.view_layer.update()
bpy.ops.export_scene.fbx(filepath=OUT+TEN+'.fbx',object_types={'ARMATURE'},use_selection=True,apply_unit_scale=True,apply_scale_options='FBX_SCALE_NONE',global_scale=1.0,axis_forward='-Z',axis_up='Y',add_leaf_bones=False,primary_bone_axis='Y',secondary_bone_axis='X',use_armature_deform_only=False,armature_nodetype='NULL',bake_anim=True,bake_anim_use_all_actions=False,bake_anim_use_nla_strips=False,bake_anim_use_all_bones=True,bake_anim_force_startend_keying=True,bake_anim_step=1,bake_anim_simplify_factor=0)
