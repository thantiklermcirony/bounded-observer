"""R303. Deterministic outward bounds for the classical size model.
No Monte Carlo, quantum simulation, or external input.
"""
from fractions import Fraction as F
from math import exp, log, log2, sqrt


H = 256
Q = 10**12
END = 18
L = 693147180559
root = 1002711275050  # floor(Q * 2^(1/H))
energies = (1, 1, 3, 3, 5, 5)


def up(a, b):
    return (a+b-1)//b


def grid():
    approx = 2*sum(F(1, (2*j+1)*3**(2*j+1)) for j in range(18))
    assert F(L,Q) < approx < approx + F(3, 3**37) < F(L+1,Q)
    assert root**H <= 2*Q**H < (root+1)**H
    assert Q*5 < 8*L and after_bin(END*H, 1, L+1, True) <= (END-1)*H
    assert 7*Q < 12*L
    low, high = [Q], [Q]
    for i in range(END*H):
        low.append((low[-1]*root)//Q)
        high.append(up(high[-1]*(root+1), Q))
    return low, high


def after_bin(j, e, ell, ceiling):
    # H*g_e(j/H) with ln(2) replaced by ell/Q
    a = max(0, 2*j*ell - H*e*Q)**2
    b = 4*j*ell**2
    return up(a,b) if ceiling else a//b


def psi_upper(t):
    # Upper estimate of Q*f(t/Q).
    return Q//2-Q*Q//(12*t)+up(Q**4, 120*t**3)


def psi_lower(t):
    return Q//2-up(Q*Q, 12*t)


def certify():
    """Closed upper endpoints, singleton lower endpoints only where needed."""
    lo, hi = grid()
    table = [[(0,)*6 for _ in range(H+1)] for _ in range(2)]
    for j in range(H+1, END*H+1):
        D, E = lo[j-1], hi[j]
        row = []
        for e in (1, 3, 5):
            a = after_bin(j-1,e,L,False)
            b = after_bin(j,e,L+1,True)
            assert 0 <= a <= b < j
            d, f = lo[a], hi[b]
            pmin = (Q*d)//(E+d)
            pmax = up(Q*f, D+f)
            assert 0 < pmin <= pmax < Q
            least = up(2*Q**3*(E-d), L*(E+d)*(D+Q))
            chance = up(Q**2*(psi_upper(E)+psi_upper(f)-psi_lower(D+d)), L*d)
            row.extend([(max(0,a-1), b, pmin, pmax, least, chance)]*2)
        for kind, records in enumerate(table):
            amounts = []
            for i,(a,b,_,_,l,c) in enumerate(row):
                nxt = max(records[k][(i+1)%6] for k in range(a,b+1))
                amounts.append(nxt + (l if kind == 0 else c))
            v = [max(amounts)]*6
            for _ in range(12):
                for i in range(5,-1,-1):
                    _,_,pmin,pmax,_,_=row[i]
                    old = v[(i+1)%6]
                    diff = amounts[i]-old
                    p = pmax if diff > 0 else pmin
                    v[i] = old + up(p*diff,Q)
            records.append(tuple(v))
    for name, rows, ceiling in zip(('least','chance'), table, (458,814)):
        peak, idx = max((max(row),i) for i,row in enumerate(rows))
        assert peak*1000 < (ceiling-2)*Q
        cap = F(peak,Q) + F(2,1024)
        assert cap < F(ceiling,1000)
        print(f"{name:6s}  finite-grid bound {peak/Q:.12f}  "
              f"peak bin ends {idx/H:.8f}  global below {ceiling/1000:.3f}")


def limits():
    ln = log(2)
    A = B = A1 = B1 = V = 0.
    for e in energies:
        p = 1/(1+exp(e))
        k = e**2/(4*ln**2)
        A += (-p*log2(p)-(1-p)*log2(1-p))/6
        B += p*e/ln/6
        A1 -= k*e*p*(1-p)/6
        B1 += k*p*(e*(1-p)-1)/6
        V += p*(1-p)*(e/ln)**2/6
    t, c = 1/B, 1/(A+B)
    t1, h1 = -B1/B**2, A1/B-A*B1/B**2
    assert abs(c/t+A*c-1) < 1.e-12
    assert abs(A*t-1.828824449425) < 1.e-12
    assert abs(A*c-.646496268016) < 1.e-12
    print(f"A {A:.12f}  B {B:.12f}  V {V:.12f}")
    print(f"A1 {A1:.12f}  B1 {B1:.12f}")
    print(f"Per initial bit   attempts {t:.10f}   entropy {A*t:.10f}")
    print(f"Crossing   attempt/N {c:.10f}   remaining/N {A*c:.10f}")
    print(f"Coefficients of ln(N)   attempts {t1:.10f}   entropy {h1:.10f}")
    print(f"Gaussian scales   T {sqrt(V*t)*t:.9f}  H {A*sqrt(V*t)*t:.9f}  "
          f"C {sqrt(V*c)*c:.9f}  remaining {A*sqrt(V*c)*c:.9f}")
    print("Initial   E[T] leading    with log term    E[H] with log term")
    for n in (160,640,2560):
        print(f"{n:7d}   {n*t:12.5f}    {n*t+t1*log(n):13.5f}    "
              f"{n*A*t+h1*log(n):18.5f}")


if __name__ == "__main__":
    limits()
    certify()
