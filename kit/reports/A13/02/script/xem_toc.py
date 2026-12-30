# đọc toc_tung_khung.csv: khung nào thân được vẽ mà tóc không; động tác có thật sự chạy không (đầu hạ); LOD đổi ở đâu
import csv,sys
R=list(csv.DictReader(open(sys.argv[1]))); print('khung',len(R))
for l in dict.fromkeys(r['luot'] for r in R):
    q=[r for r in R if r['luot']==l]; m=[int(r['khung']) for r in q if r['than_ve']=='1' and r['toc_ve']=='0']; z=[float(r['dau_z']) for r in q]; c=[float(r['cach_dau_cm']) for r in q]; d=[(a['lod'],b['lod'],b['cach_dau_cm']) for a,b in zip(q,q[1:]) if a['lod']!=b['lod']]
    print('%-24s %3d khung | dau z %.0f..%.0f | may cach dau %.0f..%.0f cm | MAT TOC %d %s | doi LOD %s'%(l,len(q),min(z),max(z),min(c),max(c),len(m),(m[0],m[-1]) if m else '',d[:8]))
