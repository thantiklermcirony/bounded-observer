"""Phase erasure in a thermal wire. Reduced exact channels, finite sums."""
import numpy as np
from math import sqrt,log,ceil,exp
from reader import near

def terms(d):
    n=d+1
    z=np.array([1.]+[.25/(d-1)]*(d-1)+[1.])
    I=np.eye(n)
    ops=[]
    for i in range(d):
        l=I[i]*sqrt(z[i+1])-I[i+1]*sqrt(z[i])
        v=l/np.linalg.norm(l)
        R=I-2*np.outer(v,v)
        ops.append((v,R,(np.eye(n*n)+np.kron(R,R))/2))
    # Dynamic programming for disjoint isolated proposal edges.
    # Enumerate accepted edges at the middle element of each triple.
    bank={(0,0):np.eye(n*n)}
    for j in range(d+1):
        B={}
        for key,X in bank.items():
            for coin in ([0,1] if j<d else [0]):
                W=ops[j-1][2]@X if key==(0,1) and coin==0 else X
                pos=key[1],coin
                B[pos]=B.get(pos,0)+W*(.5 if j<d else 1.)
        bank=B
    G=sum(bank.values())
    near(G,G.T)
    assert np.linalg.eigvalsh(G).min()>-1e-10
    return G,ops,z
def full(G,r):
    n=round(sqrt(len(G)))
    K=np.full((n,n),(1-r)**2)
    np.fill_diagonal(K,1.)
    K=K.ravel()
    M=K[:,None]*G*K[None,:]
    near(M[::n+1,::n+1],G[::n+1,::n+1])
    return M

def solve(d,r,T):
    G,ops,z=terms(d)
    n=d+1
    W=full(G,r)
    v,Q=np.linalg.eigh(W)
    assert v.min()>-1e-10 and v.max()<1+1e-10
    return np.array([(Q[-1]*Q[0])@(v**t) for t in T])

def verify():
    count=0
    for d in (2,3,4,6,9,12):
        n=d+1
        G,ops,z=terms(d)
        w=np.sqrt(z)
        assert np.allclose(G@np.outer(w,w).ravel(),np.outer(w,w).ravel())
        for r in (0.,.0001,.04,.5,1.):
            W=full(G,r)
            v,Q=np.linalg.eigh(W)
            assert v.min()>-1e-9 and v.max()<1+1e-9
            gamma=1-(1-r)**4
            for t in (d,10*d*d,200*d*d):
                u=Q@((v**t)*Q[0])
                X=u.reshape(n,n)
                near(np.trace(X),1)
                near(X,X.T)
                E=u@(u-W@u)
                off=X-np.diag(np.diag(X))
                modals=[row[0] for row in ops]
                errors=[X@a-(a@X@a)*a for a in modals]
                norm=np.linalg.norm(errors)
                assert norm**2<=16*E+1e-9 and E<=1/(2*t+1)+1.e-10
                assert gamma*np.linalg.norm(off)**2<=E+1.e-10
                if gamma>0:
                    for h in range(1,d):
                        m=1/z[1]
                        bound=sqrt(m/(h*gamma*(2*t+1)))+2/d+(4*sqrt(d)+sqrt(1+m)+sqrt(2*(h-1)*m))*4/sqrt(2*t+1)
                        assert u[-1]<bound
                assert u[-1]+1e-9>=(1-r)**(4*t)*(np.linalg.matrix_power(G,t)[-1,0])
                count+=1
        v,Q=np.linalg.eigh(G)
        near(np.sum(Q[-1,v>1-1e-9]*Q[0,v>1-1e-9]),(16+25/d)/81,1e-9)
    print(count,'small-wire tests of both energy bounds and retention. Six exact-limit formulas checked numerically.')
    print('Retention through independent erasures, time 220 d^2, probability per layer and site r.')
    print('d, no erasure, r=0.01/d^2, r=1/d^2, r=0.1, r=1')
    for d in [3,4,6,8,12,16]:
        print('%2d'%d,*['%.7f'%solve(d,r,[220*d*d])[0] for r in [0.,.01/d**2,1/d**2,.1,1.]])
    print('PASS. Numerical checks on model channels, no sampling of a physical wire.')

if __name__=='__main__':verify()
