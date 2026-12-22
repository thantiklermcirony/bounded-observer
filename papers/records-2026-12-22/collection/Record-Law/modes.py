"""Finite-band recovery, conditioning, and a higher derivative local failure."""
import numpy as np
rng=np.random.default_rng(177201)
def matrix(N,t):
    # Unknowns B_j, -2N+1 <= j <= 2N-1. Complexify both charge equations.
    def row(m,offset):
        r=np.zeros(4*N-1,complex)
        for n,val in offset.items():
            if n!=m:r[m+n+2*N-1]+=1j*(n-m)*val
        return r
    return np.array([row(m,o) for o in [{0:1},t] for m in range(-N,N+1)])
def trial(N,eps):
    t={i:np.exp(1j*.13*i*i) for i in range(1,N+1)}
    t[N]*=eps
    t.update({-k:v.conjugate() for k,v in t.items()})
    A=matrix(N,t)
    s=np.linalg.svd(A,compute_uv=False)
    return A,s
print('N, matrix rank, unknown count, smallest singular value, condition number')
for N in [1,2,3,4,6,8,12,16,24]:
    A,s=trial(N,1)
    r=np.linalg.matrix_rank(A)
    assert r==4*N-1
    b=rng.normal(size=r)+1j*rng.normal(size=r)
    ans=np.linalg.lstsq(A,A@b,rcond=None)[0]
    assert np.linalg.norm(ans-b)/np.linalg.norm(b)<1e-8
    print('%d %d %d %.6g %.6g'%(N,r,4*N-1,s[-1],s[0]/s[-1]))
print('N=3 highest amplitude, rank and smallest singular value')
for e in [1.,.1,.01,.001,0.]:
    A,s=trial(3,e)
    if e==0:assert np.linalg.matrix_rank(A)<11
    print('%g %d %.8g'%(e,np.linalg.matrix_rank(A),s[-1] if e else 0))
# Local high derivative example computed directly on periodic grids.
def deriv(y,r):
    n=len(y)
    wave=np.fft.fftfreq(n,d=1/n)
    return np.fft.ifft((1j*wave)**r*np.fft.fft(y)).real
def first_try(T,f):
    return np.mean((2*deriv(T,3)**2+deriv(T,2)*deriv(T,4))*deriv(f,1))
def term(T,f):
    p,q,r=[deriv(T,i) for i in (2,3,4)]
    return np.mean((2*q**3+2*p*q*r)*deriv(f,1))
for count in [32,64,96]:
    x=2*np.pi*np.arange(count)/count
    for _ in range(30):
        T=sum(rng.normal()*np.cos(j*x+rng.uniform(-2,2))/j**3 for j in range(1,6))
        assert abs(term(T,np.ones_like(T)))<1e-9
        assert abs(term(T,deriv(T,1)))<1e-7
        a,c=rng.uniform(-1,1,2)
        T=a*np.cos(x)+c*np.sin(2*x)
        assert abs(first_try(T,np.cos(x))+3*a*c)<1e-8
        assert abs(first_try(T,np.sin(2*x))+1.5*a*a)<1e-8
        T=a*np.cos(x)+c*np.cos(2*x)
        assert abs(term(T,np.cos(x))+.5*a**3+64*a*c**2)<1e-7
        assert abs(term(T,np.cos(2*x))+512*c**3+16*a*a*c)<1e-7
    def segment(T,f):
        return sum(weight*term(T+(t+1)/2*f,f)/2 for t,weight in zip(*np.polynomial.legendre.leggauss(5)))
    p=1+np.cos(x)
    q=1+np.cos(2*x)
    zero=0*x
    first=segment(zero,p)+segment(p,q)
    second=segment(zero,q)+segment(q,p)
    assert abs(first+136.125)<1e-7 and abs(second+160.125)<1e-7
    print('grid %d: raw phases %.5f %.5f, squared overlap %.6f'%(
        count,first,second,np.cos((first-second)*np.pi/96)**2))
