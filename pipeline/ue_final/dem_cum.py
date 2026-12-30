# U6: cụm trong khung nhìn (FOV 75, máy sau lưng 3 m) và khoảng cách từ nhân vật tới cụm
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import json,math,csv
D=DVK+'/'; W=json.load(open(D+'models/moi-truong/bo-tri/placements_weapons.json')); R=[(float(r['ue_x_cm']),float(r['ue_y_cm'])) for r in csv.DictReader(open(D+'kit/reference/route.csv',encoding='utf-8-sig'))]
for i in range(10,15):
  p=R[i]
  for nm,q in (('toi',R[i+1]),('lui',R[i-1])):
    t=math.atan2(q[1]-p[1],q[0]-p[0]); c=(p[0]-300*math.cos(t),p[1]-300*math.sin(t)); g={}
    for w in W:
      a=abs((math.atan2(w['y']-c[1],w['x']-c[0])-t+math.pi)%(2*math.pi)-math.pi); d=math.dist(p,(w['x'],w['y']))/100
      if a<math.radians(36) and d<30: g.setdefault(w['group'],[]).append(d)
    print('P%d %s %d:'%(i+1,nm,round(math.degrees(t))),', '.join('%s %d món %.0f m'%(k,len(v),sum(v)/len(v)) for k,v in sorted(g.items(),key=lambda z:sum(z[1])/len(z[1]))))
