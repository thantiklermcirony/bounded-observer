"""Four observed rows, no fitted speed. Generated controls only."""
from math import sqrt,exp
from fractions import Fraction as F
import numpy as np
from scipy.stats import binom

def run(U,L,flip=False):
    """First two recorded amplitude rows from independent finite operators."""
    past={0:np.eye(2,dtype=complex)}
    observed=[]
    for tick in range(1,2*L+5):
        nxt={}
        sink=L+(tick+1)//2
        for x,col in past.items():
            v=U@col
            if flip and tick==2:v[1]*=-1
            for j,delta in enumerate((1,-1)):
                if x+delta>=sink:
                    assert j==0
                    observed.append(v[j])
                else:nxt.setdefault(x+delta,np.zeros((2,2),complex))[j]=v[j]
        past=nxt
    assert len(observed)==2
    Y=np.array(observed)
    assert np.max(abs(Y.conj().T@Y+sum(b.conj().T@b for b in past.values())-np.eye(2)))<1.e-11
    return Y

def unitary(rng):
    Z=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
    return np.linalg.qr(Z)[0]

def obs(Y,eff):
    # Columns in each basis are the plus and minus launches.
    bases=[np.array([[1,1],[1,-1]])/sqrt(2),np.array([[1,1],[1j,-1j]])/sqrt(2),np.eye(2)]
    numer=[]
    for i,B in enumerate(bases):
        clicks=abs(Y@B)**2*eff[:,i,None]
        numer.append(clicks[:,0]/clicks.sum(axis=1))
    return np.array(numer).T

def overlap(table):
    x,y=2*table-1
    return np.clip((1+x@y)/2,0.,1.)

def closed(c,L,flip=False):
    m=2*L-1-2*int(flip)
    return m*m*(1-c*c)/(m*m*(1-c*c)+c*c)

def residual(d,e):
    return 9*e*(1-d)-25*d*(1-e)

def interval(d,e,b=.025):
    return residual(min(1,d+b),max(0,e-b)),residual(max(0,d-b),min(1,e+b))

def exact_test():
    # At c^2=9/10 the two candidate patterns are rational.
    for m in (1,3,5):
        d=F(m*m,m*m+9)
        e=F((m+2)**2,(m+2)**2+9)
        assert m*m*e*(1-d)==(m+2)**2*d*(1-e)
    assert residual(F(1,2),F(25,34))==0
    assert residual(F(1,10),F(1,2))==F(14,5)
    assert interval(F(1,10),F(1,2),F(1,20))[0]>0
    assert 12*F(7,1000)**2 < F(243,10000)**2
    assert F(243,10000)+6*F(7,1000)**2<F(1,40)

def main():
    exact_test()
    rng=np.random.default_rng(9262)
    for j in range(256):
        c=rng.uniform(.18,.993)
        s=sqrt(1-c*c)
        U=np.array([[c,s],[s,-c]])*np.exp(1j*rng.uniform(0,6.3,(1,2)))*np.exp(1j*rng.uniform(0,6.3,(2,1)))
        for changed in (False,True):
            est=[]
            for L in (2,3):
                Y=run(U,L,changed)
                # One unknown input rotation shared between the two times.
                data=obs(Y@unitary(rng),10.**rng.uniform(-6,0,(2,3)))
                measured=overlap(data)
                assert abs(measured-closed(c,L,changed))<1e-12
                est.append(measured)
            if not changed:assert abs(residual(*est))<1e-11
            else:assert residual(*est)>0
    print('256 complex coins, 2 phase histories, 2 depths, randomized bases and per-bin gains passed.')
    c=3/sqrt(10)
    U=np.array([[3.,1.],[1.,-3.]])/sqrt(10)
    N=120000
    cap=10000000
    print('Generated ideal controls. D2, D3, residual, verdict interval at exact means.')
    for changed in (False,True):
        ds=[]
        rates=[]
        for L in (2,3):
            Y=run(U,L,changed)
            q=obs(Y,np.ones((2,3)))
            ds.append(overlap(q))
            rates.extend(.5*np.sum(abs(Y)**2,axis=1))
        print('flip',changed,' '.join('%.9f'%t for t in (*ds,residual(*ds),*interval(*ds))))
        print('  ideal average click probabilities by group',*(f'{t:.6f}' for t in rates))
        print('  expected trials at unit efficiency, separate groups',round(3*N*sum(1/t for t in rates)))
        worst=min(rates)
        assert binom.cdf(N-1,cap,worst)<1e-7
    print('Conditional sign bias budget 0.001, sampling half-width 0.006.')
    print('Union bound for wrong rejection with a valid null %.9f'%(24*exp(-2*N*.006**2)))
    print('Minimum residual under doubled overlap margins %.6f'%interval(.1,.5,.05)[0])
    assert 24*exp(-2*N*.006**2)<.00425
if __name__=='__main__':main()