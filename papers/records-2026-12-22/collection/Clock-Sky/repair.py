"""Two clocks, six classical copies, two repaired records. No postselection."""
import numpy as np
from itertools import product
from math import pi
# Only the occupied amplitudes are needed. A gate is reversible on the full ten bits.
def reversible(x,c,t):
    return tuple(b^(int(c(x)) if j==t else 0) for j,b in enumerate(x))
def gate(c,t):return lambda x:reversible(x,c,t)
inputs=list(product([0,1],repeat=10))
def check(g):
    assert all(g(g(x))==x for x in inputs)
copies=[gate(lambda x,j=j:x[j],2+3*j+k) for j in range(2) for k in range(3)]
reads=[gate(lambda x,j=j:sum(x[2+3*j:5+3*j])>=2,8+j) for j in range(2)]
errors=[gate(lambda x:1,t) for t in range(2,8)]
for g in copies+reads+errors:check(g)
for d in (0.,-.5*pi,-pi):
    # Product input after a controlled phase, local phase cancellation and a Hadamard on B.
    amp={(a,b):(1+(-1)**b*np.exp(-1j*a*d))/(2*np.sqrt(2)) for a,b in product([0,1],repeat=2)}
    assert abs(sum(abs(z)**2 for z in amp.values())-1)<1.e-12
    enc={}
    for ab in amp:
        x=ab+(0,)*8
        for g in copies:x=g(x)
        enc[ab]=x
    success=0
    for i,j in product(range(4),repeat=2):
        read={}
        for ab,x in enc.items():
            if i:x=errors[i-1](x)
            if j:x=errors[j+2](x)
            for g in reads:x=g(x)
            assert x[8:]==ab
            read[x]=amp[ab]
        p=sum(abs(z)**2 for x,z in read.items() if x[8]==x[9])
        assert abs(p-(1+np.sin(d/2)**2)/2)<1.e-12
        success+=1
    print('joint/pi %.2f errors per block 0 or 1: %d patterns; final equal probability %.7f'%(d/pi,success,p))
# Two bad copies deliberately defeat the first majority test.
for ab,x in enc.items():
    x=errors[0](errors[1](x))
    for g in reads:x=g(x)
    assert x[8]!=ab[0] and x[9]==ab[1]
print('two flips in one block defeat the first record on all four inputs')
# Fixed hardware: the two laws and first responses coincide for every programmed gate.
def F(x):return 2*np.sqrt(x/3)
def slope(x):return 1/np.sqrt(3*x)
def added(x,b,h,k):return k*(x-b)**2*(x-b-h)**2
def deriv(x,b,h,k):return 2*k*(x-b)*(x-b-h)*(2*(x-b)-h)
tested=0
for v in np.linspace(1,2,1001):
    b=(1+v)/v**2
    q=(35/16)*pi*64*((v-1)*(2-v))**3
    h=(np.sqrt(b)+np.sqrt(3)*q/2)**2-b
    k=1e-8
    for x in [b,b+h]:
        assert abs(added(x,b,h,k))<1e-23 and abs(deriv(x,b,h,k))<1e-19
        assert slope(x)>0
        tested+=1
    # At a double load, even a perfectly prepared reader can now distinguish the theories.
    assert abs(added(b+2*h,b,h,k)-4*k*h**4)<1e-12
print('matching branch values and first derivatives',tested)
print('midpoint extra simultaneous phase rate %.8f'%(4*k*((np.sqrt(1.5)+np.sqrt(3)*(35/16)*pi/2)**2-1.5)**4))
# Independent repeating preparations; no free resets claimed. Exact binomial tails.
from math import comb
from fractions import Fraction as F
def best(lo,hi):
    # threshold rule: choose additive-load alternative with nonzero phase if successes >= k
    for n in range(1,401):
        a=b=F(0)
        for k in range(n+1):
            if 100*(1-a)<=1 and 100*b<=1:
                return n,k,float(1-a),float(b)
            a+=comb(n,k)*lo**k*(1-lo)**(n-k)
            b+=comb(n,k)*hi**k*(1-hi)**(n-k)
    raise ValueError('no test found')
for tol in (F(0),F(1,50)):
    n,k,e1,e2=best(F(1,2)+tol,F(3,4)-tol)
    print('offset %.2f independent preparations %d threshold %d null error %.7f signal error %.7f'%(tol,n,k,e1,e2))
# Fixed A=1 avoids postselection. The following outward bounds are taken from material.txt.
for phase in [-.94405536,.38146981]:
    v=np.array([1.,np.exp(-1j*phase)])/np.sqrt(2.)
    plus=np.array([1.,1j])/np.sqrt(2.)
    prob=abs(np.vdot(plus,v))**2
    assert abs(prob-(1-np.sin(phase))/2)<1.e-12
    for i in range(4):
        ps=0.
        for bit in [0,1]:
            x=enc[1,bit]
            if i:x=errors[2+i](x)
            x=reads[1](x)
            if x[9]==0:ps+=prob if bit==0 else 1-prob
        assert abs(ps-prob)<1.e-12
    print('corrected plus frequency prediction %.8f'%prob)
n,k,a,b=best(F(334,1000),F(884,1000))
print('spectator one with allowance: preparations %d threshold %d errors %.8f %.8f'%(n,k,a,b))
