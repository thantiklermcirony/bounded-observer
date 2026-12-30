"""Check the rare-event threshold, sorting of all history weights, and time law."""
from math import comb, exp, expm1, fsum, factorial
from fractions import Fraction as F


def curve(n, lam, mu):
    x = lam/n
    y = mu/n
    return -.5*exp(-y)*expm1(-2*x), -expm1(-y)


def limit(k, lam, mu):
    h = lam+mu
    if h == 0:
        return 0.
    return (lam/h)**k*(1-exp(-h)*fsum(h**j/factorial(j) for j in range(k+1)))


def finite(n, k, p, q):
    # Conditioning on the event type of the first k non-identity calls.
    if n <= k or p+q == 0:
        return 0
    h = p+q
    return (p/h)**k*(1-sum(comb(n,j)*h**j*(1-h)**(n-j) for j in range(k+1)))


def recursion(n,k,p,q):
    tail = [0]*(k+1)
    r = 1-p-q
    for _ in range(n):
        tail = [p+q+r*tail[0]]+[p*a+r*b for a,b in zip(tail,tail[1:])]
    return tail[-1]


def spectrum(n,p,q):
    r = 1-p-q
    for j in range(n+1):
        yield j, comb(n,j), p**j*r**(n-j)
        for t in range(j+1,n+1):
            yield j+1, 2*comb(t-1,j), q*p**j*r**(t-1-j)/2


def exact():
    checks = separated = 0
    for n in range(1,11):
        for p,q in [(F(0),F(1)),(F(0),F(0)),(F(1),F(0)),(F(1,2),F(1,2)),
                    (F(1,2*n),F(1,3*n)),(F(1,5*n),F(1,7*n))]:
            eig = list(spectrum(n,p,q))
            assert sum(m*w for j,m,w in eig)==1
            for k in range(n+1):
                checks += 1
                a = recursion(n,k,p,q)
                b = finite(n,k,p,q)
                assert a == b == sum(m*w for j,m,w in eig if j>k)
                R = 1+3*sum(comb(n,j) for j in range(1,k+1))
                assert R == sum(m for j,m,w in eig if j<=k)
                if p*q*(1-p-q) > 0:
                    low = min(w for j,m,w in eig if j<=k)
                    high = max([w for j,m,w in eig if j>k]+[0])
                    if low >= high:
                        separated += 1
                        kept = list(sorted(eig,key=lambda t:-t[-1]))
                        left, mass = R-1, 0
                        for j,m,w in kept:
                            used = min(m,left)
                            left -= used
                            mass += used*w
                        assert 1-mass == a+low
    print(checks,"exact tails and ranks;",separated,"sorted support boundaries")


def report():
    print("lambda mu k   N=100      N=10000    N=1000000   limit")
    for lam,mu in [(1.,0.),(0.,1.),(1.,1.),(.25,2.),(2.,.25)]:
        for k in range(5):
            end = limit(k, lam, mu)
            finite_values = [finite(n,k,*curve(n,lam,mu)) for n in (100,10000,1000000)]
            assert abs(end-finite_values[-1]) < 8e-6
            print(f"{lam:4.2f} {mu:4.2f} {k}", *(f"{max(v,0):.8f}" for v in finite_values+[end]))
    print("Tolerance 0.01. Required degree by flip intensity with total intensity 2.")
    for lam in [0.,.25,.5,1.,1.5,1.75,2.]:
        k = next(j for j in range(32) if limit(j,lam,2-lam)<=.01)
        print(f"{lam:.2f}",k)


if __name__ == "__main__":
    assert __debug__
    exact()
    report()
