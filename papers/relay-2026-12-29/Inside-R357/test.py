"""R357. Predeclared four-setting test. Exact integer and rational comparisons."""
from fractions import Fraction as F
from itertools import product
from math import factorial
import sys

N=(4000,1200,800,2000)
C=(1840,984,216,1720)
WEIGHT=(3,10,15,6)
LIMIT=4_800_000
GRID=20
SCALE=1<<56
CAP=400*GRID


def score(k,hits):
    if k not in (1,3) or len(hits)!=4 or any(not 0<=a<=k*n for a,n in zip(hits,N)):
        raise ValueError("Use k=1 or 3, then four hit counts within the stated budgets")
    return sum(w*(a-k*c)**2 for w,a,c in zip(WEIGHT,hits,C))


def target():
    # cos(theta)=-4/5. Enumerate tick choices. A sign between waits
    # exchanges the two phase coordinates, so the exponents subtract.
    cos=[F(1),F(-4,5)]
    for _ in range(5):
        cos.append(2*cos[1]*cos[-1]-cos[-2])

    def setting(m,flip):
        ans=F(0)
        for path in product((1,2),repeat=m):
            exponent=abs(path[0]-path[1]) if flip else sum(path)
            wt=F(3**path.count(1),4**m)
            ans+=wt*(1+cos[exponent])/2
        return ans
    return tuple(setting(i,False) for i in (1,2,3))+(setting(2,True),)


def witness(p):
    x,y,z,e=p
    delta=(1-x)**2+x*x-(y+e)/2
    D=(1-x)*(1-z)-(x-y)**2
    return D,delta


def polynomial():
    assert all(w*n==12000 for w,n in zip(WEIGHT,N))
    assert LIMIT==12000*400
    # Both sides are at most quadratic in each variable. Three values apiece
    # certify the identity over the rationals by interpolation.
    for p in product((F(0),F(1,2),F(1)),repeat=4):
        x,y,z,e=p
        D,delta=witness(p)
        q=sum(n*(v-F(c,n))**2 for n,c,v in zip(N,C,p))
        assert q+400*(D-4*delta)==(
            F(34804,75)+150*(x-F(22,75))**2+800*(y+x/2-F(73,100))**2
            +800*(z+x/4-F(13,25))**2+2000*(e-F(33,50))**2)


def upper_exp_minus(x):
    assert x>=0
    return 1/sum(x**j/factorial(j) for j in range(25))


def histogram(k,n,c,p):
    # Round score contributions upward in steps of 1/GRID.
    # Round masses down to multiples of 1/SCALE.
    trials=k*n
    a=p.numerator
    b=p.denominator-a
    denom=(a+b)**trials
    numer=b**trials
    bins=[0]*(CAP+1)
    div=k*k*n
    for j in range(trials+1):
        cell=(GRID*(j-k*c)**2+div-1)//div
        if cell<=CAP:
            bins[cell]+=(numer*SCALE)//denom
        if j<trials:
            numer,r=divmod(numer*(trials-j)*a,(j+1)*b)
            assert not r
    assert numer==a**trials and sum(bins)<=SCALE
    return bins


def success_lower(k,means):
    # Encode polynomials as large integers with 232-bit coefficients.
    # All partial products have nonnegative coefficient sum at most 2^224.
    width=29
    assert 1<<(8*width)>SCALE**4
    poly=1
    for n,c,p in zip(N,C,means):
        bins=histogram(k,n,c,p)
        packed=b''.join(j.to_bytes(width,'little') for j in bins)
        poly*=int.from_bytes(packed,'little')
        # Discard degrees above the cutoff. Future degrees cannot decrease.
        poly&=(1<<(8*width*(CAP+1)))-1
    raw=poly.to_bytes(width*(CAP+1),'little')
    total=sum(int.from_bytes(raw[i:i+width],'little') for i in range(0,len(raw),width))
    return F(total,SCALE**4)


def certify(k,eps,t):
    assert F(2154,100)**2<F(34804,75) and 8000<90**2
    gap=F(154,100)-90*eps
    assert gap>0
    false=upper_exp_minus(2*k*gap**2)
    near=tuple(F(c,n) for c,n in zip(C,N))
    signs=[1 if x>p else -1 for x,p in zip(near,t)]
    worst=tuple(p-sign*eps for p,sign in zip(t,signs))
    power=success_lower(k,worst)
    if eps:
        for n,c,p in zip(N,near,t):
            assert abs(c-p)>eps and 2*k*n*(abs(c-p)-eps)**2>50
        power-=4*upper_exp_minus(F(50))
    assert false<F(1,100) and power>F(99,100)
    print(f"k={k}, drift <= {eps}, launches {sum(N)*k}, bells {12800*k}, flips {2000*k}")
    print("False rejection <=", (10**6*false).__ceil__(), "/ 1000000")
    print("Power           >=", (10**6*power).__floor__(), "/ 1000000")


def checks():
    t=target()
    assert witness(t)==(F(265629375,10**9),0)
    print("Target probabilities",*(str(x) for x in t))
    polynomial()
    print("Polynomial identity certified on a 3^4 grid.")
    assert sum(a*n for a,n in zip((1,2,3,2),N))==12800
    for k,eps in ((1,F(0)),(3,F(1,200))):
        assert score(k,[c*k for c in C])==0
        assert score(k,[0]*4)>k*k*LIMIT
        certify(k,eps,t)
    print("PASS")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    if len(sys.argv)==1:
        checks()
    else:
        if len(sys.argv)!=6:
            raise SystemExit("Usage: python test.py k hits1 hits2 hits3 hitsEcho")
        k,*hits=map(int,sys.argv[1:])
        value=score(k,hits)
        print("Score",value,"cutoff",k*k*LIMIT)
        print("Reject fixed rank-one model" if value<=k*k*LIMIT else "Do not reject")
