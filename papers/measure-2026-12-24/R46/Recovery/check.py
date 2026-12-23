"""Four free modes. Standard library only. Check the finite identities before taking floats."""
from fractions import Fraction as F
from math import pi, isqrt, sqrt
from cmath import exp
from itertools import product
from functools import reduce
from math import lcm

def levels(d):
    gaps=list(range(1,2*d,2))
    k=lcm(*gaps)
    while k<gaps[-1]**2:k*=3
    m=[(k//g-g)//2 for g in gaps]
    n=[a+g for a,g in zip(m,gaps)]
    assert min(m)>=0 and len(set(m))==d
    assert all((b*b-a*a==k and b-a==2*j+1) for j,(a,b) in enumerate(zip(m,n)))
    return k,m,n

def overlap(a,b):
    return abs(sum(x.conjugate()*y for x,y in zip(a,b)))**2
def wave(z,t,m):
    return [exp(-1j*pi*(t*a+2*j*z)/len(m))/sqrt(len(m)) for j,a in enumerate(m)]
def propagation(v,n,t):
    return [a*exp(-1j*pi*t*b/len(n)) for a,b in zip(v,n)]
def read(v,t,m):
    return [overlap(v,wave(i,t,m)) for i in range(len(m))]
def exact():
    k,m,n=levels(4)
    assert k==4**2+5**2+8**2==105
    assert m==[52,16,8,4] and n==[53,19,13,11]
    assert all(a%4==0 for a in m)
    print('k',k,'m',m,'n',n)
    # four phases indexed modulo 8. A sum vanishes by opposite pairs.
    for a,b in product(range(4),repeat=2):
        residues=[(2*j*(a-b))%8 for j in range(4)]
        assert all(residues.count(t)==residues.count(t+4) for t in range(4))==(a!=b)
    print('source,fault / first,faulted,second,third / decoded source,old record')
    for x,f in product(range(2),repeat=2):
        y=x^f
        spectrum=n if x else m
        blank=wave(0,0,m)
        first=propagation(blank,spectrum,1)
        assert read(first,1,m)[x]>1-1e-13
        v=wave(y,1,m) # overall phase is immaterial
        assert all(abs(abs(a)-abs(b))<1e-14 for a,b in zip(first,v))
        for t in range(1,13):
            evolved=propagation(v,spectrum,t-1)
            assert read(evolved,t,m)[(y+(t-1)*x)%4]>1-1e-13
        last=y+2*x
        assert (last//2,last%2)==(x,y)
        assert (y+x)%2==f and (y+x==1)==bool(f)
        print((x,f),(x,y,y+x,last),(last//2,last%2))
    for d in range(2,41):
        k,m,n=levels(d)
        for j,(a,b) in enumerate(zip(m,n)):
            assert (b-a-1)% (2*d)==2*j
    print('Integer spectra and gap identities checked for sizes 2 through 40.')

def approx(N):
    # Exact m, no rounding. j=0 gets coefficient 5, other j use 2j mod 5.
    assert N%24==0
    h=[5,2,4,1,3]
    m=[5*N//(2*a) for a in h]
    assert all(2*i*a==5*N for i,a in zip(m,h))
    worst=0.
    for k,x in [(0,0),(105,0),(33,1),(273,1)]:
        assert 2*k%5==x
        delta=[2*pi*N*k*k/(2*i*(sqrt(i*i+k)+i)**2) for i in m]
        assert all(0<=e<=pi*N*k*k/(4*min(m)**3)+1e-20 for e in delta)
        # Relative to exact shift after one interval
        v=[exp(1j*e) for e in delta]
        for f in (0,1):
            # Swap code words zero and one by a full reflection if damaged.
            # In the Fourier basis use j -> -j together with one unit of phase.
            for t in range(1,4):
                amp=sum(v[-j if f else j]*v[j]**(t-1) for j in range(5))/5
                worst=max(worst,1-abs(amp)**2)
    # subtract a common phase halfway between the two extremal possible errors
    bound=(3*pi*N*273**2/(8*min(m)**3))**2
    assert worst<bound+1e-14
    print('N=%d m=%s worst sampled word loss %.10g certified < %.10g'%
          (N,m,worst,bound*1.00000001))

if __name__=='__main__':
    if not __debug__:raise SystemExit('enable assertions')
    exact()
    for n in (2400,4800,9600,24000):approx(n)
