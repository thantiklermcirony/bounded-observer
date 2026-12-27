"""R284. A finite stationary charge source with a small adjacent flag.

The output letter a in {0,1,2} is empty, normalized Bell or full.
Their degeneracies c=(1,2,1) count equal-amplitude microstrings of
R283. Charge is measured in pairs. At every contact the input provides
one pair. With store levels i=0,...,D use the SAME isometry

    |i> -> sum_a sqrt(T[i,i+1-a]) |a> |i+1-a>.

Omit invalid destinations. Each row sums to one in probability and
the images of different i have different total charge. There is one
state per store level and no neutral memory. A diagonal initial law
pi stationary for T recurs on tracing the output. This is a general
conserving isometry. Gaussian gates are not assumed. Comparisons are
to the common-phase product averaged over phase, on the raw outputs.

First construction
------------------
Put u=1/(D+2), x_i=(i+1)u and h_i=h(x_i)=[x_i(1-x_i)]^4. Extend by
zero. Let P be the killed walk with weights (1,2,1)/4 on the three
destinations. Define l=Ph and Z=sum h_i l_i. The transformed walk

    T[i,j]=P[i,j] h_j/l_i,    pi_i=h_i l_i/Z

has detailed balance. Each allowed microstring leading to j has
amplitude sqrt(h_j/(4 l_i)). The common marginal stay probability
is sum h_i^2/(2Z), strictly GREATER than 1/2 because P loses at its
ends. Each of the two other letters takes half the remaining mass.

Write r_i=sqrt(h_i/l_i), zero outside. In the adjacent block of total
output k, start i ends at j=i+2-k. Set m_a=c_a c_(k-a), omitting
impossible letters, and d=sum m_a=choose(4,k). In the normalized basis
|a,k-a> the stationary amplitudes including sqrt(pi_i) are

    v_i[a]=sqrt(h_i h_j m_a) r_(i+1-a)/(4 sqrt(Z)).

The reduced block is sum_i |v_i><v_i|. In particular only the middle
multiplier distinguishes two orderings with common endpoints. By
R283 compare.py the passive mismatch effect here is exactly rejection
of the direction sqrt(m/d), for either interferometer. The ideal block
has entries sqrt(m_a m_b)/16. The exact flag F is

    sum_(i,k) h_i h_j/(16Z) sum_(a<b) m_a m_b/d
                                      (r_(i+1-a)-r_(i+1-b))^2.

Constants, with H=int h^2 and J=int (h')^2 on [0,1]
---------------------------------------------------
    F/u^6 -> int h^2 [(h''/h)']^2 /(256H) = 25415/28.
    (Pr[stay]-1/2)/u^2 -> J/(8H) = 17/7.
    trace distance of adjacent pair / u^2 -> 3J/(16H) = 51/14.

Indeed l=h+u^2 h''/4+O(u^4) on compact interior intervals. There
r=1-u^2 h''/(8h)+O(u^4). The weighted squared separations of a,b
in the flag formula, sum_(a<b) m_a m_b (a-b)^2 /d, are 0,1,2,1,0.
Thus the first coefficient is 4/(16*64). For the other two limits
write H_u=u sum h_i^2. Summation by parts gives

    u sum h_i h_(i+s) = H_u - s^2 u^2 J/2 + o(u^2)

for fixed s by squaring differences. Hence uZ=H_u-u^2 J/4+o(u^2).
Multiplying the shifted product by two r factors adds u^2 J/4+o(u^2)
to its scaled sum since int h h''=-J. Thus for s=2-k each actual
block minus the ideal is u^2 (1-s^2) J/(2H) times the ideal block,
plus o(u^2) entrywise. Taking half the sum of trace norms gives the
stated distance. All constants follow from polynomial integration.

Endpoint control for these expansions is essential. At distance t
from the nearer endpoint in [0,1], t>=4u, all h at shifts up to
two steps are comparable to t^4. On the intervening interval the
central second difference divided by h is O(u^2/t^2) and its
derivative O(u^2/t^3), by the second-difference integral formula
and |h^(j)|=O(t^(4-j)) for j<=3. Since l/h>=1/2 this bounds r-1
and r' in the same way. Thus the weighted flag integrand divided by
u^6 is O(t^2), and the weighted r-product correction divided by u^2
is O(t^6). At t<4u use r<=sqrt(2) and h_i h_j=O(u^8). This proves
the Riemann limits including all boundary rows.

Counts
------
Let X_t be the store and S_n the total output count. Pathwise
S_n=n+X_0-X_n. Write f=i-E_pi i, mu=(T-I)f, M=E_pi mu^2 and
V=Pr[move]. For either lazy construction in this file

    Var S_n=2 <f,(I-T^n) f>_pi
           = nV - 2 sum_(j=1)^(n-1) (n-j)<mu,T^(j-1) mu>_pi.

The second identity follows by taking second differences, or by
reversibility of the preceding increment conditional on the current
state. The spectrum is in [0,1]. Here T is similar to diag(r) P
diag(r), positive semidefinite by the squared adjacent sums form of P.
For the fixed-stay alternative below, T is half identity plus half
a reversible stochastic matrix. For D>=1 and n>=1 put y=2M/V. Then

    V [1-(1-y)^n]/y <= Var S_n <= min(nV,2 Var_pi i).

Indeed weight each eigenvalue lambda by its squared f coefficient
times 2(1-lambda)/V. These weights sum to one with mean 1-y.
Use Jensen on 1+lambda+...+lambda^(n-1). At fixed D the variance
increases to 2 Var_pi i by irreducibility. Here mu_i equals
(h_(i+1)-h_(i-1))/(4 l_i), so M/u^2 -> J/(4H) by the same endpoint
estimates. Also u^2 times the variance plateau tends to 1/38 from
the density h^2/H. Thus Var S_n is of order min(n,D^2) uniformly.
For n=o(D^2) it is asymptotic to n/2 as D grows. The local success
of the passive comparison does not remove the global count limit.

Comparison with an exact one-contact law
---------------------------------------
Now require stationary Pr[stay]=1/2. Even variable row probabilities
cannot attain the sixth power in this one-state-per-level model with
the three specified letters. Write p_i,s_i,q_i for up, stay and down,
a_i=sqrt(p_i q_(i+1)), and a_-1=a_D=0. Stationarity implies detailed
balance by summing flux across each cut. In sector k=2 the three
absolute amplitudes at start i are (a_i,s_i,a_(i-1)). Phases cannot
reduce rejection relative to these positive amplitudes. Put

    b_i=a_i-s_i/2,    e_i=a_(i-1)-s_i/2.

The positive rejection here is E[(b+e)^2/3+(b-e)^2/2], hence
F >= (2/3) E[b^2+e^2]. Detailed balance gives
E[a_i^2+a_(i-1)^2]=E[p^2+q^2]. Since E(1-s)^2=E s^2,

    M=E(p-q)^2=2 E[a_i^2+a_(i-1)^2-s_i^2/2] <= 3 sqrt(F).

Factor the differences of squares and apply Cauchy using
E[(a_i+s_i/2)^2+(a_(i-1)+s_i/2)^2] <= 2 E[p^2+q^2+s^2/2] <= 3/2.
As <f,mu>_pi=-V/2=-1/4 and Var_pi i<=D^2/4, M>=1/(4D^2). Thus
F>=1/(144 D^4). Also Var S_2=1-2M instead of 1 for the ideal.
The bounded test (S_2-2)^2/4 gives trace distance at least M/2.

More generally let S=E s. The same argument retains the term
2 S-1 and bounds the squared second factors by 2-S, giving

    (1-S)^2 / D^2 <= M,    |M-(2 S-1)| <= sqrt(6(2-S) F).

In particular a flag of order D^-6 forces a positive stay excess
of at least order D^-2, even with variable row probabilities. In
the transformed walk the leading coefficient of M indeed equals
twice that of the stay excess. This constraint uses a single state
per store level and the specified triplet. It makes no assertion
about extra memory or more general charge-degenerate outputs.

Both orders are attained with s_i identically 1/2. Set w=1/(D+1)
and take a positive shape g on (0,1), smooth up to the endpoints
with quadratic zeros there. Let W_i=g(iw)^2, R=sum W_i. Choose

    pi_i=(W_i+W_(i+1))/(2R),    p_i=W_(i+1)/(2(W_i+W_(i+1))),
    q_i=1/2-p_i.

Then the k=1 and k=3 flags vanish exactly. For the other flag,

    a_i = W_(i+1)/(2 sqrt((W_i+W_(i+1))(W_(i+1)+W_(i+2)))).

At x=(i+1)w in the interior, a_i=1/4-w^2 g''/(8g)+o(w^2).
Here (p_i-q_i)/w tends to g'/(2g). At distance t>=2w from either
end the two deviations a_i-1/4 and p_i-q_i are O(w^2/t^2) and
O(w/t) by Taylor expansion with g comparable to t^2. The omitted
end rows have mass O(w^5). Therefore

    F/w^4 -> int (g'')^2 /(48 int g^2),  M/w^2 -> int (g')^2 /(4 int g^2).

For symmetric shapes the distance divided by M tends to (1+sqrt(3))/4.
Indeed k=1,3 agree exactly. In k=2 put v=M/4 and b=a_i-1/4.
E a_i^2=E q_i^2=1/16+v, so E b=2v+O(w^4), since E b^2=O(w^4).
By reflection and Cauchy the block difference is v times
[[1,1,1],[1,0,1],[1,1,1]] plus O(w^4). Each extreme k=0,4 loses v.
The nonzero eigenvalues of the displayed matrix are 1 +/- sqrt(3).

Within the fixed-row-stay family even the leading flag constant has
a sharp lower bound. Extend H_i=sqrt(pi_i) by zero on the integers
and put delta_i=a_i-1/4. Then

   delta_i H_(i+1)+delta_(i-1) H_(i-1) = -(Delta H)_i/4,

where Delta is the centered second difference. This follows from
a_i H_(i+1)=p_i H_i, including zero-weight rows by detailed balance.
Squaring and summing gives ||Delta H||^2 <= 48 F. To see the sharp
continuum constant convolve the point masses H_i with the triple
convolution of the indicator of [0,1]. The resulting function B
is supported on [0,D+3] and clamped there (value and slope zero).
Its second derivative is the shifted second difference on each unit
interval. Integration of the quadratic pieces gives

   ||B||^2=1-||first difference H||^2/4+||Delta H||^2/120.

Equivalently the three autocorrelations at shifts 0,1,2 are
66/120,26/120,1/120. The first difference squared norm is at most
||Delta H|| by summation by parts. Thus along any sequence with
bounded D^4 F the norm of B tends to one. On a unit interval the
minimum ratio int (g'')^2/int g^2 for clamped functions is omega^4,
where omega=4.73004074486... is the least positive root of
cos(omega) cosh(omega)=1. Indeed a normalized minimizer exists by
compactness (bounded second derivatives in L^2 give equicontinuous
first derivatives and weak lower semicontinuity). Variation gives
g''''=omega^4 g and the four boundary conditions give the stated
determinant. Conversely each positive root gives an admissible mode.
Rescaling B proves liminf D^4 F >= omega^4/48.

The first mode below attains this limit. With y=omega/2 it is
cosh(z)/cosh(y)-cos(z)/cos(y), z=omega(x-1/2). Here tan y=-tanh y.
It decreases strictly for 0<z<y since sinh(z)/sin(z) increases
there and the derivative vanishes at y. Thus it is positive inside
with quadratic endpoint zeros. The elementary shape x^2(1-x)^2
already gives 504/48=10.5. This sharper constant assumes stay
probability 1/2 at each occupied level, beyond an exact marginal.
"""
from fractions import Fraction
from math import comb, factorial

