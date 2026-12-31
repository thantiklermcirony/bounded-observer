"""Finite Hermitian transport controls. Python 3.11, NumPy 2.x."""
import numpy as np
import math
from fractions import Fraction as F
from cycles import lists
rng=np.random.default_rng(541)

def ring(n,turn,scales=None,site=None):
    d=len(turn)
    h=np.zeros((n*d,n*d),complex)
    for i in range(n):
        j=(i+1)%n
        link=turn if j==0 else np.eye(d)
        h[j*d:(j+1)*d,i*d:(i+1)*d]=link*(1 if scales is None else scales[i])
    h=h+h.conj().T
    if site is not None:h+=np.diag(np.repeat(site,d))
    return h

def defect(h,n):
    # Worst deviation of one list probability over all stationary states.
    vals,v=np.linalg.eigh(h)
    groups=np.split(np.arange(len(vals)),np.flatnonzero(np.diff(vals)>1.e-8)+1)
    d=len(vals)//n
    worst=0.
    for block in groups:
        y=v[:,block].reshape(n,d,len(block))
        comp=y.conj().swapaxes(1,2)@y
        worst=max(worst,abs(np.linalg.eigvalsh(comp)-1/n).max())
    return worst

def haar(d):
    z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    return np.linalg.qr(z)[0]

def gauge(h,n):
    d=len(h)//n
    u=np.zeros_like(h)
    for i in range(n):u[i*d:i*d+d,i*d:i*d+d]=haar(d)
    return u@h@u.conj().T

def chirality(n):
    # (M-1)! times the coefficient of t^M in the difference of rates.
    def coefficient(turn):
        h=ring(n,np.array([[turn]]))
        powers=[np.linalg.matrix_power(h,l) for l in range(n+1)]
        def coef(a,b):
            z=[(-1j)**l*powers[l][a,b] for l in range(n+1)]
            return sum(math.comb(n,l)*z[l]*z[n-l].conjugate() for l in range(n+1))/n
        return coef(1,0)-coef(0,1)
    assert abs(coefficient(1))<1.e-8
    assert abs(coefficient(1j)-4*(-1)**((n-1)//2))<1.e-8

def small():
    checked=0
    for n in (5,7,9,11,13):
        chirality(n)
        for d in (1,2,3):
            # Degenerate conjugate sectors are permitted. Real phase in
            # even a single sector invalidates the condition.
            for phases in [[1j]*d, [1j,-1j,1j][:d], np.exp(1j*np.arange(1,d+1)),
                           [1]+[1j]*(d-1), [-1]+[-1j]*(d-1)]:
                h=gauge(ring(n,np.diag(phases)),n)
                passed=defect(h,n)<1.e-8
                assert passed==all(abs(complex(p).imag)>1.e-10 for p in phases)
                checked+=1
        # Real orthogonal return in two internal states.
        J=np.array([[0.,-1.],[1.,0.]])
        assert defect(ring(n,J),n)<1.e-8
        assert defect(ring(n,J,[1.03]+[1.]*(n-1)),n)>1.e-5
        assert defect(ring(n,J,site=np.arange(n)/7),n)>1.e-5
        assert defect(ring(n,J,[0.]+[1.]*(n-1)),n)>1.e-5
    print(checked,'gauged cases passed. Five real doublets, 15 altered controls and 10 current checks passed.')

def large(k):
    ids=lists(k)
    m=len(ids)
    a=np.arange(m)
    # The uniform scalar ring with hopping i.
    E=2*np.sin(2*np.pi*a/m)
    assert np.min(np.diff(np.sort(E)))>1.e-6
    gap=4*np.sin(np.pi/m)*np.sin(np.pi/(2*m))
    assert abs(np.min(np.diff(np.sort(E)))-gap)<1.e-12
    for j in range(m):
        u=np.exp(2j*np.pi*j*a/m)/np.sqrt(m)
        assert np.max(abs(1j*np.roll(u,1)-1j*np.roll(u,-1)-E[j]*u))<1.e-10
        assert np.max(abs(abs(u)**2-1/m))<1.e-12
    # Removing flux admits a stationary vector vanishing on the first list.
    v=np.sin(2*np.pi*a/m)*np.sqrt(2/m)
    assert abs(v[0])<1.e-13 and abs(v@v-1)<1.e-12
    assert np.max(abs(np.roll(v,1)+np.roll(v,-1)-2*np.cos(2*np.pi/m)*v))<1.e-12
    score=[161,70,135,70,161,0,315,0,273] if k==8 else [210,0,105,30,105,12,138,0,112,210]
    baseline=1/3 if k==8 else 4/13
    p=v**2
    least=(1,None)
    for t in range(1,8192):
        hits=np.fromiter(((t & ~b).bit_count() for b in ids),int,count=m)
        g=np.asarray(score)[hits]/max(score)
        assert g.mean()>=baseline-1.e-12
        least=min(least,(float(g@p),t))
    assert least[0]<baseline-1.e-2
    print('k',k,'all',m,'Fourier modes and 8191 nonempty patterns confirmed')
    print('  zero-flux sine state: smallest expected score',f'{least[0]:.9f}',
          'at hit mask',least[1],'required',f'{baseline:.9f}')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable Python assertions.')
    small()
    large(8)
    large(9)
