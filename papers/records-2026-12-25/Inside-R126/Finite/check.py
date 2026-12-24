"""Finite clocks. Exact rational strip checks and numerical phase checks."""
from fractions import Fraction as F
from itertools import product
import numpy as np
eps=F(5,10**9)**2
radius=F(501,1000)
assert F(1414,1000)**2<2
assert F(1414,1000)*(F(74,27)-2)>2*radius
assert F(1414,1000)*F(76,106)>2*radius
assert 107*(1-eps)>106
assert 1/(28*(1-eps))<F(35715,10**6)
print('Disjoint windows 28, cap < 0.035715; occupied levels >= 107')
def test(E):
    E=np.array(E)
    gaps=sorted(set(x-y for x in E for y in E if x>y))
    times=np.array(list(product([0,1],repeat=len(gaps))))@(np.pi/np.array(gaps))
    # Compress by matching the real and imaginary moments of every gap.
    w=np.ones(len(times))/len(times)
    V=np.exp(1j*np.outer(gaps,times))
    A=np.vstack([np.ones_like(times),V.real,V.imag])
    k=A.shape[0]
    while len(w)>k:
        v=np.linalg.svd(A[:,:k+1],full_matrices=True)[2][-1]
        if max(v)<-min(v): v=-v
        w[:k+1]-=v*min(w[:k+1][v>0]/v[v>0])
        assert min(w)>-1e-13
        keep=w>1e-14
        A=A[:,keep]; w=w[keep]; times=times[keep]
    assert abs(w.sum()-1)<1e-12
    for offset in [0,1,75]:
        V=np.exp(1j*np.outer(E,times+offset))
        assert np.max(abs((V*w)@V.conj().T-np.eye(len(E))))<1e-12
        state=(np.arange(len(E))+1j*np.arange(1,len(E)+1))
        state=state/np.linalg.norm(state)
        # Matrix rows are clock energies, columns are system energies.
        system=V.conj().T@np.diag(state)
        assert np.max(abs(system-state*np.exp(-1j*np.outer(times+offset,E))))<1e-13
        assert np.max(abs((system.T*w)@system.conj()-np.diag(abs(state)**2)))<1e-12
    print(len(E),'lines',len(gaps),'gaps',2**len(gaps),'labels reduced to',len(times))
test([0.,1.,np.sqrt(2)])
test([-2.,0.,np.sqrt(3),np.pi])
test([0.,1.,2.,3.,4.])
for N in range(2,41):
    theta=2*np.pi*np.arange(N)/N
    V=np.exp(1j*np.outer(np.arange(N),theta))
    assert np.max(abs(V@V.conj().T/N-np.eye(N)))<2e-13
    c=np.sin(np.pi*np.arange(1,N)/N)
    assert abs(c[:-1]@c[1:]-np.cos(np.pi/N)*(c@c))<2e-13
for x in np.linspace(0,2*np.pi,100):
    V=np.exp(1j*np.outer([0,1],[0,min(x,np.pi)]))
    assert abs(np.linalg.eigvalsh(V@V.conj().T/2)[-1]-1-max(0,np.cos(x/2)))<1e-14
print('39 evenly spaced spectra and 100 two-line windows passed')
