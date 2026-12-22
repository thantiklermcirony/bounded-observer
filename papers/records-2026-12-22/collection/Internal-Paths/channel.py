"""One hidden use versus two shared uses. Common six-dimensional carrier."""
import numpy as np
from itertools import product
from math import sqrt
from scipy.stats import binom
from equilibrium import E,adj,K,Xclose

def direct(A):
    n=len(A)
    a=np.trace(A)/n
    b=np.trace(A@A)/n
    return 1-abs(2*a*a-b)**2 - abs(3*a*a-b)**2 + 4*abs(a)**2

def bell(A):
    return A.reshape(-1)/sqrt(len(A))

def joint(A):
    # Calculate the expectation of the Hermitian meter by acting on
    # two Choi kets. No coherent control of A is used.
    n=len(A)
    f=bell(E(n))
    F=K(f,f)
    T=F.reshape(n,n,n,n).transpose(0,3,2,1).reshape(-1)
    Xclose(np.vdot(F,T),1/n)
    v=bell(A)
    psi=K(v,v)
    P=np.outer(f,f.conj())
    def act(w):
        z=w.reshape(n*n,n*n)
        fw,tw=np.vdot(F,w),np.vdot(T,w)
        return (w+2*(P@z+z@P.T).ravel()-13*F*fw-2*n**2*T*tw+5*n*(F*tw+T*fw))
    k=sqrt(n*n-1)
    J=(n*T-F)/k
    Xclose(act(F),3*k*J)
    Xclose(act(J),3*k*F+(3-2*n*n)*J)
    t=np.vdot(psi,act(psi))
    Xclose(t,direct(A))
    return t.real

def averaged(A):
    # Exhaust all one-use matrix units under the uniform permutation.
    # An ordered distinct pair is uniform on indices i != j.
    n=len(A); u=np.diag(A)
    assert np.all(A==np.diag(u))
    C=np.outer(u,np.conj(u))
    r=(C.sum()-np.trace(C))/(n*(n-1))
    return E(n)+r*(np.ones_like(C)-E(n))

def seed():
    root=(1+1j*sqrt(8))/3
    A=np.diag([-1.,-1.,1.]).astype(complex)
    B=np.diag([root,root.conjugate()])
    return K(A,E(2)),K(B,E(3))

def all_trials():
    A,B=seed()
    Xclose(averaged(A),averaged(B))
    Xclose(averaged(A)[0,1],-1/15)
    print('one shuffled use: common off-diagonal multiplier -1/15')
    # A much simpler test for this particular pair.
    prob=lambda X:abs(np.trace(X@X)/len(X))**2
    Xclose([prob(A),prob(B)],[1,49/81])
    print('two successive uses: return %.9f %.9f'%(prob(A),prob(B)))
    print('equal-prior error 4 pairs %.9f 5 pairs %.9f'%(.5*prob(B)**4,.5*prob(B)**5))
    assert .5*prob(B)**4>.05>.5*prob(B)**5
    N=len(A)
    Q=np.linalg.qr(np.exp(2j*np.pi/N*np.outer(np.arange(N),np.arange(N))))[0]
    for n,X,sign in [(3,A,32/81),(2,B,-64/81)]:
        for Z in [X,Q@X@adj(Q),-X,1j*X]:
            Xclose(joint(Z),sign)
        print('colour',n,'six-mode two-use score %.9f'%joint(X))
    # Equality for exactly scalar phases, no dependence on their phase.
    Xclose(joint(1j*E(6)),0)
    print('scalar identity score 0')
    for n in [2,3]:
        total=0
        for N0 in [10,17]:
            for z in product(range(N0),repeat=n):
                A=np.diag(np.exp(2j*np.pi*np.array(z)/N0))
                t=direct(A)
                if len(set(z))==1:Xclose(t,0)
                else:
                    assert (t if n==3 else -t)>1.e-12
                    total+=1
        print('non-scalar ordered lists, colour',n,total)
    k=sqrt(N**2-1)
    lo,hi=np.linalg.eigvalsh(np.array([[0,3*k],[3*k,3-2*N*N]]))
    assert lo<1<3<hi
    p=(32/81-lo)/(hi-lo);q=(-64/81-lo)/(hi-lo)
    print('binary meter range %.9f %.9f plus probabilities %.9f %.9f'%(lo,hi,p,q))
    def risk(t):
        k=t*np.log((1-q)/(1-p))/np.log(p*(1-q)/(q*(1-p)))
        c=int(np.floor(k))
        return .5*(binom.cdf(c,t,p)+binom.sf(c,t,q))
    l,h=1,2
    while risk(h)>.05:l,h=h,2*h
    while h>l+1:
        m=(l+h)//2
        if risk(m)>.05:l=m
        else:h=m
    print('equal-prior 5 percent threshold for binary readout',h,'pairs')
    print('previous %.10f threshold %.10f'%(risk(l),risk(h)))
    assert risk(l)>.05>=risk(h)
def persistence():
    # a+i*b*sqrt(8) with integer a,b. The rival entries have denominator 3.
    # By simultaneous relabelling fix the first shuffle and average all
    # relative permutations on the second call. Include repeated entries.
    from itertools import permutations
    from fractions import Fraction as Q
    for n,z,d in [(3,[(-1,0)]*4+[(1,0)]*2,1),(2,[(1,1)]*3+[(1,-1)]*3,3)]:
        def value(w,conjugate):
            s=-1 if conjugate else 1
            a=sum(x*u-8*s*y*v for (x,y),(u,v) in zip(z,w))
            b=sum(x*v+s*y*u for (x,y),(u,v) in zip(z,w))
            return Q(a*a+8*b*b,36*d**4)
        r0,s0=(sum(value(w,k) for w in permutations(z))/720 for k in [False,True])
        r1,s1=value(z,False),value(z,True)
        assert r0==s0==Q(23,135) and s1==1
        assert r1==(1 if n==3 else Q(49,81))
        print('colour',n,'independent',r0,s0,'retained',r1,s1)
        for rho in [Q(0),Q(1,100),Q(1,4),Q(1)]:
            r=r0+(r1-r0)*rho
            s=s0+(s1-s0)*rho
            assert (s-s0)/(1-s0)==rho
            if rho:
                slope=(r-r0)/(s-s0)
                assert slope==(1 if n==3 else Q(11,21))
            else:slope='undefined'
            print('  retention',rho,'return',r,'overlap',s,'slope',slope)

if __name__=='__main__':
    all_trials()
    persistence()
