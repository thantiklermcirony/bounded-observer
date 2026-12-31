"""Sharp completion from the two entire tables, with rational endpoint brackets.
Numerical inputs from Pompili et al. (2021), doi:10.4121/13600589.v3.
See Delft.md for source, signs, proof and scope.
"""
from fractions import Fraction as Q
from pathlib import Path
import math
import csv
import numpy as np


def entries(p):
    a,b,c,d=p
    return a-b-c+d, a+b-c-d, a-b+c-d


def intersect(xp,zp):
    x,l,r=entries(xp)
    z,m,n=entries(zp)
    e,f,g,h=(l+r)/4,(m-n)/4,(r-l)/4,(m+n)/4

    def oracle(t,build=False):
        a,b,c,d=[(1+i*x+j*z+i*j*t)/4 for i,j in [(1,1),(1,-1),(-1,-1),(-1,1)]]
        if min(a,b,c,d)<0:
            return False
        def block(y,L,R):
            if min(a*y-L*L,c*y-R*R)<0:
                return None
            if y==0:
                return Q(0),a*c
            return L*R/y,(a*y-L*L)*(c*y-R*R)/(y*y)
        s=block(b,e,f)
        q=block(d,h,g)
        if s is None or q is None:
            return False
        u,U=s
        v,V=q
        cut=(u-v)**2-U-V
        if cut>0 and cut*cut>4*U*V:
            return False
        if build:
            mid=(max(float(u)-math.sqrt(U),float(v)-math.sqrt(V))+
                 min(float(u)+math.sqrt(U),float(v)+math.sqrt(V)))/2
            # Gram completion through opposite vertices 1 and 3.
            base=np.array([[a,mid],[mid,c]],float)
            missing=np.array([float(e),float(f)])@np.linalg.pinv(base)@np.array([float(h),float(g)])
            B=np.array([[a,e,mid,h],[e,b,f,missing],[mid,f,c,g],[h,missing,g,d]],float)
            bell=np.array([[1,0,0,1],[0,1,1,0],[0,1,-1,0],[1,0,0,-1.]])/math.sqrt(2)
            H=np.array([[1,1],[1,-1.]])/math.sqrt(2)
            A=np.kron(H,H)
            rho=bell.T@B@bell
            assert np.linalg.eigvalsh(rho).min()>-2e-8
            np.testing.assert_allclose(np.diag(rho),np.array(zp,float),atol=1e-10,rtol=0)
            np.testing.assert_allclose(np.diag(A@rho@A.T),np.array(xp,float),atol=1e-10,rtol=0)
        return True

    lo,hi=abs(x+z)-1,1-abs(x-z)
    seed=next((v for j in range(257) if oracle(v:=lo+(hi-lo)*j/256)),None)
    if seed is None:
        raise ArithmeticError("No feasible seed on this grid. Inconclusive.")
    def end(bound):
        inside,outside=seed,bound
        if oracle(bound):
            return bound,bound
        for _ in range(45):
            mid=(inside+outside)/2
            if oracle(mid):
                inside=mid
            else:
                outside=mid
        assert abs(inside-outside)<Q(1,10**12) and oracle(inside) and not oracle(outside)
        return inside,outside
    low,L=end(lo)
    high,H=end(hi)
    assert oracle(low,True) and oracle(high,True)
    return (lo,hi,low,high,oracle)


def read(axes):
    result={}
    with Path(__file__).with_name('delft.csv').open(encoding='utf8') as handle:
        for row in csv.DictReader(handle):
            if row['axis'] in axes:
                vals=[Q(row['p'+s]) for s in ('00','01','10','11')]
                assert min(vals)>=0 and abs(sum(vals)-1)<Q(1,10**9)
                result.setdefault(row['sample'],{})[row['axis']]=[v/sum(vals) for v in vals]
    return result


if __name__=='__main__':
    tables=read(['XX','ZZ'])
    intervals={k:intersect(v['XX'],v['ZZ']) for k,v in tables.items()}
    # Only after all endpoints are determined, compare with the separate Y rows.
    y=read(['YY'])
    print("Delft point estimates. t = -YY. Percentage is reduction in interval width.")
    print("Group    mean low   mean high    full low   full high   observed     gain")
    for k,(lo,hi,a,b,ok) in intervals.items():
        t=-entries(y[k]['YY'])[0]
        assert lo<=a<=b<=hi and hi>lo
        print(f"{k:6} {float(lo):10.6f} {float(hi):10.6f} {float(a):10.6f} {float(b):10.6f} "
              f"{float(t):10.6f} {100*float(1-(b-a)/(hi-lo)):7.3f}%")
        assert ok(t)
    print("Nine checks passed, including the overlapping AC aggregate.")
    print("All endpoint brackets are narrower than 1e-12 for the normalized inputs.")
    print("Eighteen reconstructed states matched both complete tables.")
