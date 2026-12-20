"""Positive and negative controls for the finite link model. No external data.
Energy units g. Thermometer high:low odds 1:2. Capacity units bits.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import ceil,floor


def echo(b):
    # The core path is 0--1--2. Only open channels are attached to node 2.
    # Compute the sixth root moment by walking, without using the count formula.
    edges=[(0,1),(1,2)]+[(2,j+3) for j in range(b)]
    v=[1]+[0]*(b+2)
    for _ in range(6):
        w=[0]*len(v)
        for i,j in edges:
            w[j]+=v[i]
            w[i]+=v[j]
        v=w
    return v[0]


def main():
    L=4
    # Local states 0,1 are two open settings. State 2 is occupied.
    counts=Counter(tuple(int(s==2) for s in local) for local in product(range(3),repeat=L))
    assert len(counts)==16 and sum(counts.values())==81
    base=echo(0)
    print("All occupation records of an array of four links.")
    print("occupied    records   rank each   echo excess   energy/g")
    for k in range(L+1):
        rows={a:w for a,w in counts.items() if sum(a)==k}
        for a,w in rows.items():
            assert w==2**(L-k)
            assert echo(sum(not x for x in a))-base==L-k
        print(f"{k:5} {len(rows):12} {next(iter(rows.values())):10} {echo(L-k)-base:12} {k:10}")
    pairs=0
    for a,b in product(counts,repeat=2):
        dk=sum(a)-sum(b)
        decho=echo(L-sum(a))-echo(L-sum(b))
        dbits=(counts[a].bit_length()-1)-(counts[b].bit_length()-1)
        assert dbits==decho==-dk
        for N in range(1,7):
            for m in (floor(N*dk)-1,ceil(N*dk)+1):
                ratio=F(counts[a],counts[b])**N*F(2)**m
                assert (N*dk-m)*(ratio-1)<=0
        pairs+=1
    print("PASS ",pairs,"ordered pairs, all responses and thermometer brackets N=1..6.")
    # Change just one independent energy, keeping the storage and graph fixed.
    a=(1,0,0,0)
    b=(0,0,0,0)
    N,m=2,3
    gap=N*2-m
    ratio=F(counts[a],counts[b])**N*F(2)**m
    assert gap==1 and ratio==2
    print("PASS  Doubled cost of first latch. N=2, m=3. Higher configuration costs g more and is twice as probable.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    main()
