"""Self-gravitating decay history with independent Friedmann and acceleration tests."""
from math import exp, sqrt

import numpy as np
from numpy.polynomial import chebyshev as ch
from numpy.polynomial.legendre import leggauss

# 8 pi G/3=1, flat, Lambda=0, a(0)=H(0)=1.
T, m, d, stable, excited = 4., .25, .75, .1, .9
limit = d*d/2  # M=1


def unit(n):
    x, w = leggauss(n)
    return (1+x)/2, w/2


def recoil(n):
    # Contact law in the rest frame. At fixed K the photon interval has width p.
    x, w = unit(n)
    K = limit*x*x
    p2 = K*(2*m+K)
    w *= x*np.sqrt(p2)*(d*d-2*K)**2
    return K, p2, w/w.sum()


def rates(t, n):
    g, w = unit(n)
    g = .5+2*g
    N = excited*np.exp(-t[:, None]*g)
    return N@w, N@(g*w)


def spectral(degree):
    # Indefinite integral and derivative of each cardinal polynomial on [0,T].
    x = -np.cos(np.arange(degree+1)*np.pi/degree)
    t = T*(x+1)/2
    C = np.linalg.inv(ch.chebvander(x, degree))
    J = ch.chebval(x, ch.chebint(C, lbnd=-1, scl=T/2)).T
    D = ch.chebval(x, ch.chebder(C, scl=2/T)).T
    K, p2, w = recoil(24)
    N, injection = rates(t, 24)
    events = J*injection
    assert np.max(np.abs(events.sum(axis=1)+N-excited)) < 1.e-11

    # Solve b'=3 sqrt(a^3 rho)/2 by iterating the integral on the whole mesh.
    # Here each column is an emission time, each row an observation time.
    # Integrated polynomial weights implement the upper limit of each row.
    b = 1+1.5*t
    for _ in range(60):
        a = b**(2/3)
        r = a[None, :]/a[:, None]
        photons = (events*r).sum(axis=1)*((d-K)@w)
        E = np.sqrt(m*m+r[:, :, None]**2*p2)
        daughter = (events*(E@w)).sum(axis=1)
        total = stable+N+photons+daughter
        updated = 1+1.5*J@np.sqrt(total)
        if np.max(np.abs(updated-b)) < 1.e-13:
            break
        b = updated
    else:
        raise AssertionError("integral iteration failed")
    # Energy-weighted, not number-weighted, daughter velocity variance.
    pressure3 = (events*((r[:, :, None]**2*p2/E)@w)).sum(axis=1)
    H = np.sqrt(total/a**3)
    Q = photons+pressure3
    checks = [D@N + injection,
              D@photons + H*photons - injection*((d-K)@w),
              D@daughter + H*pressure3 - injection*((m+K)@w),
              D@total + H*Q,
              D@H + (3*total+Q)/(2*a**3),
              J@(H*Q) + total-1]
    assert np.max(np.abs(checks)) < 2.e-8
    w_energy = pressure3[-1]/(3*daughter[-1])
    v2 = (r[-1, :, None]**2*p2/E[-1]**2)@w
    w_number = events[-1]@v2/(3*(excited-N[-1]))
    assert w_energy > w_number
    print(f"PASS degree {degree}, transfer, acceleration and integrated work residuals < 2e-8")
    return np.array([a[-1], H[-1], N[-1], photons[-1], daughter[-1],
                     Q[-1]/3, 1-total[-1], w_energy, w_number])


def acceleration(steps):
    # Separate causal solver. Integrate a'' with a kick-drift-kick method.
    # Bin exact losses in parent number at the midpoints of their time steps.
    t = np.linspace(0., T, steps+1)
    h = T/steps
    N = np.full_like(t, excited)
    N[1:] *= np.exp(-.5*t[1:])*(-np.expm1(-2*t[1:]))/(2*t[1:])
    count = N[:-1]-N[1:]
    K, p2, w = recoil(16)
    photons_per_event = (d-K)@w
    a = v = 1.
    acc, radiation = -.5, 0.
    q2 = np.zeros((steps, len(w)))
    for j in range(steps):
        v += acc*h/2
        birth = a+v*h/2
        a += v*h
        q2[j] = birth*birth*p2
        radiation += count[j]*birth*photons_per_event
        energy = np.sqrt(m*m+q2[:j+1]/a**2)
        active = (2*energy-m*m/energy)@w
        source = stable+N[j+1]+2*radiation/a+count[:j+1]@active
        acc = -.5*source/a**2
        v += acc*h/2
    return np.array([a, v/a, N[-1], radiation/a, count@(energy@w)])


