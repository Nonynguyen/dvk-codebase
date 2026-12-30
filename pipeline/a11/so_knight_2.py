# -*- coding: utf-8 -*-
"""So xuất thử lượt 2 (sau2). python so_knight_2.py <thư mục ORM chờ nhập> <tgn.npz của a06>
Bản đối chiếu: ORM chờ nhập cho Cloth và ArmorUpper; còn lại models/nhan-vat/textures/Knight."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys, os, csv, numpy as np; from PIL import Image, ImageDraw
G=DVK+'/'; X=G+'models/chung/painter/xuat_thu_knight/sau2/'; C,Zf=sys.argv[1:3]; Z=np.load(Zf); O=['ArmorUpper','ArmorLower','Cloth','PK','Head','Body','Eye']; ra=[]
R=lambda p:np.asarray(Image.open(p).convert('RGB'),int)
def so(s,h,ten,p,m):
    d=np.abs(R(p)-R(X+'T_%s_%s.png'%(s,h)))
    for i,k in enumerate('RGB'): e=d[...,i]; ra.append(dict(bo=s,anh=h,so_voi=ten,kenh=k,lech_TB=round(float(e.mean()),4),max=int(e.max()),trong_dao_TB=round(float(e[m].mean()),4),trong_dao_p99=int(np.percentile(e[m],99)),trong_dao_px_tren_20=int((e[m]>20).sum()),trong_dao_px=int(m.sum())))
    print(s,h,ten,' | '.join('%s TB %.3f max %d dao TB %.3f p99 %d >20:%d'%tuple(x[c] for c in ('kenh','lech_TB','max','trong_dao_TB','trong_dao_p99','trong_dao_px_tren_20')) for x in ra[-3:]))
for s in ('Cloth','ArmorUpper','PK','ArmorLower'):
    im=Image.new('1',(2048,2048)); d=ImageDraw.Draw(im)
    for p in Z['uv'].reshape(-1,3,2)[Z['mi']==O.index(s)]: d.polygon([((u%1.0000001)*2048-.5,(1-v)*2048-.5) for u,v in p],fill=1)
    m=np.asarray(im)
    for h in ('BC','N','ORM'):
        so(s,h,'dang dung',G+'models/nhan-vat/textures/Knight/T_%s_%s.png'%(s,h),m); f=C+'/T_%s_%s.png'%(s,h)
        if os.path.exists(f): so(s,h,'cho nhap',f,m)
        f=G+'Luu_tu_nhap/_truoc_A12/T_%s_%s.png'%(s,h)
        if os.path.exists(f): so(s,h,'_truoc_A12',f,m)
with open(G+'kit/reports/A11/03/so_knight_luot2.csv','w',newline='',encoding='utf-8-sig') as f: w=csv.DictWriter(f,ra[0]); w.writeheader(); w.writerows(ra)
