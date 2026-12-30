"""Đóng gói nền và đường kiếm cho trang mockup: nen.js"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import re,json,base64,io,sys
from PIL import Image
D=DVK+'/kit/reports/FX_HEAVY/'; out={}
for v in ('ben','sau'):
    log=open(D+f'Nen_{v}/log.txt',encoding='utf8',errors='ignore').read(); S={}
    for m in re.finditer(r'FXPLATE\|(\d+)\|(\w+)\|([\d.]+)\|([\d.]+)\|(\S+)',log):
        S.setdefault(m[2],[]).append([int(m[1]),float(m[3]),float(m[4]),[[float(x) for x in p.split(',')] for p in m[5].split(';') if p]])
    a=min(x[0][0] for x in S.values())-8; b=max(x[-1][0] for x in S.values())+4; fr=[]
    for i in range(a,b+1):
        im=Image.open(D+f'Nen_{v}/khung/MovieFrame{i:05d}.png').convert('RGB').resize((960,540),Image.LANCZOS); q=io.BytesIO(); im.save(q,'JPEG',quality=80); fr.append(base64.b64encode(q.getvalue()).decode())
    out[v]=dict(a=a,b=b,don=[dict(ten=k,kh=x) for k,x in S.items()],fr=fr); print(v,a,b,{k:(x[0][0],x[-1][0],len(x[0][3])) for k,x in S.items()})
open(D+'mockup_lua/nen.js','w').write('window.NEN='+json.dumps(out,separators=(',',':'))+';')
