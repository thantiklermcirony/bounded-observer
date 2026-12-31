"""A sharp control scan, a delayed disagreement and full returned-map tests."""
import itertools as it
import numpy as np

tol=2e-8
rng=np.random.default_rng(533)
def adj(M):
    return M.conj().T

def rand(d,k):
    return rng.normal(size=(d,k))+1j*rng.normal(size=(d,k))

def ask(A):
    I=np.eye(len(A))
    return [(I+A)/2,(I-A)/2]

def schedule(m):
    # Lower numbered controls were introduced first.
    for j in range(m):
        for i in range(j-1,-1,-1):
            yield i,j
        yield (j,)

def fail_effect(P,skip=None):
    # Sum over all paths with no changed endpoint. Propagate backwards.
    E=np.eye(len(P[0]))
    for slot in reversed(list(schedule(len(P)))):
        if slot==skip:
            continue
        if len(slot)==1:
            paths=ask(P[slot[0]])
        else:
            i,j=slot
            paths=[a@b@a for a in ask(P[i]) for b in ask(P[j])]
        E=sum(adj(m)@E@m for m in paths)
    return E

def common(P):
    # Sum projections onto the simultaneous sign eigenspaces.
    I=np.eye(len(P[0]))
    E=0*P[0]
    for selectors in it.product(*map(ask,P)):
        a=sum(I-R for R in selectors)
        w,V=np.linalg.eigh(a)
        U=V[:,abs(w)<1e-10]
        E=E+U@adj(U)
    return E

def check(P):
    D=len(P[0])
    A=np.eye(D)-fail_effect(P)
    J=common(P)
    assert np.linalg.norm(A@J)<tol
    w,V=np.linalg.eigh(A)
    assert w[0]>-tol and w[-1]<1+tol
    U=V[:,abs(w)<1e-10]
    assert np.linalg.norm(J-U@adj(U))<tol
    return A

def cube():
    # A square on a distant face has reversed sign.
    H=[]
    for j in range(3):
        A=np.zeros((8,8))
        for x in range(8):
            A[x^(1<<j),x]= -1 if j==2 and (x&3)==3 else 1
        H.append(A)
    return H

def future():
    # No assumption on the middle beyond complementarity of the maps.
    for d in [2,3,7]:
        W=np.linalg.qr(rand(d,d))[0]
        Q=np.linalg.qr(rand(d,d))[0]
        P=Q@np.diag([1]+[-1]*(d-1))@adj(Q)
        for a in ask(P):
            f=np.eye(d)-a
            x,y=[f@b@a for b in ask(W)]
            assert np.linalg.norm(x+y)<tol
            for _ in range(5):
                g,r=rand(d,d),rand(d,d)
                assert abs(np.linalg.norm(g@x@r)**2-np.linalg.norm(g@y@r)**2)<tol

if __name__=='__main__':
    X=np.array([[0.,1.],[1.,0.]])
    Z=np.diag([1.,-1.])
    h=np.eye(8)[0]
    H=cube()
    assert all(np.linalg.norm((a@b-b@a)@h)<tol for a,b in it.combinations(H,2))
    A=check(H)
    assert h@A@h>0
    print(f'All isolated pairs zero on launch. Ordered scan success = {h@A@h:.9f}')
    print(f'Least success over cube unit launches = {min(np.linalg.eigvalsh(A)):.9f}')
    n=0
    for m in range(2,7):
        for i,j in it.combinations(range(m),2):
            P=[np.eye(2)]*m
            P[i],P[j]=Z,X
            assert np.allclose(check(P),np.eye(2)/2)
            assert np.allclose(fail_effect(P,(i,j)),np.eye(2))
            n+=1
    print(f'{n} missing-pair controls verified within the designated triple scan.')
    for m in range(1,7):
        for _ in range(12):
            P=[]
            for i in range(m):
                V=np.linalg.qr(rand(5,5))[0]
                R=V@np.diag([1,1,1,-1,-1])@adj(V)
                E=np.zeros((8,8),complex)
                E[:3,:3]=np.diag(rng.choice([1,-1],3))
                E[3:,3:]=R
                P.append(E)
            check(P)
    print('72 complex families verified against joint eigenspaces.')
    future()
    print('Full continuation identities verified with non-sharp middle controls.')