import numpy as np


C = np.array([1., 2., 1.])


def close(x, y):
    np.testing.assert_allclose(x, y, rtol=3e-12, atol=3e-13)


def shifted(x, offset):
    """Return x[i+offset] with zero extension."""
    return np.pad(x, (2, 2))[2+offset:2+offset+len(x)]


def walk(D):
    x = np.arange(1, D+2, dtype=float)/(D+2)
    h = (x*(1-x))**4
    l = (shifted(h, -1)+2*h+shifted(h, 1))/4
    Z = h@l
    pi = h*l/Z
    T = np.stack([C[a]*shifted(h, 1-a)/(4*l) for a in range(3)])
    return T, pi, h, np.sqrt(h/l), Z


def blocks(T, pi):
    """Sum directly over initial levels, keeping coherent paths."""
    for k in range(5):
        letters = [a for a in range(3) if 0 <= k-a < 3]
        m = np.array([C[a]*C[k-a] for a in letters])
        close(m.sum(), comb(4, k))
        v = np.stack([np.sqrt(pi*T[a]*shifted(T[k-a], 1-a))
                      for a in letters])
        yield k, letters, m, v


def pair(T, pi, factors=None):
    """Compare direct path amplitudes, the factorization and both distances."""
    close(T.sum(axis=0), 1)
    close(pi.sum(), 1)
    close(pi[:-1]*T[0, :-1], pi[1:]*T[2, 1:])
    close((T[0, -1], T[2, 0]), (0, 0))
    flag = distance = exact = 0.
    rho = np.zeros((9, 9))
    for k, letters, m, v in blocks(T, pi):
        q = np.sqrt(m/m.sum())
        residual = v - np.outer(q, q@v)
        flag += np.sum(residual**2)
        diff = v@v.T - np.sqrt(np.outer(m, m))/16
        distance += abs(np.linalg.eigvalsh(diff)).sum()/2
        ids = [3*a+(k-a) for a in letters]
        rho[np.ix_(ids, ids)] = v@v.T
        if factors is not None:
            h, r, Z = factors
            w = h*shifted(h, 2-k)/(16*Z)
            mids = np.stack([shifted(r, 1-a) for a in letters])
            close(v, np.sqrt(np.outer(m, w))*mids)
            for j in range(len(m)):
                for i in range(j):
                    exact += m[i]*m[j]/m.sum()*(w@((mids[i]-mids[j])**2))
    if factors is not None:
        assert abs(exact/flag-1) < 5e-6
        flag = exact
    close(rho.trace(), 1)
    return flag, distance, rho


