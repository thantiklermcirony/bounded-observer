"""Advection replay. Python 3.10+ and NumPy. Units c=I=1."""
from math import cos, pi, sin, sqrt

import numpy as np


def close(value, expected, tol=5.e-12):
    error = np.max(np.abs(value-expected))
    assert error < tol, (value, expected, error)


def flow(z, shift):
    """Return (t,x) and Eulerian observables, evaluated in label variables."""
    t, a, b, c = z
    velocity = np.array([-.4*np.sin(a), .2*np.sin(a), 0])
    x = z[1:]+t*velocity
    gamma = 1/np.sqrt(1-velocity@velocity)
    J = 1-.4*t*np.cos(a)
    U = gamma*np.r_[1., velocity]
    rate = 1+.2*np.cos(b)
    n = (1+.1*np.cos(2*a))/(gamma*J)
    phase = rate*t/gamma + shift*np.sin(a+b)
    N = n*U
    T = n*(rate**2/2)*np.outer(U, U)
    return np.r_[t, x], np.r_[N, rate*N, T.ravel(), phase, U, rate]


def spacetime(z, shift):
    """Complex-step derivatives through the label map, then invert the map."""
    _, obs = flow(z, shift)
    h = 1.e-24
    shifted = [flow(z+1j*h*axis, shift) for axis in np.eye(4)]
    jac = np.stack([x.imag/h for x, _ in shifted], axis=1)
    grad = np.stack([f.imag/h for _, f in shifted], axis=1)@np.linalg.inv(jac)
    flux = grad[:24].reshape(6, 4, 4)
    close(np.trace(flux, axis1=1, axis2=2), np.zeros(6), 2.e-8)
    dphase = grad[24]
    U, rate = obs[25:29], obs[-1]
    close(U@dphase, rate)
    close(grad[25:29]@U, np.zeros(4))
    close(grad[-1]@U, 0.)
    P = dphase[1:]@dphase[1:] - dphase[0]**2 + rate**2
    return obs[:24], P


def dust():
    count = 0
    for t in [0., .8, 2., 2.49]:
        for a in [-2., -.1, 0., .6, 1.9]:
            for b in [.2, .8, 2.]:
                z = np.array([t, a, b, .75])
                std, _ = spacetime(z, 0.)
                tilt, _ = spacetime(z, 7.)
                close(std, tilt)
                count += 2
    print(f"PASS {count} spacetime points including shifted origins, all six divergences.")
    z = np.array([.8, -.1, .2, 0.])
    a, P = spacetime(z, 0.)
    b, Q = spacetime(z, 7.)
    close(a, b)
    assert Q > 100*P
    print(f"Spatial phase norm squared at one event: {P:.6f} -> {Q:.6f}, same fluxes.")
    for t in [0., 2., 2.49, 2.4999]:
        _, fields = flow(np.array([t, 0., 0., 0.]), 0.)
        J = 1-.4*t
        close(fields[0]*J, 1.1)
        print(f"At a=b=0, t={t:.4f}, Jacobian={J:.5f}, density={fields[0]:.1f}")


def symbol():
    # Form the rank-one Hessian by complex-step differentiation of its first
    # derivative. Test transverse motion and unrestricted clock gradients.
    rng = np.random.default_rng(93003)
    for _ in range(96):
        e, u, p = rng.standard_normal((3, 3))
        e = e/np.linalg.norm(e)
        speed, amp = rng.standard_normal(2)
        n, y = rng.uniform(.5, 1.5, 2)
        m, v = e@u, speed**2*(u@u)
        r = speed*(p@u-amp)
        s = 1j*1.e-25
        N = np.sqrt((1+s*m)**2-s*s*v)
        dN = ((1+s*m)*m-s*v)/N
        Y = ((1+s*m)*y+s*r)/N
        dY = (m*y+r-dN*Y)/N
        # An anharmonic rotor, f= -1 + y²/2 + y⁴/12.
        f = -1+Y**2/2+Y**4/12
        dL = n*(dN*f+N*(Y+Y**3/3)*dY)
        W = n*(1+y**2/2+y**4/4)
        K = n*(1+y**2)
        close(dL.imag/s.imag, W*v+K*r*r, 5.e-10)
    print("PASS 96 tilted principal forms, with arbitrary propagation and polarization.")


def probe(inertia, a, rate, steps=4096):
    # Integrate two freely exchanging angular momenta, independently of
    # the reduced pendulum solution. The small pointer inertia is J.
    J = inertia
    mu = J/(1+J)
    eps = a*mu*rate**2/4
    d = 4*eps/mu
    speed = (rate-sqrt(rate**2-d))/(1+J)
    loss = J*speed/rate
    B = speed*(1+J)
    close((B*B+d)/(2*B), rate)
    node, weight = np.polynomial.legendre.leggauss(64)
    period = (pi/rate)*np.sum(weight/np.sqrt(1-a*np.sin(pi*(node+1)/2)**2))

    def rhs(z):
        alpha, beta, p, q = z
        torque = eps*sin(alpha-beta)
        return np.array([p, q/J, -torque, torque])

    z = np.array([0., 0., rate, 0.])
    h = period/steps
    for j in range(steps):
        k1 = rhs(z)
        k2 = rhs(z+h*k1/2)
        k3 = rhs(z+h*k2/2)
        k4 = rhs(z+h*k3)
        z += h*(k1+2*k2+2*k3+k4)/6
        if j+1 in (steps//2, steps):
            alpha, beta, p, q = z
            close((p*p+q*q/J)/2+eps*(1-cos(alpha-beta)), rate**2/2)
            close(p+q, rate)
            if j+1 == steps//2:
                close(alpha-beta, pi)
                close(1-p/rate, loss)
                close(q/J, speed)
            else:
                close(alpha-beta, 2*pi)
                close(q/J, 0.)
    return period*rate/(2*pi), loss, speed/rate, J*speed


def main():
    dust()
    symbol()
    print("Probe rows at rate 1 and a=0.04")
    print("J/I     period/T0    max rate loss   max pointer speed   max pointer momentum")
    for J in [.1, .001, .00001]:
        T, loss, speed, p = probe(J, .04, 1.)
        print(f"{J:.0e}    {T:.8f}   {loss:.6e}    {speed:.8f}          {p:.6e}")
    for a in [.01, .16, .8]:
        for rate in [.8, 1.3]:
            probe(.002, a, rate)
    print("PASS 9 two-rotor integrations, conserved energy and momentum, period and peak.")


if __name__ == "__main__":
    main()
