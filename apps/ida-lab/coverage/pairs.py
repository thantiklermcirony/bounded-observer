"""Exploratory paired reference stress test. No selection of people or fitted models.
python -B pairs.py path/to/R127/apps/ida-lab path/to/verified/cache
"""
from pathlib import Path
import sys
import hashlib
from collections import Counter
import numpy as np
from audit import HASHES

def main(lab,cache):
    if not __debug__: raise RuntimeError('Enable assertions')
    for name,h in HASHES.items():
        assert hashlib.sha256((lab/name).read_bytes().replace(b"\r\n",b"\n")).hexdigest()==h
    sys.path.insert(0,str(lab.resolve()))
    import baseline as core
    from signals import _eeg
    from engine import calibrate
    files=core.verify_cache(cache)
    assert core.LABELS==('O1','OZ','O2')
    stats=Counter()
    for i in range(1,110):
        rows=[]
        for side in (1,2):
            x,_,_=core.decode(files[i,side])
            row=[]
            for lead in x:
                clean=[]
                raw=[]
                for j,epoch in enumerate(lead[:9600].reshape(15,640)):
                    feature,why=_eeg([(4*j+k/160,v,True) for k,v in enumerate(epoch)],4*j,160)
                    if not why and feature is not None and np.isfinite(feature):
                        clean.append([feature])
                    raw.append(core.alpha_uv2(epoch,160))
                try:
                    center,_=calibrate(clean)
                    med=center[0]
                except ValueError:
                    med=None
                assert min(raw)>0
                row.append((len(clean),med,np.median(np.log(raw))))
            rows.append(row)
        # Signs refer to a correct ranking. Each rule can be applied without labels.
        left,right=rows
        good=[k for k in range(3) if left[k][1] is not None and right[k][1] is not None]
        flag=int(np.sign(sum(a[0]-b[0] for a,b in zip(left,right))))
        raw=int(np.sign(sum(b[2]-a[2] for a,b in zip(left,right))))
        eligible=bool(good)
        limited=(int(np.sign(sum(right[k][1]-left[k][1] for k in good))) if good else flag)
        oracle=1 if good else flag
        stats[eligible,flag,raw,limited,oracle]+=1
    print('109 paired 60 s recordings, three posterior leads. Exploratory eye-condition ranking.')
    print('Shared calibrated lead, quality, unfiltered, gated, oracle, frequency')
    for k,n in sorted(stats.items()): print(*map(int,k),n)
    print('pairs with a common calibrated lead',sum(n for k,n in stats.items() if k[0]))
    for j,label in enumerate(['quality','unfiltered','gated','oracle'],1):
        a,t,b=[sum(n for k,n in stats.items() if k[j]==v) for v in (1,0,-1)]
        assert a+t+b==109
        print(label,'correct',a,'tie',t,'wrong',b,'score',a+t/2)
    print('A tie earns half. Oracle fixes every eligible pair. No recovery outcomes.')
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