def brute(T, pi, rho):
    """Independent full isometry and two contacts for small stores."""
    n = pi.size
    A = np.zeros((3, n, n))
    for a, i in np.ndindex(3, n):
        if T[a, i]:
            A[a, i+1-a, i] = np.sqrt(T[a, i])
    U = A.reshape(3*n, n)
    close(U.T@U, np.eye(n))
    V = np.einsum('bkj,aji,i->abki', A, A, np.sqrt(pi)).reshape(9, -1)
    close(V@V.T, rho)


def counts(T, pi, n):
    def step(x):
        return T[0]*shifted(x, 1)+T[1]*x+T[2]*shifted(x, -1)
    f = np.arange(pi.size) - pi@np.arange(pi.size)
    mu = T[0]-T[2]
    close(step(f)-f, mu)
    V, M = 1-T[1]@pi, pi@(mu**2)
    y = 2*M/V
    lower = V*(1-(1-y)**n)/y
    plateau = 2*(pi@(f**2))
    g, e, second = f, mu, n*V
    for j in range(1, n+1):
        g = step(g)
        if j < n:
            second -= 2*(n-j)*((pi*mu)@e)
            e = step(e)
    var = 2*((pi*f)@(f-g))
    close(var, second)
    assert lower-1e-9 <= var <= min(n*V, plateau)+1e-9
    return lower, var, min(n*V, plateau), plateau


