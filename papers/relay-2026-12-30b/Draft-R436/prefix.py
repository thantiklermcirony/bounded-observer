"""R436. Exact finite-history coincidences for two unital hidden transitions."""
from collections import Counter
from fractions import Fraction as F


def words(m, d, n):
    return Counter(tuple(int(i < m and (i+j) % m == 0) for j in range(n))
                   for i in range(d))


def quiet(m, d, lam, length):
    mass = [F(1, d)]*d
    answer = [F(1)]
    for _ in range(length):
        mass[0] = F(0)
        answer.append(sum(mass))
        shift = mass[m-1:m]+mass[:m-1]+mass[m:]
        mass = [lam*z + (1-lam)*answer[-1]/d for z in shift]
    return answer


def run():
    count = 0
    for m in range(1, 16):
        for d in range(m+1, 2*m+3):
            for n in range(1, m+1):
                assert words(m, d, n) == words(d, d, n)
                count += 1
            for lam in [F(0), F(1, 2), F(9, 10), F(1)]:
                x = quiet(d, d, lam, m+1)
                y = quiet(m, d, lam, m+1)
                assert x[:-1] == y[:-1]
                assert y[-1]-x[-1] == lam**m/d
    print(count, "exact comparisons of complete binary word distributions passed")
    print("Four retention values checked for every pair of cycle sizes.")
    for m in [4, 16, 64]:
        d = 2*m
        x = quiet(d, d, F(1), d)
        y = quiet(m, d, F(1), d)
        assert x[m] == y[m] == y[d] == F(1, 2) and not x[d]
        print(f"At {m} visits both miss {x[m]}. At {d} visits A misses {x[d]}, B {y[d]}.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    run()
