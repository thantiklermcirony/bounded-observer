"""Stationary mutual information between two successive full records."""
import math as m
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import logsumexp
from rates import table
ln2=m.log(2)

def finite(n):
    x,b,*_=table(n,0)
    def score(A):
        v=A*x
        f=np.tanh(v)
        V=n*np.log(np.cosh(v))
        G=2*V-n*v*f
        l=b+V
        z=logsumexp(l)
        w=np.exp(l-z)
        eg=w@G
        deriv=n*(A*(w@(x*x*(1-f*f)))-((w*(G-eg))@(x*f)))
        return (z-eg)/ln2,deriv/ln2
    return score

def limit(lam):
    def moment(j):
        f=lambda u: u**j*m.exp(lam*u*u-u**4/6)
        return 2*quad(f,0,np.inf,epsabs=3.e-12,epsrel=1.e-13)[0]
    z,u,v=map(moment,[0,2,4])
    M=u/z
    V=v/z-M*M
    assert abs(V-(1.5+3*lam*M-M*M))<1e-10
    return (m.log(z)-.5*m.log(2*m.pi)-v/(6*z))/ln2,(M-lam*V)/(2*ln2)

def brute(n,A):
    # Full count-pair law evaluated from the symmetric joint weight.
    x,b,*_=table(n,A)
    p=b[:,None]+b[None,:]+n*A*np.outer(x,x)
    p-=logsumexp(p)
    s=logsumexp(p,axis=1)
    return np.sum(np.exp(p)*(p-s[None,:]-s[:,None]))/ln2

if __name__=='__main__':
    root=brentq(lambda l:limit(l)[1],0,2,xtol=1.e-13)
    print('limiting shift %.10f, excess bits %.10f'%(root,limit(root)[0]))
    print('N, local optimal A, shift sqrt(N)*(A-1), bits, bits - log2(N)/4')
    for n in [20,100,450,1000,4500,18000]:
        f=finite(n)
        l=brentq(lambda u:f(1+u/m.sqrt(n))[1],0,2,xtol=1.e-11)
        A=1+l/m.sqrt(n)
        p=f(A)[0]
        assert p>max(f(A+1.e-2/m.sqrt(n))[0],f(A-1.e-2/m.sqrt(n))[0])
        if n<=450:assert abs(brute(n,A)-p)<1.e-10
        print(n,'%.9f %.9f %.9f %.9f'%(A,l,p,p-m.log2(n)/4))
    f=finite(450)
    values=np.arange(1,8001)/1000
    pairs=np.array([f(t) for t in values])
    a=values[np.argmax(pairs[:,0])]
    assert a==1.043
    print('450 grid best on .001 to 8.000 in steps .001:',a)
    for A in (.85,1.,1.04312287,1.05,1.1025,1.25):
        val,slope=f(A)
        diff=(f(A+1.e-6)[0]-f(A-1.e-6)[0])/2.e-6
        assert abs(diff-slope)<1.e-6
        assert abs(brute(450,A)-val)<1.e-10
        print('A %.8f bits %.9f slope %.8f'%(A,val,slope))
