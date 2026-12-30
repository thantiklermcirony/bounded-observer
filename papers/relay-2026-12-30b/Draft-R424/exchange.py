"""Small finite tests, including an interacting comparison and exact counts."""
from math import log, exp, comb, sqrt, pi, sin
from fractions import Fraction as F
from itertools import combinations
import numpy as np
from supply import configurations, tiny_chain

def equilibrium(w,occ,prob,m,p):
    # Compare transmission-mode conditioning to direct Slater enumeration.
    L=m+1
    a=w[L:,:L]
    lam,v=np.linalg.eigh(a.conj().T@a)
    assert lam.min()>-1e-12 and lam.max()<1+1e-12
    c=p*(1-p)
    cols=occ.sum(axis=1)
    mass=(p**cols)*((1-p)**(2*m+1-cols))
    kr=occ[:,L:].sum(axis=1)
    mask=kr[None,:]>kr[:,None]
    mix=[]
    for j in range(L):
        pr=np.array([1.])
        for i,t in enumerate(lam):
            if i!=j:
                pr=np.convolve(pr,[c*t,1-2*c*t,c*t])
        mix.append(.5+(lam[j]*(1-p)-.5)*pr[len(pr)//2])
    for x in range(L):
        obs=(mass*occ[:,x])@(prob*mask).sum(axis=1)/p
        pred=(abs(v[x,:])**2)@mix
        assert abs(pred-obs)<5e-12
        assert 1-obs>=min(p,.5)-1e-11
    return L

def test_exchange(occ,prob,m,p,q):
    L=m+1
    left,right=occ[:,:L].sum(1),occ[:,L:].sum(1)
    mass=(p**left)*(1-p)**(L-left)*(q**right)*(1-q)**(m-right)
    k=right[None,:]-right[:,None]
    g=log(p*(1-q)/(q*(1-p)))
    joint=mass[:,None]*prob
    assert np.max(abs(joint-joint.T*np.exp(g*k)))<2e-11
    assert abs(np.sum(joint*k*g)-np.sum(joint*(np.log(mass[:,None])-np.log(mass[None,:]))))<1e-11
    u,v=joint[k>0].sum(),joint[k<0].sum()
    if min(u,v)>1e-13:
        assert np.sum(joint*k*g)>=(u-v)*log(u/v)-1e-11
    return 1

def pairing(n,p):
    return sum(min(comb(n,k),comb(n,k+1))*p**k*(1-p)**(n-k) for k in range(n+1))

def direct_pairs(n):
    used=set()
    for k in range(n):
        for src,dst in zip(combinations(range(1,n+1),k),combinations(range(1,n+1),k+1)):
            x,y=(0,)+src,dst
            assert x not in used and y not in used and len(x)==len(y)
            used.update((x,y))
    return len(used)//2

def main():
    nc=ne=0
    m=3
    for d in (-.125,0,.125,.875,1.,1.125):
        for t in (1.,5.,18.,51.):
            w=tiny_chain(m,d,t)
            occ,prob=configurations(w)
            for p in (.1,.25,.5,.75,.9):
                nc+=equilibrium(w,occ,prob,m,p)
                for q in (.25,.5,.75):
                    ne+=test_exchange(occ,prob,m,p,q)
    print(nc,'conditional transfer laws against direct seven-position enumeration')
    print(ne,'reversal, relative entropy and sign comparisons')
    for n in range(1,257):
        assert (1-pairing(n,F(1,2)))*2**n==comb(n,n//2)
        if n<=14:assert direct_pairs(n)==2**n-comb(n,n//2)
    g=1/sqrt(12)
    for d in (0,1):
        r=sqrt(g*g+d*d/4)
        assert abs((g/r*sin(r*pi/(2*g)))**2-(1-d))<1e-13
    print('256 integer pairing identities, 14 explicit pair lists, two resonant settings')
    for n in (8,32,128,512):
        print('n=%d failure at p=1/4 %.9g, p=1/2 %.9g'%(n,1-pairing(n,F(1,4)),1-pairing(n,F(1,2))))

if __name__=='__main__':
    main()
