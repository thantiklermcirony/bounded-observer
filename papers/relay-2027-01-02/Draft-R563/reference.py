"""Exact finite examples for the parallel reference-space theorem."""
from fractions import Fraction
from itertools import product, permutations


def rank(rows):
    """Rational row reduction with sparse column labels."""
    basis = {}
    for row in rows:
        r = {k: Fraction(v) for k, v in row.items() if v}
        while r:
            k = min(r)
            d = r[k]
            if k not in basis:
                basis[k] = {j: x / d for j, x in r.items()}
                break
            for j, x in basis[k].items():
                diff = r.get(j, 0) - d * x
                if diff:
                    r[j] = diff
                else:
                    r.pop(j, None)
    return len(basis)


def block_row(q, units):
    """D_N S for each N=E_ji horizontally concatenated in units."""
    for a, c in product(range(q), repeat=2):
        row = {}
        for t, (j, i) in enumerate(units):
            if a == j:
                row[t, c, i] = 1
            if c == j:
                key = t, i, a
                row[key] = row.get(key, 0) - 1
        yield row


def mixed(q):
    for j in range(q):
        yield from block_row(q, [(j, i) for i in range(q)])


def pure(q):
    for j, i in product(range(q), repeat=2):
        if i or not j:
            yield from block_row(q, [(j, i)])


def check_coefficients(q):
    # Direct trace coefficients for f=tr(E_ij [U,V]).
    # In the mixed factorization an input column (i,b,d) is
    # ((d==i)e_b, (b==i)e_d) after allowing for the flip.
    for (j, a, c), row in zip(product(range(q), repeat=3), mixed(q), strict=True):
        for i, b, d in product(range(q), repeat=3):
            direct = int(a == j and b == c and d == i) - int(c == j and d == a and b == i)
            factored = (a == j) * ((d == i) * (b == c)) - ((b == i) * (a == d)) * (c == j)
            assert direct == factored == row.get((i, b, d), 0)


def signed_permutations(q):
    for p in permutations(range(q)):
        for signs in product((-1, 1), repeat=q):
            yield p, signs


def commutator(u, v):
    p, a = u
    r, b = v
    result = {}
    for i in range(len(p)):
        k = p[r[i]], i
        result[k] = a[r[i]] * b[i]
        k = r[p[i]], i
        result[k] = result.get(k, 0) - b[p[i]] * a[i]
    return {k: v for k, v in result.items() if v}


def detector_amplitudes(q, u, v):
    """Contract the stated input and detector vectors, omitting 1/(2q)."""
    p, a = u
    r, b = v
    result = {}
    for i in range(q):
        output = {}
        for k in range(q):
            output[p[k], r[i], 0, k] = a[k] * b[i]
            output[p[i], r[k], 1, k] = a[i] * b[k]
        for j in range(q):
            amp = sum(output.get((j, k, 0, k), 0) - output.get((k, j, 1, k), 0)
                      for k in range(q))
            if amp:
                result[j, i] = amp
    return result


def main():
    for q in range(2, 9):
        check_coefficients(q)
        single = {rank(block_row(q, [(j, i)])) for j, i in product(range(q), repeat=2)}
        assert single == {2 * (q - 1)}
        pure_rank = rank(pure(q))
        mix_rank = rank(mixed(q))
        assert pure_rank == q * q - 1 and mix_rank == 2 * q
        print(f"q={q} rank of constructions: single={min(single)}, pure={pure_rank}, "
              f"all-unit mixed={mix_rank}")
    for q in (2, 3, 4):
        counts = [0, 0]
        for u, v in product(signed_permutations(q), repeat=2):
            c = commutator(u, v)
            assert detector_amplitudes(q, u, v) == c
            pure_click = any(i or not j for j, i in c)
            assert pure_click == bool(c)
            counts[pure_click] += 1
        print(f"q={q} signed permutation pairs: commute={counts[0]}, "
              f"noncommute={counts[1]}, missed=0, mixed amplitudes verified")
    print("Exact construction checks passed. Lower bounds require the proof.")


if __name__ == "__main__":
    main()
