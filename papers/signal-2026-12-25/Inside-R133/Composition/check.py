"""Exact finite checks using only rational arithmetic."""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Use assertions")


def two(a,b):
    return {a:Q(b,a+b),-b:Q(a,a+b)}


def three(n,v,s=1):
    u=Q(v,n*(n+1))
    return {s*n:u,-s:n*u,0:1-(n+1)*u}


def mean(p,f):
    return sum(q*f(k) for k,q in p.items())


def variance(p):
    assert sum(p.values())==1 and min(p.values())>=0
    assert mean(p,lambda k:k)==0
    return mean(p,lambda k:k*k)


def bill(p,f):
    return mean(p,f)-f(0)


def excess(f,i):
    return Q(f(i+2)-4*f(i+1)+6*f(i)-4*f(i-1)+f(i-2),4)


def convolve(p,r):
    out={}
    for i,a in p.items():
        for j,b in r.items():
            out[i+j]=out.get(i+j,0)+a*b
    return out


def gap(p,c):
    # Squared separation at cos(t)=c via the Chebyshev recurrence.
    z=[1,c]
    for _ in range(2,max(p)-min(p)+1):
        z.append(2*c*z[-1]-z[-2])
    return 1-sum(p[i]*p[j]*z[abs(i-j)] for i in p for j in p)


def run():
    f=lambda i:7+3*i+2*i*i
    fake=lambda i:i*i+int(i!=0)
    for a,b in product(range(1,33),repeat=2):
        p=two(a,b)
        assert variance(p)==a*b and bill(p,f)==2*a*b
        assert bill(p,fake)==a*b+1
    assert excess(fake,1)==1
    print("1024 two-branch records. Equal cost ordering for quadratic and jump fake.")
    print("Excess at translated launch 1 for jump fake =",excess(fake,1))

    for n,s,d in product(range(1,33),(-1,1),(Q(1,2),Q(1,8),Q(1,100))):
        for v in [(1-d)/2,(1+d)/2]:
            p=three(n,v,s)
            assert variance(p)==v
            for F in [f,fake,lambda i:i**4-9*i+17]:
                x=Q((F(s*n)-F(0))+n*(F(-s)-F(0)),n*(n+1))
                assert bill(p,F)==x*v
            assert bill(p,f)==2*v
    print("384 three-branch records. Mean and variance identities on both rays.")
    z=lambda i:i**4
    for a,b,c,d in product(range(1,6),repeat=4):
        p,r=two(a,b),two(c,d)
        assert bill(convolve(p,r),z)>=bill(p,z)
    assert excess(z,0)==6
    print("625 independent refinements. Quartic charge monotone, excess 6.")

    alt=lambda j: j*j+Q(j%2,2)
    assert all(excess(alt,i)==(1 if i%2 else -1) for i in range(-50,51))
    for n in range(2,66,2):
        for k in range(17):
            v=Q(k*n*n,16)
            p={n:Q(k,32),-n:Q(k,32),0:1-Q(k,16)}
            assert variance(p)==bill(p,alt)==bill(p,lambda j:j*j)==v
    print("544 matched optimum constructions. Odd-site excess = 1.")

    # R132 finite supply. Cyclic labels range from -8 to 8.
    def ring(j):
        k=abs((j+8)%17-8)
        return Q(k*(8-k)*(8*k+1),630)
    assert all(0<=ring(j)<=1 for j in range(-8,9))
    assert all(excess(ring,j)<=0 for j in range(-6,7))
    assert excess(ring,7)==Q(73,280)
    a=two(1,1)
    b=three(2,Q(9,8))
    assert b=={2:Q(3,16),-1:Q(3,8),0:Q(7,16)}
    assert variance(b)==Q(9,8)
    assert bill(b,ring)==Q(55,56)*bill(a,ring)
    assert bill(a,ring)-bill(b,ring)==Q(1,560)
    print("17 sites. First failing positive centre 7. Charge",bill(a,ring),"versus",bill(b,ring))
    print("Saving",bill(a,ring)-bill(b,ring),"per unit span.")
    # 3 < pi < 22/7, and 1-t^2/2 <= cos(t) <= 1-t^2/2+t^4/24.
    lo,hi=Q(6,17),Q(44,119)
    L,H=Q(93,100),Q(94,100)
    assert L < 1-hi**2/2 and 1-lo**2/2+hi**4/24 < H
    # Four points suffice for the identity of polynomials of degree at most three.
    for x in [Q(0),Q(1),Q(-1),Q(1,2)]:
        assert gap(b,x)-gap(a,x)==(1-x)*(36*x*x-7*x-13)/64
    lower=(1-H)*(36*L**2-7*H-13)/64
    assert lower>Q(1,100)
    print("Adjacent squared separation gain at least",lower,"> 1/100.")
    assert gap(b,Q(0)) < gap(a,Q(0))
    print("Dominance fails for a quarter-turn in the continuous calibration family.")


if __name__=="__main__":
    run()
