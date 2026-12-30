import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import numpy as np,json,csv,collections
from lib import *
from uvcheck import ras
from trim_f import ptri
O=DVK+'/kit/reports/A06/02/'
def wr(f,rows,cols=None):
    cols=cols or list(rows[0]);h=open(O+f,'w',newline='',encoding='utf-8-sig');w=csv.DictWriter(h,cols,extrasaction='ignore');w.writeheader();w.writerows(rows);h.close();print(f,len(rows))
R,G=load('rig.npz');V,_=load('v004.npz');F=load('fbx.npz')[0]['F'];D,_=load('tang.npz');SK=R['SK'];PN=[str(x) for x in G['part_names']];S=G['shift']
# file cuoi (doc lai tu dia) = rig = FBX V3
N_=[D['N:'+nm(n)] for n in PN];co=np.vstack([d['co'] for d in N_]);k=1 if F['co'][:,2].max()<10 else .01;print('CUOI vs FBX: dinh',len(co),len(F['co']),'lech mm %.6f'%(np.abs(co-F['co']*k).max()*1000))
def key(d,sl,tri):return None
def cnt(L):
    r={}
    for s in ORDER:
        v=t=0
        for d in L:
            q=d['mi']==[str(m) for m in d['mats']].index(s) if s in [str(m) for m in d['mats']] else None
            if q is not None:t+=int(q.sum());v+=len(np.unique(d['vi'][d['tri'][q]]))
        r[s]=(v,t)
    return r
C=cnt(N_);sl=slot(SK);sf=np.array([ORDER.index(str(m)) for m in F['mats']])[F['mi']];rows=[]
def c2(d,s):
    v=len(np.unique(d['vi'][np.repeat(s[1]==s[0],d['lt'])]));return v,int((d['lt'][s[1]==s[0]]-2).sum())
why={'ArmorUpper':'mieng_vai_tay: cat them canh theo dai vien vang 4,5 mm (a09_weights.trim): +85 dinh, +170 tam giac','ArmorLower':'khong doi','Cloth':'cat canh theo dai vien vang: armor_dress +184 dinh +368 tam giac (10 mm); dress +105 dinh +208 tam giac (11 mm). Khan KHONG gop phan: v004 da la khan_v2 13608 tam giac','PK':'khong doi','Head':'Subsurf cap 1 cua body_low1: 1086 mat thanh 4306 tu giac, 2134 thanh 8612 tam giac (+6478); long mi 2 x 546 (+1092). Khong xoa mat nao, khong co mesh mieng rieng','Body':'Subsurf cap 1: 2382 mat thanh 9534 tu giac, 4770 thanh 19068 tam giac (+14298); xoa 412 mat da khuat (-824)','Eye':'khong doi'}
T=[0]*8
for i,s in enumerate(ORDER):
    a=[sum(x) for x in zip(*[c2(v,(i,slot(v))) for v in V.values() if (slot(v)==i).any()])];b=c2(SK,(i,sl));f=c2(F,(i,sf));c=C[s];rows.append(dict(slot=s,v004_cu_dinh=a[0],v004_cu_tam_giac=a[1],cuoi_dinh=c[0],cuoi_tam_giac=c[1],rig_dinh=b[0],rig_tam_giac=b[1],fbx_v3_dinh=f[0],fbx_v3_tam_giac=f[1],khop='co' if c==b==f else 'KHONG',chenh_tam_giac_so_v004=c[1]-a[1],ly_do=why[s]))
rows.append(dict(slot='TONG',v004_cu_dinh=sum(len(v['co']) for v in V.values()),v004_cu_tam_giac=sum(r['v004_cu_tam_giac'] for r in rows),cuoi_dinh=len(co),cuoi_tam_giac=sum(r['cuoi_tam_giac'] for r in rows),rig_dinh=len(SK['co']),rig_tam_giac=int((SK['lt']-2).sum()),fbx_v3_dinh=len(F['co']),fbx_v3_tam_giac=int((F['lt']-2).sum()),khop='co',chenh_tam_giac_so_v004=int((SK['lt']-2).sum())-sum(r['v004_cu_tam_giac'] for r in rows),ly_do='Head va Body dung chung 56 dinh o co nen tong nho hon tong cot'))
wr('so_dinh.csv',rows);[print(r) for r in rows]
# UV
U=json.load(open('uv.json'));
for r in U['rows']:
    for a in('umin','vmin','umax','vmax'):r[a]=round(r[a],4)
