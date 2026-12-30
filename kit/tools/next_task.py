"""Read-only task resolver. A human or agent supplies a decision and supporting reports."""
import json,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def load(p):return json.loads((root/p).read_text(encoding='utf-8-sig'))
def resolve():
    cards=load('plan.json')['tasks']
    tasks={t['id']:t for t in cards};state=load('state/status.json')
    if len(tasks)!=len(cards) or set(tasks)!=set(state):raise ValueError('duplicate ID or status mismatch')
    seen=set()
    for c in cards:
        if not set(c['requires']).issubset(seen):raise ValueError('dependencies out of order: '+c['id'])
        seen.add(c['id'])
    done=set();issues=[];active=[];ready=[];waiting=[]
    for key,t in tasks.items():
        rec=state[key];code=rec['status'];pending=[d for d in t['requires'] if d not in done]
        if code=='PASS':
            why=[]
            if pending:why.append('prerequisites '+','.join(pending))
            if not rec.get('summary','').strip():why.append('missing summary')
            if not rec.get('evidence'):why.append('no evidence')
            for ev in rec.get('evidence',[]):
                f=(root/ev).resolve()
                if (root/'reports'/key) not in f.parents or not f.is_file() or not f.stat().st_size:why.append('invalid evidence '+ev)
            if why:issues.append(key+' '+', '.join(why))
            else:done.add(key)
        elif code not in ['TODO','ACTIVE','BLOCKED','REWORK']:raise ValueError('unknown status '+key)
        elif code=='BLOCKED':waiting.append(key+' '+(rec.get('summary') or 'reason missing'))
        elif not pending:
            if code=='ACTIVE':active.append(key)
            else:ready.append(key)
        elif code=='ACTIVE':issues.append(key+' prerequisites '+','.join(pending))
    next_id=(active+ready+[None])[0]
    print('PASS',len(done),'/',len(cards),'| ready',*ready)
    for w in waiting:print('BLOCKED',w)
    for w in issues:print('REVIEW',w)
    if next_id:print('NEXT tasks/'+next_id+'.md')
    elif len(done)==len(tasks):print('All task records have evidence paths. Inspect their contents before release.')
    else:print('Resolve dependencies and blockers.')
    return int(bool(issues))
if __name__=='__main__':
    try:sys.exit(resolve())
    except (ValueError,OSError,KeyError,TypeError,AttributeError) as e:sys.exit('Invalid plan/state: '+str(e))
