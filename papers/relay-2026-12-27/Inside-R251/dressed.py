"""Independent occupation-space check. No reliance on a particle-hole line list."""
import numpy as np
from itertools import combinations
from math import pi
from twins import free,g

def run(L):
    p,V,_=free(L)
    configs=list(combinations(range(L),L//2))
    lookup={c:i for i,c in enumerate(configs)}
    n=np.array([[int(x in c) for x in range(L)] for c in configs])
    charge=n@np.exp(2j*pi*np.arange(L)/L)
    phase=np.exp(.731j*(n*np.roll(n,1,axis=1)).sum(1))
    psi=phase*np.array([np.linalg.det(V[list(c),:L//2]) for c in configs])
    assert abs(np.linalg.norm(psi)-1)<1e-13
    rng=np.random.default_rng(L)
    twists=psi[:,None]*np.exp(2j*pi*n@rng.random((L,16)))
    for lam in [0.,.5,1.]:
        e=np.sin(p)*(1+lam*np.cos(p))
        H=(V*e)@V.conj().T
        A=np.zeros((len(configs),len(configs)),complex)
        for j,c in enumerate(configs):
            for s,y in enumerate(c):
                r=c[:s]+c[s+1:]
                for x in range(L):
                    if x in r:continue
                    k=tuple(sorted((*r,x)))
                    A[lookup[k],j]+=(-1)**(s+k.index(x))*H[x,y]
        B=phase[:,None]*A*phase.conj()[None,:]
        assert np.max(abs(B-A))>.1
        E,Z=np.linalg.eigh(B)
        assert abs(abs(psi.conj()@Z[:,0])-1)<1e-11 and E[1]>E[0]+1e-7
        cost=(twists.conj()*(B@twists)).sum(0)-E[0]
        if not lam:ref=cost
        assert np.max(abs(cost-ref))<1e-12
        values=[]
        for mode in [charge,charge.conj()]:
            weights=abs(Z.conj().T@(mode*psi))**2
            gap=(E-E[0])@weights
            assert abs(weights.sum()-1)<1e-11
            assert ((E-E[0]-gap)**2)@weights<1e-19
            values.append(gap)
        a,b=values
        x=pi/L
        t=lam*np.cos(x)
        assert abs((a-b)/(a+b)-t)<1e-12
        assert abs(a+b-4*np.sin(x))<1e-12
        print(f'L={L}, sector={len(E)}, lambda={lam:.1f}, forward={a:.7f}, reverse={b:.7f}, total={a+b:.7f}')
if __name__=='__main__':
    for L in (6,8,10):run(L)
    print('All dressed ground vectors, twists and one-step Fourier line weights matched.')
