"""Predict the ring deficit from the width operator alone, without fitting."""
import numpy as np
from pathlib import Path
import sys
from window import dag,average
from carried import wave
from itertools import combinations
if not __debug__:raise RuntimeError('Enable assertions')
rng=np.random.default_rng(1561)
def source(U):
    q=U.shape[1]
    D=len(U)
    Q=np.array([np.kron(u,u.conj()) for u in U])
    T=Q-Q.mean(0)
    W=(T@dag(T)).mean(0)
    return (W+dag(W))/2

def direct(U):
    return sum(.5*np.linalg.norm(U[i]@dag(U[j])@U[k]-U[k]@dag(U[j])@U[i])**2
               for i,j,k in combinations(range(len(U)),3))

def predict(W,q,D):
    # Only W and dimensions are supplied to the estimator.
    w,basis=np.linalg.eigh(W)
    slow=basis[:,:q]
    proj=slow@dag(slow)
    # Recover a nearly joint eigenbasis by diagonalizing the best separated of
    # 16 preselected Hermitian tests compressed into the slow space.
    trial=np.random.default_rng(817)
    score=-1.
    for _ in range(16):
        a=trial.normal(size=(q,q))+1j*trial.normal(size=(q,q))
        b=(proj@(a+dag(a)).ravel()).reshape(q,q)
        p,h=np.linalg.eigh((b+dag(b))/2)
        gap=np.diff(p).min()
        if gap>score:score=gap;u=h
    assert score>1e-5
    v=np.kron(u,u.conj())
    k=D*D*np.diag(dag(v)@W@v).real.reshape(q,q)
    z=dag(v[:,::q+1])@slow
    lap=((z*w[:q])@dag(z)).real
    return D/2*sum(-lap[i,j]*(k[i,j]+k[j,i])/2 for i,j in combinations(range(q),2)),w

def test():
    for q in (3,4,6):
        def sample():
            a=rng.normal(size=(q,q))+1j*rng.normal(size=(q,q))
            return (a+dag(a))/2
        A,B=wave(sample(),.8),wave(sample(),.9)
        ph=rng.uniform(0,2*np.pi,(5,q))
        T=[sample() for _ in range(5)]
        errors=[]
        for n in (30,100,300,1000,3000):
            U=np.stack([A@wave(h,1/n)@np.diag(np.exp(1j*f))@B for h,f in zip(T,ph)])
            estimate,w=predict(source(U),q,5)
            errors.append(abs(estimate/direct(U)-1))
        print('q',q,'relative errors for t=1/30 through 1/3000',*['%.6g'%e for e in errors])
        assert errors[-1]<.005
    # Deliberately outside the separated patch.
    g=[sample() for _ in range(5)]
    u=np.stack([wave(h,.001) for h in g])
    estimate,_=predict(source(u),q,5)
    print('Central control, estimator/observed %.6g; no regular patch guarantee.'%(estimate/direct(u)))

def review():
    print('Last 20 snapshots. Mean of abs relative errors, maximum, beta*observed, beta*predicted, beta*slow mean, fast mean, windows 1k/10k/100k, i-phase at 100k')
    for p in sorted((Path(__file__).parent/'states').glob('*.npz')):
        beta=int(p.stem.split('-')[0][4:])
        data=np.load(p)
        rows=[]
        for U,x in zip(data['links'][-20:],data['measurements'][-20:]):
            obs=direct(U)
            assert abs(beta*obs-x[0])<1e-6
            est,w=predict(source(U),3,5)
            w=w[1:]
            rows.append([abs(est/obs-1),beta*obs,beta*est,beta*w[:2].mean(),w[2:].mean(),
                         *[average(w,n,np.pi).mean() for n in (1000,10000,100000)],average(w,100000,np.pi/2).mean()])
        a=np.array(rows)
        print(p.stem,*['%.7g'%x for x in (a[:,0].mean(),a[:,0].max(),*a.mean(0)[1:])])
if __name__=='__main__':test();review()
