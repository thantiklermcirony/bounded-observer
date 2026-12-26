"""R193. Published GRAAL summary, then conditional calculations and synthetic controls.

See Data.md for the observable, interpretation, projection and error budgets.
The calculation uses no raw likelihood or new experimental data.
"""
from decimal import Decimal as D, localcontext
from itertools import product
from math import cos, sin, tau


def calculate():
    # Bocquet et al., arXiv:1005.5230v2, eqs. (2)-(4), (8)-(9).
    # Energies/momenta in eV, electron limiting speed one.
    m, p, k = D("511000"), D("6030e6"), D("3.5")
    rho, limit, published = D("0.91"), D("2.5e-6"), D("1.6e-14")
    z = (1-rho*rho).sqrt()  # normalized representative, not survey data

    def gain(mass, beam, laser):
        return 2*(beam*mass/(mass*mass+4*beam*laser))**2

    K0 = gain(m, p, k)
    nominal = limit/(rho*K0)
    assert D("1.72e-14") < nominal < D("1.73e-14")
    assert nominal > published
    print("Published 95% modulation limit 2.5e-6, coefficient limit 1.6e-14.")
    print(f"Leading gain {K0:.9E}, projected conversion {nominal:.9E}.")
    print(f"Conversion without the 0.91 projection {limit/K0:.9E}.")

    # Conservative what-if intervals only. They are not survey uncertainties.
    masses = [m-500, m+500]
    beams = [p-D("5e6"), p+D("5e6")]
    lasers = [k-D(".05"), k+D(".05")]
    projections = [rho-D(".005"), rho+D(".005")]
    assert min(masses)**2 > 4*max(beams)*max(lasers)
    gains = [r*gain(a,b,c) for a,b,c,r in product(masses,beams,lasers,projections)]
    assert min(gains) == projections[0]*gain(masses[1],beams[0],lasers[1])
    ceiling = (limit+D("0.05e-6"))/min(gains)
    stress = (limit+D("0.05e-6")+D("0.5e-6"))/min(gains)
    assert ceiling < D("1.8e-14") and stress < D("2.2e-14")
    print(f"Assumed rounding box ceiling {ceiling:.9E}, with extra systematic {stress:.9E}.")

    # Exact local sensitivity in collinear kinematics, with fixed incident momenta.
    E = (p*p+m*m).sqrt()
    L = k*(E+p)/(E-p+2*k)
    pf = p-k-L
    vf = pf/(m*m+pf*pf).sqrt()
    assert abs(E+k-(m*m+pf*pf).sqrt()-L) < D("1e-53")
    K, alpha = (1+k/L)/(1-vf), (L-k)/(L+k)
    assert abs(K/K0-1) < D("1e-7")
    assert abs(alpha-(p-k)/(E+k)) < D("1e-64")
    print(f"Collinear edge {L/D(10**6):.6f} MeV, exact differential gain {K:.9E}.")
    print(f"Normalized transfer time {alpha:.12f}, axial magnitude {z:.9f}.")
    print(f"Even xz/yz terms only, conditional radius {limit/(2*K*rho*z*alpha):.9E}.")

    # An odd shift u_x and even shear H_xz in an exact positive-frequency model.
    u = D("2e-13")
    H = -u/(2*z*alpha)
    assert 2*abs(H)+u*u < 1

    def fractional(nx,nz):
        # Solve energy balance on the local physical root by high-precision Newton.
        q = (1+4*H*nx*nz).sqrt()
        a, b = q-u*nx, q+u*nx
        t = L
        for _ in range(8):
            electron_p = p-k-t
            electron_E = (m*m+electron_p**2).sqrt()
            t -= (E+k*a-electron_E-t*b)/(electron_p/electron_E-b)
        residual = E+k*a-(m*m+(p-k-t)**2).sqrt()-t*b
        assert abs(residual) < D("1e-56") and 0 < t < p-k
        return t/L-1

    hidden = max(abs(fractional(rho*D(str(cos(tau*j/48))),z)) for j in range(48))
    reverse = abs(fractional(-rho,-z)-fractional(rho,-z))/2
    prediction = 2*K*rho*u
    assert hidden < D("1e-15") and reverse > 20*limit
    assert abs(reverse/prediction-1) < D("1e-6")
    print(f"Synthetic u_X {u:.6E}, H_XZ {H:.9E}.")
    print("Original-tilt fractional change below 1e-15 at all 48 synthetic phases.")
    print(f"Reversed half-difference {reverse:.9E}, ratio to published modulation {reverse/limit:.5f}.")

    # Equal-weight, normalized transfer columns. Work directly with their Gram matrix.
    def dot(x,y):
        return sum(a*b for a,b in zip(x,y))

    def columns(r,h):
        return [[alpha,r,0,h], [alpha,-r,0,h], [alpha,0,r,-h], [alpha,0,-r,-h]]

    for j in range(24):
        n = [alpha,rho*D(str(cos(tau*j/24))),rho*D(str(sin(tau*j/24))),z]
        assert dot(n,[z,0,0,-alpha]) == 0
    # Idealized outer laser groups from the paper's Fig. 2, scaled to k at 351 nm.
    x,y=[(p-k*351/w)/(E+k*351/w) for w in (364,333)]
    avg2, cross=(x*x+y*y)/2, z*(x+y)/2
    det=z*z*(x-y)**2/4
    assert abs(det-(avg2*z*z-cross*cross)) < D("1e-70")
    trace=avg2+z*z
    large=(trace+(trace*trace-4*det).sqrt())/2
    small=det/large
    assert 0 < small < rho*rho/2 < large
    assert 1/small.sqrt() > D("4e10")
    print(f"Two synthetic outer lines at fixed tilt, alpha gap {abs(x-y):.6E}, error factor {1/small.sqrt():.6E}.")
    for r,h in [(rho,z),((D(2)/3).sqrt(),(D(1)/3).sqrt())]:
        rays=columns(r,h)
        rows=list(zip(*rays))
        s=[alpha,r/D(2).sqrt(),r/D(2).sqrt(),h]
        for i,j in product(range(4),repeat=2):
            assert abs(dot(rows[i],rows[j])/4-(s[i]**2 if i==j else 0)) < D("1e-65")
        assert min(s) <= 1/D(3).sqrt()+D("1e-65")
        print(f"Four synthetic transfers at |z|={h:.9f}, worst error factor {1/min(s):.9f}.")
    print("PASS")


if __name__ == "__main__":
    with localcontext() as ctx:
        ctx.prec=80
        calculate()
