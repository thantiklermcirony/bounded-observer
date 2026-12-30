"""Finite detuned pointer. Exact count, error budget, and matrix control."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
import numpy as np
from cauchy import Z, stop, moments
from triangle import raw

A=(0,1,4,10,12,17)
B=(0,1,8,11,13,17)
candidates=(A,B,tuple(17-x for x in A),tuple(17-x for x in B))


def gap_table(e):
    return Counter(x+y-2*z for x,y,z in product(e,repeat=3))


def population(gap,lam,detune):
    return sum(F(c,216)*lam**2/(2*(lam**2+(x-detune)**2)) for x,c in gap.items())


def error_budget():
    lam=F(1,100)
    t=1000
    shift=F(1,1000)
    eps=F(1,50000)
    minres=F(95,100)**3/F(108)*lam**2/(lam**2+shift**2)*(1-1/(lam*t))/2-eps
    maxoff=lam**2/(lam**2+(1-shift)**2)*(1+1/(lam*t))/2+eps
    print('Acceptance lower bound with resonance %.9f. Upper bound without %.9f.' %
          (minres,maxoff))
    assert minres>F(35,10000) and maxoff<F(76,1000000)
    n=3500
    def cdf(p):
        return sum(comb(n,k)*p**k*(1-p)**(n-k) for k in range(4))
    miss=cdf(F(35,10000))
    false=1-cdf(F(76,1000000))
    print('3500 trials per setting. Threshold 4. Miss %.10f, false %.10f, union %.10f.' %
          (miss,false,2*max(miss,false)))
    assert 2*max(miss,false)<F(1,200)
    observed=set()
    for name,e in zip(('A','B','17-A','17-B'),candidates):
        q=gap_table(e)
        counts=tuple(q[r] for r in (29,33))
        observed.add(counts)
        print(name,counts,'ideal long-wait acceptances %.9f %.9f' %
              tuple(population(q,lam,r) for r in (29,33)))
        assert sum(q.values())==216
    assert observed==set(product([0,2],repeat=2))


def check_oracle():
    count=0
    for e in [(0,2),(0,1,3),(0,1,2,3)]:
        q=gap_table(e)
        def sensor(lam):
            # Infinite-average pointer Z and X. Rational arithmetic.
            a=b=F(0)
            for d,weight in q.items():
                w=F(weight,len(e)**3)
                a += w*F(d*d,d*d+lam*lam)
                b += w*F(d*lam,d*d+lam*lam)
            return Z(1-a,-b)
        rates,f,c=stop(sensor)
        assert len(rates)==len(q)
        predicted=moments(rates,f,c,10)
        assert predicted==[F(raw(q,k),len(e)**3) for k in range(11)]
        count+=1
    print('Exact pointer to Cauchy inversion for',count,'input lists.')


def unknown_rate():
    # Exact finite stops. The test harness knows the trigger rate; the decoder does not.
    for e in [(0,2),(0,1,3),(0,1,2,3)]:
        q=gap_table(e)
        def sensor(width):
            # Choose a rational 3-4-5 triangle only for test arithmetic.
            lam,r=F(3*width,5),F(4*width,5)
            h=sum(F(weight,len(e)**3)/(r*r+lam*lam+d*d) for d,weight in q.items())
            x=sum(F(weight,len(e)**3)*lam*d/(r*r+lam*lam+d*d) for d,weight in q.items())
            y,z=-lam*r*h,1-lam*lam*h
            # Inversion sees only x,y,z and the known drive.
            rate=-lam*y/(1-z)
            assert rate==r and lam**2+rate**2==width**2
            return Z((lam**2+rate**2)*(1-z)/lam**2,-width*x/lam)
        rates,f,c=stop(sensor)
        assert len(rates)==len(q)
        assert moments(rates,f,c,10)==[F(raw(q,k),len(e)**3) for k in range(11)]
    print('Unknown exponential rate recovered and three full inversions passed.')


def physical_check():
    # Independent diagonalization of a two-level sector and finite wait evolution.
    rng=np.random.default_rng(420)
    X=np.array([[0,1],[1,0]])
    Zm=np.diag([1,-1])
    for _ in range(300):
        d,lam=rng.uniform(-12,12),rng.uniform(.05,4)
        t=rng.uniform(.1,20)
        K=(d*Zm+lam*X)/2
        u,v=np.linalg.eigh(K)
        rho=v@np.diag(v[0,:]**2)@v.T
        z,x=[np.trace(rho@op) for op in [Zm,X]]
        assert abs(1-z-1j*x-lam/(lam+1j*d))<1.e-12
        rate=rng.uniform(.2,3)
        diff=u[:,None]-u[None,:]
        avg=v@((v[0,:,None]*v[0,None,:])*(rate/(rate+1j*diff)))@v.T
        ax,ay,az=[np.trace(avg@op).real for op in [X,np.array([[0,-1j],[1j,0]]),Zm]]
        assert abs(rate+lam*ay/(1-az))<1.e-8
        den=rate**2+lam**2+d**2
        assert np.allclose([ax,ay,1-az],np.array([lam*d,-lam*rate,lam*lam])/den)
        psi=v@(np.exp(-1j*u*t)*v[0])
        om=np.hypot(d,lam)
        assert abs(abs(psi[1])**2-(lam/om*np.sin(om*t/2))**2)<1.e-12
    print('300 direct two-level diagonalizations and finite time controls passed.')


if __name__=='__main__':
    error_budget()
    check_oracle()
    unknown_rate()
    physical_check()
