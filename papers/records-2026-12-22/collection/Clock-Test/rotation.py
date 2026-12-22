"""Two-level stress discrimination with an initially thermal, subsequently isolated state."""
import math
from dataclasses import dataclass
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

K = 1.
C = .5
DELTA = 2.
BETA = math.log(3)/DELTA
ETA = math.tanh(BETA*DELTA/2)
E0 = DELTA/2*(1-ETA)

@dataclass(frozen=True)
class Case:
    name: str
    k: int
    basis: bool = False
    a: float = 1.
    b: float = 0.
    rest: float = 0.

CASES = (Case('fixed',0), Case('physical2',2), Case('physical4',4),
         Case('basis2',2,True), Case('basis4',4,True), Case('commuting',0,False,.5,.25),
         Case('mixed',2,False,.5,.25))

def initial(m,h):
    w = 2*C*h
    u = ((E0+m.rest+2*K*w**2)/(2*K)-h**2)/(2*h)
    return [0.,0.,0.,u,h,w,0.,0.,-ETA]

def fields(z,m):
    x,y,chi,u,h,w,rx,ry,rz = z
    V = math.exp(x+y)
    g = DELTA*math.exp(-m.a*x-m.b*y)
    sine, cosine = math.sin(m.k*x), math.cos(m.k*x)
    E = g/2*(1+sine*rx+cosine*rz)
    X = 0. if m.basis else g/2*m.k*(cosine*rx-sine*rz)
    return V,g,sine,cosine,E,X

def rhs(t,z,m):
    x,y,chi,u,h,w,rx,ry,rz = z
    V,g,sine,cosine,E,X = fields(z,m)
    # Longitudinal and transverse spatial Einstein equations.
    pz = (m.a*E-X)/V + 2*K*w*w
    pt = m.b*E/V + 2*K*w*w
    dh = -pz/(4*K)-1.5*h*h
    du = -pt/(2*K)-dh-u*u-h*h-u*h
    # Bloch precession in the specified material frame.
    ax,ay,az = g*sine,m.k*u if m.basis else 0.,g*cosine
    return (u,2*h,w,du,dh,-(u+2*h)*w,
            ay*rz-az*ry, az*rx-ax*rz, ax*ry-ay*rx)

def run(m,h=.25,end=.2,step=.03):
    def stop(t,z,m):
        return z[2]-end
    stop.terminal = True
    sol = solve_ivp(rhs,(0.,12.),initial(m,h),args=(m,),rtol=2.e-12,atol=2.e-14,
                    method='DOP853',max_step=step,events=stop,dense_output=True)
    assert sol.status==1 and min(sol.y[5])>0
    return sol

def phase(sol,q):
    t = brentq(lambda t: sol.sol(t)[2]-q,0.,sol.t[-1],xtol=1.e-18)
    z = sol.sol(t)
    return t,z,z[1]-q/C

def estimate(sol,spacing):
    # Forward derivatives of an eighth degree interpolant through observed phase ticks.
    ix = np.arange(9.)
    xx = [0.]
    dd = [0.]
    for v in ix[1:]:
        t,z,d = phase(sol,v*spacing)
        xx.append(z[0])
        dd.append(d)
    def derivative(values,n):
        wt = np.linalg.solve(np.vander(ix,increasing=True).T,np.eye(9)[n]*math.factorial(n))
        return wt@values/spacing**n
    return derivative(xx,1),derivative(dd,2),derivative(dd,3)

def predicted_derivatives(m,h):
    eta = 0. if m.basis else ETA
    u,w = initial(m,h)[3],initial(m,h)[5]
    v = u/w
    D = (1-m.a)*E0+m.rest
    Dx = -m.a*(D-m.rest) + DELTA*eta*m.k**2/2
    Dy = -m.b*(D-m.rest)
    pre = 2*K*w*w
    return np.array([v,D/pre,((v+2)*D+v*Dx+2*Dy)/pre])

REST = tuple(Case(f'rest{k}',k,rest=4.) for k in (0,2,4))
ALL = CASES+REST

def releases(m):
    return (.25,.5) if not m.rest else (.75,1.5)

