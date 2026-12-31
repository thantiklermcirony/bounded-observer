"""Finite synthetic checks of the joint comparison bound."""
from fractions import Fraction as F
import numpy as np

rng=np.random.default_rng(53211)

def rand(d,r):
    return rng.normal(size=(d,r))+1j*rng.normal(size=(d,r))

def trial(d,k):
    states=[]
    losses=[]
    for _ in range(k):
        W=rand(d,rng.integers(1,d+1))
        M=W@W.conj().T
        states.append(M/M.trace())
        U=np.linalg.qr(rand(d,d))[0]
        losses.append((U*rng.uniform(size=d))@U.conj().T)
    p=rng.uniform(size=k)
    p/=sum(p)
    avg=sum(q*m for q,m in zip(p,states))
    V=np.array([[(m@s).trace().real for s in states] for m in losses])
    actual=p@V.diagonal()
    redraw=p@V@p
    impurity=1-(avg@avg).trace().real
    assert np.sqrt(redraw)<=np.sqrt(actual)+np.sqrt(max(0,impurity))+1e-10
    ideal=V@p
    tv=.5*sum(abs(p-1/k))
    assert ideal.mean()<=redraw+tv+1e-10
    S=np.eye(d*d).reshape(d,d,d,d).transpose(0,1,3,2).reshape(d*d,d*d)
    assert abs((S@np.kron(avg,avg)).trace().real+impurity-1)<1e-10

if __name__=='__main__':
    for d in [2,3,4,8]:
        for _ in range(75):
            trial(d,6)
    print("300 noncommuting examples, including explicit swap and setting deviation, passed")
    for n in [2,4,8,16,32,64]:
        char=lambda u,j: (u&j).bit_count()%2
        # Correlated preparations hardwire the required parity at A and V.
        # Every answer matches. Redrawing j reveals the loss below.
        redraw=sum(char(u,j)!=char(u,l) for u in range(n) for j in range(n) for l in range(n))
        prob=F(redraw,n**3)
        # At u=0 register is pure, otherwise 50:50 on two orthogonal labels.
        minus=F(n-1,4*n)
        assert prob==2*minus
        assert (1-F(1,n))*F(1,2)<=2*prob
        print(f'{n} inputs, preselected loss 0, redraw {prob}, independent minus {minus}, shared minus 0')
    threshold=F(11,7680)
    assert (1-threshold)**3213<=F(1,100)<(1-threshold)**3212
    print('zero-loss test: 3213 pairs at 1 percent risk threshold')
