"""R166. A positive-temperature source distinguishes the two ZZ drift signs.

Run with Python 3.10+ and NumPy, assertions enabled. Matrices and histories
are constructed. No measurements of nature are used.

K_h = h g Z tensor Z with g > 0, h = +/-1. The additions are F and R.
The source has to be prepared for K_h before each run, then isolated.
For two independent copies the signed product of two Lüders swap readings,
with one history and its equal-duration baseline between them, has mean
f_h(beta) = |Tr(rho_h(beta) W_h)|^2. Here W_h = exp(i T K_h) U_h, and
rho_h = (I - h t ZZ)/4 with t = tanh(beta g).

Let a,b be the half-traces of W_+ on the ZZ=+1,-1 diagonal blocks,
respectively. The spin reversal (Y tensor Y) times complex conjugation
takes W_+ to W_- and preserves the parity sectors. Its action on the
Hamiltonians is H -> -J H J^{-1}, since J is antiunitary. Hence

    f_+(beta) = |((1-t)a + (1+t)b)/2|^2,
    f_-(beta) = |((1+t)a + (1-t)b)/2|^2.

These hold for every common switched history, even if W mixes sectors.
In particular f_+(beta)=f_-(-beta), both agree at zero beta, and
f_+ - f_- = t (|b|^2 - |a|^2). Its absolute value is at most |t|.
The signed beta and the assumption about sector occupations carry
information which is absent from the uniform comparison.
"""
from fractions import Fraction as Q
from math import asin, factorial, log, pi, sqrt, tanh
import numpy as np


I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
ZZ = np.kron(Z, Z)
YY = np.kron(Y, Y)
F = np.kron(X, I) + np.kron(I, X)
R = np.kron(Z, I) + 2*np.kron(I, Z)
ADDITIONS = {"K": 0*ZZ, "F": F, "R": R}
BELL = np.array([[1, 0, 0, 1], [1, 0, 0, -1],
                 [0, 1, 1, 0], [0, 1, -1, 0]]) / sqrt(2)


def check(a, b):
    np.testing.assert_allclose(a, b, rtol=0, atol=2e-11)


def forward(h, duration):
    vals, vecs = np.linalg.eigh(h)
    return (vecs * np.exp(-1j*duration*vals)) @ vecs.conj().T


def relative(k, schedule):
    # Labels are chronological and denote additions to the unchanged drift.
    u = np.eye(4)
    total = 0
    for label, duration in schedule:
        u = forward(k + ADDITIONS[label], duration) @ u
        total += duration
    return forward(k, total).conj().T @ u


def reading(w, k, beta):
    weights = np.exp(-beta*np.diag(k))
    rho = np.diag(weights / sum(weights))
    return abs(np.trace(rho @ w))**2


def compare(g, schedule, beta):
    k = g*ZZ
    pos = relative(k, schedule)
    neg = relative(-k, schedule)
    check(neg, YY @ pos.conj() @ YY)
    a = (pos[0, 0]+pos[3, 3])/2
    b = (pos[1, 1]+pos[2, 2])/2
    t = tanh(beta*g)
    fp = reading(pos, k, beta)
    fm = reading(neg, -k, beta)
    check(fp, abs(((1-t)*a+(1+t)*b)/2)**2)
    check(fm, abs(((1+t)*a+(1-t)*b)/2)**2)
    check(fp-fm, t*(abs(b)**2-abs(a)**2))
    assert abs(fp-fm) <= abs(t)+2e-11
    check(fp, reading(neg, -k, -beta))
    check(fm, reading(pos, k, -beta))
    check(reading(pos, k, 0), reading(neg, -k, 0))
    check(reading(pos, k, 0), abs(np.trace(pos)/4)**2)
    return fp, fm


def test_symmetry():
    rng = np.random.default_rng(166)
    for j in range(128):
        g = rng.uniform(.05, 3.5)
        beta = rng.uniform(.01, 3)
        labels = ["F", "R", "K"] + list(rng.choice(["F", "R", "K"], j % 9))
        rng.shuffle(labels)
        schedule = [(label, rng.uniform(.01, 2.5)) for label in labels]
        compare(g, schedule, beta)
    print("128 mixed histories: uniform equality, reflected-beta equality and contrast bound.")


