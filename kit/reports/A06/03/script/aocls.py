import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import numpy as np,os
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
M='E:/Model/Ghostblade fix new/02_GEO/Bake/Map/';K=DVK+'/models/nhan-vat/textures/Knight/T_%s_ORM.png';N=1024
A2={'ArmorUpper':'Armor/Armor upper/armor_ao2.png','ArmorLower':'Armor/Armor downper/armor downper_normal_ao2.png','Cloth':'Clothes/clothes_ao2.png','PK':'PK/PK_ao2.png'}
rs=lambda p:np.asarray(Image.open(p).convert('RGB').resize((N,N),Image.BOX),'f4')[:,:,0]
sl=lambda n:'PK' if 'vong_tay_da' in n else 'Cloth' if 'dress' in n or 'khan' in n else 'ArmorLower' if any(k in n for k in('mui_chan','phan_V','cao_got','co_chan','giap_chan','bap_chan')) else 'ArmorUpper'
O={s:rs(K%s) for s in A2};X={}
for s,p in A2.items():
    try:X[s]=rs(M+p)
    except Exception as e:print(s,e);X[s]=O[s]*np.nan
print('mesh | goc tb, %<10 | canh that tb | trong vung den: AO that tb, % that >0.3, %>0.5 | ao2 tb, %<10 | tuong quan goc-that')
for f in sorted(os.listdir('scao')):
    n=f[:-4];r=np.load('scao/'+f);m=r>=0;s=sl(n);o=O[s][m];t=r[m];d=o<10;a=X[s][m]
    print('%-28s %5.0f %5.1f | %.2f | %.2f %5.1f %5.1f | %5.0f %5.1f | %.2f'%(n,o.mean(),d.mean()*100,t.mean(),t[d].mean() if d.any() else 0,(t[d]>.3).mean()*100 if d.any() else 0,(t[d]>.5).mean()*100 if d.any() else 0,a.mean(),(a<10).mean()*100,np.corrcoef(o,t)[0,1] if o.std()>0 else 0))
