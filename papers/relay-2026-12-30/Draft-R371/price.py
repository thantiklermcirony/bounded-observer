"""Reproduce Price.md with Python 3, standard library only.

The finite graph certificates use exact fractions. Ray calculations use
high-precision arithmetic with a geometric bound on the omitted series.
"""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from itertools import combinations

getcontext().prec = 70


def finite_certificate(lam):
    # Construct conductances by solving the optimality identities backwards.
    # The diamond includes an extra crossing and a split near the outlet.
    h = [F(1), F(4, 5), F(2, 3), F(1, 2), F(1, 5), F(0)]
    out = [(1, 2), (2, 3), (3, 4), (4, 5), (5,)]
    n = len(out)
    need = [F(1)] + [F(0)]*n
    edges = []
    for i, neighbours in enumerate(out):
        for j in neighbours:
            y = (h[i]-h[j])/(2*lam+h[i]+h[j])
            J = need[i]/len(neighbours)/(1-y/2)
            c = J/y
            need[j] += J*(1+y/2)
            edges.append((i, j, c, J))

    div = [F(0)]*(n+1)
    cost = [F(0)]*(n+1)
    dual = F(0)
    for i, j, c, J in edges:
        div[i] += J
        div[j] -= J
        cost[i] += J*J/(2*c)
        cost[j] += J*J/(2*c)
        dual += c*(h[i]-h[j])**2/(4*lam+2*(h[i]+h[j]))
    assert all(div[i]-cost[i] == int(i == 0) for i in range(n))
    assert dual+lam*sum(cost) == 1
    assert cost[-1]-div[-1] == 1+sum(cost)
    assert lam*sum(cost) <= dual
    cuts = 0
    for size in range(n):
        for selected in combinations(range(1, n), size):
            inside = {0, *selected}
            crossing = [(c, J if i in inside else -J)
                        for i, j, c, J in edges if (i in inside) != (j in inside)]
            flux = sum(J for c, J in crossing)
            assert flux == 1+sum(cost[i] for i in inside)
            assert flux**2 <= sum(c for c, J in crossing)*sum(J*J/c for c, J in crossing)
            cuts += 1
    return cuts, sum(cost), dual


def ray(q, initial, depth=190):
    # On the smaller branch, 2z/(1+sqrt(1-2z)) avoids subtraction.
    y = initial
    c = D(1)
    energy = D(0)
    for _ in range(depth):
        energy += c*y*y
        z = y*(1+y/2)/q
        nxt = 2*z/(1+(1-2*z).sqrt())
        assert 0 < nxt < y <= 1
        assert abs(q*nxt*(1-nxt/2)-y*(1+y/2)) < D('1e-65')
        y = nxt
        c *= q
    ratio_bound = ((1+y/2)/(1-y/2))**2/q
    assert ratio_bound < 1
    tail = c*y*y/(1-ratio_bound)
    assert tail < D('1e-50')*energy
    return energy, tail


def geometric_moments(q):
    t = 1/q
    cap = 1-t
    c4 = (1-t)**4/(1-t**3)
    c41 = (1-t)**4*((1+t)/(1-t**4)-1/(1-t**3))
    return cap, c4, c41


def main():
    print('Finite graph, exact rational certificates for mass one')
    print('penalty    cost          dual         cuts')
    for penalty in (F(1, 10), F(1), F(5)):
        cuts, cost, dual = finite_certificate(penalty)
        print(f'{str(penalty):>7}    {float(cost):.9f}   {float(dual):.9f}   {cuts:2d}')
    print('All interior equations, cut fluxes and dual equalities passed.')

    assert geometric_moments(F(2)) == (F(1, 2), F(1, 14), F(1, 35))
    print('Ray q=2, exact C=1/2, C4=1/14, C41=1/35')
    print('initial y   cost B          (m-leading)/B^1.5   (m-leading+B^1.5/(28 sqrt(2)))/B^2')
    c3 = -1/(28*D(2).sqrt())
    c4 = D(1)/70
    for n in (1, 2, 3, 4, 6, 8):
        y = D(10)**(-n)
        B, tail = ray(D(2), y)
        mass = y*(1-y/2)
        leading = ((B*B+2*B).sqrt()-B)/2
        r3 = (mass-leading)/(B*B.sqrt())
        r4 = (mass-leading-c3*B*B.sqrt())/(B*B)
        assert abs(r3-c3) < y and abs(r4-c4) < y
        print(f'1e-{n}       {B:.7E}   {r3: .12f}       {r4: .12f}')
    print(f'limits                     {c3: .12f}       {c4: .12f}')
    print('Omitted geometric tails below 1e-50 times the partial cost.')
    for q in (F(2), F(3)):
        y = 2*(q-1)/(1+q)
        assert q*y*(1-y/2) == y*(1+y/2) and y <= 1
        print(f'Ray q={q}, fixed y={y}, limiting mass {y*(1-y/2)}, cost diverges.')
    energy, tail = ray(D(4), D(1))
    print(f'Ray q=4, mass 1/2 attained at cost {energy:.12f}.')
    print('All checks passed.')


if __name__ == '__main__':
    main()
