"""Closed-sphere, two-location calculation. Lengths in r_d, speed of light one.
The waves see H_c and the response uses its cold Green function.
The analytic comparison in Errors.md bounds this substitution separately."""
import math
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import solve_ivp

w=1e-7
A=0.00080594
C=0.00034124
Y=10600
Nmax=47433
assert w*Nmax*(Nmax+2)<=225<w*(Nmax+1)*(Nmax+3)
logY=math.log(Y)
def channels(ns,d):
    # Covariances in orthonormal frames parallel transported along a geodesic.
    n=np.asarray(ns,dtype=float)[None,:]
    l=n*(n+2)
    h=(n+1)
    x=np.sqrt(w)*np.asarray(d,dtype=float)[:,None]
    c=np.cos(x)
    s=np.sin(x)
    t=h*x
    u=np.sinc(t/np.pi)/np.sinc(x/np.pi)
    # t<2 uses finite Taylor series about cos(x)=1. Use a stable half-angle.
    ix,jx=np.where(t<2)
    v=2*np.sin(x[ix,0]/2)**2
    L=l[0,jx]
    s2=np.where(t<2,1.,s*s)
    deriv=[u]
    for k in range(1,5):
        val=((c*u-np.cos(t)) if k==1 else
             (2*k-1)*c*deriv[-1]-(l-k*(k-2))*deriv[-2])/s2
        a=np.ones(len(ix))
        for j in range(k):
            a*=(L-j*(j+2))/(2*j+3)
        term=a.copy()
        for i in range(1,15):
            j=k+i-1
            term*=(-v/i)*(L-j*(j+2))/(2*j+3)
            a+=term
        val[ix,jx]=a
        deriv.append(val)
    _,f,g,j,q=deriv
    vv=2/l
    vh=-3*np.sqrt(2)/(l*(l-3))
    hh=9/(l*(l-3)**2)
    return np.stack([vv*(c*f-s*s*g),vv*f,
            vh*np.sqrt(2/3)*(s**3*j-2*c*s*g),-vh*np.sqrt(2)*s*g,
            hh*(2*s**4*q-8*c*s*s*j+(4*c*c+2)*g)/3,
            2*hh*(c*g-s*s*j),2*hh*g],axis=0)
mult=np.array([1,2,2,4,1,2,2])

def coupled(n,m,j):
    a,b,l=n*(n+2.),m*(m+2.),j*(j+2.)
    e=(a+b-l)/2
    return (2*e+9*((e-2)*e-a*b/3)/((a-3)*(b-3)))/np.sqrt(a*b)
def via_spectrum(n,m,d):
    j=np.arange(abs(n-m),n+m+1,2,dtype=float)
    h=j+1
    x=np.sqrt(w)*np.asarray(d)[:,None]
    z=np.sinc(h*x/np.pi)/np.sinc(x/np.pi)
    return z@(h*coupled(n,m,j)**2/((n+1)*(m+1)))

def check_channels():
    ds=np.array([0,1e-4,.1,.75,1,1.5,4.5,10,350,1600,3842])
    for n,m in [(2,2),(2,5),(3,4),(5,5),(9,24),(40,900),(10000,23456),(47433,47433)]:
        a,b=np.moveaxis(channels([n,m],ds),2,0)
        s=mult@(a*b)
        r=via_spectrum(n,m,ds)
        assert np.max(abs(s-r))<1.e-10,(n,m,s-r)
        assert abs(s[0]-(4/3+7.2/((n*(n+2)-3)*(m*(m+2)-3))))<1.e-11

