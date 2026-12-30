"""Test exact small-angle rotations and the distinct single-correlation experiment."""
from math import asin,atan,cos,sin,tan,pi,factorial
from functools import reduce
import numpy as np

I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
ops={"I":I,"X":X,"Y":Y,"Z":Z}


def word(s):
    return reduce(np.kron,[ops[c] for c in s])


def rot(p,t):
    return np.eye(len(p))*cos(t)-1j*sin(t)*p


def build(ps,t):
    """Return a list of pulses in matrix multiplication order."""
    m=len(ps)
    if m==1:
        return [(ps[0],t)]
    u=sin(t)**(1/m)
    b=asin(u)
    seq=[]
    for _ in range(m-1):
        a=0.5*asin(sin(t)/u)
        g=0.5*atan(cos(2*a)*tan(b))
        seq.append(g)
        t=a
    chain=[(ps[0],t)]
    for p,g in zip(ps[1:],reversed(seq)):
        inv=[(q,-v) for q,v in reversed(chain)]
        chain=[(p,-g)]+chain+[(p,b)]+inv+[(p,-g)]
    return chain


def check(ps):
    target=ps[0]
    for p in ps[1:]:
        assert np.allclose(target@p,-p@target)
        target=-1j*target@p
    m=len(ps)
    for t in [1e-7,0.0001,0.01,0.1,0.5,1.0,1.5]:
        ops1=build(ps,t)
        u=reduce(np.matmul,[rot(p,a) for p,a in ops1])
        assert len(ops1)==2**(m+1)-3
        assert np.linalg.norm(u-rot(target,t),ord=2)<2e-11
        if m>1:
            assert sum(abs(a) for _,a in ops1) <= (5*2**(m-2)-2)*asin(sin(t)**(1/m))+1e-12
    return target


if __name__=="__main__":
    for m in range(1,10):
        check([X]+[Z]*(m-1))
    ps=[word(s) for s in ("XIZI","YIIX","ZIYI")]
    target=check(ps)
    assert abs(np.trace(target@word("IIXX"))/16)==1
    print("Exact synthesis checks for 10 Pauli lists at 7 angles each")
    # Starting from Z3, add 1, add 4, remove 1 via 3, end at Y3 X4.
    b=word("IIZI")
    c=word("IIYX")
    grow=[word(s) for s in ("XIYI","YIIX","ZIZI")]
    for t in (0.01,0.02,0.05,0.1,0.25,0.50,1.0):
        # Apply Heisenberg rotations in listed order.
        a=b.copy()
        for p in grow:
            u=rot(p,t/3)
            a=u.conj().T @ a @ u
        observed=abs(np.trace(c@a)/16)
        assert abs(observed-sin(2*t/3)**3)<1e-13
        assert observed<=(2*t)**3/factorial(3)
        v=rot(word("IIXI"),t)
        direct=abs(np.trace(word("IIYI")@v.conj().T@b@v)/16)
        assert abs(direct-abs(sin(2*t)))<1e-13
        if t==0.1:
            print(f"Jt=0.1 path {direct:.9f}  star witness {observed:.9f}  star ceiling {(2*t)**3/6:.9f}")
    print("Seven path and star comparisons passed. Generated matrices only.")
