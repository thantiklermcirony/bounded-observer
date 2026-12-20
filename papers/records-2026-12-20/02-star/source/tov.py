"""Independent areal-radius TOV benchmark, Python standard library only.

G=c=1, rest mass per particle = 1, energy density n+n**2, pressure n**2.
Static spherical equilibrium only. No assumption of radial stability.
For the background equations see https://arxiv.org/pdf/gr-qc/0003088#page=3,
Eqs. (1)–(4). The EOS here is specified in terms of particle density.

The first zero of n defines the surface. The exterior lapse tends to 1 at
infinity. Proper distance and particle count use the static spatial slice.
Run this file to compare the default step to a halved step and check two
integral identities. Reported changes are numerical diagnostics, not bounds.
"""
from math import ceil, exp, isfinite, log1p, pi, sqrt


CENTERS = (0.02, 0.08, 0.2, 0.4, 0.8)


def _integrate(nc, h):
    if not (isfinite(nc) and nc > 0 and isfinite(h) and h > 0):
        raise ValueError("Expected positive finite central density and step")
    # Subtract the analytic central mass term to avoid a spurious RK stage
    # singularity from constructing m/r**2 near r=0. The evolved remainder
    # begins at order r**5. This is a change of variable, not a truncation.
    a = 4*pi*nc*(1+nc)/3

    def rhs(r, y):
        n, remainder, _, _, phi, _ = y
        if r == 0:
            return 0., 0., 1., 0., 0., 0.
        m = remainder + a*r**3
        metric = 1 - 2*m/r
        if metric <= 0:
            raise ArithmeticError("Static coordinates broke down")
        dl = 1/sqrt(metric)
        area = 4*pi*r*r
        dphi = (m + area*r*n*n)/(r*r*metric)
        # dp/dn=2n and energy+pressure=n(1+2n). Cancel n before
        # evaluating the derivative, so it stays regular at the surface.
        dn = -(0.5+n)*dphi
        dm_rem = area*(n-nc)*(1+n+nc)
        db = area*n*dl
        # The Komar integral uses N/Nc = exp(phi). Restore Nc at the end.
        dk = area*n*(1+4*n)*exp(phi)*dl
        return dn, dm_rem, dl, db, dphi, dk

    def step(r, y, dr):
        half = dr/2
        k1 = rhs(r, y)
        k2 = rhs(r+half, tuple(x+half*f for x, f in zip(y, k1)))
        k3 = rhs(r+half, tuple(x+half*f for x, f in zip(y, k2)))
        k4 = rhs(r+dr, tuple(x+dr*f for x, f in zip(y, k3)))
        return tuple(x + dr*(b+2*c+2*d+e)/6
                     for x, b, c, d, e in zip(y, k1, k2, k3, k4))

    y = (nc, 0., 0., 0., 0., 0.)
    for i in range(ceil(8/h)):
        r = i*h
        trial = step(r, y, h)
        if trial[0] <= 0:
            # Reintegrate partial final steps. No mass is accumulated by
            # stepping into the exterior and clipping negative densities.
            lo, hi = 0., h
            for _ in range(52):
                mid = (lo+hi)/2
                if step(r, y, mid)[0] > 0:
                    lo = mid
                else:
                    hi = mid
            dr = (lo+hi)/2
            surface_n, rem, proper, baryons, phi, komar = step(r, y, dr)
            R = r+dr
            M = rem+a*R**3
            Ns = sqrt(1-2*M/R)
            Nc = Ns*exp(-phi)
            result = dict(R=R, M=M, Ns=Ns, Nc=Nc, proper=proper, baryons=baryons)
            checks = dict(surface=abs(surface_n), enthalpy=abs(phi-log1p(2*nc)),
                          komar=abs(Nc*komar-M))
            return result, checks
        y = trial
    raise ArithmeticError("No zero of the density found before radius 8")


def tov(nc, h=0.0002):
    """Return radius, mass, two lapses, proper radial distance and baryon count."""
    return _integrate(nc, h)[0]


def verify():
    h = 0.0002
    print("Default run, step =", h)
    print("  nc              R              M             Ns             Nc"
          "         proper        baryons")
    differences = []
    diagnostics = []
    for nc in CENTERS:
        sol, err = _integrate(nc, h)
        ref, ref_err = _integrate(nc, h/2)
        print(f"{nc:4.2f}", *(f"{val:14.11f}" for val in sol.values()))
        differences.append({key: abs(sol[key]-ref[key]) for key in sol})
        diagnostics.extend([err, ref_err])
        if not (0 < 2*sol['M'] < sol['R'] < sol['proper'] and
                0 < sol['Nc'] < sol['Ns'] < 1 and sol['baryons'] > 0):
            raise ArithmeticError(f"Inconsistent stellar profile for nc={nc}")
    for label, series in [("Maximum absolute change on halving h", differences),
                          ("Maximum absolute residual over both steps", diagnostics)]:
        print(label)
        for key in series[0]:
            largest = max(row[key] for row in series)
            print(f"  {key:10s} {largest:.3e}")
            if not largest < 1e-9:
                raise ArithmeticError(f"Verification failed for {key}")


if __name__ == '__main__':
    verify()
