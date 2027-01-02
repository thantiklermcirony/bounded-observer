"""A maximal delay before loss of a complete alphabet, using five doors."""
import numpy as np
if not __debug__:raise RuntimeError("Enable assertions")
def dag(m):return m.conj().T
def lift(m):return np.kron(m,m.conj())
def defect(x,q):
    b=x.reshape(q,q,q,q).transpose(0,3,1,2).reshape(q*q,q*q)
    # b[a,d,c,b] = X[a,c,b,d]. This is q times Choi partial transpose.
    return q-np.trace(b@b@b).real
def check(q):
    W=np.zeros((q,q),complex)
    for k in range(q-2):W[k+1,k]=1
    W[[0,-1],-2:]=np.array([[1,1],[1,-1]])/np.sqrt(2)
    assert np.linalg.norm(dag(W)@W-np.eye(q))<1e-12
    P=np.diag([1]+[0]*(q-1))
    V=np.eye(q)-P
    roots=np.exp(2j*np.pi*np.arange(5)/5)
    d=np.mean([lift(V+t*P) for t in roots],0)
    assert np.linalg.norm(d-lift(P)-lift(V))<1e-12
    X=lift(dag(W))@d
    Y=np.eye(q*q)
    for n in range(1,q+1):
        Y=X@Y
        z=defect(Y,q)
        target=0 if n<q else 1.5
        assert abs(z-target)<1e-10,(q,n,z)
        if n<q:
            proj=dag(Y)@Y
            assert np.linalg.norm(proj@proj-proj)<1e-11
            assert abs(np.trace(proj).real-(n+(q-n)**2))<1e-10
    back=dag(X)@X
    assert np.linalg.norm(back-d)<1e-11
    assert np.linalg.norm(back@back-back)<1e-11
    print(q,q-1,'%.8f %.8f'%(z,defect(back,q)))
def main():
    print('q, last perfect forward power, defect at q, defect after out and back')
    for q in range(2,13):check(q)
    print('Qubit depolarization with p=0.0001, error after 2 and 10000 steps')
    print(*['%.10f'%((1-(1-.0001)**n)/2) for n in (2,10000)])
if __name__=='__main__':main()
