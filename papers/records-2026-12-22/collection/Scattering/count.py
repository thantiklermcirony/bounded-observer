"""Check finite-ring Bethe state counting by solving individual vector equations."""
import numpy as np
from math import log,cosh,asinh,sinh,pi
from itertools import product
from scipy.special import loggamma
from scipy.optimize import root
if not __debug__:raise RuntimeError('Enable assertions')
L=7.
b=sinh(pi)
def phi(x,extra):
    t=1j*x/(2*pi)
    return 4*(loggamma(1+t)-loggamma(.5+t)).imag+8*extra*np.arctan(np.sinh(x)/b)
def level(indices,extra):
    def residual(x):
        return L*np.sinh(x)+phi(x[:,None]-x[None,:],extra).sum(axis=1)-2*pi*indices
    answer=root(residual,np.arcsinh(2*pi*indices/L),options={"xtol":1e-11})
    x=answer.x
    assert max(abs(residual(x)))<1e-8 and min(np.diff(x))>0
    return x,np.cosh(x).sum()
def main():
    R=asinh(3*b)
    threshold=4*cosh(R)/log(2)
    print("L=7, m=1. Sufficient T/m for divergence (strictly above)",format(threshold,".8f"))
    print("N  labels  max_rapidity_modified  max_E_per_particle_modified  min_reference_margin")
    for N in (4,8,12,16,20,24,28,32):
        j=np.arange(N)-(N-1)/2
        vals=[]
        for bits in product([0,1],repeat=N//4):
            offsets=np.r_[0,np.cumsum(bits)][np.arange(1,N//2+1)//2]
            q=np.r_[-offsets[::-1],offsets]
            x,E=level(j+q,True)
            assert max(abs(x))<R and max(abs(x+x[::-1]))<1e-9
            y,E0=level(j+q,False)
            margin=L*E0/(2*pi)-abs(q).sum()
            assert margin>0
            vals.append([max(x),E/N,margin])
        a=np.array(vals)
        print(N,len(a),*(format(z,'.7f') for z in (max(a[:,0]),max(a[:,1]),min(a[:,2]))))
    rng=np.random.default_rng(28)
    for _ in range(100):
        N=rng.integers(2,25)
        q=np.sort(rng.integers(-20,21,size=N))
        y,E=level(np.arange(N)-(N-1)/2+q,False)
        assert abs(q).sum()<=L*E/(2*pi)
    print("All state counting checks passed.")
if __name__=="__main__":main()
