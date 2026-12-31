"""Triangle signs, distance and correction by votes. Pure Python 3.10+."""
from itertools import combinations
from math import comb


def mask(indices):
    return sum(1 << i for i in indices)


def tables(n):
    # Bits represent negative signs. Fix all edges at vertex 0 positive.
    faces = list(combinations(range(n), 3))
    indices = {face: i for i, face in enumerate(faces)}
    free = list(combinations(range(1, n), 2))
    flips = [mask(i for i, face in enumerate(faces) if u in face and v in face)
             for u, v in free]
    votes = []
    for face in faces:
        row = [1 << indices[face]]
        for x in range(n):
            if x in face:
                continue
            row.append(mask(indices[tuple(sorted((a, b, x)))]
                            for a, b in combinations(face, 2)))
        assert len(row) == n - 2
        assert sum(r.bit_count() for r in row) == sum(row).bit_count()
        votes.append(row)
    anchor = [indices[0, u, v] for u, v in free]
    return flips, votes, anchor


def majority(row, reports, missing):
    difference = 0
    for r in row:
        if r & missing:
            continue
        difference += 1 if (r & reports).bit_count() % 2 else -1
    if not difference:
        raise ValueError("Tied or empty vote")
    return int(difference > 0)


def recover(votes, anchor, reports, missing):
    return sum(majority(votes[i], reports, missing) << j
               for j, i in enumerate(anchor))


def check(n):
    d = n - 2
    flips, votes, anchor = tables(n)
    assert all(col.bit_count() == d for col in flips)
    # Every generator changes every vote for a triangle by its same true sign.
    for col in flips:
        for i, row in enumerate(votes):
            assert all((r & col).bit_count() % 2 == ((col >> i) & 1) for r in row)
    # Linearity makes distances between classes distances to the zero word.
    words = [0]
    for col in flips:
        words += [w ^ col for w in words]
    assert len(set(words)) == len(words) == 2 ** comb(n-1, 2)
    assert min(w.bit_count() for w in words[1:]) == d
    for j, w in enumerate(words):
        assert mask(k for k, i in enumerate(anchor) if (w >> i) & 1) == j
    # By the generator check all classes have identical correction behavior.
    # Enumerate every allowed pattern of report errors and erasures at zero.
    count = 0
    positions = range(len(votes))
    for b in range((d-1)//2 + 1):
        for wrong in combinations(positions, b):
            errors = mask(wrong)
            available = [i for i in positions if i not in wrong]
            for e in range(d-2*b):
                for holes in combinations(available, e):
                    assert recover(votes, anchor, errors, mask(holes)) == 0
                    count += 1
    # Cover all minimal budget failures, including the rounded odd boundary.
    support = [i for i in positions if (flips[0] >> i) & 1]
    witnesses = 0
    for b in range((d+1)//2 + 1):
        e = max(d - 2*b, 0)
        holes = mask(support[:e])
        reports = mask(support[e:e+b])
        assert all(((reports ^ w) & ~holes).bit_count() <= b for w in (0, flips[0]))
        witnesses += 1
    print(f"n={n}  classes={len(words)}  triangles={len(votes)}  distance={d}"
          f"  corrected patterns={count}  ambiguous boundaries={witnesses}")


if __name__ == "__main__":
    for size in range(3, 8):
        check(size)
