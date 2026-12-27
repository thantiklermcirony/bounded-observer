"""The earliest deadline at which both unknown input directions are observable."""
from math import exp,sqrt,log1p
import numpy as np
from scipy.optimize import brentq,minimize_scalar
from spectrum import finite,gram,analytic

def short(L,c):
    n=2*L-1
    s=sqrt(1-c*c)
    return c**n*np.array([[1.,0.],[n*s*s*c*c,s*c**3]])@np.array([[c,s],[s,-c]])

def value(n,r):
    if r<=0 or r>=n:return 0.
    t=1-r/n
    B=r*t
    E=r/n*t**3
    b=1+B*B+E
    top=(b+sqrt(max(0.,b*b-4*E)))/2
    return exp(n*log1p(-r/n))*r*t**3/top

def compare():
    rng=np.random.default_rng(262)
    for L in (1,2,3,4,7,12,24,64):
        for c in rng.uniform(.23,.999,12):
            Y=finite(L,c,2*L+4)
            A=short(L,c)
            assert np.max(abs(Y[[L-1,L+1]]-A))<=1.e-11*np.max(abs(A))
            assert np.linalg.matrix_rank(Y[:-1]/np.max(abs(A)),tol=1e-14)==1
            n=2*L-1
            W=np.linalg.svd(A,compute_uv=False)[-1]**2*n
            assert abs(W/value(n,n*(1-c*c))-1)<2.e-9
    print('96 simulated pairs of first and second arrivals matched the exact transfer matrix.')

def gauge():
    rng=np.random.default_rng(7941)
    for _ in range(48):
        z=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
        U=np.linalg.qr(z)[0]
        c=abs(U[0,0])
        # Fit global, outgoing and incoming diagonal phases.
        a,b,d=np.angle(U[0,0]),np.angle(U[0,1]),np.angle(U[1,0])
        out=(a-d)/2
        inp=(a-b)/2
        global_phase=(b+d)/2
        D=lambda x:np.diag(np.exp(1j*np.array([x,-x])))
        s=sqrt(1-c*c)
        C=np.array([[c,s],[s,-c]])
        assert np.max(abs(U-np.exp(1j*global_phase)*D(out)@C@D(inp)))<2e-12
        # Rephase sites and internal directions. Check each shifted block.
        for j,k in enumerate((1,-1)):
            proj=np.diag([float(j==0),float(j==1)])
            gauged=np.exp(-1j*k*(out+inp))*D(inp)@proj@U@D(-inp)
            assert np.max(abs(gauged-np.exp(1j*global_phase)*proj@C))<2e-12
    print('48 complex unitary coins matched their two rephased shift blocks.')

if __name__=='__main__':
    compare()
    gauge()
    a=brentq(lambda x:1-x-x*x-x**3,0.,1.)
    h=a*exp(-a)/(1+a*a)
    print('First two arrival times. Numerical search, scaled by n=2L-1.')
    print('L  best sampled c   n(1-c^2)    n Pmin     Pmin at fixed long-range optimum')
    C=.9388953394856786
    for L in (1,2,4,8,16,32,64,128,512,4096,65536):
        n=2*L-1
        sol=minimize_scalar(lambda x:-value(n,x),bounds=(0.,min(8.,n)),method='bounded',
                            options={'xatol':1e-11})
        assert sol.success
        r=sol.x
        c=sqrt(1-r/n)
        early=value(n,n*(1-C*C))/n
        label=('%.5e'%early) if early>0 else 'below float range'
        print('%5d  %.9f   %.9f  %.9f   %s'%(L,c,r,-sol.fun,label))
    assert abs(r-a)<1.e-4 and abs(sol.fun+h)<1.e-4
    print('Limit for the two times. r %.10f, scaled success %.10f.'%(a,h))
    print('Whole lifetime. Lower eigenvalue at limiting winner %.10f.'%np.linalg.eigvalsh(analytic(C))[0])
    for L in (4,16,64,256):
        n=2*L-1
        fast=sqrt(1-a/n)
        now=value(n,a)/n
        late=np.linalg.eigvalsh(gram(fast,L))[0]
        assert now<late
        print('Depth %3d  fast schedule %.10f early, %.10f lifetime.'%(L,now,late))
