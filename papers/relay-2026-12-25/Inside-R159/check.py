"""R159. Finite packet and sensitivity checks. Python 3.10+, standard library."""
from math import pi, sin, cos, sqrt
from cmath import exp
from fractions import Fraction as F
from random import Random

def envelope(m,r,sign,theta):
    return [sqrt(2/((m+1)*r))*sin((i//r+1)*pi/(m+1))*sign**(i//r)*exp(1j*theta*i)
            for i in range(m*r)]

def lag(z,j):
    return sum(a*b.conjugate() for a,b in zip(z,z[j:]))

def exact():
    n=0
    for r in range(1,129):
        a=[1]*(2*r)
        b=[1]*r+[-1]*r
        for j in range(r+1):
            p,q=[sum(x*y for x,y in zip(w,w[j:])) for w in [a,b]]
            assert (p,q)==(2*r-j,2*r-3*j)
            assert F(3*p-q,4*r)==1
            n+=1
    print(n,'exact two-block coefficient checks for widths 1 through 128 per block.')

def verify():
    rng=Random(159)
    num=0
    for m in range(2,15):
        c=cos(pi/(m+1))
        for r in range(1,36):
            ang=rng.uniform(-pi,pi)
            p,q=[envelope(m,r,sign,ang) for sign in [1,-1]]
            for j in range(r+1):
                a,b=lag(p,j),lag(q,j)
                want=exp(-1j*j*ang)
                for x,s in [(a,1),(b,-1)]:
                    assert abs(x-want*(1-j/r+s*c*j/r))<1e-12
                assert abs(((1+c)*a-(1-c)*b)/(2*c)-want)<1e-12
                num+=1
            # Highest harmonic. The signed reconstruction pays the dual lower bound.
            assert abs(lag(p,r)/want-c)<1e-12 and abs(lag(q,r)/want+c)<1e-12
    print(num,'complex lag comparisons, both phases of the block signs.')
    for m in (2,3,4,6,10):
        c=cos(pi/(m+1))
        print('%2d blocks   cost %.6f   3D cost %.6f'%(m,1/c,1/c**3))
    # A rectangular 3D comparison including reversed lags
    from itertools import product
    for _ in range(250):
        axes=[(rng.randint(2,7),rng.randint(1,12),rng.uniform(-pi,pi)) for j in range(3)]
        delays=[rng.randint(-r,r) for m,r,t in axes]
        want=exp(-1j*sum(t*d for (_,_,t),d in zip(axes,delays)))
        got=0j
        for signs in product((1,-1),repeat=3):
            val=1
            for (m,r,t),sign,d in zip(axes,signs,delays):
                c=cos(pi/(m+1))
                z=lag(envelope(m,r,sign,t),abs(d))
                val*=(z if d>=0 else z.conjugate())*(1+sign/c)/2
            got+=val
        assert abs(got-want)<1e-12
    print('250 rectangular 3D tests including mixed directions.')
    print('PASS. Coefficients only, no data.')
if __name__=='__main__':
    exact()
    verify()
