"""R523. Whole-tick tracking. Standard library only. No files read or written."""
from fractions import Fraction as F
from math import cos, isqrt, pi, sin, sqrt

if not __debug__:
    raise RuntimeError("Enable assertions")


def sign(a, b):
    """Sign of a+b*alpha for alpha=(sqrt(5)-1)/2, integers a,b."""
    x = 2*a-b
    if b < 0:
        return -sign(-a, -b)
    if x >= 0:
        return int(x > 0 or b > 0)
    return 1 if 5*b*b > x*x else -1


def floorprod(b):
    if b < 0:
        return -1-floorprod(-b)
    return (isqrt(5*b*b)-b)//2


def within(a, b, u, v):
    """Is (a+b*alpha)/3 within u/v turns of an integer? u/v < 1/2."""
    r = a - 3*((a+floorprod(b))//3)
    return sign(v*r-3*u, v*b) <= 0 or sign(v*(r-3)+3*u, v*b) >= 0


def check(a, b, n):
    r = 1
    while r < n:
        if not within(r*a, r*b, 1, 6):
            return False
        r *= 3
    return within(n*a-1, n*b, 1, 12)


def formula(n, u=5, v=4):
    k, prev, q, s = 1, 0, 1, 1
    while sign(-s*prev*v*n-u, s*q*v*n) > 0:
        k, prev, q, s = k+1, q, prev+q, -s
    p, b = s*prev, s*q
    a = (1-p) % 3 - 1
    return k, a, b, p


def time_ok(m, l, n, r):
    """Circular distance of r*(m+l*alpha)/3 from r/(3*n) <= 1/12."""
    k0 = (r*n*m+floorprod(r*n*l)-r)//(3*n)
    z = r*n*m-r-3*n*k0
    return sign(4*z-n, 4*r*n*l) <= 0 or sign(4*(z-3*n)+n, 4*r*n*l) >= 0


def exhaustive():
    count, all_times = 0, 0
    print("Golden pulse. Exact optimum, replay through n and robust witness")
    print("     n    k       a          b        L        n*L   safe_L")
    for j in range(1, 19):
        n = 3**j
        k, a, b, p = formula(n)
        length = abs(a)+abs(b)
        assert check(a, b, n) and (a+p) % 3 == 0
        _, c, d, w = formula(n, 99, 80)
        assert abs(d) < n and check(c, d, n)
        assert sign(-80*n*w-61, 80*n*d) >= 0 and sign(-80*n*w-99, 80*n*d) <= 0
        if j <= 9:
            actual = 10*n
            for l in range(-length, length+1):
                for m in (-1, 0, 1):
                    good = check(m, l, n)
                    x = m - 3*((m+floorprod(l))//3)
                    one = sign(4*n*x-3, 4*n*l) >= 0 and sign(4*n*x-5, 4*n*l) <= 0
                    assert good == one
                    if j <= 5:
                        assert good == all(time_ok(m, l, n, r) for r in range(1, n+1))
                        all_times += 1
                    count += 1
                    if good:
                        actual = min(actual, abs(l)+abs(m))
            assert actual == length
        if j <= 9 or j == 18:
            print(f"{n:7d} {k:4d} {a:7d} {b:10d} {length:8d} {n*length:10d} {abs(c)+abs(d):8d}")
    print("Canonical words tested:", count)
    print("Including direct every-time predicate:", all_times)
    assert within(-1, 2, 1, 6) and within(-82, 162, 1, 12)
    assert not within(-3, 6, 1, 6) and not check(-1, 2, 81)
    print("At n=81, A^-1 B^2 passes the first and last checks but fails at 3.")


# Calibration illustration. Keep the high powers exact before taking a cosine.
def probe(t):
    return cos(pi*float(t % 1))**2


directions = [(cos(k*pi/16), sin(k*pi/16)) for k in range(32)]


def sector(t, e1, e2):
    def read(p, err):
        return round(64*max(0., min(1., p+err)))/64
    x = 2*read(probe(t), e1)-1
    y = (2*read(probe(t-F(1, 3)), e2)-1+x/2)*2/sqrt(3)
    k = max(range(32), key=lambda i: x*directions[i][0]+y*directions[i][1])
    return F(k, 32)


def dist(t):
    return abs(t-round(t))


def calibrate(alpha, j, mode):
    estimate = F(0)
    for h in range(2*j+6):
        errors = [(0, 0), (1, -1), (-1, 1), (1, 1), (-1, -1)][(mode+h) % 5]
        r = 3**h
        x = sector(alpha*r/3, errors[0]/64, errors[1]/64)
        assert dist(x-alpha*r/3) <= F(1, 16)
        estimate = (round(r*estimate-x)+x)/r
        assert dist(estimate-alpha/3) <= F(1, 16*r)
    return 3*(estimate % 1)


def compile_angle(est, n):
    u, v = est.numerator, est.denominator
    for b in range(1, 32*n+1):
        p = (2*(n*b*u-v)+n*v)//(2*n*v)
        if 8*abs(n*(b*u-p*v)-v) <= v:
            return (1-p) % 3 - 1, b, p
    return None


def unknown():
    q = 10**65
    tested = 0
    for alpha in (F(isqrt(5*q*q)-q, 2*q), F(isqrt(2*q*q)-q, q)):
        for j in range(1, 10):
            n = 3**j
            for mode in range(5):
                est = calibrate(alpha, j, mode)
                assert abs(est-alpha) <= F(1, 1024*n*n)
                a, b, p = compile_angle(est, n)
                assert (a+p) % 3 == 0 and abs(n*(b*alpha-p)-1) <= F(5, 32)
                assert abs(a)+abs(b) <= 32*n+1
                tested += 1
    assert compile_angle(F(1, 2), 81) is None
    print("Calibration examples with bounded readout distortions:", tested)
    print("A rational half pulse yields no certificate at n=81.")
    print("All checks passed. Synthetic tests only.")


if __name__ == "__main__":
    exhaustive()
    unknown()
