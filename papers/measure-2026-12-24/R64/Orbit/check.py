"""R64 classical orbit and variational checks. Floating point diagnostics only."""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np
from fractions import Fraction as Q
from numpy.linalg import norm
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import roots_legendre

if not __debug__:
    raise RuntimeError("Use assertions")

# Columns span the physical trace-free plane.
E = np.array([[1.,1.],[-1.,1.],[0.,-2.]])/np.sqrt([2.,6.])
eye = np.eye(6)
J = np.vstack((eye[3:],-eye[:3]))
levels = np.arange(-1,2)
L = 1/16


def no_correction():
    # Rational margins in the longitudinal non-return argument.
    T = Q(".4")
    A = Q(3,16)
    # Cycle's 0 < tilt < 10^-6 and a=1/32
    a,t = Q(1,32),Q(1,10**6)
    assert (a+t)**2+t*t+a*a < Q(".045")**2
    assert Q(12,108)<Q(1,8)
    zp = Q(1,16)+Q(1,256)
    max_d = Q(".045")*(24*Q(1,4)+18*zp)
    assert max_d<Q(".325") and T*max_d**2<Q(".043")
    b = A*T*T/2
    gap = (1-2*b)**2/4-(T+T/2)**2/2
    size = (1+b)**2/2+(T+T/2)**2/2
    assert gap>Q(".055") and size<Q(".70")
    # exp(x) <= 1/(1-x), 0 <= x < 1
    assert size**2*Q(".043")/(1-size*Q(".043")) < Q(".022")
    print("Rational margins passed for strict covariance mismatch without compensation.")


def mass(V,e):
    return V*(1-L+L*(2-V)**3)+e**2*(1+3*V**(4/3))/2


def speed(V,e):
    return V*np.sqrt(3*mass(V,e))


def gauss(N):
    roots,W = roots_legendre(N)
    s,W = (1+roots)/2,W/2
    V = s+1
    tau = s*((1/speed(1+s[:,None]*s,0))@W)
    k = W/speed(V,0)
    gate = s**4*(1-s)**4
    bias = 1.5*V*(1-s)**3*s*s
    c = (k@(gate*bias*s))/(k@(gate*bias))
    z = gate*(s-c)
    g = k*V**(4/3)*tau**2/2
    def moment(l):
        return g@np.expm1(-2*l*z)
    a = 1/32
    f = lambda t: moment(-a)+moment(a+t)-2*moment(-t)
    t = brentq(f,0,a/2,xtol=1e-19)
    h = 3*(moment(-a)-moment(-t))/(2*np.pi)
    return c,t,h,f(0)/h


center,tilt,gamma,unaligned = gauss(96)
assert np.allclose(gauss(64),(center,tilt,gamma,unaligned),rtol=1e-8,atol=1e-15)
assert abs(center-.4617925776876)<2e-14
assert abs(tilt-3.2397412e-7)<9e-15
assert abs(gamma-6.267276734061e-8)<1e-20
assert abs(unaligned)>1e-6
ell = np.array([1/32+tilt,-tilt,-1/32])
N = np.array([np.roll(ell,-i) for i in range(3)])@E
n = norm(ell)
direction = N/n
ee = direction[:,:,None]*direction[:,None,:]


def pulse(V,e):
    # Complex-analytic in V near the orbit. Dot means d/d(tau_e).
    D = mass(V,e)
    R = speed(V,e)
    Dv = 1-L+L*(2-V)**3-3*L*V*(2-V)**2+2*e**2*V**(1/3)
    s = V-1
    a,b = s*(1-s),1-2*s
    z = a**4*(s-center)
    zv = 4*a**3*b*(s-center)+a**4
    zvv = (12*a**2*b**2-8*a**3)*(s-center)+8*a**3*b
    v = n*R*zv
    d = n*(R**2*zvv+1.5*V*(2*D+V*Dv)*zv)
    B = 1-v*v/(2*D)
    Bdot = -v*d/D+v*v*R*Dv/(2*D**2)
    m = Bdot/(2*B)-v*d/(2*D)
    return z,v,d,B,m


