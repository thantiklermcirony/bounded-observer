"""Reference response and timing estimates, Python standard library."""
from fractions import Fraction as F
from math import exp, sin, factorial
from cmath import exp as phase


def check():
    N, D, w = 10**26, 14*10**49, F(1, 10**14)
    B = 2*N
    m = 3*10**49
    assert B > N+2/w and D > 2*N
    for n in (-N, -17, 0, 1, N):
        for j in (0, 1):
            band = B+n+D*j
            assert band > 0 and m+D*(1-j)+band == m+D+B+n
            p = F(band, 2)
            assert abs(p)+abs(-p) == band and p-p == 0
    assert F(D**2, 2*m) > 2*D
    assert F(5, 4)*F(389, 9900) < F(1, 20)
    assert 2*F(7, 10)**2*F(1, 20) == F(49, 1000)
    assert 2*F(7, 10)*F(1, 100)*F(94, 100) == F(1316, 100000)
    assert 2*F(17, 10)*(2*10**8+5*F(3, 2)+1) < 10**9
    tail = 102/(N*w)**2
    band_error = (2+3/w)*tail
    width_error = 8*w*10**9
    assert band_error < F(1, 10**6)
    score_error = 2*(band_error+width_error+F(5, 10**5))
    assert score_error < F(1, 1000)
    assert F(9, 10)*F(951, 1000)-score_error > F(85, 100)
    print(f"Gap {D}. Modes per reference {2*(2*N+1)}")
    print(f"Band truncation <= {float(band_error):.6g}, pulse width <= {float(width_error):.6g}")
    print(f"Score error including recoil <= {float(score_error):.9g}")
    rate = F(17, 40)
    d = rate-F(3, 100)
    assert all((F(2*i-256, 256) >= rate) == (i >= 183) for i in range(257))
    x = 256*d*d/2
    assert sum(x**j/factorial(j) for j in range(80))*F(22, 10**10) > 1
    print("Threshold 183/256. Each conditional tail below 2.2e-9")


def combine(left, right):
    return [[sum(a*b for a, b in zip(row, col)) for col in zip(*right)] for row in left]


def axes():
    # U=exp(-iG)=(I+ZO)/sqrt(2) on each degenerate tag/carrier pair.
    for azimuth in (-.72, 0., .04, 1., 1.5, 2.3):
        z = phase(1j*azimuth)
        U = [[1/2**.5, z.conjugate()/2**.5], [-z/2**.5, 1/2**.5]]
        adj = [[s.conjugate() for s in row] for row in zip(*U)]
        measured = combine(adj, combine([[1, 0], [0, -1]], U))
        O = [[0, z.conjugate()], [z, 0]]
        assert max(abs(measured[j][i]-O[j][i]) for j in range(2) for i in range(2)) < 1e-14
    print("Encoded rotations reproduce the equatorial observables.")
    print("Fixed shells, illustrative mean 0.87 and variance 0.05. No data.")
    for chi in (0, .25, .5, .75, .99, 1):
        b = .7*(1-chi)
        print(f"rate ratio {chi:.2f}  signed score {exp(-2*b*b*.05)*sin(2*b*.87):.8f}")


if __name__ == '__main__':
    check()
    axes()
