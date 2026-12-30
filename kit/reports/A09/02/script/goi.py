import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys,runpy,pickle,numpy as np
a=sys.argv[sys.argv.index('--')+1:]; sys.argv=['x','--','none']; g=runpy.run_path(DVK+'/models/nhan-vat/script/a09_test.py',run_name='lib'); new=g['new']; G=g['shot'].__globals__; G['SWO']=g['setup'](); I=new.BI
ids=new.ids(['giap_bap_chan']); mix=[(new.co[v][2],{new.BN[i]:round(float(w),2) for i,w in zip(new.wi[v],new.wv[v]) if w>0}) for v in ids]; z=np.array([m[0] for m in mix]); hf=np.array([sum(w for n,w in m[1].items() if 'half' in n) for m in mix]); print('BAPCHAN z',z.min(),z.max(),'goi z',new.H[I['calf_l']][2]); 
for lo in np.arange(z.min(),z.max(),.05): q=(z>=lo)&(z<lo+.05); print('  z %.2f n %d half tb %.2f'%(lo,q.sum(),hf[q].mean() if q.any() else 0))
T=DVK+'/models/nhan-vat/fbx/Hair_xuong/'
for d,c,f in (('Anim_v3','AS_Run',17),('Anim_v3','AS_Walk',4),('Anim_v3_dot2','AS_Jump',10),('Anim_v3_dot2','AS_SlashHeavy',47),('Anim_v3_dot3','AS_Combo5',5)):
    _,D,P,_=pickle.load(open(T+d+'/pkl/clip_%s.pkl'%c,'rb')); g['freeze'](new,D[f],P[f],'Fnew')
    k=max('lr',key=lambda s: np.degrees(np.arccos(np.clip(np.trace(D[f,I['thigh_'+s]].T@D[f,I['calf_'+s]])/2-.5,-1,1)))); c0=P[f,I['calf_'+k]]
    vs=[n for n in ('dress','khan','armor_dress')]; o=g['D_']['Fnew']; import bpy
    for az in (20,-60 if k=='r' else 80): g['shot'](a[0]+'/goi_%s_%d_%d.png'%(c,f,az),'Fnew',az,5,tuple(c0),.62,(560,560))
