"""R358. Exact signed-volume network calculations and the sharper cell test."""
from fractions import Fraction as F
from itertools import product
from reference import tail

S = ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))
T = F(1,27)


def det(m):
    a,b,c = m
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3])
               for i in range(3))


def corners():
    # At relative error 2/3, 6 times the symmetric part of the response
    # is the integer matrix 6I + N + transpose(N). Work at all corners.
    choices = list(product((-1,1),repeat=4))
    rows = [[sum(s[k]*e for s,e in zip(S,bits))//2 for k in range(3)]
            for bits in choices]
    counts = [0]*3
    equal = 0
    dets = []
    for n in product(rows,repeat=3):
        h = [[6*int(i==j)+n[i][j]+n[j][i] for j in range(3)] for i in range(3)]
        t = sum(h[i][i] for i in range(3))
        e = sum(h[i][i]*h[j][j]-h[i][j]**2 for i,j in ((0,1),(0,2),(1,2)))
        d = det(h)
        assert min(t,e,d) >= 0
        b = (18-t)**2-4*e
        if t>18:
            counts[0] += 1
        elif b<=0:
            counts[1] += 1
        else:
            assert b*b <= 64*18*d
            counts[2] += 1
            equal += int(b*b==64*18*d)
        # Extra check for the volume-only cutoff at 52/81.
        dets.append(det([[81*int(i==j)+26*n[i][j] for j in range(3)] for i in range(3)]))
    assert len(dets)==4096 and 27*min(dets)==81**3
    print('4096 corners. Three square-root tests:',counts,'last-test equalities',equal)
    print('Minimum determinant at relative error 52/81:',F(min(dets),81**3))


def assignment(links):
    """links are triples (source, reader, signed normalized volume)."""
    adj = {}
    for u,v,d in links:
        if abs(d)>1:
            return None
        left,right = (0,u),(1,v)
        adj.setdefault(left,[])
        adj.setdefault(right,[])
        if abs(d)>T:
            sign = 1 if d>0 else -1
            adj[left].append((right,sign))
            adj[right].append((left,sign))
    out = {}
    for root in adj:
        if root in out:
            continue
        out[root] = 1
        stack = [root]
        while stack:
            u = stack.pop()
            for v,sign in adj[u]:
                val = out[u]*sign
                if v not in out:
                    out[v] = val
                    stack.append(v)
                elif out[v] != val:
                    return None
    return out


def check_signs():
    pairs = list(product(range(2),repeat=2))
    n = ok = 0
    for scores in product((-1,-T,0,T,1),repeat=4):
        edges = [(i,j,d) for (i,j),d in zip(pairs,scores)]
        result = assignment(edges)
        possible = any(all(-T <= d*h[i]*h[2+j] <= 1 for i,j,d in edges)
                       for h in product((-1,1),repeat=4))
        assert possible == (result is not None)
        if possible:
            ok += 1
            assert all(-T<=d*result[0,i]*result[1,j]<=1 for i,j,d in edges)
        n += 1
    assert ok == 617 and n == 625
    assert assignment([(0,0,1),(0,0,-1)]) is None
    assert assignment([(0,0,-T),(0,0,1)]) is not None
    assert assignment([(0,0,F(1001,1000))]) is None
    print('625 square assignments. Allowed',ok,'excluded',n-ok,
          'plus parallel and out-of-range checks.')


def decision(rows):
    # Each row is the number matching its predeclared target sign out of 300.
    if len(rows) != 48 or not all(type(k) is int and 0 <= k <= 300 for k in rows):
        raise ValueError('Supply 48 integer counts from 0 through 300.')
    return all(208 <= k <= 264 for k in rows)


def trials():
    p0,p1 = F(7886,10000),F(7887,10000)
    drift = F(5,1000)
    delta = F(1924,10000)
    assert 3*(2*p0-1)**2 < 1 < 3*(2*p1-1)**2
    assert 27*delta**2 < 1
    # One event out of 48 must differ from the incompatible target.
    low,high = p1-delta+drift,p0+delta-drift
    false = max(tail(300,208,low),tail(300,36,1-high))
    miss = 48*(tail(300,93,1-p0+drift)+tail(300,265,p1+drift))
    assert false < F(6,10000) and miss < F(6401,10**6)
    assert decision([208,264]+[237]*46)
    assert not decision([207]+[237]*47)
    assert not decision([265]+[237]*47)
    print('Conditional on the model assumptions. 14400 trials, no discarded rows.')
    print(f'False exclusion upper bound {float(false):.10f}')
    print(f'Ideal target miss upper bound {float(miss):.10f}')


if __name__=='__main__':
    corners()
    check_signs()
    trials()
