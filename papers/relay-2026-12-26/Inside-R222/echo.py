"""Passive probabilities by Fourier sampling. Active reflections by iteration."""
import numpy as np
from itertools import product
from math import ceil, log, log1p, pi

def echo(N,s,w):
    v=np.sqrt(np.r_[1-w,np.full(s,w/s)])
    k=np.arange(s,2*s)
    count=4*s*N+1
    spectra=[]
    results=[]
    for shift in (1,0):
        harmonics=N*(2*k+shift)
        coeff=np.zeros(count)
        coeff[0]=1-w
        coeff[harmonics]=w/s
        spectra.append(np.fft.fft(coeff))
        energies=pi*np.r_[0,harmonics]
        phase=np.exp(-1j*energies/N)
        state=v.copy()
        for _ in range(N):
            q=phase*state
            state=2*v*(v@q)-q
        results.append((1-abs(v@state)**2,energies@(abs(state)**2)))
    p=np.mean(abs(spectra[0]-spectra[1])**2)/4
    contrast=results[0][0]-results[1][0]
    assert abs(p/(w*w/(2*s))-1)<2e-10
    assert abs(contrast-np.sin(2*N*np.arcsin(np.sqrt(w)))**2)<5e-12
    return p,contrast,results[0][1]

def classical():
    rng=np.random.default_rng(22391)
    for d in (2,3,4,5):
        X=rng.normal(size=(2*d,2*d))+1j*rng.normal(size=(2*d,2*d))
        X/=np.linalg.norm(X,2)
        flag=ref=0
        for i,j in product(range(2),repeat=2):
            M=X[i*d:(i+1)*d,j*d:(j+1)*d]
            ref+=np.linalg.norm(M-np.eye(d)*np.trace(M)/d)**2/(2*d)
            for vecs,p in [(np.eye(d),1/(d+1)),
                           (np.array(list(product((1,-1,1j,-1j),repeat=d)))/np.sqrt(d),d/(d+1))]:
                out=vecs@M.T
                flag+=p*(np.sum(abs(out)**2,axis=1)-
                         abs((vecs.conj()*out).sum(axis=1))**2).mean()/2
        assert abs(flag-d*ref/(d+1))<2e-14
    print("Fourth-root preparation identity verified by enumeration for d=2..5.")

def hierarchy():
    # A numerical stress test of the time-grid counting and spectral loss bounds.
    rnd=np.random.default_rng(32)
    for N in (1,2,3,20,37,64,121):
        L=N.bit_length()-1
        times=np.r_[0,np.cumsum(rnd.choice([0.,.001,1.,9.],size=N))]
        times/=max(1,times[-1])
        for delta in (1.,.3,.04):
            z=rnd.integers(2**L)
            levels=np.array([max(l for l in range(L+1) if (j+z)%2**l==0)
                             for j in range(1,N+1)])
            totals=np.zeros(L+1)
            for j in range(1,N+1):
                g=np.maximum.accumulate(levels[:j][::-1])[::-1]
                for l in np.unique(g):
                    l=int(l)
                    ages=times[j]-times[:j][g==l]
                    assert len(ages)<=2**(l+1)
                    totals[l]+=len(np.unique(np.floor(ages/(delta*2**l/N))))
            for l,total in enumerate(totals):
                assert total<=min(N*2**(l+1),2*N+2*N/delta)+1e-8
        x=10.**np.arange(-6,6,.25)
        assert np.all(sum(np.minimum(1,(2**l*x)**2)/2**l for l in range(L+1))<=6*x/(1+x))
    print("Hierarchical counts and spectral bound checked, including tied contacts.")

if __name__=='__main__':
    print(' N    passive mean     contrast   launch ET   final ET   trials for 95%')
    for N in (2,4,8,16,32,64):
        s=N
        w=np.sin(pi/(4*N))**2
        p,c,e=echo(N,s,w)
        assert abs(e/(3*pi*N*s*(1-w))-1)<1e-10
        m=ceil(log(.05)/log1p(-p))
        print('%2d    %.7g    %.7f   %.5f   %.4f   %d'%(N,p,c,3*pi*N*s*w,e,m))
    for N,s in ((1,4),(2,19),(13,1),(23,38)):
        echo(N,s,1/(123*N*N))
    classical()
    hierarchy()
