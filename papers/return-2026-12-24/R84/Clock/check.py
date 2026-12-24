"""R84 clock. Python 3 + SymPy. Symbolic spin blocks and numerical phase sums."""
from cmath import exp
from math import comb, cos, fsum, pi, prod, sin, sqrt, tan

import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions before running.")


def swap(i, j):
    out = s.zeros(16)
    for col in range(16):
        bits = list(f"{col:04b}")
        bits[i-1], bits[j-1] = bits[j-1], bits[i-1]
        out[int("".join(bits), 2), col] = 1
    return out


def blocks():
    H = swap(1,4) + swap(2,4) - swap(1,3) - swap(2,3)
    Cas = sum((swap(i,j) for i in range(1,5) for j in range(i+1,5)), s.zeros(16))
    singlet = s.Matrix([0, 1, -1, 0])/s.sqrt(2)
    triplets = s.Matrix.hstack(s.eye(4)[:,0], s.Matrix([0,1,1,0])/s.sqrt(2), s.eye(4)[:,3])
    a = s.kronecker_product(triplets, singlet)
    omega = 2*s.sqrt(2)
    b = H*a/omega
    assert H*b == omega*a
    assert a.H*a == b.H*b == s.eye(3)
    assert a.H*b == s.zeros(3)
    assert swap(3,4)*a == -a and swap(3,4)*b == b
    assert swap(1,2)*a == a and swap(1,2)*b == b
    assert Cas*a == 2*a and Cas*b == 2*b
    assert H*s.kronecker_product(singlet,singlet) == s.zeros(16,1)
    assert H**3 == 8*H
    print("PASS exact four-spin blocks, three orientations, singlet and common shift")


def near(actual, expected):
    assert abs(actual-expected) <= 2e-11*max(1e-32,abs(expected)), (actual,expected)


def stats(n):
    theta = pi/(n+2)
    b = [sin((j+1)*theta) for j in range(n+1)]
    B, C = fsum(b), fsum(t*t for t in b)
    p = [comb(n,j)/2**n for j in range(n+1)]
    e = fsum(v*v/r for v,r in zip(b,p))
    near(C,(n+2)/2)
    near(B,1/tan(theta/2))
    near(fsum(b[j]*b[j+1] for j in range(n)), C*cos(theta) if n else 0)
    top = (1+cos(theta))/2
    simple = (2*n+1)/(2*n+2)
    A = [C/B**2, C/e, C/(4**n*sin(theta)**2), comb(2*n,n)/4**n]
    # Each line has the same sharp best reliability except the last.
    # For n+1 Fourier degree including F, >n+1 uniform phase points
    # integrate exactly in exact arithmetic. Offset prevents relying on peaks.
    points = 4*n+13
    sums = [[] for _ in A]
    records = [[] for _ in A]
    for r in range(points):
        phi = 2*pi*(r+0.317)/points
        F = (1-cos(phi))/2
        z = -exp(-1j*phi)
        designed = [sqrt(t/B) for t in b]
        independent = [sqrt(t) for t in p]
        test = [t/sqrt(e*w) for t,w in zip(b,p)]
        near(fsum(t*t for t in test),1)
        weights = [
            abs(sum(t*t*z**j for j,t in enumerate(designed)))**2,
            abs(sum(w*t*z**j for j,(w,t) in enumerate(zip(independent,test))))**2,
            prod(cos((phi-(2*j+1)*theta)/2)**2 for j in range(1,n+1)),
            F**n,
        ]
        for i,w in enumerate(weights):
            assert 0 <= w <= 1+1e-12
            sums[i].append(w)
            records[i].append(F*w)
    for i,yield_ in enumerate(A):
        near(fsum(sums[i])/points,yield_)
        near(fsum(records[i])/fsum(sums[i]),simple if i==3 else top)
    assert A[0]+1e-14 >= A[1] and A[1]+1e-14 >= A[2]
    return top, *A[:3], simple, A[3]


def invariant():
    # Remove coherences between unequal total energies. The selected event
    # is unchanged by arbitrary common shifts, including nonuniform timing.
    n = 5
    theta = pi/(n+2)
    b = [sin((j+1)*theta) for j in range(n+1)]
    c = [sqrt(t/sum(b)) for t in b]
    for phase in [0, 0.13, 1.79, pi, 4.12]:
        rates = []
        for flag in (False,True):
            amplitudes = [0j]*(n+2)
            for j,t in enumerate(c):
                for r in (0,1):
                    sign = (-1)**(j+r*flag)
                    amplitudes[j+r] += sign * t*t * exp(-1j*(j+r)*phase)/2
            rates.append(fsum(abs(a)**2 for a in amplitudes))
        top, A, *_ = stats(n)
        near(sum(rates), A)
        near(rates[1]/sum(rates),top)
    print("PASS invariant joint readout across five common time shifts")


if __name__ == "__main__":
    blocks()
    invariant()
    print("n | Qmax | A optimized | A binomial | A local phases | Q all triplet | A all triplet")
    for n in [0,1,2,3,6,8,13,14,30,49]:
        print(n, *(f"{x:.10g}" for x in stats(n)), sep=" | ")
    assert stats(13)[0] < .99 <= stats(14)[0]
    assert stats(48)[4] < .99 <= stats(49)[4]
    print("PASS 99% thresholds of 14 and 49 blocks, conditional on acceptance")
    print("Model calculations only. No experimental data.")
