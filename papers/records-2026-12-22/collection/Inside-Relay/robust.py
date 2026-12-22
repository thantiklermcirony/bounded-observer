"""Operator norm witnesses from measured populations, using synthetic data only."""
from math import pi,sqrt,sin,cos
import numpy as np
from halfway import devices,prod,I,X,P
from receiver import location,solve

def short(s,width,p0,p1):
    return max(0.,abs(sqrt(p1)-sqrt(p0))/s - s*(width/2)**2)/2

def err(fidelity):
    return sqrt(2*max(0,1-sqrt(fidelity)))

def half(width,p0,p1,f0,ret0,ret1):
    # f0 is the probability of reaching |0,0,1> on input zero.
    # No first-tick fidelity for input one enters this certificate.
    eta=max(0.,width-2*pi)
    assert eta<pi
    factor=(pi+eta)/(4*cos(eta/2))
    delta0=factor*err(ret0)
    delta1=factor*err(ret1)
    slack=lambda d:(.5+1/pi)*d
    # Loosest phase-free lower bound. No knowledge of input-one endpoint needed.
    lower=max(0.,sqrt(p1)-slack(delta1)-.5)
    upper=sqrt(p0)+slack(delta0)+.5*(err(f0)+delta0)
    return pi/2*max(0.,lower-upper)

def strong(width,p0,p1,f0,f1,ret0,ret1):
    eta=max(0.,width-2*pi)
    assert eta<pi
    factor=(pi+eta)/(4*cos(eta/2))
    delta=factor*err(ret1)
    m=(.5+1/pi)*delta
    cross=(width/(2*pi))*(err(f1)+delta)
    lower=sqrt(max(0.,max(0.,sqrt(p1)-m)**2-.25-cross))
    delta0=factor*err(ret0)
    upper=sqrt(p0)+(.5+1/pi)*delta0+.5*(err(f0)+delta0)
    return max(pi/2*(lower-upper),half(width,p0,p1,f0,ret0,ret1))

def probe(G):
    E,D,state=solve(G,2,2,2)
    width=E[-1]-E[0]
    def sample(s):
        v=abs(state(s))**2
        return [v[location(i,1,1,2,2),i] for i in range(2)]
    p=sample(.5)
    f=[abs(state(1)[location(i,i,1,2,2),i])**2 for i in range(2)]
    r=[abs(state(2)[location(i,0,0,2,2),i])**2 for i in range(2)]
    a=max(short(s,width,*sample(s)) for s in [.04,.08,.16,.4])
    b=strong(width,*p,*f,*r)
    v=[abs(G[location(i,1,1,2,2),location(i,0,0,2,2)]) for i in range(2)]
    actual=abs(v[1]-v[0])/2
    assert max(a,b)<=actual+1e-7,(a,b,actual)
    return a,b,actual

if __name__=='__main__':
    D,A,B=devices(1)
    print('Lower bounds on distance from every pairwise generator in units of 1/t')
    print('Synthetic generator     short    halfway    actual two-entry witness')
    for name,G in [('minimum',D),('pair A',A),('pair B',B),('minimum + 1% timing',1.01*D)]:
        print(f'{name:21}'+''.join(f'{x:10.5f}' for x in probe(G)))
    print('Conservative example with width <= 2.01*pi, P1 >= .49, P0 <= .01')
    for f in [.9999,.999,.99]:
        print(f'copy and return probabilities >= {f:.4f}: {strong(2.01*pi,.01,.49,f,f,f,f):.5f}')
    rng=np.random.default_rng(4927)
    pauli=[I,X,np.diag([1.,-1.]),np.array([[0,-1j],[1j,0]])]
    pair_terms=np.array([prod(a,b,c) for a in pauli for b in pauli for c in pauli
                         if a is I or b is I or c is I])
    for j in range(1500):
        pairwise=j%3!=0
        base=(D,A,B)[j%3]
        if pairwise:
            H=np.einsum('i,ijk->jk',rng.normal(size=len(pair_terms)),pair_terms)
        else:
            Z=rng.normal(size=(8,8))+1j*rng.normal(size=(8,8))
            H=(Z+Z.conj().T)/2
        H/=np.linalg.norm(H,2)
        G=rng.uniform(.98,1.02)*base+10.**rng.uniform(-5,-.1)*H
        a,b,actual=probe(G)
        if pairwise: assert max(a,b,actual)<1.e-7
    print('Passed 500 joint and 1000 pairwise perturbations including timing changes.')
