"""Exact two-qutrit checks, Python standard library only.

H = g N + J S, where S exchanges the entire qutrits. Energies are in
units of g. The Gibbs example has beta*g = log(2) and J/g = 1/2.
"""

from fractions import Fraction as F
from itertools import product


basis = tuple(product(range(3), repeat=2))
indices = range(9)


def matrix(entry):
    return tuple(tuple(entry(x, y) for y in basis) for x in basis)


def combine(*terms):
    return tuple(tuple(sum(c * a[i][j] for c, a in terms) for j in indices)
                 for i in indices)


def mul(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(row, col))
                       for col in zip(*b)) for row in a)


def trace(a):
    return sum(a[i][i] for i in indices)


def mean(rho, a):
    return trace(mul(rho, a))


def diagonal(rho):
    return tuple(rho[i][i] for i in indices)


def check(x, y):
    if x != y:
        raise AssertionError((x, y))


def reduced(rho, side):
    def idx(i, k):
        return 3*i+k if side == 0 else 3*k+i
    return tuple(tuple(sum(rho[idx(i, k)][idx(j, k)] for k in range(3))
                       for j in range(3)) for i in range(3))


I = matrix(lambda x, y: int(x == y))
S = matrix(lambda x, y: int(x == y[::-1]))
n = [matrix(lambda x, y: int(x == y and x[i] == 2)) for i in (0, 1)]
N = combine((1, n[0]), (1, n[1]))
odd = combine((F(1, 2), I), (F(-1, 2), S))
J = F(1, 2)
H = combine((1, N), (J, S))
local = [combine((1, a), (J/2, S)) for a in n]


def witness(x, s):
    # Outer product of (|x> + s |reverse(x)>)/sqrt(2).
    v = {x: 1, x[::-1]: s}
    return matrix(lambda a, b: F(v.get(a, 0) * v.get(b, 0), 2))


def check_pair(x):
    plus, minus = [witness(x, s) for s in (1, -1)]
    check(diagonal(plus), diagonal(minus))
    for i in (0, 1):
        check(reduced(plus, i), reduced(minus, i))
    for rho, s in ((plus, 1), (minus, -1)):
        check(mul(rho, rho), rho)
        check(trace(rho), 1)
        check(mul(H, rho), combine((x.count(2) + J*s, rho)))
        check(mean(rho, odd), (1-s)//2)
        for a in local:
            check(mean(rho, a), mean(rho, H)/2)
        check(mean(rho, H), mean(rho, N) + J*(1 - 2*mean(rho, odd)))
    print(f"PASS  {x} identical diagonals and marginals. E+/g = {mean(plus,H)}, E-/g = {mean(minus,H)}")


def commutator(a, b):
    return combine((1, mul(a, b)), (-1, mul(b, a)))


def check_current():
    # rho = A + i B for (|20> + i s |02>)/sqrt(2). In units g = hbar = 1
    # the current into site 1 is i[H,n1]. Keep A and B rational separately.
    x, y = (2, 0), (0, 2)
    A = matrix(lambda a, b: F(int(a == b and a in (x, y)), 2))
    K = commutator(H, n[0])
    check(commutator(H, local[0]), K)
    check(commutator(H, local[1]), combine((-1, K)))
    check(mean(A, K), 0)
    check(mean(A, odd), F(1, 2))
    check(mean(A, H), 1)
    for s in (1, -1):
        B = matrix(lambda a, b: F(s*(int((a, b) == (y, x)) - int((a, b) == (x, y))), 2))
        check(diagonal(B), (0,)*9)
        check(mean(B, odd), 0)
        check(mean(B, H), 0)
        check(-mean(B, K), s*J)
    print("PASS  Equal occupations and swap parity, opposite dimensionless currents +1/2 and -1/2.")


def normalize(a):
    return combine((F(1, trace(a)), a))


def populations(rho):
    patterns = [(0, 0), (1, 0), (0, 1), (1, 1)]
    return tuple(sum(p for (a, b), p in zip(basis, diagonal(rho))
                     if (a == 2, b == 2) == pattern) for pattern in patterns)


def main():
    check(mul(S, S), I)
    check(mul(N, S), mul(S, N))
    check(mul(odd, odd), odd)
    check(combine((1, local[0]), (1, local[1])), H)
    check_pair((2, 0))
    check_pair((0, 1))
    check_current()
    # At beta*g=log(2), exp(-beta*J*S) is proportional to I + P_odd.
    free = matrix(lambda x, y: F(int(x == y), 2**x.count(2)))
    thermal = normalize(mul(free, combine((1, I), (1, odd))))
    for state, counts in ((normalize(I), (4, 2, 2, 1)),
                          (normalize(free), (16, 4, 4, 1)),
                          (thermal, (20, 6, 6, 1))):
        check(populations(state), tuple(F(k, sum(counts)) for k in counts))
    check(mean(thermal, H), F(29, 66))
    sector = matrix(lambda x, y: int(x == y and x.count(2) == 1))
    conditioned = normalize(mul(sector, thermal))
    dephased = tuple(tuple(v if i == j else 0 for j, v in enumerate(row))
                     for i, row in enumerate(conditioned))
    check(diagonal(conditioned), diagonal(dephased))
    check(mean(conditioned, odd), F(2, 3))
    check(mean(dephased, odd), F(1, 2))
    print("PASS  Patterns 00,10,01,11. Rank (4,2,2,1)/9, free Gibbs (16,4,4,1)/25, coupled Gibbs (20,6,6,1)/33.")
    print("PASS  At N=1, dephasing preserves occupations but changes odd probability from 2/3 to 1/2.")


if __name__ == "__main__":
    main()