def audit(sol,m,h0):
    # Check the constraint without using it to step the solution.
    for z in sol.sol(np.linspace(0.,sol.t[-1],241)).T:
        x,y,chi,u,h,w,rx,ry,rz = z
        V,g,sine,cosine,E,X = fields(z,m)
        rho = (E+m.rest)/V+2*K*w*w
        assert abs(h*h+2*h*u-rho/(2*K))<2.e-10
        assert abs(V*w-2*C*h0)<2.e-10
        assert abs(rx*rx+ry*ry+rz*rz-ETA*ETA)<2.e-10
        if m.rest:
            assert x>=0 and abs(m.a*E-X)<=E+m.rest+1.e-10
        if m.basis:
            assert np.linalg.norm([rx+ETA*sine,ry,rz+ETA*cosine])<2.e-10
        if m.name=='fixed' or m.basis:
            assert abs(y-2*chi)<2.e-10
            assert abs(x-E0/(8*K*h0*h0)*math.expm1(2*chi))<2.e-10

def static_d(m,alpha):
    # Static equilibrium at L=exp(alpha), beta=BETA*exp(alpha), A=1.
    gap = DELTA*math.exp(-m.a*alpha)
    p = 1/(1+math.exp(BETA*math.exp(alpha)*gap))
    return m.rest+(1-m.a)*gap*p

def kubo(m):
    # Independent Gauss quadrature of the thermal covariance.
    p = np.array([(1+ETA)/2,(1-ETA)/2])
    o = 0. if m.basis else DELTA*m.k/2
    D = np.array([[m.rest,o],[o,m.rest+(1-m.a)*DELTA]])
    Z = D-np.eye(2)*(p@np.diag(D))
    var = BETA*p@np.diag(Z)**2
    nodes,weights = np.polynomial.legendre.leggauss(24)
    value = 0.
    for s,w in zip((1+nodes)/2,weights/2):
        value += w*BETA*np.trace(np.diag(p**s)@Z@np.diag(p**(1-s))@Z)
    return value,var

def two_releases(m):
    slopes = []
    jerks = []
    for h in releases(m):
        sol = run(m,h,end=.02,step=.001)
        audit(sol,m,h)
        jet = predicted_derivatives(m,h)
        for spacing in (.001,.002):
            measured = np.array(estimate(sol,spacing))
            assert max(abs(jet-measured))<4.e-5
            v,curvature,jerk = measured
            J = (E0+m.rest)*(jerk-(v+2)*curvature)/(2*v)
            assert abs(J-(2*K*h*h)*(jerk-(v+2)*curvature))<1.e-8
        slopes.append((v,J))
        jerks.append(jerk)
    R = (slopes[0][1]-slopes[1][1])/(slopes[0][0]-slopes[1][0])
    eps = .00001
    S = (static_d(m,eps)-static_d(m,-eps))/(2*eps)
    thermal,diagonal = kubo(m)
    assert abs(S+m.a*(1-m.a)*E0+diagonal)<1.e-9
    witness = R-S-diagonal
    assert abs(R-S-thermal)<1.e-5
    assert abs(witness-(0. if m.basis else DELTA*ETA*m.k**2/2))<1.e-5
    return (*jerks,R,S,thermal,diagonal,witness)

def show(name,values):
    print(name,' '.join('0.00000' if abs(v)<.000005 else f'{v:.5f}' for v in values))

def main():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    print('case jerk1 jerk2 release_slope equilibrium_slope beta_covariance beta_diagonal_variance witness')
    for m in ALL:
        show(m.name,two_releases(m))
    print('case chi proper_time x y d area')
    for m in ALL:
        h = releases(m)[0]
        s1 = run(m,h,end=.27,step=.03)
        s2 = run(m,h,end=.27,step=.015)
        for sol in (s1,s2):
            audit(sol,m,h)
        for q in (.05,.10,.15,.20):
            t,z,d = phase(s2,q)
            t1,z1,d1 = phase(s1,q)
            assert max(abs(t-t1),np.max(abs(z-z1)),abs(d-d1))<2.e-9
            show(m.name,(q,t,z[0],z[1],d,math.exp(z[1])))
        if m.name=='physical4':
            _,z,_ = phase(s2,.26)
            V,_,_,_,E,X = fields(z,m)
            ratio = ((E-X)/V+2*K*z[5]**2)/(E/V+2*K*z[5]**2)
            assert ratio>1.
    print(f'physical4 at chi=0.26 total longitudinal pressure / density {ratio:.5f} (dominant bound fails)')
    print('All checks passed.')

if __name__=='__main__':
    main()
