"""Exact rational feasibility of a common deterministic error band.
Input from Moresco et al. arXiv:1201.3609 Table 4. Rows are shared by the two calibrations.
"""
from fractions import Fraction as F
import csv
from pathlib import Path
rows=list(csv.DictReader((Path(__file__).parent/'ages.csv').read_text().splitlines()))
assert len(rows)==8
def solve(data,model,tol):
    # Each row means low <= A+slope*x <= high. Physical slope cone below.
    band=[]
    for z,h,err in data:
        y=1+z
        if model=='dust+constant':x,scale=y**3,1
        else:x,scale=y**6,y**6
        band.append((x,max(F(0),h-err*tol)**2/scale,(h+err*tol)**2/scale))
    if model=='dust+constant':band.insert(0,(0,F(0),None))
    # No prior on the turnover redshift except positive H at all data.
    lb=F(0) if model!='turn' else None
    ub=None if model=='dust+constant' else F(0)
    whylo=whyhi='slope sign'
    for j,(xj,lj,hj) in enumerate(band):
        for i,(xi,li,hi) in enumerate(band[:j]):
            if hi is not None:
                a=(lj-hi)/(xj-xi)
                if lb is None or a>lb:lb,whylo=a,(i+1,j+1)
            b=(hj-li)/(xj-xi)
            if ub is None or b<ub:ub,whyhi=b,(i+1,j+1)
    if lb>ub:return None,(whylo,whyhi)
    # midpoint of the allowed slope and offset intervals
    slope=(lb+ub)/2
    left=max(l-x*slope for x,l,r in band)
    right=min(r-x*slope for x,l,r in band if r is not None)
    offset=(left+right)/2
    assert all(l<=offset+x*slope and (r is None or offset+x*slope<=r) for x,l,r in band)
    assert offset>=0
    return (offset,slope),(whylo,whyhi)
for col,sig in [('BC03','eBC03'),('MaStro','eMaStro')]:
    data=[tuple(F(r[k]) for k in ('z',col,sig)) for r in rows]
    print(col)
    for law in ('stiff','turn','dust+constant'):
        a,b=F(0),F(16)
        assert solve(data,law,a)[0] is None and solve(data,law,b)[0] is not None
        for j in range(43):
            mid=(a+b)/2
            if solve(data,law,mid)[0] is not None:b=mid
            else:a=mid
        lo=a*10**6//1
        hi=lo+1
        assert solve(data,law,F(lo,10**6))[0] is None
        sol,active=solve(data,law,F(hi,10**6))
        assert sol is not None
        print(law,'min max absolute residual in row errors between %.6f and %.6f'%(lo/1e6,hi/1e6))
        print(' witness intercept %.8f slope %.8f'%(float(sol[0]),float(sol[1])))
        print(' limiting lower, upper pairs:',active)
    # Positive nondecreasing H(z) in the closure of the flat Einstein class
    # with rho+P nonnegative. The running maximum gives a witness.
    t,i,j=max(((a-b)/(ea+eb),i+1,j+1)
              for i,(_,a,ea) in enumerate(data)
              for j,(_,b,eb) in enumerate(data) if i<j)
    assert 0<t<1
    m=F(0)
    witness=[]
    for z,h,err in data:
        m=max(m,h-t*err)
        assert 0<m<=h+t*err
        witness.append(str(m))
    print('Monotone minimum',t,'rows',i,j,'witness',' '.join(witness))
print('PASS')