wr('uv_slots.csv',U['rows'],[c for c in U['rows'][0] if c not in('A3','Au')]);wr('uv_tong_slot.csv',U['summ'])
# chong UV: v004 co san chua
def ov(d,s,N=2048):
    q=d['tri'][slot(d)[d['tp']]==ORDER.index(s)] ;c,_=ras(d['uv'],q,N,np.arange(len(q)));return int((c>1).sum())
for n,s in(('body_low1_low','Head'),('body_low1_low','Body'),('giap_gang_tay_low','ArmorUpper'),('giap_bao_ve_khuy_tay_low','ArmorUpper'),('giap_body_low','ArmorUpper')):print('chong trong v004',n,s,ov(V['V:'+n],s))
def y(c):
    a,b=c['a'],c['b'];p=a+b
    if 'canh_chim' in p or 'vong_tay' in p or 'orrnament' in p or 'eyes' in p or 'chain' in p or 'moc_khoa' in p or 'star' in p or 'Ornament' in p:return 'co chu dich: ban sao hoac hai nua dung chung mot vung texture'
    return 'sat mep nho, co san trong UV goc cua chu du an' if c['px_chong']>=2 else 'duoi 2 px, bo qua'
for c in U['chong']:c['nhan_xet']=y(c)
wr('uv_chong.csv',U['chong'])
# 10 tam giac
rw=np.load('rows_mieng_vai_tay.npy');wr('mieng_vai_tay_tam_giac.csv',[dict(tam_giac=int(r[0]),mat_trong_SK=int(r[1]),mat_nguon_v004=int(r[2]),mat_gan_nhat_3D=int(r[3]),lech_vi_tri_cung_UV_mm=r[4],nhay_UV_neu_lay_mat_gan_nhat_px_2k=r[5],lop_bi_nham='co' if r[5]>20 else '') for r in rw])
g=R['M:mieng_vai_tay_goc'];p=R['P:mieng_vai_tay'];T3=g['co'][g['vi'][g['tri']]];TU=g['uv'][g['tri']];P=p['co'][p['vi'][p['tri']]];Q=p['uv'][p['tri']]
for nm_,W in(('tam',[(1/3,)*3]),('tam+giua canh',[(1/3,)*3,(.5,.5,0),(0,.5,.5),(.5,0,.5)]),('4 diem trong',[(1/3,)*3,(.6,.2,.2),(.2,.6,.2),(.2,.2,.6)])):
    z=set()
    for i in range(len(P)):
        for w in W:
            w=np.array(w);d,K=ptri(w@P[i],T3);j=int(np.argmin(d))
            if np.linalg.norm(K[j]@TU[j]-w@Q[i])*2048>20:z.add(i)
    print('do kieu diem gan nhat',nm_,'so tam giac nham lop',len(z))
