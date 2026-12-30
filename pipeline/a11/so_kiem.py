# -*- coding: utf-8 -*-
"""So ảnh Sword.spp xuất với bản đang dùng, tách mép đảo UV và phần trong; so normal bake Painter 1K với normal đang dùng."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import numpy as np, json; from PIL import Image, ImageFilter
G=DVK+'/'; m=np.load(G+'models/chung/painter/kenh/Sword_trong_dao.npy'); I=Image.fromarray((m*255).astype('u1')); r={}
for n in (1,2,3):
    e=np.asarray(I.filter(ImageFilter.MinFilter(2*n+1)))>0
    for h in ('BC','N','ORM'):
        a,b=[np.asarray(Image.open(p+'T_Sword_%s.png'%h).convert('RGB'),int) for p in (G+'models/kiem/textures/Sword/',G+'models/chung/painter/xuat_thu/')]; d=np.abs(a-b).max(2)[e]
        r['%s, bo %d px mep'%(h,n)]=dict(TB=round(float(d.mean()),4),max=int(d.max()),so_px_tren_2=int((d>2).sum()),tong_px=int(e.sum()))
v=lambda p:(lambda x:x/np.linalg.norm(x,axis=2,keepdims=True).clip(1e-6))(np.asarray(Image.open(p).convert('RGB').resize((1024,1024),Image.BOX),float)/127.5-1)
e=np.asarray(I.filter(ImageFilter.MinFilter(7)).resize((1024,1024),Image.NEAREST))>0; g=np.degrees(np.arccos((v(G+'models/kiem/textures/Sword/T_Sword_N.png')*v(G+'kit/reports/A11/03/bake/Sword_bake_Normal.png')).sum(2).clip(-1,1)))[e]
b=np.asarray(Image.open(G+'kit/reports/A11/03/bake/Sword_bake_Normal.png').convert('RGB'),float)[...,1]; q=np.asarray(Image.open(G+'models/kiem/textures/Sword/T_Sword_N.png').convert('RGB').resize((1024,1024),Image.BOX),float)[...,1]
r['normal bake Painter so ban dang dung, do']=dict(p50=round(float(np.percentile(g,50)),2),p90=round(float(np.percentile(g,90)),2),p99=round(float(np.percentile(g,99)),2),tuong_quan_kenh_G=round(float(np.corrcoef(b[e],q[e])[0,1]),3))
json.dump(r,open(G+'kit/reports/A11/03/so_kiem_painter.json','w',encoding='utf8'),indent=1,ensure_ascii=False); [print(k,x) for k,x in r.items()]
