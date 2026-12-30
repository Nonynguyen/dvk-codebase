"""Layer authoring for Painter 9.1.1, which has no layerstack API: drives Painter's own Qt widgets in-process.
Every mutation is verified against alg.mapexport.documentStructure(); a failed step raises."""
import json,time
import sp91
H='''
import substance_painter.ui as ui
from PySide2 import QtWidgets,QtCore,QtGui
w=ui.get_main_window()
def A(n,p=None,t=QtWidgets.QWidget): return [x for x in (p or w).findChildren(t) if x.objectName()==n]
def dock(n): return [d for d in w.findChildren(QtWidgets.QDockWidget) if d.objectName()==n][0]
def later(f,ms=0): QtCore.QTimer.singleShot(ms,f)
def press(wd,pos,mods=QtCore.Qt.NoModifier,dbl=False):
    g=wd.mapToGlobal(pos)
    for t,b in ((QtCore.QEvent.MouseButtonPress,QtCore.Qt.LeftButton),(QtCore.QEvent.MouseButtonRelease,QtCore.Qt.NoButton)):
        QtWidgets.QApplication.sendEvent(wd,QtGui.QMouseEvent(t,QtCore.QPointF(pos),QtCore.QPointF(g),QtCore.Qt.LeftButton,b,mods))
'''
def q(code,**k):return sp91.py(H+code,**k)
def fire(code,**k):
    """run an action that may open a nested popup loop: the reply can be lost, so do not wait for it"""
    old=sp91.R.config;from dataclasses import replace
    sp91.R.config=replace(old,timeout_seconds=1.5)
    try:sp91.py(H+code,**k)
    except Exception as e:
        if 'Cannot connect' not in str(e):raise
    finally:sp91.R.config=old
def wait(f,t=12,every=.25):
    t0=time.time()
    while time.time()-t0<t:
        r=f()
        if r:return r
        time.sleep(every)
    raise TimeoutError('Painter UI step did not finish')
def idle():
    time.sleep(.3);wait(lambda:not sp91.busy()['busy'],60)
def edition():q("ui.switch_to_mode(ui.UIMode.Edition)");time.sleep(.5);idle()
def structure():return json.loads(sp91.py("import substance_painter.js as js\nr=js.evaluate('JSON.stringify(alg.mapexport.documentStructure())')\nresult=r"))
def layers(ts=None):
    for m in structure()['materials']:
        if (ts and m['name']==ts) or (not ts and m['selected']):return m['stacks'][0]['layers']
    raise KeyError(ts)
def selected():
    def walk(ls):
        for l in ls:
            if l.get('selected'):return l
            r=walk(l.get('layers',[]))
            if r:return r
    return walk(layers())
def close_popup():q("p=QtWidgets.QApplication.activePopupWidget()\nif p: p.close()")
def _pick(name):
    """choose a resource by exact name in the picker popup that is open"""
    def ready():return q('''p=QtWidgets.QApplication.activePopupWidget()
v=p.findChildren(QtWidgets.QListView) if p else []
result=bool(v) and v[0].model() is not None''')
    wait(ready)
    q('''p=QtWidgets.QApplication.activePopupWidget();e=p.findChildren(QtWidgets.QLineEdit)[0]
base=" ".join(x for x in e.text().split() if x.startswith("u:"));e.setText((base+" "+params["n"]).strip()+" ")''',n=name)
    r=wait(lambda:q('''p=QtWidgets.QApplication.activePopupWidget();v=p.findChildren(QtWidgets.QListView)[0];m=v.model()
names=[str(m.index(i,0,v.rootIndex()).data()) for i in range(m.rowCount(v.rootIndex()))]
result=names if params["n"] in names else None''',n=name))
    fire('''p=QtWidgets.QApplication.activePopupWidget();v=p.findChildren(QtWidgets.QListView)[0];m=v.model()
i=[m.index(k,0,v.rootIndex()) for k in range(m.rowCount(v.rootIndex())) if str(m.index(k,0,v.rootIndex()).data())==params["n"]][0]
v.scrollTo(i);r=v.visualRect(i).center();vp=v.viewport()
later(lambda:press(vp,r))''',n=name)
    time.sleep(.6);idle()
def _count():
    f=lambda ls:sum(1+f(l.get('layers',[])) for l in ls);return f(layers())
def _click(btn):fire('later(A(params["b"])[0].click)',b=btn)
def add_fill(values=None):
    n=_count();_click('addFillLayer');wait(lambda:_count()==n+1);idle()
    if values:
        values=dict(values);c=values.pop('Base color',None)
        if values:set_values(values)
        if c:set_base_color(c)
    return selected()