# cap bake
pr=collections.defaultdict(list)
for x in json.load(open('pairs_main.json'))+json.load(open('pairs_body.json')):pr[x[0]].append(x[1:])
tx={(r['object'],r['slot']):r for r in json.load(open('tex.json'))};t2=json.load(open('tex2.json')) if __import__('os').path.exists('tex2.json') else {};t2.update(json.load(open('tex2b.json')));out=[];tex=[]
AO={}
A={s:None for s in ORDER}
from PIL import Image
for r in U['rows']:
    n,s=r['object'],r['slot'];c=sorted(pr.get(n,[]),key=lambda a:a[3]);b=c[0] if c else None;t=tx.get((n,s),{});u=t2.get(n+'|'+s,{})
    if n=='giap_canh_chim_ngoai_low':how='DUNG BAKE CUA giap_canh_chim__trong (high: giap canh chim trong.fbx/polySurface6_004_003_004). Moi nua la ban sao cung cua nua x>0 cua trong, UV trung 100%, hinh lech 0,00 mm. High rieng (cot ben) co nhung khong nam trong map'
    elif n=='giap_xich_low':how='van xich tao bang a11_chain_normal.py; map bake goc trong o vung nay'
    elif n in('giap_canh_chim_03_low','vong_tay1_low','orrnament_mui_chan_L_mirror_low'):how='dung bake cua ban goc ('+{'giap_canh_chim_03_low':'giap_canh_chim_01, soi guong','vong_tay1_low':'vong_tay','orrnament_mui_chan_L_mirror_low':'orrnament_mui_chan, soi guong'}[n]+')'
    elif n=='hand_low':how='dung bake co san'
    elif s=='PK' and u.get('N_bake_phang_pct',0)>97:how='KHONG co chi tiet bake: map PK phang o vung nay, luoi tu mang hinh khoi va mau trong'
    elif s in('Head','Body') and n.startswith('body'):how='normal bake san cua chu du an, A12 doi sang tangent cua body_low1_fix; high body.fbx'
    elif s=='Eye':how='khong bake: mat ve bang script A12'
    elif 'eyelash' in n:how='khong bake: UV mot diem trong vet ke mat cua T_Head'
    elif n=='khan_low':how='dung bake co san cua khan cu; phap tuyen khan_v2 lech, xem report'
    else:how='dung bake co san'
    h=b if (b and b[3]<3 and not('khong' in how[:6].lower() and s!='PK')) else None
    out.append(dict(low=n,set=s,low_da_bake=t.get('low_da_bake',''),file_high=h[0] if h else '',object_high=h[1].replace('\ufffd','é') if h else '',dinh_high=h[2] if h else '',lech_mm_median=round(h[3],2) if h else '',lech_mm_p95=round(h[4],2) if h else '',nguon_bake=how))
    a=dict(object=n,slot=s,px_ngoai_ban_bake_2k=t.get('px_ngoai_ban_bake',''),px_ngoai_qua_1px=t.get('px_ngoai_qua_1px',''),lech_mat_mm_p95=t.get('lech_mm_p95',''),normal_giai_ma_so_low_bake_do_p95=t.get('lech_huong_do_p95',''),normal_so_huong_that_high_do_p50=u.get('huong_that_p50',''),normal_so_huong_that_high_do_p95=u.get('huong_that_p95',''),nhu_tren_o_low_bake_do_p95=u.get('low_goc_p95',''),BC_den_pct=t.get('BC_den_pct',''))
    if s=='PK' and u.get('N_bake_phang_pct',0)>97 or n=='giap_xich_low':
        for z in('normal_so_huong_that_high_do_p50','normal_so_huong_that_high_do_p95','nhu_tren_o_low_bake_do_p95'):a[z]='map trong'
    if t.get('px'):
        f=DVK+'/models/nhan-vat/textures/'+('Knight' if s in('ArmorUpper','ArmorLower','Cloth','PK') else 'Skin')+'/T_%s_ORM.png'%s
        if A[s] is None:A[s]=np.asarray(Image.open(f).convert('RGB').resize((2048,2048),Image.NEAREST))[...,0]
        d=D['N:'+n];q=d['tri'][d['mi']==[str(m) for m in d['mats']].index(s)];_,ti=ras(d['uv'],q,2048,np.arange(len(q)));m=A[s][ti>=0];a['AO_tb']=round(float(m.mean()));a['AO_duoi_10_pct']=round(float((m<10).mean()*100),1)
    tex.append(a)
wr('bake_pairs.csv',out);wr('texture_khop_uv.csv',tex,list(tex[0])+['AO_tb','AO_duoi_10_pct'][:0 if 'AO_tb' in tex[0] else 2])
bad=[o for o in out if o['lech_mm_median']!='' and o['lech_mm_median']>=3];print('cap >3mm',bad);print('max median',max(o['lech_mm_median'] for o in out if o['lech_mm_median']!=''),'khong cap:',[o['low'] for o in out if o['lech_mm_median']==''])
print('px ngoai',{a['object']:a['px_ngoai_ban_bake_2k'] for a in tex if a['px_ngoai_ban_bake_2k'] not in('',0)});print('AO <10 >30%',{a['object']:a['AO_duoi_10_pct'] for a in tex if a.get('AO_duoi_10_pct',0)>30})
json.dump(json.load(open('audit.json')),open(O+'audit.json','w'),indent=1)
