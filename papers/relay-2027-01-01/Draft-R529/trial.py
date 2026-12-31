"""Prospective pre-specified offset tests. No measured data."""
from math import log,ceil,exp,sqrt
from fractions import Fraction
from scipy.stats import binom
import numpy as np

def schedule(n):
    N=2**n
    delta=Fraction(4,5*(N-1))
    assert 2*(Fraction(98,100)**4)-1>Fraction(4,5)
    tau=Fraction(1)
    rows=[]
    while True:
        m=ceil(7*tau/delta)
        rows.append((m,tau))
        if 4*tau<=delta:break
        tau/=2
    M=sum(m for m,t in rows)
    res=[]
    for m,t in rows:
        k=ceil(8*log(40*M)/float(t))
        assert k*t>=8*log(40*M)
        # Check the exact binomial cutoff by squaring integer deviations.
        assert 4*(2*(k//2)-k)**2<t*k*k
        a=k//2
        b=k
        while a+1<b:
            mid=(a+b)//2
            if 4*(2*mid-k)**2>=t*k*k:
                b=mid
            else:a=mid
        assert b>k/2 and 4*(2*(b-1)-k)**2<t*k*k
        powercost=2*binom.sf(b-1,k,.5)
        assert powercost<=.05/M+1e-9
        res.append((m,k,b,powercost))
    size=max(.99**460, exp(-7*.75*(1-1/(40*M))))
    power=exp(sum(m*np.log1p(-loss) for m,k,b,loss in res))
    assert size<=.01 and power>.95
    return res,sum(m*k for m,k,b,p in res)+460,size,power

def direct(n):
    # Pairwise estimator: upper tail under smaller dimensions by Hoeffding.
    delta=.8/(2**n-1)
    pairs=ceil(8*log(100)/delta**2)
    assert exp(-pairs*delta**2/8)<=.01
    return 460+2*pairs
def tests():
    print('Masks  n    batches  shifted rounds + 460   paired alternative     size cap   ideal power')
    for n in [1,2,3,4,5,6,8,10,12,16,20]:
        rows,total,size,power=schedule(n)
        print(f'{2**n:7d} {n:2d} {sum(m for m,k,b,l in rows):10d} {total:18d} {direct(n):21d} {size:.7f}  {power:.7f}')
        if n==3:
            print('n=3, first run 460 zero-offset trials. Then independent batches')
            for j,(m,k,b,p) in enumerate(rows):
                print(f' j={j} batches={m}, attempts={k} each, reject low rank only if plus counts {k-b+1}..{b-1} in every batch')
    # Distribution-free detection bound for unbalanced responses
    rng=np.random.default_rng(52947)
    for n in [2,3,4,5,6]:
        N=2**n
        delta=.8/(N-1)
        rows=schedule(n)[0]
        for _ in range(400):
            x=rng.dirichlet(np.ones(N-1)*rng.choice([.05,.2,1.,6.]))*.8
            rate=sum(m*(x>=2**-j).mean() for j,(m,k,b,l) in enumerate(rows))
            assert rate>=.75*7-1e-9
    print('2000 offset-power profiles checked at the detection threshold.')
    # Check deterministic designs violating independence.
    n=4
    w=np.arange(16)
    table=np.array([[(-1)**int(a&b).bit_count() for a in w] for b in w])
    uniform=table.mean(axis=0)
    shared=np.mean(table*table,axis=0)
    distinct=(table.sum(axis=0)**2-16)/(16*15)
    assert (np.isclose(np.mean(uniform**2),1/16) and np.isclose(shared.mean(),1)
            and abs(distinct.mean())<1e-14)
    print('Pair-estimator controls on identical uniform marginals: independent 1/16, copied 1, forced distinct 0.')

if __name__=='__main__':tests()
