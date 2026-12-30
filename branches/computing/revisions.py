"""Finite continuation audit of a small ledger with correctable named entries."""
from collections import defaultdict
from itertools import combinations, product

from distinguish import distinguish


def operations(n, q):
    # Set is both insertion and replacement. Zero clears a position.
    return {(i, a): (lambda h, i=i, a=a: h[:i]+(a,)+h[i+1:])
            for i in range(n) for a in range(q)}


def run(n, q):
    histories = list(product(range(q), repeat=n))
    ops = operations(n, q)
    assert n <= 255 and 2 <= q <= 255
    # Serialize the whole proposed payload. The constants n,q are fixed.
    def answers(h):
        return (sum(h),)
    def corrected(h):
        return (sum(h),)+tuple(sum(ops[i,0](h)) for i in range(n))

    def audit(serialize):
        groups = defaultdict(list)
        for h in histories:
            groups[serialize(h)].append(h)
        witnesses = {}
        for rows in groups.values():
            for a,b in combinations(rows,2):
                path = distinguish(a,b,sum,ops)
                assert path is not None
                assert len(path) == int(sum(a)==sum(b))
                witnesses.setdefault(len(path),(a,b,path))
        return len(groups), witnesses

    immediate = audit(lambda h: bytes([sum(h)]))
    assert immediate[0] == len(set(map(answers,histories))) == n*(q-1)+1
    assert set(immediate[1]) == {1}
    full = audit(bytes)
    assert full == (q**n,{})
    # Independently reconstruct, with only n of the n+1 supplied values.
    packed = audit(lambda h: bytes((sum(h),)+h[:-1]))
    assert packed == full
    for h in histories:
        s, *clear = corrected(h)
        assert tuple(s-x for x in clear) == h
        assert s-sum(h[:-1]) == h[-1]
        for key, f in ops.items():
            i,x = key
            g = f(h)
            assert f(g) == g  # Retrying a named revision is idempotent.
            assert sum(g) == s-h[i]+x
            for other, op in ops.items():
                if i != other[0]:
                    assert op(g) == f(op(h))
    print(n, "slots,", q, "values.", immediate[0], "sums,", full[0], "records.")
    if n == 3 and q == 3:
        a,b,path = immediate[1][1]
        print("Collision", a,b,"shortest edit",path,"new totals",
              sum(ops[path[0]](a)),sum(ops[path[0]](b)))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are enabled.")
    for case in [(2,2),(3,3),(4,3),(6,2)]:
        run(*case)
    print("All byte collisions, retries and disjoint edits checked.")
