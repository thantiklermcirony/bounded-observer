"""Controls for Network.md. Exact identities, separate from the general proof."""
import numpy as np
from math import comb, pi
from fractions import Fraction as F
from itertools import product
from pressure import Model
rng=np.random.default_rng(58406)
dag=lambda x:x.conj().T
def near(x,y,tol=2e-10):
    assert np.max(np.abs(np.asarray(x)-y))<tol
def traces():
    # The pole coefficient from a positively oriented numerical circle.
    # The last site creates a coincident double pole, whose residue must vanish.
    models=[[(3,2,.2,.7),(6,1,.35,1.3),(4,1,.5,1.2),(2,3,.5,2.)],
            [(4,3,.47,.4),(6,2,.31,2.),(3,4,.36,.7),(2,6,.44,1.3)]]
    for data in models:
        b=max(d*l for d,l,a,w in data if d>2)
        pole=2j*pi/b
        circle=.021*np.exp(2j*pi*np.arange(512)/512)
        z=pole+circle
        rhs=np.zeros_like(z)
        target=0j
        for d,l,a,w in data:
            p=np.exp(-l*z)
            piece=(1+a)*w
            if d>2:
                piece+=w*a*(1-(1+p**(d-1))/sum(p**i for i in range(d)))
                if d*l==b:target-=1j*w*a*np.tan(pi/d)/d
            rhs+=l*p/(1+p)**2*piece
        test=np.mean(circle*rhs)
        near(test,target)
        assert target.imag<0
        print('Pole budget',b,'summed imaginary residue %.10f'%test.imag)
    # Equal-bias exact factor checks at primitive roots by integer polynomial remainders.
    checked=0
    for n in range(2,35):
        for d in range(2,12):
            a=[comb(n-1,k) for k in range(n)]
            while len(a)>=d:
                q=a[-1]
                for j in range(d):a[-j-1]-=q
                a.pop()
            assert (not any(a))==(d==2)
            checked+=1
    print('Exact equal-bias polynomial remainders',checked)

def singles():
    up=np.array([[0,0],[1,0]])
    def op(j,n):
        return np.kron(np.eye(2**j),np.kron(up,np.eye(2**(n-1-j))))
    for n in range(1,7):
        generators=np.array([op(i,n) for i in range(n)])
        for _ in range(12):
            c=rng.normal(size=n)+1j*rng.normal(size=n)
            c/=np.linalg.norm(c)
            S=np.einsum('i,ijk->jk',c,generators)
            near(np.trace(dag(S)@S).real/2**n,.5)
            near(np.linalg.norm((S@S)[:,0])**2,2*(1-sum(abs(c)**4)))
            if n>=3:
                R=S+(.2+.3j)*generators[0]@generators[1]@dag(generators[2])
                near(R[:,0],S[:,0])
                near(np.trace(dag(R)@R).real/2**n,.5+.13/8)
    print('Singleton and longer-string norm controls',6*12)

def aggregate():
    count=0
    for n in range(2,9):
        labels=np.array([x.bit_count() for x in range(2**n)])
        for m in (2,3):
            for r in (.24,.5,.9):
                q=r/(1+r)
                # Nonlocal arbitrary sectors within passive intervals.
                diag=np.zeros(2**n)
                W=[]
                means=[]
                for j in range(n+1):
                    sites=np.flatnonzero(labels==j)
                    k=len(sites)
                    e=m*j-rng.uniform(0,1,k)
                    Q=np.linalg.qr(rng.normal(size=(k,k)))[0]
                    diag[sites]=Q**2@e
                    means.append(np.mean(e))
                    W.append(float(np.ptp(e)))
                E=np.array(means)
                W=np.array(W)
                weights=np.array([comb(n-1,k)*q**k*(1-q)**(n-1-k) for k in range(n)])
                c=[]
                for j in range(n):
                    i=np.flatnonzero((np.arange(2**n)&(1<<j))==0)
                    c.append(np.dot((diag[i+(1<<j)]-diag[i]),r**labels[i]/(1+r)**(n-1)))
                near(np.mean(c),weights@np.diff(E))
                near(max(weights),sum(abs(np.diff(np.r_[0,weights,0])))/2)
                assert np.mean(c)+1.e-11>=(m-1)*max(W)+weights@W[1:]-max(weights)*max(W)
                count+=1
    print('Averaged-cost identity and sharpened width inequality',count)
    for n in (4,16,64,256,1024):
        den=3**(n-1)
        w=[F(comb(n-1,k)*2**(n-1-k),den) for k in range(n)]
        assert sum(w)==1
        assert sum(abs(x-y) for x,y in zip([0]+w,w+[0]))==2*max(w)
        print('q=1/3, n=%d, exact shifted-binomial TV %.9f'%(n,float(max(w))))

def pair():
    for m in (2,4):
        P=Model(.5,2,m)
        e,p,C,y,a=P.efficient(1.)
        H=P.matrix(y,a)
        R=H[[0,2,1,3]][:,[0,2,1,3]]
        near(R,P.matrix(y,1-a))
        other=p*e-R[2,2]
        near(1-other,(1-2*a)*y)
        near(C,H[2,2])
        near(P.matrix(y,.5),P.matrix(y,.5)[[0,2,1,3]][:,[0,2,1,3]])
        print('m=%d, optimum a %.8f, other tilt %.8f, return shortfall %.8f'%(m,a,1-a,1-other))
if __name__=='__main__':
    traces()
    singles()
    aggregate()
    pair()
