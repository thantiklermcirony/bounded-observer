"""Jacobi trace and clock transfer on exact round spatial harmonics.
Numerical evolution uses only the smooth expansion proxy in the time coefficients."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from math import log, sqrt, sin, cos
A,C,W,Y=.00080594,.00034124,1e-7,10600
def H(y):return np.sqrt((A/y**2+C*y)/W)
def Hp(y):return (A/y**2-C*y/2)/W # derivative in eta
def traj(n,vel=0,tol=4e-13):
    l=n*(n+2)
    def rhs(N,v):
        h=H(Y*np.exp(-N))
        r,z,_=v
        return z*sqrt(l)/h,-2*z-r*sqrt(l)/h,1/h
    sol=solve_ivp(rhs,(0,log(Y)),(1,vel,0),dense_output=True,method='DOP853',
                  rtol=tol,atol=tol*1e-3,max_step=.045)
    assert sol.success
    return sol.sol

def trace(n,z,sol,nodes=56):
    l=n*(n+2)
    y=1+z
    N=log(Y/y)
    end=log(Y)
    v,w=roots_legendre(nodes)
    Ns=np.r_[end,(end+N)/2-v*(end-N)/2,N]
    R,p,s=sol(Ns)
    r=-R/(l-3)
    rp=-p*sqrt(l)/(l-3)
    u=s[0]-s
    x=u[-1]
    h=H(Y*np.exp(-Ns))
    hp=Hp(Y*np.exp(-Ns))
    du=w*(end-N)/2/h[1:-1]
    def integ(f):return du@f[1:-1]
    assert abs(sum(du)-x)<5e-13
    # Exact discrete frequency law on a single unperturbed great circle.
    q=np.arange(-n,n+1,2)
    T=3*rp/l
    Tp=-2*h*T-3*r
    Wp=-2*rp-2*hp*T-2*h*Tp
    e=np.exp(1j*np.outer(u,q))
    g=np.outer(T,q*q-l/3)*e
    Q=(2*np.outer(r,1-q*q)-2j*(l-3)/l*np.outer(rp,q))*e-h[:,None]*g
    d1=-integ(np.sin(x-u)[:,None]*(np.cos(u)[:,None]*g+np.sin(u)[:,None]*Q))
    B=d1/sin(x)
    Z=integ(g)
    boundary=(-1j*np.outer(T,q)-Tp[:,None])*e
    Zlong=boundary[-1]-boundary[0]-integ(Wp[:,None]*e)
    # For a zonal wave centred on this observer also use exact areal radius.
    hrr=(6/l*np.outer(r,q*q-l/3)*e).mean(axis=1)
    alt=-cos(x)*integ(hrr)/2-sin(x)*hrr[-1]/4
    err1=np.max(abs(Z-Zlong))
    err2=abs(d1.mean()-alt)/sin(x)
    assert err1<5e-12 and err2<2e-12,(n,z,err1,err2)
    t=cos(x)/sin(x)/h[-1]
    D=B+(1-t)*Z
    counts=2*B-g[-1]/h[-1]-(2*t+hp[-1]/h[-1]**2)*Z
    # Source shift from the inferred clock
    return x,np.stack((Z,B,D,counts,Z/h[-1])),(err1,err2)
def rms(T):return np.sqrt(np.mean(abs(T)**2,axis=1))
def inverse(n,z,sol,nodes=18):
    v,w=roots_legendre(nodes)
    def obs(t):
        _,(_,_,d,c,_),_=trace(n,t,sol)
        return (1+t)*(2*d-c)/H(1+t)
    calc=sum(b*obs((1+a)*z/2) for a,b in zip(v,w))*z/2/(1+z)**2
    t=trace(n,z,sol)[1][-1]
    return np.max(abs(calc-t))
SAMPLE=[2,4,8,16,32,64,128,256,512,1024,2048,4096]
def chart():
    rows=[]
    for n in SAMPLE:
        sol=traj(n)
        rows.append([n]+[(rms(trace(n,z,sol,80)[1])[:4]*1e6).round(9).tolist()
                      for z in (.38,.51,.61)])
    return rows
if __name__=='__main__':
    print('Smooth H proxy, round geometry. Standing initial marker, rms per unit input x 1e6.')
    print('    n  z=0.61     Z           B           D           counts')
    rows=chart()
    for n,_,_,r in rows:
        print('%5d        %11.6f %11.6f %11.6f %11.6f'%((n,)+tuple(r)))
        assert r[-1]<460
    err=np.zeros(4)
    for n in (2,9,90,540,1800,4096):
        for vel in (0,.8):
            sol=traj(n,vel)
            for z in (.2,.61,.75):
                _,v,errors=trace(n,z,sol,80)
                _,v2,_=trace(n,z,traj(n,vel,7e-14),112)
                err=np.maximum(err,[*errors,np.max(abs(v-v2)),inverse(n,z,sol,30)])
    print('Max |short - longitudinal|, |B - areal radius|, refinement, inverse clock:')
    print(' '.join('%.4g'%a for a in err))
    assert err.max()<5e-12
