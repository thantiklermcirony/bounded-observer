"""R465. One-shot echo on a target pair. Exact probabilities from synthetic matrices."""
from math import pi,sin,sqrt
import numpy as np
from scipy.linalg import expm
from itertools import product

N=4
c=1/8
R=np.diag([1.,-1.,1.])

def close(A,B,tol=1.e-10):
    assert np.max(np.abs(A-B))<tol

def block(a,g):
    return np.array([[0,a,g],[a,0,0],[g,0,0]],float)

def response(a,g,m):
    U=expm(-1j*block(a,g))
    pair=R@U@R@U
    close(pair,expm(-2j*block(0,g)),a*g+1.e-12)
    assert np.linalg.norm(pair-expm(-2j*block(0,g)),2)<=a*g+1.e-12
    out=np.linalg.matrix_power(pair,m)[:,0]
    close(np.linalg.norm(out),1.,1.e-9)
    return abs(out[2])**2

def full(q,b):
    X=np.array(list(product(range(N),repeat=3)))
    theta=pi/q
    k=theta/N
    D=np.eye(len(X))
    basic=np.exp(1j*k*X[:,0])/sqrt(len(X))
    C=[]
    for v,t in zip([*np.eye(3,dtype=int),np.array([N*q,0,0])],[c,c,c,b]):
        dest=X+v
        index=np.ravel_multi_index((dest%N).T,(N,N,N))
        shift=np.exp(1j*theta*(dest[:,0]//N))[:,None]*D[index]
        C.append(t*(D-shift))
    C=np.vstack(C)
    n=len(X)
    H=np.zeros((5*n,5*n),complex)
    H[n:,:n]=C
    H[:n,n:]=C.conj().T
    W=np.zeros((5*n,3),complex)
    W[:n,0]=basic
    z=1-np.exp(1j*k)
    W[n:2*n,1]=basic*z/abs(z)
    W[4*n:,2]=basic
    close(W.conj().T@W,np.eye(3))
    close(H@W,W@block(c*abs(z),2*b))
    signs=np.repeat([1,-1,-1,-1,1],n)
    close(signs[:,None]*W,W@R)

def run():
    print("N=4, ordinary amplitude 0.125, hidden third moment 1")
    print("q    epsilon      ticks   necessary   no-flip max   guaranteed   achieved")
    for q in (1,2,4,8,16,32,64,128,256,512):
        rho=N*q
        b=rho**(-1.5)
        full(q,b)
        full(q,0.)
        g=2*b
        a=2*c*sin(pi/(2*rho))
        m=round(pi/(4*g))
        hit=response(a,g,m)
        close(response(a,0.,m),0.)
        close(response(0.,0.,m),0.)
        floor=1-(g+m*a*g)**2
        assert hit>=floor-1.e-10
        eps=1/(4*rho)
        close(rho**2*b*b,4*eps)
        close(rho**3*b*b,1.)
        necessary=1/(6*b)
        assert 2*m>=necessary
        print(f"{q:3d} {eps:11.8f} {2*m:8d} {necessary:10.3f}   "
              f"{g*g/(a*a+g*g):11.7f}   {floor:10.7f} {hit:11.7f}")
    print("20 full 320-dimensional restrictions passed; null hits zero throughout")
if __name__=="__main__":
    run()
