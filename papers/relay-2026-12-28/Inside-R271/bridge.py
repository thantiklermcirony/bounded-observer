"""R271. Compare memory resources on each reconstructed circuit separately."""
import os
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[key]="1"
import numpy as np
from math import log
from scipy.optimize import brentq
from edge import SEEDS,circuit
from entropy import from_s,realize

def four(h):
    # At four only the two-versus-two split can improve the original D.
    d=len(h)
    f=np.r_[0.,np.cumsum(np.sort(h)[::-1])]
    nodes=np.arange(d+1)
    def pair(x):
        return 2*np.interp([x/2,(d+x)/2],nodes,f)/d
    values=np.array([pair(x) for x in nodes])
    best=np.max(np.min(values,axis=1))
    diff=values[:,0]-values[:,1]
    for i in np.nonzero(diff[1:]*diff[:-1]<0)[0]:
        x=i+diff[i]/(diff[i]-diff[i+1])
        best=max(best,min(pair(x)))
    return best

def score(G):
    h=G-1
    D=np.maximum(h,0).mean()
    top=h.max()
    bottom=-h.min()
    reset=top*bottom/(top+bottom)
    t4=four(h)
    def point(s):return from_s(h,s)
    cost=lambda s:point(s)[1]/log(2)
    z=brentq(lambda s:cost(s)-1,1e-9,30)
    t1=point(z)[0]
    assert D<=t4+1e-10 and t4<=reset+1e-10 and D<=t1+1e-10 and t1<=reset+1e-10
    half=np.nan
    if reset>.5:
        half=cost(brentq(lambda s:point(s)[0]-.5,1e-9,30))
    if len(G)==256:
        pt=point(brentq(lambda s:point(s)[0]-.51,1e-9,30))
        extra=realize(h,pt,4)
        bits=(pt[1]+extra)/log(2)
        assert bits<1
        print(f'k=7 explicit 1024-level pointer. TV .5100000 at {bits:.7f} bits.')
        # A pure bit plus uniform padding has the same dimension and cannot exceed D.
        assert D<.5 and t4>.5
    if len(G)<=128:assert reset<.5
    return D,t4,reset,t1,half

def main():
    result=[]
    for seed in SEEDS:
        psi=circuit(seed)
        sub=[]
        for k in range(3,9):
            d=2**(k+1)
            w=np.linalg.svd(psi.reshape(d,-1),compute_uv=False)**2
            G=np.r_[w*d,np.zeros(d-len(w))]
            sub.append(score(G))
        result.append(sub)
    print("Per-seed optima averaged. Column 4 uses an unrestricted mixed spectrum at one bit.")
    print("k   clean bit    4 levels    reset max   one bit sup    bits infimum at .5")
    for k,row in enumerate(np.mean(result,axis=0),3):
        print(k,*('unattainable' if np.isnan(v) else f'{v:.7f}' for v in row))
    print("k=7 individual circuits")
    for seed,sub in zip(SEEDS,result):
        print(seed,*(f'{v:.7f}' for v in sub[4]))
if __name__=='__main__':main()
