"""Binary comparison on a triangle. Python 3, numpy, scipy. No experimental inputs."""
import math
from math import sin,cos,pi,sqrt,exp
import numpy as np
from scipy.sparse import diags,eye
from scipy.sparse.linalg import expm_multiply

def triangle(sign, closing=1.):
    a=math.sqrt(closing)
    D=np.array([[1.,-1.,0.],[0.,1.,-1.],[-sign*a,0.,a]])
    d,V=np.linalg.eigh(D.T@D)
    return np.sqrt(np.maximum(0,np.where(abs(d)<1.e-12,0,d))),V

def stats(omega,V,t,sd,source=0,target=1):
    K=0.
    variance=0.
    for u,v in zip(omega,V.T):
        if u:
            K+=v[target]*v[source]*math.sin(u*t)/u
            variance+=v[target]**2*(1-math.cos(u*t))/u
        else:
            K+=v[target]*v[source]*t
            variance+=v[target]**2*t*t*sd**2/len(v)
    return K,variance

def numerical(omega,V,t,sd,j,k,N=22):
    # Independently propagate each displaced Hamiltonian. Gaussian quadrature for
    # the free mode and a finite oscillator basis on each positive mode.
    C=1.+0j
    for u,v in zip(omega,V.T):
        d=[v[0]*j-z*k*v[1] for z in (-1,1)]
        if not u:
            x,w=np.polynomial.hermite.hermgauss(80)
            p=x*sd*sqrt(2/3)
            C*=w@np.exp(.5j*t*((p+d[0])**2-(p+d[1])**2))/sqrt(pi)
            continue
        a=diags(np.sqrt(np.arange(1,N)),1,shape=(N,N))
        P=1j*sqrt(u/2)*(a.T-a)
        H=diags(u*(.5+np.arange(N)),0)
        ground=np.eye(N)[:,0]
        v0,v1=[expm_multiply((-1j*t)*(H+s*P+.5*s*s*eye(N)),ground) for s in d]
        C*=np.vdot(v0,v1)
    return C

def theory(omega,V,t,sd,j,k):
    K,var=stats(omega,V,t,sd)
    return np.exp(2j*k*j*K-2*k*k*var)

def main():
    t=2*pi
    k=.375
    sd=.1
    print('Working model. No physical measurements.')
    print('sign   K21       variance    visibility   P(correct)   signed quadrature')
    for sign in [1,-1]:
        u,V=triangle(sign)
        K,var=stats(u,V,t,sd)
        C=theory(u,V,t,sd,1,k)
        print('%2d  % .7f   %.7f   %.7f    %.7f     %.7f'%(sign,K,var,abs(C),.5+.5*C.imag,C.imag))
        pred=(t-sin(sqrt(3)*t)/sqrt(3))/3 if sign==1 else 0.
        assert abs(K-pred)<1e-12
        for tau in [.7,3.5,t]:
            for j in [1,-1]:
                for n in [18,25]:
                    y=numerical(u,V,tau,sd,j,k,n)
                    assert abs(y-theory(u,V,tau,sd,j,k))<1e-9
    print('24 finite oscillator checks including both signs passed.')
    print('Defect weight, K21/t for t equal to 10, 100, 1000')
    for c in (0,1.e-6,1.e-4,1.e-2,1.):
        u,V=triangle(-1,c)
        print('%9.6f'%c,*['% .7f'%(stats(u,V,z,sd)[0]/z) for z in (10,100,1000)])
if __name__=='__main__':
    main()
