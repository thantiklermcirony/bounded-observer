"""Offline page. Integer-checked sample points for the timeline, rounded labels."""
from pathlib import Path
from tight import joint
from ring import hop, powers, carrier, evolved, score
import numpy as np


def samples():
    here=Path(__file__).resolve().parent
    U=np.roll(hop(),-1,axis=0)
    free=powers(U,19)
    K=U.copy()
    K[0,:]=0
    scan=powers(K,19)
    def v(x):
        l,h=score(x)
        assert h-l<1.e-12
        return float((l+h)/2)
    times=[0]
    for t in [0,196535,393070]:
        if t:
            times.extend(t-j*5329 for j in reversed(range(36)))
        times.extend(t+j*500 for j in range(1,21))
    curve=[]
    x=carrier()
    total=0
    now=0
    for t in times:
        reads=any(start<t<=start+10000 for start in [0,196535,393070])
        if reads:total+=t-now
        x=evolved(scan if reads else free,t-now,x)
        curve.append([t,total,v(evolved(scan,t,carrier())),v(x)])
        now=t
    assert total==30000 and curve[-1][3]>.92786 and curve[-1][2]<.623
    sea=[]
    for l in (here/'receiver.txt').read_text().splitlines():
        if l.startswith('step '):
            sea.append([float(l.split()[i]) for i in [7,9,11]])
    assert len(sea)==4
    costs=[[float(joint(m,1<<(m-i))) for i in range(m+1)] for m in (2,4,8,16,32,64)]
    # Pad each numerical vector to the same length for portable comparison.
    return dict(curve=curve,sea=sea,costs=[l+[1.]*(65-len(l)) for l in costs])
