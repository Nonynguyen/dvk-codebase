import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys;sys.path.insert(0,DVK+r'/pipeline')
import sp91,json
b=sp91.busy();print(b)
r=sp91.py('''
import substance_painter.ui as ui
from PySide2 import QtWidgets,QtCore
w=ui.get_main_window();out={}
out["ui"]=[n for n in dir(ui) if not n.startswith("_")]
acts=[(a.objectName(),a.text(),a.isEnabled(),a.shortcut().toString()) for a in w.findChildren(QtWidgets.QAction) if a.text() or a.objectName()]
out["n"]=len(acts)
out["layer"]=[a for a in acts if any(k in (a[0]+a[1]).lower() for k in ("layer","fill","mask","smart","effect","generator","undo","group"))]
out["docks"]=[(d.objectName(),d.windowTitle(),d.isVisible()) for d in w.findChildren(QtWidgets.QDockWidget)]
out["btn"]=[(b.objectName(),b.toolTip()[:60],b.isVisible(),type(b).__name__) for b in w.findChildren(QtWidgets.QAbstractButton) if any(k in (b.objectName()+b.toolTip()).lower() for k in ("layer","fill","mask","smart","effect","folder"))]
dk=[d for d in w.findChildren(QtWidgets.QDockWidget) if "layer" in (d.objectName()+d.windowTitle()).lower()]
def tree(x,d=0):
    r=[]
    for c in x.children():
        if isinstance(c,QtWidgets.QWidget):
            r.append("  "*d+c.metaObject().className()+" #"+c.objectName()+(" vis" if c.isVisible() else ""))
            if d<7:r+=tree(c,d+1)
    return r
out["tree"]=[t for d in dk for t in tree(d)][:90]
result=out''')
for k,v in r.items():
    print('==',k)
    if isinstance(v,list):
        for x in v:print('  ',x)
    else:print(v)