def constants():
    # t=x(1-x), h=t^4, h(h''/h)'=(1-2x)t(-24+56t).
    def B(n):
        return Fraction(factorial(n)**2, factorial(2*n+1))
    def I(n):
        return B(n)/(2*n+3)
    H = B(8)
    J = 16*I(6)
    F = (576*I(2)-2688*I(3)+3136*I(4))/(256*H)
    assert F == Fraction(25415, 28)
    assert J/(8*H) == Fraction(17, 7)
    assert 3*J/(16*H) == Fraction(51, 14)
    assert I(8)/(2*H) == Fraction(1, 38)
    return np.array([float(F), float(J/(8*H)), float(3*J/(16*H)), 1/38])


def replay():
    print('Transformed walk, L = D+2')
    print('    D   L^6 flag   L^2 stay excess   L^2 distance   plateau/L^2')
    for D in (1, 2, 5, 12, 32, 128, 512, 2048, 8192):
        T, pi, *factors = walk(D)
        flag, dist, rho = pair(T, pi, factors)
        S = T[1]@pi
        M = pi@((T[0]-T[2])**2)
        assert M+1e-12 >= (1-S)**2/D**2
        assert abs(M-(2*S-1)) <= np.sqrt(6*(2-S)*flag)+1e-14
        if D <= 12:
            brute(T, pi, rho)
        L = D+2
        plateau = 2*(pi@((np.arange(D+1)-D/2)**2))
        vals = np.array([flag*L**6, (S-.5)*L**2, dist*L**2, plateau/L**2])
        print(f'{D:5d} {vals[0]:10.4f} {vals[1]:17.8f} {vals[2]:14.8f} {vals[3]:13.8f}')
    print('Limits', constants().round(8))
    np.testing.assert_allclose(vals, constants(), rtol=.005)
    print('Count variance, D=32')
    T, pi = walk(32)[:2]
    print('    n       lower       actual       upper      plateau')
    for n in (1, 4, 32, 128, 1024):
        print(f'{n:5d}', ' '.join(f'{v:11.6f}' for v in counts(T, pi, n)))


