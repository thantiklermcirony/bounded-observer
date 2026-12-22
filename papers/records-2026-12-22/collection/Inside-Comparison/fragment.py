"""Fragment.md. Python 3 and NumPy, deterministic, no external data."""
from math import acosh, cos, cosh, erf, exp, expm1, lgamma, log, log1p, pi, sin, sinh, sqrt
import numpy as np


def distance(M):
    return np.abs(np.linalg.eigvalsh(M)).sum()/2


def power(v, k):
    x = np.ones(1)
    for _ in range(k):
        x = np.kron(x, v)
    return x


def formulas(r, k, j):
    # r = -log(v). Avoid cancellation close to equal sizes.
    x = -expm1(-2*r*j)
    natural = exp(-r*(k-j))
    parity = natural*x/(-expm1(-2*r*k))
    gap = (2*sin(pi/(2*k))**2 + 2*sinh(r/2)**2)/cosh(r)
    return sqrt(x), parity, natural, gap


def x_counts(v, j):
    # Two mirrored binomial laws. Sum their difference above the tie.
    d = sqrt((1-v)*(1+v))
    a, b = log1p(d)-log(2), log1p(-d)-log(2)
    total = 0.
    for i in range(j//2+1, j+1):
        log_c = lgamma(j+1)-lgamma(i+1)-lgamma(j-i+1)
        total += exp(log_c+i*a+(j-i)*b) - exp(log_c+i*b+(j-i)*a)
    return total


def check(v, k):
    a, b = sqrt((1+v)/2), sqrt((1-v)/2)
    p, q = np.array([a, b]), np.array([a, -b])
    P, Q = power(p, k), power(q, k)
    cats = [(P+s*Q)/np.linalg.norm(P+s*Q) for s in [1, -1]]
    lam = (1+v**k)/2
    np.testing.assert_allclose((np.outer(P,P)+np.outer(Q,Q))/2,
        sum(w*np.outer(c,c) for w,c in zip([lam,1-lam], cats)), atol=1e-12)

    # Independent classical calculation by conditioning all strings on parity.
    probs = P**2
    parity = np.array([bin(x).count("1")%2 for x in range(2**k)])
    sectors = [probs*(parity == z) for z in [0,1]]
    sectors = [w/w.sum() for w in sectors]
    D = []
    for j in range(k+1):
        O, F, B, gap = formulas(-log(v), k, j)

        def reduced(psi):
            M = psi.reshape(2**j, -1)
            return M @ M.T

        dr = reduced(P) - reduced(Q)
        r0, r1 = [reduced(c) for c in cats]
        ds = r0-r1
        classical = [w.reshape(2**j,-1).sum(axis=1) for w in sectors]
        D.append(abs(classical[0]-classical[1]).sum()/2)
        Bdirect = 2*distance(lam*r0-(1-lam)*r1)
        np.testing.assert_allclose([distance(dr), distance(ds), D[-1], Bdirect],
                                   [O, F, F, B], atol=2e-12, rtol=0)
        left, right = P.reshape(2**j,-1), Q.reshape(2**j,-1)
        other = distance(left.T @ left - right.T @ right)
        np.testing.assert_allclose(Bdirect**2 + other**2, 1., atol=2e-12, rtol=0)
        if j == 0:
            continue
        plus, minus = power(p, j), power(q, j)
        U = np.column_stack([(plus+s*minus)/np.linalg.norm(plus+s*minus)
                             for s in (1,-1)])
        for theta in (0., pi/7, pi/4, pi/2):
            y = U @ [cos(theta/2), sin(theta/2)]
            np.testing.assert_allclose([abs(y@dr@y), abs(y@ds@y)],
                [O*sin(theta), F*cos(theta)], atol=2e-12, rtol=0)
        assert x_counts(v,j) <= O + 1e-12

    # Predict the spectral gap using only three consecutive classical distances.
    h = np.array([0.,1.,-1.,0.])/sqrt(2)
    g = np.array([b*b,0.,0.,-a*a])
    pair = np.outer(h,h)+np.outer(g,g)/(g@g)
    H = sum(np.kron(np.eye(2**i),np.kron(pair,np.eye(2**(k-2-i)))) for i in range(k-1))
    levels = np.linalg.eigvalsh(H)
    np.testing.assert_allclose(levels[:3],[0.,0.,gap],atol=1e-12,rtol=0)
    if k%2 == 0:
        inferred_r = (2/k)*acosh(max(1, 1/(2*D[k//2])))
        assert abs(1-cos(pi/k)/cosh(inferred_r)-levels[2]) < 1e-10
    for j in range(1,k):
        predicted = 1 - 2*D[j]*cos(pi/k)/(D[j-1]+D[j+1])
        assert abs(predicted-levels[2]) < 1e-10


if __name__ == "__main__":
    for k in range(2,9):
        for v in (0.25, 0.6, 0.8, 0.97):
            check(v,k)
    print("28 full matrix checks passed (k=2..8, v=0.25,0.6,0.8,0.97).")
    print("Every fragment size: partial trace, classical parity, natural priors,")
    print("complementary guessing, measurement ellipse and gap from adjacent sizes.")
    print("Advantages = 2*success-1. B includes the natural prior.")
    print("Fixed v=0.8, k=64")
    print(" j      O(opt)       O(X)        F(equal)       B(natural)")
    for j in [0,1,8,16,32,48,63,64]:
        O,F,B,_ = formulas(-log(0.8),64,j)
        print(f"{j:2d}   {O:.9f}  {x_counts(0.8,j):.9f}  {F:.9e}  {B:.9e}")
    print("m=n+1, k=n(n+1), j=k/2; A->1, f=1/2")
    print("   n       k     O(opt)      O(X)     F(equal)   B(natural)   k^2 gap")
    for n in [2,5,10,25,100,200]:
        k = n*(n+1)
        r = log1p(1/(2*k))
        O,F,B,gap = formulas(r,k,k//2)
        print(f"{n:4d} {k:7d}   {O:.7f}  {x_counts(exp(-r),k//2):.7f}  "
              f"{F:.7f}  {B:.7f}   {gap*k*k:.7f}")
    print(f"limit          {sqrt(1-exp(-0.5)):.7f}  {erf(0.5):.7f}  "
          f"{sinh(0.25)/sinh(0.5):.7f}  {exp(-0.25):.7f}   {pi*pi/2+1/8:.7f}")
    lip = 4*log(2)/(0.4*0.6)
    prob = 2*exp(-100000*(0.1/lip)**2/2)
    assert prob < 0.05
    print(f"Half-block inversion, F>=0.4: Lipschitz bound {lip:.7f}.")
    print(f"100000 iid trials: error > 0.1 in k^2 gap has probability <= {prob:.7f}.")
