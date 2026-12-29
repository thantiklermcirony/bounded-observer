"""Reproducible exact certificate for two calibrated alternatives.
All Taylor coefficients and the truncation bound use rational arithmetic."""
from math import factorial
from fractions import Fraction as F
import numpy as np

t=F(9,4)
order=256
def response(cross,leaf):
    edges=[(0,4,-1),(1,4,2),(2,5,-2),(3,5,1),(4,5,cross)]
    j=np.arange(64)
    perms=[]
    for a,b,w in edges:
        s=((j>>a)^(j>>b))&1
        perms.append((j^(s<<a)^(s<<b),2*w))
    x=j^(1<<leaf)
    A=np.eye(64,dtype=object)[x]
    total=F(0)
    for n in range(order):
        if n%2==0:
            m=sum(A[j,x])
            assert type(m) is int
            total+=(-1)**(n//2)*t**n*m/(64*factorial(n))
        if n+1<order:
            A=sum(w*(A[p,:]-A[:,p]) for p,w in perms)
    err=(36*t)**order/factorial(order)
    assert err<F(1,10**16)
    low=max(0,abs(total)-err)
    high=min(1,abs(total)+err)
    return F(3,8)*(1-high**2), F(3,8)*(1-low**2)

def display(bounds):
    n=10**8
    l,u=bounds
    return f"[{int(l*n)/n:.8f}, {(-((-u*n)//1))/n:.8f}]"

def price():
    # Upper rational bound for (5) of Inside, using 22/7 for pi.
    d=2**20
    h=F(80,d)
    r=F(74,100)
    p=(2*h/r)**3*F(15,1000)
    assert (2*h/r)<F(15,1000)**2
    z=(2+20*F(22,7)*5/h)*p
    a=3*h*144
    b=h*h*144*(2/r+3*72)
    return 2*(b+a*a/2+4*p+z)+(a+4*p+z)**2

if __name__=="__main__":
    c=[response(e,0) for e in (3,-3)]
    for e,ans in zip((3,-3),c):
        print("Hidden strength",e,"leaf A mismatch",display(ans))
    assert c[0][1]<c[1][0]
    assert price()<F(26,10000)
    print("Reader TV <",.0026)
    # |p'| <= 3 sqrt(8)/4 < 17/8 in these units.
    margin=F(17,800)+F(26,10000)
    upper=c[0][1]+margin
    lower=c[1][0]-margin
    print("With reader and timing errors, upper and lower",display((upper,lower)))
    threshold=F(28,100)
    sep=min(threshold-upper,lower-threshold)
    print("sep",float(sep))
    assert sep>F(3,100)
