"""Signal on the middle link. Output on a different link. Synthetic data."""
from math import pi,sin,sqrt
import numpy as np
from scipy.linalg import eigh
from scipy.stats import binom

print('fractional base %.8f'%(2*sin(pi/8)**.75))
assert 2*sin(pi/8)**.75<1
checks=0
for n in [9,17,33,65]:
    peak=pi*(n+1)/2
    c=(n+1)//2
    for D in sorted(set([0,1,n//8])):
        for d in [0,1]:
            A=np.zeros((2*n+2,2*n+2))
            for j in range(1,n+1):
                amp=sqrt(j*(n+1-j))/(n+1)
                for f in range(2):
                    x=2*(j-1)+f
                    y=2*j+(1-f if j==c+D else f)
                    A[x,y]=A[y,x]=amp*(d if j==c else 1)
            lam,V=eigh(A)
            assert np.max(abs(lam))<1
            for t in np.linspace(0,2*peak,41):
                state=V@(V[0]*np.exp(-1j*lam*t))
                got=sum(abs(state[1::2])**2)
                p=sin(pi*t/(2*peak))**2
                want=d*binom.sf(c+D-1,n,p)
                assert abs(got-want)<1e-11
                if t>=.75*peak and t<=peak:
                    assert abs(got-d)<=(2*sin(pi/8)**.75)**n+1e-11
                checks+=1
    print('n=%d distance=%d earliest fractional miss %.10g'%
          (n,n//8,binom.cdf(c+n//8-1,n,sin(3*pi/8)**2)))
print(checks,'direct Hamiltonian comparisons passed')
