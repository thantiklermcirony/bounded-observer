"""Exact spectrum enumeration and partial-fraction check."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import prod
settings=[F(1),F(13,8),F(4)]
def check(E):
    z=[(i-j)**2 for i in E for j in E]
    A=[sum(u/(u+a) for u in z)/len(z) for a in settings]
    if not A[0]:
        assert all(v==0 for v in z)
        return 1
    b=2*settings[0]*A[0]/(1-2*A[0]) if A[0]<F(1,2) else F(3)
    coef=[(a+b)**2/prod(r-a for r in settings if a!=r) for a in settings]
    certificate=sum(x*y for x,y in zip(A,coef))
    assert certificate==sum(u*(u-b)**2/prod(u+a for a in settings) for u in z)/len(z)
    balanced=len(set(E))==2 and 2*E.count(E[0])==len(E)
    consistent=all(2*y*(a+b)==b for a,y in zip(settings,A))
    assert consistent==balanced
    assert (certificate==0 and 2*z.count(0)==len(z))==balanced
    return 2 if balanced else 0
counts=[0,0,0]
for n in range(2,9):
    for e in combinations_with_replacement(range(-2,3),n):
        counts[check(tuple(F(x,2) for x in e))]+=1
print(sum(counts),'exact multisets. Rejected %d, scalar %d, balanced %d.'%tuple(counts))
