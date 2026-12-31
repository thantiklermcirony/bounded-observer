"""Support proof and a six-message moving example."""
import numpy as np
from collections import Counter
from itertools import permutations,product
L=list(range(3))
all9=set(product(L,L))
perms={frozenset(enumerate(p)) for p in permutations(L)}
A=perms|{frozenset((i,j) for i,j in all9 if (i==a)==(j==b)) for a,b in all9}|{frozenset(all9-{t}) for t in all9}|{frozenset(all9)}
def rel(S,T):return frozenset((i,j) for k,i in S for l,j in T if k==l)
R={rel(S,T) for S,T in product(A,repeat=2)}

def masks():
    U={frozenset().union(*(p for p,a in zip(perms,v) if a))
       for v in product(range(2),repeat=6) if any(v)}
    def possible(M):
        for x,y in permutations(L,2):
            if sum((x,a) in M and (y,a) in M for a in L)==1:return False
            if sum((a,x) in M and (a,y) in M for a in L)==1:return False
        return True
    assert A==R=={M for M in U if possible(M)}
    def iso(r):
        return (next(i for i in L if sum(a==i for a,b in r)==1),
                next(j for j in L if sum(b==j for a,b in r)==1))
    for S,T in product(A,repeat=2):
        r=rel(S,T)
        assert len(r)>=max(len(S),len(T))
        if len(r)==5:
            if len(S)==5:assert iso(r)[0]==iso(S)[1]
            if len(T)==5:assert iso(r)[1]==iso(T)[1]
    stats=Counter()
    for a,b,c in product(R,repeat=3):
        if a&b&c:continue
        r=(a,b,c)
        k=tuple(sorted(map(len,r)))
        stats[k]+=1
        assert k[1]<8
        if k[0]>=5:
            assert k==(5,5,5)
            i,j=zip(*map(iso,r))
            assert {len(set(i)),len(set(j))}=={1,3}
        if k[-1]==9:assert k[:2]==(3,3)
    print('Unitary supports and overlap masks',len(A),len(R))
    print('Empty triple intersections',sorted(stats.items()))
    assert all(sum(v)!=0 for v in product((-1,1),repeat=3))

D=range(3)
basis=np.eye(3)
F=np.exp(2j*np.pi*np.outer(np.arange(3),np.arange(3))/3)/np.sqrt(3)
def word(a,b,c):return np.kron(a,np.kron(b,c))
def gram(V):return V.conj().T@V
def close(x,y=0,tol=1.e-10):assert np.max(abs(np.asarray(x)-np.asarray(y)))<tol
def partial(v,j):
    W=np.moveaxis(v.reshape(3,3,3),j,0).reshape(3,9)
    return W.T@W.conj()
def alphabet(P):
    return np.stack([word(*r) for r in P],axis=1)@F
def test(moving):
    if moving:
        b=np.array([-4,-1,5])
        c=-b
        a=np.roll(b,-1)-b
        assert sorted(a.tolist())!=sorted(b.tolist())
        assert a@a==3*(b@b)
        X=alphabet([(F[:,i],basis[i],basis[i]) for i in D])
        Y=alphabet([(basis[i],basis[i],basis[(i+1)%3]) for i in D])
    else:
        a=b=c=np.array([-3,1,2])
        X=alphabet([(basis[i],basis[(i+1)%3],basis[(i-1)%3]) for i in D])
        Y=alphabet([(basis[i],basis[(i-1)%3],basis[(i+1)%3]) for i in D])
    H=np.array([a[i]+b[j]+c[k] for i,j,k in product(D,repeat=3)])
    M=np.hstack((X,Y))
    close(gram(M),np.eye(6))
    dims=np.zeros(6,int)
    twirl=np.zeros((27,27),complex)
    for e in set(H):
        P=M*(H[:,None]==e)
        G=gram(P)
        close(G,np.diag(G.diagonal()))
        dims+=(G.diagonal().real>1e-10)
        twirl+=P@P.conj().T/6
    close(dims,[3 if moving else 1]*3+[1]*3)
    assert np.linalg.matrix_rank(twirl,tol=1e-10)==sum(dims)
    for t in [0,.13,.53,np.pi/4]:
        for Z in [X,Y]:
            W=np.exp(-1j*t*H[:,None])*Z
            for i,j in product(D,D):close(partial(W[:,i],j),partial(W[:,0],j))
    for j in D:
        P=3*partial(X[:,0],j)
        close(P@P,P)
        times=2*np.pi*np.arange(97)/97
        v=[np.trace(P@partial(X[:,1]*np.exp(-1j*t*H),j)).real for t in times]
        close(np.mean(v),1/3 if moving and j!=0 else 1)
    print('moving' if moving else 'fixed','orbit ranks',dims.tolist(),'joint span',sum(dims))
    if moving:
        t=1.e-5
        v=X[:,0]*np.exp(-1j*H*t)
        assert abs(np.vdot(X[:,0],v))**2>1-1.e-7
        H2=H+np.repeat([0,1,0],9)
        bad=np.exp(-1j*.37*H2)*Y[:,0]
        assert abs(np.vdot(Y[:,1],bad))>.01
        for i in D:
            close(partial(bad,i),partial(np.exp(-1j*.37*H2)*Y[:,2],i))
        print('Small-time control and wrong-drift counterexample passed')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    masks()
    test(False)
    test(True)
