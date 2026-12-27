"""Shortcuts that fail. A positive extension can preserve every tested state."""
import numpy as np
from math import sqrt,factorial
from learn import unit,measure,model,data
from fractions import Fraction as F
def example(m):
    eig=2.**np.arange(m+1)
    K=np.diag(eig)
    d=unit(np.ones(m+1))
    gs=np.geomspace(.25,8.,m)
    V=np.stack([measure(K,d,g) for g in gs],axis=1)
    X=-V[1:]/V[0]
    h=unit(np.linalg.qr(X,mode='complete')[0][:,-1])
    assert np.linalg.norm(h@X)<1e-12
    U=K+20*np.outer(h,h)
    old=data(K,d,gs);new=data(U,d,gs)
    assert all(abs(a-b).max()<2e-13 for a,b in zip(old,new))
    E,M=np.linalg.eigh(U)
    assert min(abs(d@M))>1e-5 and E[-1]/E[0]>eig[-1]/eig[0]+1
    assert abs(h@d)>1e-6
    print(f'{m} settings. Same readings, outer energy ratio {eig[-1]:.3f} vs {E[-1]/E[0]:.3f}.')
if __name__=='__main__':
    for n in [1,2,3,4]:example(n)
    t=F(1,10)*(1-F(26,74))
    err=F(4,100000)/(F(24,100)-F(4,100000))
    upper=err*((1+t)/t)**2
    assert upper<F(45,1000)
    assert F(1,4*100000)/F(1,100)**2==F(1,40)
    assert sum(F(4**j,factorial(j)) for j in range(10))>50
    print('Hypothetical trial bound, mass outside the 10 percent band below',f'{float(upper):.8f}','(rounded).')
    K,d=model(32,.7)
    print('Base system with an arbitrarily weak additional line at 10 times the highest gap.')
    gs=[.03,.24]
    before=data(K,d,gs)
    for eps in [1e-3,1e-5,1e-7]:
        after=data(np.diag(np.r_[np.diag(K),10*K[-1,-1]]),unit(np.r_[d,sqrt(eps)]),gs)
        drift=max(abs(a-b).max() for a,b in zip(after,before))
        assert drift<eps
        print(f'Added relative weight {eps:.0e}. Largest absolute change {drift:.3e}')
