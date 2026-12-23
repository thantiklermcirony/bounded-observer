"""Uncertified independent RK4 and radial sinc replay. Compare the finite sums."""
import numpy as np
from math import pi

def integrals(k, steps=1000):
    g=np.ones_like(k,complex)
    I=[]
    for i in (1,2):
        s=np.linspace(0,1,2*steps+1)
        v=1.+(s+i)*1.5
        for _ in range(8):
            v-=(v+2*np.log(v)-1-3*(s+i))*v/(v+2)
        u=2*s-1
        C=v**(2/3)*np.sqrt(2/(v+2))
        A=1/(v+2)**2
        B=C*C*A
        if i==1:
            C0=C[0]
            p=-1j*C0*g
        H=B*(v+2)*u*(1-u*u)**3/24
        ans=0.
        h=1/steps
        def rhs(j,a,b):
            return A[j]*k*b,-B[j]*k*a,H[j]*a
        for j in range(0,steps*2,2):
            a,b,c=rhs(j,g,p); a1,b1,c1=rhs(j+1,g+a*h/2,p+b*h/2)
            a2,b2,c2=rhs(j+1,g+a1*h/2,p+b1*h/2); a3,b3,c3=rhs(j+2,g+a2*h,p+b2*h)
            g+=h/6*(a+2*a1+2*a2+a3);p+=h/6*(b+2*b1+2*b2+b3)
            ans+=h/6*(c+2*c1+2*c2+c3)
        I.append(ans)
    return C0,I[0],I[1]

def shells(N,D=.25):
    n=np.arange(-N,N+1)
    L=N*N+1
    m=np.bincount(n*n)
    n2=np.convolve(m,m)[:L]
    w=np.bincount(n*n,weights=np.cos(2*pi*D*n))
    return np.sqrt(np.arange(1,L)),np.convolve(n2,m)[1:L],np.convolve(n2,w)[1:L]

def shape(q,m=6):
    x,w=np.polynomial.legendre.leggauss(160)
    d=w*x*x*(1-x*x)**m
    return np.sinc(np.outer(q/pi,x))@(d/d.sum())

def design(L=.2,r=.02,D=.05,N=60,steps=1024,m=6):
    R,num,c=shells(N,D/L); k=2*pi/L*R
    C0,B,A=integrals(k,steps)
    W=k**3*shape(r*k,m)**2/C0
    # alpha_A=-i sqrt(Aload) k^1.5 I_A.conjugate S_n/sqrt(C0)
    # d=4 Im(alpha_A beta_B^*)
    return (2*num*W*abs(A)**2,2*num*W*abs(B)**2,4*W*c*(A.conj()*B).imag)

if __name__=='__main__':
    expected=np.array([34299.85497,9392.80709,-614.567534])
    for steps in (256,512,1024,2048):
        G,H,T=design(N=40,steps=steps)
        v=np.array([G.sum(),H.sum(),T.sum()])
        print('steps',steps,*(format(f,'.10f') for f in v))
    assert max(abs(v-expected))<2e-5
    a,b=1/6000,46/3
    print('nominal finite-cutoff success',format((1-np.sin(a*b*v[2])*np.exp(-a*a*v[0]))/2,'.10f'))
    print('Integration and transform checks passed.')
