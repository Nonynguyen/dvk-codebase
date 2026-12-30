"""bake_log.csv: moi mesh x moi map. Do thong ke map tren dung vung UV cua mesh. Chay trong thu muc co tgn.npz, rig.npz, dl_*.json, lib.py, uvcheck.py"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import csv,json,os,sys,numpy as np
sys.path.insert(0,'.')
from PIL import Image
from lib import *;from uvcheck import ras
Image.MAX_IMAGE_PIXELS=None;N=1024;M='E:/Model/Ghostblade fix new/02_GEO/Bake/Map/';T=DVK+'/models/nhan-vat/nguon/Armor/';X=DVK+'/models/nhan-vat/textures/'
A='Armor/Armor upper/armor_';L='Armor/Armor downper/armor downper_normal';K='Clothes/clothes_';P='PK/PK_'
MAP={'ArmorUpper':dict(Normal=T+'ArmorUpper_normal_chain.png',AO=T+'ArmorUpper_ao_chain_v3.png',Curvature=T+'ArmorUpper_curve_chain.png',WorldSpaceNormal=M+A+'normalobj.png',Position=M+A+'position.png',Thickness=M+A+'thickness.png'),
'ArmorLower':dict(Normal=M+L+'.png',AO=T+'ArmorLower_ao_v2.png',Curvature=M+L+'_curve.png',WorldSpaceNormal=M+L+'_normalobj.png',Position=M+L+'_position.png',Thickness=M+L+'_thickness.png'),
'Cloth':dict(Normal=M+K+'normal.png',AO=T+'Cloth_ao_v2.png',Curvature=M+K+'curve.png',WorldSpaceNormal=M+K+'normalobj.png',Position=M+K+'position.png',Thickness=M+K+'thickness.png'),
'PK':dict(Normal=M+P+'normal.png',AO=T+'PK_ao_v2.png',Curvature=M+P+'curve.png',WorldSpaceNormal=M+P+'normalobj.png',Position=M+P+'position.png',Thickness=M+P+'thickness.png')}
for s,b in(('Head','Body/body_head_'),('Body','Body/body_body1_')):MAP[s]=dict(Normal=M+b+'normal.png',AO=M+b+'ao.png',Curvature=M+b+'curve.png',WorldSpaceNormal=M+b+'normalobj.png',Position=M+b+'position.png',Thickness=M+b+'thickness.png')
MAP['Eye']=dict(Normal=X+'Skin/T_Eye_N.png',AO=X+'Skin/T_Eye_ORM.png')
Z=np.load('tgn.npz');uv,vi,mi=Z['uv'],Z['vi'].reshape(-1,3),Z['mi'];R,G=load('rig.npz');PN=[str(x) for x in G['part_names']];pt=R['SK']['part'][vi[:,0]];tr=np.arange(len(uv)).reshape(-1,3)
pr={(r['low'],r['set']):r for r in csv.DictReader(open(DVK+'/kit/reports/A06/02/bake_pairs.csv',encoding='utf-8-sig'))};DL={};[DL.update({(s,k):v for k,v in json.load(open('dl_%s.json'%s)).items()}) for s in('Cloth','ArmorLower','ArmorUpper','PK')]
AO7={'giap_mu_ban_tay_00%d_low'%i for i in(1,2,3,4)}|{'giap_mui_chan1_low','phan_V_low','vong_tay_da_low'};rows=[];VS=np.load('../a12/nhin/nhin.npz')['V'].sum(1);NEN={'khan_low','dress_low','armor_dress_low'}
for s in ORDER:
    ms={}
    for k,p in MAP[s].items():
        i=Image.open(p);a=np.asarray(i.convert('RGB').resize((N,N),Image.BOX),'f4');ms[k]=(p,i.size,a)
    q=mi==ORDER.index(s)
    ao2=np.asarray(Image.open(MAP[s]['AO']).convert('RGB').resize((2048,2048),Image.BOX))[:,:,0]
    for p in np.unique(pt[q]):
        n=nm(PN[p]);t=tr[q&(pt==p)];_,ti=ras(uv,t,N,np.arange(len(t)));c=ti>=0;r=pr.get((n,s)) or pr.get((PN[p],s),{});tam=[]
        for k,(f,sz,a) in ms.items():
            e=dict(mesh=n,texture_set=s,map=k,tep=f.replace(DVK+'/',''),rong=sz[0],cao=sz[1],low_da_bake=r.get('low_da_bake',''),high=(r.get('file_high','')+'/'+r.get('object_high','')).strip('/'),lech_low_high_mm=r.get('lech_mm_median',''),px_kiem=int(c.sum()))
            tay=k=='AO' and n in AO7;xich=n=='giap_xich_low' and k in('Normal','AO','Curvature')
            e['cong_cu']='Blender Cycles, bake_ao.py' if tay else 'a11_chain_normal.py (van xich lap)' if xich else 've bang script A12' if s=='Eye' else 'Marmoset Toolbag, bake san cua chu du an'
            e['cach_ghep']='ghep tay tung cap: chi high cua mesh nay, mat lat dung chieu, cage 4 mm, tia 12 mm; ca nhan vat che' if tay else 'khong tu high' if xich or s=='Eye' else 'khong co high rieng' if not r.get('object_high') else 'cap low va high tim lai bang khoang cach hinh hoc; nhom va cage trong tep Marmoset khong doc duoc'
            if k=='AO' and (n in NEN or n=='mieng_vai_tay_low'):e['cong_cu']+='; sua bang ao_hai_mat.py';e['cach_ghep']+=('; vai mot lop hai mat: cho gan den lay AO mat trong, san 0,35' if n in NEN else '; cho den sai thay bang AO tinh lai tren luoi cuoi')
            if s=='Eye':e.update(low_da_bake='',high='')
            v=a[c]
            if not len(v):e['ket_qua']='UV suy bien, khong co pixel';rows.append(e);continue
            e['tb']=round(float(v[:,0].mean() if k in('AO','Curvature','Thickness') else v.mean()),1);e['do_lech']=round(float(v.std(0).max()),1);phang=e['do_lech']<1.5
            if k=='AO':d=(v[:,0]<10).mean()*100;_,t2=ras(uv,t,2048,np.arange(len(t)));nh=VS[ORDER.index(s)]*(t2>=0);nd=float((nh*(ao2<10)).sum()/max(1,nh.sum())*100);e['nhin_thay_den_pct']=round(nd,1) if nh.sum()>200 else 'khong nhin thay';e['ghi_so']='den duoi 10: %.1f%%'%d;e['ket_qua']='Loi: nhin thay den' if nh.sum()>200 and nd>5 else 'Dat'
            elif k=='Normal':
                h=DL.get((s,PN[p])) or DL.get((s,n));e['ghi_so']='lech high p50/p95: %.2f/%.2f do'%tuple(h) if h and not phang and not xich and not(s=='PK' and h[0]>5) else '';e['ket_qua']='Map phang: luoi tu mang hinh khoi' if phang or (s=='PK' and h and h[0]>5) else 'Dat'
                if s in('Head','Body'):e['ghi_so']='tinh lai theo luoi than moi, lech 0,02 do (A12/01)'
            else:e['ket_qua']='Map phang' if phang else 'Dat'
            rows.append(e)
for k,f,sz,g in(('Normal','T_Sword_N.png',2048,'1'),('AO','T_Sword_ORM.png kenh R',2048,'48'),('ID','mat na trung gian cho a07_04_texture.py',4096,'1'),('Curvature','mat na trung gian cho a07_04_texture.py',4096,'1')):rows.append(dict(mesh='SM_KiemVong',texture_set='Sword',map=k,tep='models/kiem/textures/Sword/'+f if f[0]=='T' else f,rong=sz,cao=sz,low_da_bake='Sword.blend',high='Sword.blend',cong_cu='Blender Cycles, a07_03_bake.py, bake 4096, mau %s'%g,cach_ghep='ghep theo tung nhom bo phan; cage 2,8 mm, tia 7,5 mm (nhom boss 5,5 va 10,5 mm)',ket_qua='Da duyet o A07/01'))
co=['mesh','texture_set','map','tep','rong','cao','low_da_bake','high','cach_ghep','cong_cu','lech_low_high_mm','px_kiem','tb','do_lech','nhin_thay_den_pct','ghi_so','ket_qua'];w=csv.DictWriter(open(DVK+'/kit/reports/A11/02/bake_log.csv','w',newline='',encoding='utf-8-sig'),co);w.writeheader();w.writerows(rows)
import collections;print(len(rows),len({r['mesh'] for r in rows}));[print(k,v) for k,v in sorted(collections.Counter((r['texture_set'],r['map'],r['ket_qua']) for r in rows).items())]
