"""Finite examples for the spectral record theorem. NumPy only."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from fractions import Fraction as Q
if not __debug__:raise RuntimeError('Enable assertions')
rng=np.random.default_rng(562)

def dag(x):
    return x.conj().T

def norm(x):
    return np.linalg.norm(x)

def lift(U):
    return np.kron(U,U.conj())

def check(x,y,tol=2e-10):
    assert norm(x-y)<tol, norm(x-y)

def swaps(X,q):
    b=X.reshape(q,q,q,q).transpose(0,3,1,2).reshape(q*q,q*q)
    check(b,dag(b))
    v=np.linalg.eigvalsh(b) # q times partial transpose spectrum
    return np.array([v@abs(v)/q,(v**3).sum(),(v**5).sum()])

def ruler(X,q):
    r=np.arange(q)*(q+1)
    return np.diag(X)[r].mean().real

def two_site(X):
    eye=np.eye(len(X))
    return np.block([[eye,dag(X)],[X,eye]])/2

def subdivide(doors):
    b=len(doors)
    n=len(doors[0])**2
    F=np.block([[np.eye(n)]*b,[lift(u) for u in doors]])/np.sqrt(2*b)
    return np.eye((b+2)*n)/2+np.block([[np.zeros((2*n,2*n)),F],[dag(F),np.zeros((b*n,b*n))]])/2

def check_small():
    D4=np.diag((1.,1j,-1.,-1j))
    X=np.array([[0,1],[1,0]])
    Z=np.diag((1.,-1.))
    A=[np.linalg.matrix_power(D4,k) for k in range(4)]
    B=[np.kron(u,np.eye(2)) for u in (np.eye(2),X,Z,X@Z)]
    channels=[sum(map(lift,L))/4 for L in (A,B)]
    for mat,x,y in ((two_site,*channels),(subdivide,A,B)):
        vx,vy=[np.linalg.eigvalsh(mat(u)) for u in (x,y)]
        check(vx,vy)
        assert sum(vx>1-1e-9)==4
        print(mat.__name__,'matching eigenvalues',len(vx),'fixed dimension',sum(vx>1-1e-9))
    for c,W in zip((1.,.5),channels):
        check(W,W@W)
        T=two_site(W)
        J=np.vstack((np.eye(16),np.eye(16)))/np.sqrt(2)
        for n in range(13):
            score=ruler(dag(J)@np.linalg.matrix_power(T,n)@J,4)
            check(score,c+(1-c)*2.**(-n))
        check(swaps(W,4)[0],c)
    print('q=4. Matched bases attain both upper bounds through step 12.')

def model(blocks):
    q=sum(d*m for d,m in blocks)
    H=np.zeros((q*q,q*q),complex)
    # 7 phases kill cross terms. The two independent coordinates twirl
    # each d-dimensional factor since each d divides 6.
    for t in range(7):
        for a in range(6):
            for b in range(6):
                U=np.zeros((q,q),complex)
                start=0
                for label,(d,m) in enumerate(blocks):
                    W=np.roll(np.eye(d),a,axis=0)*np.exp(2j*np.pi*(np.arange(d)*b/d+label*t/7))
                    end=start+d*m
                    U[start:end,start:end]=np.kron(W,np.eye(m))
                    start=end
                check(U@dag(U),np.eye(q))
                H+=lift(U)
    H/=252
    E=np.zeros_like(H)
    start=0
    for d,m in blocks:
        for i in range(m):
            for j in range(m):
                r=(start+np.arange(d)*m)*(q+1)+i*q+j
                E[np.ix_(r,r)]=1/d
        start+=d*m
    check(H,E)
    check(H@H,H)
    D=sum(m*m for d,m in blocks)
    M=sum(m for d,m in blocks)
    check(np.trace(H),D)
    check(ruler(H,q),M/q)
    p3=sum(Q(m,d) for d,m in blocks)
    p5=sum(Q(m,d**3) for d,m in blocks)
    check(swaps(H,q),np.array([M/q,float(p3),float(p5)]))
    print('q',q,'doors',252,'fixed dimension',D,'optimal limit',Q(M,q),
          'scaled cubic',p3,'scaled fifth',p5)
    return H

def check_large():
    A=model(((1,1),(1,2),(6,1),(6,1)))
    B=model(((2,1),)*6+((3,1),))
    check(np.linalg.eigvalsh(two_site(A)),np.linalg.eigvalsh(two_site(B)))
    check(swaps(A,15)[1],swaps(B,15)[1])
    assert abs(swaps(A,15)[0]-swaps(B,15)[0])>.13
    print('All 450 two-site eigenvalues agree. Neither the spectrum nor its combination with the cubic fixes retention.')

def unitary(q):
    return np.linalg.qr(rng.normal(size=(q,q))+1j*rng.normal(size=(q,q)))[0]

def check_graph(q,full):
    # A spanning line plus two parallel root-based cycles via chords.
    # Symmetric conductances, uneven invariant weights, positive holding.
    v=4
    pi=np.array([.2,.3,.25,.25])
    weights=np.array([.06,.05,.07,.08,.09])
    pairs=[(0,1),(1,2),(2,3),(2,0),(3,0)]
    gauges=[unitary(q) for _ in range(v)]
    doors=[np.eye(q)]*3
    if full:
        doors.extend([np.diag(np.exp(2j*np.pi*rng.random(q))) for _ in range(2)])
    else:
        doors.extend([unitary(q) for _ in range(2)])
    T=np.eye(v*q*q,dtype=complex)
    F=np.zeros((v*q*q,q),complex)
    def sl(x):
        return slice(x*q*q,(x+1)*q*q)
    for x in range(v):
        G=gauges[x]@unitary(q)
        F[sl(x)]=np.column_stack([np.outer(a,a.conj()).ravel() for a in G.T])*np.sqrt(pi[x])
    edge_loss=0
    for ((x,y),U,w) in zip(pairs,doors,weights):
        L=lift(gauges[y]@U@dag(gauges[x]))
        T[sl(y),sl(x)]+=L*w/(2*np.sqrt(pi[x]*pi[y]))
        T[sl(x),sl(y)]+=dag(L)*w/(2*np.sqrt(pi[x]*pi[y]))
        for i in (x,y):T[sl(i),sl(i)]-=np.eye(q*q)*w/(2*pi[i])
        edge_loss+=w*norm(L@F[sl(x)]/np.sqrt(pi[x])-F[sl(y)]/np.sqrt(pi[y]))**2/(2*q)
    check(dag(F)@F,np.eye(q))
    check(T,dag(T))
    val,A=np.linalg.eigh(T)
    fixed=val>1-1e-10
    assert sum(fixed)==(q if full else 1)
    assert val.min()>-1e-12
    def loss(t):
        return 1-(np.trace(dag(F)@np.linalg.matrix_power(T,t)@F)/q).real
    check(loss(1),edge_loss)
    C=norm(doors[3]@doors[4]-doors[4]@doors[3])**2
    lower=C/(4*q*sum(np.array([2,2,1,1,1])**2/weights))
    assert lower<=edge_loss+1e-12
    J=np.vstack([np.sqrt(pi[x])*lift(gauges[x]) for x in range(v)])
    identity=np.eye(q).ravel()
    B=np.linalg.qr(identity[:,None],mode='complete')[0][:,1:]
    R=np.kron(np.eye(v),B)
    tops=np.linalg.eigvalsh(dag(R)@T@R)[::-1][:q-1]
    c=1. if full else 1/q
    tstar=val[~fixed].max()
    for n in (1,2,5,10,100):
        X=dag(J)@np.linalg.matrix_power(T,n)@J
        assert abs(swaps(X,q)[0]-c)<=2*q*tstar**n+1e-10
        e=loss(n)
        assert e>=max(lower,(1-c)*(1-tstar**n),sum(1-tops**n)/q)-1e-10
        assert e<=(q-1)/q*(1-(1-edge_loss*q/(q-1))**n)+1e-10
    X=dag(J)@A[:,fixed]@dag(A[:,fixed])@J
    check(swaps(X,q)[0],c)

if __name__=='__main__':
    check_small()
    check_large()
    for q in (2,3,4):
        for _ in range(8):
            for full in (False,True):check_graph(q,full)
    print('48 weighted graph checks passed at five horizons each, including local changes of frame.')
