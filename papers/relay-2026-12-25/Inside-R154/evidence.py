"""R154. Sensitivity and selection estimates. Python 3.11+, standard library.
This is a forward calculation. No measured pair events enter.
Source numbers and their status are listed in Evidence.md.
"""
from decimal import Decimal as D, localcontext


def close(x, y):
    assert abs(x-y) < D("1e-47"), (x, y)


def main():
    # MeV, c=1. Round the CODATA value solely for this conventional benchmark.
    m = D("0.511")
    K = m*m
    C = D(200)  # idealized total-energy analysis cut
    band = [D(t)/10**6 for t in (1300, 1400, 1500)]
    s = (C+(C*C-K).sqrt())/2
    r = K/(4*s)
    close(s+r, C)
    close(C*C-(s-r)**2, K)

    print("Synthetic head-on design calculation. All energies in MeV except q.")
    print("q_keV    p_true     E_each    p_cut     p_cut*q     ratio   lag_fs/m")
    products = []
    for q in band:
        p0 = K/q
        H = (p0+q)/2
        assert H < C and 0 < r < q < m/2
        close(H*H-((p0-q)/2)**2, K)

        # Forward lepton at the cut. Its partner must carry minus component q-r.
        sm = K/(4*(q-r))
        p = s+sm
        e2, k2 = sm+q-r, sm-(q-r)
        close(e2*e2-k2*k2, K)
        close(C+e2, p+q)
        close(s-r+k2, p-q)
        u = 2*q*s/K
        assert u > 1
        close(p/p0, u*u/(2*u-1))
        close(p/p0-1, (u-1)**2/(2*u-1))

        lag = 10**15 * 2*q / ((p0-q)*299792458)
        products.append(p*q)
        print(f"{q*1000:5.2f} {p0:10.4f} {H:10.4f} {p:9.4f} {p*q:11.8f}"
              f" {p/p0:9.6f} {lag:10.5f}")

    drift = products[-1]/products[0]-1
    assert D("0.104") < drift < D("0.105")
    print(f"True product = {K} MeV^2. Apparent endpoint change = {100*drift:.5f}%")

    qhi = band[-1]
    C0 = (K/qhi+qhi)/2
    eps = D("0.01")
    umax = 1+eps+(eps+eps**2).sqrt()
    smax = umax*K/(2*qhi)
    Cmax = smax+K/(4*smax)
    close((umax-1)**2/(2*umax-1), eps)
    print(f"No lower-cut shift across this band requires C <= {C0:.6f} MeV")
    print(f"At most 1% shift across this band requires C <= {Cmax:.6f} MeV")

    # Illustrative worst-case error bounds. They are not the paper's errors.
    factor = D("1.01")*(1-D(2)/1500)/(1+D(2)/1300)
    e = (factor-1)/(factor+1)
    close(factor*(1-e)/(1+e), D(1))
    print(f"1% reported rise, hypothetical +/-2 eV, p error strictly below {100*e:.6f}%")


if __name__ == "__main__":
    with localcontext() as context:
        context.prec = 65
        main()
