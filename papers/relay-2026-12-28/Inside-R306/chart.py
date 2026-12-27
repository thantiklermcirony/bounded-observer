"""R306 browser data. All probabilities here are conditional model predictions."""
from charge import law,best
from fractions import Fraction as F
from pathlib import Path


def samples():
    here=Path(__file__).resolve().parent
    assert "0.9245,0.9250" in (here/"joint.txt").read_text()
    assert "0.35714221" in (here/"boundary.txt").read_text()
    assert "0.62943" in (here/"flag.txt").read_text()
    # Pad the 2 x conditional distributions to the nine count bins 0,...,8.
    return dict(laws=[[[[float(x) for x in law(14,k,q)[:9]]+[0.]*(max(0,8-k))
                         for q in (m,m-1)] for k in range(15)] for m in range(1,9)],
                guess=[[float(best(14,k,m)) for k in range(15)] for m in range(1,9)],
                overlap=[[float(sum(a for a,b in zip(law(14,k,m),law(14,k,m-1)) if b))
                          for k in range(15)] for m in range(1,9)],
                obs=[[.75,0,0,0,0,0,0],[1,.375,.375,0,.375,.375,.375],[.875,.25,.25,.25,.25,.25,.25]],
                missed=[float(F(11,16)**n) for n in range(1,33)])