def test_single():
    # R commutes with K_h. Thus W_h=exp(-isR) has a=cos(3s), b=cos(s).
    # cos(s)^2 - cos(3s)^2 = 2x(1-x^2), x=cos(2s).
    # Its maximum is 4/(3 sqrt(3)) at x=1/sqrt(3).
    # At s=pi/6 the gap factor is 3/4. beta*g=log(3) gives t=4/5.
    t = Q(4, 5)
    fp = 3*(1+t)**2/16
    fm = 3*(1-t)**2/16
    assert (fp, fm, fp-fm) == (Q(243, 400), Q(3, 400), Q(3, 5))
    schedule = [("R", pi/6)]
    for g in (0.25, 1, 2.5):
        check(compare(g, schedule, 0), [3/16, 3/16])
        check(compare(g, schedule, log(3)/g), [float(fp), float(fm)])
        s_opt = np.arccos(1/sqrt(3))/2
        p, q = compare(g, [("R", s_opt)], log(3)/g)
        check(p-q, float(t)*4/(3*sqrt(3)))
    print("One R hold at pi/6. Equal weights: 3/16 for both signs.")
    print("beta*g=log(3). K+ gives 243/400, K- gives 3/400. Gap 3/5.")

    # A passive but non-Gibbs state on K_- may have different occupations
    # within a degenerate ground space. The example is full rank.
    # At pi/6 the two ground contributions are imaginary with opposite signs.
    # Squared magnitude is 3/5 + (1/10)^2 * 3/4 = 243/400.
    x = sqrt(3/5)
    rho = np.diag([(.9+x)/2, .05, .05, (.9-x)/2])
    assert rho[0, 0] >= rho[3, 3] > rho[1, 1] == rho[2, 2] > 0
    check(np.trace(rho), 1)
    check(abs(np.trace(rho @ relative(-ZZ, schedule)))**2, float(fp))
    assert Q(3, 5) + Q(1, 10)**2 * Q(3, 4) == fp
    print("A passive non-Gibbs K- state also gives 243/400 in this one comparison.")
    return fp, fm


def test_optimal():
    # Use the Bell basis (Phi+, Phi-, Psi+, Psi-). Group by parity p=+1,-1.
    # F couples the two bright (+) Bell vectors with strength 2 and kills
    # both dark (-) vectors. On the bright pair K_+ + F = g Z + 2 X.
    # For u=pi/omega, omega=sqrt(g^2+4), its forward bright propagator is -I.
    # The dark pair follows baseline. Thus the full F hold commutes with
    # K_+ at its endpoint and the relative F block is diag(exp(i phi_p),1)
    # where phi_p=pi+p*g*u. The R block is exp(-i*s*q_p*X), q_p=3,-1.
    #
    # In one cycle F then R, remove exp(i phi_p/2). The remaining SU(2)
    # block has half-trace x_p=cos(phi_p/2) cos(s*q_p). With the chosen g,
    # s=pi/6 gives x_+=0, x_-=1/2. All completed holds commute with K_+,
    # so three cycles cube these blocks. Cayley-Hamilton gives half-trace
    # 4*x_p^3 - 3*x_p, exactly 0,-1. Restoring the phases gives |a|=0,
    # |b|=1, attaining the universal gap bound for this value of g.
    r = 2*asin(1/sqrt(3))/pi
    g = 2*r/sqrt(1-r*r)
    omega = sqrt(g*g+4)
    u, s = pi/omega, pi/6
    cycle = [("F", u), ("R", s)]
    k = g*ZZ
    block = BELL @ relative(k, cycle) @ BELL.T
    check(block[:2, 2:], np.zeros((2, 2)))
    check(block[2:, :2], np.zeros((2, 2)))
    for p, q, start, expected in ((1, 3, 0, 0), (-1, -1, 2, .5)):
        phi = pi+p*g*u
        w = block[start:start+2, start:start+2]
        check(w, forward(q*X, s) @ np.diag([np.exp(1j*phi), 1]))
        v = np.exp(-1j*phi/2)*w
        check(np.linalg.det(v), 1)
        check(np.trace(v)/2, expected)
        check(np.trace(v @ v @ v)/2, 4*expected**3 - 3*expected)
    check(BELL @ relative(k, cycle*3) @ BELL.T, block @ block @ block)
    assert [4*x**3-3*x for x in (Q(0), Q(1, 2))] == [0, -1]
    t = Q(4, 5)
    fp, fm = (1+t)**2/4, (1-t)**2/4
    assert (fp, fm, fp-fm) == (Q(81, 100), Q(1, 100), t)
    check(compare(g, cycle*3, 0), [.25, .25])
    check(compare(g, cycle*3, log(3)/g), [float(fp), float(fm)])
    print("Three tuned F,R cycles. Equal weights: 1/4 for both signs.")
    print("beta*g=log(3). K+ gives 81/100, K- gives 1/100. Optimal gap 4/5.")
    return fp, fm