def moving():
    # Explicit three momenta, boost along z, then redshift each momentum.
    count = 0
    for beta in [0., .42, .97]:
        gamma = 1/sqrt(1-beta**2)
        for frac in [0., .23, .85, 1.]:
            K = limit*frac
            p = sqrt(K*(2*m+K))
            S = d-K
            mean = 0.
            for u in [-1., -.35, .35, 1.]:
                n = np.array([sqrt(1-u*u), 0., u])
                h = np.array([u, 0., -n[0]])
                k = sqrt(d*d-2*K)
                momenta = np.array([p*n, (-p*n+k*h)/2, (-p*n-k*h)/2])
                energy = np.array([m+K, S/2, S/2])
                momenta[:, 2] = gamma*(momenta[:, 2]+beta*energy)
                mass2 = np.array([m*m, 0., 0.])
                q2 = np.sum(momenta**2, axis=1)
                emitted = np.sqrt(mass2+q2)
                D = gamma*(m+K+beta*p*u)
                mean += emitted[1:].sum()/gamma/4
                assert abs(emitted[0]-D)+abs(emitted.sum()-gamma) < 1.e-12
                assert abs(momenta.sum(axis=0)[2]-beta*gamma) < 1.e-12
                for r in [.2, .87, 1., 1.4]:
                    def total(r):
                        return np.sqrt(mass2+q2*r*r).sum()
                    R = sqrt(m*m+r*r*(D*D-m*m))
                    assert abs(total(r)-R-r*(gamma-D)) < 1.e-12
                    step = 1.e-5
                    change = (total(r*exp(step))-total(r*exp(-step)))/(2*step)
                    assert abs(change-r*(gamma-D)-R+m*m/R) < 1.e-8
                    count += 1
            assert abs(mean-S) < 1.e-12
    print(f"PASS {count} boosted decays and transport steps, including opposite directions.")


def two_body():
    # Fixed recoil endpoint. Compare with the two-body integrals in terms of
    # scale factor for a prescribed dust geometry a(t)=(1+3t/2)^(2/3).
    x, w = unit(64)
    gamma = .6
    eps = (1-m*m)/2
    af = (1+1.5*T)**(2/3)
    r = (1+1.5*T*x)**(2/3)/af
    born = w*T*gamma*np.exp(-gamma*T*x)
    density = born@np.sqrt(m*m+r*r*limit*(2*m+limit))/af**3
    rad = born@(r*(d-limit))/af**3
    ae = 1+(af-1)*x
    te = (ae**1.5-1)/1.5
    H = ae**(-1.5)
    kernel = (af-1)*w*gamma*np.exp(-gamma*te)/(ae*H*af**4)
    rhs = kernel@np.sqrt(eps**2*ae**2+(1-2*eps)*af**2)
    assert abs(density-rhs) < 1e-14
    assert abs(rad-kernel@(eps*ae)) < 1e-14
    print("PASS two-body fixed-recoil limit, independent t and scale-factor integrals.")


if __name__ == "__main__":
    moving()
    two_body()
    coarse, ref = spectral(48), spectral(64)
    assert max(abs(coarse-ref)) < 1.e-10
    a, H, N, photons, daughter, P, loss, we, wn = ref
    print(f"t=4 a={a:.8f} H={H:.8f}, stable-control a={7**(2/3):.8f}")
    print(f"a^3 densities: stable={stable:.8f} parent={N:.8f} photon={photons:.8f} daughter={daughter:.8f}")
    print(f"a^3 P={P:.8f} work={loss:.8f}, asymptotic work={excited*d:.8f}")
    print(f"Daughter P/rho={we:.8f} vs number-weighted mean(v^2)/3={wn:.8f}")
    previous = None
    for steps in (256, 512, 1024):
        sample = acceleration(steps)
        error = max(abs(sample-ref[:5]))
        print(f"Independent acceleration solver, steps={steps}, max discrepancy={error:.2e}")
        if previous is not None:
            assert error < last/3.9
            extrapolated = (4*sample-previous)/3
        previous, last = sample, error
    assert max(abs(extrapolated-ref[:5])) < 2.e-8
    print("PASS independent pressure feedback and step-doubling comparison < 2e-8.")
