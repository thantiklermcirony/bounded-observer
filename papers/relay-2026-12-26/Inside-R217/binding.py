"""R217. Rational arithmetic for Binding.md and Quadratic.md."""
from fractions import Fraction as F


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    # Unit tent. Entries are integrals of chi^2, chi^4 and |grad chi|^2.
    n2, n4, grad = F(2, 3)**3, F(2, 5)**3, 3*2*F(2, 3)**2
    assert (n2, n4, grad) == (F(8, 27), F(8, 125), F(8, 3))
    gain = n4/4 - grad/(2*10**2)
    assert gain == F(1, 375) and gain/(2*n2) == F(9, 2000)
    assert n4/30 - grad/(2*40**2) > F(1, 1000)
    assert n4/8 - grad/(2*20**2) > 0
    print("Tent constants verified. Two self-terms, one nested term and equal-cone overlap.")

    # G_1 = I, G_2 = 4I. Compare the square of the sufficient charge.
    gamma, kappa, q = F(1, 4), F(1, 8), 10**10
    c = 1-gamma/2-2*kappa
    assert c == F(5, 8)
    qstar2 = (10**3*n2)**2 * 2 * 5**3 / kappa**3
    assert qstar2 < q**2
    T, L, nu = 100, 100, F(4, 5)
    trial_q = 2*nu*T**2*L**3*n2
    assert trial_q < q
    correction = F(5, 2)*grad/L**2 + 8*(gamma/4+2*kappa)/T**2
    omega = (nu**2+c)/(2*nu) + correction/(2*nu*n2)
    rest = F(63, 100)
    assert omega**2 < rest

    r, s, lower = F(4, 5), F(199, 200), F(29, 100)
    a = 1+c-lower/(1-r**2)
    d = 1+c-lower/(1-r**2/4)
    assert a > 0 and d > 0 and a*d > 1
    A, B, D = 1-r**2/s**2, r*(r+s)/(2*s**2), r*(r-s)/(2*s**2)
    assert A > 0 and B > 0 and D < 0
    for j in range(3):
        assert r**j == A*F(0)**j + B*s**j + D*(-s)**j
    gap = lower-A*rest-B*2*(1-s**2)
    total = 1+abs(A)+abs(B)+abs(D)
    assert gap > F(1, 20) and total < F(11, 5)
    assert gap/total > F(1, 44)
    print("Fixed charge", q, "exceeds the uniform sufficient charge.")
    print("Rest trial charge", trial_q, "and upper squared rate", omega**2)
    print("Four-speed coefficients A, B, D =", A, B, D)
    print("Residual strictly above", gap, "> 1/20. Worst squared-rate miss > 1/44.")


if __name__ == "__main__":
    main()
