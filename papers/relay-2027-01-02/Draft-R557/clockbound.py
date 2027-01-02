"""R557 finite clock inequalities. Python 3.10+, standard library only.

All checks use integers and rational arithmetic. Displayed decimals round up.
This verifies the numerical bounds in Clock.md, conditional on R556 inputs.
"""
from fractions import Fraction as F
from math import comb, factorial, isqrt


def require(ok):
    if not ok:
        raise ArithmeticError("certificate failed")


def up(x, digits=9):
    k = 10**digits
    n = -(-x.numerator * k // x.denominator)
    return f"{n//k}.{n%k:0{digits}d}"


def root_hi(x):
    scale = 10**9
    y = F(1 + isqrt(x.numerator * scale**2 // x.denominator), scale)
    require(y*y >= x)
    return y


def constants():
    # Machin identity and alternating arctan bounds. exp(11/10) > 3.
    pi_lo = 16*(F(1, 5)-F(1, 3*5**3))-4*F(1, 239)
    require(pi_lo > F(314, 100))
    require(sum(F(11, 10)**i/factorial(i) for i in range(7)) > 3)
    # rho <= exp(-3 N/20) <= N^-4 from N >= 201.
    require(pi_lo**2/64 > F(3, 20))
    require(F(8, 3)**30 > 201**4 and F(3, 20) > F(4, 201))
    integral = 40/pi_lo * root_hi(F(25, 32)*F(11, 10)) + F(5, 201**3)
    require(integral < 12 and 200/pi_lo**2 < 21)
    m = F(55, 100)
    d = F(606, 100)
    require(max(8+2*m*m+m, 4+m*m+2*m*F(17, 4)) <= (d/2)**2)
    hnorm = 4+2*m
    print("Integral coefficient <=", up(integral), "commutator per minus <=", up(2*hnorm*d))
    for r, err, unready in [(1, 4120, 2645), (600, 478000000, 477000000)]:
        b2, b4 = (F(sum(comb(r,j)*j**n for j in range(r+1)), 2**r)
                  for n in (2, 4))
        # N times the probability estimates with I <= 12/sqrt(N).
        # sqrt(N)*rho <= 201^-3 and N*rho^2 <= 201^-7.
        eta = F(1, 201**3)
        rr = F(1, 201**7)
        v = 12*d*root_hi(b2)
        risk = (rr + 2*eta*v + v*v/2
                + (2*hnorm*21+5*rr)*d*root_hi(b2) + 72*d*d*root_hi(b4))
        pending = (v+eta)**2
        require(risk < err and pending < unready)
        print(f"r={r}  N x readout error <=", up(risk, 4),
              " N x unreadiness <=", up(pending, 4))


def vote(p, wrong_high):
    a, b = p.numerator, p.denominator
    require(0 <= a <= b)
    domain = range(150, 601) if wrong_high else range(150)
    return F(sum(comb(600, k)*a**k*(b-a)**(600-k) for k in domain), b**600)


def main():
    constants()
    lo, hi = F(19435, 100000), F(30682, 100000)
    ideal = vote(lo, True), vote(hi, False)
    print("ideal vote errors, 35 and 36", *(up(x) for x in ideal))
    require(max(ideal) < F(92, 100000))
    for n, all_ready, goal in [(165001, False, 41), (1000001, False, 3),
                               (40000001, True, 41)]:
        require(n >= 201 and n % 2)
        pad = F(4120, n)
        extra = 600*F(2645, n) if all_ready else 0
        if n == 1000001:
            require(lo+pad < F(1, 5) and hi-pad > F(3, 10))
        risk = vote(lo+pad, True)+extra, vote(hi-pad, False)+extra
        require(max(risk) < F(goal, 1000))
        print(f"independent N={n} all-ready required={all_ready}",
              *(up(x) for x in risk))
    n = 10000000001
    require(n >= 201 and n % 2)
    shared = [x+F(478000000, n) for x in ideal]
    require(max(shared)<F(488, 10000))
    print(f"shared N={n} wrong or unready", *(up(x) for x in shared))


if __name__ == "__main__":
    main()
