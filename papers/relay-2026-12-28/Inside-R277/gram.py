"""Finite history Gram feasibility. Numeric construction and independent SDP checks."""
import numpy as np
from itertools import product
from calibrate import norm,dag,span,unit,check,fork,B
from least import least,Z

def synth(X,U,I,p,q):
    """X has as columns the chosen word vectors in some coordinates."""
    J={u:i for i,u in enumerate(U)}
    d=len(X)
    P=X[:,[J[u] for u in I]]
    A,s,Bh=np.linalg.svd(P,full_matrices=True)
    r=np.count_nonzero(s>1.e-10)
    T=[]
    for a in range(p):
        Y=np.vstack([X[:,[J[u+((a,y),)] for u in I]] for y in range(q)])
        assert norm(dag(Y)@Y-dag(P)@P)<1.e-10
        Q=Y@dag(Bh[:r])/s[:r]
        assert norm(dag(Q)@Q-np.eye(r))<1.e-9
        # orthogonal complements, arbitrarily matched
        V=np.linalg.qr(Q,mode='complete')[0][:,r:d]
        M=np.hstack((Q,V))@dag(A)
        assert norm(M@P-Y)<1.e-9
        T.append(list(M.reshape(q,d,d)))
    check(T)
    return T

def replay():
    rng=np.random.default_rng(2773)
    n=0
    for m,p,q,L in product((1,2,5,12),(1,2),(1,2),(1,2,3)):
        T=[]
        for _ in range(p):
            A=rng.normal(size=(q*m,m))+1j*rng.normal(size=(q*m,m))
            T.append(list(np.linalg.qr(A)[0].reshape(q,m,m)))
        U=[()]
        I=[]
        for _ in range(L):
            I=U[:]
            U=[()]+[u+((a,y),) for u in I for a,y in product(range(p),range(q))]
        S=span(T,unit(m),U)
        G=dag(S)@S
        eig,V=np.linalg.eigh(G)
        keep=eig>1.e-12
        X=np.sqrt(eig[keep])[:,None]*dag(V[:,keep])
        T1=synth(X,U,I,p,q)
        W=span(T1,X[:,0],U)
        assert norm(dag(W)@W-G)<1.e-8
        n+=1
    print(n,'finite Gram tables realized by a single repeated instrument per table.')

def sdp():
    import cvxpy as cp
    # No diagonal or orthogonality restriction on history Gram. Real data allow
    # averaging any complex solution with its conjugate. Include all 6 outputs.
    for q,t in [(1.,.6),(.2,.6),(.01,.6),(.5,-.8),(.4,.2)]:
        L=fork(q,0.)[0];S=span([L],unit(3),B)
        U=list(dict.fromkeys(B+[u+((0,y),) for u in B for y in range(6)]))
        n=len(U)
        H=cp.Variable((n,n),symmetric=True)
        I=np.eye(n)
        P=I[:,[U.index(u) for u in B]]
        Y=[I[:,[U.index(u+((0,y),)) for u in B]] for y in range(6)]
        A=[V-P@np.linalg.solve(S,K@S).real for V,K in zip(Y,L)]
        C=sum(D@D.T for D in A)
        cons=[H>>0,H[0,0]==1,H[1,1]==(1+t)/2,
              sum(V.T@H@V for V in Y)==P.T@H@P]
        prob=cp.Problem(cp.Minimize(cp.trace(C@H)),cons)
        val=prob.solve(solver='CLARABEL',tol_gap_abs=1.e-9,tol_gap_rel=1.e-9,tol_feas=1.e-9)
        assert prob.status=='optimal',prob.status
        assert np.linalg.eigvalsh(H.value)[0]>-1.e-8
        assert max([np.max(x.violation()) for x in cons])<1.e-8
        target=Z(q)*least(q,t)
        assert abs(val-target)<1.e-8,(val,target)
        print(f'Gram size {n}, q={q:.2f}, t={t:+.1f}. Minimum numerator agrees within 1e-8.')
if __name__=='__main__':replay();sdp()
