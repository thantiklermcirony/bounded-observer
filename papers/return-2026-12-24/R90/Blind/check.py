from math import comb, pi
from fractions import Fraction as F
import numpy as np

def example(h,flat):
    b=np.array([1/(h+1) if flat else comb(h,i)/2**h for i in range(h+1)])
    d=np.zeros(h+1)
    d[0],d[-1]=-1,1
    x=np.sqrt((1+d)/2)
    y=np.sqrt((1-d)/2)
    assert abs(x[0]*x[-1]+y[0]*y[-1])==0
    v=np.sqrt(b)
    test=np.zeros((h+1,h+1))
    for u in [x,y]:
        w=u*v
        t=u*w
        test+=np.outer(t,t)/(w@w)
    assert abs(test[0,-1])==0
    delta=test-np.outer(v,v)
    waves=v*np.exp(1j*pi*np.outer(np.arange(2*h),np.arange(h+1))/h)
    observed=np.einsum('ij,jk,ik->i',waves.conj(),delta,waves)
    a=b[0]*b[-1]
    assert np.max(abs(observed[::2]))<1e-13
    assert np.max(abs(observed[1::2]-4*a))<1e-13
    rng=np.random.default_rng(h)
    for _ in range(3):
        ang=rng.uniform(-pi,pi,max(h-1,0))
        roots=[1]+[z for s in ang[:(h-1)//2] for z in [np.exp(1j*s),np.exp(-1j*s)]]
        roots+=[-1]*(h-len(roots))
        coef=np.poly(roots)[::-1]
        assert abs(coef[0]+1)<1e-12 and coef[h]==1
        assert max(abs(x)/comb(h,j) for j,x in enumerate(coef))<=1+1e-11

if __name__=='__main__':
    for j in range(1,25):
        for flat in (True,False): example(j,flat)
    print('48 channel and grid checks and 144 polynomial examples passed.')
    u=F(4,4**16)
    assert u*10**9<1
    print('h=16 minimum for total endpoint sign loss with perfect launch:',u)
    print('Parts per billion %.9f'%float(10**9*u))
    print('Uniform-weight comparison',F(4,17**2))
