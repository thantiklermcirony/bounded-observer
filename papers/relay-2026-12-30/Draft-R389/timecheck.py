"""Exact cuts and hit tests. Rational durations are hidden from the counters."""
from fractions import Fraction as Q
from itertools import combinations
from random import Random

def greedy(n, hit):
    start = count = 0
    for y in range(1,n):
        if any(hit(x,y) for x in range(start,y)):
            count += 1
            start = y
    return count

def dynamic(n, hit):
    p = [0]
    for y in range(1,n):
        p.append(max([p[y-1]]+[1+p[x] for x in range(y) if hit(x,y)]))
    return p[-1]

def phase(d):
    return min(d%1,(-d)%1)

def count(cuts, gap):
    def hit(i,j):
        return phase(cuts[j]-cuts[i]) >= gap
    a = greedy(len(cuts),hit)
    assert a == dynamic(len(cuts),hit)
    return a

rng = Random(389)
for n in range(2,26):
    for _ in range(20):
        tests={ij for ij in combinations(range(n),2) if rng.randrange(5)==0}
        hit=lambda i,j:(i,j) in tests
        assert greedy(n,hit)==dynamic(n,hit)
print("480 arbitrary binary tables matched the independent optimum.")
unit = Q(1)
x = Q(17,13)
print("scale   N(unit)   N(target)   lower   upper")
for j in (1,2,3,4,6,8):
    gap=Q(1,2**j)
    def grid(z):
        return sorted({z}|{r*gap for r in range(z//gap+1)})
    a,b = count(grid(x),gap),count(grid(unit),gap)
    assert (a,b)==(x//gap,unit//gap)
    low,high=Q(a,b+1),Q(a+1,b)
    assert low <= x <= high
    print(j,b,a,low,high)
# Finite surveys with promised maximum sample gap. Use the circle
# distance itself here. Rounding each cut down moves it by <= mesh.
for _ in range(240):
    gap = Q(rng.randint(12,25),64)
    mesh = Q(1,32)
    def survey(z):
        marks = [Q(0)]
        while marks[-1]<z:
            marks.append(min(z,marks[-1]+Q(rng.randint(1,4),128)))
        lo = count(marks,gap)
        hi = count(marks,gap-2*mesh)
        assert lo <= z//gap <= hi
        return lo,hi
    a,b = survey(x),survey(unit)
    assert b[0]>0 and Q(a[0],b[1]+1)<=x<=Q(a[1]+1,b[0])
print("240 mesh certificates contain the true duration.")
times = [Q(0), Q(1,4), Q(11,17), unit, Q(9,8), x]
late = times[:-1]+[x+100]
assert all(phase(t-s)==phase(u-v) for t,u in zip(times,late) for s,v in zip(times,late))
print("Identical finite pair table, target durations",x,"and",late[-1])
