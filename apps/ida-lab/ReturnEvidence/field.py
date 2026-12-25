"""Implications of Table 2, van Zoonen and Scharp. No individual data."""
from fractions import Fraction as F
from itertools import product
from math import ceil
c=F(43,20)
def witness(x,y,r):
    # Absolute assignment correlations, plus correlation between outcomes.
    s=x+y
    d=x-y
    a=1+r+s*s/2-2*c*s+c*c
    b=1-r+d*d/2
    return 13*a+37*b

def upper(width):
    # Conservative box, allowing worst s and d separately.
    r=F('.91')-width
    s=F('1.66')-2*width
    d=F('.02')+2*width
    assert F('1.66')+2*width<2*c
    q=13*(1+r+s*s/2-2*c*s+c*c)+37*(1-r+d*d/2)
    for i,j,k in product([-1,1],repeat=3):
        assert witness(F('.84')+width*i,F('.82')+width*j,F('.91')+width*k)<=q
    return q

for width in map(F,['0','.005','.01','.02']):
    q=upper(width)
    good=ceil(625*(1-50*q/(481*c*c)))
    print('rounding allowance %.3f: Q <= %.8f, strictly better pairs >= %d/625; >= %d/841 if including eight absent'%(width,q,good,good))
    if width==F('.005'):
        assert q==13*F('.79375')+37*F('.09545')
        assert good==431 and good*2>841
        assert max((25+j)*(33-j) for j in range(9))==841
        print('certified fractions %.4f%% and %.4f%%'%(100*good/625,100*good/841))
print('Conditional on Table 2 being ordinary equally weighted person-mean correlations.')
