"""U3 bản chốt: vùng nhân vật (khác khung không người) và điểm tối <12; P12/P13/P15 lấy từ kit/reports/A19/04 (sau) và A21/03/thu (m0 trước, m1 bản 00:21)."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import numpy as np, sys, json; from PIL import Image, ImageFilter
sys.stdout.reconfigure(encoding='utf-8'); R=DVK+'/kit/reports/'; L=np.array([.2126,.7152,.0722]); doc=lambda n:np.asarray(Image.open(R+n+'.png').convert('RGB')).astype(int); K={}
im=Image.new('RGB',(480*8,270*3)); ca=Image.new('RGB',(400*8,520*3))
for i,y in enumerate(range(0,360,45)):
    s,n=doc('A21/03/sau_%03d'%y),doc('A21/03/nen_%03d'%y); m=np.asarray(Image.fromarray(((np.abs(s-n).max(2)>22)*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5)))>0; hop=np.zeros_like(m); hop[int(.18*m.shape[0]):,int(.24*m.shape[1]):int(.56*m.shape[1])]=1; m&=hop
    for j,(ten,f) in enumerate((('truoc','A21/02/u3/truoc_%03d'),('ban_0021','A21/02/u3/sau_%03d'),('chot','A21/03/sau_%03d'))):
        a=doc(f%y); p=a[m]; g=a@L; K['P14_%03d_%s'%(y,ten)]=k=dict(tren250_mot_kenh=round(100*float((p.max(1)>250).mean()),2),tren250_ca_ba=round(100*float((p.min(1)>250).mean()),3),sang_tren235=round(100*float((g[m]>235).mean()),2),khung_duoi12=round(100*float((g<12).mean()),1)); print(y,ten,list(k.values()))
        q=Image.fromarray(a.astype(np.uint8)); im.paste(q.resize((480,270),3),(i*480,j*270)); ca.paste(q.crop((560,330,960,850)),(i*400,j*520))
im.save(R+'A21/03/bang_360.jpg',quality=88); ca.save(R+'A21/03/can_360.jpg',quality=88)
for t,g in (('P12_toi','P12_86'),('P13_toi','P13_48'),('P13_lui','P13_-94'),('P15_lui','P15_180')):
    v=[round(100*float((doc(f)@L<12).mean()),1) for f in ('A21/03/thu/%s_m0'%g,'A21/03/thu/%s_m1'%g,'A19/04/'+t)]; K[t+'_duoi12']=v; print(t,'duoi 12: truoc, 00:21, chot',v)
json.dump(K,open(R+'A21/03/do.json','w'),indent=0)
