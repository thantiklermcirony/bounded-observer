"""Fixed walk. Compare actual position propagation to its inferred clock."""
import numpy as np
from math import sin, cos, pi, asin, acos, sqrt
from counts import walk, infer, measurements, free

def build(B,M,p):
    a, d=sin(B)*cos(M), cos(B)*sin(M)
    c=a/sqrt(1-p)
    chi=acos(min(1.,d/sqrt(p*(1-c*c))))
    U=walk(c,p,chi)
    c,p,_,_,d2=infer(measurements(U))
    a,d=c*sqrt(1-p),sqrt(d2)
    b,m=asin(a+d),asin(a-d)
    assert abs((b+m)/2-B)+abs((b-m)/2-M)<2e-13
    return U

def phase(v,M):
    r=np.sqrt(1-v*v)
    return np.arcsin(sin(M)/r)-v*np.arcsin(np.tan(M)*v/r)

def law(v,B,M,p):
    b,h=sin(B),cos(M)
    cross=1-(p-sin(M)**2)*(h*h-v*v)/(h*h*(h*h-b*b))
    ratio=sin(M)/cos(B)*np.sqrt((b*b-v*v)/(h*h-v*v))
    return cross*np.sqrt(1-ratio*ratio)

def target(B,M,p,n=1024):
    y=np.pi*((np.arange(n)+.5)/n-.5)
    v=sin(B)*np.sin(y)
    return np.mean(cos(B)/(1-v*v)*law(v,B,M,p))

def actual(U,t):
    n=1 << (2*t).bit_length()
    k=2*np.pi*np.arange(n)/n
    z=np.exp(1j*k)[:,None,None]
    A=U[0]+z*U[1]+z.conj()*U[-1]
    P=np.linalg.matrix_power(A,t)
    x=np.arange(-t,t+1)
    weights=np.sum(abs(np.fft.fft(P,axis=0)[x]/n)**2,axis=(1,2))/2
    assert abs(weights.sum()-1)<2e-10
    return x,weights

def report(B,M,p,t):
    U=build(B,M,p)
    x,w=actual(U,t)
    v=np.clip(x/t,-sin(B),sin(B))
    s=w*(1-2*((x+t)%2))
    y=2*t*phase(v,M)
    return np.array([s.sum(), w@((x/t)**2),s@np.cos(y),s@np.sign(np.cos(y)),
            s@np.cos(2*t*phase(v,M+.06)),s@np.cos(2*t*M*np.sqrt(1-v*v))])

def rootcheck(B,M,p,v):
    """Real roots of the velocity quadratic and projector overlaps."""
    a,d=sin(B)*cos(M),cos(B)*sin(M)
    U=build(B,M,p)
    r=sqrt(1-v*v)
    roots=[]
    for e in [1,-1]:
        w=(d+e*sqrt((a*a-v*v)*r*r+d*d*v*v))/(r*r)
        D=sqrt(1-w*w)
        k=np.arctan2(w-d,v*D)
        E=asin(w)
        roots.append((E,k,(U[0]+np.exp(1j*k)*U[1]+np.exp(-1j*k)*U[-1]+np.eye(2)*(D-1j*w))/(2*D)))
    E,k,P=roots[0]
    F,l,Q=roots[1]
    K=np.arcsin(v*np.tan(M)/r)
    l+=2*pi*round((2*K-k-l)/(2*pi))
    assert abs((E+F-v*(k+l))/2-phase(v,M))<1e-10
    assert abs(k+l-2*K)<1e-10
    assert abs(cos((E+F)/2)-cos(M)*cos((k+l)/2))<1e-10
    z=np.exp(1j*(pi-l))
    D=cos(F)
    R=(np.eye(2)*(D+1j*sin(F))-(U[0]+z*U[1]+z.conj()*U[-1]))/(2*D)
    overlap=np.trace(P@R)
    exact=1-(p-sin(M)**2)*(cos(M)**2-v*v)/(cos(M)**2*(cos(M)**2-sin(B)**2))
    assert abs(overlap-exact)<1e-11,(overlap,exact)
    for T in [P,Q,R]:
        assert np.linalg.norm(T@T-T)<1e-11

cases=[(.65,.33,.15),(.92,.33,.15),(.65,.47,.39),(.65,.33,cos(.65)**2)]
if __name__=='__main__':
    rng=np.random.default_rng(268)
    for _ in range(1024):
        B=rng.uniform(.25,1.15)
        M=rng.uniform(.08,pi/2-B-.08)
        p=rng.uniform(sin(M)**2,cos(B)**2)
        v=sin(B)*rng.uniform(-.999,.999)
        rootcheck(B,M,p,v)
    print('1024 spectral checks. Frequencies, momenta, projectors and overlaps.')
    for B,M,p in cases:
        U=build(B,M,p)
        for t,y in enumerate(free(U,8),1):
            x,w=actual(U,t)
            assert max(abs(wi-y[i]) for i,wi in zip(x,w))<2e-14
        V=target(B,M,p)
        assert abs(V-target(B,M,p,512))<1e-13
        print(f'B={B:.3f} M={M:.3f} p={p:.6f}')
        print(' ticks      raw       E[v^2]     matched   binary    detuned    sqrt')
        expected=np.array([0,1-cos(B),.5*V,2*V/pi,0,0])
        for t in [128,1024,8192,65536,131072]:
            values=report(B,M,p,t)
            print(f'{t:6d}',*(f'{v:10.6f}' for v in values))
        print(' limit',*(f'{v:10.6f}' for v in expected))
        assert np.max(abs(values-expected))<.038
    print('32 independent short spatial arrays. Fixed coefficients for every flight length.')
