import numpy as np
def load(f):
    z=np.load(f);D={};G={}
    for k in z.files:
        if '|' in k:a,b=k.rsplit('|',1);D.setdefault(a,{})[b]=z[k]
        else:G[k]=z[k]
    return D,G
def psize(d):return d['lt']
def nm(n):n=n.replace('.','_');return n if n.endswith('_low') else n+'_low'
ORDER=['ArmorUpper','ArmorLower','Cloth','PK','Head','Body','Eye']
OLD={'armor_upper1':'ArmorUpper','blinn35':'ArmorUpper','blinn29':'ArmorLower','blinn34':'Cloth','blinn31':'PK','head':'Head','body1':'Body','eyes1':'Eye'}
def slot(d):
    M=[str(m) for m in d['mats']];M=[m[2:] if m.startswith('M_') else OLD.get(m.split('.')[0],m.split('.')[0]) for m in M];return np.array([ORDER.index(m) for m in M])[d['mi']]
def fuv(d,i):s=d['ls'][i];return d['uv'][s:s+d['lt'][i]]
def fv(d,i):s=d['ls'][i];return d['vi'][s:s+d['lt'][i]]
