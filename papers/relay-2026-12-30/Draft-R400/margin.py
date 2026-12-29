"""R400. Test the entropy inequalities on noncommuting finite matrices."""
from math import log, sqrt, pi
import numpy as np
from scipy.linalg import expm
from layers import hamiltonian, X, Y, Z, word, near

rng = np.random.default_rng(400)
def tau(A):
    return np.trace(A).real/len(A)
def herm(n):
    V = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return (V+V.conj().T)/2

def D_bin(p,r):
    return sum(a*log(a/b) for a,b in [(p,r),(1-p,1-r)] if a>1.e-15)

def relative(n):
    A=herm(n)
    F=A@A
    return F/tau(F)

def deficit(F):
    return sum(x*log(x) for x in np.linalg.eigvalsh(F) if x>1e-13)/len(F)

def check(F,Bt,Bs):
    n=len(F)
    K=(Bt[:n,:n]-Bt[n:,n:])/2
    # Sender is Z in this basis.
    M=np.kron(Z,F)
    m,q=tau(K), tau(K@F)
    J=deficit(F)
    c=0
    if q<m:
        return check(F,-Bt,Bs)
    assert -1<m<1
    q=min(1.,q)
    delta=J-D_bin((1+q)/2,(1+m)/2)
    assert delta>=-1e-10
    pos=(1+q)/(1+m)
    neg=(1-q)/(1-m)
    u=(sqrt(pos)+sqrt(neg))/2
    v=(sqrt(pos)-sqrt(neg))/2
    vals,V=np.linalg.eigh(F)
    k=np.diag(V.conj().T@K@V).real
    penalty=np.mean((np.sqrt(np.maximum(vals,0))-u-v*k)**2+v*v*(1-k*k))
    assert delta>=penalty-1e-9
    ref=np.kron(Z,np.eye(n))
    for b in Bs:
        diff=tau(M@b)-(pos+neg)/2*tau(ref@b)-(pos-neg)/2*tau(Bt@b)
        assert abs(diff)<=(2+2*u)*sqrt(max(0.,delta))+1e-8
        c+=1
    if abs(m)<1e-11:
        V=tau(K@K)
        if V>1e-12:
            assert J>=D_bin((q+V)/(1+V),V/(1+V))-1e-8
    return c

def general():
    count=0
    for n in [2,4,8,16]:
        for _ in range(32):
            F=relative(n)
            H=herm(2*n)
            B=np.kron(np.eye(n),X)
            def evolved(t):
                U=expm(1j*t*H)
                return U@B@U.conj().T
            count+=check(F,evolved(.73),[evolved(t) for t in [.07,.43,1.3,2.5]])
    print("128 general channels: entropy and row penalties hold,",count,"general curve checks.")

def controlled():
    count=0
    for d in range(1,5):
        for r in range(1,d+1):
            H=hamiltonian(d,r)
            n=2**d
            B=(-1)**(2*d-r+1)*word(d+1,{d+1:Z})
            Q=word(d,{i:Z if i<r else Y for i in range(1,r+1)})
            # Change the sender basis so that Y becomes Z.
            R=np.kron(np.array([[1,1],[1j,-1j]])/sqrt(2),np.eye(n))
            def evolved(t):
                U=expm(-1j*t*H)@R
                return U.conj().T@B@U
            T=pi/2
            bp=evolved(T)
            near(bp,np.kron(Z,Q))
            others=[evolved(t) for t in [.2,.6,1.,2.1]]
            for q in [.1,.8,1.]:
                F=np.eye(n)+q*Q
                near(deficit(F),D_bin((1+q)/2,.5))
                for strength in (0.,.01,.5):
                    G=(1-strength)*F+strength*relative(n)
                    count+=check(G,bp,others)
            # Arbitrary background on the first r sites only.
            for t in [.61,.95,1.35]:
                K=evolved(t)
                G=relative(2**r)
                F=np.kron(G,np.eye(2**(d-r)))
                q=abs(tau(np.kron(Z,F)@K))
                V=np.sin(t)**(2*(2*d-r))
                assert deficit(F)>=D_bin((q+V)/(1+V),V/(1+V))-1e-9
                count+=check(F,K,others)
    print("10 chains: exact operator identity,",count,"response bounds and 30 subset variance checks.")

def moment_test():
    count=0
    for n in [3,5,12,24]:
        for _ in range(150):
            M=herm(n)
            M-=tau(M)*np.eye(n)
            M/=np.linalg.norm(M,2)
            F=relative(n)
            V=tau(M@M)
            q=abs(tau(M@F))
            assert deficit(F)>=D_bin((q+V)/(1+V),V/(1+V))-1e-10
            count+=1
    for m in range(1,17):
        V=1/m
        K=np.diag([1.]+[-V]*m)
        for q in [.1,.45,.8,1.]:
            p=(q+V)/(1+V)
            F=(m+1)*np.diag([p]+[(1-p)/m]*m)
            near(tau(K@F),q)
            near(deficit(F),D_bin(p,V/(1+V)))
    print(count,"noncommuting moment tests and 64 scalar extremizers.")
    print("V=1/4, exact read requires at least %.6f bits."%(log(5)/log(2)))

if __name__=="__main__":
    general()
    controlled()
    moment_test()
