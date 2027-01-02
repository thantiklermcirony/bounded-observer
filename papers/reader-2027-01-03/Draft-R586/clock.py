"""Static parity sensor. NumPy replay, integer certificates and literal cursor bound."""
from fractions import Fraction as F
from math import factorial, isqrt, pi, sqrt
import numpy as np


SCALE = 10**20
PI_LO = F(314159265358979323846, SCALE)
PI_HI = PI_LO + F(1, SCALE)
FULL = F(3, 8)


def atan_series(q, count):
    return sum(F((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(count))


def pi_check():
    lo = 16*atan_series(5, 16) - 4*atan_series(239, 17)
    hi = 16*atan_series(5, 17) - 4*atan_series(239, 16)
    assert PI_LO < lo < hi < PI_HI


def defect_upper(m):
    # Scaled realification of exp(-i*pi*(4m*D+11')/2) with exact integers.
    assert isinstance(m, int) and 1 <= m <= 20
    K = np.ones((5, 5), dtype=object) + 4*m*np.diag(np.arange(-2, 3, dtype=object))
    Z = 0*K
    B = np.block([[Z, K], [-K, Z]])
    a = PI_LO / 1024
    assert (8*m+5)*a < 1
    assert F(8*m+5, 1024*SCALE)+F(1, factorial(21))+F(10, SCALE) < F(1, 10**18)
    Y = power = np.eye(10, dtype=object)
    den = 1
    for k in range(1, 21):
        power = power @ (a.numerator*B)
        Y = k*a.denominator*Y + power
        den *= k*a.denominator
    Y = (SCALE*Y)//den
    for _ in range(9):
        Y = (Y @ Y)//SCALE
    assert 3**9*F(1, 10**18) < F(1, 10**13)
    # Opposite arm is the conjugate with reversed coordinates.
    re, im = Y[:5, :5], Y[5:, :5]
    square = sum(int(x)**2 for part in [re+re[::-1, ::-1], im-im[::-1, ::-1]]
                 for x in part.flat)
    return F(isqrt(square)+1, SCALE)+F(5, 10**13)


def down_sqrt(x, places):
    return isqrt((x.numerator*10**(2*places))//x.denominator)


def up(x, places):
    return -((-x.numerator*10**places)//x.denominator)


def digits(k, places):
    return f"{k//10**places}.{k%10**places:0{places}d}"


def certified():
    pi_check()
    print("Integer certificates for a fixed Y readout")
    print("m   T   halfwidth  defect<=     contrast>=   parity error<=")
    for m, widths in [(2, [0]), (3, [0]), (5, [0]), (10, [0, F(1, 4)]),
                      (20, [0, 1])]:
        defect = defect_upper(m)
        for w in widths:
            eta = defect+PI_HI*w/m
            assert eta < 1
            x = eta**2/4
            lower = down_sqrt(FULL**2*(1-x), 9)
            error = up(5*x/(4*(1-x)), 9)
            if m == 10 and w:
                assert lower > 374600000 and error < 2680000
            print(f"{m:2d} {5*m:3d} {str(w):>9s}  {digits(up(eta, 9), 9)}  "
                  f"{digits(lower, 9)}  {digits(error, 9)}")


def propagator(H, t):
    e, v = np.linalg.eigh(H)
    return (v*np.exp(-1j*t*e))@v.conj().T


def chain():
    k = np.arange(1, 5, dtype=float)
    links = pi*k/5*np.sqrt((25-k**2)/(4*k**2-1))
    A = (1+4*pi/5)*np.eye(5)+np.diag(links, 1)+np.diag(links, -1)
    H = np.diag([(1+4*pi/5)*x.bit_count() for x in range(32)])
    for x in range(32):
        for j, b in enumerate(links):
            if (x >> j) & 3 in (1, 2):
                H[x ^ (3 << j), x] = b
    e, v = np.linalg.eigh(A)
    assert np.allclose(e, 1+2*pi*np.arange(5)/5)
    assert np.allclose(v[0]**2, .2)
    return A, H


def check_sensor(m, dt, A, H):
    J, t = pi/(4*m), 5*m+dt
    P = np.diag([1., 0., 0., 0., 0.])
    u, v = (propagator(A+s*2*J*P, t) for s in (-1, 1))
    W = v.conj().T@u
    C = np.exp(-2j*J*t)*np.linalg.det(np.eye(5)-W)/32
    assert abs(C.real) < 1.e-11 and C.imag < 0
    Z = np.diag([(-1.)**(x & 1) for x in range(32)])
    parity = np.diag([(-1.)**x.bit_count() for x in range(32)])
    # Build the 64-dimensional closed Hamiltonian, then compress the
    # Heisenberg pointer effect onto its initial |+> state.
    K = np.kron(H, np.eye(2))+J*np.kron(Z, np.diag([1., -1.]))
    V = propagator(K, t) @ np.kron(np.eye(32), np.ones((2, 1))/sqrt(2))
    Y = np.array([[0., -1j], [1j, 0.]])
    obs = V.conj().T @ np.kron(np.eye(32), Y) @ V
    contrast = 3*np.trace(parity@obs).real/256
    assert abs(contrast+float(FULL)*C.imag) < 2.e-12
    assert np.linalg.norm(parity@obs-obs@parity) < 1.e-10
    err = (1-np.linalg.eigvalsh(parity@obs).min())/2
    # Also check the difference directly on the two mixed inputs.
    e, v = np.linalg.eigh(H)
    G = (v*np.exp(-.01*e))@v.T
    G /= np.trace(G)
    L = G-(3/128)*parity
    assert np.linalg.eigvalsh(L).min() > 0
    odd = [(1-np.trace(rho@obs).real)/2 for rho in (G, L)]
    assert abs(odd[1]-odd[0]-contrast) < 2.e-12
    defect = np.linalg.norm(np.eye(5)+W)
    if 2 <= m <= 20:
        eta = float(defect_upper(m))+pi*abs(dt)/m
        if eta < 1:
            assert defect < eta
            assert err < 5*eta**2/(16-4*eta**2)
            assert contrast >= .375*sqrt(1-eta**2/4)-1.e-12
    return contrast, err, *odd


def leading():
    # Q=(2*pi*i)^(-1)*q. Compute ||4*pi^2 E||_F^2 exactly.
    q = np.array([[F(1, i-j) if i != j else F(0) for j in range(5)]
                  for i in range(5)], dtype=object)
    B = np.ones((5, 5), dtype=object)-np.eye(5, dtype=object)
    diag = lambda X: np.diag(np.diag(X))
    R = -diag(q@B@q)+diag(q@B)@q+q@diag(B@q)
    assert np.trace(R) == 0
    coeff = sum(x**2 for x in R.flat)/2048
    print("Predicted limit of m^4 times relative loss:", coeff, "* pi^2")
    return float(coeff)*pi**2


def scheduled_reference(H):
    # Exact pulse model with an initial wait and four free gaps.
    Z = np.diag([(-1.)**(x & 1) for x in range(32)])
    parity = np.diag([(-1.)**x.bit_count() for x in range(32)])
    a, b = (np.linalg.matrix_power(propagator(Z, s*pi/4)@propagator(H, 1), 5)
            for s in (1, -1))
    assert np.linalg.norm(b.conj().T@a+1j*parity) < 1.e-11
    beta = np.linalg.norm(propagator(Z, pi/4).conj().T@H@propagator(Z, pi/4)-H, 2)
    assert abs(beta-4*pi/5) < 1.e-12


def cursor():
    links = 10_000_000
    assert links*(PI_LO/24)**2 > 200
    # e^-100 < 2^-100. Bound A by rounding upward.
    root = down_sqrt(F(4608, links)*PI_HI, 15)+1
    eps = (F(root, 10**15)+(1+2*PI_HI)*F(1, 2**100))**2
    gap = FULL*(1-2*eps)
    assert gap > F(37391, 100000)
    print("Five programmed links, L = 10000000, 5.5 <= t <= 6.5")
    print("Parity error <=", digits(up(eps, 9), 9), "contrast >=",
          digits((10**9*gap.numerator)//gap.denominator, 9))


def main():
    certified()
    print()
    goal = leading()
    A, H = chain()
    scheduled_reference(H)
    print("NumPy check on 64 states against the one-particle determinant")
    print("m    dt    P_G(odd)     P_L(odd)    contrast     worst error   scaled loss")
    for m in (1, 2, 3, 5, 10, 20, 40):
        for dt in ((-.25, 0., .25) if m == 10 else (0.,)):
            c, err, pg, pl = check_sensor(m, dt, A, H)
            loss = m**4*(1-c/.375)
            scaled = f"{loss:.6f}" if not dt else "-"
            print(f"{m:2d} {dt:5.2f}  {pg:.9f}  {pl:.9f}  {c:.9f}  {err:.9f}    {scaled}")
    assert abs(loss-goal) < .0001
    print()
    cursor()


if __name__ == "__main__":
    main()
