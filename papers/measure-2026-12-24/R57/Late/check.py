"""Rigorous slope and readout enclosures with python-flint. Run without -O."""
from math import comb
from flint import arb as A, ctx

ctx.prec = 168
pi = A.pi()
N = 128
mu = A(256)/1575
Q = A(131072)/546975*3
e = Q-mu**2
beta = mu**2/2-A(1)/4
B = A(".08228")
M = (e/12).sqrt()
mid = A(".34592")
safe = A(".000092")


def bump(a):
    """2/5 times integral from 0 to 1 of (1-r^2)^4 cos(a r)."""
    s, c = a.sin_cos()
    term = value = s/a
    for j in range(1, 5):
        m = 2*j
        term = s/a + m*(c-(m-1)*term)/(a*a)
        value += (-1)**j*comb(4,j)*term
    return value*2/5


def slope(sigma):
    weight = loss = moment = A(0)
    for n in range(1, N+1):
        k = 2*pi*n
        # 2 |a+b i^n|^2 includes the complex conjugate mode.
        a = bump(k/5)*(1+sigma*(-1)**n)
        b = -sigma*bump(k/20)
        w = 2*(a*a+b*b+2*a*b*(1,0,-1,0)[n % 4])
        phi = k*pi/2*(k.bessel_j(0)**2+k.bessel_y(0)**2)
        assert w >= 0 and 0 < phi < 1
        weight += w
        moment += w/k**2
        loss += w*(1-phi)
    tail = e-weight
    assert 0 < tail < A("2.8e-11")
    rest = tail/(2*pi*(N+1))**2
    assert moment+rest < B**2
    result = (e-loss-A(0).union(rest/4))/2
    assert sigma*(result-mid) > safe and result < A(".347")
    print(f"sigma {sigma:+d}  tail {tail.str(8)}  B^2 <= {(moment+rest).str(12)}")
    print("slope", result.str(18))
    return result


def point_error(t):
    return (e+(mu**2+e/(4*pi))/t)/4 + B**2/(4*t)


def period_error(t):
    transport = e.sqrt()*B/(16*t*t)
    square = (B+M/(8*t*t))**2/(4*t)
    drift = mu*(B/(2*A(12).sqrt())+M/(24*t))/(t*t.sqrt())
    return (transport+square+drift)/(t+A(1)/2)


def readout():
    assert beta < 0 and 1+beta > 0
    for t, raw in [(A(2048),False), (A(35000),True)]:
        bound = (point_error(t)+(e/2-beta*t.log() if raw else 0))/t
        assert bound+A(".000006") < safe
        print("pointwise", "raw" if raw else "calibrated", int(float(t)), bound.str(10))
    assert period_error(A(7)) < A(".000060")
    print("period from 7", period_error(A(7)).str(10))
    T, bins = A(8), 4096
    assert point_error(T) < A(".176")
    variation = A(".347")+2*point_error(T)+mu**2/T
    assert variation < A(".703")
    rmin = (-(A(".347")*9+point_error(T)-e/2+beta*T.log())).exp()/9
    assert rmin > A(".009")
    rerr = A(".0001")
    single = rerr/(1-rerr)+(1+beta)/(2*bins*T)
    assert single < A(".00012")
    total = period_error(T)+(variation/bins+single)/(T+A(1)/2)
    assert total < A(".00008") < safe
    print("period from 8", period_error(T).str(10))
    print("read [8,9], r lower bound", rmin.str(10))
    print("4096 bins, log-sample error bound", single.str(10))
    print("combined slope error bound", total.str(10))
    assert ((A(".3458")*2048-point_error(A(2048))-e/2
             + beta*A(2048).log())/A(10).log()) > 306
    print("A(2048,x) > 306 ln(10), raw rate r < 10^-306 / 2048")


if __name__ == "__main__":
    print("arb precision", ctx.prec, "bits, positive modes", N)
    plus, minus = slope(1), slope(-1)
    assert minus > A(".3458")
    print("slope difference", (plus-minus).str(17))
    print("threshold 0.34592, certified margin > 0.000092")
    readout()