def test_risk(means, n, threshold, last_negative):
    # Each sign product Y has range [-1,1], expectation f_h in the ideal
    # model, and a mean bias bounded by 2*delta if its negative-outcome
    # probability differs from ideal by at most delta. Decide K+ iff the
    # observed mean exceeds the midpoint of the two ideal means.
    # A one-sided Hoeffding bound for independent products is
    # exp(-n*margin^2/2). The exact rational sum below proves it is <1%.
    fp, fm = means
    delta = Q(1, 100)
    assert threshold == (fp+fm)/2
    assert 1-Q(2*last_negative, n) > threshold >= 1-Q(2*(last_negative+1), n)
    margin = (fp-fm)/2 - 2*delta
    assert margin > 0
    z = n*margin**2/2
    assert sum(z**j/factorial(j) for j in range(17)) > 100
    print(f"{n} trials: choose K+ for at most {last_negative} negative products. "
          "Each error <1% at event bias <=1/100.")


def paired():
    # Two active groups, 4 levels each. Work in the pulled-back basis of
    # a hypothetical rival. The two marginals stay fixed, the correlations
    # may change, and reversing one group negates its local generator.
    rng = np.random.default_rng(2486)
    one = np.eye(4)
    for j in range(20):
        a = rng.normal(size=(16,16))+1j*rng.normal(size=(16,16))
        rho = a @ a.conj().T
        rho = rho/rho.trace()
        l = np.einsum('ikjk->ij', rho.reshape(4,4,4,4))
        r = np.einsum('kikj->ij', rho.reshape(4,4,4,4))
        prod = np.kron(l,r)
        A,B = l-one/4,r-one/4
        x,y = (l@A).trace().real,(r@B).trace().real
        assert min(x,y)>1e-5
        for state in (rho,prod):
            for sign in (1,-1):
                for m in (A,B):
                    _,v = np.linalg.eigh(m)
                    P = np.outer(v[:,0],v[:,0].conj())
                    G = one-2*P
                    local = l if m is A else r
                    w = np.kron(G,one) if m is A else np.kron(one,G)
                    h = ((state@w).trace()*w.trace().conjugate()/16).real
                    check(h,.5*(1-2*(local@P).trace().real))
                def coeff(t):
                    W = np.kron(forward(A,-t),forward(B,-t*sign))
                    z = W.trace()/16
                    w = (state@W).trace()
                    h = (w*z.conjugate()).real
                    check(abs(z*w)**2-h*h, (w*z.conjugate()).imag**2)
                    return ((w*z.conjugate()).imag/t)**2
                check((4*coeff(.005)-coeff(.01))/3,(x+sign*y)**2)
        assert (x+y)**2>(x-y)**2
    print("20 correlated states and product rivals. Mixed reflections and paired signs.")

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the checks.")
    test_symmetry()
    paired()
    single = test_single()
    tuned = test_optimal()
    test_risk(single, 128, Q(123, 400), 44)
    test_risk(tuned, 64, Q(41, 100), 18)
    print("PASS. Exact scalar checks and numerical matrix examples only.")
