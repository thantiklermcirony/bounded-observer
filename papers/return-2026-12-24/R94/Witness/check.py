"""A physical three-decay example and a fully visible contrast."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import sqrt
from collections import Counter
m=Q(1,4)
u=(1-m*m)/2
energies=[Q(6+i,25) for i in range(4)]
laws=[[(0,2),(1,2),(1,3)],[(0,3),(1,1),(2,2)],[(0,1),(1,2),(2,3)]]
def opening(E,F):
    cos=1-(E+F-u)/(E*F)
    assert -1<cos<1
    assert E+F<1-m and m*m==1-2*(E+F)+2*E*F*(1-cos)
    return cos
for E,F in product(energies,repeat=2): opening(E,F)
def singles(L): return sorted(k+6 for p in L for k in p)
def sums(L): return sorted(i+j+12 for i,j in L)
def pairs(L): return sum((energies[i]*energies[j])**2 for i,j in L)
A,B,C=laws
assert singles(A)==singles(B)==singles(C)
assert sums(A)==sums(B)!=sums(C) and set(A).isdisjoint(B)
assert pairs(B)-pairs(A)==Q(4,25**4)
for name,L in zip('ABC',laws):
    print(name, 'individual 25E',singles(L),'totals 25S',sums(L),
          'cosines',*[str(opening(energies[i],energies[j])) for i,j in L])
print('Change of sum E^2 F^2, B-A',pairs(B)-pairs(A))
def history(L,a):
    energy=stress=0
    for j in sums(L):
        S=j/25
        p2=((1-S)**2-float(m*m))/a**2
        D=sqrt(float(m*m)+p2)
        energy+=S/a+D
        stress+=S/a+p2/D
    return energy/3,stress/9
for a in (1,1.1,1.5,2,4,10,100):
    y,p=history(A,a)
    assert (y,p)==history(B,a)
    z,t=history(C,a)
    assert z>=y-1e-15
    print('a=%5.1f A=B energy %.9f P %.9f C-A energy %+.9f P %+.9f'%(a,y,p,z-y,t-p))
# Exhaust all unordered event lists on this grid up to the first collision.
for num in (1,2,3):
    signatures=Counter((tuple(singles(ll)),tuple(sums(ll))) for ll in
        combinations_with_replacement(combinations_with_replacement(range(4),2),num))
    assert max(signatures.values())==(1 if num<3 else 2)
    print(num,'event(s):',sum(signatures.values()),'pairing multisets,',len(signatures),'distinct records')
print('PASS')
from math import log2
def entropy(labels):
    return sum(-v/len(labels)*log2(v/len(labels)) for v in Counter(labels).values())
def mutual(law):
    return 2*entropy(singles(law))-entropy([p for i,j in law for p in [(i,j),(j,i)]])
assert abs(mutual(B)-mutual(A)-2/3)<1e-14
print('Mutual information in bits for A and B %.9f %.9f'%(mutual(A),mutual(B)))
