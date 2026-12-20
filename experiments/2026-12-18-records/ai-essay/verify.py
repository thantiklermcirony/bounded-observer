"""Independent numerical checks for The Bounded Observer's 14-site example.

Python 3.10+, standard library. Run with python verify.py. No network or files.
Model specification and marked-link protocol from Daniel John Murray,
https://github.com/thantiklermcirony/bounded-observer/tree/1c350795c422bc8b0420c412655bf721eb0c04a5/observatory/echo

New calculations here include testing the anonymous histogram at tick five,
predicting the boundary at tick six, and optimizing the all-live contrast.
This is a model calculation, with no physical measurements.
"""
from collections import Counter
from fractions import Fraction as F
from math import sqrt

# Each pair is a link. The X sites have three real neighbours, Y five, A/B two.
X = [f"X{i}" for i in range(8)]
Y = [f"Y{i}" for i in range(4)]
vertices = X+Y+["A","B"]
links = [(X[i], X[j]) for i,j in [(0,1),(2,6),(3,7),(4,5)]]
for j, digits in enumerate(["0123", "0145", "4567", "2367"]):
    links.append((Y[j], "A" if j<2 else "B"))
    links.extend((Y[j], X[int(d)]) for d in digits)
assert len(links) == 24
neighbours = {u:sorted(v if a==u else a for a,v in links if u in [a,v]) for u in vertices}
base = {v:5*i for i,v in enumerate(vertices)}
port = {(v,w):base[v]+i for v in vertices for i,w in enumerate(neighbours[v])}
swap = [(port[u,v], port[v,u]) for u,v in links]

def tick(a,b,tag):
    # Real and imaginary components, scaled by 5 each tick, exact integers.
    for column in (a,b):
        for start in range(0,70,5):
            block=column[start:start+5]
            twice=2*sum(block)
            column[start:start+5]=[twice-5*v for v in block]
        for i,j in swap:
            column[i],column[j]=column[j],column[i]
    if tag is not None:
        for k in swap[tag]:
            a[k],b[k]=-b[k],a[k]

def echoes(origin, steps, door=None, tag=None):
    a,b=[0]*70,[0]*70
    loc=slice(base[origin],base[origin]+5)
    a[loc]=([1]*5 if door is None else [int(i==door) for i in range(5)])
    rec=[]
    for t in range(steps+1):
        rec.append((sum(a[loc]),sum(b[loc])) if door is None else tuple(a[loc]))
        if t<steps:
            tick(a,b,tag)
    return rec

def census(origin):
    ball={origin}
    for _ in range(2):
        ball=ball.union(*(neighbours[v] for v in ball))
    return len(ball),sum((u in ball)!=(v in ball) for u,v in links)

def main():
    for d in range(5):
        assert echoes("A",69,d)==echoes("B",69,d)
    print("The two 5 by 5 local return matrices agree for ticks 0 through 69.")
    print("Both are projections of powers of one 70 by 70 matrix, so")
    print("Cayley-Hamilton extends this equality to all later ticks.")
    hist=[]; anonymous=[]
    for origin in ["A","B"]:
        baseline=echoes(origin,10)
        traces=[echoes(origin,10,tag=i) for i in range(24)]
        onset=Counter(next(t for t in range(11) if r[t]!=baseline[t]) for r in traces)
        hist.append(onset)
        anonymous.append([Counter(tuple(r[:t+1]) for r in traces) for t in range(11)])
        print(origin,"first changes by tick",sorted(onset.items()))
        # Six distance-two sites, each with three real neighbours.
        # Eight edges lead back into shell one. An internal edge uses two ends.
        predicted=6*3-onset[4]-2*onset[5]
        size,crossing=census(origin)
        print("Radius-two size, predicted boundary, measured boundary, census:",
              size,predicted,onset[6],crossing)
        assert (size,predicted)==(9,crossing) and predicted==onset[6]
    first=next(t for t in range(11) if hist[0][t]!=hist[1][t])
    first_trace=next(t for t in range(11) if anonymous[0][t]!=anonymous[1][t])
    print("First difference for anonymous onset counts / uniform traces:",first,first_trace)
    assert first==first_trace==5
    assert (hist[0][5], hist[1][5], hist[0][6], hist[1][6])==(2,3,6,4)
    # Negative control. Rewire X2-X6 to X6-X7, outside the radius-two ball
    # at A. Leave the old X2 door facing a wall. No other link moves.
    old=links.index(("X2","X6"))
    spare=base["X7"]+len(neighbours["X7"])
    saved=swap[old]
    before=[echoes("A",5,d) for d in range(5)]
    swap[old]=(port["X6","X2"],spare)
    assert before!=[echoes("A",5,d) for d in range(5)] # a new wall changes the untagged amplitudes
    base2=echoes("A",6)
    revised=[echoes("A",6,tag=i) for i in range(24)]
    revised_hist=Counter(next((i for i in range(7) if t[i]!=base2[i]),None) for t in revised)
    assert all(revised_hist[t]==hist[0][t] for t in range(6))
    new_boundary=sum(t[:6]==base2[:6] and t[6]!=base2[6] for t in revised)
    assert new_boundary==5
    print("Changed graph at A, same onset counts through five but different amplitudes, new boundary:",new_boundary)
    swap[old]=saved
    x=F(9,10)
    for m in [1,2,4,6]:
        print("links", m,"raw deficit",float(m*(1-x)),"true deficit",float(1-x**m))
    # d(x^4-x^6)/dx = 2x^3(2-3x^2). Set y=x^2 for exact arithmetic.
    y=F(2,3)
    pA,pB=(1+y**3)/2,(1+y**2)/2
    print("All-live x maximizing mean-sign difference:",sqrt(y))
    print("P(plus|A), P(plus|B), gap:",pA,pB,pB-pA)
    assert pB-pA==F(2,27)
    # At the maximum, a simple fixed rule splits two equally likely stations.
    # P(plus) closer to B than A gives B. Break exact ties in favour of A.
    from math import comb
    for n in [100,250,500,1000]:
        k=int(n*(pA+pB)/2)
        def cdf(p):
            return sum(comb(n,j)*p.numerator**j*(p.denominator-p.numerator)**(n-j)
                       for j in range(k+1))/p.denominator**n
        print(n,"independent trials, midpoint rule, errors A / B:",1-cdf(pA),cdf(pB))

if __name__=="__main__":
    main()
