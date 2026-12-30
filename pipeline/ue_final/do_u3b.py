import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import numpy as np, sys; from PIL import Image, ImageFilter
sys.stdout.reconfigure(encoding='utf-8'); V=DVK+'/kit/reports/A21/03/thu/'; L=np.array([.2126,.7152,.0722]); G=['P14_135','P14_180','P14_225','P12_86','P13_48','P13_-94','P15_180']; doc=lambda n:np.asarray(Image.open(V+n+'.png').convert('RGB')).astype(int); import json; K={}
im=Image.new('RGB',(640*5,360*7)); print('goc / mức: NV >250 một kênh | NV sáng >235 | NV TB || nền <12 | nền TB')
for r,g in enumerate(G):
    n=doc(g+'_nen'); s=doc(g+'_m4'); m=np.asarray(Image.fromarray(((np.abs(s-n).max(2)>22)*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5)))>0; hop=np.zeros_like(m); hop[int(.18*m.shape[0]):,int(.24*m.shape[1]):int(.56*m.shape[1])]=1; m&=hop
    for i in range(5):
        a=doc('%s_m%d'%(g,i)); y=a@L; p=a[m]; K['%s_m%d'%(g,i)]=k=[round(100*float((p.max(1)>250).mean()),2),round(100*float((y[m]>235).mean()),2),round(float(y[m].mean()),1),round(100*float((y[~m]<12).mean()),1),round(float(y[~m].mean()),1)]; print(g,'m%d'%i,k); im.paste(Image.fromarray(a.astype(np.uint8)).resize((640,360),3),(i*640,r*360))
im.save(V+'bang.jpg',quality=88); json.dump(K,open(V+'do.json','w'),indent=0)