def control(V,e,mode):
    D = mass(V,e)
    R = speed(V,e)
    z,v,d,B,m = pulse(V,e)
    mdot = R*pulse(V+1j*1e-18,e)[-1].imag/1e-18
    A = 3*V*L*(2-V)**3
    b = e**2*V**(4/3)
    iso = A+2*b
    C = (iso-mdot+m*m)/B
    x,p,dp = z*N,v*direction,d*direction
    ex = np.exp(-2*x@E.T)
    C0 = .5*(b*(3-ex.sum(1))-A*(x*x).sum(1)-v*v)
    C1 = -dp-A*x+b*ex@E
    C2 = 2*b*(np.eye(2)-E.T@(ex[:,:,None]*E))
    if mode == "full":
        C2 += (C+d*d/(2*D)-iso)*ee
    elif mode == "none":
        C2 *= 0.
    else:
        assert mode == "isotropic"
    return D,R,x,p,dp,C0,C1,C2


def dot(a,b):
    return np.sum(a*b,axis=1)


def rhs(V,state,e,mode,K,beta):
    # Three independent nonlinear states. No constraint to follow the
    # designed paths. Final two slots propagate common reference integrals.
    Y = state[:-2].reshape(3,45)
    dY = np.empty_like(Y)
    x,sigma,p = Y[:,:2],Y[:,2],Y[:,3:6]
    D0,R0,x0,p0,dp0,C0,C1,C2 = control(V,e,mode)
    dx = x-x0
    dp = p-np.column_stack((p0,np.full(3,e)))
    A = 3*V*L*(2-V)**3
    b = e**2*V**(4/3)
    u = x@E.T
    ex = np.exp(-2*u)
    force = 1.5*beta*e**4*V*(2-V)**3*(V-1)**2
    if K == 1:
        w,wp,wpp = -np.sin(sigma)**2,-np.sin(2*sigma),-2*np.cos(2*sigma)
    elif K == -1:
        w,wp,wpp = np.sinh(sigma)**2,np.sinh(2*sigma),2*np.cosh(2*sigma)
    else:
        w = wp = wpp = 0.
    curv = b*ex[:,0]/2
    extra = curv*w+force*u[:,0]
    quad = (C2@dx[:,:,None])[:,:,0]
    D = (V*(1-L+L*(2-V)**3)+A*dot(x,x)/2+b*ex.sum(1)/2
         +dot(p,p)/2+C0+dot(dx,C1+quad/2)+extra)
    assert D.min()>0.8
    R = V*np.sqrt(3*D)
    gradient = np.empty((3,6))
    gradient[:,:2] = A*x-b*ex@E+C1+quad+(force-2*curv*w)[:,None]*E[0]
    gradient[:,2] = curv*wp
    gradient[:,3:] = p
    dY[:,:6] = gradient@J.T/R[:,None]
    hessian = np.zeros((3,6,6))
    hessian[:,3:,3:] = np.eye(3)
    hessian[:,:2,:2] = (A*np.eye(2)+2*b*(E.T@(ex[:,:,None]*E))+C2
                        +(4*curv*w)[:,None,None]*np.outer(E[0],E[0]))
    hessian[:,:2,2] = hessian[:,2,:2] = (-2*curv*wp)[:,None]*E[0]
    hessian[:,2,2] = curv*wpp
    hessian -= gradient[:,:,None]*gradient[:,None,:]/(2*D[:,None,None])
    F = Y[:,6:42].reshape(3,6,6)
    dY[:,6:42] = (J@hessian@F/R[:,None,None]).reshape(3,36)
    dY[:,42] = V/R
    dY[:,43] = dot(p,dY[:,:3])-2*D/R
    # Relative action, with endpoint p_ref . (q-q_ref) subtracted.
    # Expand around the exact flat path to avoid order-one subtraction.
    du = dx@E.T
    nonlinear = (.5*dot(dp,dp)+.5*dot(dx,A*dx+quad)+extra+
                 b*dot(np.exp(-2*x0@E.T),np.expm1(-2*du)+2*du)/2)
    dqdot = dY[:,:3]-(p-dp)/R0
    dY[:,44] = dot(dp,dqdot)+((np.sqrt(D)-np.sqrt(D0))**2-nonlinear)/R0
    return np.r_[dY.ravel(),1/R0,(dot(p0,p0)[0]+e*e-2*D0)/R0]


