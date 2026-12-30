"""Finite, independent small-system tests of the physical tagged-particle detector."""
from itertools import combinations
import numpy as np
from scipy.linalg import eigh

def propagate(H,launch,times):
    lam,V=eigh(H,driver='evd')
    return V@(V[launch,:,None]*np.exp(-1j*lam[:,None]*times))

def experiment(m,d,q,D):
    h=.125
    configs=list(combinations(range(-m,m+1),m+1))
    loc={x:i for i,x in enumerate(configs)}
    n=len(configs)
    # Marked rank is conserved. The flag is a separate two-dimensional degree.
    tagged=np.zeros((2*n,2*n))
    for i,x in enumerate(configs):
        for b in (0,1):
            r=2*i+b
            tagged[r,r]=d*(0 in x)
            for j,y in enumerate(x):
                for step in (-1,1):
                    if y+step in x or abs(y+step)>m:continue
                    z=x[:j]+(y+step,)+x[j+1:]
                    change=(j==m+1-q and max(y,y+step)==D)
                    tagged[2*loc[z]+(b^int(change)),r]=h
    assert np.array_equal(tagged,tagged.T)
    times=np.array([0.,.5,3.,5.,12.,19.,25.,37.,42.])
    var=np.vdot(tagged[:,0],tagged[:,0]).real-tagged[0,0]**2
    assert abs(var-h*h)<1e-13
    state=propagate(tagged,0,times).reshape(n,2,len(times))
    # Compare with determinant amplitudes computed from the one-particle line.
    H=h*(np.eye(2*m+1,k=1)+np.eye(2*m+1,k=-1))
    H[m,m]=d
    lam,V=eigh(H)
    for t,tau in enumerate(times):
        W=(V*np.exp(-1j*lam*tau))@V[:m+1].T
        counts=np.zeros(m+2)
        for row,x in enumerate(configs):
            k=sum(y>=D for y in x)
            b=int(k>=q)
            amp=np.linalg.det(W[np.array(x)+m])
            assert abs(state[row,b,t]-amp)<1e-10
            assert abs(state[row,1-b,t])<1e-10
            counts[k]+=abs(amp)**2
        eig=np.linalg.eigvalsh(W[m+D:].conj().T@W[m+D:])
        coeff=np.array([1.])
        for v in eig:coeff=np.convolve(coeff,[1-v,v])
        assert abs(coeff-counts).max()<1e-10
        assert abs(sum(abs(state[:,1,t])**2)-sum(coeff[q:]))<1e-10
    return len(times)

n=0
for m in (2,3,4):
    for D in (1,2):
        for q in (1,2):
            for d in (-.125,0.,.125,.875,1.,1.125):
                n+=experiment(m,d,q,D)
print(n,'full tagged-state, rank, vacancy, count-distribution and flag comparisons passed')
print('Largest small system 9 positions, 5 particles, 252 states including flag.')
print('Every tested launch has dimensionless energy variance 1/64.')
print('Threshold law checked for both crossing directions. No laboratory measurements.')
