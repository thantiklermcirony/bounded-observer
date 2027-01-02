"""Independent Clifford and six-link identities. Python 3, NumPy only."""
from math import sqrt
from itertools import combinations
import numpy as np

if not __debug__:raise RuntimeError('Enable assertions')
rng=np.random.default_rng(56695)
dag=lambda x:x.conj().T
n2=lambda x:np.vdot(x,x).real
comm=lambda a,b:a@b-b@a
kron=np.kron
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.])
I=np.eye(4)
chi=kron(Z,np.eye(2))
gamma=np.stack([kron(X,np.eye(2))]+[kron(Y,p) for p in [X,Y,Z]])
r=np.zeros((5,4))
for i in range(1,5):
    r[:i,i-1]=1
    r[i,i-1]=-i
    r[:,i-1]*=sqrt(5/(4*i*(i+1)))
S=np.einsum('ij,jab->iab',r,gamma)
Gamma=(2*S+chi)/sqrt(5)
assert np.linalg.norm(r.T@r-1.25*I)<1e-12
for i in range(5):
    for j in range(5):
        assert np.linalg.norm(Gamma[i]@Gamma[j]+Gamma[j]@Gamma[i]-2*(i==j)*I)<1e-12

def ring(U):
    return sum(n2(a@dag(b)@c-c@dag(b)@a)
               for a,b,c in combinations(U,3))/2

def ad(A):
    t=np.eye(len(A))
    return kron(A,t)-kron(t,A.T)

def bivector(M):
    d=len(M)//4
    P=M@M
    return P-kron(I,np.trace(P.reshape(4,d,4,d),axis1=0,axis2=2)/4)

def lift(B):
    q=len(B)//4
    blocks=B.reshape(4,q,4,q)
    return np.block([[ad(blocks[i,:,j,:]) for j in range(4)] for i in range(4)])

def W(A,b):
    return b+comm(A,comm(A,b))

def exact(U):
    q=len(U[0])
    s=ring(U)
    g=h=c=0.
    L=[]
    F=sum(kron(a,u) for a,u in zip(Gamma,U))
    spin=[kron(a,np.eye(q*q)) for a in S]
    for j,b in enumerate(U):
        V=[u@dag(b) for u in U]
        M=sum(kron(a,u) for a,u in zip(S,V))
        B=bivector(M)
        h+=(n2(B)+n2(comm(kron(S[j],np.eye(q)),B)))*2/75
        G=sum(kron(a,u) for a,u in zip(Gamma,V))
        g+=n2(G@G-kron(I,sum(u@u for u in V)))/24
        # Odd Clifford element. Subtract its projection on all five vectors.
        P=F@kron(Gamma[j],dag(b))@F
        for a in Gamma:P-=kron(a,np.einsum('ij,jaib->ab',a,P.reshape(4,q,4,q))/4)
        c+=n2(P)/24
        lifted=lift(B)
        independent=bivector(sum(kron(a,ad(u)) for a,u in zip(S,V)))
        assert n2(lifted-independent)<1e-20
        L.append(lifted)
    avg=sum(W(a,l) for a,l in zip(spin,L))/15
    assert n2(sum(W(a,avg) for a in spin)-15*avg)<1e-19
    lower=n2(avg)/(5*q)
    residual=sum(np.vdot(l-avg,W(a,l-avg)).real for a,l in zip(spin,L))/(75*q)
    assert residual>=0
    for v in (h,g,c,lower+residual):
        assert abs(v-s)<1e-11*max(1,s),(s,v)
    return s,lower,residual

def paired(U):
    q=len(U[0])
    Q=[kron(u,u.conj()) for u in U]
    avg=sum(Q)/5
    Delta=25/4*(np.eye(q*q)-avg@dag(avg))
    D=sum(kron(a,(u-dag(u))/(2j)) for a,u in zip(S,Q))
    return n2(D@D-kron(I,Delta))/(5*q)

def tangent(A):
    T=np.einsum('ij,iab->jab',r,A)
    return 8/5*sum(n2(comm(a,b)) for a,b in combinations(T,2))

def random(q):return rng.normal(size=(q,q))+1j*rng.normal(size=(q,q))

def unitary(A,a):
    vals,R=np.linalg.eigh(A)
    return (R*np.exp(1j*a*vals))@dag(R)

def main():
    for q in [2,3,4,5]:
        for _ in range(4):
            U=[np.linalg.qr(random(q))[0] for _ in range(5)]
            s,b,v=exact(U)
            assert v>1.e-6
            z=np.exp(1j*rng.normal(size=5))
            rephased=exact([u*t for u,t in zip(U,z)])
            assert abs(s-rephased[0])<1e-11
        print(f"q={q}: 4 noncommuting draws and 4 rephasings passed.")
    print("fundamental ring, averaged lifted part, anchor remainder, paired sine square")
    for u,ref in [(X,(12,27.2)),(np.eye(2),(0,12.8))]:
        U=[u,Z]+[np.eye(2)]*3
        s,b,v=exact(U)
        paired_score=paired(U)
        assert abs(s-ref[0])+abs(paired_score-ref[1])<1e-11
        print(f"{s:.5f} {b:.5f} {v:.5f} {paired_score:.5f}")
    A=[(p+dag(p))/4 for p in [random(3) for _ in range(5)]]
    leading=tangent(A)
    print(f"tangent coefficient {leading:.7f}")
    print("angle, S/a^4, (S-leading*a^4)/a^6, (S-paired)/a^6, remainder/a^6")
    history=[]
    for a in [.16,.08,.04,.02,.01]:
        U=[unitary(h,a) for h in A]
        s,b,v=exact(U)
        assert abs(s-ring([dag(u) for u in U]))<1e-12
        p=paired(U)
        measures=[(s-leading*a**4)/a**6,(s-p)/a**6,v/a**6]
        history.append(measures)
        print(f"{a:.3f} {s/a**4:.7f} "+" ".join(f"{x:.5f}" for x in measures))
    assert abs(s/a**4-leading)<.001*leading
    assert np.allclose(history[-1],history[-2],rtol=.01,atol=1.e-4)
    print("Finite-angle identities and tangent scaling checks passed.")

if __name__=="__main__":main()
