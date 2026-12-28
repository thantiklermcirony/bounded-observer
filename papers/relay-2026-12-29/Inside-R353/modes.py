"""R353. Relative clocks, synthetic tests only. Python 3.9+, standard library."""
from fractions import Fraction as F
from math import cos, exp, fsum, pi, sin, sqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def laplacian(n, edges):
    A = [[F(0)]*n for i in range(n)]
    for u,v,w in edges:
        for i,j in ((u,v), (v,u)):
            A[i][i] += w
            A[i][j] -= w
    return A


def inverse_det(A):
    """Rational elimination. Positive definite inputs need no pivot swaps."""
    n = len(A)
    rows = [r+[F(i==j) for j in range(n)] for i,r in enumerate(A)]
    det = F(1)
    for i in range(n):
        p = rows[i][i]
        assert p > 0
        det *= p
        rows[i] = [x/p for x in rows[i]]
        for j in range(n):
            if j != i:
                t = rows[j][i]
                rows[j] = [x-t*y for x,y in zip(rows[j], rows[i])]
    return [r[n:] for r in rows], det


def apply(A, v):
    return [sum(x*y for x,y in zip(r,v)) for r in A]


def dot(x, y):
    return sum(a*b for a,b in zip(x,y))


def checked_graph(n, edges):
    L = laplacian(n,edges)
    H, det = inverse_det([[x+F(1,n) for x in r] for r in L])
    H = [[x-F(1,n) for x in r] for r in H]
    for i,r in enumerate(L):
        assert apply(H,r) == [F(i==j)-F(1,n) for j in range(n)]
    assert all(sum(r)==0 for r in H)
    cost = 0
    for u,v,w in edges:
        z = w*(H[u][u]+H[v][v]-2*H[u][v])
        assert 0 < z <= 1
        cost += z
    assert cost == n-1
    return L,H,det


def two_web_check():
    webs = []
    for edges in ([(0,1,1),(1,2,1),(2,3,1),(3,0,1)],
                  [(0,1,1),(1,2,1),(2,0,1),(0,3,1)]):
        L,H,det = checked_graph(4, edges)
        m = [2-L[i][i] for i in range(4)]
        energy = [-a for a in m]
        score = dot(energy,apply(H,energy))
        print("det' L =",det,"| e^T L+ e =",score)
        webs.append((m,energy,H,det,score))
    assert [(w[3],w[4]) for w in webs] == [(16,0),(12,1)]

    def average(h, t):
        weights, observables = [],[]
        for m,e,H,_,_ in webs:
            for r in range(4):
                g = [float(x)+h*((i==r)-.25) for i,x in enumerate(e)]
                w = exp(-.5*t*dot(g,apply(H,g)))
                weights.append(w)
                observables.append(w*float(m[r]))
        return fsum(observables)/fsum(weights)

    for t in (1,4,16):
        step = 1e-5
        direct = (4/3)*(average(step,t)-average(-step,t))/(2*step)
        exact = t/(3*(1+exp(t/2)))
        assert abs(direct-exact) < 1e-8
        print(f"tau^2={t:2d} | all-mode slope {exact:.9f} | direct {direct:.9f}")


def same_bin():
    ell = F(1,4096)
    # Modes (1,1,-2), (1,-1,0) have eigenvalues ell and 1/8.
    L,_,_ = checked_graph(3,[(0,1,F(1,16)-ell/6),(0,2,ell/3),(1,2,ell/3)])
    for u,z in [([1,1,-2],ell),([1,-1,0],F(1,8))]:
        assert apply(L,u) == [z*x for x in u]
    for a,d in [("1/2",F(1,64)),("1",ell),("2",ell*ell)]:
        V = [d,1-d]
        M = V
        C = [-v for v in V]
        assert (sum(M),sum(V),sum(C)) == (1,1,-1)
        print(f"same bin (1,1,-1) | exponent {a} | lowest gain {d/(ell+d)}")


def response(V, M, C, lam, t):
    # Direct joint Gaussian update after tilting by exp(-t*(e+s)^2/(2*lam)).
    slope = -t*C/(lam+t*V)
    kappa = -C/M
    rho2 = C*C/(V*M)
    x = t*V/lam
    assert kappa*slope == rho2*x/(1+x)
    assert (kappa*slope >= F(9,10)) == ((10*rho2-9)*x >= 9)
    return kappa*slope


def synthetic_cycles():
    # tau^2=1. White clock is matched by mean squared edge difference.
    print("cycle n | lambda1 | white a=1/2 | relative a=1/2, 1, 2 | discrete a=1/2")
    for n in (16,64,256,1024):
        lam = 4*sin(pi/n)**2
        sigma2 = (n-1)/(2*n)
        v = sqrt(lam)
        white = sigma2*v/(1+sigma2*v)
        x = v/lam
        discrete = 2*x*exp(-x)/(1+exp(-x))
        print(f"{n:4d} | {lam:.9g} | {white:.9g} | "
              f"{x/(1+x):.9g}, 0.5, {lam/(1+lam):.9g} | {discrete:.9g}")
    for n in range(3,14):
        _,H,det = checked_graph(n,[(i,(i+1)%n,1) for i in range(n)])
        assert det == n*n
        assert all(H[i][i]==F(n*n-1,12*n) for i in range(n))
    print("Exact covariance and determinant checks passed on cycles 3 through 13.")


def main():
    two_web_check()
    same_bin()
    for t in [F(1,4),F(1),F(9),F(10000)]:
        for z in [F(1,16),F(1),F(2)]:
            for c in [F(1),F(3,4),F(0),F(-1)]:
                response(F(1),F(1),c,z,t)
    assert response(F(1),F(1),F(-1),F(1),F(9)) == F(9,10)
    print("48 exact Gaussian slope and 90% threshold comparisons passed.")
    synthetic_cycles()
    z = [0.3,0.7,1.4]
    target = exp(-.5*sum(x*x for x in z))
    for M in [2,16,128,1024]:
        value = 1.
        for x in z:
            value *= cos(x/sqrt(M))**M
        upper = sum(x**4 for x in z)/(6*M)
        assert abs(value-target) < upper
        print(f"finite clock M={M:4d} | absolute error {abs(value-target):.8g} < {upper:.8g}")


if __name__ == "__main__":
    main()
