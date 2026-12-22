"""Causal two-field probe inversion in 3+1 dimensions. Radial numerical test, R=c=hbar=1."""
import numpy as np
from scipy.fft import dst,idst,rfft,irfft,next_fast_len
from scipy.special import expit
from math import pi,sqrt
from scipy.integrate import quad

m=2/3
B=216*pi
def step(z):
    z=np.clip(z,1.e-10,1-1.e-10)
    return expit(1/(1-z)-1/z)
def space(r):
    return step((1-r)*10)
def gate(t):
    return step(t*20)*step((.5-t)*20)/.45
def ball(r,radius=.25):
    z=(r/radius)**2
    return np.exp(-z/np.maximum(1-z,1.e-15))
def transform(x,dr):
    return 2*pi*dr*dst(x,type=1,axis=-1)
def spectral(x,dr,omega,t,pad):
    k=np.arange(1,pad)*pi/(dr*pad)
    w=np.sqrt(k*k+omega**2)
    # k times radial Fourier transform, with oscillator normalization and dk
    a=transform(np.pad(x,[(0,0),(0,pad-1-x.shape[-1])]),dr)
    return np.sum(a*np.exp(1j*t[:,None]*w[None,:]),axis=0)*np.sqrt(pi/(pad*dr*w))/(2*pi)
def covar(vec):
    return (vec.conj().T@vec)
def squeeze(noise,w,sign=-1,full=False):
    n1,n2=noise.T
    c=2*sign*np.vdot(n1,n2).imag
    assert c>0
    s=np.linalg.norm(n1)
    e1=n1/s
    tau=np.vdot(e1,n2).real
    delta=c/(2*s)
    n2p=n2-(tau+sign*1j*delta)*e1
    b=np.linalg.norm(n2p)
    e2=n2p/b
    modes=np.array([e1,e2]).T
    assert np.linalg.norm(covar(modes)-np.eye(2))<1e-11
    W=modes.conj().T@(w[:,None]*modes)
    r2=delta/s
    l2=delta/np.hypot(delta,b)
    S=-sign*np.array([[tau,b],[b,0.]])/delta
    D=np.diag([r2,l2])
    # Number matrix with indices <a_i^dagger a_j>
    num=(D+S@D@S+np.linalg.inv(D)-2*np.eye(2)+1j*(D@S-S@D))/4
    assert np.min(np.linalg.eigvalsh(num))>-1.e-6
    energy=np.sum(W*num).real
    L=np.diag(np.sqrt([r2,l2]))
    V=np.block([[L,np.zeros((2,2))],[S@L,np.linalg.inv(L)]])
    N=sqrt(2)*np.array([[s,0,0,0],[tau,b,sign*delta,0]])
    assert np.linalg.norm(covar((N@V).T)-np.eye(2)*c)<1.e-13
    if full:
        return modes,V@V.T/2,num,W,N
    return np.trace(num).real,energy
