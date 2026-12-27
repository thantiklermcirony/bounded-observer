"""Capped width variant. Matrix checks and exact rational crossing for the clock budget."""
from math import cos,pi
from fractions import Fraction as Q
import numpy as np
from scipy.linalg import cholesky,svdvals
from itertools import combinations
def interval(w,n):
    x=Q(314159,100000*(2*w+1))
    y=Q(314160,100000*(2*w+1))
    low=1-y*y/2
    hi=1-x*x/2+x**4/24
    assert 0<low<=hi<1
    return low**(2*n),hi**(2*n)
def show(x,up):
    z=x*10**9
    k=-((-z)//1) if up else z//1
    return f"0.{k:09d}"
def sites(n,r,w,M):
    a=(w-1)//2
    assert w%2 and a<=r and M>=n+2*r+1
    # Extra launch layers at one site. All W fast ports continue after the flight.
    return (r-a)+(a+1)**2+(M-r)*w+w*sum(M-r-j for j in range(n))
if __name__=="__main__":
    tests=0
    for w in range(1,5):
        sets=list(combinations(range(7),w))
        for left in sets:
            for right in sets:
                K=np.isin(np.subtract.outer(right,left),[0,1]).astype(float)/2
                assert svdvals(K)[0]<=cos(pi/(2*w+1))+2e-14
                tests+=1
    print(tests,"input-output subset norm bounds.")
    n=256;r=160;M=2308
    clock=Q(998741802,10**9)
    first=next(w for w in range(1,322) if cos(pi/(2*w+1))**(2*n)*float(clock)>=.99)
    assert interval(first-1,n)[1]*clock<Q(99,100)<interval(first,n)[0]*clock
    print("With the conservative clock factor, first width reaching 99%:",first)
    odd=first if first%2 else first+1
    print("width, conditional lower, conditional upper, joint lower, positions for odd widths")
    for w in sorted(set([first-1,first,odd,321])):
        low,hi=interval(w,n)
        print(w,show(low,False),show(hi,True),show(clock*low,False),sites(n,r,w,M) if w%2 else '-')
    for w in [1,2,3,8,16,32,128,odd,321]:
        K=(np.eye(w)+np.eye(w,k=-1))/2
        for A in (K,K.T):
            E=cholesky(np.eye(w)-A.T@A,lower=False)
            assert np.max(abs(A.T@A+E.T@E-np.eye(w)))<1e-13
            assert np.max(abs(np.triu(E,k=2)))==0
        assert abs(svdvals(K)[0]-cos(pi/(2*w+1)))<1e-12
        x=np.linalg.eigh(K.T@K)[1][:,-1]
        u=x.copy()
        for j in range(n):u=(K if j%2==0 else K.T)@u
        assert abs((x@u)**2-cos(pi/(2*w+1))**(2*n))<1e-11
    print("Nine clipped guide sizes passed local isometry and singular-mode tests.")
    # General storage lower bound. Replace each cube root by an integer lower bound.
    # p=.99, -log(p)<=1/99. Use pi>3.14159.
    m=[M-r-i for i in range(n)]
    from math import isqrt
    d=10**6
    def floor_cbrt(n):
        x=round(n**(1/3))
        while (x+1)**3<=n:x+=1
        while x**3>n:x-=1
        return x
    b=sum(floor_cbrt(d**3*j*j) for j in m)
    q=Q(b,d)**3*99*Q(314159,200000)**2
    val=isqrt(q.numerator//q.denominator)-sum(m)
    print("General nonreturning layered dimensions at p>=99%, at least",val)
