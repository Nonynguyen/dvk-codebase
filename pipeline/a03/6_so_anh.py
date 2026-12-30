# -*- coding: utf-8 -*-
"""So hai ảnh UE cùng góc, nhám 0,25 và 0,75. python 6_so_anh.py <thư mục báo cáo>"""
import sys, json, numpy as np
from PIL import Image, ImageDraw, ImageFont
R=sys.argv[1]+'/'; a,b=[np.asarray(Image.open(R+f'nham_{k}.png').convert('RGB'),float) for k in('025','075')]
L=lambda x:x@[.2126,.7152,.0722]; s=(slice(318,455),slice(270,1025)); m=np.ones(a.shape[:2],bool); m[295:490,250:1045]=False; d=np.abs(a-b).mean(2)
r={n:dict(sang_nhat=round(float(L(x)[s].max()),1),toi_nhat=round(float(L(x)[s].min()),1),chenh=round(float(np.ptp(L(x)[s])),1)) for n,x in(('nham_025',a),('nham_075',b))}
r['lech_TB']=dict(trong_dai=round(float(d[s].mean()),2),ngoai_dai=round(float(d[m].mean()),4),ngoai_dai_lon_nhat=round(float(d[m].max()),2)); json.dump(r,open(R+'so_sanh_anh.json','w'),indent=1); print(r)
w=Image.new('RGB',(1280,400),(20,20,20)); f=ImageFont.truetype('arial.ttf',22)
for i,(k,t) in enumerate((('025','Painter xuất, nhám 0,25'),('075','Painter xuất, nhám 0,75'))): w.paste(Image.open(R+f'nham_{k}.png').convert('RGB').resize((640,360)),(i*640,40)); ImageDraw.Draw(w).text((i*640+12,8),t,fill=(240,)*3,font=f)
w.save(R+'so_sanh.png')
