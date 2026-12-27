"""Lifetime arrival matrix by real angular quadrature. Speed limit c, cut speed 1/2."""
from math import pi,sqrt,acos,asin
from functools import lru_cache
import numpy as np
from scipy.special import roots_legendre

@lru_cache(None)
def grid(n):
    u,d=roots_legendre(n)
    return (1+u)/2,d/2

def edge(c):
    return 0. if c<=.5 else acos(sqrt(1-c*c)/(sqrt(3)*c))

def branch(c,k,arc):
    """q = exp(-i theta), z = exp(2v+ik), beta = exp(v+i phi)."""
    s=sqrt(1-c*c)
    S=np.sin(k)**2
    if arc:
        v=0*k
        phi=np.arcsin(c*np.sin(k))
        J=(4*c*c-1-3*c*c*S)/(np.cos(phi)*(2*c*np.cos(k)+np.cos(phi)))
    else:
        D=1/(c*c)+4*S
        X=(D+np.sqrt(D*D-16*S))/8
        d=((1-2*c)*(1+2*c)/(c*c)+3*S)/(4-S/X)
        v=np.arcsinh(np.sqrt(np.maximum(0,d)))
        phi=np.arctan2(c*(2*X-1)/np.sqrt(X)*np.sin(k),2*c*np.sqrt(X)*np.cos(k))
        J=(4*X*d+(8*X+1)*S)/(4*X*X-S)
    z=np.exp(2*v+1j*k)
    b=np.exp(v+1j*phi)
    w=s/(b/z+c/z**2)
    assert np.max(abs(b-1/b-c*(z-1/z)))<1.e-11
    assert np.max(abs(z*(b-z*c)/s-w))<2.e-10
    return v,2*phi-k,w,J

def channels(c,L,n=320,limit=False,sites=1):
    assert 0<c<1 and L>=1
    k0=edge(c)
    u,d=grid(n)
    out=[]
    for arc in (True,False):
        if arc and not k0:continue
        if not arc and limit:continue
        if arc:
            k=k0*u
            weight=d*k0
        else:
            k=k0+(pi/2-k0)*u**2
            weight=d*2*u*(pi/2-k0)
        v,theta,w,J=branch(c,k,arc)
        assert min(J)>-1.e-12
        t=np.exp(-4*v-2j*k)
        basis=np.column_stack([t**j*m for j in range(sites) for m in (1,w)])
        amp=np.exp(-2*v*L)*np.sqrt(2/pi*weight*np.maximum(J,0))
        out.append(amp[:,None]*basis)
    if not out:return np.zeros((2*sites,2*sites))
    M=np.vstack(out)
    return np.vstack((M.real,M.imag))

def gram(c,L,n=320,limit=False,sites=1):
    B=channels(c,L,n,limit,sites)
    return B.T@B

def probs(c,L,n=320,limit=False,sites=1):
    B=channels(c,L,n,limit,sites)
    return np.linalg.svd(B,compute_uv=False)[::-1]**2

def analytic(c):
    assert .5<c<1
    k=edge(c)
    s=sqrt(1-c*c)
    f=asin(c*np.sin(k))
    A=2*(2*f-k)/pi
    B=2*(s*sqrt(4*c*c-1)+(1+2*c*c)*(f-k))/(pi*s*s)
    return (A+B)/2*np.eye(2)+(A-B)/(2*c)*np.array([[c,s],[s,-c]])

def finite(L,c,T):
    """Both launch directions. Archive right arrivals at the receding cut."""
    s=sqrt(1-c*c)
    U=np.zeros((2*T+3,2))
    V=np.zeros_like(U)
    origin=T+1
    U[origin,0]=V[origin,1]=1.
    Y=np.zeros((T//2,2))
    for t in range(1,T+1):
        left=origin-t+1
        right=origin+min(t,L+t//2)
        x,y=U[left:right],V[left:right]
        a,b=c*x+s*y,s*x-c*y
        U[left+1:right+1]=a
        V[left-1:right-1]=b
        U[left-1:left+1]=0.
        V[right-1:right+1]=0.
        if t%2==0:
            pos=origin+L+t//2
            Y[t//2-1]=U[pos]
            U[pos]=0.
    assert np.max(abs(Y.T@Y+U.T@U+V.T@V-np.eye(2)))<1e-11
    return Y

def coeff(L,c,K,n=768):
    """Fourier inversion of the analytic branch at the cut."""
    k0=edge(c)
    u,d=grid(n)
    out=np.zeros((K,2))
    for arc in (True,False):
        if arc and not k0:continue
        if arc:k,weight=k0*u,d*k0
        else:k,weight=k0+(pi/2-k0)*u**2,d*2*u*(pi/2-k0)
        v,theta,w,J=branch(c,k,arc)
        base=2/pi*weight*J*np.exp(-(2*v+1j*k)*L)
        for i in range(L-1,K,2):
            p=base*np.exp(1j*(i+1)*theta)
            out[i]+=p.sum().real,(p*w).sum().real
    return out

def main():
    print('Depth 4, changing the maximum group speed, archive through all time.')
    for c in (.3,.4,.48,.5,.52,.6,.8,.95):
        x,y=probs(c,4)
        print('%.2f  min %.9e  max %.9e'%(c,x,y))
        k0=edge(c)
        for arc in (True,False):
            if arc and k0==0:continue
            a,b=(0,k0) if arc else (k0,pi/2)
            k=a+(b-a)*np.linspace(.01,.99,200)
            v,angle,w,J=branch(c,k,arc)
            deriv=(branch(c,k+1e-6,arc)[1]-branch(c,k-1e-6,arc)[1])/2e-6
            assert np.max(abs(deriv-J))<1e-7
            assert min(J)>=0 and max(J)<=3+1.e-11
        for L in (1,2,5):
            y=finite(L,c,256)
            assert np.max(abs(y-coeff(L,c,128)))<1e-11
            G=gram(c,L)
            assert np.linalg.eigvalsh(G-y.T@y)[0]>-1e-11
            assert np.linalg.norm(G-gram(c,L,512))<1.e-11
        if c>.5:
            G=gram(c,1,limit=True)
            assert np.linalg.norm(G-analytic(c))<1e-10
            assert np.linalg.eigvalsh(G)[0]>0
    print('24 direct propagation checks to tick 256, Jacobians and limiting matrices passed.')
    print('Critical speed, worst times L^5, best times L^3')
    norm=np.array([7/(32*pi*sqrt(3)),2/(3*pi*sqrt(3))])
    for L in (4,16,64,256,1024,4096,16384):
        p=probs(.5,L,512)
        scaled=p*[float(L)**5,float(L)**3]
        assert np.max(abs(probs(.5,L,768)/p-1))<1.e-7
        print('%5d  %.9f  %.9f'%(L,*scaled))
    assert np.max(abs(scaled/norm-1))<.001
    print('Limit %.9f  %.9f'%tuple(norm))
    for c in (.5001,.51,.6,.8,.95):
        G=gram(c,1,limit=True)
        v=np.linalg.eigvalsh(G)
        print('above %.4f  limiting min %.9e  max %.9e'%(c,*v))
        for L in (2,6,24,256):
            assert np.linalg.eigvalsh(gram(c,L)-G)[0]>-2e-12
    for e in (1.e-3,1.e-4,1.e-5,1.e-6):
        vals=probs(.5+e,1,limit=True)
        ratio=vals/(128/(pi*sqrt(3))*np.array([e**2.5/45,e**1.5/9]))
        assert np.max(abs(ratio-1))<5*e
    print('Both onset coefficients verified on four small positive speed offsets.')
if __name__=='__main__':main()
