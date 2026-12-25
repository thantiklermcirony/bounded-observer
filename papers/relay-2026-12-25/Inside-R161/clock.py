"""Shared-delay tests with synthetic commuting spectra. Standard library only."""
from fractions import Fraction as F
from itertools import combinations, product
from math import cos, pi, sin

# Fourier series as rational coefficient tables in one variable.
def add(*polys):
    out = {}
    for p in polys:
        for a, x in p.items():
            out[a] = out.get(a, 0) + x
    return {a: x for a, x in out.items() if x}

def scale(p, c):
    return {a: x*c for a, x in p.items() if x*c}

def mul(p, q):
    u = {}
    for a, x in p.items():
        for b, y in q.items():
            u[a+b] = u.get(a+b, 0) + x*y
    return {a: x for a, x in u.items() if x}

def dilate(p, k):
    return {a*k: x for a, x in p.items()}

def series(levels, r):
    # A tuple (slope, intercept, unnormalized positive weight) for each entry.
    N = sum(m for a, b, m in levels)
    out = {}
    for a, b, m in levels:
        for c, d, n in levels:
            f = (a-c)*r + b-d
            out[f] = out.get(f, 0) + F(m*n, N*N)
    assert sum(out.values()) == 1
    return out

def energy(p):
    # Expected squared modulus on a uniform delay [0, 2*pi].
    return sum((x*x for x in p.values()), F())

def pair(levels, M):
    sample = [series(levels, r) for r in range(M, 2*M)]
    p = scale(add(*sample), F(1, M))
    b = p[0]
    J = energy(p)
    K = sum(energy(q) for q in sample)/M
    return b, J, K

def four(levels, r):
    a, b, c, d = [add(scale(series(levels, r*j), 2), {0: -1})
                  for j in range(1, 5)]
    e = add(mul(a, c), scale(mul(b, b), -1), scale(mul(b, d), -1), mul(c, c))
    return energy(e), energy(add(a, scale(b, -1)))

def cosine_average(x):
    return sin(x)/x if x else 1.

def main():
    # One-bit ambiguity is an exact equality of Fourier polynomials.
    good = [(0, 0, 3), (1, 0, 3)]
    third = [(0, 0, 4), (1, 0, 1), (2, 0, 1)]
    split = [(0, 0, 1), (1, 0, 1), (0, 1, 1), (1, 1, 1)]
    tilted = [(0, 3, 1), (1, -4, 2)]
    A = series(good, 1)
    assert add(scale(A, F(5, 9)), scale(dilate(A, 2), F(4, 9))) == series(third, 1)
    print("One-copy ambiguity verified as an equality of Fourier polynomials.")
    print("Independent integer radii in [64,127], uniform delay [0,2*pi].")
    print("case        b          J-b^2       K         b^2+(1-b)^2/2")
    for name, data in [('two',good), ('three',third), ('split',split), ('unequal',tilted)]:
        b, J, K = pair(data, 64)
        upper = b*b + (1-b)**2/2
        print("%-10s  %-9s  %-10s  %-9s %s"%(name,b,J-b*b,K,upper))
        if name == 'three':
            assert K == F(1,4)+F(41,648) < upper
        if name == 'split':
            assert J-b*b >= F(1,32)
        if name in ('two','unequal'):
            assert K == upper and J-b*b == (1-b)**2/128
        x,y = four(data, 1000)
        assert (x == 0 and y == 1) == (name=='two')
    print("Four-setting determinant on commuting examples.")
    n = 0
    for length in range(1,5):
        for slopes in combinations(range(5), length):
            for weights in product([1,2],repeat=length):
                for intercepts in product([0,1],repeat=length):
                    levels = list(zip(slopes,intercepts,weights))
                    x,y = four(levels,100)
                    assert (x==0 and y>0) == (length==2 and weights[0]==weights[1])
                    n += 1
    print(n,"exact finite Fourier comparisons matched.")
    assert four([(0,0,1),(1,0,1),(0,1,1)],100)[0] > 0
    # When the sole sampled time is 2*pi an integer offset is invisible.
    for i in range(1,64):
        r=i/11
        def read(levels):
            return sum(float(z)*cos(2*pi*f) for f,z in series(levels,r).items())
        assert abs(read(good)-read(split)) < 1e-12
    print("63 frozen-clock trials alias the hidden split.")
    # Uniform duration [0,T], target slope gap 3, reference gap 2.
    print("Recovered squared gap ratio. Exact target 9/4.")
    for T in [.7, 1., 2.3]:
        row = []
        for h in [.1,.01,.001]:
            D = lambda gap: 1-cosine_average(T*gap*h)
            row.append(D(3)/D(2))
        print("T=%.1f"%T, " ".join("%.6f"%x for x in row))
        assert abs(row[-1]-2.25)<.00001
    for x,y in [(1,0),(0,1),(1,1),(1,-1)]:
        rate = ((x*x+y*y)/(x*x+4*y*y))**.5
        for z in [1., 2., 3.5]:
            a = cos(z*(x*x+y*y)**.5)**2
            b = cos(z*rate*(x*x+4*y*y)**.5)**2
            assert abs(a-b)<1e-12
    print("Direction-dependent timing can mimic a different table.")
    print("PASS. Synthetic examples only.")

if __name__ == "__main__":
    main()
