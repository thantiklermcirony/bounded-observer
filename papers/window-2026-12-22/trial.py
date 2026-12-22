"""Pre-experiment design. All data here are calculated. Requires NumPy."""
from fractions import Fraction as F
from itertools import product
from math import asin, comb, pi, sin
from pathlib import Path
import numpy as np
if not __debug__: raise RuntimeError('Enable assertions.')
rng=np.random.default_rng(32158)
def same(a,b):
    np.testing.assert_allclose(a,b,atol=5e-11,rtol=5e-11)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
I=np.eye(2)
Z=np.diag([1,-1])
P=np.diag([0,1])
def kron(*items):
    a=items[0]
    for m in items[1:]: a=np.kron(a,m)
    return a
def direct():
    H=2*pi*np.eye(8)
    for k in ([0,1],[4,7]): H[np.ix_(k,k)]=pi/2*(I-X)
    return H
def designs():
    return [direct(),
        pi/2*(kron(I,I,I-X)+kron(P,I-X,I)),
        pi/2*(kron(I,I,I)-kron(I,X,X)+kron(I-P,I-X,I)),
        pi/2*(kron(Z,Z,I)+kron(I,I,Z))]
def step(H,t):
    e,Q=np.linalg.eigh(H)
    return (Q*np.exp(-1j*t*e))@Q.conj().T
def probe(a):
    v=np.array([1,a])/np.sqrt(2)
    return kron(v,v,v)
def rate(H,s):
    return abs(np.vdot(probe(-1),step(H,s)@probe(1)))**2
def check():
    refs=designs()
    names=['direct','pair A','pair B','saturating pair control']
    print('Clock tick = 1. Spectral width = 2 pi. Read --- from +++.')
    for i,H in enumerate(refs):
        same(np.ptp(np.linalg.eigvalsh(H)),2*pi)
        if i<3:
            for k in (0,1):
                same(abs(step(H,1)[1+6*k,4*k])**2,1)
                same(abs(step(H,2)[4*k,4*k])**2,1)
        if i: same(np.vdot(probe(-1),H@probe(1)),0)
        for s in np.linspace(0,1,241):
            d=sin(pi*s/2)**2
            same(rate(H,s),[d*(1-d),0,0,d*d][i])
        print(f'{names[i]:<24s} P at 1/3 = {rate(H,1/3):.8f}   P at 1/2 = {rate(H,.5):.8f}')
    # If the earlier R13 files are beside this folder, compare all three matrices too.
    opts=[Path('../Inside-Relay'),Path('../records-2026-12-22/collection/Inside-Relay')]
    for path in opts:
        if (path/'halfway.py').is_file():
            import sys
            sys.path.insert(0,str(path.resolve()))
            from halfway import devices
            for a,b in zip(refs[:3],devices(1),strict=True): same(a,b)
            print('R13 source matrices matched.',file=sys.stderr)
            break
    terms=np.array([kron(*m) for m in product([I,X,Y,Z],repeat=3)
                    if 0<sum(a is not I for a in m)<=2])
    for _ in range(300):
        G=np.einsum('i,ijk->jk',rng.normal(size=len(terms)),terms)
        G*=2*pi/np.ptp(np.linalg.eigvalsh(G))
        same(np.vdot(probe(-1),G@probe(1)),0)
        for s in (1/30,1/8,1/3,.5,.72,.98):
            assert rate(G,s)<=sin(pi*s/2)**4+5e-12
    print('1800 noncommuting pair-design checks passed.')
    print(f'Minimum relative width to fit 3/16 with no direct transition = {6/pi*asin((3/16)**.25):.9f}')
    # Drop the width promise. The very same functional form can reach 3/16.
    wider=refs[-1]*(6/pi*asin((3/16)**.25))
    same(rate(wider,1/3),3/16)
    print('Counterexample with a wider pair control matched 3/16.')
def below(n,k,p):
    a,b=p.numerator,p.denominator
    return F(sum(comb(n,r)*a**r*(b-a)**(n-r) for r in range(k)),b**n)
def errors(n,k,p,q):
    return 1-below(n,k,p),below(n,k,q)
def trials():
    # Rational upper bound for sin(pi/6 * 1.02)^4 + 0.01.
    # pi < 22/7. The fifth-degree sine polynomial is an upper bound here.
    x=F(22,7)*F(102,100)/6
    assert x<1 and (x-x**3/6+x**5/120)**4+F(1,100)<F(78,1000)
    print('Exact binomial tails, decimals rounded. Threshold includes equality.')
    for n,k,p,q in [(74,9,F(1,16),F(3,16)),(120,15,F(78,1000),F(71,400))]:
        a,b=errors(n,k,p,q)
        assert a<F(1,20) and b<F(1,20)
        print(f'n={n:3d}  reject at {k:2d}  null <= {p}  alternative >= {q}  false alarm <= {float(a):.9f}  miss <= {float(b):.9f}')
    for n in range(1,74):
        for k in range(1,n+1):
            assert max(errors(n,k,F(1,16),F(3,16)))>F(1,20)
    print('No smaller fixed sample with a deterministic hit threshold meets both ideal 5% targets.')
if __name__=='__main__':
    check()
    trials()
