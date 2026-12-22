"""Finite controls for the separated packing rate and matched reversal."""
from itertools import combinations,product
from math import sqrt,acosh,cosh,log
from tree_check import encode,dist
from fractions import Fraction as Q

for B,q in [(2,1),(sqrt(2),1j)]:
    for n in range(1,10):
        leaves=[encode(word,B,q) for word in product((-1,1),repeat=n)]
        assert len(set(leaves))==2**n
        gap=min(dist(a,b) for a,b in combinations(leaves,2))
        assert abs(gap-acosh(3))<1e-11
        if n in (1,5,9):
            print('B',round(B,6),'depth',n,'leaves',2**n,'min d',round(gap,9),'inverse height squared',round(B**(2*n)))
print('passes, forward probability, joint probability, reversal conditional, retained fraction, correct guess')
for n in range(1,7):
    a,b=Q(9,10)**n,Q(1,10)**n
    pre=(a+b)/2
    joint=a*b
    back=joint/pre
    z=(a-b)/(a+b)
    keep=(Q(3,10)**n)/pre
    assert back/pre==keep**2==1-z*z
    assert abs(1/cosh(n*log(3))-float(keep))<1e-12
    print(n,*['%.10g'%float(t) for t in (pre,joint,back,keep,(1+Q(3,5)*keep)/2)])
p=Q(895,1000)
a,b=1,1-p
print("Kim et al. ideal at p=0.895, pass, joint, conditional, contrast fraction")
print(*['%.8f'%float(t) for t in ((a+b)/2,a*b,2*a*b/(a+b),2*sqrt(a*b)/(a+b))])
