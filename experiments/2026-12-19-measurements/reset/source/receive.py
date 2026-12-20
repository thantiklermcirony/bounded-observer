"""Validate twelve joint counts against published, per-job feasible intervals.
Run python receive.py completed.csv. Never treats a blank as zero.
"""
from pathlib import Path
from score import records
import sys
def check(path,limits=None):
    if limits is None:limits=Path(__file__).with_name('delay_bounds.csv')
    key=lambda d:tuple(int(d[k]) for k in ['qubit','delay','prep'])
    b={key(d):d for d in records(limits)}
    if len(b)!=12:raise ValueError('Reference must contain all 12 strata.')
    out={}
    for row in records(path):
        k=key(row)
        if k not in b or k in out:raise ValueError('Unknown or duplicate stratum '+str(k))
        if not row.get('joint_ones','').strip():raise ValueError(f'Missing joint count for {k}. Withhold comparison.')
        z=int(row['joint_ones'])
        if not int(b[k]['lower'])<=z<=int(b[k]['upper']):raise ValueError('Outside feasible interval '+str(k))
        out[k]=z/int(b[k]['m'])
    if set(out)!=set(b):raise ValueError('Incomplete return. Withhold comparison.')
    return [tuple(out[q,d,0]-out[q,d,1] for q in [48,49,50]) for d in [0,20]]
if __name__=='__main__':
    result=check(sys.argv[1])
    for delay,d in zip((0,20),result):
        print(delay,'us. Conditional u0 minus u1 in percentage points for 48, 49, 50 and their mean')
        print(*[round(v*100,6) for v in (*d,sum(d)/3)])
    print('Direction at zero delay:', 'positive' if sum(result[0])>0 else 'miss')
    print('20 us minus zero in percentage points:',(sum(result[1])-sum(result[0]))*100/3)
    print('Descriptive only. These totals do not measure variation across jobs.')
