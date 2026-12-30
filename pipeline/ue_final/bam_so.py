"""bam_so.py <a> <b> [c]: so hai lượt quay có -DVKFXBam trong kit/reports/FX_HEAVY/bam (a, b); c là lượt lặp lại của a để biết độ lệch tự nhiên.
Hai lượt của cùng một bản code không trùng từng bit (máy quay lệch cỡ 0,1 px, tệp tiếng chọn ngẫu nhiên), nên so số chứ không so mã băm."""
import re,sys,os,glob
import numpy as np
from PIL import Image
R='kit/reports/FX_HEAVY/bam/'
def doc(n):
    d={}; vet=[]
    for l in open(f'{R}{n}/log.txt',encoding='utf8',errors='ignore'):
        m=re.search(r'BAM (lua|nhip|net|tieng)\|(\d+)\|(.*)',l)
        if m: d.setdefault((m[1],int(m[2])),[]).append(m[3].strip().split('|'))
        m=re.search(r'((?:LightFX AS_|HeavyFX dinh|Lua vu khi|Lua AS_|NetChem ).*)',l)
        if m: vet.append(re.sub(r'hat \d+|nghieng [\d.]+','',m[1].strip()))
    return d,vet
def so(a,b):
    (A,VA),(B,VB)=doc(a),doc(b); print(f'== {a} / {b}')
    fr=lambda D,l:{k for k in D if k[0]==l}
    for l in('lua','net','nhip','tieng'): print(f'  {l}: {len(fr(A,l))} khung, chi mot ben {len(fr(A,l)^fr(B,l))}',end=';')
    print()
    ch=sorted(fr(A,'lua')&fr(B,'lua')); so_=lambda x:[float(v) for g in x[3:] for v in g.split()]
    n=[abs(int(A[k][0][0])-int(B[k][0][0])) for k in ch]; t=[abs(float(A[k][0][2])-float(B[k][0][2]))/max(1,float(A[k][0][2])) for k in ch]
    M=np.array([np.abs(np.array(so_(A[k][0]))-np.array(so_(B[k][0]))) for k in ch])
    if ch: print('  lua: so dinh lech %d khung (toi da %d tren %d), tong toa do lech toi da %.4f%%; nung/quang/chay/giat lech toi da %.5f; vi tri luoi %.2f px'%(sum(x>0 for x in n),max(n),max(int(A[k][0][0]) for k in ch),100*max(t),M[:,:9].max(),M[:,9:13].max()))
    ch=sorted(fr(A,'nhip')&fr(B,'nhip')); print('  nhip don, khung, rung, sang: lech toi da %.5f'%max([max(abs(float(x)-float(y)) for i,(x,y) in enumerate(zip(A[k][0],B[k][0])) if i!=4) for k in ch] or [0]))
    # tiếng: cùng khung, cùng nhóm, cùng âm lượng (tệp trong nhóm và ±3% cao độ là ngẫu nhiên)
    g=lambda D:[(k[1],x[0].replace('lua_chay','chay'),x[2],x[4]) for k in sorted(fr(D,'tieng')) for x in D[k]]
    print('  tieng: %d lan, %s'%(len(g(A)),'giong het nhom, khung, am luong' if g(A)==g(B) else 'KHAC '+str([x for x in zip(g(A),g(B)) if x[0]!=x[1]][:3])))
    # nét trơn: số đỉnh và màu của các lớp 2, 3, 5, 6 không có ngẫu nhiên
    s=lambda D:[(k[1],x[0],x[1]) for k in sorted(fr(D,'net')) for x in D[k] if x[0] in '2356']; print('  net tron: %s'%('giong het' if s(A)==s(B) else 'KHAC'))
    print('  dong su kien: %d, %s'%(len(VA),'giong het' if VA==VB else 'khac '+str([x for x in zip(VA,VB) if x[0]!=x[1]][:2])))
    fa=sorted(glob.glob(f'{R}{a}/khung/*.png')); fb=sorted(glob.glob(f'{R}{b}/khung/*.png')); w=[]
    for p,q in list(zip(fa,fb))[60::6]:
        x,y=(np.asarray(Image.open(v).convert('RGB').resize((640,360)),int) for v in(p,q)); w.append((np.abs(x-y).mean(),os.path.basename(p)))
    print('  anh: %d / %d, lech TB %.3f/255, lon nhat %.3f o %s'%(len(fa),len(fb),np.mean([v[0] for v in w]),*max(w)))
v=sys.argv[1:]
if len(v)>2: so(v[0],v[2])
so(v[0],v[1])
