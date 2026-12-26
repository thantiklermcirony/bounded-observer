"""Twenty-four measured binary frequencies, no fitting or model reconstruction.
Provenance, indexing, sampling caveat and definitions in Data.md.
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import log, sqrt, prod

# Grid numerators for Data/zzzGPTrun{1,2}.csv
# zero-based rows 79,62,26,17 and columns 0,46,48 in the supplied order
samples = (
    ((544,491,1249),(756,1500,517),(1275,587,438),(1402,1421,1224)),
    ((505,400,1178),(729,1416,459),(1247,554,406),(1347,1385,1215)),
)


def det(matrix):
    n = len(matrix)
    return sum((-1)**sum(p[i]>p[j] for i,j in combinations(range(n),2))
               * prod(matrix[i][p[i]] for i in range(n))
               for p in permutations(range(n)))


def margin(rows):
    # Dual norm of the inverse. Compute each corner by Cramer's rule.
    a = list(zip(*[(1,)+x for x in rows]))
    denom = abs(det(a))
    assert denom > 0
    worst = 0
    for s in product((-1,1),repeat=3):
        nums = [det([t[:j]+(b,)+t[j+1:] for t,b in zip(a,(0,)+s)]) for j in range(4)]
        worst = max(worst,sum(abs(x) for x in nums))
    return F(denom,worst)


for run,nums in enumerate(samples,1):
    rows = [tuple(F(v,1999) for v in row) for row in nums]
    diffs = [tuple(abs(u-v) for u,v in zip(a,b)) for a,b in combinations(rows,2)]
    assert all(max(x)==max(x[1:]) for x in diffs)
    assert min(max(x) for x in diffs)>F(35,100)
    print('Run',run,'pair gaps in both menus',*[f'{float(max(x)):.6f}' for x in diffs])
    mixed = [abs((a+b-c-d)/2) for a,b,c,d in zip(*rows)]
    gap = (mixed[0]-max(mixed[1:]))/2
    radius = margin(rows)
    assert gap>F(14,100) and radius>F(11,100)
    print('Mixed gaps',*[f'{float(x):.6f}' for x in mixed])
    print(f'Column distance lower {float(gap):.6f}, affine margin {float(radius):.6f}')
err=sqrt(log(24/.05)/(2*1999))
print(f'Run 2 conditional sampling error {err:.6f}')
print(f'Lower bounds after error: distance {float(gap)-2*err:.6f}, affine margin {float(radius)-err:.6f}')
assert float(gap)-2*err>0 and float(radius)-err>0

