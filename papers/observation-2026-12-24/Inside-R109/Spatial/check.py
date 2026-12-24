"""R109. Piecewise analytic evaluation of a C-infinity wave map. Python + NumPy."""
from math import sqrt, exp, sinh, cosh, tanh, asinh
import numpy as np

T0, width, k = 1., 8., 4/3
a = sqrt(2*k/3)
nodes, weights = np.polynomial.legendre.leggauss(128)


def bump(z):
    return np.exp(-1/(z*(1-z)))


def integral(z, power):
    return (z/2)*np.dot(weights, bump((nodes+1)*z/2)**power)


area = integral(1., 1)
eps = k*T0*integral(1., 2)/(area**2*width)


def pulse(u):
    z = u/width
    if z.real <= 0:
        return 0., 0., 0.
    if z.real >= 1:
        return 1., 0., eps
    return (integral(z, 1)/area, bump(z)/(area*width),
            k*T0*integral(z, 2)/(area**2*width))


def connection(metric, dg):
    # dg[i,j,k] = partial_i metric[j,k]
    return .5*np.einsum('am,bcm->abc', np.linalg.inv(metric),
                         dg+dg.swapaxes(0,1)-dg.transpose(1,2,0))


def data(T, x, sign, tilt):
    s, ds, lam = pulse(T-T0-x)
    phi, X = np.log(T/T0)/a, sign*s
    dX = sign*ds
    dY = tilt*np.exp(-X**3/6)*dX
    jac = np.array([[1/(a*T),0,0,0],[dX,-dX,0,0],[dY,-dY,0,0]])
    G = np.diag([1.,np.exp(-a*phi),np.exp(-a*phi+X**3/3)])
    dG = np.zeros((3,3,3),dtype=G.dtype)
    dG[0,1:,1:] = -a*G[1:,1:]
    dG[1,2,2] = X**2*G[2,2]
    slope = k*T0*(1+tilt**2)*ds**2
    r2 = T/T0
    e2 = r2*np.exp(2*(1+tilt**2)*lam)
    g = np.diag([-e2,e2,r2,r2])
    dg = np.zeros((4,4,4),dtype=g.dtype)
    dg[0] = g/T
    dg[0,:2,:2] += 2*slope*g[:2,:2]
    dg[1,:2,:2] = -2*slope*g[:2,:2]
    return g, connection(g,dg), G, connection(G,dG), jac


def residual(T,x,sign,tilt):
    g, gam, G, target, jac = data(T,x,sign,tilt)
    inv = np.linalg.inv(g)
    derivatives = np.zeros((4,4,4,4))
    Hess = np.zeros((3,4,4))
    step = 1.e-19
    for i in (0,1):
        arg = [T,x]
        arg[i] += 1j*step
        _, cg, _, _, cj = data(*arg,sign,tilt)
        derivatives[i] = cg.imag/step
        Hess[:,i,:] = cj.imag/step
    ric = (np.einsum('aabc->bc',derivatives)-np.einsum('caba->bc',derivatives)
           +np.einsum('aad,dbc->bc',gam,gam)-np.einsum('acd,dba->bc',gam,gam))
    pull = jac.T@G@jac
    stress = pull-.5*g*np.trace(inv@pull)
    einstein = ric-.5*g*np.trace(inv@ric)
    wave = np.einsum('ij,aij->a',inv,Hess-np.einsum('kij,ak->aij',gam,jac)
                     +np.einsum('abc,bi,cj->aij',target,jac,jac))
    return np.max(abs(einstein-k*stress)),np.max(abs(wave)),stress,g


def check_fields():
    worst = np.zeros(2)
    count = 0
    for tilt in (0.,.7):
        for T in (1.,3.,10.,19.):
            for z in np.linspace(-.1,1.1,25):
                x = T-T0-width*z
                plus,minus = (residual(T,x,i,tilt) for i in (1,-1))
                worst = np.maximum(worst,np.maximum(plus[:2],minus[:2]))
                for b,c in zip(plus[2:],minus[2:]):
                    assert np.max(abs(b-c))<1.e-12
                count += 2
    assert max(worst)<1.e-10, worst
    print(count,"Einstein and wave-map tests, absolute residuals < 1e-10")
    print("Opposite signs, same stress and metric for both target curves")


def orbit(n):
    # Integrate in T, independent of the momentum bounds in u.
    Ti = T0+1
    def rhs(T,state):
        x,chi,tau = state
        _,ds,lam = pulse(T-T0-x)
        velocity = tanh(chi)
        return np.array([velocity,k*T0*ds*ds*(1-velocity)-velocity/(2*T),
                         sqrt(T/T0)*exp(lam)/cosh(chi)])
    state = np.array([1.,0.,0.])
    def rk(T,y,h):
        A = rhs(T,y)
        B = rhs(T+h/2,y+h*A/2)
        C = rhs(T+h/2,y+h*B/2)
        D = rhs(T+h,y+h*C)
        return y+h*(A+2*B+2*C+D)/6
    T = Ti
    h = width/n
    while T-T0-state[0] < width:
        previous = state
        state = rk(T,state,h)
        T += h
        assert T-Ti <= width*(1+exp(2*eps))/2+h
    lo,hi = T-h,T
    for _ in range(48):
        mid = .5*(lo+hi)
        y = rk(T-h,previous,mid-(T-h))
        if mid-T0-y[0]<width:
            lo = mid
        else:
            hi = mid
    xe,chi,tau = y
    C = sqrt(mid/T0)*sinh(chi)
    assert sqrt(Ti/T0)*sinh(eps) < C < sqrt(mid/T0)*sinh(eps)
    for _ in range(n):
        state = rk(T,state,h)
        T += h
    expected = xe+2*T0*C*(sqrt(T/T0+C*C)-sqrt(mid/T0+C*C))
    assert abs(state[0]-expected)<1.e-10
    assert abs(state[1]-asinh(C/sqrt(T/T0)))<1.e-10
    return np.array([mid,xe,tau,chi,tanh(chi),C])


if __name__ == '__main__':
    check_fields()
    print("T0=1, width=8, kappa=4/3, X=+/-s, Y=0")
    print("Integrated wave loading epsilon = %.10g"%eps)
    coarse, fine = orbit(512),orbit(1024)
    assert max(abs(fine-coarse))<1.e-9
    print("Exit T, x, elapsed proper time, rapidity, speed, C")
    print(" ".join("%.10g"%v for v in fine))
    print("Recoil bounds and analytic post-wave geodesic passed")
