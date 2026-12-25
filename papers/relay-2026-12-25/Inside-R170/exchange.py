"""Exact checks on F(q,k) = sqrt((1+q^2)(1+k^2))-1. No simulation data."""
from fractions import Fraction as R
from math import isqrt

def enclosure(q):
    scale=10**16
    n=isqrt(int(q*scale**2))
    assert (R(n,scale))**2 <= q < (R(n+1,scale))**2
    return R(n,scale),R(n+1,scale)

def sums(states):
    return tuple(sum(col) for col in zip(*[(q,k,q*k) for q,k in states]))

def energy(states):
    cols=zip(*(enclosure((1+q*q)*(1+k*k)) for q,k in states))
    return tuple(sum(col)-len(states) for col in cols)

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions")
    base=[(2,2),(2,2),(0,1),(0,-1)]
    lo,hi=energy(base)
    n=0
    for i in range(1,257):
        t=R(i,1024)
        after=[(2+t,2-t),(2-t,2+t),(t*t,1),(-t*t,-1)]
        assert sums(base)==sums(after)==(4,4,8)
        assert sums(after[:2])[-1]==8-2*t*t
        l,h=energy(after)
        assert lo>h
        n+=1
    print(n,"four-cell trials conserve both means and total momentum. Energy falls.")
    print("At h=1/4 the released energy is in",lo-h,hi-l)
    print("Released energy, rounded %.10f"%float(lo-h))
    # Exact ratio -H[v,v]/|Q(v)| on the diagonal along v=(1,-1).
    for c in [R(0),R(1,2),R(9,10),R(99,100),1-R(1,10**6)]:
        m=isqrt(int((1+c)/(1-c)))+1
        ratio=R(m*m-1,m*m+1)
        assert ratio>c and R((m-1)**2-1,(m-1)**2+1)<=c
        print("price",c,"first violating positive integer load",m,"ratio",ratio)
    # Two identical counter-flows, using h=1/4 in each and an exact proper rotation.
    t=R(1,4)
    rotated=lambda pairs:[(q,-k) for q,k in pairs]
    a=base[:2]; b=after[:2]
    assert sums(a+rotated(a))==sums(b+rotated(b))==(8,0,0)
    assert energy(a+rotated(a))[0]>energy(b+rotated(b))[1]
    print("Zero total momentum, two equal and opposite changes. Energy falls.")
    print("PASS")
