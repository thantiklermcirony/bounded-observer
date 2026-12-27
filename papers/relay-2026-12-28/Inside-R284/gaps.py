"""Check the two-setting analyzer, the neighboring walk and the global batch.
Direct diagonalization, no symmetry assumed within each total charge sector.
"""
from itertools import combinations,product
from math import comb,cos,pi,sqrt
import numpy as np
from ports import two_sites
from bound import beta,overlap

def matchings(s):
    if not s:
        yield ()
        return
    for r in range(1,len(s)):
        for rest in matchings(s[1:r]+s[r+1:]):
            yield ((s[0],s[r]),)+rest

def pair(words,i,j,A):
    index={k:l for l,k in enumerate(words)}
    R=np.zeros((len(words),len(words)))
    for l,w in enumerate(words):
        x=3*w[i]+w[j]
        for u in range(9):
            if abs(A[u,x])<1.e-14:continue
            v=list(w)
            v[i],v[j]=divmod(u,3)
            R[index[tuple(v)],l]=A[u,x]
    return R

def sector(n,k,A):
    words=[w for w in product(range(3),repeat=n) if sum(w)==k]
    L=len(words)
    I=np.eye(L)
    y=np.array([sqrt(2**w.count(1)/comb(2*n,k)) for w in words])
    P=np.outer(y,y)
    assert abs(y@y-1)<1e-12
    edges={e:I-pair(words,*e,A) for e in combinations(range(n),2)}
    inc=[sum(v for e,v in edges.items() if i in e) for i in range(n)]
    S=sum(edges.values())
    def low(H):return np.linalg.eigvalsh(H)[0]
    assert low(S-n*(I-P)/2)>-2e-11
    H=sum(edges[(i-1,i)]*i*(n-i) for i in range(1,n))
    U=sum(edges[(i-1,i)] for i in range(1,n))
    assert low(H-(I-P))>-2e-11
    assert low(U-(1-cos(pi/n))*(I-P))>-2e-11
    for d in range(min(n,4)):
        if n<4:continue
        for a in range(d+1):
            ok=np.array([np.all((z>=0)&(z<=d)) for z in
                         a+np.arange(1,n+1)-np.cumsum(np.array(words),axis=1)])
            if ok.any():
                h=H[ok,:][:,ok]
                leak=1-float(overlap(d,n))
                assert sum(y[ok]**2)<=1-leak+2e-12
                assert low(h)>=leak-2e-11
    if k==1:
        assert abs(np.linalg.eigvalsh(H)[1]-1)<1.e-11
        assert abs(np.linalg.eigvalsh(U)[1]-1+cos(pi/n))<1.e-11
        assert abs(np.linalg.eigvalsh(S)[1]-n/2)<1.e-11
    if n%2 or n<4:return
    count=0
    R=np.zeros_like(I)
    E=np.zeros_like(I)
    B=np.zeros_like(I)
    for matching in matchings(tuple(range(n))):
        keep=I
        for e in matching:keep=keep@(I-edges[e])
        T=sum(edges[e] for e in matching)
        E+=T
        B+=T@T
        R+=I-keep
        count+=1
    B/=count
    R/=count
    assert np.max(abs(E/count-S/(n-1)))<2e-11
    b=((n-3)*S+S@S-sum(t@t for t in inc)+sum(v@v for v in edges.values()))/((n-1)*(n-3))
    assert np.max(abs(B-b))<2e-11
    assert low(R-float(beta(n))*(I-P))>-2e-11
    return np.linalg.eigvalsh(R)[1]

def main():
    A,_,_,Q=two_sites()
    assert np.max(abs(Q-Q.conj().T))<1e-13
    print('N   unweighted gap    parabolic sum gap   least parallel rejection off target')
    for n in range(2,7):
        vals=[sector(n,k,A) for k in range(1,2*n)]
        p='-' if n<4 or n%2 else f'{min(vals):.9f}'
        print(n,f'{1-cos(pi/n):.9f}',1,p)
    print('All nonconstant triplet charge sectors through N=6 passed.')
    print('Parallel moments and spectral bound checked on all matchings of 4 and 6 sites.')
if __name__=='__main__':main()
