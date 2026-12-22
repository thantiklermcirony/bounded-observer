"""Linear response at one spacelike transfer, and a three-type encoding.
The numerical gyro values are from Everitt et al., PRL 106, 221101.
"""
from fractions import Fraction as F
from itertools import product
from math import pi
import json,sys
from pathlib import Path
import numpy as np

def beam(x,y):
    return [F(1),x*x,y*y,x,y,x*y]

def K(X,Y,gamma=1):
    a,b,c,d,e,f=X
    A,B,C,D,E,G=Y
    return (1+gamma)*(a*A+b*B+c*C+2*(f*G-d*D-e*E))-gamma*(-a+b+c)*(-A+B+C)

def det(M):
    if not M:return F(1)
    return sum((-1)**i*x*det([a[:i]+a[i+1:] for a in M[1:]]) for i,x in enumerate(M[0]) if x)

def interaction():
    t=F(1,2)
    V=[beam(x,y) for x,y in ((0,0),(t,0),(-t,0),(0,t),(0,-t),(t,t))]
    dyad=det(V)
    assert dyad
    M=[[K(X,Y) for Y in V] for X in V]
    I=np.eye(6,dtype=int).tolist()
    C=np.array([[K(X,Y) for Y in I] for X in I])
    assert det(M)==dyad**2*det(C.tolist())
    assert np.allclose(np.linalg.eigvalsh(C),[-4,-4,-1,2,2,4])
    assert np.linalg.matrix_rank(C-np.outer(C[0],C[0]))==5
    x=beam(1,0)
    y=beam(-1,0)
    assert [K(x,x),K(x,y),K(y,y)]==[0,8,0]
    # Full Lorentz boost in the 0,x,y plane. Spacelike transfer z unchanged.
    worst=0.
    for X,Y,(a,b) in product(V,V,[(0,0),(.5,-.21),(.3,.77),(-.6,0)]):
        u=np.array([a,b])
        u2=u@u
        scale=1/np.sqrt(1-u2)
        L=np.eye(3)
        L[0,0]=scale
        L[0,1:]=L[1:,0]=-scale*u
        L[1:,1:]+=scale*scale/(scale+1)*np.outer(u,u)
        def transform(s):
            a,b,c,d,e,f=[float(t) for t in s]
            Z=L@np.array([[a,d,e],[d,b,f],[e,f,c]])@L.T
            return [Z[0,0],Z[1,1],Z[2,2],Z[0,1],Z[0,2],Z[1,2]]
        worst=max(worst,abs(K(transform(X),transform(Y))-float(K(X,Y))))
    assert worst<1.e-11
    # Exact rest-calibration and boost-scaling checks at several gamma values.
    for g in [F(0),F(1),F(1000021,1000000),F(1,2),F(-1)]:
        for v in [t, F(-1,3), F(3,5)]:
            U=beam(v,0)
            for X in V:
                a,b,c,d,e,f=X
                r=a-2*v*d+v*v*b
                s=b-2*v*d+v*v*a+c*(1-v*v)
                assert K(X,U,g)==r+g*s
        assert det([[K(X,Y,g) for Y in I] for X in I])==8*(1+g)**5*(1-2*g)
    return dict(dyad_determinant=str(dyad),response_determinant=str(det(M)),
                matrix=C.tolist(),rank=6,residual_rank=5,boost_checks=144,parallel=0,opposed=8)

def mixture():
    def types(u):
        # u is mass length divided by isotropic radius
        T=(1+u/2)**3/(1-u/2)
        B=(1+u/2)**2
        r=2*(B-1)
        q=1+T-2*B
        p=2-T
        assert p+q+r==1 and min(p,q,r)>=0
        assert p+2*q+2*r==T and p+q+F(3,2)*r==B
        return p,q,r
    for j in range(3001):
        types(F(j,10000))
    u=F(1476625,695700000000)
    p,q,r=types(u)
    assert abs(float(q/u**2)-1.25)<1.e-4
    # Fractional prefixes for a changing three-type pattern. Integer arithmetic.
    diff=[F(0)]*3
    for j in range(2000):
        diff=[a+b for a,b in zip(diff,types(F((j*7919)%3001,10000)))]
        diff[diff.index(max(diff))]-=1
        assert sum(diff)==0 and min(diff)>=F(-2,3) and max(diff)<=F(4,3)
    return dict(mass_ratio=float(u),rare_fraction=float(q),reciprocal_rounded=round(1/q),
                microarcsec_gap=float(5*pi/4*float(u)**2*180/pi*3600*1e6),
                mixtures_checked=3001,prefixes_checked=2000)

def gyro():
    observed=F(-372,10)
    uncertainty=F(72,10)
    expected=F(-392,10)
    return dict(we_observed=float(observed),uncertainty=float(uncertainty),
        gr_expected=float(expected),zero_residual_in_quoted_units=round(float(observed/uncertainty),6),
        gr_residual_in_quoted_units=round(float((observed-expected)/uncertainty),6))

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    p=Path(__file__).with_suffix('.json')
    out=dict(source=interaction(),three_types=mixture(),gyro=gyro())
    print(out)
    if '--record' in sys.argv:p.write_bytes((json.dumps(out,indent=2)+'\n').encode())
    else:
        saved=json.loads(p.read_text(encoding='utf8'))
        assert np.isclose(out['three_types'].pop('microarcsec_gap'),
                          saved['three_types'].pop('microarcsec_gap'),rtol=1.e-12)
        assert saved==out
