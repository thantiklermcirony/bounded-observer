"""Two sequential records. Direct evolution, a classical rival and design probabilities."""
from root import adj, n2, eye, kron, flow, frame, assemble, close, herm, pi, sqrt, star
from ports import shared
import numpy as np
from math import comb


def data(U,d,x):
    # Order (R1,A1,R2,A2,H), normalized input, H last.
    n = len(x)
    pair = eye(d).reshape(-1)/sqrt(d)
    a = kron(pair[:,None],x).reshape(d,d*n)
    first = (a@U.T).reshape(d*d,n)
    extra = first[:,None,:]*pair[None,:,None]
    final = (extra.reshape(d*d*d,d*n)@U.T).reshape(d*d,d*d,n)
    close(n2(final),1.)
    antisymmetric = (final-final.swapaxes(0,1))/2
    p = n2(antisymmetric)
    close(p,(1-np.vdot(final,final.swapaxes(0,1)))/2)
    return first@adj(first),p


def q(m,theta):
    return (m*m-m+2)/(2*m*m)*np.sin(theta)**2*(1-np.cos(theta))**2


def test():
    rates = 0
    for d in (2,3,4):
        m = d*d-1
        F,_ = frame(d)
        H = assemble(F,np.zeros((m+1,m+1)),star(m))
        for t in (0.,.33,1.,pi/2,2*pi/3,pi,1.95*pi):
            choi,p = data(flow(H,t),d,eye(m+1)[:,0])
            close(p,q(m,t))
            if d==2:
                rivals = [data(flow(sign*f,t),2,np.ones(1)) for sign in (-1,1) for f in F]
                close(choi,sum(r[0] for r in rivals)/6)
                close([r[1] for r in rivals],0.)
            if t==2*pi/3:
                print(f"d={d}: direct swap-minus rate {p:.8f} at 2*pi/3.")
            rates += 1
        Y = herm(3)
        M = Y@Y
        V,P,(Z,w) = shared(M,d)
        H = assemble(F,np.zeros((len(P),len(P))),V)
        # Add a free common energy, which must be invisible.
        H += .31*eye(len(H))
        for t in (.3,1.2,1.87,4.1):
            U = flow(H,t)
            for i in range(3):
                _,p = data(U,d,P[:,i])
                weights = abs(Z[i])**2
                close(p,weights@q(m,w*t))
                a = lambda s: weights@np.cos(w*s)**2
                pred = (m*m-m+2)/(2*m*m)*(5/4-a(t/2)-a(t)+a(1.5*t)-a(2*t)/4)
                close(p,pred)
                rates += 1
    print(f"{rates} predictions passed. Uninterrupted qubit Choi matrices match at seven times.")
    print("Six classical branches: zero swap-minus each. Network identity passed all 36 settings.")


def upper(n,k,p):
    return sum(comb(n,r)*p**r*(1-p)**(n-r) for r in range(k,n+1))


if __name__ == '__main__':
    test()
    n,k = 128,81
    for p in (.50,.52,.73,.75,.70,.65):
        print(f"n={n}, threshold={k}, p={p:.2f}: upper tail {upper(n,k,p):.9f}.")
    assert upper(n,k,.52)<.01 and upper(n,k,.73)>.99
    print("Exact binomial formula evaluated numerically. Synthetic design only.")
