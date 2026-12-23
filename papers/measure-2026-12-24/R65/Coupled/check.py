"""Wave-loaded response. Radial Gauss integration, cubic shells, nonlinear checks."""
from math import pi
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre

def material(v):
    return 15/16+(2-v)**3/16+(v-1)**2/256, 3*v*((2-v)**3/16+1/256)

def band(n):
    x,w=roots_legendre(n)
    k=1.5+x/2
    return k,w*k**3/(4*pi*pi),np.full(n,2/15)

def lattice(R):
    # Cube L=2 pi R. Group complete shells by norm.
    I=np.arange(-2*R,2*R+1,dtype=np.int64)**2
    r=I[:,None,None]+I[None,:,None]+I[None,None,:]
    n=np.bincount(r.ravel())
    J=np.where((n>0)&(np.arange(n.size)>=R*R)&(np.arange(n.size)<=4*R*R))[0]
    f=np.bincount(r.ravel(),weights=np.broadcast_to(I[:,None,None]*(I[:,None,None]-I[None,:,None]),r.shape).ravel())
    k=np.sqrt(J)/R
    return k,k*n[J]/(2*pi*R)**3,f[J]/(n[J]*J**2)

def window(v):
    return (4*(v-1)*(2-v))**4

def linear(grid, printout=True):
    k,w,c4=grid
    def rhs(v,z):
        tau,r,p,t,u=z[:5]
        A,B,C,X,Y,Z,U,W,H=z[8:].reshape(9,-1)
        E,S=material(v)
        b=v**(4/3)
        rate=1/(v*np.sqrt(3*(v*E+w@(C+b*A)/2)))
        J=S+2*b*(w@A)/3
        dot=[1,p,-J*r+b*((w*c4)@X)-b*tau*tau,u,
             -J*t+b*((w*c4)@U)-1.5*v*(2-v)**3*(v-1)**2,
             window(v)*r*r,window(v)*r*t,window(v)*t*t]
        moments=[2*B,C-b*A,-2*b*B,
                 2*Y,Z-b*X+2*b*r*A,-2*b*Y+4*b*r*B,
                 2*W,H-b*U+2*b*t*A,-2*b*W+4*b*t*B]
        return rate*np.r_[dot,(k*np.array(moments)).ravel()]
    y=np.zeros((9,len(k)))
    y[0]=y[2]=.5
    o=solve_ivp(rhs,[1,2],np.r_[np.zeros(8),y.ravel()],rtol=2e-13,atol=1.e-16,
                dense_output=True,method='DOP853',max_step=1/32)
    assert o.success
    tau,r,p,t,u,rr,rt,tt=o.y[:8,-1]
    proj=rt/tt
    R=rr-rt*proj
    gain=3*R/(2*pi)
    A,B,C,X,Y,Z,U,W,H=o.y[8:,-1].reshape(9,-1)
    assert np.max(abs(A*C-B*B-.25))<1e-12
    assert max(np.max(abs(A*Z+C*X-2*B*Y)),np.max(abs(A*H+C*U-2*B*W)))<1e-12
    assert R>0 and tt>0 and 0<tau<.35
    if printout: print('energy %.8f  tau %.9f  r %.9e  t %.9e  lambda %.8f  R %.8e  gain %.8e'%(w.sum()/2,tau,r,t,proj,R,gain))
    def drive(v):
        y=o.sol(v)
        return -window(v)*(y[1]-proj*y[3])
    return gain,drive,o.sol

def discrete_modes(R):
    v=np.arange(-2*R,2*R+1)
    xyz=np.stack(np.meshgrid(v,v,v,indexing='ij'),axis=-1).reshape(-1,3)
    xyz=np.unique(np.abs(xyz),axis=0)
    k=np.linalg.norm(xyz,axis=1)/R
    keep=(1<=k)&(k<=2)
    f=(2**np.sum(xyz!=0,axis=1))[keep]
    k=k[keep]
    return k,k*f/(2*pi*R)**3,(xyz[keep]/(k*R)[:,None])**2

def trajectory(grid,e,K,beta,drive):
    # Distinct angular modes, nonlinear center and oscillator covariances.
    k,w,N=grid
    T=np.array([2.,-1.,-1.])/3
    def rhs(v,z):
        x,p=z[:3],z[3:6]
        sig,P=z[6:8]
        A,B,C=z[9:].reshape(3,-1)
        E,S=material(v)
        b=v**(4/3)*np.exp(-2*x)
        bN=N@b
        g,dg={-1:(np.cosh,np.sinh),0:(lambda x:1.,lambda x:0.),1:(np.cos,lambda x:-np.sin(x))}[K]
        f=g(sig)
        W=e**2*b*np.array([f*f,1,1])
        bias=1.5*v*(2-v)**3*(v-1)**2*beta*e**4
        D=v*E+(p@p+P*P+S*(x@x)+W.sum()+w@(C+bN*A))/2+bias*x[0]
        force=W+b*(N.T@(w*A))
        dx=force-force.mean()-S*x-bias*T
        return np.r_[p,dx,P,-e**2*b[0]*f*dg(sig),-drive(v)*(x[0]-x[2])/e**4,
                     (k*np.array([2*B,C-bN*A,-2*bN*B])).ravel()]/(v*np.sqrt(3*D))
    y=np.zeros((3,len(k)))
    y[0]=y[2]=.5
    z=np.zeros(9);z[7]=e
    o=solve_ivp(rhs,[1,2],np.r_[z,y.ravel()],method='DOP853',max_step=1/40,
                rtol=2.e-12,atol=5.e-16)
    assert o.success
    return o.y[8,-1]

if __name__=='__main__':
    print('No waves, then continuum band at 12 and 32 Gauss nodes')
    linear((np.array([1.]),np.array([0.]),np.array([0.])))
    g0=linear(band(12))[0]
    g,W,Y=linear(band(32))
    assert abs(g/g0-1)<1e-9
    print('Cubic radii 3, 6, 12, 24')
    for R in [3,6,12,24]: linear(lattice(R))
    print('Independent nonlinear discrete check at radius 3, signed phase fraction in units of 2 pi/3')
    gg,D,_=linear(lattice(3),False)
    for K,beta in [(-1,1),(0,1),(1,-1)]:
        vals=[trajectory(discrete_modes(3),e,K,beta,D)*3/(2*pi*gg) for e in (1/8,1/16,1/32)]
        print('K = %2d  bias = %2d    '%(K,beta)+'   '.join('%.6f'%z for z in vals))
        assert abs(vals[2]-K)<.03 and abs(vals[2]-K)<.11*abs(vals[0]-K)
    print('Checks use floating point. Convergence in the paper uses an analytic rank argument.')
