"""Recompute anonymous counts only. Use the R127 lab and verified EEGMMIDB cache.
python -B audit.py path/to/apps/ida-lab path/to/cache
"""
from pathlib import Path
from itertools import combinations
import hashlib
import sys
import numpy as np

def main(lab, cache):
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for name, expected in HASHES.items():
        assert hashlib.sha256((lab/name).read_bytes().replace(b"\r\n",b"\n")).hexdigest() == expected
    sys.path.insert(0,str(lab.resolve()))
    import baseline as core
    from engine import calibrate
    from signals import _eeg
    files=core.verify_cache(cache)
    labels=(*core.LABELS,"AF7","AF8")
    old=core.LABELS
    passed=[]
    try:
        core.LABELS=labels
        for i in range(1,110):
            x,_,_=core.decode(files[i,1])
            assert x.shape[0]==5 and x.shape[1]>=9600
            flags=[]
            for channel in x:
                accepted=[]
                for j,epoch in enumerate(channel[:9600].reshape(15,640)):
                    values=[(4*j+k/160,v,True) for k,v in enumerate(epoch)]
                    val,why=_eeg(values,4*j,160)
                    if not why and val is not None and np.isfinite(val):
                        accepted.append([val])
                try:
                    calibrate(accepted)
                    valid=True
                except ValueError:
                    valid=False
                flags.append((len(accepted)>=12,valid))
            passed.append(flags)
    finally:
        core.LABELS=old
    count,ok=np.moveaxis(np.asarray(passed),2,0)
    assert count.sum(axis=0).tolist()==[17,21,20,0,1]
    assert not (ok & ~count).any()
    print("109 archived eyes-open baselines. 15 windows each. No human outcomes.")
    print("lead, count adequate, scale adequate as well")
    for lab,a,b in zip(labels,count.sum(axis=0),ok.sum(axis=0)):
        print(lab,int(a),int(b))
    print("number of usable leads, frequency",np.bincount(ok.sum(axis=1),minlength=6).tolist())
    from collections import Counter
    patterns=Counter(tuple(labels[c] for c,z in enumerate(row) if z) for row in ok)
    print("usable set and count",sorted(patterns.items()))
    print("binary ceiling in rows with usable set known",sum(v//2 for k,v in patterns.items() if k))
    print("union of usable leads for each menu")
    for n in range(1,6):
        for subset in combinations(range(5),n):
            print("+".join(labels[j] for j in subset),int(ok[:,subset].any(axis=1).sum()))
    print("Quality fallback is exploratory. No lead was selected using an outcome.")

HASHES={'engine.py': '18b0fa4f6a8051a1aa92307a7c5f33b7e6ebe5d95522393010327496d2c63f68', 'signals.py': '7505f0fee82eeb43cc90a0e8bf87d56ba42daff1d870a038aed1c10facc6a222', 'baseline.py': 'efaa1233bd3bfc7c19e35d5c8b16f4468339798c1099ce4532ad2acd9e736e53'}
if __name__=="__main__":
    main(Path(sys.argv[1]),Path(sys.argv[2]))
