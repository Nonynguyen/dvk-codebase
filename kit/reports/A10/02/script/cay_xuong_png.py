# cay xuong doc tu UE (ue_cay_xuong.json) -> cay_xuong_ue.png
import json,sys
from PIL import Image,ImageDraw,ImageFont
d=json.load(open('ue_cay_xuong.json',encoding='utf8'))['than']; c=d['cha']; W={q['ten']:q['the_gioi_cm'] for q in d['xuong']}; con={}
[con.setdefault(p,[]).append(n) for n,p in c.items()]; L=[]
def di(n,k): L.append((n,k)); [di(x,k+1) for x in con.get(n,[])]
di('root',0); assert len(L)==d['so_xuong']; F=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',15); FT=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',22); H=48; cot=4; w=430; im=Image.new('RGB',(w*cot,H*0+60+(len(L)//cot+1)*21),(24,26,30)); g=ImageDraw.Draw(im); g.text((12,12),'SK_NuHiepSi_Skeleton trong UE 5.9: %d xương, 1 gốc. Số là vị trí x, y, z (cm) ở tư thế gốc.'%len(L),fill=(235,235,235),font=FT); m=len(L)//cot+1
for i,(n,k) in enumerate(L):
    x,y=12+(i//m)*w,56+(i%m)*21; phu=n.startswith(('skirt','cape','chain','star','hair')); g.text((x+min(k,14)*11,y),n,fill=(255,170,90) if phu else (140,190,255),font=F); g.text((x+300,y),'%.0f %.0f %.0f'%tuple(W[n]),fill=(150,150,150),font=F)
im.save('cay_xuong_ue.png')
