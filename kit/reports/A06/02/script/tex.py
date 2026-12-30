"""texture dang dung co dung UV cua luoi cuoi khong: so voi ban low da bake (vi tri, huong normal), map position, noi dung vung UV."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import numpy as np,json,csv,re,sys,time
from PIL import Image
from lib import *
from uvcheck import ras
Image.MAX_IMAGE_PIXELS=None
D,_=load('tang.npz');N=2048;KN=DVK+'/models/nhan-vat/textures/Knight/';SKN=DVK+'/models/nhan-vat/textures/Skin/';M='E:/Model/Ghostblade fix new/02_GEO/Bake/Map/'
POS={'ArmorUpper':M+'Armor/Armor upper/armor_position.png','ArmorLower':M+'Armor/Armor downper/armor downper_normal_position.png','Cloth':M+'Clothes/clothes_position.png','PK':M+'PK/PK_position.png','Head':M+'Body/body_head_position.png','Body':M+'Body/body_body1_position.png'}
def img(p,box=False):
    i=Image.open(p).convert('RGB');i=i.resize((N,N),Image.BOX if box else Image.NEAREST) if i.size[0]!=N else i;return np.asarray(i,'f4')
def attr(d,tri,tid,keys):
    """noi suy tai tam pixel"""
    y,x=np.where(tid>=0);t=tri[tid[y,x]];P=np.stack([d['uv'][:,0]*N,(1-d['uv'][:,1])*N],1).astype('f8');p=P[t];q=np.c_[x+.5,y+.5];e=p[:,1]-p[:,0];f=p[:,2]-p[:,0];g=q-p[:,0];dt=e[:,0]*f[:,1]-e[:,1]*f[:,0];u=(g[:,0]*f[:,1]-g[:,1]*f[:,0])/dt;v=(e[:,0]*g[:,1]-e[:,1]*g[:,0])/dt;w=np.c_[1-u-v,u,v][:,:,None];return y,x,[(w*k[t]).sum(1) for k in keys]
nr=lambda a:a/(np.linalg.norm(a,axis=-1,keepdims=True)+1e-12)
def fit(A,B):  # B = k R A + t, cho phep guong
    a=A.mean(0);b=B.mean(0);U,S,V=np.linalg.svd((B-b).T@(A-a));R=U@V;k=S.sum()/((A-a)**2).sum();return k,R,b-k*(R@a),np.linalg.norm(k*(A@R.T)+b-k*(R@a)-B,axis=1).max()
SETOF={'PK low.fbx':'PK','vien ngoc fix.fbx':'PK','clothes low.fbx':'Cloth','body low.fbx':'Body'}
low={k[2:]:v for k,v in D.items() if k.startswith('B:')}
def find(n):
    b=re.sub(r'_low$','',n);al={'giap_canh_chim_03':'giap_canh_chim_01','vong_tay1':'vong_tay','star1':'star','star2':'star','moc_khoa_3':'moc_khoa_1','moc_khoa_4':'moc_khoa_1','vong_tay_da':'Extract1','vong_co_001':'vong_co.001','orrnament_mui_chan_L_mirror':'orrnament_mui_chan','giap_mu_ban_tay_001':'giap_mu_ban_tay_001.001','hand':'hand_low.001','chains_tay_3':'chains_tay_1'}
    b=al.get(b,b);r=[k for k in low if k.split('/')[1]==b] or [k for k in low if 'hand_low' in k and b=='hand_low.001'];return r[0] if len(r)==1 else (print('??',n,r) or None)
rows=[];MASK={}
for s in ORDER:
    pre=(KN if s in('ArmorUpper','ArmorLower','Cloth','PK') else SKN)+'T_%s_'%s;TN=img(pre+'N.png',False);BC=img(pre+'BC.png');ORM=img(pre+'ORM.png');pm=img(POS[s]) if s in POS else None;bm=np.zeros((N,N),bool);fm=np.zeros((N,N),bool);print('=====',s)
    for k in sorted(D):
        if not k.startswith('N:') or s not in D[k]['mats']:continue
        d=D[k];n=k[2:];tr=d['tri'][d['mi']==list(d['mats']).index(s)];c,tid=ras(d['uv'],tr,N,np.arange(len(tr)));
        if not (tid>=0).any():print(n,'khong co dien tich UV');rows.append(dict(object=n,slot=s,ghi='UV 1 diem'));continue
        fm|=tid>=0;y,x,(P,n1,t1,sg)=attr(d,tr,tid,[d['co'][d['vi']],d['n'],d['t'],d['s'][:,None]]);n1=nr(n1);t1=nr(t1-n1*(t1*n1).sum(1)[:,None]);b1=np.cross(n1,t1)*np.sign(sg)
        r=dict(object=n,slot=s,px=len(y));T=TN[y,x]/127.5-1;L=np.linalg.norm(T,axis=1);r['normal_dai_sai_pct']=round(float((abs(L-1)>.12).mean()*100),3);r['normal_z_am_pct']=round(float((T[:,2]<.05).mean()*100),3);r['BC_den_pct']=round(float((BC[y,x].max(1)<4).mean()*100),3);r['BC_do_lech_chuan']=round(float(BC[y,x].std(0).mean()),1);r['nham_min_max']='%d-%d'%(np.percentile(ORM[y,x,1],1),np.percentile(ORM[y,x,1],99));T=nr(T);T[:,1]*=-1
        if pm is not None:r['_c']=pm[y,x];r['_P']=P
        q=find(n) if s not in('Head','Body','Eye') else None
        if q:
            g=low[q];cg,tg=ras(g['uv'],g['tri'],N,np.arange(len(g['tri'])));mb=tg>=0;bm|=mb;yy,xx,(P0,n0,t0,s0)=attr(g,g['tri'],tg,[g['co'][g['vi']],g['n'],g['t'],g['s'][:,None]]);id0=np.full((N,N),-1);id0[yy,xx]=np.arange(len(yy));j=id0[y,x];ok=j>=0
            r['low_da_bake']=q;r['px_ngoai_ban_bake']=int((~ok).sum());Z=mb.copy()
            for _ in range(1):Z=Z|np.roll(Z,1,0)|np.roll(Z,-1,0)|np.roll(Z,1,1)|np.roll(Z,-1,1)
            r['px_ngoai_qua_1px']=int((~Z[y,x]).sum());r['px_bake_bo_trong']=int((mb&(tid<0)).sum());a=P0[j[ok]];b=P[ok]
            # khop dong dang tren cac diem khop nhat (lap 3 lan)
            w=np.ones(len(a),bool)
            for _ in range(4):K,Rr,tt,_e=fit(a[w][::max(1,w.sum()//20000)],b[w][::max(1,w.sum()//20000)]);e=np.linalg.norm(K*(a@Rr.T)+tt-b,axis=1);w=e<=max(np.percentile(e,60),1e-7)
            r['ti_le']=round(float(K),4);r['guong']=int(np.linalg.det(Rr)<0);r['lech_mm_p50'],r['lech_mm_p95'],r['lech_mm_max']=[round(float(v)*1000,3) for v in np.percentile(e,[50,95,100])]
            n0=nr(n0[j[ok]]@Rr.T);t0=t0[j[ok]]@Rr.T;t0=nr(t0-n0*(t0*n0).sum(1)[:,None]);b0=np.cross(n0,t0)*np.sign(s0[j[ok]])*np.linalg.det(Rr);
            To=T[ok];w0=nr(t0*To[:,:1]+b0*To[:,1:2]+n0*To[:,2:]);w1=nr(t1[ok]*To[:,:1]+b1[ok]*To[:,1:2]+n1[ok]*To[:,2:]);an=np.degrees(np.arccos(np.clip((w0*w1).sum(1),-1,1)));r['lech_huong_do_p50'],r['lech_huong_do_p95'],r['lech_huong_do_p99']=[round(float(v),2) for v in np.percentile(an,[50,95,99])];r['px_huong_lech_qua_10do']=int((an>10).sum())
            na=np.degrees(np.arccos(np.clip((n0*n1[ok]).sum(1),-1,1)));r['lech_phap_tuyen_do_p95']=round(float(np.percentile(na,95)),2)
            if s in('Cloth',) or 'mieng' in n:im=np.zeros((N,N),'f4');im[y[ok],x[ok]]=an;np.save('an_%s.npy'%n,im);im=np.zeros((N,N),'f4');im[y[ok],x[ok]]=e*1000;np.save('mm_%s.npy'%n,im)
        rows.append(r);print({a:b for a,b in r.items() if a[0]!='_' and a not in('slot',)},flush=True)
    # map position: mot phep tuyen tinh cho ca bo
    if pm is not None:
        R=[r for r in rows if r['slot']==s and '_c' in r and r['object'] not in('giap_canh_chim_ngoai_low','giap_canh_chim_03_low','vong_tay1_low','star1_low','star2_low','moc_khoa_3_low','moc_khoa_4_low','orrnament_mui_chan_L_mirror_low') and not r['object'].startswith('chain')];P=np.vstack([r['_P'][::7] for r in R]);C=np.vstack([r['_c'][::7] for r in R]);A=np.c_[C,np.ones(len(C))];w=np.ones(len(A),bool)
        for _ in range(8):X=np.linalg.lstsq(A[w],P[w],rcond=None)[0];e=np.linalg.norm(A@X-P,axis=1);w=e<=max(np.percentile(e,80),.002)
        print('POS',s,'buoc luong tu mm',np.abs(X[:3]).max(1)*1000);
        for r in rows:
            if r['slot']==s and '_c' in r:e=np.linalg.norm(np.c_[r['_c'],np.ones(len(r['_c']))]@X-r['_P'],axis=1)*1000;r['map_position_mm_p50'],r['map_position_mm_p95']=[round(float(v),1) for v in np.percentile(e,[50,95])]
        np.savez('posfit_%s.npz'%s,X=X)
        print({r['object']:(r['map_position_mm_p50'],r['map_position_mm_p95']) for r in rows if r['slot']==s and '_c' in r})
    MASK[s]=(fm,bm)
for r in rows:r.pop('_c',None);r.pop('_P',None)
json.dump(rows,open('tex.json','w'),default=float);np.savez_compressed('mask.npz',**{s+'_f':MASK[s][0] for s in MASK},**{s+'_b':MASK[s][1] for s in MASK})
