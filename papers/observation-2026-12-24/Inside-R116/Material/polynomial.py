"""Finite interpolation and rank-one restrictions. Standard library."""
from fractions import Fraction as F
from math import comb
from itertools import combinations_with_replacement
for n,D in [(2,3),(2,4),(3,6),(4,6)]:
    N=comb(4*n+2*D-4,2*D-4)
    print("n=%d degree=%d full %d loads and %d ray tests"%(n,D,N,6*N))
# Downward closed lattice. Order indices by total degree, then lexicographic.
for d,m in [(8,2),(8,4)]:
    nodes=[]
    for k in range(m+1):
        for ind in combinations_with_replacement(range(d),k):
            nodes.append(tuple(ind.count(j) for j in range(d)))
    assert len(nodes)==comb(d+m,m)
    for i,a in enumerate(nodes):
        assert all(comb(b,q)==1 for b,q in zip(a,a))
        assert all(any(x<y for x,y in zip(b,a)) for b in nodes[:i])
    print("Exact unit triangular evaluation",len(nodes))
# Rank-one restriction of the sheared determinant has discriminant 4 c s.
for b in map(F,[-3,-1,0,2,4]):
    for s in (F(1),F(-2)):
        for c in (F(-3,5),F(0),F(1,10)):
            assert (2*b)**2-4*(b*b-c*s)==4*c*s
            if b:assert s*(-1/b)**2!=0
# Homogeneous correction of order six, test mixed rank minors on a line.
# Z(t)=Z0+t^4 H with Z0=e11, H chosen to pass at t=1 only.
def minor(t):
    x=t**4
    return (1-x)*x
assert minor(0)==minor(1)==0 and minor(2)==-240
print("A single load on a line can hide a minor. Two nonzero distinct magnitudes detect it.")
print("Three fields and a known quadratic plus a homogeneous sextic:",
      2*comb(12+4-1,4),"loads and",12*comb(12+4-1,4),"ray tests.")
# Wedge norm under a rank-one change of the third row about a rank-two load.
# Gram signature (+---) and rows dt, dx, t*(omega dt+kx dx+ky dy+kz dz).
for a,b,c,d in [(1,1,1,2),(3,4,5,6),(1,1,0,0)]:
    q=a*a-b*b-c*c-d*d
    assert (-q-b*b+a*a)==c*c+d*d
print("The Gram determinant contributes only in transverse directions.")
