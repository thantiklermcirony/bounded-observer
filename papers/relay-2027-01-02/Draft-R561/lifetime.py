"""Compare independent returns with coherent return amplitudes at a random time."""
import numpy as np
from math import comb
from pathlib import Path
from window import average,widths,dag
from coherent import walk
from carried import five,wave
if not __debug__:raise RuntimeError('Enable assertions')
def check():
    rng=np.random.default_rng(5619)
    count=0
    for q in (2,3,4,6):
        for _ in range(4):
            U=np.stack([np.linalg.qr(rng.normal(size=(q,q))+1j*rng.normal(size=(q,q)))[0] for i in range(5)])
            _,Q=widths(U)
            X=Q.mean(0)
            R=X@dag(X)
            C,E=walk(Q)
            Y=E
            M=[]
            for n in range(17):
                M.append(dag(E)@Y)
                Z=sum((1 if k==0 else 2)*comb(2*n,n+k)*m for k,m in enumerate(M))/4**n
                assert np.linalg.norm(Z-np.linalg.matrix_power(R,n))<1e-10
                a=rng.normal(size=(q,q))+1j*rng.normal(size=(q,q))
                P=np.linalg.qr(a)[0][:,0]
                P=np.outer(P,P.conj())
                y=P.copy()
                for j in range(n):
                    y=(dag(U)@y@U).mean(0)
                    y=(U@y@dag(U)).mean(0)
                assert np.linalg.norm(y.ravel()-Z@P.ravel())<1e-10
                Y=C@Y
                count+=1
    print(count,'coherent averages checked against superoperators and explicit density updates.')
def extremes(w,n,q):
    upper,lower=(1/q+(1-1/q)*(1-a)**n for a in (w.min(),w.max()))
    return lower,upper
def main():
    check()
    print('Fixed ray. 1/epsilon, window N, mean transfer, min survival bound at N, max at N, max at epsilon^-3')
    for a in (100,1000,10000,100000,1000000):
        U=np.stack([wave(v,1/a) for v in five()])
        w,_=widths(U)
        n=round(a**1.5)
        u=extremes(w,n,3)
        print(a,n,*['%.9f'%b for b in [average(w,n,np.pi).mean(),*u,extremes(w,a**3,3)[1]]])
    print('Finite last links. Bounds on same-letter readout for any pure letter at 1000 and 100000 returns')
    for p in sorted((Path(__file__).parent/'states').glob('*.npy')):
        w,_=widths(np.load(p,allow_pickle=False))
        print(p.stem,*['%.9f'%b for n in (1000,100000) for b in extremes(w,n,3)])
if __name__=='__main__':main()
