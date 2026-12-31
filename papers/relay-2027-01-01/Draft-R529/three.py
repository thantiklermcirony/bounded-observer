"""Exact and synthetic R529 combined examples. No observation files required."""
from itertools import product
from math import log2, sqrt
from fractions import Fraction as F
from scipy.stats import binom
import numpy as np
from offset import chi
from unknown import power, s, tests
import math

def algebra():
    for N in (2,4,8):
        W=chi(N)
        passed=0
        for table in product([-1,1],repeat=N):
            ax=np.array(table)
            test=all(ax[s^t]==ax[s]*ax[t]*ax[0] for s,t in product(range(N),repeat=2))
            if test:
                assert np.count_nonzero(W@ax)==1
                assert np.max(np.abs(W@ax))==N
                passed+=1
        assert passed==2*N
        print(f'{N} masks: {passed} affine reference tables among {2**N}')
        # No separate consistency test. Affine sign changes cancel in the observed response.
        for offa,offb in product([1,-1],repeat=2):
            for x in range(N):
                A,B,C=(offa*W[x],offb*W[x],offa*offb*W[x])
                f=np.array([sum(A[s^t^u]*B[s]*C[t] for s,t in product(range(N),repeat=2))
                            for u in range(N)]) / (N*N)
                assert np.array_equal(f,W[x])
    # Explicit Bell sector, real trine with matching transpose differences.
    root=sqrt(3)
    trine=[np.array([[math.cos(t),math.sin(t)],[math.sin(t),-math.cos(t)]])
           for t in (0,2*math.pi/3,4*math.pi/3)]
    A=[(b-trine[(i+1)%3])/root for i,b in enumerate(trine)]
    branch=sum(np.trace(A[i].T@(trine[i]-trine[(i+1)%3]))/2 for i in range(3))
    assert abs(branch-3*root)<1e-12
    N=8
    W=chi(N)
    for y in range(1,2**N):
        idx=[i for i in range(N) if y&(1<<i)]
        p=np.zeros(N)
        p[idx]=np.arange(1,len(idx)+1)
        p/=p.sum()
        f=W@p
        recovered=W@f/N
        assert np.max(abs(recovered-p))<1e-12
        ranks=[2 if x else 1 for x in idx]
        assert sum(ranks)==2*len(idx)-(0 in idx)
        for i in range(N):
            score=p@np.where(W[i]>0,6,branch)
            b=p@(W[i]<0)
            assert abs(score-(6*(1-b)+3*root*b))<1e-12
        H=-sum(p[i]*math.log2(p[i]) for i in idx)
        sr=sum(-p[i]*math.log2(p[i]/d) for i,d in zip(idx,ranks))
        assert abs((H+sr+sr-H)-(2*H+2*(1-p[0])))<1e-12
    print('255 nonempty supports and 2040 mask scores. All dimensions and entropy costs checked.')

def response_power(pzero, require_all=False):
    """Fair reference, conditional loss pzero on branch zero and s/12 on one.
    Sum over K = number of branch-one attempts and J = branch-zero losses.
    The conditional branch-one loss count is Binomial(K, s/12).
    """
    n=600
    k=np.arange(n+1)[:,None]
    # Requiring row 1 would force J=0. Retain the probability of this event.
    j=np.arange(1 if require_all else n+1)[None,:]
    caps=[]
    for c,d,l in (tests if require_all else tests[1:]):
        u,v=math.log(1+l*c),math.log(1+l*d)
        penalty=0 if require_all else j*(u-math.log(1+l*(c-12)))
        cost=v-math.log(1+l*(d-12))
        available=(n-k)*u+k*v-penalty-math.log(100)-1.e-9
        # Match the strict threshold in judge.py.
        caps.append(np.ceil(available/cost)-1)
    cap=np.min(caps,axis=0)
    return np.sum(binom.pmf(k,n,.5)*binom.pmf(j,n-k,pzero)*binom.cdf(cap,k,s/12))

def thresholds():
    assert (2*F(96,100)**4-F(96,100)**2)/7>F(11,100)
    sizes=[binom.cdf(9,1000,.02),binom.cdf(1057,2000,.555)]
    assert max(sizes)<.01
    p0=binom.cdf(9,1000,.005)
    pu=binom.cdf(1057,2000,.5)
    pw=power(600)[1]
    assert abs(response_power(0.)-pw)<1e-12
    assert abs(response_power(0.,True)-pw)<1e-12
    robust=pu*response_power(.005)
    all_three=pu*response_power(.005,True)
    assert all_three <= (1-.005/2)**600 < robust
    print('Null error caps:',*(f'{x:.9f}' for x in [*sizes,.01]))
    print(f'Power, ideal {pu*pw:.9f}, additive error 0.005 only {p0*pu*pw:.9f}')
    print(f'Joint power, response branch-zero loss 0.005 only, rows 2 and 3 {robust:.9f}, all three {all_three:.9f}')
    print(f'Dimension lower bound {8*.96**4/(.96**2+.77):.8f}, decoder agreement {.96**4:.8f}')
    t=.96**4+.96-1
    print(f'Mass {t:.8f}, entropy on thinned common part >= {log2(t*t/.22125):.8f} bits')
if __name__=='__main__':
    algebra()
    thresholds()
