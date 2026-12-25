"""R155. Reproduce conditional thresholds and an explicit rate example.
No event files, network queries, fits, or third-party packages.
"""
from decimal import Decimal as D, localcontext


def equal(x, y):
    assert abs(x-y) < D("1e-52")*max(1, abs(x), abs(y)), (x, y)


def main():
    # Photon speed is the velocity unit. Energies in eV.
    m = D("510998.95069")
    PeV, TeV, GeV, MeV = map(D, ("1e15", "1e12", "1e9", "1e6"))
    alpha = 1 / D("137.036")
    hbar = D("6.582119569e-16")
    light = D(299792458)

    def photon_gap(K):
        # u = 1 - c^2. Saturate photon threshold at K.
        u = 4*(m/K)**2
        c = (1-u).sqrt()
        equal(2*(m*m+c*c*(K/2)**2).sqrt(), K)
        return u, u/(1+c)

    def charge_gap(E):
        # u = c^2 - 1. Saturate vacuum radiation threshold at E.
        u = m*m/(E*E-m*m)
        c = (1+u).sqrt()
        p = (E*E-m*m).sqrt()/c
        equal(c*c*p/E, 1)
        return u, u/(1+c)

    print("Threshold translations, assuming stability at the stated energy")
    print("Photon benchmark (PeV)  1-c^2          1-c")
    for k in ("0.75", "1.08", "1.14", "1.20", "1.42"):
        g, s = photon_gap(D(k)*PeV)
        print(f"{k:>10}              {g:.6E}   {s:.6E}")
    print("Lepton benchmark (TeV)  c^2-1          c-1")
    for e in ("0.1", "7.5", "11.26", "12.04"):
        g, s = charge_gap(D(e)*TeV)
        print(f"{e:>10}              {g:.6E}   {s:.6E}")

    K = D("1.14")*PeV
    E = D("12.04")*TeV
    P1, P2 = 174*MeV, 201*MeV
    span = P2**2-P1**2
    factor = span/(4*m**2)
    print("Drift of pq in units of m^2 over P=174 to 201 MeV")
    print(f"Negative extent, 1.14 PeV: {-factor*photon_gap(K)[0]:.7E}")
    print(f"Positive extent, 12.04 TeV: {factor*charge_gap(E)[0]:.7E}")
    print(f"Positive extent, 100 GeV: {factor*charge_gap(100*GeV)[0]:.7E}")
    shift = D("0.01")/factor
    for sign in (-1, 1):
        c2 = 1+sign*shift
        def product(P):
            F = (4*m*m+c2*P*P).sqrt()
            p, q = (F+P)/2, (F-P)/2
            assert min(p, q) > 0
            equal(p*q, m*m+sign*shift*P*P/4)
            return p*q
        equal((product(P2)-product(P1))/(m*m), sign*D("0.01"))
    print(f"1% fall, photon threshold (GeV): {2*m/shift.sqrt()/GeV:.8f}")
    print(f"1% rise, lepton threshold (GeV): {m*((1+shift)/shift).sqrt()/GeV:.8f}")

    # Diaz and Klinkhamer, arXiv:1504.01324, Eqs. 2.5, 3.1-3.5, 4.6.
    # Two distinct hypothetical choices of c. Threshold = 0.99 times test energy.
    ratio = D("0.99")
    print("Illustrative modified Maxwell plus Dirac model, threshold at 99%")
    u = photon_gap(K*ratio)[0]
    kap = -u/(2-u)
    equal((1+kap)/(1-kap), 1-u)
    equal(2*m*((1-kap)/(-2*kap)).sqrt(), K*ratio)
    width = alpha/3*(-kap)/(1-kap**2)*K*(1-ratio**2).sqrt()*(2+ratio**2)
    print(f"Photon decay width (eV): {width:.7E}")
    print(f"Photon decay length (m): {light*hbar/width:.7E}")

    u = charge_gap(E*ratio)[0]
    kap = u/(2+u)
    c = (1+u).sqrt()
    equal((1+kap)/(1-kap), c*c)
    equal(m*((1+kap)/(2*kap)).sqrt(), E*ratio)
    pold = (E*E-m*m).sqrt()
    vmax = c*pold/E
    # Photon energy fraction at collinear emission, compare Eq. 3.5.
    b = 2*(vmax-1)/u
    equal(b, (1-kap)/kap*(c*pold/E-1))
    equal((E*(1-b))**2, m**2+(pold-c*b*E)**2)
    lo = 1-ratio
    assert 0 < lo < b < 1
    # Integral of Eq. 3.3 for a unit-charge point particle at x=1.
    a0 = 2*kap/(1-kap**2)-m*m/(E*E*(1-kap))
    a1 = -2*kap/(1-kap**2)
    a2 = kap/((1-kap**2)*(1-kap))
    integral = a0*(b-lo) + a1*(b*b-lo*lo)/2 + a2*(b**3-lo**3)/3
    hard = alpha*E*E/pold*integral
    assert hard > 0

    # Independently integrate the quadratic via Simpson's exact rule, Eq. 3.1.
    def density(z):
        value = E*E*(1-z)-(1+kap)*m*m/(2*kap)+(E*z)**2/(2*(1-kap))
        assert value > 0
        return 2*alpha*kap*c*c*value/((1+kap)**2*E*pold)

    equal(hard, E*(b-lo)*(density(lo)+4*density((lo+b)/2)+density(b))/6)
    print(f"Maximum emitted fraction: {b:.8f}")
    print(f"Lepton partial width, fraction >= 0.01 (eV): {hard:.7E}")
    print(f"Fixed-energy partial-rate length (m): {vmax*light*hbar/hard:.7E}")


if __name__ == "__main__":
    with localcontext() as context:
        context.prec = 100
        main()
