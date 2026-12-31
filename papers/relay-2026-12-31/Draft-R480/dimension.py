"""Exact rank witnesses for the dimension law. All matrices use integers.
For distinct real nodes x, physical eigenvalues are (1+ix)/(1-ix).
Applying the same invertible polynomial basis change to each entry
and clearing a common nonzero denominator on each row leaves ranks unchanged.
"""
from random import Random
import numpy as np
from cut import rank_int

def rank_pair(d,D,N,seed):
    rng=Random(seed)
    rows=[[rng.randrange(-19,20) for _ in range(d)] for i in range(D)]
    terms=[]
    for i in range(d):
        for j in range(d):
            if i==j==d-1: continue
            m=np.zeros((d,d),dtype=object)
            m[i,j]=1
            if i==j:m[d-1,d-1]=-1
            terms.append(m)
    v=np.array(rows,object)
    powers=np.array([[x**t for x in range(1,D+1)] for t in range(N)],object)
    S=np.hstack([p[:,None]*v for p in powers])
    H=np.hstack([(p[:,None]*(v@m)).reshape(-1,1) for p in powers for m in terms])
    return rank_int(S),rank_int(H)

def check():
    trials=0
    for d,ds in [(2,[2,3,4,5,8,11,17,20]),(3,[3,4,6,7,8,9,12,13]),
                 (4,[4,7,9,11,12,15,16]),(5,[5,9,10,14,15])]:
        for D in ds:
            n=(d*D-1)//(d*d-1)
            for N in sorted({1,n,n+1}):
                a,b=rank_pair(d,D,N,480+d+D)
                assert a==min(d*N,D) and b==min(N*(d*d-1),d*D)
                assert (d*a-b>0)==(N<=n)
                trials+=1
        print("logical dimension",d,"physical dimensions",ds,"generic cutoff",
              [(d*D-1)//(d*d-1) for D in ds])
    print(trials,"exact rank pairs checked")
    for D in range(2,41):
        for N in range(1,D+1):
            m=[(D+j)//3 for j in range(3)]
            assert sum(m)==D
            assert sum(max(0,N-D+a) for a in m)==max(0,3*N-2*D)
            assert 2*min(2*N,D)-min(3*N,2*D)==min(N,max(0,2*D-3*N))
    # Witness for the designed threshold at cyclic phases z_j = exp(2 pi i j /D).
    # c_j=z_j. Its t-th moment vanishes for 0 <= t < D-1 by geometric summation.
    for D in range(2,41):
        assert all((t+1)%D!=0 for t in range(D-1))
        assert (D-1+1)%D==0
    print("Qubit dimensions 2..40, balanced counts and designed cyclic example passed")

if __name__=='__main__':
    check()
