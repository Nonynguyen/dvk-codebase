import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import numpy as np
from PIL import Image,ImageDraw,ImageFont
z=np.load('shots/ao4.npz');F=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',22);n=520;tm=lambda a:(255*np.clip(1-np.exp(-1.6*a),0,1)**(1/2.2)).astype('u1');T=['Mu bàn tay','Mũi giày','Mảnh chữ V','Vòng tay da'];C=['Trước (AO đang dùng)','Sau (AO mới)','Kênh AO trước','Kênh AO sau']
im=Image.new('RGB',(4*n,4*n+40),(24,24,26));d=ImageDraw.Draw(im)
for j,c in enumerate(C):d.text((j*n+10,5),c,font=F,fill='white')
for i in range(4):
    s,w,a,b=[z['%d_%d'%(i,k)] for k in range(4)];g=lambda x:np.repeat((np.clip(x,0,1)*255).astype('u1'),3,2)
    for j,p in enumerate((tm(s+w*a),tm(s+w*b),g(a),g(b))):im.paste(Image.fromarray(p).resize((n-4,n-4),Image.LANCZOS),(j*n,40+i*n))
    d.text((10,48+i*n),T[i],font=F,fill=(255,210,90))
im.save(DVK+'/kit/reports/A06/03/ao_truoc_sau.png')
