"""Numerical stress tests of weighted current and exact small configuration sums."""
from math import sqrt, pi, exp, erfc, factorial
from fractions import Fraction as F
import numpy as np
from scipy.linalg import eigh

def trial(n,edges,p,t,g,rng,path=False):
    bits=(np.arange(2**n)[:,None]>>np.arange(n))&1
    k=bits.sum(1)
    weights=p**k*(1-p)**(n-k)
    w=p*(1-p)
    U=np.eye(2**n,dtype=complex)
    lap=np.zeros((n,n))
    for i,j,b in edges:
        lap[i,i]+=b*b
        lap[j,j]+=b*b
        lap[i,j]-=b*b
        lap[j,i]-=b*b
    for fraction in (.3,.7):
        H=np.diag(rng.normal(size=len(U))).astype(complex)
        for i,j,b in edges:
            x=np.where((bits[:,i]==1)&(bits[:,j]==0))[0]
            y=x^(1<<i)^(1<<j)
            H[x,y]=b*rng.random(len(x))*np.exp(2j*pi*rng.random(len(x)))
            H[y,x]=np.conj(H[x,y])
        l,V=eigh(H)
        U=((V*np.exp(-1j*fraction*t*l))@V.conj().T)@U
    table=abs(U.T)**2*weights[:,None]
    assert np.max(abs(table.sum(axis=0)-weights))<2e-11
    means=bits@g
    diff=means[None,:]-means[:,None]
    current=np.sum(table*diff**2)
    f=np.linalg.solve(np.eye(n)+(t*t/2)*lap,g)
    bound=8*w*g@(g-f)
    assert current<=bound+2e-10
    assert abs(bound-8*w*(np.sum((g-f)**2)+t*t/2*f@lap@f))<2e-10
    if path:
        a=t*max(e[2] for e in edges)
        sharp=4*w*a*a/sqrt(1+2*a*a)
        assert current<=sharp+2e-10
        m=n//2
        for D in range(2,n-m):
            rank=bits[:,m:].sum(1)
            final=bits[:,m+D:].sum(1)
            event=(bits[:,m,None]==1)&(final[None,:]>=rank[:,None])
            pc=table[event].sum()
            assert sqrt(pc)*(1+p*(D-1))<=sqrt(current)+sqrt(w*(D-1))+1e-10
    return current/max(bound,1e-16)

def numerical():
    rng=np.random.default_rng(425)
    ratios=[]
    for n in (5,6,7):
        for p in (.15,.5,.9):
            for t in (.01,.5,1.,4.,10.):
                path=[(i,i+1,rng.uniform(.3,1.1)) for i in range(n-1)]
                g=1.*(np.arange(n)>n//2)
                ratios.append(trial(n,path,p,t,g,rng,True))
                graph=[(i,j,rng.random()) for i in range(n) for j in range(i) if rng.random()<.5]
                ratios.append(trial(n,graph,p,t,rng.normal(size=n),rng))
    print(len(ratios),'path and graph tests including occupation-dependent amplitudes and two time segments')
    print('Largest nonzero current / graph budget %.7f'%max(ratios))

def margins():
    assert sum(F(145,100)**i/factorial(i) for i in range(7))>F(424,100)
    assert F(223,100)**2<5<F(224,100)**2
    A=3/(16*F(22,7))*(1-F(145,446))
    z=F(4,49)
    B=(F(4,3)*z-F(16,15)*z*z+F(32,35)*z**3)/(8*F(314,100))
    b=F(7,50)
    assert A>F(4,100) and B<F(41,10000)
    assert b*b/(2*A)<F(1,4) and b*b/(2*B)>F(9,4)
    assert sum(F(9,8)**i/factorial(i) for i in range(6))>3
    assert F(2,5)/(F(3,2)*3)<F(9,100)
    print('Rational bounds on A and B',A,B)
    for p in (.1,.25,.5,.8,.9):
        k=b*sqrt((1-p)/p)
        L=.5*erfc(p*k/sqrt(4*p*(1-p)*float(A)))
        H=.5*erfc(p*k/sqrt(4*p*(1-p)*float(B)))
        assert L>.3 and H<.09
        assert max(.62*(1-L),.38+.62*H)<.44
    print('At the conservative current bounds, limiting errors %.7f %.7f'%(.62*(1-L),.38+.62*H))
    print('44 percent target checked. Asymptotic, no single finite cutoff claimed.')

if __name__=='__main__':
    numerical()
    margins()
