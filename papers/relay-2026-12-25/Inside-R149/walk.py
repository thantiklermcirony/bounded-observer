"""R149 recoil. Exact finite arithmetic, standard library only."""
from fractions import Fraction as F
from itertools import combinations, permutations


def potential(n, exact):
    centre = n // 2
    if exact:
        return [(j+1)*(n+1-j) for j in range(n+1)]
    peak = (3 if n % 2 == 0 else 4) * 2**centre - 2
    return [peak if 2*j == n else
            peak + 2 - (peak + 2)//(2**(1+min(j, n-j))) for j in range(n+1)]


def destinations(n, exact):
    return [[tuple(k for k in range(n+1) if
                   (k-j == s if exact else (k-j)*s >= 1))
             for s in (-1, 1)] for j in range(n+1)]


def bellman(n, exact):
    v = potential(n, exact)
    m = max(v)
    steps = destinations(n, exact)
    radius = 0
    for j, choices in enumerate(steps):
        left, right = [max((v[k] for k in side), default=0) for side in choices]
        assert left + right == 2*(v[j]-1)
        radius = max(radius, abs(right-left))
        for side in choices:
            if side:
                near = min(side, key=lambda k: abs(n-2*k))
                assert v[near] == max(v[k] for k in side)
    if exact:
        assert m == (n+2)**2//4 and min(v) == n+1 and radius == 2*n
    elif n:
        assert min(v) == 1 + m//2 and radius == m
    if not n:
        assert v == [1] and radius == 0


def finite_horizon(n, exact):
    """Optimize expected failures at each horizon over every legal step or reset.

    Counts are in units 2^(-t). A reset can choose any bin and costs one failure.
    """
    steps = destinations(n, exact)
    v = potential(n, exact)
    m = max(v)
    failures = [0]*(n+1)
    for t in range(1, 33):
        reset = (1 << (t-1)) + min(failures)
        failures = [sum(min([reset]+[failures[k] for k in side]) for side in choices)
                    for choices in steps]
        for j in range(n+1):
            assert m*failures[j] >= (1 << t)*(t + min(v) - v[j])
    return 32*(n+1)


def stopped(n, exact, count):
    """Kill at first failure. Keep joint survival weights without renormalizing."""
    steps = destinations(n, exact)
    v = potential(n, exact)
    mid = n//2
    alive = [int(j == mid) for j in range(n+1)]
    spent = 0
    for t in range(1, count+1):
        spent = 2*(spent + sum(alive))
        new = [0]*(n+1)
        for j, choices in enumerate(steps):
            for side in choices:
                if side:
                    new[min(side, key=lambda k: abs(n-2*k))] += alive[j]
        alive = new
        assert spent + sum(v[j]*w for j, w in enumerate(alive)) == (1 << t)*v[mid]
    return F(sum(alive), 1 << count), F(spent, 1 << count)


def determinant(a, subset):
    det = F(0)
    for p in permutations(subset):
        sign = (-1)**sum(x>y for x,y in combinations(p,2))
        term = F(sign)
        for i,j in zip(subset,p):
            term *= a[i][j]
        det += term
    return det


def operator_check():
    # Abstract contraction on four bins. Success can jump more than one bin.
    # Check the operator inequalities by all principal minors, including off-diagonals.
    v = potential(3, False)
    steps = destinations(3, False)
    K = [[F(a,5) for a in row] for row in
         [[0,0,0,0], [0,0,0,0], [3,-4,0,0], [4,3,0,0]]]
    tested = 0
    for s in (1, 0):
        if not s:
            K = [list(reversed(row)) for row in reversed(K)]
        assert all(K[k][j] == 0 or k in steps[j][s] for j in range(4) for k in range(4))
        u = [max((v[k] for k in sides[s]), default=0) for sides in steps]
        for t in [1, 4, 5, 6, None]:
            w = (lambda x: x) if t is None else (lambda x: int(x>=t))
            diff = [[(w(u[i]) if i==j else 0) -
                     sum(K[k][i]*K[k][j]*w(v[k]) for k in range(4)) for j in range(4)]
                    for i in range(4)]
            if t is None:
                assert any(diff[i][j] for i,j in combinations(range(4),2))
            for size in range(1,5):
                for subset in combinations(range(4),size):
                    assert determinant(diff,subset) >= 0
                    tested += 1
    return tested


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    l,z,u = F(-3,2), F(-3,4), F(3,2)
    for sign,ratio in [(1,F(7)),(-1,F(5,3))]:
        assert z-(ratio*l+u)/(ratio+1) == sign*F(3,8)
    print("Single-frame signed challenges 7 and 5/3 give +3/8 and -3/8.")
    calls = 0
    for exact in (True, False):
        for n in range(81):
            bellman(n, exact)
        for n in range(13):
            calls += finite_horizon(n, exact)
    print("162 potential recurrences and", calls, "finite-horizon state tests passed.")
    print("Coherent block test passed for", operator_check(), "principal minors.")
    print("N | exact mean cycle | minimum-step mean cycle")
    for n in [0,1,2,4,8,20]:
        print(n, max(potential(n,True)), max(potential(n,False)), sep=" | ")
    for exact in (True,False):
        prob,mean = stopped(8, exact, 64)
        print("Exact" if exact else "Minimum", "N=8, middle start, 64 slots, nearest-middle policy")
        print("P(survive 64) =", prob, "| E[min(first failure,64)] =", mean)
        assert mean <= max(potential(8,exact))
    assert stopped(2, True, 64)[0] == F(1,2**32)
    # Drops the fresh-sign condition.
    j = 0
    for s in [1,-1]*500:
        j += s
        assert 0<=j<=1
    print("Predictable alternating signs succeeded for 1000 steps on two bins.")
    print("PASS")


if __name__ == "__main__":
    main()
