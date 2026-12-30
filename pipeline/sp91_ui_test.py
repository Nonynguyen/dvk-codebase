import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys,time;sys.path.insert(0,DVK+r'/pipeline')
import sp91
assert sp91.busy()['path'].endswith('MCP_probe.spp')
H='''
import substance_painter.ui as ui
from PySide2 import QtWidgets,QtCore
w=ui.get_main_window()
F=lambda n,t=QtWidgets.QWidget:w.findChild(t,n)
'''
print(sp91.py(H+"ui.switch_to_mode(ui.UIMode.Edition)\nresult=str(ui.get_current_mode())"));time.sleep(3)
S=H+'''
lv=F("LayersStackView",QtWidgets.QDockWidget)
b=[x for x in w.findChildren(QtWidgets.QToolButton) if x.objectName()=="%s"][0]
result=[b.isVisible(),b.isEnabled()]
QtCore.QTimer.singleShot(0,b.click)
'''
print('fill',sp91.py(S%'addFillLayer'));time.sleep(2)
R=H+'''
docks={d.objectName():d for d in w.findChildren(QtWidgets.QDockWidget)}
out={}
for n in ("LayersStackView","Tool"):
    d=docks[n];out[n]=[d.isVisible(),d.width(),d.height(),d.grab().save(params["dir"]+"/ui_"+params["tag"]+"_"+n+".png")]
lv=docks["LayersStackView"]
out["labels"]=[(type(x).__name__,x.objectName(),x.text()) for x in lv.findChildren(QtWidgets.QWidget) if hasattr(x,"text") and callable(x.text) and x.isVisible() and x.text()][:40]
out["props"]=[(type(x).__name__,x.metaObject().className(),x.objectName(),(x.text() if hasattr(x,"text") and callable(x.text) else "")[:40]) for x in docks["Tool"].findChildren(QtWidgets.QWidget) if x.isVisible() and (x.objectName() or hasattr(x,"text"))][:130]
out["popups"]=[(x.metaObject().className(),x.objectName(),x.isVisible()) for x in QtWidgets.QApplication.topLevelWidgets() if x.isVisible()]
result=out'''
d=DVK+'/kit/reports/A03/01'
r=sp91.py(R,dir=d,tag='fill')
for k,v in r.items():
    print('==',k); [print('  ',x) for x in v]
print(sp91.py("import substance_painter.js as js\nresult=js.evaluate('JSON.stringify(alg.mapexport.documentStructure())')"))