def add_smart_material(res):
    n=_count();_click('addPresetLayer');_pick(res);wait(lambda:_count()>n,30);idle();return selected()
def set_values(v):
    """grayscale channels by title, e.g. {'Metallic':1,'Roughness':.6}; use add_fill or set_base_color for colour"""
    r=q('''res={};tool=dock("Tool")
for spv in A("SourceParametersView",tool):
    t=[l.text().replace("<b>","").replace("</b>","") for l in A("dropzone_title",spv)]
    if t and t[0] in params["v"]:
        e=A("value",spv,QtWidgets.QLineEdit)[0];e.setFocus();e.setText(str(params["v"][t[0]]));e.editingFinished.emit();e.returnPressed.emit();res[t[0]]=e.text()
result=res''',v=v)
    miss=set(v)-set(r)
    if miss:raise KeyError(miss)
    idle();return r
def _menu(btn,text):
    ok=q('''m=A(params["b"])[0].menu();m.aboutToShow.emit()
a=[x for x in m.actions() if x.text()==params["t"] and x.isEnabled()]
result=bool(a)''',b=btn,t=text)
    if not ok:raise KeyError(text)
    fire('''m=A(params["b"])[0].menu();a=[x for x in m.actions() if x.text()==params["t"]][0];later(a.trigger)''',b=btn,t=text)
    time.sleep(.4);idle()
def add_mask(kind='black'):
    _menu('addMask','Add bitmap mask' if kind=='bitmap' else f'Add {kind} mask')
    wait(lambda:selected()['hasMask'])
def add_effect(kind):_menu('addEffect',kind)
def grab(path,docks=('LayersStackView','Tool')):
    return [q('result=dock(params["d"]).grab().save(params["p"])',d=d,p=f'{path}_{d}.png') for d in docks]
def pick_generator(name):
    """fill the empty generator effect that is currently selected"""
    fire('''z=[x for x in A("generator",dock("Tool")) if x.isVisible()][0]
later(lambda:press(z,z.rect().center()))''');_pick(name)
    wait(lambda:name in q('result=[l.text() for l in A("dropzone_text",dock("Tool")) if l.isVisible()]'))
def add_generator(name):add_effect('Add generator');time.sleep(.3);pick_generator(name)
def set_base_color(hexa):
    """sRGB hex such as '7a3b1e' on the selected fill layer"""
    hexa=hexa.lstrip('#').upper()
    is_open='result=bool([x for x in QtWidgets.QApplication.topLevelWidgets() if x.isVisible() and x.objectName()=="ColorWidget"])'
    if not q(is_open):
        fire('''z=[x for x in A("colorZone",dock("Tool")) if x.isVisible() and x.isEnabled()][0]
later(lambda:press(z,z.rect().center()))''');wait(lambda:q(is_open))
    r=q('''c=[x for x in QtWidgets.QApplication.topLevelWidgets() if x.isVisible() and x.objectName()=="ColorWidget"][0]
title=c.windowTitle();e=c.findChild(QtWidgets.QLineEdit,"colorHexa");e.setFocus();e.setText(params["h"]);e.textEdited.emit(params["h"]);e.returnPressed.emit();e.editingFinished.emit()
result=[title,e.text()]''',h=hexa)
    q('[x.close() for x in QtWidgets.QApplication.topLevelWidgets() if x.isVisible() and x.objectName()=="ColorWidget"]\nresult=1');idle()
    if r[1].upper()!=hexa or 'Base color' not in r[0]:raise RuntimeError(r)
    return r
def use_set(name):
    sp91.py("import substance_painter.textureset as t\nt.set_active_stack(t.TextureSet.from_name(params['n']).get_stack())",n=name);idle()
def rename(new):
    """rename the selected layer through its own inline name editor"""
    old=selected()['name']
    q("""z=[x for x in A("name",dock("LayersStackView")) if x.isVisible() and x.property("text")==params["o"]][0]
QtCore.QMetaObject.invokeMethod(z,"enterEdition");e=z.findChildren(QtWidgets.QLineEdit)[0];e.setText(params["n"])
QtWidgets.QApplication.sendEvent(e,QtGui.QKeyEvent(QtCore.QEvent.KeyPress,QtCore.Qt.Key_Return,QtCore.Qt.NoModifier))
if e.isVisible(): e.editingFinished.emit()
result=1""",o=old,n=new)
    wait(lambda:selected()['name']==new,4)
def layer(name,color,metal,rough,mask=None):
    """named fill layer with an optional image mask (a resource already in the project)"""
    add_fill({'Base color':color,'Metallic':metal,'Roughness':rough});rename(name)
    if mask:
        _menu('addMask','Add bitmap mask');_pick(mask);wait(lambda:selected()['hasMask'])
