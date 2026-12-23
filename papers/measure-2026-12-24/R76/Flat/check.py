"""Reproduce the clock graph, fourth moment, and two-bias readout."""
import itertools as it
from fractions import Fraction
from math import asin, atan2, comb, cos, factorial, pi, prod, sin, sqrt
import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(760217)

def unitary(d):
    a = rng.normal(size=(d,d)) + 1j*rng.normal(size=(d,d))
    return np.linalg.qr(a)[0]

def graph(m):
    # Ones are the up slopes, at ascending positions. A move shifts one left.
    words = sorted(it.combinations(range(2*m),m), key=sum, reverse=True)
    indices = {x:i for i,x in enumerate(words)}
    nexts = [dict() for x in words]
    edges = {}
    paths = [1]+[0]*(len(words)-1)
    for i,x in enumerate(words):
        for j in x:
            if j == 0 or j-1 in x:
                continue
            y = tuple(j-1 if a==j else a for a in x)
            k = indices[y]
            assert k>i
            nexts[i][j] = k
            paths[k] += paths[i]
            edges[i,k] = sqrt(j*(2*m-j))/m
    squares = []
    for i,moves in enumerate(nexts):
        for j,l in it.combinations(moves,2):
            a,b = moves[j],moves[l]
            k = nexts[a][l]
            assert nexts[b][j] == k and l-j >= 2
            squares.append((i,a,b,k))
    assert paths[-1] == factorial(m*m)//prod(i+j+1 for i in range(m) for j in range(m))
    assert len(edges) == (2*m-1)*comb(2*m-2,m-1)
    assert len(squares) == comb(2*m-2,2) * comb(2*m-4,m-2)
    return len(words),edges,squares,paths[-1]

def adj(A):
    return A.conj().T

def trace_tests(m,d):
    n,edges,squares,ways = graph(m)
    potential = rng.uniform(-0.25,0.25,n)
    H0 = np.diag(potential)
    for (i,j),w in edges.items():
        H0[i,j] = H0[j,i] = w
    frame = [unitary(d) for _ in range(n)]
    for variant in ('flat','one','all'):
        u = {(i,j):frame[j]@adj(frame[i]) for i,j in edges}
        if variant=='one':
            i,a,_,_ = squares[0]
            u[i,a] *= np.exp(0.52j)
        elif variant=='all':
            u = {e:unitary(d) for e in edges}
        H = np.kron(np.diag(potential),np.eye(d,dtype=complex))
        slot = [slice(i*d,i*d+d) for i in range(n)]
        for (i,j),w in edges.items():
            H[slot[j],slot[i]] = w*u[i,j]
            H[slot[i],slot[j]] = w*adj(u[i,j])
        defect = 0.
        for i,a,b,k in squares:
            A = u[a,k] @ u[i,a]
            B = u[b,k] @ u[i,b]
            wa,wb = edges[i,a]*edges[a,k], edges[i,b]*edges[b,k]
            err = np.linalg.norm(A-B)**2
            defect += 4*wa*wb*err
            # Mean probability coefficient at order t^4 over a tag basis.
            tagged = np.linalg.norm(H[slot[k],:]@H[:,slot[i]])**2/(4*d)
            ref = ((H0[k,:]@H0[:,i])**2)/4
            assert abs(ref-tagged-wa*wb*err/(4*d)) < 1.e-12
        eig0 = np.repeat(np.linalg.eigvalsh(H0),d)
        eig = np.linalg.eigvalsh(H)
        for power in (1,2,3):
            assert abs(sum(eig0**power)-sum(eig**power)) < 5.e-10
        assert abs(sum(eig0**4)-sum(eig**4)-defect) < 5.e-10
        if variant=='flat':
            assert defect < 1.e-24 and max(abs(eig-eig0)) < 1.e-12
            V = np.zeros_like(H)
            for i in range(n):
                V[slot[i],slot[i]] = frame[i]
            assert np.linalg.norm(H-V@np.kron(H0,np.eye(d))@adj(V)) < 1.e-12
        else:
            assert defect > 1.e-4
    return n,len(edges),len(squares),ways

for m in (2,3,4):
    for d in (1,2,3):
        n,e,s,w = trace_tests(m,d)
    print("m=%d, cuts=%d, edges=%d, squares=%d, forward orders=%d"%(m,n,e,s,w))
print("27 tagged graphs passed the first four spectral moments and the opposite-corner coefficient.")
print("m=18, squares=%d, maximal row vs column exchanges=%d"%(comb(34,2)*comb(32,16),comb(18,2)**2))

def ring(phi):
    H = np.zeros((4,4),complex)
    for i,j,w in ((0,1,1),(0,2,1),(1,3,1),(2,3,np.exp(1j*phi))):
        H[j,i],H[i,j] = w,w.conjugate()
    return H

def probability(z,x):
    u = sqrt((1+z)/2)
    return (cos(x*sqrt(2-2*u))-cos(x*sqrt(2+2*u)))**2/4

def measure(phi,x):
    H = ring(phi)
    # Each of four edge prices is I plus its signed hopping block.
    assert np.linalg.eigvalsh(H+4*np.eye(4))[0] >= 2.-1.e-12
    return abs(expm(-1j*x*H)[3,0])**2

def recover(p,x):
    lo,hi = -1.,1.
    for _ in range(56):
        mid = (lo+hi)/2
        if probability(mid,x) < p:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2

def delta(a,b):
    return abs(atan2(sin(a-b),cos(a-b)))

for phi in np.linspace(-pi,pi,101):
    for x in (0.25,1.,pi/2,2.3):
        assert abs(measure(phi,x) - probability(cos(phi),x)) < 1.e-13

for x in (0.25,1.,pi/2,2.3):
    assert abs(measure(0,x)-sin(x)**4) < 1.e-13
    assert measure(pi,x)<1.e-25

slope = (sin(2)/2)**2 / 2
tol = 0.001
radius = asin(sqrt(2)*tol/slope)
assert slope > .1033 and radius < .014
for phi in np.linspace(-pi,pi,501):
    p,q = measure(phi,1.),measure(phi-pi/2,1.)
    assert abs(recover(p,1.)-cos(phi)) < 1.e-13
    assert abs(recover(q,1.)-sin(phi)) < 1.e-13
    for a,b in it.product((-tol,tol),repeat=2):
        x,y = recover(p+a,1.),recover(q+b,1.)
        assert delta(atan2(y,x),phi) <= radius
print("Two settings at gt=1. Inversion on 501 phases and 2004 extreme noise pairs passed.")
print("Slope floor %.9f, angle allowance %.9f radians at 0.001 error."%(slope,radius))
for phi in (0.,pi/3,-pi/3,pi):
    print("phase/pi=%+.6f, first=%.8f, biased=%.8f"%(phi/pi,measure(phi,1.),measure(phi-pi/2,1.)))

# R75 packet design. Reuse T' < 102000 and pi < 355/113.
nclock = 324
factor = (nclock-1) * 630 * Fraction(355,226)
assert factor < 319642
miss = (Fraction(4*102000,10**8)+Fraction(319642,10**10))**2
fail = miss + Fraction(2,10**18)
assert fail < Fraction(17,10**6)
print("Independent tag with defect <= 1e-10. Failure upper bound below 16.909 per million.")
assert fail < Fraction(16909,10**9)
