"""Combinatorial controls and exact boundary tests, Python standard library."""
from collections import defaultdict, deque
from fractions import Fraction as Q
from itertools import product


def connected_cases():
    cases = exact = 0
    for r in range(2,6):
        # In a path plus an extra edge, physical starts 0 and 1, port r-1.
        # Include all deterministic bit updates, even noninvertible ones, with
        # independent choices on each directed edge for small cases.
        edges = [(i,i+1) for i in range(r-1)]
        if r in (3,4):
            edges.append((r-1,0))
        edges += [(y,x) for x,y in edges]
        for tags in product(range(4),repeat=len(edges)):
            adj = [[] for _ in range(r)]
            for (x,y),tag in zip(edges,tags):
                adj[x].append((y,tag))
            def reaches(s):
                pairs = {(s,0)}
                wave = deque(pairs)
                while wave:
                    x,i = wave.popleft()
                    for y,tag in adj[x]:
                        new = (y,(tag>>i)&1)
                        if new not in pairs:
                            wave.append(new)
                            pairs.add(new)
                return pairs
            a,b = reaches(0), reaches(1)
            cases += 1
            ok = (r-1,1) not in a and (r-1,0) not in b
            if ok:
                exact += 1
                assert not a&b and len(a)==len(b)==r
                assert set(tags)<={1,2}
    print("Connected directed update tables",cases,"exact readers",exact)


def arrivals(L,cap,q,flaw=False):
    # Length-2 scaled weights for a=2, m=.5, one lane of depth 3.
    # (x, y>=1) core, (x, y<=0) receiver. The last coordinate is the register.
    start = (1,L-1,0)
    v = {start:1}
    for n in range(L+3):
        if not flaw:
            for x,y,b in v:
                assert b==(L-2-max(y-1,0))%q
        if n<L-1:
            assert all(y>0 for x,y,b in v)
        if n==L-1:
            w = {s:v[s] for s in v if s[1]<=0}
            assert w=={(L-1,0,(L-2)%q):4**(L-1),
                      (L-2,0,(L-2-int(flaw))%q):4**(L-2)}
        u=defaultdict(int)
        for (x,y,b),z in v.items():
            def add(i,j,weight,delta):
                u[i,j,(b+delta)%q] += z*weight
            if y<=0:
                if y>-2:
                    add(x,y-1,4,0)
                add(x,y+1,4,0)
                continue
            if x>1:
                add(x-1,y+1,4,-1)
            if y>1:
                add(x+1,y-1,4,1)
            if x in (1,2) and 3-x+y<=cap:
                add(3-x,y,1,0)
            if y in (1,2) and x+3-y<=cap:
                add(x,3-y,1,0 if flaw else 2*y-3)
            if y==1:
                add(x,0,4,0)
        v=u


def lane():
    # A strictly positive Rayleigh excess at energy 4 certifies a bound mode.
    for C in (12,36,48):
        v = [0]+[Q(7,10)**j for j in range(C-1)]
        m=Q(45,100)
        z = 2*(C-1)+4*sum((C-y)*v[y-1]*v[y] for y in range(2,C))
        z += 2*m*((C-2)*v[1]*v[2]+sum(a*a for a in v[1:C-1]))
        z -= 4*sum((C-y)*v[y]**2 for y in range(1,C))
        assert z>0
        print("Cap",C,"one-lane test, excess times 1000 rounded down",int(1000*z))
    assert Q(51,10)+Q(8,4)<8
    print("Two-lane symmetric tail edge bound 7.1 < 8")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    connected_cases()
    for L in (3,5,8,15,35,36):
        for q in (2,3,5,41):
            for flaw in (False,True):
                arrivals(L,48,q,flaw)
    print("48 direct transport checks, including uncounted size changes")
    lane()
