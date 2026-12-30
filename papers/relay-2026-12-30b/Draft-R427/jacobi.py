"""Exact Jacobi and normalizer spectra for covering families on up to four qubits."""
from itertools import combinations
import numpy as np


def maximal_sets(n):
    full = (1 << n) - 1
    for k in range(1, full + 1):
        for edges in combinations(range(1, full + 1), k):
            covered = 0
            for e in edges:
                covered |= e
            if covered == full and all(a & b != a for a, b in combinations(edges, 2)):
                yield edges


def check(n):
    # Label a Pauli up to phase by x + 2**n z. Products use xor.
    mask = (1 << n) - 1
    names = np.arange(4**n)
    sites = (names & mask) | (names >> n)
    parity = np.array([k.bit_count() % 2 for k in names], dtype=bool)
    def anti(a, b):
        return parity[((a >> n) & b) ^ ((b >> n) & a)]

    count = tested = 0
    gj, gl = [], []
    for edges in maximal_sets(n):
        count += 1
        valid = np.array([any(s & e == s for e in edges) for s in range(mask+1)])
        good = valid[sites]
        v = names[good]
        y, z = v[:, None], v[None, :]
        yz = y ^ z
        a = anti(y, z)
        signatures = [tuple(e for e in edges if e & (1 << i)) for i in range(n)]
        groups = [sum(1 << i for i, key in enumerate(signatures) if key == sig)
                  for sig in dict.fromkeys(signatures)]
        blocks = [sum(bool(g & s) << k for k, g in enumerate(groups)) for s in range(mask+1)]
        null = 0
        for s in np.flatnonzero(valid).tolist():
            # One X-string per support suffices by single-qubit conjugations.
            # For fixed y,z two different x have orthogonal output labels.
            tested += 1
            x = s
            b, c = anti(z, x), anti(x, y)
            # A nonzero unprojected Jacobi term has amplitude of modulus four.
            # There are zero or two such terms and in the latter case they cancel.
            # Final projection is common. Count when only one inner bracket survived.
            terms = ((a & (b ^ c) & good[yz]).astype(np.int8)
                     + (b & (c ^ a) & good[z ^ x]) + (c & (a ^ b) & good[x ^ y]))
            assert terms.max() <= 2
            jac = 16 * int(np.count_nonzero(good[yz ^ x] & (terms == 1)))
            leak = 4 * int(np.count_nonzero(anti(v, x) & ~good[v ^ x]))
            if blocks[s].bit_count() <= 1:
                assert jac == leak == 0
                null += 3**s.bit_count()
            else:
                assert jac >= 576 and leak >= 24
                # Sum every disjoint witness on merged sites.
                w = 0
                for t in set(blocks[h] for h in np.flatnonzero(valid)):
                    overlap = t & blocks[s]
                    if overlap.bit_count() != 1:
                        continue
                    expanded = sum(g for i, g in enumerate(groups) if t & (1 << i))
                    if valid[expanded | s]:
                        continue
                    d = 1 << groups[overlap.bit_length()-1].bit_count()
                    term = 12*d**4
                    for i, g in enumerate(groups):
                        if t & ~overlap & (1 << i):
                            term *= 4**g.bit_count() - 1
                    w += term
                assert jac >= w >= 576
                gj.append(jac)
                gl.append(leak)
        assert null == 1 + sum(4**g.bit_count()-1 for g in groups)
    print(f"{n} qubits   {count} covering families   {tested} exact supports checked")
    return count, gj, gl


if __name__ == "__main__":
    results = [check(n) for n in range(1, 5)]
    assert sum(c for c, _, _ in results) == 126
    assert min(x for _, js, _ in results for x in js) == 576
    assert min(x for _, _, ls in results for x in ls) == 24
    print("All 126 families passed. Minimum positive squared values")
    print("Jacobi defect 576   commutator leakage 24")
