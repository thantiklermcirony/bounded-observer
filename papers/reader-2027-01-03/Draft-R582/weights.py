"""Two-copy comparison of a proposed shift, plus finite-precision checks."""
import numpy as np
from math import ceil,log,pi
from common import letters,I,J
def swap(d):
    return np.eye(d*d).reshape(d,d,d,d).transpose(0,1,3,2).reshape(d*d,d*d)
def reading(G,r):
    idn=np.eye(len(G))
    gd=G.conj().T
    O=(np.kron(G@gd+r*r*gd@G,idn)-2*r*np.kron(G,gd))@swap(len(G))
    return (O+O.conj().T)/2
def score(R,G,r):
    return np.linalg.norm(R@G-r*G@R)**2
def expectation(R,O):
    return np.trace(np.kron(R,R)@O).real
def setup():
    G=np.kron(np.array([[0.,1],[0.,0]]),np.eye(2))
    L=reading(G,2.)
    w=np.linalg.eigvalsh(L)
    print('Eigenvalue range %.8f %.8f'%(w.min(),w.max()))
    for p in [[4,2,2,1],[5,1,1,2]]:
        R=np.diag(p)/9
        a=np.trace(R@G@G.T);b=np.trace(R@G.T@G)
        val=expectation(R,L)
        assert abs(val-score(R,G,2.))<1e-13 and abs(a/b-2)<1e-12
        print('populations',p,'/9, local ratio %.1f, discrepancy %.10f'%(a/b,val))
    shots=ceil(log(100)*(w.max()-w.min())**2/(2*(1/9)**2))
    print('N two-copy measurements sufficient for each tail <=.01 at cutoff 1/9:',shots)
    # Diagonal states have a simpler two-sample score using matching spectator values.
    # Score[(a,b),(c,d)] = delta[b,d] * (1,-r)[a]*(1,-r)[c].
    for p in [[4,2,2,1],[5,1,1,2]]:
        vals=np.array([[int((x%2)==(y%2))*(1,-2)[x//2]*(1,-2)[y//2] for x in range(4)] for y in range(4)])
        assert abs(np.array(p)@vals@np.array(p)/81-expectation(np.diag(p)/9,L))<1e-13
    print('Diagonal score range',vals.min(),vals.max(),'N',ceil(36*log(100)*81/2))
    print('Discarding spectator information gives zero defect in both cases.')
    assert abs(np.linalg.norm(np.kron(np.diag([1.,0.]),np.eye(2)))**2-2)<1e-12
def moving():
    # beta=ln 2/2, H=SWAP. Up to normalization exp(beta*H) is 3I+SWAP.
    R=np.array((3*I+J)/14,complex)
    # Numpy object division here produces exact fractions before conversion.
    assert abs(np.trace(R)-1)<1e-13
    rates=[1,2]
    records=letters()
    for G,(u,v) in records:
        r=2**(float(u+2*v)/4)
        assert score(R,np.array(G,complex),r)<1e-25
    print('24 harmonics of interacting clock passed at signed scale log(2)/2, rates',rates)
    vals=[score(R,np.array(G,complex),2**(float(u+v)/4)) for G,(u,v) in records]
    assert max(vals)>1e-5
    print('Wrong 1:1 clock has maximum squared discrepancy %.10f'%max(vals))
def random_checks():
    rng=np.random.default_rng(582)
    def cm(d):return rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    for i in range(512):
        n=2+i%4
        A=cm(n);R=A@A.conj().T;R/=R.trace()
        G=cm(n);G/=np.linalg.norm(G,2)
        r=np.exp(rng.uniform(-3,3))
        t=rng.uniform(-4,4)
        gap=score(R,G,r)
        obs=expectation(R,reading(G,r))
        assert abs(obs-gap)<1e-11
        w,v=np.linalg.eigh(R)
        Q=v.conj().T@G@v
        delta=abs(np.exp(1j*t*(np.log(w[:,None])-np.log(w[None,:])))-np.exp(1j*t*log(r)))
        seen=np.sum(abs(Q)**2*delta**2*w[None,:])
        assert seen<=max(8.,4*abs(t))*np.linalg.norm(G)*gap**.5/r+1e-11
    print('512 random two-copy and finite-time checks passed')
if __name__=='__main__':
    setup();moving();random_checks()
