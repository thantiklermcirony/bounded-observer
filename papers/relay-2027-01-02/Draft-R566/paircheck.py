"""R566, b=3/4, P and R scaled by 16. Independent finite check of the low-degree paired signs. Python 3 only.

No orbit reduction, symbolic polynomial packages or truncated transforms.
Evaluate both signs of c at integers. Recover the even paired numerator by
exact rational interpolation in w=1-c*c. Two additional nodes check it.
"""
from fractions import Fraction
from itertools import permutations
from math import factorial
from hashlib import sha256

M = 12
BAD = ((-2,-2,1,1,2),(-2,-1,1,1,1),(-1,-1,0,1,1))


def index(x):
    # Balanced exponents are determined by their first four coordinates.
    # In this calculation each coordinate has magnitude at most 12, so
    # differences have magnitude below 64. Successive reduction modulo 64
    # proves injectivity. The map is additive, including negative exponents.
    assert len(x)==5 and sum(x)==0
    return sum(a*64**i for i,a in enumerate(x[:4]))


X = {index(x):1 for x in permutations((-1,1,0,0,0))}
Y = {index(x):1 for x in permutations((-1,-1,0,1,1))}
assert len(X)==20 and len(Y)==30 and not X.keys() & Y.keys()
A = dict(X)
A[0] = 12
G = {k:19 for k in X}
G.update({k:4 for k in Y})  # G = 4 B
keys = tuple(map(index, BAD))


def mul(u,v):
    res = {}
    for j,a in u.items():
        for k,b in v.items():
            res[j+k] = res.get(j+k,0)+a*b
    return res


def at(u,v,f):
    return sum(a*v.get(f-j,0) for j,a in u.items())


def reduction_terms():
    # The Lucas product identity for degree 2j needs 2 G^j.
    # For degree 2j+1 it needs G^j A. Compute only the target entries.
    gp = [{0:1}]
    for _ in range(3):
        gp.append(mul(gp[-1],G))
    result = {}
    for n in range(7, M+1):
        j = n//2
        u = gp[j//2]
        v = gp[j-j//2]
        if n%2:
            u = mul(u,A)
        result[n] = {f:at(u,v,f) for f in keys}
    return result


trim = reduction_terms()


def P(c):
    return 23576-7360*c+1024*c*c


def R(c):
    return 601057-288880*c+41024*c*c


def half(c):
    # U_n is the power sum for roots of x^2-P A x+400 R G.
    # Thus U_n = P^n T_n(1600 R/P^2) in the unscaled recurrence.
    p,r = P(c),R(c)
    assert r-12*p == 318145-200560*c+28736*c*c
    assert p-400*19 == 15976-7360*c+1024*c*c
    assert 400*4 == 1600
    U = [{0:2},{k:p*v for k,v in A.items()}]
    for n in range(2,7):
        u = {k:p*v for k,v in mul(U[-1],A).items()}
        for k,v in mul(U[-2],G).items():
            u[k] = u.get(k,0)-400*r*v
        U.append(u)
    result = {}
    for f in keys:
        s = 0
        for n in range(1,M+1):
            if n<=6:
                coef = U[n].get(f,0)
            else:
                j = n//2
                # U_j U_(n-j) = U_n + (400 R G)^j U_(n-2j).
                coef = at(U[j],U[n-j],f) - (400*r)**j*(p if n%2 else 2)*trim[n][f]
            s += (factorial(M)//n)*coef*r**(M-n)
        result[f] = s
    return result


def sample(c):
    a,b = half(c),half(-c)
    return {f:a[f]*R(-c)**M+b[f]*R(c)**M for f in keys}


def interpolate(nodes,values):
    # Newton divided differences, followed by nested multiplication.
    assert len(nodes)==len(values)==len(set(nodes))
    differences = list(map(Fraction, values))
    for width in range(1,len(nodes)):
        for j in range(len(nodes)-1,width-1,-1):
            differences[j] = ((differences[j]-differences[j-1]) /
                              (nodes[j]-nodes[j-width]))
    coeff = [differences[-1]]
    for x,b in zip(nodes[-2::-1], differences[-2::-1]):
        old = coeff
        coeff = [b]+old
        for j,v in enumerate(old):
            coeff[j] -= x*v
    assert all(t.denominator==1 for t in coeff)
    return [int(t) for t in coeff]


def evaluate(coeff,x):
    v = 0
    for a in reversed(coeff):
        v = v*x+a
    return v


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions by running without -O")
    assert 2000*99**1024 < 100**1024
    # Degree(U_n) <= 2n in c. Each half has degree <= 24 in c after
    # clearing R^12. Equal denominators give degree <= 48. Pairing makes
    # the polynomial even, hence degree <= 24 in w = 1-c^2.
    rows = [sample(c) for c in range(27)]
    nodes = [1-c*c for c in range(25)]
    for x,f in zip(BAD,keys):
        coeff = interpolate(nodes,[row[f] for row in rows[:25]])
        for c,row in enumerate(rows):
            assert evaluate(coeff,1-c*c)==row[f]
        assert min(coeff)>0
        print(x,"degree",len(coeff)-1,"minimum coefficient in 1-c^2",min(coeff))
        print("  SHA256 of ascending comma-separated integers",
              sha256(",".join(map(str,coeff)).encode("ascii")).hexdigest())
    print("PASS all 75 paired coefficients strictly positive, two extra checks per orbit.")


if __name__ == "__main__":
    main()
