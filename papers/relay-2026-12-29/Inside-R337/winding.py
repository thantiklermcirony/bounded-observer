"""Exact finite tests of the net-winding access model. Standard library."""
from itertools import product, combinations
from collections import Counter
from math import prod

def box(n,L):
    m=2*L//n+1
    residues=Counter(a%n for a in range(-L,L+1))
    assert max(residues.values())==m
    for b in residues:
        powers=[(r-b)//n for r in range(-L,L+1) if r%n==b]
        assert powers==list(range(min(powers),max(powers)+1))
        assert len(set(i%m for i in powers))==len(powers)
    return m,2*m-1,m*m

def cover(M,pts):
    # Integer labels for distinct phases, zero for the unit phase.
    assert len(pts)<=2*M-2 and (0,0) in pts
    a=sum(x!=0 and y==0 for x,y in pts)
    swap=a>M-2
    q=[(y,x) if swap else (x,y) for x,y in pts]
    Z=[0]+[x for x,y in q if x and not y]
    Y=[]
    for x,y in q:
        if x and y:
            if len(Z)<M-1:Z.append(x)
            else:Y.append(y)
    assert max(len(Z),len(Y))<M
    assert all(x in Z or y in Y for x,y in q)
    assert Z.count(0)==1 and Y.count(0)==0

def example():
    # Side 3, support radius 4. Four phase pairs. Here residues b=(0,0)
    # permit exponents -1,0,1. Gaussian integers are exactly represented.
    phi=[(1,1),(1,-1),(-1,1),(1j,1j)]
    # (z-1)(z+1)(y-i)/(zy) vanishes on all four.
    # The x derivative equals 6i(1-i), the y derivative is zero.
    d={(3,0):1,(3,-3):-1j,(-3,0):-1,(-3,-3):1j}
    assert all(sum(c*(z**(x//3))*(y**(v//3)) for (x,v),c in d.items())==0 for z,y in phi)
    assert sum(1j*x*c for (x,y),c in d.items())==6j*(1-1j)
    assert sum(1j*y*c for (x,y),c in d.items())==0
    # c = (1+i)/12. Compute its effect on the derivative in exact integers.
    assert (1+1j)*sum(1j*x*v for (x,y),v in d.items())==12j
    assert sum(c*1j**(x//3) for (x,y),c in d.items())!=0
    print('Four matched twists. Axis speeds (1,1) and (2,1). A fifth twist (i,1) separates.')

if __name__=='__main__':
    for n,L in product(range(3,21),range(1,65)):
        a,b,c=box(n,L)
        assert b<=c and (b==c)==(a==1)
    print('1152 boxes. Exact counts of distinct winding residues passed.')
    for L in (1,2,3,4,6):
        print('side 3, range',L,'one axis / all slopes / full law',*box(3,L))
    grid=list(product(range(4),repeat=2))[1:]
    count=0
    for m in (2,3,4,5):
        for size in range(2*m-2):
            for subset in combinations(grid,size):
                cover(m,[(0,0),*subset])
                count+=1
    print(count,'point sets. All lower-bound covers checked with one vanishing factor at the origin.')
    example()
