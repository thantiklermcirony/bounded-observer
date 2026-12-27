"""Conditional readout sampling on the 18-site example. Reference fit is deliberately strict."""
from chain import generate
from pulses import infer_return,invert
from filter import X,Y,Z,I,local
import numpy as np
from math import sqrt

links=np.r_[np.ones(4),np.linspace(1,2.2,13)]

def identity():
    # Three Majoranas suffice here with the orthogonal remainder taken as a fourth.
    J=np.eye(4)
    R=[np.kron(X,I),np.kron(Y,I),np.kron(Z,X),np.kron(Z,Y)]
    P=1j*R[0]@R[1]
    Q=1j*R[1]@R[2]
    state=(J+P)/4
    G=(J+Q)/2
    rng=np.random.default_rng(62)
    for _ in range(100):
        v=rng.normal(size=4)
        v/=np.linalg.norm(v)
        A=sum(a*m for a,m in zip(v,R))
        for sign,B in [(-1,A@R[0]),(1,R[0]@A)]:
            c=2*np.trace(G@B@state).real
            b=2*np.trace(G@B@state@B.conj().T).real
            assert abs(c-v[0]-sign*v[2])<1e-12
            assert abs(b-1-2*sign*v[0]*v[2])<1e-12
    print('200 direct Clifford products reproduce the compressed probabilities.')

def draw(c,b,n,rng):
    p=.5+c/(1+b)
    z=1/(1+b)
    assert min(p)>-1e-12 and max(p)<1+1e-12
    x=2*rng.binomial(n,np.clip(p,0,1))/n-1
    zhat=rng.binomial(n,z)/n
    assert min(zhat)>0
    return x/(2*zhat)

def trial(dt,n,trials=100):
    rng=np.random.default_rng(1372)
    a,b,_=generate(links,dt,20)
    C=np.r_[a[1:],b]
    # <G B rho B*> / <G rho> for the two orientations.
    H=np.diag(-1/links,1)+np.diag(-1/links,-1)
    E,V=np.linalg.eigh(H)
    f=np.cos(np.outer(np.arange(1,40)*dt,E))@(V[0]**2)
    timed=np.r_[f,f[:20]]
    B=1+2*timed*(C-timed)
    outcomes=[]
    for _ in range(trials):
        observed=draw(C,B,n,rng)
        try:
            samples,r=infer_return(np.r_[1.,observed[:39]],observed[39:],20,30/sqrt(n))
            v=invert(samples,dt,30/sqrt(n))
            if len(v)!=17:continue
            outcomes.append(max(abs(1/v-links)))
        except (np.linalg.LinAlgError,AssertionError):
            continue
    print(f'{dt:.2f} {n:14d} {len(outcomes):3d}/{trials} {sum(e<.01 for e in outcomes):3d}/{trials}')
def main():
    identity()
    print('step  survivors per basis  returned size 18    max link error below .01')
    for step in [1.5,1.62]:
        for n in [10**6,10**9,10**12,10**15]:
            trial(step,n)
if __name__=='__main__':main()