def reference(ns,stops,step,rerr):
    # Use x = 1/sqrt(y) and Gauss nodes on short panels. Ends include all stops.
    n=np.asarray(ns,dtype=float)
    k=np.sqrt(w*n*(n+2))
    oi=1/math.sqrt(Y)
    a,b=roots_legendre(10)
    xs=[]
    weights=[]
    start=oi
    for y in stops:
        end=1/math.sqrt(y)
        xx=np.linspace(start,end,int(np.ceil((end-start)/step))+1)
        xs.append((xx[1:,None]+xx[:-1,None]+a*np.diff(xx)[:,None])/2)
        weights.append(b*np.diff(xx)[:,None]/2)
        start=end
    x=np.vstack(xs).ravel()
    df=np.vstack(weights).ravel()*2/x
    def rhs(t,z):
        r,s,p=z[:len(n)],z[len(n):-1],z[-1]
        W=2*k/math.sqrt(C+A*t**6)
        rho=1.5*C/(C+A*t**6)
        return np.r_[W*s,-4*s/t-W*r,2/t*(rho*(1-p)-p)]
    sol=solve_ivp(rhs,(oi,start),np.r_[np.ones_like(n),np.zeros_like(n),.6],
        t_eval=np.r_[x,start],method='DOP853',rtol=rerr,atol=rerr*1e-3)
    assert sol.success
    return x,df,sol.y[len(n):-1,:-1],sol.y[-1,:-1]

def gram(x,df,z,p,y):
    # Cold impulse G(t_f,s) = p(t_f) - p(s) e^(s-t_f) H_c(t_f)/H_c(s).
    inv=1/math.sqrt(y)
    end=x<inv
    val=solve_ivp(lambda t,q:2/t*(1.5*C/(C+A*t**6)*(1-q)-q),
                 (1/math.sqrt(Y),inv),[.6],rtol=1e-12,atol=1e-14,method='DOP853')
    assert val.success
    T=x[end]
    g=val.y[0,-1]-p[end]*(T/inv)**2*np.sqrt((A+C*y**3)/(A+C/T**6))
    assert g.min()>-1e-11 and g.max()<=.600000001
    b=z[:,end]*np.sqrt(df[end]*np.maximum(g,0))
    return b@b.T

def corr(ns,ds,mat,spectra):
    # Per initial point variance squared, with spatial monopole removed.
    # Inputs have shape (N spectra, N active n). Return epoch x spectrum x distance.
    l=ns.astype(float)*(ns+2.)
    K=channels(ns,ds)
    qs=2*(2+6/(l-3))**2/(ns+1.)**2
    data=[]
    for I in mat:
        M=I*I
        out=[]
        for pp in spectra:
            J=K*pp
            b=J.reshape(-1,len(ns))
            peak=np.einsum('ij,ij->i',b,b@M)
            mono=np.sum(qs*pp**2*M.diagonal())
            out.append(2*(mult@peak.reshape(7,len(ds)))-mono)
        data.append(out)
    return np.array(data)
def modes(h):
    return np.arange(max(h//2,2),Nmax+1,h,dtype=int)
def priors(n):
    k=np.sqrt(w*n*(n+2.))
    # Equal-per-log, equal-per-k and equal-per-state. Common smooth cutoff.
    taper=(1-(k/15)**2)**2
    spec=[taper/k,taper,k*k*taper,k*k,k*k*(1-(k/10)**2).clip(min=0)**2]
    p=np.array(spec)
    return p/p.sum(axis=1)[:,None]
def run(h=80,ds=None,stops=(1060,1),step=.003,rtol=2.e-10):
    if ds is None:ds=np.arange(0,2.001,.01)
    n=modes(h)
    x,df,z,p=reference(n,stops,step,rtol)
    mats=[gram(x,df,z,p,y) for y in stops]
    return corr(n,ds,mats,priors(n))

if __name__=='__main__':
    check_channels()
    print('Real-space channels agree with independent spectral sums at 88 pairs within 1e-10.')
    a=run()
    for row in a:
        for v in row:
            u=v/v[0]
            print('%.8f'%v[0],np.round(u[[70,85,100,115,130]],6),np.where((np.diff(v)[:-1]>0)&(np.diff(v)[1:]<0))[0]+1)
