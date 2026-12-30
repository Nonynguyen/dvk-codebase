# -*- coding: utf-8 -*-
"""Đo màu lưỡi kiếm dọc một đoạn thẳng trên lưỡi (toạ độ pixel ảnh gốc), lấy vùng ±h quanh mỗi điểm. python do_mau.py"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import numpy as np, json; from PIL import Image, ImageDraw
R=DVK+'/kit/reports/'; o=[]; anh=[]
def m(ten,f,a,b,h):
    im=Image.open(R+f).convert('RGB'); x=np.asarray(im,float); p=[(round(a[0]+(b[0]-a[0])*t),round(a[1]+(b[1]-a[1])*t)) for t in np.linspace(0,1,15)]
    v=np.array([x[q-h:q+h+1,r-h:r+h+1].mean((0,1)) for r,q in p]).mean(0); d=ImageDraw.Draw(im)
    for r,q in p: d.rectangle((r-h,q-h,r+h,q+h),outline=(255,0,0))
    anh.append(im.resize((640,360))); o.append(dict(phep=ten,anh=f,rgb=v.round(0).tolist(),R_tru_B=round(float(v[0]-v[2]),1)))
m('den game','A07/03/choi_luoi.png',(500,155),(1000,555),10); m('den trung tinh','A07/03/trung_tinh_luoi.png',(480,175),(1000,590),10)
m('den trung tinh, mat duoi luoi','A07/03/trung_tinh_toan_sau.png',(560,333),(300,560),3)
m('map thu, luoi doc','A10/ue_test2/chem_khi_chay_1.png',(380,445),(300,642),2); m('map thu, luoi ngang','A10/ue_test2/chem_khi_chay_6.png',(330,421),(170,470),2)
c=np.asarray(Image.open(R+'A07/01/sosanh_ricasso.png').convert('RGB'),float)
for n,b in (('concept canh trai',(255,300)),('concept canh phai',(440,500))): v=c[900:1500,b[0]:b[1]].mean((0,1)); o.append(dict(phep=n,anh='A07/01/sosanh_ricasso.png',rgb=v.round(0).tolist(),R_tru_B=round(float(v[0]-v[2]),1)))
bc=np.asarray(Image.open(DVK+'/models/kiem/textures/Sword/T_Sword_BC.png').convert('RGB'),float).reshape(-1,3); v=bc[(bc[:,0]<bc[:,2])&(bc.sum(1)>150)].mean(0); o.append(dict(phep='T_Sword_BC vung thep',rgb=v.round(0).tolist(),R_tru_B=round(float(v[0]-v[2]),1)))
json.dump(o,open(R+'A07/03/do_mau_luoi.json','w',encoding='utf8'),indent=1); [print(x['phep'],x['rgb'],x['R_tru_B']) for x in o]
w=Image.new('RGB',(1920,720)); [w.paste(i,(k%3*640,k//3*360)) for k,i in enumerate(anh)]; w.save(R+'A07/03/diem_do_mau.png')
