"""R105 direct tests. NumPy only, no downloaded data."""
from math import pi,log,exp,cosh
import numpy as np
h=log(2)
w=.05
def f(u):
    return np.where(abs(u)<=w,4/(3*w)*np.cos(pi*u/(2*w))**4,0)
def gain(a):
    r=exp(a*h)
    return 2*pi/((r+1/r)*cosh(h)**a-2)
def pulse(s,a,c=0,d=0):
    r=exp(a*h)
    A=gain(a)*np.exp(c+d*s)
    return np.array([A*(r*f(s+h)+f(s-h)/r),A*2*f(s)])
def geometry(t,B):
    return np.cosh(t) if B else np.exp(t)/2

# I. Direct phase & target integration in the comparison model.
xg,wg=np.polynomial.legendre.leggauss(48)
t=w*xg
weights=w*wg*f(t)
assert abs(np.sum(weights)-1)<1e-13
assert abs(weights@(t*t)-w*w*(1/3-5/(2*pi*pi)))<1e-14
for B in [False,True]:
    for a in [1.,2/3]:
        high=0.
        for c in (-.01,0,.01):
            for d in (-.01,0,.01):
                offset=np.linspace(-.006,.006,51)[:,None]
                phase=0.
                for j in [-1,0,1]:
                    s=t+j*h
                    p=pulse(s,a,c,d)
                    phase+=w*((geometry(s-offset,B)**a)*(p[0]-p[1]))@wg/2
                high=max(high,np.max(abs(phase/pi-float(B))))
        print(f"Quadrature {'B' if B else 'E'} a={a:.5f} max sampled |error|/pi={high:.9f}")
        assert high<(.03 if B else .00006)

# II. A finite ring implementation of the linear comparison dynamics.
# Translation by one site per step. Each occupied clock site carries a
# 16-component complex state, unitarily rotated on its trajectory.
H=np.array([[1,1],[1,-1]])/np.sqrt(2)
U=H
for _ in range(3):U=np.kron(U,H)
idx=np.arange(16)
i,j,k,l=[(idx>>b)&1 for b in [3,2,1,0]]
G=pi*(i*k+j*l)
def ring(n,B,drift):
    step=2*pi/n
    pos=step*np.arange(-int(.006/step),int(.006/step)+1)
    amp=np.cos(pi*pos/.012)**4
    amp/=np.linalg.norm(amp)
    state=(amp[:,None]*((k+l)==0)[None,:]/2).astype(complex)
    for t in np.arange(-1+step/2,1.2,step):
        if min(abs(t-x) for x in (-h,0,h,1))>.06:continue
        s=t+pos
        if t<.85:
            L=geometry(t,B)
            M=pulse(s,1,.01,drift)
            K=pulse(s,2/3,-.01,-drift)
            # Drop common identity phase.
            state*=np.exp(-.5j*step*(L*M[i].T+L**(2/3)*K[j].T))
        else:
            state=((state@U)*np.exp(-1j*step*f(s-1)[:,None]*G))@U
    prob=np.sum(abs(state)**2,axis=0)
    assert abs(prob.sum()-1)<2e-12
    return np.array([prob[k+l==0].sum(),prob[k+l==1].sum(),prob[k+l==2].sum()])
for B in (False,True):
    for d in (0,.01):
        lo=ring(8192,B,d)
        hi=ring(16384,B,d)
        assert max(abs(lo-hi))<1e-7 and hi[int(B)*2]>.995
        print(f"Ring {'B' if B else 'E'} drift={d:.2f}, 00 / mixed / 11",*(f"{p:.8f}" for p in hi))

# III. Noncommuting root on a smaller band, by direct diagonalization.
# Compression by Gauss nodes on each of the four pulse supports.
def herm(a):return (a+a.conj().T)/2
def power(A,r):
    d,v=np.linalg.eigh(herm(A))
    assert d.min()>0
    return (v*d**r)@v.conj().T
def projected(band):
    n=np.arange(-band,band+1)
    T=np.zeros((3,16*len(n),16*len(n)),dtype=complex)
    for site in (-h,0.,h,1.):
        v=np.exp(-1j*n[:,None]*(site+t))
        mat=(v*(weights/(2*pi)))@v.conj().T
        if site==1.:
            T[2]+=np.kron(mat,(U*G)@U.T)
        else:
            for d,(a,lab) in enumerate([(1,i),(2/3,j)]):
                pulseheight=pulse(np.array([site]),a)[lab,0]/f(0.)
                T[d]+=np.kron(mat,np.diag(pulseheight))
    I=np.eye(T.shape[1])
    return I,np.diag(np.repeat(n,16)),I+T[0],I+T[1],T[2]
I,N,M,K,R=projected(3)
print("Root test, dimension",len(I))
for q in (10**4,10**5,10**6):
    D=q*I+N+R
    ds,di,dj=power(D,.5),power(D,-.5),power(D,-2/3)
    peak=0
    for L in (.2,1.,1.8):
        A=L*di@M@di
        B=L**(2/3)*q**(1/3)*dj@K@dj
        assert np.linalg.norm(A@B-B@A)>0
        Y=I
        for _ in range(10):
            S,T=power(Y,.5),power(Y,1/3)
            rhs=I+S@A@S+T@B@T
            residual=np.linalg.norm(Y@Y-rhs,2)
            if residual<1e-12:break
            Y=power(rhs,.5)
        assert residual<1e-12
        W=ds@Y@ds
        err=np.linalg.norm(W-D-(L*M+L**(2/3)*K)/2,2)
        peak=max(peak,err)
        assert np.linalg.eigvalsh(W).min()>q-4
    print(f"Charge {q}, largest measured linearization error {peak:.7f}")
    if q>10**4:assert peak < old/9
    old=peak
print("PASS")
