"""Exact checks of lag matching, alternation and reverse clock arguments."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb, gcd, lcm, prod


def circuit(nodes):
    x = [Q(1, prod(i-j for j in nodes if j != i)) for i in nodes]
    z = sum(max(a, 0) for a in x)
    w = [a/z for a in x]
    assert sum(map(abs,w)) == 2
    assert all(a*b < 0 for a,b in zip(w,w[1:]))
    assert all(not sum(b*j**k for b,j in zip(w,nodes)) for k in range(len(w)-1))
    return w


def model(cosine,d):
    cos = [Q(1), cosine]
    while len(cos) <= d:
        cos.append(2*cosine*cos[-1]-cos[-2])
    return [(1-c)/2 for c in cos]


def parity(s):
    return [Q((-1)**j*comb(s,j), 2**(s-1)) for j in range(s+1)]


def check():
    for d in range(1,65):
        tail = [Q(0)]+[Q((-1)**(j+1),d) for j in range(1,d+1)]+[Q(0)]
        w = [a-b for a,b in zip(tail,tail[1:])]
        assert sum(w) == 0 and sum(w[1::2]) == 1 and sum(map(abs,w)) == 2
        z = parity(d)
        assert max(abs(sum(z[j:])) for j in range(1,d+1)) == Q(comb(d-1,(d-1)//2),2**(d-1))
        if d < 21:
            assert circuit(list(range(d+1))) == [(-1)**d*a for a in z]
    print("64 threshold examples, 64 binomial tails, 20 moment nullspaces")
    gaps = [Q(-1), Q(1,2), Q(-1,2), Q(0), Q(1), Q(-37,40)]
    count = 0
    for d in range(2,10):
        fs = [model(c,d*2) for c in gaps]
        for n in range(2,d+2):
            for nodes in combinations(range(d+1),n):
                w = circuit(nodes)
                i = min(range(n-1), key=lambda i: nodes[i+1]-nodes[i])
                q = nodes[i+1]-nodes[i]
                a, b = abs(w[i]), abs(w[i+1])
                assert q*(n-1) <= d
                for f in fs:
                    score = abs(sum(h*f[j] for h,j in zip(w,nodes)))
                    assert 1-f[q] <= (1/a+1/b)*(1-score)
                    assert f[2*q] <= 4*(1-f[q])
                    count += 1
    print(count, "rational tests of short flips and returns")
    pool = [(p,q) for q in range(1,7) for p in range(q+1) if gcd(p,q)==1]
    trials = 0
    for modes in combinations(pool,2):
        Q0 = lcm(*(q for p,q in modes))
        good = all((Q0*p//q)%2 for p,q in modes)
        for d in (2,5,9,14,21,48,90):
            marks = []
            for j in range(d+1):
                t = {(p*j//q)%2 if p*j%q==0 else -1 for p,q in modes}
                if len(t)==1 and -1 not in t:
                    bit=t.pop()
                    if not marks or marks[-1] != bit:
                        marks.append(bit)
            for k in range(min(10,d)):
                assert (len(marks)>=k+2)==(good and (k+1)*Q0<=d)
                trials += 1
    print(trials, "two-frequency checks of the joint criterion")
    f = model(Q(-9999,10000),8)
    gap = abs(sum(a*b for a,b in zip(parity(8),f)))
    assert gap < Q(999,1000)
    print("nearby off-target rate, gap %.9f" % float(gap))
    f = model(Q(-99999,100000),8)
    gap = abs(sum(a*b for a,b in zip(parity(8),f)))
    assert gap <= f[1] and f[2] <= 4*gap*(1-gap) and gap >= Q(999,1000)
    print("degree seven, gap %.9f, tick one %.9f, tick two %.9f" %
          (float(gap), float(f[1]), float(f[2])))
    for k in (1,2,3):
        f = model(Q(-2,5),6)
        result = max((abs(sum(a*f[i] for a,i in zip(circuit(z),z))),z)
                     for z in combinations(range(7),k+2))
        print("optimal degree",k,"gap",result[0],"nodes",result[1])


if __name__ == "__main__":
    check()
