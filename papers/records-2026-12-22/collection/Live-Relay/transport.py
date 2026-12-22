"""Four-station null relays with calibrated incidence angles. Standard Python 3."""

from math import cos, exp, log, pi, sin, sqrt

START, WAIT, WIDTH = .025, .01, .05


def check(ok, what):
    if not ok:
        raise ArithmeticError(what)


def rk4(y, rhs, length, n):
    h = length/n
    for _ in range(n):
        def stage(rate, size):
            return tuple(a+size*b for a, b in zip(y, rate))
        k1 = rhs(y)
        k2 = rhs(stage(k1, h/2))
        k3 = rhs(stage(k2, h/2))
        k4 = rhs(stage(k3, h))
        y = tuple(a+h*(b+2*c+2*d+e)/6
                  for a,b,c,d,e in zip(y,k1,k2,k3,k4))
    return y


def run(p, q, L, n=24, W=WIDTH, defect=None):
    """Homothetic launch, U = J = w = g = 1. A static control uses R'' = defect."""
    P = p+q
    K = p*p+p*q+q*q
    H = sqrt((2+0.5/P**2+K)/3) if defect is None else 0.
    t0, wait = (START, WAIT) if H else (0., 0.)

    def motion(y):
        t,A,B,C,h,j,k,d,v = y
        if not H:
            return (1.,)+(0.,)*8
        theta = h+j+k
        l2 = (exp(p*d)/B)**2
        m2 = (exp(q*d)/C)**2
        b2 = l2*m2/P**2
        return (1., h*A, j*B, k*C, (1+p*p+q*q)/A**2-b2/2-theta*h,
                p*P/A**2+l2+b2/2-theta*j, q*P/A**2+m2+b2/2-theta*k,
                v, P*(1/A**2-b2)-p*l2-q*m2-theta*v)

    def axial(y):
        return tuple(y[1]*v for v in motion(y))

    def cross(y, z0, sign):
        # Integrate versus absolute X travel, evolving angle and frequency.
        def slope(state):
            base = state[:9]
            _,A,B,_,h,j,_,_,_ = base
            z,ang,E = state[9:]
            sn, cs = sin(ang), cos(ang)
            check(sign*sn > .3, "Horizontal shot outside aperture")
            R = p*z+(defect or 0.)*z*z/2
            Rz = p+(defect or 0.)*z
            dt = sign*B*exp(R)/sn
            rates = motion(base)+(cs/A, sn*((h-j)*cs-Rz/A),
                                  -E*(h*cs**2+j*sn**2))
            return tuple(dt*u for u in rates)

        # Shoot for the same height. The estimator below uses no p or q.
        def shot(offset):
            angle = sign*(pi/2+offset)
            end = rk4(y+(z0,angle,1.), slope, W, n)
            return end[9]-z0, angle, end

        lo, hi = -.25, .25
        check(shot(lo)[0] > 0 > shot(hi)[0], "Missing shooting bracket")
        for _ in range(44):
            mid = (lo+hi)/2
            dz, ai, end = shot(mid)
            if dz > 0:
                lo = mid
            else:
                hi = mid
        check(abs(dz) < 1e-12, "Missed receiver")
        af, E = end[10:]
        ci, cf = cos(ai)/sin(ai), cos(af)/sin(af)
        calibrated = end[1]/end[2]*cf - y[1]/y[2]*ci
        bare = cf-ci
        frequency_error = abs(end[2]*E*sin(af)/(y[2]*sin(ai))-1)
        return end[:9], calibrated, bare, frequency_error

    y = rk4((0.,1.,1.,1.,H,H,H,0.,0.), motion, t0, n)
    y = rk4(rk4(y,axial,L,n), motion, wait, n)
    y, top, bare_top, err_top = cross(y,L,1)
    y = rk4(y,motion,wait,n)
    y = rk4(rk4(y,axial,L,n), motion, wait, n)
    y, bottom, bare_bottom, err_bottom = cross(y,0.,-1)
    if H:
        t,A,B,C,h,j,k,d,v = y
        ell2 = (exp(p*d)/B)**2
        m2 = (exp(q*d)/C)**2
        density = ((A*B*C)**-2+v*v+A**-2+ell2+m2+ell2*m2/P**2)/2
        check(abs(h*j+h*k+j*k-K/A**2-density) < 2e-7, "Hamiltonian")
        check(abs(P*h-p*j-q*k-v) < 2e-7, "Momentum")
        budget = t0 + 3*wait + 2*L + W*(1+exp(p*L))
        check(2*H*budget < 1 and t <= ((1-2*H*budget)**(-.5)-1)/H,
              "Return outside comparison bound")
    return y[0], top+bottom, bare_top+bare_bottom, max(err_top,err_bottom), -bottom


def main():
    print("U=J=w=g=1, W=.05, first emission .025, waits .01 at three relays")
    print("   p     q     L    return      angle       error     bare bias   freq check")
    for p,q in ((.75,.25),(.25,.75),(1.5,-.5),(-.5,1.5),(0.,1.)):
        for L in (.05,.10):
            t,angle,bare,freq,_ = run(p,q,L)
            theory = WIDTH*p*(exp(p*L)-1)
            print(f"{p:5.2f} {q:5.2f} {L:5.2f} {t:9.6f} {angle:11.8f}"
                  f" {angle-theory:11.3g} {bare-theory:12.4g} {freq:11.3g}")
            check(abs(angle-theory) < 1e-9 and freq < 1e-9, "Angle or frequency")
    print("Refinement, p=.75, q=.25, L=.10")
    for n in (8,16,32,64):
        t,omega,_,err,_ = run(.75,.25,.1,n)
        print(f"n={n:2d}  return {t:.12f}  angle error "
              f"{omega-.75*WIDTH*(exp(.075)-1):.3g}  frequency error {err:.3g}")
    print("Static defect R(Z)=Z+Z^2/2, lower edge, predicted scaled bias -1/12")
    for W in (.12,.06,.03,.015):
        _,_,_,freq,recovered = run(1.,0.,.1,32,W,1.)
        scaled = (recovered-W)/W**3
        print(f"W={W:.3f}   inferred rate {recovered/W:.9f}"
              f"   bias/W^3 {scaled:.8f}   frequency error {freq:.3g}")
    check(abs(scaled+1/12) < .0001, "Static defect expansion")
    print("All checks passed.")


if __name__ == "__main__":
    main()
