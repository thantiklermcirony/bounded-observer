"""R292. The sharp comparison from labeled calibrations and a fixed-count test."""
from fractions import Fraction as F
from math import comb
import numpy as np
from recover import unitary

def bounds(U,V,n,d,t):
    def table(A):
        return (abs(A.reshape(n,d,n,d))**2).sum(axis=(1,3)).T/(n*d)
    p=table(U)
    q=table(V)
    r=table(V@U)[np.arange(n),t]
    cap=np.minimum(p,q[:,t].T).sum(axis=1)
    assert np.all(n*r<=1-(1-n*cap)**2+1.e-10)
    s=cap.sum()
    assert r.sum()<=2*s-s*s+1.e-10
    return s,r.sum()

def threshold(n,a,b):
    # Smallest integer cutoff with null upper tail <= .001
    total=0
    w=b**n
    term=a**n
    for j in range(n,0,-1):
        total+=term
        if 1000*total>w:
            return j+1,F(total-term,w)
        term,rem=divmod(term*j*(b-a),a*(n-j+1))
        assert rem==0
    return 1,F(total,w)

def first_count(a,b):
    for n in range(1,3000):
        k,size=threshold(n,a,b)
        power=F(sum(comb(n,j)*3**j for j in range(k,n+1)),4**n)
        if power>=F(19,20):return n,k,size,power
    raise ValueError

if __name__=='__main__':
    rng=np.random.default_rng(292)
    for n in (2,3,5,8,12):
        for d in (1,2,4):
            for _ in range(12):
                bounds(unitary(n*d,rng),unitary(n*d,rng),n,d,rng.permutation(n))
    for s in np.linspace(0,1,101):
        a,b=np.sqrt([s/2,1-s/2])
        R=np.array([[b,-a],[a,b]])
        x,y=bounds(R,R,2,1,[1,0])
        assert abs(s-x)<1.e-12 and abs(y-(2*s-s*s))<1.e-12
    print('180 coherent tests and 101 sharp two-label examples passed.')
    for a,b in [(2,3),(203,300)]:
        n,k,z,w=first_count(a,b)
        assert z<=F(1,1000)
        print('Null',F(a,b),'n',n,'k',k,'size %.10f, power %.10f'%(float(z),float(w)))
