"""ghep AO moi vao kenh R cua ban sao ORM. args: <thu muc ao_new> <tgn.npz> <rig.npz>"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import numpy as np,sys,os,json,hashlib,shutil
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from lib import *;from uvcheck import ras
AO,TG,RG=sys.argv[1:4];K=DVK+'/models/nhan-vat/textures/';O=K+'ORM_ao_moi/';os.makedirs(O,exist_ok=True);N=2048;Z=np.load(TG);uv,vi,mi=Z['uv'],Z['vi'].reshape(-1,3),Z['mi'];R,G=load(RG);PN=[str(x) for x in G['part_names']];pt=R['SK']['part'][vi[:,0]];tr=np.arange(len(uv)).reshape(-1,3)
G7={'ArmorUpper':['giap_mu_ban_tay_00%d'%i for i in(1,2,3,4)],'ArmorLower':['giap_mui_chan1','phan_V'],'Cloth':[],'PK':['vong_tay_da']};rep={};sha=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest()
for s,ns in G7.items():
    src=K+'Knight/T_%s_ORM.png'%s;dst=O+'T_%s_ORM.png'%s
    if not ns:continue
    im=Image.open(src);assert im.mode=='RGB' and im.size==(N,N);a=np.asarray(im).copy();b=a.copy();q=mi==ORDER.index(s);ids=np.array([PN.index(n) for n in ns]);_,own=ras(uv,tr[q],N,pt[q]);khac=(own>=0)&~np.isin(own,ids);val=np.full((N,N),np.nan,'f8')
    for n in ns:
        z=np.load(AO+'/'+n+'.npz');m=np.isfinite(z['ao'])&~khac;val[m]=z['ao'][m]
    core=np.isfinite(val)
    # vien dem: lan ra o trong, dua cung cac mesh khac (ai gan hon thi giu)
    lab=np.where(core,1,np.where(khac,2,0))
    for k in range(24):
        L=lab.copy();V=val.copy()
        for ax,sh in((0,1),(0,-1),(1,1),(1,-1)):
            r=np.roll(lab,sh,ax);v=np.roll(val,sh,ax);z=(L==0)&(r>0);L[z]=r[z];V[z]=v[z]
        lab,val=L,V
    w=lab==1;b[:,:,0][w]=np.clip(np.rint(val[w]*255),0,255);Image.fromarray(b).save(dst,optimize=False);c=np.asarray(Image.open(dst));d=c!=a
    rep[s]=dict(doi_R=int(d[:,:,0].sum()),doi_G=int(d[:,:,1].sum()),doi_B=int(d[:,:,2].sum()),R_doi_trong_mesh_khac=int((d[:,:,0]&khac).sum()),R_doi_ngoai_vung_cho_phep=int((d[:,:,0]&~w).sum()),px_loi=int(core.sum()),px_vien=int((w&~core).sum()),mesh={n:dict(truoc=[round(float(a[:,:,0][own==PN.index(n)].mean()),1),round(float((a[:,:,0][own==PN.index(n)]<10).mean()*100),1)],sau=[round(float(c[:,:,0][own==PN.index(n)].mean()),1),round(float((c[:,:,0][own==PN.index(n)]<10).mean()*100),1)]) for n in ns},sha_cu=sha(src),sha_moi=sha(dst),mode=Image.open(dst).mode)
    print(s,json.dumps({k:v for k,v in rep[s].items() if 'sha' not in k}))
json.dump(rep,open(DVK+'/kit/reports/A06/03/ao_ghep.json','w'),indent=1)
