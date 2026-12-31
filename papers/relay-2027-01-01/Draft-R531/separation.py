"""Direct signed-effect, Fourier and local readout checks."""
import numpy as np
rng=np.random.default_rng(531)
def rnd(shape):return rng.normal(size=shape)+1j*rng.normal(size=shape)
def ket(a):return np.outer(a,a.conj())
def kron(a,b,c):return np.kron(a,np.kron(b,c))
def expect(v,M):return np.vdot(v,M@v).real
def obs(n):
    o=[]
    for _ in range(n):
        U=np.linalg.qr(rnd((2,2)))[0]
        o.append(U@np.diag([1.,-1.])@U.conj().T)
    return np.array(o)
def ab(A):
    s,U=np.linalg.eigh(A)
    return (U*np.abs(s))@U.conj().T
runs=0
for n in (1,2,3):
    N=1<<n
    labels=[0]+[1<<i for i in range(n)]
    m=n+1
    R=range(N)
    char=np.array([[(-1)**((i&j).bit_count()) for j in R] for i in R])
    psi=char[:,labels]/np.sqrt(m)
    I=np.eye(m)
    S=np.zeros((N,m,m))
    E=np.zeros((N,2,m,m))
    for i,a in enumerate(labels):
        for j,b in enumerate(labels):
            for h,y in enumerate([1,-1]):
                T=ket(I[i]+y*I[j])/(4*m)
                E[a^b,h]+=T
                S+=char[:,a^b,None,None]*y*T
    assert np.allclose(E.sum((0,1)),I)
    assert all(np.allclose(S[u],ket(psi[u])) for u in R)
    k=max(np.linalg.eigvalsh(S[u]+b*S[x])[-1] for u in R for x in R if x!=u for b in (1,-1))
    assert abs(k-(1+(n-1)/(n+1)))<1e-9
    for rep in range(12):
        A,B,C=[obs(N) for _ in range(3)]
        a,b,c=[np.einsum('uv,vij->uij',char,X)/N for X in [A,B,C]]
        K=[kron(a[x],b[x],c[x]) for x in R]
        D=[ab(X) for X in K]
        assert np.linalg.eigvalsh(sum(D))[-1]<1+1e-9
        direct=sum(np.kron(E[v,0]-E[v,1],kron(A[s],B[t],C[s^t^v])) for v in R for s in R for t in R)/N**2
        W=sum(np.kron(S[x],K[x]) for x in R)
        assert np.allclose(W,direct)
        for u in R:
            z=rnd(m*8)
            z=z/np.linalg.norm(z)
            w=expect(z,W)
            b0=expect(z,np.kron(S[u],np.eye(8)))
            H=expect(z,np.kron(I,D[u]))
            G=expect(z,np.kron(I,K[u]@K[u]))
            assert w+b0<=k+(2-k)*H+1e-9
            assert H**2<=G+1e-9
            runs+=1
print("Pair measurement completeness and all rank-one scores passed at n=1,2,3.")
print("36 complete direct vs Fourier operator comparisons passed.")
print(runs,"complex joint-state cases passed the separation and simultaneous readout inequalities.")
