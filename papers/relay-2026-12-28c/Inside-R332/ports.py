"""R332. Exact hidden capacities and attaining permutations. Standard library only."""
from itertools import permutations, product
from math import log2


def advance(f, moves, width):
    n = len(f)
    size = [0]*n
    for x,y in enumerate(f):
        size[y] += width[x]
    result = [1]*n
    for p in moves:
        for y,x in enumerate(p):
            result[x] = max(result[x],size[y])
    return result


def levels(f, moves, steps):
    n = len(f)
    assert moves and all(sorted(p) == list(range(n)) for p in moves)
    rows = [[1]*n]
    for _ in range(steps):
        rows.append(advance(f, moves, rows[-1]))
    return rows


def lift(f, moves, steps):
    rows = levels(f, moves, steps)
    n,h = len(f),max(rows[-1])
    used = [0]*n
    tick = {}
    low = [0]*n
    for high in rows[:-1]:
        for x,y in enumerate(f):
            for i in range(low[x],high[x]):
                tick[x,i] = y,used[y]
                used[y] += 1
        low = high
    assert max(used) <= h
    allstates = set(product(range(n),range(h)))
    avail = sorted(allstates-set(tick.values()))
    tick.update(zip(sorted(allstates-set(tick)),avail,strict=True))
    assert set(tick)==set(tick.values())==allstates
    now = {(x,0) for x in range(n)}
    for _ in range(steps):
        assert all(tick[x,i][0]==f[x] for x,i in now)
        now = {(p[tick[state][0]],tick[state][1]) for state in now for p in moves}
    return h,tick


def passive(f,T):
    n = len(f)
    leaf = set(range(n))-set(f)
    out = [0]*n
    for x in range(n):
        y = x
        for _ in range(T):
            if x in leaf:
                out[y] += 1
            y = f[y]
        out[y] += 1
    assert sum(out)==n+T*len(leaf)
    return out


def degree(f,moves):
    # None indicates exponential. Otherwise return the exact polynomial degree.
    n = len(f)
    rows = [set() for x in f]
    for p in moves:
        for y,x in enumerate(p):
            rows[x].add(tuple(z for z in range(n) if f[z]==y))
    reach = [{x}|{z for row in rows[x] for z in row} for x in range(n)]
    for k in range(n):
        for i in range(n):
            if k in reach[i]:
                reach[i] |= reach[k]
    comp = [frozenset(z for z in reach[x] if x in reach[z]) for x in range(n)]
    if any(len(C.intersection(row))>=2 for C in set(comp) for x in C for row in rows[x]):
        return None
    ans = {}
    def power(C):
        if C in ans:
            return ans[C]
        d = 0
        for x in C:
            for row in rows[x]:
                keep = int(bool(C.intersection(row)))
                for z in row:
                    if z not in C:
                        d = max(d,keep+power(comp[z]))
        ans[C] = d
        return d
    return max(map(power,comp))


def literal(f,moves,h,T):
    n = len(f)
    for tick in permutations(range(n*h)):
        now = {x*h for x in range(n)}
        for _ in range(T):
            if any(tick[s]//h!=f[s//h] for s in now):
                break
            now = {p[tick[s]//h]*h+tick[s]%h for p in moves for s in now}
        else:
            return True
    return False


def h2(p):
    return 0. if p==0 or p==1 else -p*log2(p)-(1-p)*log2(1-p)


def run():
    examples = [('passive reset',(0,0),[(0,1)]),
                ('disturbed reset',(0,0),[(0,1),(1,0)]),
                ('slow branch',(1,0,0),[(0,1,2),(2,1,0)]),
                ('quadratic',(0,0,2,2),[(0,1,2,3),(0,2,1,3)])]
    for label,f,moves in examples:
        row = levels(f,moves,10)
        print(label,'polynomial degree',degree(f,moves),'(None means exponential)')
        print(' '.join(map(str,map(max,row))))
    count = tries = 0
    for n in range(1,5):
        identity = tuple(range(n))
        for f in product(range(n),repeat=n):
            full = list(permutations(range(n)))
            m = max(f.count(i) for i in range(n))
            assert levels(f,full,5)[-1]==[m**5]*n
            assert levels(f,[identity],5)[-1]==passive(f,5)
            assert degree(f,[identity])==int(m>1)
            seen = False
            for perm in full:
                moves = [identity,perm]
                h,tick = lift(f,moves,3)
                if sum(x!=i for i,x in enumerate(perm))==2 and degree(f,moves) is None:
                    seen = True
                count += 1
                if n <= 3:
                    for cap in range(1,6//n+1):
                        ok = literal(f,moves,cap,3)
                        assert ok==(h<=cap)
                        tries += 1
            assert seen==(m>1)
    print('exact reachable-state checks',count,'direct small permutation feasibility tests',tries)
    T,eps = 24,.01
    print('binary reset horizon',T,'error',eps)
    print('lower bound on reservoir order in bits %.6f'%(T*(1-h2(eps))))
    print('passive slots',1+T,'active slots',2**T)


if __name__=='__main__':
    run()