OMEGA = 4.730040744862704


def fixed(D, beam):
    x = np.arange(D+2)/(D+1)
    if beam:
        z = OMEGA*(x-.5)
        g = np.cosh(z)/np.cosh(OMEGA/2)-np.cos(z)/np.cos(OMEGA/2)
    else:
        g = (x*(1-x))**2
    g[[0, -1]] = 0
    W = g**2
    denom = W[1:]+W[:-1]
    T = np.stack([W[1:], denom, W[:-1]])/(2*denom)
    return T, denom/(2*W.sum())


def replay_fixed():
    close(np.cos(OMEGA)*np.cosh(OMEGA), 1)
    print('Fixed stay 1/2, L = D+1')
    print('    D    L^4 flag polynomial     L^4 flag clamped')
    for D in (1, 3, 12, 64, 512, 4096, 8192):
        values = []
        for beam in (False, True):
            T, pi = fixed(D, beam)
            flag, dist, rho = pair(T, pi)
            if D <= 12:
                brute(T, pi, rho)
            close(T@pi, C/4)
            a = np.sqrt(T[0]*shifted(T[2], 1))
            b, e = a-.25, shifted(a, -1)-.25
            exact = pi@((b+e)**2/3+(b-e)**2/2)
            # Direct residuals subtract order-one amplitudes to relative
            # order L^-2. Compare at the resulting numerical precision.
            assert abs(flag/exact-1) < 1e-8
            M = pi@((T[0]-T[2])**2)
            assert flag >= 1/(144*D**4) and dist >= M/2-1e-12
            if D >= 4096:
                assert abs(dist/M-(1+np.sqrt(3))/4) < 1e-4
            H = np.pad(np.sqrt(pi), 2)
            assert np.sum(np.diff(H, n=2)**2) <= 48*flag+1e-15
            values.append(flag*(D+1)**4)
        print(f'{D:5d} {values[0]:21.7f} {values[1]:20.7f}')
    limits = [10.5, OMEGA**4/48]
    print('Limits', np.round(limits, 7))
    np.testing.assert_allclose(values, limits, rtol=.003)


def replay_variable():
    rng = np.random.default_rng(284)
    checked = 0
    for D in (1, 2, 4, 9, 27, 81):
        for _ in range(8):
            edge = rng.exponential(size=D)
            edge /= 4*edge.sum()
            stay = rng.exponential(size=D+1)
            stay /= 2*stay.sum()
            flows = np.stack([np.r_[edge, 0], stay, np.r_[0, edge]])
            pi = flows.sum(axis=0)
            T = flows/pi
            close(T@pi, C/4)
            F, dist, rho = pair(T, pi)
            if D <= 4:
                brute(T, pi, rho)
            p, s, q = T
            a = np.sqrt(p*shifted(q, 1))
            b, e = a-s/2, shifted(a, -1)-s/2
            F2 = pi@((b+e)**2/3+(b-e)**2/2)
            M = pi@((p-q)**2)
            close(M, 2*(pi@(a*a+shifted(a, -1)**2-s*s/2)))
            assert F >= F2-1e-12 and 1/(4*D**2) <= M+1e-12
            assert M <= 3*np.sqrt(F2) and dist >= M/2-1e-12
            charges = np.add.outer(np.arange(3), np.arange(3)).ravel()
            close(np.diag(rho)@((charges-2)**2), 1-2*M)
            checked += 1
    print('Exact marginal with varying row probabilities, checks', checked)


if __name__ == '__main__':
    replay()
    replay_fixed()
    replay_variable()
