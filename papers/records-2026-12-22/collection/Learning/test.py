"""A finite reader. Rates computed from independent test bit probabilities.
The learner sees six integer counts, never the path, law or initial conditions.
"""
from pathlib import Path
from math import comb
from itertools import combinations
from numpy.polynomial import chebyshev as cheb
import numpy as np
import json
from contact import bank,traces
Q=256
FAST=100_000_000_000
def family(n,side,size=65536,k=FAST):
    for line in Path('release-data.txt').read_text().splitlines():
        a,b,x=json.loads(line)
        if (n,side)==(a,b):break
    else:raise ValueError((n,side))
    coef=cheb.chebfit(cheb.chebpts2(17),np.array(x)[:,:4],16)
    times=(np.arange(size)+.5)*2/size-1
    angles=2*k*cheb.chebval(times,coef)
    return np.exp(1j*angles.T),np.diff(angles,n=3,axis=0).ravel()
def pair_bound(z,m,a,b):
    # Supply the exact (uniform) phase at a. At b supply all 2m pure
    # equatorial qubits instead of binomial counts. Fixed epochs only.
    dimension=2*m+1
    amp=np.sqrt(np.array([comb(2*m,j)/2**(2*m) for j in range(dimension)]))
    rel=z[:,b]*z[:,a].conj()
    target=z[:,3]*z[:,a].conj()
    powers=np.ones_like(rel)
    moments=np.empty(2*dimension-1,complex)
    for j in range(dimension):
        moments[dimension-1+j]=np.mean(powers*target)
        moments[dimension-1-j]=np.mean(powers.conj()*target)
        powers*=rel
    idx=np.arange(dimension)
    M=amp[:,None]*amp[None,:]*moments[dimension-1+idx[:,None]-idx[None,:]]
    return .5+.5*np.linalg.svd(M,compute_uv=False).sum()
def bounds(z,m):
    assert abs(abs(z)-1).max()<1.e-10
    return [pair_bound(z,m,a,b) for a,b in combinations(range(3),2)]
def angle(x,y):
    # Odd shot count prevents simultaneous ties. Table is finite.
    return np.floor(np.arctan2(y,x)*(Q/(2*np.pi))+.5).astype(np.int64)%Q
def decide(q):
    return np.where((q+Q//4)%Q<Q//2,1,-1)
def update(a,b,c,fault=0):
    initial=(2*b-a)%Q
    error=(c-initial+fault)%Q
    steady=(2*c-b)%Q
    corrected=(steady+error)%Q
    return initial,steady,corrected
def forecast(z,m,N=400000,seed=731982):
    assert m%2==1
    rng=np.random.default_rng(seed)
    sums=np.zeros(7)
    done=0
    while done<N:
        count=min(N-done,20000)
        choice=rng.integers(len(z),size=count)
        record=z[choice]*np.exp(2j*np.pi*rng.random((count,1)))
        def read(a):
            return 2*rng.binomial(m,np.clip((1+a)*.5,0.,1.))-m
        a,b,c=angle(read(record[:,:3].real),read(record[:,:3].imag)).T
        initial,steady,pred=update(a,b,c)
        fault=update(a,b,c,Q//2)[2]
        assert (decide(fault)==-decide(pred)).all()
        assert np.array_equal(pred,(3*c-3*b+a)%Q)
        test=record[:,3].real
        scores=[decide(initial)*record[:,2].real,decide(steady)*test,decide(pred)*test,decide(fault)*test,
                np.abs(test),decide(c)*test,decide(steady-(c-initial))*test]
        sums+=np.sum(scores,axis=1)
        done+=count
    return .5+.5*sums/N
def f(row):return ' '.join(f'{x:.7f}' for x in row)
def main():
    print('release n side m masses abs_third_max AB AC BC initial steady corrected flipped oracle last reverse_error')
    for n,side in [(8,'left'),(8,'right'),(9,'left'),(9,'right')]:
        for m,num in ([(1,65536),(7,65536),(31,65536),(63,65536),(63,131072)] if (n,side)==(8,'left') else [(63,65536)]):
            z,delta=family(n,side,num)
            bound=bounds(z,m)
            score=forecast(z,m)
            print('release',n,side,m,num,f([max(abs(delta)),*bound,*score]),flush=True)
    print('later n change m initial steady corrected flipped oracle last reverse_error')
    catalog=traces()
    for n,name,mag,dust,tol,kw in [
        (7,'base',.001,.001,2.e-11,{}),(8,'base',.001,.001,2.e-11,{}),(9,'base',.001,.001,2.e-11,{}),
        (8,'tight',.001,.001,1.e-12,{}),(8,'flux',.002,.001,2.e-11,{}),(8,'no_mass',.001,0.,2.e-11,{}),
        (8,'late',.001,.001,2.e-11,{'shift':5.e-7}),(8,'wide',.001,.001,2.e-11,{'b':1.e-6}),
        (8,'slow',.001,.001,2.e-11,{'k':65200})]:
        z=np.array([bank(catalog[n,j,mag,dust,tol],**kw) for j in range(4)])
        print('later',n,name,63,f(forecast(z,63)),flush=True)
if __name__=='__main__':main()
