"""R560. Exact tensor coefficient checks for the audit. Standard library."""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError('Enable assertions')
for d in range(2,9):
    n=range(d)
    I=list(product(n, repeat=3))
    c=d-F(2,d+1)
    # R^* e_j is the adjoint trace for the divergence-free subspace.
    vectors=[]
    for j in n:
        z={(a,b,k): int(a==j and b==k)-F(int(a==b and k==j)+int(a==k and b==j),d+1) for a,b,k in I}
        assert all(z[a,b,k]==z[a,k,b] for a,b,k in I)
        for i in n:
            assert sum(z[h,h,i] for h in n)==0
            assert sum(z[i,h,h] for h in n)==c*(i==j)
        vectors.append(z)
    for i,j in product(n,repeat=2):
        assert sum(vectors[i][p]*vectors[j][p] for p in I)==c*(i==j)
    print('d =',d,'squared norm =',c)
print('Symmetry, zero divergence, trace and Gram identities passed.')
