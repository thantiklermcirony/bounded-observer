"""Exact rational check of posterior loss on merging report categories."""
from fractions import Fraction as Q
from itertools import product
from renewal import channel
C=0
for row in product(range(4),repeat=6):
    if not sum(row[:3]) or not sum(row[3:]):continue
    K=[(Q(a,sum(row[:3])),Q(b,sum(row[3:]))) for a,b in zip(row[:3],row[3:])]
    (a,b),(c,d),r=K
    loss=channel(K)[1]-channel([(a+c,b+d),r])[1]
    v=Q(0)
    if (a+b)*(c+d):
        v=(a+b)*(c+d)/(2*(a+b+c+d))*((a-b)/(a+b)-(c-d)/(c+d))**2
    assert v==loss>=0 and ((loss==0)==(a*d==b*c))
    C+=1
print(C,"channel mergers. Zero loss exactly when posterior information survives.")
