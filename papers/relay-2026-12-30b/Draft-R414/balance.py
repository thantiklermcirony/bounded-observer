"""Exact earliest energy-balanced nonreal product over Gaussian integer entries.
Common positive scaling of the matrix leaves the first copy count unchanged.
"""
from itertools import product
from math import gcd


def mul(z,w):
    a,b = z
    c,d = w
    x,y = a*c-b*d,a*d+b*c
    g = gcd(x,y)
    if x < 0 or (x == 0 and y < 0):
        g = -g
    return x//g,y//g


def first(edges, top):
    # Per gap keep a real basis of the possible product values, with paths.
    old = {0: {(1,0): ()}}
    for depth in range(1, top+1):
        new = {}
        for g, vals in old.items():
            for k,w in edges:
                bucket = new.setdefault(g+k,{})
                for v,path in vals.items():
                    z = mul(v,w)
                    if g+k == 0 and z[1]:
                        return depth,path+((k,w),)
                    if len(bucket) < 2 and z not in bucket:
                        bucket[z] = path+((k,w),)
        old = new
    return None,()


def triangle(m, pure):
    # Levels 0,1,m. The pure state has amplitudes (1,1,i)/sqrt(3).
    # Mixed state has only gaps m and m-1 before scaling.
    # Gap m carries (m,1); gap m-1 carries (1,0). Use a large enough
    # diagonal 2m+3 to guarantee positivity when m >= 2.
    real, imag = (1,0),(0,1)
    if pure:
        edges = [(1,real),(m-1,imag),(m,imag)]
    else:
        edges = [(m-1,real),(m,(m,1))]
    return [(0,real)]+edges+[(-k,(x,-y)) for k,(x,y) in edges]


def brute(edges, top):
    for i in range(1,top+1):
        for seq in product(edges,repeat=i):
            if sum(k for k,z in seq) == 0:
                a = (1,0)
                for _,z in seq:
                    a = mul(a,z)
                if a[1]:
                    return i
    return None


if __name__ == "__main__":
    for pure in (False,True):
        for m in range(2,19):
            edges = triangle(m,pure)
            stop = m if pure else 2*m-1
            d,path = first(edges,stop)
            assert d == stop and len(path)==stop
            assert sum(k for k,z in path)==0
            a = (1,0)
            for _,z in path:
                a = mul(a,z)
            assert a[1]
            if stop <= 7:
                assert brute(edges,stop)==stop
    print("Sharp pure and mixed onsets attained through width 18.")
    # On a single gap every zero-sum product of the one pair has zero phase.
    for z in [(1,0),(0,1),(3,-2),(1,3)]:
        assert first([(0,(1,0)),(1,z),(-1,(z[0],-z[1]))],30)[0] is None
    print("Four single-gap controls through 30 copies stayed real.")
    for g in range(1,4):
        for h in range(g,4):
            for a,b in product([(0,1),(1,1),(1,0),(1,2)],repeat=2):
                edges = [(g,a),(-g,(a[0],-a[1])),(h,b),(-h,(b[0],-b[1]))]
                assert first(edges,6)[0] == brute(edges,6)
    print("96 exact comparisons to direct product enumeration.")
