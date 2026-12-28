"""R319 direct matrix, Legendre and component calculations."""
from math import comb, pi, sin, sqrt
from math import cos
from numpy.polynomial.legendre import Legendre
import numpy as np
assert __debug__

def kernel(d):
    def choose(a,b): return comb(a,b) if 0<=b<=a else 0
    return [[sum((-1)**j*choose(n,j)*choose(2*d-n,i-j) for j in range(i+1))
             for i in range(d+1)] for n in range(2*d+1)]

def columns(d):
    n=np.arange(0,2*d+1,2)
    w=np.array([comb(2*d,j) for j in range(2*d+1)])
    q=np.sqrt(w[n,None]/2**(2*d-1))*np.array(kernel(d))[n]/np.sqrt(w[:d+1])
    return (n-d)/2,q[:,:d],q[:,d]/sqrt(2)

def parts(d,k):
    s=-.5j*sin(k/2)
    pol=np.polynomial.polynomial.polypow([s,cos(k/2),s],d)
    return np.array([sqrt(2*comb(2*d,d)/comb(2*d,j))*pol[j] for j in range(d)])

if __name__=='__main__':
    count=0
    print('d  L  first detector   sum over detectors    two possible eigenvalues')
    for d in range(1,19):
        x,U,w=columns(d)
        p=Legendre.basis(d)
        assert abs(w@w-1)<1e-13 and np.linalg.norm(w@U)<1e-13
        for L in range(3,65):
            k=2*pi/L
            z=np.exp(1j*k*x)
            G=U.T@(z[:,None]*U)
            H=np.eye(d)-(G.conj().T@G).real
            a=parts(d,k)
            assert np.linalg.norm(U.T@(z*w)-a)<4e-12
            assert np.linalg.norm(H-np.outer(a,a.conj()).real)<4e-12
            v=p(cos(k/2))
            assert abs(w@(z*w)-v)<4e-12
            e=[.5*(1+p(cos(k)))-v*v,.5*(1-p(cos(k)))]
            assert np.linalg.norm(np.sort([0,0,*np.linalg.eigvalsh(H)])-np.sort([*e,*([0.]*d)]))<4e-12
            first=2*comb(2*d,d)/4**d*sin(k/2)**(2*d)
            assert abs(abs(a[0])**2/first-1)<4e-13
            assert abs(np.trace(H)-(1-v*v))<4e-12
            if L==16 and d in [1,2,3,4,8,12,18]:
                print('%2d %2d %.9e %.9e  %.9e %.9e'%(d,L,first,1-v*v,*e))
            count+=1
    print(count,'cases passed at d = 1..18 and integer L = 3..64')
