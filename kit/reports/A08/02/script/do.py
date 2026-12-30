"""do.py -- do dieu kien A08, A09 tren models/nhan-vat/fbx/V3_tam_giac/SK_NuHiepSi.fbx. Mo Knight_Rig.blend (khong luu), -- <thu muc A08> <thu muc A09> <thu muc pkl tu the>"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,sys,csv,json,math,glob,os,pickle,hashlib,collections,numpy as np
from mathutils import Matrix,Vector as V
R0=DVK+'/'; sys.path.insert(0,R0+'models/nhan-vat/script'); import a09_secondary as S
O8,O9,PP=sys.argv[sys.argv.index('--')+1:]; FB=R0+'models/nhan-vat/fbx/V3_tam_giac/SK_NuHiepSi.fbx'
r=S.Rig(bpy.data.objects['Armature'],bpy.data.objects['SK_NuHiepSi']); old=set(bpy.context.scene['old_bones'])
o0=set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=FB,ignore_leaf_bones=False,automatic_bone_orientation=False); new=[o for o in bpy.data.objects if o not in o0]
arm=[o for o in new if o.type=='ARMATURE']; ms=[o for o in new if o.type=='MESH']; J={'fbx':FB,'sha256':hashlib.sha256(open(FB,'rb').read()).hexdigest(),'doi_tuong':{o.name:o.type for o in new},'scale_nut':{o.name:[round(x,6) for x in o.scale] for o in new}}
a,m=arm[0],ms[0]; W=np.array(a.matrix_world); k=float(np.linalg.norm(W[:3,0])); me=m.data; WM=np.array(m.matrix_world); co=np.array([v.co[:] for v in me.vertices])@WM[:3,:3].T+WM[:3,3]
b=a.data.bones; BN=[x.name for x in b]; HD=np.array([W@np.array([*x.head_local,1]) for x in b])[:,:3]; TL=np.array([W@np.array([*x.tail_local,1]) for x in b])[:,:3]; RT=np.array([(W[:3,:3]/k)@np.array(x.matrix_local.to_3x3()) for x in b]); BI={n:i for i,n in enumerate(BN)}; par=[b[n].parent.name if b[n].parent else '' for n in BN]
gn={g.index:g.name for g in m.vertex_groups}; WT=[{gn[g.group]:g.weight for g in v.groups if g.weight>0} for v in me.vertices]
use=set().union(*[set(x) for x in WT]); J.update(ty_le_the_gioi=k,dinh=len(co),tam_giac=len(me.polygons),mat_khong_phai_tam_giac=sum(len(p.vertices)!=3 for p in me.polygons),so_xuong=len(BN),goc=[n for n,p in zip(BN,par) if not p],nhom_khong_co_xuong=[g for g in gn.values() if g not in BI],xuong_khong_co_trong_so=[n for n in BN if n not in use])
# khop voi bo xuong nguon (Knight_Rig)
same=len(co)==len(r.co); J['lech_luoi_voi_Knight_Rig_mm']=round(float(np.abs(co-r.co).max())*1000,4) if same else None; rw=[{r.BN[i]:w for i,w in zip(r.wi[v],r.wv[v]) if w>0} for v in range(len(r.co))] if same else []
J['lech_trong_so_voi_Knight_Rig']=max(max(abs(x.get(n,0)-y.get(n,0)) for n in set(x)|set(y)) for x,y in zip(WT,rw)) if same else None; J['lech_dau_xuong_voi_Knight_Rig_mm']=round(float(max(np.linalg.norm(HD[BI[n]]-r.H[r.BI[n]]) for n in BN))*1000,4); J['ten_cha_giong_Knight_Rig']=set(BN)==set(r.BN) and all((r.BN[r.par[r.BI[n]]] if r.par[r.BI[n]]>=0 else '')==p for n,p in zip(BN,par))
# ---- A08
P=r.PN; hd=r.ids(['body_low1']); sole=r.ids(S.BOOT+S.FOOT); top=float(co[hd][:,2].max()); bot=float(co[sole][:,2].min()); ft=[HD[BI[x]] for x in ('foot_l','foot_r','ball_l','ball_r')]
J['a08']={'de_giay_z_mm':round(bot*1000,2),'dinh_dau_z_cm':round(top*100,2),'chieu_cao_cm':round((top-bot)*100,2),'thap_nhat_toan_luoi_mm':round(float(co[:,2].min())*1000,2),'goc_root_mm':[round(float(x)*1000,3) for x in HD[BI['root']]],'giua_hai_co_chan_x_mm':round(float(ft[0][0]+ft[1][0])*500,3),'giua_hai_co_chan_y_mm':round(float(ft[0][1]+ft[1][1])*500,2),'giua_hai_mui_chan_y_mm':round(float(ft[2][1]+ft[3][1])*500,2)}
def up(n): 
    c=[]; 
    while n: c.append(n); n=par[BI[n]]
    return c[::-1]
J['a08']['chuoi']={n:' > '.join(up(n)) for n in ('head','hand_l','hand_r','index_03_l','ball_l','ball_r','skirt_fl_05','skirt_b_05','cape_05','hair_bun','Sword_R')}
want={'spine_01':'pelvis','spine_02':'spine_01','chest':'spine_02','neck':'chest','head':'neck','clavicle_l':'chest','clavicle_r':'chest','upperarm_l':'clavicle_l','upperarm_r':'clavicle_r','lowerarm_l':'upperarm_l','lowerarm_r':'upperarm_r','hand_l':'lowerarm_l','hand_r':'lowerarm_r','thigh_l':'pelvis','thigh_r':'pelvis','calf_l':'thigh_l','calf_r':'thigh_r','foot_l':'calf_l','foot_r':'calf_r','ball_l':'foot_l','ball_r':'foot_r','pelvis':'root'}; J['a08']['cha_sai_so_voi_phieu']={n:par[BI[n]] for n,p in want.items() if par[BI[n]]!=p}
J['a08']['ten_giong_xuong_dieu_khien']=[n for n in BN if any(t in n.lower() for t in ('ik','pole','ctrl','target','mch','helper'))]
# roll va guong: ma tran xuong phai phai la guong cua trai (R' = M R M voi dau truc do guong), so goc lech cua tung truc
MX=np.diag([-1,1,1.]); sy=[]
for n in BN:
    q=n.replace('_l_','_r_') if '_l_' in n else (n[:-2]+'_r' if n.endswith('_l') else None)
    if not q or q not in BI: continue
    i,j=BI[n],BI[q]; L=MX@RT[i]; ax=[math.degrees(math.acos(np.clip(abs(L[:,c]@RT[j][:,c]),-1,1))) for c in range(3)]; sy.append((n,q,round(float(np.linalg.norm(MX@HD[i]-HD[j]))*1000,3),round((np.linalg.norm(TL[i]-HD[i])-np.linalg.norm(TL[j]-HD[j]))*1000,3),*[round(x,3) for x in ax]))
csv.writer(open(O8+'/doi_xung_va_roll.csv','w',newline='',encoding='utf-8-sig')).writerows([('trai','phai','lech_guong_mm','lech_dai_mm','lech_truc_x_do','lech_truc_y_do','lech_truc_z_do')]+sy)
core=[s for s in sy if not s[0].startswith(('skirt','cape','chain','hair','star'))]; J['a08']['doi_xung_than_tay_chan_ngon']={'cap':len(core),'lech_vi_tri_max_mm':max(s[2] for s in core),'lech_roll_max_do':max(max(s[4:]) for s in core),'xau_nhat':max(core,key=lambda s:max(s[4:]))[0]}; J['a08']['cap_phu_lech_max_mm']=max((s[2],s[0]) for s in sy if s not in core)
dg=math.degrees; ang=lambda u,v: dg(math.acos(np.clip(u@v/np.linalg.norm(u)/np.linalg.norm(v),-1,1)))
hinge={}
for s in '_l','_r':
    for nm,x,y,z,fw in (('khuyu','upperarm','lowerarm','hand',-1),('goi','thigh','calf','foot',1)):
        A,B,C=(HD[BI[t+s]] for t in (x,y,z)); u,v=B-A,C-B; h=np.cross(u,v); h/=np.linalg.norm(h); q=Matrix.Rotation(math.radians(30),3,V(h)); C2=B+np.array(q@V(v)); loc=RT[BI[y+s]].T@h
        hinge[nm+s]={'goc_gap_san_do':round(ang(u,v),2),'khop_lech_khoi_duong_thang_mm':round(float(np.linalg.norm(np.cross(B-A,C-A))/np.linalg.norm(C-A))*1000,1),'gap_them_30_do_dau_chi_dich_theo_truoc_sau_cm':round(float(C2[1]-C[1])*100,1),'dung_phia':bool((C2[1]-C[1])*fw>0),'truc_gap_trong_he_xuong':[round(float(t),3) for t in loc]}
J['a08']['truc_gap']=hinge
# moi clip da giao: khuyu, goi khong gap nguoc
clips=sorted(glob.glob(R0+'models/nhan-vat/fbx/Hair_xuong/Anim_v3*/pkl/clip_*.pkl')); mn={}; CL={}
for p in clips:
    bn,D,Pp,_=pickle.load(open(p,'rb')); assert bn==r.BN; CL[os.path.basename(p)[5:-4]]=(D,Pp)
for s in '_l','_r':
    for nm,x,y,z in (('khuyu','upperarm','lowerarm','hand'),('goi','thigh','calf','foot')):
        i,j,l=(r.BI[t+s] for t in (x,y,z)); u0,v0=r.H[j]-r.H[i],r.H[l]-r.H[j]; h0=np.cross(u0,v0); h0/=np.linalg.norm(h0); w=[]
        for c,(D,Pp) in CL.items():
            u=np.einsum('fij,j->fi',D[:,i],u0); v=np.einsum('fij,j->fi',D[:,j],v0); h=np.einsum('fij,j->fi',D[:,i],h0); sg=np.degrees(np.arctan2(np.einsum('fi,fi->f',np.cross(u,v),h),np.einsum('fi,fi->f',u,v))); w+=[(float(g),c,f) for f,g in enumerate(sg)]
        mn[nm+s]={'nho_nhat_do':[round(min(w)[0],1),*min(w)[1:]],'lon_nhat_do':[round(max(w)[0],1),*max(w)[1:]]}
J['a08']['goc_gap_trong_20_clip' if len(CL)==20 else 'goc_gap_trong_clip']=mn; J['a08']['so_clip']=len(CL)
hdr=('ten','cha','bien_dang','moi','dau_x_cm','dau_y_cm','dau_z_cm','dai_cm','roll_do'); rows=[]
for i,n in enumerate(BN): ax,ro=b[n].AxisRollFromMatrix(b[n].matrix_local.to_3x3()); rows.append((n,par[i],int(n in use),int(n not in old),*[round(float(x)*100,3) for x in HD[i]],round(float(np.linalg.norm(TL[i]-HD[i]))*100,3),round(dg(ro),2)))
csv.writer(open(O8+'/bones.csv','w',newline='',encoding='utf-8-sig')).writerows([hdr]+rows)

# khop so voi hinh khoi quanh khop: tam lat cat vuong goc voi xuong tren, day 3 cm
cut={}
MESH={'khuyu_l':['body_low1'],'khuyu_r':['giap_xich'],'goi_l':['body_low1','giap_chan'],'goi_r':['body_low1','giap_chan'],'vai_l':['body_low1'],'co_tay_l':['body_low1'],'co_tay_r':['hand_low'],'co_chan_l':['giap_chan'],'co_chan_r':['giap_chan']}
for q,ns_ in MESH.items():
    nm,s=q[:-2],q[-2:]; x,y={'khuyu':('upperarm','lowerarm'),'goi':('thigh','calf'),'vai':('upperarm','upperarm'),'co_tay':('lowerarm','hand'),'co_chan':('calf','foot')}[nm]; o=HD[BI[y+s]]; ax=(o-HD[BI[x+s]]) if x!=y else (HD[BI['lowerarm'+s]]-o); ax=ax/np.linalg.norm(ax); X=co[r.ids(ns_)]; d=X-o; t=d@ax; rr=np.linalg.norm(d-t[:,None]*ax,axis=1); g=(abs(t)<.015)&(rr<.14); z=(d-t[:,None]*ax)[g]; e1=np.cross(ax,[0,1,0]); e1/=np.linalg.norm(e1); e2=np.cross(ax,e1); u=np.c_[z@e1,z@e2]
    if len(u): c_=(u.max(0)+u.min(0))/2; cut[q]={'khop_lech_tam_lat_cat_mm':round(float(np.linalg.norm(c_))*1000,1),'rong_lat_cat_mm':[round(float(v)*1000) for v in u.max(0)-u.min(0)],'luoi':ns_}
J['a08']['khop_so_voi_hinh_khoi']=cut
g=co[r.ids(['giap_bao_ve_khuy_tay'])]; J['a08']['tam_bao_khuyu_phai_cach_khop_khuyu_mm']={'gan_nhat':round(float(np.linalg.norm(g-HD[BI['lowerarm_r']],axis=1).min())*1000,1),'tam':round(float(np.linalg.norm((g.max(0)+g.min(0))/2-HD[BI['lowerarm_r']]))*1000,1)}
# tu the qua dung modifier Armature cua FBX, roi xoa tu the: phai ve lai tu the nghi
a.animation_data_clear(); sc=bpy.context.scene; vl=bpy.context.view_layer
def ev():
    vl.update(); dg_=bpy.context.evaluated_depsgraph_get(); q=m.evaluated_get(dg_).to_mesh(); z=np.empty(len(q.vertices)*3); q.vertices.foreach_get('co',z); return z.reshape(-1,3)@WM[:3,:3].T+WM[:3,3]
e0=ev(); ve={}
Wi=np.linalg.inv(W); order=sorted(range(len(BN)),key=lambda i:len(up(BN[i])))
for p in sorted(glob.glob(PP+'/pose_*.pkl')):
    bn,D,Pp=pickle.load(open(p,'rb')); 
    for i in order:
        n=BN[i]; j=r.BI[n]; M=np.eye(4); M[:3,:3]=D[j]@RT[i]; M[:3,3]=Pp[j]; L=Wi@M; L[:3,:3]/=np.linalg.norm(L[:3,0]); a.pose.bones[n].matrix=Matrix(L); vl.update()
    x=ev(); y=np.einsum('vk,vkij,vj->vi',r.wv,r.fk(D,Pp)[r.wi],np.c_[r.co,np.ones(len(co))])
    for pb in a.pose.bones: pb.matrix_basis.identity()
    ve[os.path.basename(p)[5:-4]]={'dich_max_cm':round(float(np.linalg.norm(x-e0,axis=1).max())*100,1),'sai_giua_modifier_va_ma_tran_mm':round(float(np.abs(x-y).max())*1000,3),'sau_khi_xoa_tu_the_lech_mm':round(float(np.abs(ev()-e0).max())*1000,6)}
J['a08']['ve_tu_the_nghi']=ve; J['a08']['nghi_qua_modifier_lech_luoi_goc_mm']=round(float(np.abs(e0-co).max())*1000,5)
# ---- A09
sm=np.array([sum(x.values()) for x in WT]); cnt=np.array([len(x) for x in WT]); J['a09']={'dinh_khong_trong_so':int((cnt==0).sum()),'tong_min':float(sm.min()),'tong_max':float(sm.max()),'ngoai_0.99_1.01':int(((sm<.99)|(sm>1.01)).sum()),'anh_huong_max':int(cnt.max()),'trong_so_duoi_0.01':int(sum(1 for x in WT for w in x.values() if w<.01)),'trong_so_nho_nhat':min(min(x.values()) for x in WT if x),'dinh_kieu_nhom_khoa':[g.name for g in m.vertex_groups if g.lock_weight]}
SL=[mm.name.split('.')[0] for mm in me.materials]; vs=np.full(len(co),-1)
for p in me.polygons:
    for v in p.vertices: vs[v]=p.material_index
# manh lien thong
pa=np.arange(len(co))
def f_(x):
    while pa[x]!=x: pa[x]=pa[pa[x]]; x=pa[x]
    return x
E=np.array([e.vertices[:] for e in me.edges])
for x,y in E:
    x,y=f_(x),f_(y)
    if x!=y: pa[x]=y
cp=np.array([f_(x) for x in range(len(co))]); part=r.part
WM_=np.zeros((len(co),len(r.BN)))
for v in range(len(co)): WM_[v,r.wi[v]]+=r.wv[v]
SOFT={'body_low1','eyes','dress','armor_dress','khan','eyelash_l','eyelash_r'}; comps=collections.defaultdict(list)
for v in range(len(co)): comps[part[v],cp[v]].append(v)
# mau tu the: tu the thu + clip da giao, moi 5 khung
PO=[('tu_the '+os.path.basename(p)[5:-4],0,*pickle.load(open(p,'rb'))[-2:]) for p in sorted(glob.glob(PP+'/pose_*.pkl'))]; PO+=[(c,f,D[f],Pp[f]) for c,(D,Pp) in CL.items() for f in range(0,len(D),5 if len(D)<100 else 20)]; J['a09']['so_dang_do_bien_dang']=len(PO)
A_=[(n,f,r.fk(d,p)) for n,f,d,p in PO]; H1=np.c_[r.co,np.ones(len(co))]; pe=np.array([part[e[0]] for e in E]); rl=np.linalg.norm(r.co[E[:,0]]-r.co[E[:,1]],axis=1); big=rl>.002; st=np.zeros(len(E)); wh=np.zeros(len(E),int); fit=collections.defaultdict(lambda:(0,None)); hard=[(k_,np.array(v)) for k_,v in comps.items() if P[k_[0]] not in SOFT and len(v)>3]
for q,(n,f,A) in enumerate(A_):
    X=np.einsum('vk,vkij,vj->vi',r.wv,A[r.wi],H1); s_=np.abs(np.linalg.norm(X[E[:,0]]-X[E[:,1]],axis=1)/np.maximum(rl,1e-9)-1); up_=s_>st; st[up_]=s_[up_]; wh[up_]=q
    for k_,v in hard:                                                    # khop vat ran tot nhat (Kabsch), con lech = do cong that cua tam
        x0,x1=r.co[v],X[v]; c0,c1=x0.mean(0),x1.mean(0); U,_,Vt=np.linalg.svd((x0-c0).T@(x1-c1)); dd=np.diag([1,1,np.sign(np.linalg.det(Vt.T@U.T))]); e=float(np.linalg.norm((x0-c0)@(Vt.T@dd@U.T).T+c1-x1,axis=1).max())
        if e>fit[k_][0]: fit[k_]=(e,(n,f))
rows=[]
for pi,n in enumerate(P):
    v=np.where(part==pi)[0]
    if not len(v): continue
    wb=WM_[v].sum(0); o=np.argsort(-wb); nb=(WM_[v]>0).any(0); e=(pe==pi)&big; c=[k_ for k_ in comps if k_[0]==pi]; rig=[bool((np.abs(WM_[comps[k_]]-WM_[comps[k_][0]]).max()<.02)) for k_ in c]; one=[bool(WM_[comps[k_]].max(1).min()>.98 and rig[z]) for z,k_ in enumerate(c)]; ft_=max(((fit[k_][0],fit[k_][1],len(comps[k_])) for k_ in c if k_ in fit),default=(None,None,0),key=lambda x:x[0]); q=int(np.argmax(np.where(e,st,0)))
    rows.append(dict(mesh=n,slot=SL[vs[v[0]]],dinh=len(v),manh=len(c),manh_cung=sum(rig),manh_cung_mot_xuong=sum(one),max_anh_huong=int((WM_[v]>0).sum(1).max()),tong_min=round(float(sm[v].min()),5),tong_max=round(float(sm[v].max()),5),chua_gan=int((cnt[v]==0).sum()),canh_gian_max_pt=round(float(st[e].max())*100,1) if e.any() else 0,canh_gian_p99_pt=round(float(np.percentile(st[e],99))*100,1) if e.any() else 0,dang_xau_nhat='%s khung %s'%A_[wh[q]][:2],cong_so_vat_ran_max_mm=None if ft_[0] is None else round(ft_[0]*1000,2),cong_o_dang='' if ft_[1] is None else '%s khung %s'%ft_[1],xuong=' '.join('%s:%.2f'%(r.BN[i],wb[i]/len(v)) for i in o if nb[i])))
fo=open(O9+'/weights.csv','w',newline='',encoding='utf-8-sig'); w=csv.DictWriter(fo,rows[0].keys()); w.writeheader(); w.writerows(rows); fo.close(); J['a09']['mesh']=len(rows)
# ngon tay: khong anh huong cheo ban, khong keo ngon ben
fl=('thumb','index','middle','ring','pinky'); hb={s:[i for i,n in enumerate(r.BN) if n.endswith(s) and n.startswith(fl+('hand',))] for s in ('_l','_r')}; side=r.co[:,0]; J['a09']['dinh_ban_trai_co_trong_so_ban_phai']=int(((WM_[:,hb['_l']].sum(1)>0)&(WM_[:,hb['_r']].sum(1)>0)).sum()); J['a09']['dinh_nua_phai_co_xuong_ban_trai']=int(((side<-.05)&(WM_[:,hb['_l']].sum(1)>0)).sum()); J['a09']['dinh_nua_trai_co_xuong_ban_phai']=int(((side>.05)&(WM_[:,hb['_r']].sum(1)>0)).sum())
fg={}
for s in '_l','_r':
    FW={n:WM_[:,[r.BI['%s_0%d%s'%(n,k_,s)] for k_ in (1,2,3)]].sum(1) for n in fl}
    for n in fl:
        D=np.tile(np.eye(3),(len(r.BN),1,1)); Pp=r.H.copy(); h=np.cross(r.H[r.BI[n+'_02'+s]]-r.H[r.BI[n+'_01'+s]],r.H[r.BI[n+'_03'+s]]-r.H[r.BI[n+'_02'+s]]); h=h/np.linalg.norm(h); acc=np.eye(3)
        for k_ in (1,2,3):
            i=r.BI['%s_0%d%s'%(n,k_,s)]; acc=np.array(Matrix.Rotation(math.radians(45),3,V(h)))@acc; Pp[i]=r.H[i] if k_==1 else Pp[pi_]+D[pi_]@(r.H[i]-r.H[pi_]); D[i]=acc; pi_=i
        X=np.einsum('vk,vkij,vj->vi',r.wv,r.fk(D,Pp)[r.wi],H1); d=np.linalg.norm(X-r.co,axis=1)*1000; oth=np.zeros(len(co),bool)
        for q in fl: oth|=(FW[q]>.5)&(q!=n)
        fg[n+s]={'dau_ngon_dich_mm':round(float(d.max()),1),'ngon_ben_bi_keo_max_mm':round(float(d[oth].max()),2) if oth.any() else None,'ban_kia_max_mm':round(float(d[(side<0) if s=='_l' else (side>0)].max()),4)}
J['a09']['gap_tung_ngon_45_do_moi_dot']=fg
json.dump(J,open(O9+'/do_a08_a09.json','w',encoding='utf8'),ensure_ascii=False,indent=1,default=str); print('XONG')
