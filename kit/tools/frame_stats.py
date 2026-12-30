"""Standard-library summary for an isolated capture, one actual frame duration in ms per row."""
import argparse,csv,math,json,sys
from pathlib import Path
def analyze(fn):
    with Path(fn).open(encoding='utf-8-sig',newline='') as f:
        rows=csv.DictReader(f)
        if not rows.fieldnames or 'frame_ms' not in rows.fieldnames: raise ValueError('expected frame_ms column')
        vals=[]
        for i,r in enumerate(rows,2):
            if None in r:raise ValueError('extra column at row %d'%i)
            v=float(r['frame_ms'])
            if not math.isfinite(v) or v<=0:raise ValueError('nonpositive / nonfinite ms at row %d'%i)
            vals.append(v)
    if not vals:raise ValueError('empty capture')
    count=len(vals);elapsed=math.fsum(vals);p95=sorted(vals)[math.ceil(count*.95)-1];meanfps=1000*count/elapsed
    return dict(frames=count,duration_seconds=round(elapsed/1000,4),mean_fps=round(meanfps,3),
                p95_ms=round(p95,4),max_ms=round(max(vals),4),sample_30s=elapsed>=30000,
                target_met=elapsed>=30000 and p95<=16.7 and meanfps>=60)
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('csv');args=a.parse_args()
    try:print(json.dumps(analyze(args.csv),indent=2))
    except (ValueError,TypeError,KeyError,OSError) as ex:sys.exit('Invalid capture: '+str(ex))
