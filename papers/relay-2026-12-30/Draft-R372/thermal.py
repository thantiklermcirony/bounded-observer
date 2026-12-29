"""Local canonical measurements, including coherence. Purely synthetic data."""
import numpy as np
from dimensions import choose, path

def dense(n,k):
    basis = list(choose((1<<n)-1,k))
    idx = {b:i for i,b in enumerate(basis)}
    d = len(basis)
    I = np.eye(d)
    def mat(A,B,S=0):
        M = np.zeros((d,d),complex)
        for i,b in enumerate(basis):
            if (b & A)==0 and (b & (B|S))==(B|S):
                M[idx[b^A^B],i]=1
        return M
    mats = []
    for (A,B),rests in path(n,3).items():
        if A < B:
            continue
        for S in sorted(rests):
            M = mat(A,B,S)
            if A == B:
                mats.append(M)
            else:
                mats.extend([M+M.T, 1j*(M-M.T)])
    def center(M):
        return M - I * (np.trace(M)/d)
    W = np.array([center(M).reshape(-1) for M in mats])
    G = (W.conj() @ W.T).real
    s,U = np.linalg.eigh(G)
    use = s>1.e-9
    def metric(difference):
        delta = (W.conj() @ difference.ravel()).real
        return np.max(np.abs(delta)),np.linalg.norm((U[:,use].T@delta)/np.sqrt(s[use]))
    def rho(ham):
        e,V=np.linalg.eigh(ham)
        p=np.exp(-(e-min(e)))
        return (V*(p/p.sum())) @ V.conj().T
    def diameter(M):
        return np.ptp(np.linalg.eigvalsh(M))
    def test(G0,G1):
        R0,R1 = rho(G0),rho(G1)
        mar,proj = metric(R0-R1)
        actual = np.linalg.norm(center(G1-G0))
        lower = np.exp(-max(diameter(G0),diameter(G1)))/d
        assert proj+1e-11 >= lower*actual
        return mar,proj,actual,proj/lower
    q=[mat(0,0,1<<i) for i in range(n)]
    H=sum((i-2)*0.06*q[i] for i in range(n))
    H-=sum(0.25*q[i]@q[i+1] for i in range(n-1))
    for i in range(n-1):
        J = (0.35+0.09j)*mat(1<<i,1<<(i+1))
        H+=J+J.conj().T
    L,R=sum(q[:3]),sum(q[-3:])
    F=L@L-(3*I-R)@(3*I-R)
    assert np.allclose(H,H.conj().T)
    x,gamma,mu,beta=0.20,0.70,0.40,0.80
    for kind,D in [('number',0*I),('hidden',0.17*F)]:
        B=gamma*H+mu*k*I+D
        resp=test(beta*H,(beta/(1-gamma*x))*(H-x*B))
        print(f"{n} {k} {kind:6}",' '.join(f'{v:10.6f}' if v>1e-10 else '  0.000000' for v in resp))
        assert (resp[0]<1e-11)==(kind=='number' or (n==6 and k==3))
    if (n,k)==(7,3):
        assert use.sum()==74
        # Reverse a coherent bond. All occupation statistics agree at every order.
        phase=I-2*q[0]
        reverse=phase@H@phase
        assert np.allclose(rho(H).diagonal(),rho(reverse).diagonal())
        signal=test(H,reverse)[0]
        assert signal > 0.01
        print("Sign reversal, identical occupation probabilities, maximum local difference",f"{signal:.6f}")
        assert np.max(np.abs(H@reverse-reverse@H))>0.01
        for b in (1,5,15):
            mar,proj,actual,bound=test(b*q[0],b*2*q[0])
            print(f"beta {b:2}   max difference {mar:.8f}   HS change {actual:.5f}   bound {bound:.5g}")
    return len(mats)-use.sum()

if __name__ == "__main__":
    print("n k model   max local  projected  HS change   HS bound")
    for n,k,m in [(6,3,4),(6,2,7),(7,3,2)]:
        assert dense(n,k)==m
    print("Hermitian words include real and imaginary hopping and occupation-conditioned motion.")
    print("Reported zeros are smaller than 1e-10.")
