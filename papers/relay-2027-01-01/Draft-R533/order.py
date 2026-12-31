"""Full operator comparison, online ranking and noisy coupling controls."""
import numpy as np
import itertools as it
from math import comb
from count import assign
from scan import ask,rand,adj

tol=2e-8
rng=np.random.default_rng(5333)

def equal_ray(M,N):
    assert min(np.linalg.norm(M-N),np.linalg.norm(M+N))<tol

def reflect(d):
    U=np.linalg.qr(rand(d,d))[0]
    return U@np.diag([1]*(d//2)+[-1]*(d-d//2))@adj(U)

def paths(A,B,t,M):
    I=np.eye(len(A))
    Z=(A-B)@(A-B)/4
    H=[np.zeros_like(A) for _ in range(M)]
    for a in range(2):
        sample={}
        for w in it.product(range(2),repeat=t):
            s=a
            K=ask(A)[a]
            for j,v in enumerate(w):
                s^=v
                K=ask(B if j%2==0 else A)[s]@K
            k=sum(w)
            equal_ray(K,sample.setdefault(k,K))
            i=assign(w,M)
            if i is not None:
                H[i]+=adj(K)@K
    E=sum((comb(t,k)%M)*np.linalg.matrix_power(Z,k)@
          np.linalg.matrix_power(I-Z,t-k) for k in range(t+1))
    for y in H:
        assert np.linalg.norm(M*y+E-I)<tol

def online(t,M):
    # Records live ranks and verifies that accepted words form full groups.
    active={():0}
    for i in range(t):
        counts=[sum(1 for w in active if sum(w)==k) for k in range(i+1)]+[0]
        left={}
        emitted={}
        for w,x in active.items():
            for b in [0,1]:
                k=sum(w)+b
                z=x+(counts[k] if b else 0)
                total=counts[k]+(counts[k-1] if k else 0)
                if total>=M and z<M:
                    emitted.setdefault(k,[]).append(z)
                else:
                    left[w+(b,)]=z-(M if total>=M else 0)
        for s in emitted.values():
            assert sorted(s)==list(range(M))
        active=left
        for j in range(i+2):
            assert sorted(v for w,v in active.items() if sum(w)==j)==list(range(comb(i+1,j)%M))

def noise(n,d):
    m=1<<n
    Y=rand(m,d)
    Y/=np.linalg.norm(Y)
    E=sum(np.linalg.norm(y-Y.mean(axis=0))**2 for y in Y)
    D=sum(np.linalg.norm(Y[x]-Y[x^(1<<i)])**2 for x in range(m) for i in range(n) if not (x>>i)&1)
    assert 2*E<=D+tol
    L=[(np.eye(d)+reflect(d))/2 for _ in range(m)]
    p=sum(np.linalg.norm(L[i]@Y[i])**2 for i in range(m))
    avg=sum(np.linalg.norm(F@Y.T)**2 for F in L)/m
    assert np.sqrt(avg)<=np.sqrt(p)+np.sqrt(2*E)+tol
    if n==1:
        a,b=Y
        u,v=a-b,a+b
        assert abs(np.linalg.norm(u)**2-D)<tol
        assert abs(np.linalg.norm(v)**2-(2-D))<tol
        diff=np.outer(a,a.conj())-np.outer(b,b.conj())
        assert sum(abs(np.linalg.eigvalsh(diff)))**2<=D*(2-D)+tol

if __name__=='__main__':
    for d in [2,3,6,9]:
        for b in [1,2,4]:
            paths(reflect(d),reflect(d),8,1<<b)
    print('6144 branch maps verified, including coherent mixtures and deterministic sectors.')
    for m in [2,3,4,7,8,16]:
        online(23,m)
    print('Online release counts and complete groups verified at 23 deadlines for six menus.')
    for n in range(1,7):
        for _ in range(10):
            noise(n,4)
    print('Coupling bounds passed for 60 perturbed label families.')
