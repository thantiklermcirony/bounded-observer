"""Enumerate the entire classical chain at gap one. All energies measured relative to m."""
from itertools import product
from fractions import Fraction as F

move = {(0,1):(1,0), (1,0):(0,1), (1,1):(2,0), (2,0):(1,1)}
for n in range(1,13):
    count = 2**(n+1)
    w = [[0]*3 for _ in range(n)]
    cross = [[0]*n for _ in range(n)]
    pairs = set()
    ref = var = 0
    for bits in product([0,1], repeat=n+1):
        k = bits[0]
        out = []
        for i,x in enumerate(bits[1:]):
            j,k = move.get((2*x,k),(2*x,k))
            assert (j,k) == (bits[i]+x,x)
            out.append(j-1)
            w[i][j] += 1
        assert sum(out)+k == sum(2*x-1 for x in bits[1:])+bits[0]
        ref += k
        var += sum(out)**2
        pairs.add(tuple(out))
        for i,y in enumerate(out):
            for j in range(i):
                cross[i][j] += y*out[j]
    assert 2*ref == count
    assert all(row == [count//4,count//2,count//4] for row in w)
    assert all(4*cross[i][j] == (count if j==i-1 else 0) for i in range(n) for j in range(i))
    C = F(sum(map(sum,cross)),count)
    assert C == F(n-1,4)
    assert F(var,count) == F(n,2) + 2*C
    assert n==1 or len(pairs)<3**n
    print("N",n,"inputs",count,"possible output strings",len(pairs),"sum of covariances",C,"2C/N",2*C/n)
