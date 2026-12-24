"""Exact identities by fractions and certified enclosures by Arb (python-flint)."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, ceil, log
from flint import arb, arb_mat, ctx

ctx.prec = 200
R = [1672, 1648, 1656, 1632]
C = [2172, 2064, 2148, 2040]
X = R + C
branches = dict(R=R, C=C)
for x, y in combinations(X, 2):
    k = (625 + x) * (625 + y)
    assert isqrt(k)**2 != k
print("Eight distinct squarefree parts verified")

def p(x, t, h=0):
    o = arb(625+x).sqrt()/25
    z = o*h
    sinc = z.sin()/z if h else 1
    return arb(x)/(625+x) * (1 - (o*t).cos()*sinc)/2

def q(x):
    return arb(x)/(2*(1250+x))

def matrix(times, h=0, moments=False):
    rows = [[1]*len(times)] + [[p(x, t, h) for t in times] for x in X]
    if moments:
        rows.extend([times, [t*t for t in times]])
    return arb_mat(rows)

def norm(M):
    return max(sum(abs(v) for v in row).upper() for row in M.tolist())

def solve(B, U, V, moments=False):
    vals = [1] + [q(x) for x in branches[U]+branches[V]] + ([1, 2] if moments else [])
    w = (B*arb_mat([[v] for v in vals])).tolist()
    weights = [row[0] for row in w]
    assert sum(weights).contains(1)
    return weights

def show(key, w):
    print(key, " ".join(f"{float(v):.9f}" for v in w))

# Five atoms. Last time fixed. First four times then first four weights,
# both in millionths. Central values are exact rationals.
seeds = {
    'RR': (1303, [239891627,464131394,724587743,901569081,128676,108130,434620,97911]),
    'RC': (791, [158009685,537593973,591212396,717304561,289166,189351,192045,240231]),
    'CR': (1143, [161290795,327423634,706339953,1074866897,275560,110252,244056,230228]),
    'CC': (1241, [188833068,329468731,995912622,1232703398,113229,154164,381256,238754]),
}

def system(v,t5,U,V):
    w = v[4:]+[1-sum(v[4:])]
    assert all(y > arb(8)/100 for y in w)
    times = v[:4]+[t5]
    assert all(a<b for a,b in zip([0]+times,times))
    res, jac = [], []
    for x,z in zip(X, branches[U]+branches[V]):
        prob = [p(x,t) for t in times]
        res.append([sum(pi*wi for pi,wi in zip(prob,w))-q(z)])
        om = arb(625+x).sqrt()/25
        jac.append([arb(x)/(625+x)*om/2*(om*t).sin()*wi
                    for t,wi in zip(times[:4], w)] + [y-prob[-1] for y in prob[:4]])
    return arb_mat(res), arb_mat(jac)

eye = arb_mat([[int(i==j) for j in range(8)] for i in range(8)])
for (U,V),(t5,seed) in seeds.items():
    v = [arb(s)/10**6 for s in seed]
    res,J = system(v,t5,U,V)
    H = J.inv()
    r = arb(1)/1000
    _,Jbox = system([s+arb(0,r) for s in v], t5,U,V)
    shift = norm(H*res)
    lip = norm(eye-H*Jbox)
    assert shift+lip*r+norm(H)/100000 < r
    print(f"{U+V} five atoms, shift bound {float(shift):.3g}, Lipschitz bound {float(lip):.6f}")

T = [6,31,215,341,346,508,546,954,1147]
for h in (0, arb(1)/100):
    M = matrix(T, h)
    B = M.inv()
    cond = norm(M)*norm(B)
    assert cond < 51
    print(f"Nine centers, half-width {float(h):.2f}, infinity condition {float(cond):.6f}")
    radius = []
    for U, V in product(branches, repeat=2):
        w = solve(B, U, V)
        show(U+V, w)
        for v, row in zip(w, B.tolist()):
            scale = sum(abs(r) for r in row[1:])
            assert v > arb(16)/1000
            assert v > scale*28/10000
            radius.append(v/scale)
    print(f"Minimum box radius {float(min(radius)):.9f}")

short = [arb(j)/20 for j in [2,14,28,42,58,72,88,115,126,140,154]]
M = matrix(short, moments=True)
B = M.inv()
cond = norm(M)*norm(B)
def lower(M):
    return max(sum(abs(v) for v in row).lower() for row in M.tolist())

assert 2*10**12 < lower(M)*lower(B) and cond < 3*10**12
print(f"Short, both moments, infinity condition {float(cond):.8g}")
w = solve(B, 'R', 'C', True)
assert all(v > arb(3)/10000 for v in w)
show("RC", w)
for name, xs in branches.items():
    x = arb(xs[0])*25/4
    y = sum(v*p(x,t) for v,t in zip(w,short))
    assert y-q(x) > arb(38 if name=='R' else 57)/1000
    print(f"Changed coupling {name}, G: short {float(y):.9f}, exponential {float(q(x)):.9f}")

def strength(k, et, ex):
    return (528+(288-2*k*k)*et+864*ex, 1056+(288-9*k*k)*et+864*ex)

for k, et, ex, i, j in [(2,1,F(35,36),1,2), (4,F(10,7),F(227,252),0,3)]:
    s = strength(k,et,ex)
    assert s == (R[i], C[j])
    print(f"k={k}, factors {et} {ex}, strengths {int(s[0])} {int(s[1])}")
    for name, xs in branches.items():
        def y(x):
            return F(3,100)+F(9,10)*F(x,2*(1250+x))
        d = abs(y(xs[i])-y(xs[j]))
        n = ceil(3*log(200)/float(d)**2)
        assert arb(n)*d.numerator**2/d.denominator**2 > 3*arb(200).log()
        print(f"{name} separation {float(d):.9f}, sufficient trials per setting {n:,}")
print("All checks passed.")
