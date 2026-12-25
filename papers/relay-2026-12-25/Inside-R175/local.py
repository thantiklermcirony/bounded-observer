"""Test the metric symbols of the finite derivative extension without floating point."""
from itertools import product,combinations_with_replacement
from fractions import Fraction as Q

P=tuple(combinations_with_replacement(range(3),2))
def coeffs(n):
    r=sum(t*t for t in n)
    return [n[i]*n[j]*(1+(i!=j))-r*(i==j) for i,j in P]
def independent(rows):
    basis={}
    for row in rows:
        v={i:Q(x) for i,x in enumerate(row) if x}
        while v:
            i=min(v)
            pivot=v[i]
            if i not in basis:
                basis[i]={j:x/pivot for j,x in v.items()}
                break
            for j,x in basis[i].items():
                y=v.get(j,Q(0))-pivot*x
                if y: v[j]=y
                elif j in v: del v[j]
    return len(basis)
def tests(m):
    for n in product(range(-2,3),repeat=3):
        if not any(n):continue
        if next(i for i in n if i)<0:continue
        z=coeffs(n)
        p=next(i for i,x in enumerate(z) if x)
        powers=[n[0]**a*n[1]**b*n[2]**(m-a-b) for a in range(m+1) for b in range(m-a+1)]
        for i in range(6):
            if i==p:continue
            U=[int(i==j)*z[p]-int(p==j)*z[i] for j in range(6)]
            assert sum(a*b for a,b in zip(U,z,strict=True))==0
            yield [v*u for v in powers for u in U]
for m in (2,3,4):
    dim=6*(m+1)*(m+2)//2
    count=m*(m-1)//2
    rank=independent(tests(m))
    assert rank==dim-count
    print(f'Metric order {m}. Directional span {rank} of {dim}; {count} scalar restrictions.')
for a,b in product(range(-10,11),repeat=2):
    if b:
        root=-Q(a,b)
        assert a+b*root==0
        assert a+b*(root+1)!=0
print('420 nonconstant affine components have both a zero and a nonzero point.')
for t in range(-9,100):
    x=Q(t,10)
    assert Q(1,1+x)*(1+x)==1
print('Restricted interval control: 1/(1+x) hides the slope on x > -1.')
print('PASS')