def evaluate(n,nt,deep=False,capture=False,gain=B,radius=.25,mass=m):
    m=mass
    B=gain
    strong=(gain!=216*pi)
    L=6
    dr,dt=1/n,1/nt
    nr=L*n-1
    ns=3*nt//2+1
    r=dr*np.arange(1,n+1)
    k=pi/L*np.arange(1,nr+1)
    t=dt*np.arange(ns)
    wm=np.sqrt(k*k+m*m)
    h=ball(r,radius)
    h=h/(4*pi*dr*(h@r**2))
    rho=space(r)
    rho=rho/(4*pi*dr*(rho@r**2))
    fg=np.array([gate(t),gate(t-1)])
    fg=fg/(dt*fg.sum(axis=1,keepdims=True))
    f=fg[:,:,None]*rho[None,None,:]
    assert f.max()<.73
    rh=np.pad(r*h,(0,nr-n))
    h_free=-B*idst((np.sin((3-t[:,None])*wm)/wm)*dst(rh,type=1),type=1,axis=1)[:,:n]/r
    assert h_free.min()>(.97 if strong else .99*B*m*m/(16*pi))
    size=next_fast_len(2*ns)
    def greens(om):
        kernel=rfft(dt*np.sin(t[:,None]*om)/om,size,axis=0)
        def op(x,forward=False):
            if not forward:x=x[::-1]
            y=dst(np.pad(x*r,[(0,0),(0,nr-n)]),type=1,axis=1)
            g=irfft(rfft(y,size,axis=0)*kernel,size,axis=0)[:ns]
            # Euler-Maclaurin lower endpoint term. The far endpoint source vanishes.
            out=idst(g,type=1,axis=1)[:,:n]/r+dt**2*x/12
            return out if forward else out[::-1]
        return op
    A=greens(k)
    Am=greens(wm)
    u=np.array([A(v) for v in f])

    def inverse(g):
        V=np.array([[Am(g[i]*u[j])+(h_free if i==j else 0) for j in range(2)]
                    for i in range(2)])
        return V
    g=f/h_free
    base=inverse(g)
    naive=np.max(abs(np.einsum('ijtx,itx->jtx',base,g)-f))
    for _ in range(13 if strong else 5):
        (a,b),(c,d)=inverse(g)
        g=np.array([d*f[0]-c*f[1],a*f[1]-b*f[0]])/(a*d-b*c)
    V=inverse(g)
    assert np.max(abs(np.einsum('ijtx,itx->jtx',V,g)-f))<1.e-11
    assert np.max(abs(g).sum(axis=0))<(.85 if strong else (.133 if m==2/3 else .275))
    assert abs(g[0,nt:]).max()<1.e-15
    prep=g[1,:nt].max()
    early=np.max(abs(g[1,:nt]))
    def avg(x):return 4*pi*dr*dt*np.sum(x*r*r,axis=(-2,-1))
    # Forward solution from independent smooth data on the uncoupled target.
    # The input is a superposition of regular spherical standing waves.
    field=sum(np.cos(k[l]*t[:,None]+l/2)*np.sinc(k[l]*r/pi)/(l+1) for l in (0,2,5,7))
    for _ in range(13 if strong else 6):
        chi=np.array([Am(v*field,True) for v in g])
        inp=sum(np.cos(k[l]*t[:,None]+l/2)*np.sinc(k[l]*r/pi)/(l+1) for l in (0,2,5,7))
        field=inp+A((g*chi).sum(axis=0),True)
    # Propagate the probe to T using the independent sine modes.
    source=dst(np.pad(g*field*r,[(0,0),(0,0),(0,nr-n)]),type=1,axis=-1)
    final=idst(dt*(source*(np.sin(wm*(3-t[:,None]))/wm)).sum(axis=1),type=1,axis=-1)
    out=-B*4*pi*dr*(final@rh)
    assert np.max(abs(out-avg(f*inp)))<1e-11
    # Independent incoming noise coefficients via oversampled momentum integrals.
    pad=n*(20 if deep else 12)
    N=np.zeros((2,2,pad-1),complex)
    for i in range(2):
        for j in range(2):
            N[i,j]=spectral(dt*g[i]*u[j]*r,dr,m,t,pad)
        N[i,i]+=spectral(-B*h[None,:]*r,dr,m,np.array([3.]),pad)
    noise=np.concatenate([N[0].T,N[1].T],axis=0)
    w=np.sqrt((pi/(pad*dr)*np.arange(1,pad))**2+m*m)
    cn=covar(noise)
    c=-2*cn[0,1].imag
    C=avg(f[0]*u[1]-f[1]*u[0])
    count,energy=squeeze(noise,np.tile(w,2))
    # Lower energy witness at exact saturation, in the same quadrature.
    aa=(noise[:,0]+1j*noise[:,1])/sqrt(2*c)
    bb=(noise[:,0]-1j*noise[:,1])/sqrt(2*c)
    ww=np.tile(w,2)
    eA=np.vdot(aa,ww*aa).real
    z=ww*aa/sqrt(eA)
    lower=eA+np.vdot(bb,ww*bb).real-abs(np.vdot(bb,z))**2-np.vdot(z,z).real
    assert 0<=energy-lower<4
    assert abs(c-C)<2.e-6
    print("%3d  %4d   %.7f   %.6e   %.6e   %.9f    %.9f"%
          (n,nt,g.max(),naive,early,C,c))
    if deep:
        print("source test pair %.9f %.9f, forward matched to 1e-11"%tuple(out))
        print("backwards free probe range %.6f to %.6f"%(h_free.min(),h_free.max()))
        print("vacuum probe variance %.4f and %.4f"%tuple(np.diag(cn).real))
        print("optimal pair probe occupation %.4e and preparation energy %.4e hbar*c/R"%(count,energy))
        print("probe energy bracket %.3f to %.3f, difference %.5f"%(lower,energy,energy-lower))
        print("added variance per record %.9f"%(c/2))
    if capture: return locals()
    return C,energy
if __name__=='__main__':
    print("n/R  steps/R  max g      naive error  early cross   C target       -C probe")
    sets=[evaluate(40,80),evaluate(72,144),evaluate(108,216,True)]
    assert abs(sets[-1][0]-sets[-2][0])<1.e-5
    assert abs(sets[-1][1]/sets[-2][1]-1)<.003
