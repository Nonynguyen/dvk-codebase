# -*- coding: utf-8 -*-
"""Đo ba ảnh Painter xuất: kênh G/B/R trong và ngoài dải sơn, chiều normal ở đinh giữa. python 5_kiem_anh.py <json ra>"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys, json, numpy as np
from PIL import Image
E=DVK+'/models/moi-truong/textures/Test/T_Test_%s.png'; I={k:Image.open(E%k) for k in('BC','N','ORM')}; A={k:np.asarray(i.convert('RGB'),float) for k,i in I.items()}; S=A['BC'].shape[0]
y,x=np.mgrid[0:S,0:S]; v=1-(y+.5)/S; u=(x+.5)/S; s=(v>.44)&(v<.58)&(u>.14)&(u<.96); t=(v>.62)&(v<.70)&(u>.14)&(u<.96)
r={'kieu':{k:[i.mode,i.size] for k,i in I.items()}}
for n,m in(('dai_son',s),('thep',t)): r[n]={'BC_sRGB':A['BC'][m].mean(0).round(1).tolist(),**{c:[round(q/255,3) for q in(A['ORM'][m][:,i].min(),A['ORM'][m][:,i].mean(),A['ORM'][m][:,i].max())] for i,c in enumerate(('AO','Roughness','Metallic'))},'N':A['N'][m].mean(0).round(1).tolist()}
d=lambda cu,cv:(np.hypot(u-cu,v-cv)<.012)
r['dinh_giua_N']={n:A['N'][d(*c)].mean(0).round(1).tolist() for n,c in dict(mep_tren=(.55,.815),mep_duoi=(.55,.745),mep_trai=(.515,.78),mep_phai=(.585,.78)).items()}
r['DirectX_noi']=bool(r['dinh_giua_N']['mep_tren'][1]<120 and r['dinh_giua_N']['mep_duoi'][1]>136 and r['dinh_giua_N']['mep_phai'][0]>136 and r['dinh_giua_N']['mep_trai'][0]<120)
json.dump(r,open(sys.argv[1],'w'),indent=1); print(json.dumps(r))
