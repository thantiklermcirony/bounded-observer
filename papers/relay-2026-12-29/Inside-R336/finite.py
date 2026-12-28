"""R336. Exact finite walk pulses, sector trace bounds and area enclosures.

Run python -B finite.py with assertions enabled. Standard library only.
All arithmetic uses integers or fractions. No diagonalization or gap bound.
"""
from fractions import Fraction as F
from math import isqrt


def connected(n, edges):
    seen = {0}
    for _ in range(n):
        for i, j in edges:
            if i in seen or j in seen:
                seen.update((i, j))
    return len(seen) == n


def apparatus():
    """Unit incidence H, ordered as 9 vertices, 18 faces, 27 edges."""
    at = lambda i, j: (i % 3)*3 + (j % 3)
    faces = []
    for i in range(3):
        for j in range(3):
            a, b, c, d = at(i,j), at(i+1,j), at(i+1,j+1), at(i,j+1)
            faces.extend([(a,b,c), (a,c,d)])
    arcs = {}
    for f, face in enumerate(faces):
        for a, b in zip(face, face[1:]+face[:1]):
            assert a != b and (a,b) not in arcs
            arcs[a,b] = f
    edges = sorted((i,j) for i,j in arcs if i < j)
    dual = [(arcs[j,i], arcs[i,j]) for i,j in edges]
    assert len(edges) == len(dual) == 27 and len(arcs) == 54
    assert connected(9, edges) and connected(18, dual)
    H = [{} for _ in range(54)]
    ef = [[] for _ in faces]
    for e, ((i,j), (f,g)) in enumerate(zip(edges,dual)):
        for v, sign in ((i,-1), (j,1), (9+f,-1),(9+g,1)):
            H[v][27+e] = H[27+e][v] = sign
        ef[f].append(e)
        ef[g].append(e)
    assert [len(row) for row in H] == [6]*9+[3]*18+[4]*27
    assert all(len(set(row)) == 3 for row in ef)
    assert all(sum(H[v][e]*H[9+f].get(e,0) for e in H[v]) == 0
               for v in range(9) for f in range(18))
    return [tuple(r.items()) for r in H], edges, dual, ef


def diagonals(H, limit):
    """For each port return the even diagonal moments scaled by 8**(2*k)."""
    table = []
    for v in range(len(H)):
        prev = [int(i == v) for i in range(len(H))]
        now = [dict(row).get(v,0) for row in H]
        row = [1]
        for n in range(2,2*limit+1):
            nxt = [2*sum(s*now[j] for j,s in r) - 64*old
                   for r,old in zip(H,prev)]
            prev, now = now, nxt
            if n % 2 == 0:
                assert abs(now[v]) <= 8**n
                row.append(now[v])
        table.append(row)
    return table


def pulse(Q,N,s):
    """Norm squared of s coherent averages on each input port."""
    assert N >= 2 and s >= 1
    w = [1]
    for _ in range(s):
        out = [0]*(len(w)+N-1)
        for i,x in enumerate(w):
            for k in range(N):
                out[i+k] += x
        w = out
    d = len(w)-1
    assert sum(w) == N**s
    gamma = [(2 if k else 1)*sum(a*b for a,b in zip(w,w[k:])) for k in range(d+1)]
    assert sum(gamma) == N**(2*s)
    coeff = [(-1)**k*x*64**(d-k) for k,x in enumerate(gamma)]
    denom = N**(2*s)*64**d
    r = []
    for row in Q:
        assert len(row) > d
        r.append(F(sum(x*y for x,y in zip(row,coeff)),denom))
    assert min(r) >= 0 and max(r) <= 1
    return r


def root(x, upper=False):
    """Outward bracket with 20 decimal places on each radical."""
    assert x >= 0
    scale = 10**20
    a = isqrt(x.numerator*scale**2//x.denominator)
    assert a*a*x.denominator <= x.numerator*scale**2 < (a+1)**2*x.denominator
    return F(a+int(upper),scale)


def infer(r, edges, dual, ef, error=F(0)):
    # Sole zero-projector inputs: ranks of the three sector blocks.
    lo, hi, slack = [], [], []
    for section, dim in ((r[:9],1), (r[9:27],1), (r[27:],2)):
        y = [min(F(1), x+error) for x in section]
        delta = sum(y)-dim
        assert delta >= 0
        hi.extend(y)
        lo.extend(max(F(0),x-delta) for x in y)
        slack.append(delta)
    if min(lo) <= 0:
        return None
    # Each known incidence has one-step squared amplitude 1/64. Intersect
    # bounds from both endpoints. No equal-weight assumption between edges.
    def product(i,j):
        low = max(lo[i],lo[j])*(F(1,64)-error)
        high = min(hi[i],hi[j])*(F(1,64)+error)
        assert 0 < low <= high
        return low,high
    low, high = [], []
    for e, ((i,j),(f,g)) in enumerate(zip(edges,dual)):
        a,b = product(i,j)
        c,d = product(9+f,9+g)
        low.append(lo[27+e]*root(c/b))
        high.append(hi[27+e]*root(d/a,True))
    def area(x, y, upper):
        s = F(0)
        for i,j,k in ef:
            A = 2*(x[i]*x[j]+x[j]*x[k]+x[k]*x[i])
            B = y[i]**2+y[j]**2+y[k]**2
            s += root(max(F(0),A-B),upper)/4
        return s
    return area(low,high,False), area(high,low,True), slack


def display(x, upper=False, digits=12):
    scale = 10**digits
    z = -((-x*scale)//1) if upper else (x*scale)//1
    return str(z//scale) + '.' + str(z % scale).zfill(digits)


def report(Q, web, N, s, error=F(0)):
    r = pulse(Q,N,s)
    result = infer(r, *web, error)
    print(f'N={N} s={s} shifts={2*s*(N-1)} probability error={error}')
    if result is None:
        print('  undecided')
        return
    a,b,slack = result
    print('  excess upper bounds (vertex face edge):',
          ' '.join(display(x,True,16) for x in slack))
    print('  speed ratio in ['+display(a)+', '+display(b,True)+']')
    # The reference value enters only after constructing the interval.
    assert 0 < a < b and 6*a*a <= 1 <= 6*b*b
    print('  relative width <=',display((b-a)/a,True))
    return 100*(b-a) < a


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions to check the bounds.')
    H, *web = apparatus()
    Q = diagonals(H,6*(32-1))
    print('Unit triangular 3 x 3 torus. H/8, 54 inputs. All diagonal moments through 372.')
    # Exhaust every equal-window pair using <= 136 controlled walk steps.
    choices = [(N,s) for N in range(2,70) for s in range(1,1+68//(N-1))]
    passes = []
    for N,s in choices:
        test = infer(pulse(Q,N,s), *web)
        if test and 0 < test[0] and 100*(test[1]-test[0]) < test[0]:
            passes.append((N,s))
    assert passes == [(18,4)]
    print(len(choices),'equal-window pairs through 136 steps. Only (18,4) passes this width test.')
    for N,s in ((32,1),(8,6),(18,4),(16,6),(32,6)):
        ok = report(Q,web,N,s)
        if N >= 16 and s == 6:
            assert ok
    assert report(Q,web,18,4,F(1,10**6))
    assert report(Q,web,32,6,F(1,10**6))
    print('Six averages at N=16 and 32 enclose 1/sqrt(6) within 1% relative width.')
    print('(18,4) and (32,6) also pass with the stated absolute probability intervals.')
