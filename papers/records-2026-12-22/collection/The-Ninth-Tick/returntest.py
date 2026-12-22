"""Test an unobserved exit bin using two independent phase calibrations.
No observations or random trials are used. Integer binomial probabilities."""
from pathlib import Path
from math import cos,sin,pi,log,sqrt,ceil
from fractions import Fraction as F
from lifetime import dephase
import numpy as np
import json,sys

def tail(n,f,p,threshold):
    # F count, X count. P(|F-n/4-2X|>=threshold), rounded to nearest 1e-9.
    # Conditional exact binomial numerators, common integer denominator.
    def weights(q):
        a=q.numerator
        b=q.denominator-a
        if not b:return [0]*n+[1]
        w=[b**n]
        for i in range(1,n+1):w.append(w[-1]*(n+1-i)*a//(i*b))
        assert sum(w)==q.denominator**n
        return w
    W=weights(f)
    u=[0]
    for w in W:u.append(u[-1]+w)
    result=0
    for j,c in enumerate(weights(p)):
        if not c:continue
        center=n//4+2*j
        a=min(n+1,max(0,center-threshold+1))
        b=min(n+1,max(0,center+threshold))
        result+=c*(u[a]+u[-1]-u[b])
    return round(float(F(result,(f.denominator*p.denominator)**n)),9)

def tests():
    N=0
    for a in (0,.8,pi,2.82):
        for b in (.21,pi/2,pi,5.81):
            A=np.exp(1j*a)
            B=np.exp(1j*b)
            for e in (0,.01,.1,.3,.7,1.):
                c=2*dephase(4,4,A,B,.5,e,4)-1
                s=2*dephase(4,4,A,1j*B,.5,e,4)-1
                p=dephase(4,5,A,B,.5,e,8)-dephase(4,5,A,B,.5,e,9)
                assert abs(p-(1-(1-e)**8)/8)<1e-12
                assert abs(c*c+s*s+8*p-1)<1e-12
                for R in (2,3,5,8):
                    x=dephase(R,R+1,A,B,.5,e,2*R)-dephase(R,R+1,A,B,.5,e,2*R+1)
                    assert abs(x-(1-(1-e)**(2*R))/8)<2.e-12
                    N+=1
    n=2048
    t=ceil(sqrt(5*n*log(40)/2))
    examples=[]
    for f,p in [(F(1,4),F(0)),(F(1,2),F(1,8)),(F(1,4),F(1,8)),
                (F(1,4),F(1,16)),(F(1,4),F(1,32)),(F(3,8),F(1,16))]:
        examples.append([float(f),float(p),tail(n,f,p,t)])
    return dict(arbitrary_phase_tests=N,trials_per_stream=n,integer_threshold=t,
        worst_case_bound=round(2*np.exp(-2*t*t/(5*n)),10),
        columns=['calibration_disagreement','exit_probability','flag_probability'],cases=examples)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    p=Path(__file__).with_suffix('.json')
    out=tests()
    print(out)
    if '--record' in sys.argv:p.write_bytes((json.dumps(out,indent=2)+'\n').encode())
    else:assert json.loads(p.read_text(encoding='utf8'))==out
