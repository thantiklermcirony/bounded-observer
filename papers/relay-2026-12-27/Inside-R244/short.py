"""R244. Integer-power dimension witnesses. Standard library only.
Proof decisions use exact fractions and upper square roots. The complex
matrix examples at the end are separate numerical diagnostics.
"""
from fractions import Fraction as F
from itertools import combinations
import cmath
import csv
import math
import random
import sys

R = F(9, 10)
BAR = F(99803, 100000)
SPARSE = F(1999999, 2000000)
SIX = set(range(1, 7))
THREE = {1, 4, 6}


def upper_root(x):
    if x < 0:
        raise ValueError("Negative radicand")
    den = 10**16
    q = math.isqrt(x.numerator * den**2 // x.denominator)
    if q*q*x.denominator < x.numerator*den**2:
        q += 1
    return F(q, den)


def minors(size, t, r, lower, penalty=None):
    """Leading determinants of cI - M M^T + penalty, M = I+tS."""
    penalty = penalty or {}
    c = (r+t*lower)**2 - sum(x*(1-y**2) for x, y in penalty.values())
    ds = [F(1), c-1+penalty.get(1, (0, 0))[0]]
    for k in range(2, size+1):
        ds.append((c-1-t*t+penalty.get(k, (0, 0))[0])*ds[-1]-t*t*ds[-2])
    return ds


def positive(size, t, r, lower, penalty=None):
    return lower >= 0 and r >= 0 and min(minors(size, t, r, lower, penalty)) > 0


def bounds(data):
    """Keys are measured nonzero powers. Power zero is the identity."""
    if not data.keys() <= SIX or not all(-1 <= x <= 1 for x in data.values()):
        raise ValueError("Expect bounds in [-1,1] at distinct powers in 1..6.")
    vals = dict(data)
    vals[0] = F(1)
    ans = {}
    if data.keys() == SIX:
        ans["six"] = min((vals[i]+vals[6-i])/2 for i in range(4))
    e = {k: upper_root(2*(1-v)) for k, v in vals.items()}
    delta = {}
    for k, l in combinations(sorted(vals), 2):
        h = l-k
        delta[h] = min(delta.get(h, F(2)), e[k]+e[l])
    if delta.keys() == SIX:
        # Weighted AM-GM on cyclic coefficient pairs. Unit weights always
        # give the simple maximum moment bound. A second choice sharpens
        # the two residues with asymmetric error budgets.
        caps = []
        for h in sorted(SIX):
            cap = max(delta[h], delta[7-h])
            if h in (3,4):
                u = [80,52,57,100,57,52,80]
                cap = min(cap, max(sum(delta[abs(j-i)]*u[j] for j in
                    ((i+h)%7,(i-h)%7))/(2*u[i]) for i in range(7)))
            caps.append(cap)
        variance = sum(x*x for x in caps)/4
        ans["differences"] = max(F(0), 1-upper_root(variance))
    return ans


def decision(data, r):
    if not 0 <= r <= 1:
        raise ValueError("Bad visibility lower bound")
    scores = bounds(data)
    return scores, any(positive(6, 8, r, score) for score in scores.values())


def read_table(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    if not rows or rows[0] != ["n", "aligned_lower", "visibility_lower"] or len(rows) < 2:
        raise ValueError("Need n,aligned_lower,visibility_lower and readings")
    r = F(rows[1][2])
    data = {}
    for i, (n, val, vis) in enumerate(rows[1:]):
        k = int(n)
        if k in data or (i and vis):
            raise ValueError("Use each nonzero power once, and visibility on first row only.")
        data[k] = F(val)
    print_decision(data, r)


def print_decision(data, r):
    scores, passed = decision(data, r)
    print("Observed powers:", sorted(data), "visibility lower bound", r)
    print("Certified score bounds:", {key: str(v) for key, v in scores.items()})
    print("Exclude dimensions 1 to 6 under the model." if passed else "Inconclusive.")


def exact():
    print("Strict positivity by rational leading principal minors.")
    for D, t, l, P, tau in [(6, 8, BAR, [], 0), (7, 12, F(9991, 10000), [7], 66),
                            (9, 13, F(9995, 10000), [2, 8], 96)]:
        d = minors(D, t, R, l, {site: (tau, l) for site in P})
        assert min(d)>0
        print("D=%d L=%s pivots"%(D,l), " ".join("%.8f"%float(y/x) for x,y in zip(d,d[1:])))
    u = [80,52,57,100,57,52,80]
    for i in range(7):
        assert sum((2 if abs(j-i)==3 else 1)*u[j] for j in
                   ((i+3)%7,(i-3)%7)) <= 2*F(13,8)*u[i]
    assert (5+F(13,8)**2)*(1-SPARSE) < (1-BAR)**2
    assert SIX == {j-i for i,j in combinations(sorted({0}|THREE), 2)}
    six = {k: BAR for k in SIX}
    sparse = {k: SPARSE for k in THREE}
    assert decision(six,R)[1] and decision(sparse,R)[1]
    assert decision({**six, 6:2*BAR-1},R)[1]
    assert decision({k:F(1) for k in range(1,6)},R) == ({},False)
    control = {k:F(997,1000) for k in SIX}
    assert not decision(control,R)[1]
    for data in (six, sparse, control):
        print_decision(data, R)
    for eps, trials, exponent, count in [(1-BAR,7107,7,6),(1-SPARSE,24000000,6,3)]:
        assert trials*eps/2 >= exponent
        assert sum(F(exponent**j,math.factorial(j)) for j in range(16)) > 100*count
        print("All-plus design per power, %d returns: %d trials."%(count,trials))


z = cmath.exp(2j*math.pi/7)
def ip(x,y):
    return sum(a.conjugate()*b for a,b in zip(x,y))


def n2(x):
    return ip(x,x).real


def close(x,y):
    assert abs(x-y)<2e-10, (x,y)


def spectral_tests():
    # Purified states (d x d, in row-major order). X X* is the state.
    rng = random.Random(24407)
    count = 0
    for d in range(1,7):
        for case in range(20):
            ev = [cmath.exp(2j*math.pi*rng.random()) for _ in range(d)]
            if case<4:
                ev = [z**j for j in range(d)]
            elif case<10:
                ev = [cmath.exp(1j*(.75+case*1e-8*j)) for j in range(d)]
            elif case<13:
                ev[0] = ev[-1]
            def random_vec(n):
                x=[complex(rng.gauss(0,1),rng.gauss(0,1)) for _ in range(n)]
                scale=math.sqrt(n2(x))
                return [v/scale for v in x]
            reflection = random_vec(d)
            def step(x):
                if case<4:
                    return x[-d:]+x[:-d]
                out = list(x)
                for j in range(d):
                    s = 2*ip(reflection,x[j::d])
                    for i in range(d):
                        out[i*d+j] -= s*reflection[i]
                return out
            def drive(x,k):
                return [v*ev[i//d]**k for i,v in enumerate(x)]
            X=random_vec(d*d)
            if case==0 and d>1:
                X=[math.sqrt(2/d)*math.sin(math.pi*(i//d+1)/d)
                   if i%d==0 else 0. for i in range(d*d)]
            Y=step(X)
            coeff = [1]
            for lam in ev+[ev[0]]*(6-d):
                coeff=[u-lam*v for u,v in zip([0]+coeff,coeff+[0])]
            b=n2(coeff)
            weights = [abs(v)**2/b for v in coeff]
            for i in range(7):
                close(weights[i],weights[6-i])
            def filters(X):
                base=[drive(X,k) for k in range(7)]
                return [[sum(coeff[k]*z**(k*j)*col[k] for k in range(7))
                        /math.sqrt(7*b) for col in zip(*base)] for j in range(7)]
            A,B=filters(X),filters(Y)
            p,q=list(map(n2,A)),list(map(n2,B))
            close(p[0]+q[0],0)
            close(sum(p),1)
            close(sum(q),1)
            vis=abs(ip(X,Y))
            close(sum(ip(a,b) for a,b in zip(A,B)),ip(X,Y))
            C=[(z**(-k)*ip(step(drive(X,k)),drive(Y,k))).real for k in range(7)]
            L=sum(v*w for v,w in zip(C,weights))
            close(L,sum(ip(step(A[(j+1)%7]),B[j]).real for j in range(7)))
            e = {k:math.sqrt(max(0,2*(1-C[k]))) if k else 0 for k in THREE|{0}}
            gamma={v-u:e[u]+e[v] for u,v in combinations(sorted(e),2)}
            tv=sum(abs(q[j]-p[(j+1)%7]) for j in range(7))/2
            bound=math.sqrt(1/4*sum(max(gamma[h],gamma[7-h])**2 for h in SIX))
            overlap=sum(math.sqrt(q[j]*p[(j+1)%7]) for j in range(7))
            assert overlap+2e-10 >= max(1-tv,L)
            assert tv<=bound+2e-10
            assert vis+8*overlap<8.88424+2e-10
            if case==0 and d>1:
                close(L,1)
                close(vis,math.cos(math.pi/d))
            count+=1
    print(count,"mixed, pure, repeated and off-grid spectrum tests passed.")


def fakes():
    # U diagonal. T is diagonal on the measured orbit vectors and
    # identity on their orthogonal complement. V*=D T.
    def test(ev, powers):
        d=len(ev)
        x=[1/math.sqrt(d)]*d
        def drive(v,k):
            return [u**k*t for u,t in zip(ev,v)]
        vecs={k:drive(x,k) for k in [0]+list(powers)}
        for i,a in vecs.items():
            for j,b in vecs.items():
                close(ip(a,b),int(i==j))
        D=[complex(.9,(-1)**i*math.sqrt(.19)) for i in range(d)]
        def step(v):
            out=list(v)
            for k,w in vecs.items():
                h=(z**(-k)-1)*ip(w,v)
                out=[a+h*b for a,b in zip(out,w)]
            return [a*b for a,b in zip(D,out)]
        y=step(x)
        close(ip(x,y),.9)
        for k in powers:
            close(ip(step(drive(x,k)),drive(y,k)),z**k)
        return lambda k: (z**(-k)*ip(step(drive(x,k)),drive(y,k))).real
    count=0
    for a,b in combinations([i for i in range(-12,13) if i],2):
        g=[abs(a),abs(b),abs(a-b)]
        twos=[n&-n for n in g]
        t=min(twos)
        assert twos.count(t)==2
        u=g[twos.index(max(twos))]
        test([cmath.exp(1j*math.pi*(i/t+j/u)) for i in (0,1) for j in (0,1)],[a,b])
        count+=1
    score=test([cmath.exp(2j*math.pi*i/6) for i in range(6)],range(1,6))
    close(score(6),math.cos(2*math.pi/7))
    print(count,"two-power schedules reproduced in dimension four at visibility 0.90.")
    print("Six-dimensional rival matches powers 1 to 5. Sixth aligned return %.8f."%score(6))


if __name__=="__main__":
    if len(sys.argv)==1:
        exact()
        spectral_tests()
        fakes()
    elif len(sys.argv)==2:
        read_table(sys.argv[1])
    else:
        raise SystemExit("Pass one CSV file or no arguments.")

