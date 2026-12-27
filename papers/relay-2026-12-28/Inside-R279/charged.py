"""R279. Same scores with no external time reference. B's energy order is reversed."""
from bell import *
import frames,sphere
b=np.array([1,0]);d=np.array([0,1])
bd=(b[:,None]+d).ravel()
R=np.array([0,1,1,2])
dr=(d[:,None]+R).ravel()
bdr=(bd[:,None]+R).ravel()
W=np.column_stack(((ket(4,1)+1j*ket(4,2))/sqrt(2),ket(4,0),ket(4,3),
                   (ket(4,1)-1j*ket(4,2))/sqrt(2)))
V=np.kron(np.eye(4),W)
def blocks(Q):
    # Q commutes with total BDR. A Kraus column from block j emits j-1 into waste.
    check_effect(Q)
    close((bdr[:,None]-bdr)*Q,0*Q)
    modes=[]
    for j in range(5):
        q=(bdr==j)
        lam,x=np.linalg.eigh(Q*q[:,None]*q[None,:])
        for a,v in zip(lam,x.T):
            if a>1.e-11:
                K=sqrt(2*a)*v.conj().reshape(2,8)
                close((dr[None,:]-d[:,None]-(j-1))*K,0*K)
                modes.append((j,K))
    close(sum(dag(k)@k for _,k in modes),np.eye(8))
    close(sum(outer(np.kron(I,dag(k))@phi(I)) for _,k in modes),Q)
    return modes
def angles(U,V):
    # Columns are Bell vectors. U* on B and V on D.
    return np.kron(U.conj(),V)@basis(I)
def shifts(X):
    P=np.array([outer(v) for v in X.T])
    A=[P*(bd[:,None]-bd==j)[None,:,:] for j in range(-2,3)]
    M=np.vstack([K for t in A for K in t])
    close(dag(M)@M,np.eye(4))
    outcharge=np.array([q+2-j for j in range(-2,3) for _ in range(4) for q in bd])
    close((outcharge[:,None]-bd-2)*M,0*M)
    return P,A
def one_trial(z,Q,X,inspect=False):
    P,As=shifts(X)
    # Keep full coherence across pointer labels in the two calculations.
    # Entries with different energy shifts vanish after tracing against Q or I.
    a=np.array([(M@z.reshape(4,4)).ravel() for M in P])
    w=np.array([[(M@z.reshape(4,4)).ravel() for M in T] for T in As])
    for F in [Q,np.eye(16)]:
        ideal=a.conj()@F@a.T
        actual=sum(x.conj()@F@x.T for x in w)
        close(ideal,actual)
    if inspect:
        # actual final state generated from energy-labelled decoder Kraus maps
        ks=blocks(Q)
        for i in range(4):
            rho=sum(outer(np.kron(I,K)@x[i]) for _,K in ks for x in w)
            close(score(rho,phi(I)),score(Q,a[i]))
    return sum(score(Q,r) for r in a)
def run():
    rng=np.random.default_rng(27901)
    tests=np.geomspace(.001,1,9).tolist()+[0.,.25,.625,.7,.75,.8,.95,.999]
    n=0
    for p in tests:
        psi=dag(V)@source(p)
        close(psi*(bdr-2),np.zeros(16))
        Q=dag(V)@sphere.decoder(p,*sphere.choose(p))@V
        close(score(Q,psi),1)
        close(score(np.kron(outer(phi(I)),np.eye(4)),psi),p)
        modes=blocks(Q)
        r,t=sphere.responses(p,*sphere.choose(p))
        for k,U in enumerate(frames.frames()):
            for M,rate in [(I,r),(C,t),(dag(C),t)]:
                a=one_trial(psi,Q,angles(U,U@M),k==0)
                close(a,(1+3*rate)/4)
                n+=1
        for k in range(10):
            q=one_trial(psi,Q,angles(rot(rng),rot(rng)))
            n+=1
            assert q+1.e-10>=sphere.value(p)
        if p in (.25,.625,.75,.8,.95,1.):
            print(f'p={p:.3f}  full worst={sphere.value(p):.8f}   charge multiplicities of waste',
                  [sum(j==i for j,_ in modes) for i in range(5)])
    print(n,'readings, with stored pointer matrices, matched.')
    # A finite real experiment can reveal every allowed shift.
    available=set()
    for U in frames.frames():
        for M in [I,C,dag(C)]:
            P,A=shifts(angles(U,U@M))
            available.update(j-2 for j,t in enumerate(A) if norm(t)>1.e-9)
    assert available==set(range(-2,3))
    print('All five shifts present in the setting list.')
if __name__=='__main__':run()
