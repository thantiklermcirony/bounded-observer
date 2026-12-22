"""Exact intervals for Vacuum.md. Python standard library only."""
from fractions import Fraction as F

N = 52
S = F(1, 200)


def orbit(alpha, beta, k):
    """Taylor series in conformal time, with a signed unit wave number."""
    g = 1 - 2*alpha
    d = 1 - 4*alpha
    assert 0 <= alpha <= F(1, 32) and beta in (0, -1) and k in (-1, 1)
    R0 = 6*(2-2*g/d)
    L0 = R0**2/12-R0
    # Lower-case state names. w is (1-4 alpha)/(1-4 alpha h^2).
    init = dict(a=1, t=0, h=1, u=1, v=1)
    if beta:
        init.update(r=R0, l=L0)
    else:
        init.update(w=1)
    assert all(abs(value) <= 1 for value in init.values())
    coeff = {name: [F(value)] for name, value in init.items()}
    rhs = {
        'a': [(1, 'aah')],
        't': [(1, 'a')],
        'u': [(-1, 'ahu'), (-k, 'v')],
        'v': [(-3, 'ahv'), (k, 'u')]
    }
    if beta:
        rhs.update(h=[(F(1, 6), 'ar'), (-2, 'ahh')],
                   r=[(1, 'al')],
                   l=[(1/beta, 'ar'), (3*g/beta, 'avv'), (-3*g/beta, 'auu'),
                      (-4*alpha/beta, 'ahhr'), (24*alpha/beta, 'ahhhh'),
                      (-3, 'ahl')])
    else:
        rhs['h'] = [(-g/(2*d), 'auuw'), (-3*g/(2*d), 'avvw')]
        rhs['w'] = [(8*alpha*c/d, key+'hww') for c,key in rhs['h']]
    assert all(sum(abs(c) for c,key in eq) <= 11 for eq in rhs.values())
    assert all(len(key) <= 7 for eq in rhs.values() for c,key in eq)
    # Compute each needed coefficient of a product exactly once.
    def monomial(key, j):
        if len(key) == 1:
            return coeff[key][j]
        a = coeff.setdefault(key, [])
        while len(a) <= j:
            index = len(a)
            a.append(sum(coeff[key[0]][i]*monomial(key[1:], index-i)
                         for i in range(index+1)))
        return a[j]

    for n in range(N+1):
        C = 3*monomial('hh', n)-6*alpha*monomial('hhhh', n) \
            -3*g*(monomial('uu', n)+monomial('vv', n))/2
        if beta:
            C -= beta*(monomial('hl', n)+monomial('hhr', n)-monomial('rr', n)/12)
        else:
            assert monomial('w', n)-4*alpha*monomial('whh', n) == (d if n==0 else 0)
        assert C == 0, (n, C)
        if n < N:
            for name,eq in rhs.items():
                coeff[name].append(sum(c*monomial(key,n) for c,key in eq)/(n+1))
    return coeff


def interval(values):
    estimate = sum(x*S**i for i,x in enumerate(values))
    tail = (66*S)**len(values)/(1-66*S)
    return estimate-tail,estimate+tail


def bounds(low,high,scale=10**22):
    return str(low*scale//1)+' to '+str(-((-high*scale)//1))


def check(alpha,beta):
    plus,minus = (orbit(alpha,beta,k) for k in (1,-1))
    g, d = 1-2*alpha, 1-4*alpha
    gap = [y-x for x,y in zip(plus['t'],minus['t'])]
    j = 6 if beta else 4
    target = -g/(180*beta) if beta else g/(6*d)
    assert gap[:j] == [0]*j and gap[j] == target
    assert minus['a'][j-1]-plus['a'][j-1] == j*target
    if not beta:
        # R=6(h'/a+2 h^2), differentiated at s=0.
        def L(r):
            return 6*(2*r['h'][2]-r['a'][1]*r['h'][1]+4*r['h'][1])
        assert (L(minus)-L(plus))/(6*d) == 4*g/d**2
    else:
        assert minus['r'][3]-plus['r'][3] == -4*g/beta
    p,q = interval(plus['t']),interval(minus['t'])
    a,b = interval(plus['a']),interval(minus['a'])
    assert q[0]>p[1] and b[0]>a[1]>0
    print("alpha",alpha,"beta",beta,"order",j,"coefficient",target)
    print("time",bounds(q[0]-p[1],q[1]-p[0]))
    print("frequency",bounds(1/a[1]-1/b[0],1/a[0]-1/b[1]))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for this check.")
    print("Outward integer bounds in units of 10^-22, 2d=1/200")
    for alpha in (F(0),F(1,10**6),F(1,32)):
        for beta in (F(0),F(-1)):
            check(alpha,beta)
    print("All constraints match exactly through degree",N)