def run(e,mode="full",K=0,beta=0,step=1/20,illustrate=False):
    y = np.zeros((3,45))
    y[:,5] = e
    y[:,6:42] = eye.ravel()
    grid = np.linspace(1,2,41)
    out = solve_ivp(rhs,(1,2),np.r_[y.ravel(),0.,0.],args=(e,mode,K,beta),
                    t_eval=grid,method="DOP853",rtol=2e-13,atol=2e-15,max_step=step)
    assert out.success
    Y = out.y[:-2].T.reshape(len(grid),3,45)
    for V,block in zip(grid,Y):
        assert np.max(norm(block[:,:2]-pulse(V,e)[0]*N,axis=1))<1e-4
    f = Y[-1,:,6:42].reshape(3,6,6)
    assert np.max(abs(f.transpose(0,2,1)@J@f-J))<2e-12
    Yend = Y[-1]
    ds = Yend[:,2]-e*out.y[-2,-1]
    relative = Yend[:,43]-out.y[-1,-1]-e*ds
    assert max(abs(relative-Yend[:,44]))<3e-13
    if K==beta==0:
        for V,tau,block in zip(grid,out.y[-2],Y):
            z,v,*_ = pulse(V,e)
            target = np.column_stack((z*N,[e*tau]*3,v*direction,[e]*3))
            assert np.max(abs(target-block[:,:6]))<2e-13
        assert np.ptp(Yend[:,42])<2e-13 and np.ptp(Yend[:,43])<2e-13
        a,W = roots_legendre(80)
        V = 1.5+a/2
        assert abs(Yend[0,42]-W@(V/speed(V,e))/2)<2e-13
        if e in (0,1/8) and mode=="full" and step==1/20:
            # Perturb the launch itself, check all 3 integrated derivatives.
            d = np.array([1.,2.,3.,-2.,2.,1.])/5
            delta = 1e-5
            displacements = []
            for sign in (1,-1):
                alt = y.copy()
                alt[:,:6] += sign*delta*d
                trial = solve_ivp(rhs,(1,2),np.r_[alt.ravel(),0.,0.],
                                  args=(e,mode,K,beta),method="DOP853",
                                  rtol=2e-13,atol=2e-15,max_step=step)
                assert trial.success
                displacements.append(trial.y[:-2,-1].reshape(3,45)[:,:6])
            numeric = (displacements[0]-displacements[1])/(2*delta)
            assert np.max(abs(numeric-f@d))<2e-10
        cov = f@f.transpose(0,2,1)
        return np.array([norm(f[0]-f[1]),norm(cov[0]-cov[1])])
    # The classical anchored carrier at the reference center. No packet
    # covariance, prefactor, or finite-h fidelity is inferred here.
    anchor = Yend[:,44]-dot(Yend[:,:2],Yend[:,3:5])-ds*(Yend[:,5]-e)
    angle = (anchor-anchor[1])/(gamma*e**4)
    if illustrate:
        raw = (Yend[2,43]-Yend[1,43])/(gamma*e**4)
        print("At epsilon=1/8, K=1, beta=0, j=1 minus 0: raw action %.2f rad, anchored %.2f rad."
              % (raw,angle[2]))
        assert raw>2.35 and angle[2]<2.0
    return max(abs(angle-levels*K*2*np.pi/3))


no_correction()
print("Independent quadrature: c=%.12f t=%.8e gamma=%.9e" % (center,tilt,gamma))
print("Uncorrected t=0 absolute leading spacing defect %.5e rad" % abs(unaligned))
print("Flat, unbiased. Pairwise endpoint Frobenius differences in F and F F^T.")
print("epsilon   Hessian         F             F F^T")
for e in (0.,1/128,1/64,1/8,1.):
    for kind in ("full","isotropic","none"):
        d = run(e,kind)
        print(f"{e:9.7f}  {kind:10}  "+'    '.join("<2e-12" if x<2e-12 else f"{x:.5e}" for x in d))
        if e==0:
            if kind=="full":
                assert max(d)<2e-12
            else:
                assert min(d)>1e-9
        if kind=="full" and e==1/128:
            last = d
        if kind=="full" and e==1/64:
            assert max(abs(d/last-2))<.01
        if e==1/8:
            assert max(abs(d-run(e,kind,step=1/40)))<2e-12
print("Flat paths and elapsed times matched. Symplectic defects below 2e-12.")
print("Centered launch differences along one direction matched F at epsilon=0,1/8.")
run(1/8,K=1,illustrate=True)
print("Maximum classical anchored angle error (rad), beta in {-1,0,1}.")
print("epsilon   K=-1        K=0         K=1")
for e in (1/8,1/16,1/32,1/64):
    errors = np.array([max(run(e,K=K,beta=b) for b in (-1,0,1)
                           if K or b) for K in (-1,0,1)])
    print(f"{e:8.6f}  "+"  ".join(f"{v:.4e}" for v in errors))
    if e<1/8:
        assert max(abs(prev/errors-4))<.45
    prev = errors
print("Classical integration and tangent maps only. No quantum success estimate.")
