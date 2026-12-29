"""Exact counting and finite histories. No random draws and no fitted parameters."""
from fractions import Fraction as F
from math import ceil
from itertools import combinations

# Local tests in one basis. A partial assignment is valid iff all
# collections of <=k signed constraints intersect. Track each intersection at its smallest size. Enumerate every passing assignment.
def count(d,b,k):
    full=(1<<d)-1
    tests=[sum(1<<i for i in c) for c in combinations(range(d),b)]
    def walk(j,front):
        if j==len(tests):
            allbits=full
            for w in front:allbits &= w
            return (1, int(allbits.bit_count()==1))
        n,p=0,0
        for choice in (tests[j],full^tests[j]):
            nxt=dict(front)
            for meet,r in front.items():
                if r<k:
                    z=meet&choice
                    if not z:break
                    if r+1<k:
                        nxt[z]=min(nxt.get(z,k),r+1)
            else:
                a,l=walk(j+1,nxt)
                n+=a
                p+=l
        return n,p
    return walk(0,{full:0})
for d in [4,8]:
    for b in range(1,d//2+1):
        k=max(3,ceil(d/b))
        n,p=count(d,b,k)
        assert n==p==d
        print(f"d={d} b={b} depth={k}: {n} assignments, all principal")
assert count(4,2,2)[0]>4
print("d=4 b=2 depth=2:",count(4,2,2))

# Conditional probabilities of one commuting all-no covering experiment.
# Every good sector is a copy of the same d-dimensional experiment.
# In the bad sector every answer is no. No independence within a history.
for m in [1,2,4,8]:
    probs=[]
    d=8
    for j in range(m+1):
        good=j*d
        bad=(m-j)*d
        dist=[F(1,m*d) for _ in range(m*d)]
        for i in range(0,d,2):
            for cell in range(good):
                if cell%d in (i,i+1):
                    dist[cell]=F(0)
        assert sum(dist)==F(bad,m*d)
        probs.append(1-sum(dist))
    print(f"D={m}d, tracial weights:",", ".join(map(str,probs)))

# Two-sector model, g=1/8 per read, initially active with probability 1/2.
# Exact expected active fraction at the start of the first n reads.
g=F(1,8)
a=F(1,2)
total=F()
for n in range(1,1001):
    total+=a
    a*=1-g
    if n in (1,10,100,1000):
        assert a==F(1,2)*(1-g)**n
        assert total==(F(1,2)-a)/g
        print(f"n={n:4d}, active after n {float(a):.8g}, expected active fraction {float(total/n):.8f}")
assert 0<1-g and 1+g>0
assert F(1,2)**7<F(1,100)
print("Ideal counting checks only. No finite stopping rule for the limiting test.")
