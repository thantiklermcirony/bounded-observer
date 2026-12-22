"""Order-sensitive return test. Exact finite counts and a reversible one-bit witness."""
from fractions import Fraction as F
from math import comb
import numpy as np
from lifetime import cycle
from pathlib import Path
import sys,json

def prob(n,k,p):
    return comb(n,k)*p**k*(1-p)**(n-k)

def reject(n,x,c):
    k=x+c
    return 20*sum(comb(n,j)*comb(n,k-j) for j in range(x,min(k,n)+1))<=comb(2*n,k)

def power(n,p,q):
    X=[prob(n,j,p) for j in range(n+1)]
    C=[prob(n,j,q) for j in range(n+1)]
    return float(sum(a*b for x,a in enumerate(X) for c,b in enumerate(C) if reject(n,x,c)))

def measured(n,m,H,A,B,start=0):
    J,z=cycle(n,m,.5,-1.,-1.)
    psi=np.column_stack((z,np.zeros_like(z)))
    out=[]
    for j in range(start,start+H):
        psi[:n]=psi[:n]@A[j].T
        psi[n:]=psi[n:]@B[j].T
        result=J[:,:-1]@psi
        out.append(float(np.vdot(result[-1],result[-1]).real))
        psi=result[:-1]
        assert abs(np.vdot(psi,psi).real+sum(out)-1)<1e-12
    return out[-1]

def trial():
    I=np.eye(2)
    A=[np.diag([1.,np.exp(1j*np.pi/4)])]*9
    B=[I[::-1]]*9
    x=measured(4,5,9,A,B)
    c1=measured(4,4,4,A,B)
    c2=measured(4,4,4,A,B,5)
    assert abs(x-.25)<1.e-14 and max(c1,c2)<1.e-14
    rng=np.random.default_rng(8476)
    count=0
    for n in (2,3,4,7,10):
        for k in range(100):
            a,b=np.exp(2j*np.pi*rng.random((2,2*n+1)))
            u,v=np.prod(a[:n]/b[:n]),np.prod(a[n+1:]/b[n+1:])
            A=[z*I for z in a]
            B=[z*I for z in b]
            q0=measured(n,n,n,A,B)
            q1=measured(n,n,n,A,B,n+1)
            p=measured(n,n+1,2*n+1,A,B)
            assert abs(p-(1-(u*v.conjugate()).real)/8)<1e-12
            assert max(abs(q0-(1-u.real)/2),abs(q1-(1-v.real)/2))<1e-12
            assert p<=(q0+q1)/2+1.e-12
            count+=1
    n=40
    assert reject(n,5,0) and not reject(n,4,0)
    for k in range(2*n+1):
        total=sum(comb(n,j)*comb(n,k-j) for j in range(max(0,k-n),min(k,n)+1) if reject(n,j,k-j))
        assert total*20<=comb(2*n,k)
    # Optional independent, symmetric flips of the binary event label.
    rows=[]
    for e in (0,F(1,100),F(1,50),F(1,20),F(1,10)):
        rows.append([float(e),round(power(n,e+(1-2*e)*F(1,4),e),9)])
    return dict(arbitrary_histories=count,calibration=[0,0],ninth=0.25,
                trials_each=n,conditional_totals=2*n+1,
                first_reject_at_zero_controls=5,fisher_5_0=float(F(comb(n,5),comb(2*n,5))),
                sign_flip_rate_and_power=rows)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    out=trial()
    print(out)
    p=Path(__file__).with_suffix('.json')
    if '--record' in sys.argv:p.write_bytes((json.dumps(out,indent=2)+'\n').encode())
    else:assert json.loads(p.read_text(encoding='utf8'))==out
