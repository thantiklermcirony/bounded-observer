"""Sign tests from bounded displacements. Synthetic spectra only."""
from fractions import Fraction as F
from math import sqrt,log
import numpy as np

assert F(23,24)**8>F(1,4)
assert F(5,4)*F(32,40)==1 and F(5,4)*F(1,40)==F(1,32)
def required(weight):
    for n in range(1,1000):
        if F(63,64)*weight*F(23,24)**(8*n)>F(1,4)**n:
            return n
    raise ArithmeticError
for power in (1,3,6,12):
    print('Inner weight at least 10^(-%d), sufficient n = %d'%(power,required(F(1,10**power))))

def sinc(x):return np.sinc(x/np.pi)
def direct(y,r,n):
    return (1-(y*y).sum(1)/r**2)*np.prod(sinc(y*(4/r))**(2*n),axis=1)
def recipes(y,r,n,grid=None):
    v=y*(4/r)
    h=sinc(v)
    if grid is not None:h=h/sinc(v/grid)
    w=np.prod(h**(2*n),axis=1)
    for j in range(4):
        g=h**(2*n)
        g[:,j]=h[:,j]**(2*n-2)
        w+=(np.cos(2*v[:,j])-1)*g.prod(axis=1)/32
    return w

rng=np.random.default_rng(204)
count=0
for r in (1/16,1/3,1,3):
    # Broad tails, edge, interior, origin and exact axes.
    y=r*np.vstack([rng.normal(0,k,(512,4)) for k in (1/32,.3,4,128)]
                  +[np.eye(4),np.eye(4)*np.pi/4,np.zeros((1,4))])
    d=np.linalg.norm(y,axis=1)
    for n in (1,2,3,7,14):
        v=direct(y,r,n)
        assert np.max(abs(v-recipes(y,r,n)))<2e-14
        assert np.all(v[d>=r]<=1e-16)
        assert np.all(v>=-4.**(-n)-1e-15) and np.max(v)<=1
        assert np.all(v[d<r/8]>=(63/64)*(23/24)**(8*n))
        for b in (14,20):
            err=abs(recipes(y,r,n,2**b)-v)
            allowance=(5/4)*2*n*(4/r)/2**b*np.sum(abs(y),axis=1)
            assert np.all(err<=allowance+1e-13)
        count+=len(y)
print('Sign, correction identity and outer bound at',count,'frequency settings.')
print('Midpoint bounds checked twice per setting.')

# Explicit alias. An atom at offset k*pi/grid-step-factor can have
# all midpoint phases aligned. Exact midpoint characteristic via enumeration.
b=6
m=2**b
v=m*np.pi
grid=np.mean(np.cos(v*((2*np.arange(m)+1)/m-1)))
assert abs(grid+1)<1e-12
assert (1-(v/4)**2)*sinc(v)**4<=0
print('Off-window alias without energy control, grid fourth power %.6f'%grid**4)

# Three atoms at rest. A synthetic decision statistic, no particle data.
p=np.array([[0,0,0,0],[1,0,0,0],[1.5,0,0,0.]])
q=p[2]
r=.2
n=2
b=18
N=40000
weights=np.array([.35,.55,.1])
M=1
assert weights@p[:,0]<=M
actual=weights@direct(p-q,r,n)
discrete=weights@recipes(p-q,r,n,2**b)
bias=1.25*2*n*(4/r)/2**b*(4*M+np.sum(abs(q)))
allowance=5*sqrt(log(20)/(2*N))
assert abs(actual-discrete)<=bias and actual>2*(bias+allowance)
print('Synthetic strict witness %.8f, grid %.8f'%(actual,discrete))
print('At N=%d and %d bits, bias <= %.8f and one-sided sampling allowance %.8f'%(N,b,bias,allowance))
blind=np.array([.35,.55,0.])
assert blind@direct(p-q,r,n)<=0
print('Same frequencies but zero coupling to the target gives no positive witness.')
