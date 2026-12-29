"""R398. Exact moment checks, spectral realizations and interval witness."""
from math import factorial, pi, sin, sqrt, exp, log, sinh
from fractions import Fraction as F
from functools import reduce
from operator import mul
from itertools import product
import cmath
import numpy as np
from scipy.integrate import quad


def prod(items):
    return reduce(mul,items,1)


def coeff(L,m):
    a=[1]
    for _ in range(m):
        b=[0]*(len(a)+L-1)
        for i,x in enumerate(a):
            for j in range(L):
                b[i+j]+=x
        a=b
    return a


def check_moments(nodes,weights,L,m):
    assert sum(weights)==1 and min(weights)>0
    for k in range(m):
        moments=[sum(w*x**k for x,w in zip(nodes,weights) if x%L==j) for j in range(L)]
        assert len(set(moments))==1


def clock(L,m):
    a=coeff(L,m)
    M=m*(L-1)
    assert len(a)==M+1 and a[0]==a[-1]==1 and sum(a)==L**m
    prob=[F(x,L**m) for x in a]
    check_moments(range(M+1),prob,L,m)
    # Weighted orthogonal polynomials via a full reorthogonalization.
    s=np.arange(M+1)
    cols=[np.sqrt(np.array(prob,dtype=float))]
    for j in range(M):
        v=s*cols[-1]
        for _ in [1,2]:
            for c in cols:
                v-=np.dot(v,c)*c
        cols.append(v/np.linalg.norm(v))
    q=np.array(cols)
    near=np.testing.assert_allclose
    near(q@q.T,np.eye(M+1),atol=1.e-10)
    h=q@np.diag(2*pi*s/L)@q.T
    near(np.triu(h,2),0.,atol=2.e-10)
    assert min(np.diag(h,1))>1.e-8
    e,b=np.linalg.eigh(h)
    near(e,2*pi*s/L,atol=1.e-9)
    near(abs(b[0])**2,np.array(prob,dtype=float),atol=1.e-10)
    for k in range(1,L+1):
        state=(b*np.exp(-1j*k*e))@b[0]
        if k<L:
            near(state[:m],0.,atol=1.e-9)
        else:
            near(state,np.eye(M+1)[0],atol=1.e-9)
    for beta in [.1,.5,1.2]:
        D=beta*h[0,0]+log(np.exp(-beta*e).sum())
        target=log(sinh((M+1)*pi*beta/L)/sinh(pi*beta/L))
        near(D,target,atol=1.e-8)
    return h


def witness(L,m):
    # Expand 1/D(t) at each repeated pole. Coefficients are computed
    # in powers of u=t+z, retaining only degrees below m.
    M=m*(L-1)
    z=[cmath.exp(1j*(2*pi*j/L-pi)) for j in range(1,L)]
    terms=[]
    for i,r in enumerate(z):
        a=[1.]
        for j,t in enumerate(z):
            if i==j:continue
            coeff=[(t-r)**(-k-1)*(-1)**k for k in range(m)]
            for _ in range(m):
                a=np.convolve(a,coeff)[:m]
        for k,c in enumerate(a):
            terms.append((c,r,m-k))
    def expansion(s):
        return sin(pi*s)*sum(c*z0**(s-h)*prod(j-s for j in range(1,h))/factorial(h-1)
                            for c,z0,h in terms)
    for s in range(M+1):
        assert abs(expansion(s))<1.e-7
    for x in [.13,.51,1.42,2.18,3.49,5.05,7.19,M-.27]:
        if x>=M:continue
        # Substitute t->1/t for the upper tail of the integral.
        def fun(t):
            return (t**(x-1)+t**(M-x-1))/sum(t**n for n in range(L))**m
        val=quad(fun,0.,1.,epsabs=2.e-10,epsrel=2.e-10,limit=250)[0]*sin(pi*x)**2/pi
        assert val>0 and abs(val-expansion(x))<1.e-7


def high(L,m,eps,R):
    # Conditional distributions for each residue, exact rational arithmetic.
    mu=L-1+eps
    rows=[]
    for j in range(L):
        prob=(mu-j)/R
        rows.append({j:1-prob,j+R:prob})
    shifts=[0,R]
    for r in range(2,m):
        vals=[sum(w*x**r for x,w in row.items()) for row in rows]
        target=max(vals)+1
        step=2*shifts[-1]
        while True:
            proposed=[]
            for j,row in enumerate(rows):
                y=j+step
                w=(target-vals[j])/prod(y-x for x in row)
                new={x:p-w*prod(F(y-z,x-z) for z in row if z!=x) for x,p in row.items()}
                new[y]=w
                proposed.append(new)
            if all(min(row.values())>0 for row in proposed):break
            step*=2
        rows=proposed
        shifts.append(step)
    dist={x:w/L for row in rows for x,w in row.items()}
    check_moments(list(dist),list(dist.values()),L,m)
    assert len(dist)==L*m and sum(x*w for x,w in dist.items())==mu
    g=.4
    cost=g*float(mu)+log(sum(exp(-g*x) for x in dist))
    floor=log(sum(exp(g*j) for j in range(L)))
    assert abs(cost-floor-g*float(eps)-log(sum(exp(-g*s) for s in shifts)))<1.e-10
    assert cost>floor
    return max(dist),cost-floor


if __name__=="__main__":
    print("L  m    nodes  width*T/pi     initial edge*T")
    for L,m in product([2,3,4,5,7,11],[1,2,3,4,6]):
        h=clock(L,m)
        if (L,m) in [(2,1),(3,1),(3,2),(3,3),(5,2),(5,4),(7,3),(11,6)]:
            print("%2d %2d    %3d   %10.6f   %12.7f"%(L,m,len(h),2*m*(L-1)/L,h[0,1]))
    for L,m in product([2,3,4,5],[1,2,3,4]):
        witness(L,m)
    print("30 exact distributions and numerical chains, 16 integral identities checked.")
    print("Uniformly spaced nodes L=3 m=3, relative masses",coeff(3,3))
    print("L m    mean increment   highest index   excess over infimum at g=.4")
    for L,m in product([2,3,5,7],[2,3,4,5]):
        for k in (1,10,100):
            hi,gap=high(L,m,F(1,10*k),10*L*k)
            if L==3 and m in [2,4]:
                print("%d %d       %.4f        %9d       %.8f"%(L,m,.1/k,hi,gap))
    print("48 high-energy constructions verified with exact conditional moments.")
