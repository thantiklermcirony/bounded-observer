"""Synthetic checks of single-record hyperbolic storage, no physical data."""
from math import acosh, asinh, sqrt,log, log1p, cosh, exp, ceil, atan,pi,tanh
from itertools import product,combinations
from fractions import Fraction as F

def apply(b,w,h,B,q):
    return (q*w+b)/B,h/B
def encode(seq,B,q):
    w,h=0j,1.
    for b in seq:w,h=apply(b,w,h,B,q)
    return w,h
def D(w,h):
    return 1+abs(w)**2+h*h
def delta(a,b):
    w,h=a; z,t=b
    return abs(w-z)**2+(h-t)**2
def dist(a,b):
    return 2*asinh(sqrt(delta(a,b)/(4*a[1]*b[1])))
def infidelity(a,b):
    return delta(a,b)/(D(*a)*D(*b))
def raw_fidelity(a,b):
    w,h=a;z,t=b
    return ((abs(w)**2+h*h)*(abs(z)**2+t*t)+1+2*(w*z.conjugate()).real+2*h*t)/(D(*a)*D(*b))
def suffix(a,b):
    k=0
    for x,y in zip(reversed(a),reversed(b)):
        if x!=y: break
        k+=1
    return k
def enumerate_tree(B,q,n):
    nodes={w:encode(w,B,q) for i in range(n+1) for w in product((-1,1),repeat=i)}
    low,high=float('inf'),float('-inf')
    sep=float('inf')
    for x,y in combinations(nodes,2):
        a,b=nodes[x],nodes[y];d=dist(a,b)
        k=suffix(x,y)
        gap=d-(len(x)+len(y)-2*k)*log(B)
        low,high=min(low,gap),max(high,gap)
        sep=min(sep,d)
        assert abs((1-raw_fidelity(a,b))-infidelity(a,b))<2e-14
        if len(x)==len(y)==k+1:assert abs(d-2*asinh(1))<2e-10
        assert abs((cosh(d)-1)/(2*cosh(dist(a,(0j,1)))*cosh(dist(b,(0j,1))))-infidelity(a,b))<1e-12
    mass=sum((B**2/(2*(1+B**2)))**n*D(*v)/2 for w,v in nodes.items() if len(w)==n)
    expected=(B**2/(1+B**2))**n*(1+B**(-2*n)+(1-B**(-2*n))/(B**2-1))/2
    assert abs(expected-mass)<2e-13
    print(f"B={B:.5f}, q={q}, {len(nodes)} nodes, min distance {sep:.6f}, additive deviation [{low:.6f},{high:.6f}], mass depth {n} {mass:.6f}")
def harder(n,B,q,eps=.05):
    a=encode((1,)*n,B,q)
    b=encode((-1,)+(1,)*(n-1),B,q)
    # Exact spacing 2 B^-n avoids subtracting close numbers.
    d=4*B**(-2*n)/(D(*a)*D(*b))
    return d,log(4*eps*(1-eps))/log1p(-d)
def main():
    for B,q in [(3,1),(2.05,1),(1.5,1j),(1.42,1j)]:enumerate_tree(B,q,7)
    print("Oldest bit differs. Both words have all subsequent signs positive.")
    print("Base, depth, infidelity, necessary copies for equal-prior error <=5% (lower bound before rounding)")
    for b,q in [(3,1),(2.05,1),(1.5,1j)]:
        for n in (1,3,5,8,10,20):
            d,N=harder(n,b,q)
            print(f"{b:.2f} {n} {d:.9g} {N:.9g}")
    # Exact rational 3-adic examples for the count at selected depths
    for n in (1,5,10):
        h=F(1,3**n);x=(1-h)/2;z=x-2*h
        d=4*h*h/((1+x*x+h*h)*(1+z*z+h*h))
        assert abs(float(d)-harder(n,3,1)[0])<1e-15
    print("Distance of all such sibling pairs",2*asinh(1))
    print("Query budget 5%: no inverse map is itself a free readout.")
if __name__=='__main__':main()
