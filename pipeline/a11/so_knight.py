# -*- coding: utf-8 -*-
"""So xuất thử Knight.spp (truoc, sau khi thay AO) với models/nhan-vat/textures/Knight, theo từng kênh."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import csv, numpy as np; from PIL import Image
G=DVK+'/'; X=G+'models/chung/painter/xuat_thu_knight/'; ra=[]
for s in ('Cloth','ArmorUpper','PK','ArmorLower'):
    for h in ('BC','N','ORM'):
        a=np.asarray(Image.open(G+'models/nhan-vat/textures/Knight/T_%s_%s.png'%(s,h)).convert('RGB'),int)
        for l in ('truoc','sau'):
            b=np.asarray(Image.open(X+l+'/T_%s_%s.png'%(s,h)).convert('RGB'),int); assert a.shape==b.shape,(s,h,a.shape,b.shape); d=np.abs(a-b)
            for i,k in enumerate('RGB'): ra.append(dict(bo=s,anh=h,lan=l,kenh=k,lech_TB=round(float(d[...,i].mean()),4),p99=int(np.percentile(d[...,i],99)),max=int(d[...,i].max()),phan_tram_tren_2=round(float((d[...,i]>2).mean()*100),4)))
            print(s,h,l,' '.join('%s TB %.3f p99 %d max %d'%(x['kenh'],x['lech_TB'],x['p99'],x['max']) for x in ra[-3:]))
import os; os.makedirs(G+'kit/reports/A11/03',exist_ok=True)
with open(G+'kit/reports/A11/03/so_knight.csv','w',newline='',encoding='utf-8-sig') as f: w=csv.DictWriter(f,ra[0]); w.writeheader(); w.writerows(ra)
