"""Maximize physical return over arbitrary clock weights on fixed energy sets.
No entropy constraint is included. Requires CVXPY and Clarabel."""
import cvxpy as cp
import numpy as np
from math import pi,sin,cos,log2
from itertools import combinations
def solve(support,m,v=.18,budget=None):
    theta=[pi/8+pi*w/4 for w in [v,1]]
    q=np.array([[f(t)**2 for t in theta] for f in [cos,sin]])
    e0=sin((theta[0]-theta[1])/2)**2
    weights=cp.Variable(len(support),nonneg=True)
    loc={e:i for i,e in enumerate(support)}
    constraints=[cp.sum(weights)==1]
    if budget is not None:constraints.append(np.array(support)@weights<=budget)
    def wt(e):return weights[loc[e]] if e in loc else 0
    gain=[]
    for h in range(m):
        gap=2**h
        levels=sorted(set(support)|{i+gap for i in support})
        ii={j:i for i,j in enumerate(levels)}
        for row in q:
            a=cp.Variable(len(levels),nonneg=True)
            b=cp.Variable(len(levels),nonneg=True)
            for i,E in enumerate(levels):
                constraints.append(a[i]+b[i]==(row[0]*wt(E)+row[1]*wt(E-gap))/2)
                if E+gap in ii:
                    gain.append(cp.geo_mean(cp.hstack([a[i],b[ii[E+gap]]])))
    problem=cp.Problem(cp.Maximize(.5+sum(gain)/m),constraints)
    val=problem.solve(solver='CLARABEL',tol_gap_abs=2e-10,tol_gap_rel=2e-10,tol_feas=2e-10)
    assert problem.status in ('optimal','optimal_inaccurate')
    e=1-val
    bound=e0*max(0,1-log2(len(support))/m)
    assert e+5e-8>=bound
    if abs(e)<1e-8:e=0.
    return e,bound,e0
for d in [1,2,3,4,5,8]:
    e,b,e0=solve(tuple(range(d)),3)
    print("3 choices, %d levels   optimum %.6f   lower bound %.6f"%(d,e,b))
    if d in (1,2,4,8):assert abs(e-b)<5e-8
patterns=list(combinations(range(1,7),2))
out=[solve((0,)+s,3)[0] for s in patterns]
print("Best error for %d three-level placements through six gaps %.6f"%(len(out),min(out)))
e,b,e0=solve((0,1,4,5),3)
assert abs(e-b)<5e-8
print("Nonconsecutive four-level clock on 0 1 4 5 also attains %.6f"%b)
for d in [1,2,4]:
    e,b,e0=solve(tuple(range(d)),3,3**.5/2)
    assert abs(e-b)<5e-8
    print("R111 launch, %d energies   optimum %.7f   lower bound %.7f"%(d,e,b))
from energy import allocate
for v in [.18,3**.5/2]:
    angles=pi/8+pi/4*np.array([v,1.])
    amp=np.array([np.cos(angles),np.sin(angles)])
    for m,support,Es in [(3,range(8),[.125,.5,1.,1.5,2.5]),(2,range(8),[.25,.8])]:
        for E in Es:
            e,_,_=solve(tuple(support),m,v,budget=E)
            _,b=allocate(amp,m,E)
            assert abs(e-b)<5e-8
print("14 independent mean-energy optimizations matched to 5e-8.")
