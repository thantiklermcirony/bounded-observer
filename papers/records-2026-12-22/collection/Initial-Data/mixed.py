"""Exact comparisons for Mixed.md. Standard Python, with assertions enabled."""
from fractions import Fraction as F
from itertools import product


def data(x, y, a, s):
    """J=0, m=x+a*x^2. Force G=y by choosing the radiation fraction."""
    h = 1/(2*(1+2*a*x))
    hp = -a/(1+2*a*x)**2
    m = x+a*x*x
    f = 3*h*m-x
    fp = F(1, 2)+3*hp*m
    k = 1-2*hp/h*(y-x)
    rho = (y+f)/h
    t = 2*(y+f)/k
    Q = (t-x-f)/h
    B = rho-Q
    assert min(B, Q, h, s, t) > 0
    A = -f-h*Q
    G = -f+2*(x+f)*fp-2*h*fp*B-2*h*hp*rho*Q
    assert G == y and x-A == t
    return B, Q, A, G


def transformed(x, y, s, A, G):
    """All independent 0/1-time sectors, plus repetitions and 2-time controls.

    Use C^2=1+s, S^2=s and C,S>0. Mixed CS terms are saved by
    their signed square, which is one-to-one on the real line.
    """
    diag = {(0,1):-G, (0,2):-A, (0,3):-A, (1,2):y, (1,3):y, (2,3):x}
    # Term (unboosted index, power of C, power of S)
    terms = [[(0,1,0),(2,0,1)],[(1,0,0)],[(0,0,1),(2,1,0)],[(3,0,0)]]
    out = {}
    for ind in product(range(4), repeat=4):
        even = odd = F(0)
        for term in product(*(terms[i] for i in ind)):
            (i,j,k,l), cc, ss = zip(*term)
            if i == j or (i,j) not in ((k,l),(l,k)):
                continue
            raw = diag[tuple(sorted((i,j)))] * (1 if i == k else -1)
            c, b = sum(cc), sum(ss)
            assert c % 2 == b % 2
            coeff = raw*(1+s)**(c//2)*s**(b//2)
            if c % 2:
                odd += coeff
            else:
                even += coeff
        assert not odd or not even
        out[ind] = ('signed-square', odd*abs(odd)*s*(1+s)) if odd else ('value',even)
    return out


def comparison(a):
    y = F(1,a)
    u = F(6605,432*a)
    records, targets, controls = [], [], []
    for X, S in ((F(7,8), F(80951,9693)),(F(15,16), F(310000,40149))):
        x = X/a
        B, Q, A, G = data(x, y, F(a), S)
        curv = transformed(x, y, S, A, G)
        records.append({ix:c for ix,c in curv.items() if ix.count(0) <= 1})
        controls.append(curv[(0,2,0,2)])
        assert curv[(2,3,2,3)] == ('value',u)
        assert curv[(1,2,1,2)] == curv[(1,3,1,3)] == ('value',y)
        assert curv[(0,1,2,1)] == ('value',0)
        assert curv[(0,3,2,3)] == ('signed-square', F(10854619,46656*a*a))
        targets.append((1+S)*(B+Q))
        if a == 1:
            print("x B Q s target",x,B,Q,S,targets[-1])
    assert records[0] == records[1] and controls[0] != controls[1]
    assert len(records[0]) == 3**4+4*3**3
    assert targets == [F(22661,432*a), F(350149,6912*a)]
    print("alpha",a,"matching components including permutations",len(records[0]),
          "half the target gap",(targets[0]-targets[1])/2)

def rays():
    # U=1, alpha=1. G=y forces q*A0-(1-q^2)*L=0 in Mixed.md.
    def bracket(Y,e):
        W = 1+2*Y
        def residual(q):
            X = 1-q
            L = 1+e*(4*Y-2*X)
            A0 = W-q+e*(4*Y*X-X*X)
            val = q*A0-(1-q*q)*L
            assert val == q*W-1+e*(q**3+(4*Y-3)*q+2-4*Y)
            return val
        l,r = F(0),F(1)
        assert residual(l)<0<residual(r) and W-3*e>0
        for _ in range(48):
            mid = (l+r)/2
            if residual(mid)<0:
                l=mid
            else:
                r=mid
        assert residual(l)<0<=residual(r)
        # Bound the source terms for the unknown real q in [l,r].
        # c/epsilon = 3 X(1+e X)/[2(1+2e X)], X=1-q.
        cl = 3*(1-r)/(2*(1+2*e*(1-l)))
        ch = 3*(1-l)*(1+e*(1-l))/2
        # d/epsilon = Y-X+c/epsilon and t/epsilon = 1/q-q.
        assert 1/r-r>ch and 1/l-l<2*cl+Y-(1-l)
        return l*l-1+4*Y, r*r-1+4*Y

    weights = [-1,3,-3,1]
    ys = [F(i,10) for i in range(1,5)]
    for p in range(3):
        assert sum(w*y**p for w,y in zip(weights,ys)) == 0
    limit = sum(w*((1+2*y)**(-2)-1+4*y) for w,y in zip(weights,ys))
    assert limit == F(-6875,254016)
    print("third difference of quadratic coefficients",limit)
    for j in (3,6,9):
        e = F(1,10**j)
        lo = hi = F(0)
        for w,y in zip(weights,ys):
            l,r = bracket(y,e)
            lo += min(w*l,w*r)
            hi += max(w*l,w*r)
        assert hi < 0 and hi-lo < F(1,10**11)
        print("epsilon",e,"scaled difference times 10^9 in",
              lo*10**9//1,-((-hi)*10**9//1))


def pole(p):
    # Multiply the order-p coefficient by W^p for U=1 and Y=(W-1)/2.
    # At W=0, W*X=-1, W*Y=W*U=0. Evaluate the constant term.
    X, U, Y, Wscaled = -1, 0, 0, 0
    val = 3*X**p+p*X**(p-1)*(Wscaled-3*X)+2*p*(p-1)*X**(p-2)*(Y-X)*(U-X)
    assert val == (-1)**p*(p-1)*(2*p-3) != 0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    for alpha in (1,50):
        comparison(alpha)
    rays()
    for n in range(2,33):
        pole(n)
    print("pole coefficients checked from order 2 through 32")
