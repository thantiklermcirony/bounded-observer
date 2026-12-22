"""Offline forecast replay of Hensen et al. (2015), 4TU.ResearchData.
Source and terms in Replay.md. No code from the data archive is executed.
"""
import csv,hashlib,io,sys
from datetime import datetime
from decimal import Decimal as D, getcontext,ROUND_CEILING,ROUND_FLOOR
from pathlib import Path
from zipfile import ZipFile
from collections import defaultdict
getcontext().prec=55
root=Path(__file__).resolve().parent
plan='9e3b54eb04d4921c2e9ea2759a76f5b53fe38d001c6d55d434cf772a2ef4faf0'
source='c28eb0f075759aef620a0b2e00a70fd675ce712bc8214d11c103f5a3d29492c0'
if not __debug__:raise RuntimeError('Enable assertions')
assert hashlib.sha256((root/'Plan.md').read_bytes()).hexdigest()==plan
def trials(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==source
    with ZipFile(io.BytesIO(path.read_bytes())) as z:
        lines=z.read('bell_open_data.txt').decode('ascii')
    prev=None
    start=(5426350,5425700)
    rows=list(csv.reader(io.StringIO(lines)))
    assert len(rows)==4746
    for row in rows:
        stamp=datetime.fromisoformat(row[0])
        assert prev is None or stamp>=prev
        prev=stamp
        day,run,t1,c1,t2,c2,a,b,ta,tb,ra,rb,ea,eb,ia,ib=map(int,row[1:])
        assert {a,b,c1,c2} <= {0,1}
        if c1==c2 or not 0<=t1-start[c1]<52450:continue
        if not 0<=t2-start[c2]-250000<52450:continue
        if ea or eb or not (ia==0 or ia>250) or not (ib==0 or ib>250):continue
        yield f'{a}{b}',2*int(10620<ra<=14320)-1,2*int(10620<rb<=14320)-1
gain={-4:-D(1),-2:-D('.5').sqrt(),0:D(0),2:D('.5').sqrt(),4:D(1)}
def forecast(prev,z):
    xx,yy=map(list,zip(*prev))
    d=sum(x*y for x,y in prev)
    sy=yy[-1:]+yy[:-1]
    shift=sum(x*y for x,y in zip(xx,sy))
    return [D(0),D(z*xx[-1]*yy[-1]),D(z*d)/4,z*gain[shift],z*gain[d]]
def scores(rows):
    history=defaultdict(list)
    values=defaultdict(list)
    for ab,x,y in rows:
        local=history[ab]
        if len(local)>=4:
            preds=forecast(local[-4:],x)
            losses=[(p-y)**2 for p in preds]
            gap=abs(preds[-1]-y)
            tol=D('.01')
            losses.extend([max(D(0),gap-tol)**2,min(D(2),gap+tol)**2])
            values[ab].append(losses)
            values['all'].append(losses)
        local.append((x,y))
    assert len(rows)==245 and len(values['all'])==229
    return values
def avg(v):return [sum(col)/len(v) for col in zip(*v)]
def report(data):
    print('Hensen et al. (2015), 4TU.ResearchData, doi:10.4121/uuid:6e19e9b2-4a2d-40b5-8dd3-a660bf3c0a31')
    print('input',source,'plan',plan)
    print('settings n blank last mean rotated sine lower upper')
    for pair,tab in sorted(data.items()):
        a=avg(tab)
        # 1e-40 guard far exceeds rounding of the finite 55-digit sums.
        low=(a[5]-D('1e-40')).quantize(D('.000001'),rounding=ROUND_FLOOR)
        high=(a[6]+D('1e-40')).quantize(D('.000001'),rounding=ROUND_CEILING)
        print(pair,len(tab),*[format(v,'.6f') for v in a[:5]],low,high)
if __name__=='__main__':
    if len(sys.argv)>1: path=Path(sys.argv[1])
    else:
        from urllib.request import urlopen
        raw=urlopen('https://data.4tu.nl/file/e8cf2991-3153-48ad-b67d-dfd7d7d97fd3/289c4850-6ed5-45a3-8b19-de8671f873a8',timeout=45).read()
        class Input:
            def read_bytes(self):return raw
        path=Input()
    report(scores(list(trials(path))))
