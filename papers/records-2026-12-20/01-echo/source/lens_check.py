"""A flat unit ball on the infinite cubic lattice, tested by finite enumeration.

Python 3.10+ and NumPy. All graph lengths and coordinates are in lattice units
until the reported distances, which are in units of the target radius.
The three grids are small demonstrations, not a continuum extrapolation.
"""
from itertools import product
from math import pi
import numpy as np


def lens_length(count, r):
    """Invert the equal-radius Euclidean intersection volume, clipped to [0,r]."""
    lo, hi = 0.0, float(r)
    for _ in range(54):
        d = (lo + hi) / 2
        volume = pi * (4 * r**3 / 3 - r*r*d + d**3 / 12)
        if volume > count:
            lo = d
        else:
            hi = d
    return (lo + hi) / 2


def check(n, r):
    # Physical spacing 1/n, edge cutoff r/n, comparison sphere of radius 1.
    closed = {v for v in product(range(-r, r+1), repeat=3)
              if sum(t*t for t in v) <= r*r}
    moves = sorted(closed - {(0, 0, 0)})
    lengths = []
    for a, b, c in moves:
        overlap = sum((x-a, y-b, z-c) in closed for x, y, z in closed)
        lengths.append(lens_length(overlap, r))
    lengths = np.array(lengths)
    if lengths.min() <= 0:
        raise RuntimeError("Strictly positive steps needed for the stopping test.")
    # Up to cap hops even the farthest possible walk stays in this cube.
    cap = 2*n // r
    side = 2*cap*r + 1
    shift = np.array(moves) @ np.array([side*side, side, 1])
    root = side**3 // 2
    k = round(4*pi*n**3 / 3)
    hops = np.full(side**3, -1, dtype=int)
    cost = np.full(side**3, np.inf)
    hops[root], cost[root] = 0, 0
    frontier = np.array([root])
    for step in range(1, cap+1):
        # Only expand the preceding BFS layer. Minimize total fitted length
        # over those shortest-hop paths, reducing repeated targets exactly.
        for start in range(0, len(frontier), 500):
            u = frontier[start:start+500]
            target = u[:, None] + shift
            fresh = (hops[target] == -1) | (hops[target] == step)
            v = target[fresh]
            hops[v] = step
            np.minimum.at(cost, v, (cost[u, None] + lengths)[fresh])
        frontier = np.flatnonzero(hops == step)
        if (np.count_nonzero(hops >= 0) >= k and
                cost[frontier].min() > np.partition(cost, k-1)[k-1]):
            break
    else:
        raise RuntimeError("Uncertified nearest set. Increase the search cap.")
    # Any unseen minimum-hop path extends the frontier and has higher cost.
    known = np.flatnonzero(hops >= 0)
    coords = np.array(np.unravel_index(known, (side,)*3)).T - side//2
    radius = np.linalg.norm(coords, axis=1) / n
    interior = radius <= 1
    lens_error = np.abs(cost[known]/n - radius)[interior]
    hop_error = np.abs(hops[known]*r/n - radius)[interior]
    if np.count_nonzero(interior) != sum(x*x+y*y+z*z <= n*n for x, y, z in
            product(range(-n, n+1), repeat=3)):
        raise RuntimeError("Distance sample incomplete.")
    print(f"n={n} r={r} K={k} degree={len(moves)} layers={step}")
    print("  mean/max absolute distance error inside unit sphere")
    for name, error in [('hop', hop_error), ('lens', lens_error)]:
        print(f"  {name:6s} {error.mean():.6f} / {error.max():.6f}")
    print("  selector  crossings   area       relative error    radial discrepancy")
    # Same K and lexicographic coordinate order for ties in all selectors.
    for name, score in [('hop', hops[known]), ('lens', cost[known]), ('oracle', radius)]:
        pick = np.argsort(score, kind='stable')[:k]
        chosen = known[pick]
        if hops[chosen].max() >= step:
            raise RuntimeError("Need the full outer neighborhood of the cut.")
        mask = np.zeros_like(hops, dtype=bool)
        mask[chosen] = True
        crossings = sum(k - np.count_nonzero(mask[chosen+d]) for d in shift)
        area = 4*crossings / (pi * r**4 * n**2)
        err = max(radius[pick].max()-1, 1-radius[~mask[known]].min())
        print(f"  {name:6s} {crossings:11d} {area:10.6f} {area/(4*pi)-1:+14.5%} {err:14.6f}")


if __name__ == "__main__":
    for size, cutoff in [(10, 3), (16, 4), (24, 5)]:
        check(size, cutoff)
