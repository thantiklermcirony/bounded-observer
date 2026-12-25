"""Ceiling for a two-option selector. Synthetic inputs only. Standard library."""
from itertools import product
from fractions import Fraction as F
from check import lower

def cap(a,b):
    if not (0<=a<=1 and 0<=b<=1):
        raise ValueError('Use probabilities in [0,1].')
    return min(a,b,1-a,1-b)

def upper(offer, quiet):
    """Two independent trial arms. Each tuple is (total, yes, missing).
    The same binary endpoint must be defined in both arms."""
    values=[]
    for n,yes,missing in (offer,quiet):
        if not all(type(x) is int and x>=0 for x in (n,yes,missing)) or not 0<n<=100000 or yes+missing>n:
            raise ValueError('Invalid roster counts.')
        values.extend((1-lower(n,n-yes-missing),1-lower(n,yes)))
    return min(.5,*values)

def test():
    # All possible counts of people succeeding under both actions.
    total=0
    for n in range(1,35):
        for i,j in product(range(n+1), repeat=2):
            possibilities=[F(i+j-both-max(i,j),n)
                for both in range(max(0,i+j-n),min(i,j)+1)]
            assert min(possibilities)==0
            assert max(possibilities)==cap(F(i,n),F(j,n))
            total+=1
    print(total,'ordered pairs of finite margins. Sharp lower and upper bounds passed.')
    for i,j in [(95,94),(50,50),(55,60),(5,90)]:
        print('Known rates %d and %d percent, maximum %.1f points'%(i,j,100*cap(F(i,100),F(j,100))))
    for n in (100,1000):
        a=(n,95*n//100,0)
        b=(n,94*n//100,0)
        x=upper(a,b)
        y=upper((n,95*n//100,n//20),b)
        assert x<=y
        print('Invented rates observed in %d per arm. Simultaneous upper limit %.4f'%(n,x))
    assert upper((100,95,0),(100,94,0))>.10>upper((1000,950,0),(1000,940,0))
    assert upper((1,0,1),(1,0,1))==.5
    print('A ceiling only. No lower claim of benefit.')
if __name__=='__main__':
    test()
