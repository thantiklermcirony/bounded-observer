"""Direct finite tests of the clock fit. Python 3.11 and NumPy."""
import numpy as np
from itertools import product, permutations, combinations
from math import factorial
I=np.eye(2,dtype=complex)
P=[I,np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]


def tensor(labels):
    a=np.ones((1,1))
    for j in labels:
        a=np.kron(a,P[j])
    return a


def inner(a,b):
    return np.vdot(a,b).real/a.shape[0]


def sq(a):
    return inner(a,a)


def comm(a,b):
    return a@b-b@a


def close(a,b):
    assert np.max(np.abs(a-b))<1e-9


def check(n,seed):
    gen=np.random.default_rng(seed)
    sites=range(n)
    ops=[[tensor([b if i==a else 0 for i in sites]) for b in range(4)] for a in sites]
    def erase(A,i):
        return sum(U@A@U.conj().T for U in ops[i])/4
    def keep(A,S):
        for i in set(sites)-set(S):
            A=erase(A,i)
        return A
    shape=(2**n,)*2
    terms={}
    for label in product(range(4),repeat=n):
        S=tuple(i for i in sites if label[i])
        if S:
            terms[S]=terms.get(S,0)+tensor(label)*gen.integers(-2,3)/n
    H=sum(terms.values())
    q=gen.normal(size=n)
    q-=q.mean()
    E=[sum(T/len(S) for S,T in terms.items() if i in S) for i in sites]
    close(sum(E),H)
    W=np.zeros((n,n))
    for S,T in terms.items():
        for i,j in permutations(S,2):
            W[i,j]+=sq(T)/len(S)
    L=np.diag(W.sum(axis=1))-W
    V=sum(q[i]*E[i] for i in sites)
    def loss(v,rates=q):
        return sum(sq(comm(v-rates[i]*H,U)) for i in sites for U in ops[i])/8
    close(loss(V),q@L@q)
    for _ in range(4):
        X=gen.normal(size=shape)+1j*gen.normal(size=shape)
        X=(X+X.conj().T)/2
        close(loss(V+X),loss(V)+sum(sq(X-erase(X,i)) for i in sites))
    pieces=[np.zeros(shape,dtype=complex) for _ in sites]
    for order in permutations(sites):
        prior=np.zeros(shape,dtype=complex)
        for k,i in enumerate(order):
            post=keep(H,order[:k+1])
            pieces[i]+=(post-prior)/factorial(n)
            prior=post
    for i in sites:
        close(pieces[i],E[i])
    # Recover graph conductances from twirls and double commutators only.
    for i,j in combinations(sites,2):
        others=set(sites)-{i,j}
        val=0
        for size in range(n-1):
            for kept in combinations(others,size):
                p=factorial(size+1)*factorial(n-2-size)/factorial(n)
                K=keep(H,{i,j,*kept})
                val+=p*sum(sq(comm(comm(K,U),R)) for U in ops[i] for R in ops[j])/64
        close(val,W[i,j])
    Q=[sum(gen.normal()*u for u in P) for _ in sites]
    Z=sum(np.kron(E[i],Q[i]) for i in sites)
    empirical=sum(sq(comm(Z-np.kron(H,Q[i]),np.kron(U,I))) for i in sites for U in ops[i])/8
    close(empirical,sum(W[i,j]*sq(Q[i]-Q[j]) for i,j in combinations(sites,2)))
    psi=gen.normal(size=2**n)+1j*gen.normal(size=2**n)
    psi=psi/np.linalg.norm(psi)
    e=np.array([np.vdot(psi,h@psi).real for h in E])
    e-=e.mean()
    assert np.linalg.matrix_rank(L)==n-1
    r=-np.linalg.pinv(L)@e
    close(L@r+e,np.zeros(n))
    def functional(x):
        return loss(sum(x[j]*E[j] for j in sites),x)/2+x@e
    close(functional(r+q)-functional(r),q@L@q/2)


if __name__=='__main__':
    for n in (2,3,4,5):
        for seed in range(4):
            check(n,55+seed)
        print(n,'qubits, four generators,',factorial(n),'orders per generator')
    print('All clock fits, operator rates, random orders, pair recoveries and static equations passed.')
