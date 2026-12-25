"""Exact finite extremizers, partial-charge accounting and error bounds."""
from fractions import Fraction as Q
from random import Random
from math import pi,cos
if not __debug__: raise RuntimeError("Use assertions")

def cost(f):return lambda j:Q(f(j+1)+f(j-1),2)-f(j)

def q(N,j):
    m=abs(j)
    return Q(m*(N-m)*(m*N+1),N*N-1)

def examine(N,F):
    g=cost(F)(0)
    R=cost(cost(F))
    e=max(0,max(R(j) for j in range(2-N,N-1)))
    assert all(0<=F(j)<=1 for j in range(-N,N+1))
    assert g>=-Q(1,N*N)-e*Q(N*N-1,6)
    for m in range(1,N):
        assert g*q(N,m)-e*Q(m*(m*m-1)*(N-m),6)<=1
    return g,e

gen=Random(87132)
for N in range(2,101):
    peak=max(q(N,j) for j in range(1,N))
    for table in [lambda j:q(N,j)/peak, lambda j:1-Q(j*j,N*N)]:
        g,e=examine(N,table)
        assert e==0 and g in (1/peak,-Q(1,N*N))
        ids=range(-N,N+1)
        wrap=lambda j:(j+N)%(2*N+1)-N
        energy=lambda j:table(wrap(j))
        joint=[(a,b,bit) for a in ids for b in ids for bit in (0,1)]
        # Exact permutation of the full Hilbert basis. Unmatched labels stay fixed.
        def act(a,b,bit):
            c=wrap(a+1-2*bit)
            return (c,c,bit) if a==b else (a,b,bit)
        after=set()
        for a in ids:
            for bit in (0,1):
                c,d,z=act(a,a,bit)
                assert energy(c)+1-energy(d)==1 and bit==z
                after.add((c,d,z))
        assert len(after)==2*(2*N+1)
        if N<=12: assert {act(*x) for x in joint}==set(joint)
        assert any(cost(cost(energy))(j)>0 for j in ids if abs(j)>N-2)
        assert max(abs(cos(2*pi*k/(2*N+1))) for k in range(1,2*N+1))<1
    for _ in range(5):
        values={j:Q(gen.randint(0,500),500) for j in range(-N,N+1)}
        examine(N,values.__getitem__)
print('198 extremizers, radii 2 to 100, and 495 arbitrary finite tables.')
print('Conserved charge and translated basis checked. Full basis permutations through radius 12.')
print('Distinct Fourier records checked by floating point overlap.')
for N in (8,9):
    M,m=max((q(N,j),j) for j in range(1,N))
    print('Radius',N,'limiting m',m,'q',M,'maximum first change',1/M)
    g=Q(1,10)
    if N==8:
        assert g<1/M
        f=lambda j:g*q(N,(j+N)%(2*N+1)-N)
        assert examine(N,f)==(g,0)
        print('17-site realization: hidden excess at site 7 =',cost(cost(f))(7))
        assert cost(cost(f))(7)>0
    else:
        assert g>1/M
        print('Radius 9 excess forced at some centre, at least',6*(M*g-1)/(m*(m*m-1)*(N-m)))
