"""R99, two operational memory constructions. Python standard library.
Read the same Rudinger et al. data as R98 (DOI 10.5281/zenodo.5146074).
All certificate predicates use integer or rational arithmetic.
"""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json
import math
import runpy
import sys

if not __debug__:
    raise RuntimeError("Enable assertions.")
here = Path(__file__).resolve().parent
src = runpy.run_path(str(here.parent/'Earlier/R98/Hardware/check.py'))
F = src['F']
N = src['N']
D = 10**6
assert len(F) == 6 and N == 1024
assert F == ['', 'Gx', 'Gy', 'GxGx', 'GxGxGx', 'GyGyGy']
words = [[i+g+j for j in F] for g in ('Gi','Iz') for i in F]
assert len(set(sum(words, []))) == 72
tables = {t:[[Q(data[w],N) for w in row] for row in words]
          for t,data in src['load']().items()}
assert list(tables) == list(range(500,2021,40))
cert = json.loads((Path(sys.argv[1]) if len(sys.argv)>1 else
                   here/'qutrit.json').read_text(encoding='ascii'))
assert set(cert) == {str(t) for t in tables}
axes = range(3)
cols = range(6)
inner = (7,8,10,11)


def flag(col):
    m = sum(col[:6])/6
    v = [(col[i]-col[i+3])/2 for i in axes]
    h = sum(col[6:])/6
    d = (col[6]-col[9])/2
    assert 0<m<1 and sum(x*x for x in v) < min(m,1-m)**2
    assert 0<h-abs(d) and h+abs(d)<1
    return [m+x for x in v]+[m-x for x in v]+[h+d,h,h,h-d,h,h]


def positive(co):
    a,b,c,x,y,u,v,w,s = co
    # Upper triangle (x+iy, u+iv, w+is). Leading principal minors.
    assert a > 0 and a*b > x*x+y*y
    triple = (x*w-y*s)*u + (x*s+y*w)*v
    assert a*b*c+2*triple > a*(w*w+s*s)+b*(u*u+v*v)+c*(x*x+y*y)


def qutrit(co):
    assert len(co)==9 and all(type(v) is int for v in co)
    positive(co)
    positive([D-x for x in co[:3]]+[-x for x in co[3:]])
    a,b,c,x,y,u,v,w,s = co
    m = Q(a+b,2*D)
    p = Q(a+b+9*c-2*x+6*u-6*w,11*D)
    q = Q(a+25*b+4*c-10*x-4*u+20*w,30*D)
    h = (p+q)/2
    out = [Q(a,D),m+Q(x,D),m-Q(y,D),Q(b,D),m-Q(x,D),m+Q(y,D),
           p,h,h,q,h,h]
    # Compression to the flag architecture preserves the qutrit table.
    assert flag(out) == out
    return out


def evaluate(Y,H):
    sq = Q(0)
    proj = Q(0)
    peak = Q(0)
    for y,h in zip(zip(*Y),zip(*H)):
        assert all(0<x<1 for x in h)
        d = [x-z for x,z in zip(y,h)]
        sq += sum(x*x for x in d)
        peak = max(peak,max(map(abs,d)))
        proj += sum((d[i]-d[i+3])**2 for i in [0,1,2,6])/2
        proj += (sum(d[:6])-sum(d[6:]))**2/12
    return 4*N*sq, 4*N*proj, peak


def rms(errors):
    return math.sqrt(float(sum(v*v for v in errors)/len(errors)))


def expbound(u,upper):
    # Certify exp(-u)<upper using the positive Taylor series.
    assert u>0 and sum(u**i/math.factorial(i) for i in range(100))*upper > 1


print('39 separate fits, each with 72 final-zero frequencies')
print('F = 4096 ||error||_F^2, L = 4096 ||L error||_F^2, peak = max cell error')
print('ns       flag F    flag L  flag peak   qutrit F   qutrit L  qutrit peak')
rows = []
for t,Y in tables.items():
    H = list(zip(*(flag(col) for col in zip(*Y))))
    assert len(cert[str(t)]) == 6
    K = list(zip(*(qutrit(col) for col in cert[str(t)])))
    f,l,b = evaluate(Y,H)
    q,r,c = evaluate(Y,K)
    assert f < 48 and l==0 and b<Q(48,1000)
    assert q < 59 and r<14 and c<Q(5,100)
    row = f,l,b,q,r,c
    rows.append(row)
    print(f'{t:4} '+' '.join(f'{float(x):10.6f}' for x in row))
print('max  '+' '.join(f'{float(max(col)):10.6f}' for col in zip(*rows)))
print('Positivity, both complements, full and projected bounds verified.')
print('The two constructions use 6 linear coordinates and 4 or 3 Hilbert dimensions.')

# Hold out the four non-endpoint Iz rows. The midpoint restriction predicts
# these using only endpoint cells. No effects fitted above enter this test.
def gap(Y,j):
    return Y[6][j]-Y[9][j]


def miss(Y,i,j):
    return Y[i][j]-(Y[6][j]+Y[9][j])/2


n = len(tables)
gaps = {(i,j,k):sum(miss(Y,i,j)-miss(Y,i,k) for Y in tables.values())/n
        for i in inner for k,j in combinations(cols,2)}
key = max(gaps, key=lambda key:abs(gaps[key]))
gain = gaps[key]
assert key==(11,3,0) and gain==Q(2103,79872)
u = 2*n*N*gain**2/3
expbound(u,Q(116,10**8)/(2*len(gaps)))
err = [miss(Y,i,j) for Y in tables.values() for i in inner for j in cols]
print(f'\nHeld-out midpoint rule. {len(err)} cells RMS = {rms(err):.8f}.')
print(f'Max mean difference = {float(gain):.8f} at {key}, YYY with XX minus empty.')
print(f'Hoeffding upper bound over {len(gaps)} contrasts = {120*math.exp(-float(u)):.4g}.')
print('This pooled test assumes independent shots also across delays.')

# Tilted measurement. Calibrate two slopes using the first four delays
# and the empty suffix only. At new delays observe each pair of endpoints.
train = list(tables.values())[:4]
test = list(tables.values())[4:]
den = sum(gap(Y,0)**2 for Y in train)
a,b = [sum(gap(Y,0)*(Y[i][0]-Y[i+3][0]) for Y in train)/(2*den)
       for i in (7,8)]
slopes = {7:a,8:b,10:-a,11:-b}
nz = Q(999,1000)
assert nz**2*(1+4*a*a+4*b*b) <= 1
for Y in tables.values():
    for j in cols:
        m = (Y[6][j]+Y[9][j])/2
        assert abs(gap(Y,j))/(2*nz) <= min(m,1-m)
raw,tilt = [],[]
for i in inner:
    v = [miss(Y,i,j) for Y in test for j in cols]
    w = [miss(Y,i,j)-slopes[i]*gap(Y,j) for Y in test for j in cols]
    raw.extend(v)
    tilt.extend(w)
    print(f'{F[i-6]:7} {float(slopes[i]):+.7f}  RMS {rms(v):.8f} -> {rms(w):.8f}')
print(f'{len(tilt)} held cells at 35 delays. RMS {rms(raw):.8f} -> {rms(tilt):.8f}')
assert sum(v*v for v in tilt)<sum(v*v for v in raw)
assert sum(v*v for v in tilt[:420])>sum(v*v for v in raw[:420])
print('First two held prefixes worsen. This is an exploratory repair.')

# Fixed preparations with a mild asymmetry.
beta = [[Q(v,1000) for v in row] for row in
        ((5,0,-5),(0,-10,-10),(-5,10,10))]
c = Q(989,1000)
# Recover the offsets by least squares on pooled Gi pair means.
# B is 3 x 6, M is 3 x 6. Verify the nearest .005 via exact elimination.
B = [[sum((Y[i][j]-Y[i+3][j])/2 for Y in tables.values())/n for j in cols] for i in axes]
M = [[sum((Y[i][j]+Y[i+3][j])/2-sum(Y[k][j] for k in cols)/6
          for Y in tables.values())/n for j in cols] for i in axes]
Z = [[sum(x*y for x,y in zip(u,v)) for v in B+M] for u in B]
for i in axes:
    pivot = Z[i][i]
    assert pivot
    Z[i] = [x/pivot for x in Z[i]]
    for j in axes:
        if i!=j:
            Z[j] = [x-Z[j][i]*y for x,y in zip(Z[j],Z[i])]
assert all(abs(Z[k][3+i]-beta[i][k])<Q(1,400) for i in axes for k in axes)
vectors = [[beta[i%3][k]+(1 if i<3 else -1)*c*(k==i%3)
            for k in axes] for i in cols]
assert all(sum(x*x for x in v)<=1 for v in vectors)


def adjust(H):
    h = [list(row) for row in H]
    for j in cols:
        m = (H[6][j]+H[9][j])/2
        g = nz*gap(H,j)
        f = sum(H[i][j] for i in cols)/6
        B = [(H[i][j]-H[i+3][j])/2 for i in axes]
        for i,v in enumerate(vectors):
            h[i][j] = f+sum(x*y for x,y in zip(v,B))
            h[i+6][j] = m+g*(v[0]/2+a*v[1]+b*v[2])
    return h


def gi(x,j,k,i):
    return (x[j][i]+x[j+3][i]-x[k][i]-x[k+3][i])/2


pairs = {(j,k,i):sum(gi(Y,j,k,i) for Y in tables.values())/n
         for j,k in combinations(axes,2) for i in cols}
worst = max(map(abs,pairs.values()))
assert worst>Q(11,1000)
expbound(2*n*N*worst**2,Q(48,100000)/36)
expbound(2*n*N*Q(11,1000)**2,Q(23,10000)/36)
expbound(2*n*N*Q(20,1000)**2/3,Q(29,10000)/120)
print(f'\nPooled Gi pair contrast {float(worst):.8f}, risk bound {36*math.exp(-2*n*N*float(worst)**2):.5g}')
print('Retrospectively adjusted models, maxima over all delays and pooled contrasts')
print('model      full F    projected L   cell peak    pooled Iz   pooled Gi')
for label in ['flag','qutrit']:
    A = {}
    fits = []
    for t,Y in tables.items():
        H = (list(zip(*(flag(col) for col in zip(*Y)))) if label=='flag' else
             list(zip(*(qutrit(col) for col in cert[str(t)]))))
        A[t] = adjust(H)
        fits.append(evaluate(Y,A[t]))
    m = max(abs(gaps[i,j,k]-sum(miss(h,i,j)-miss(h,i,k) for h in A.values())/n)
            for i,j,k in gaps)
    g = max(abs(pairs[j,k,i]-sum(gi(h,j,k,i) for h in A.values())/n)
            for j,k,i in pairs)
    f,l,pk = map(max,zip(*fits))
    assert f<51 and l<21 and pk<Q(51,1000)
    assert m<Q(20,1000) and g<Q(11,1000)
    print(f'{label:7} '+' '.join(f'{float(x):11.7f}' for x in (f,l,pk,m,g)))
print('Four- and three-level witnesses pass both pooled bands. No unique device inferred.')

# Fresh four-label challenge. No tag observations appear in this file.
y = tables[500]
print('\nHistorical 500 ns empty-suffix differences (Gi and Iz)')
print(float(y[0][0]-y[3][0]),float(y[6][0]-y[9][0]))
# Spectral bound 3+sqrt(5), with a rational upper enclosure.
# Eight sample proportions appear with coefficients of absolute value 1.
upper = Q(52361,10000)
cut = Q(558,100)
assert (upper-3)**2>5
assert cut==2*Q(89,100)+4*Q(95,100)
x = N*(cut-upper)**2/4
expbound(x,Q(8,10**14))
print(f'Prospective qutrit false-rejection bound < {math.exp(-float(x)):.3g} (rounded)')
for label in ('flag','qutrit'):
    H = (list(zip(*(flag(col) for col in zip(*y)))) if label=='flag' else
         list(zip(*(qutrit(col) for col in cert['500']))))
    J = adjust(H)
    endpoint_sum = J[0][0]-J[3][0]+gap(J,0)
    assert endpoint_sum>Q(18,10)
    print(f'{label} marginals in perfect-tag flag model. Expected score {float(4+endpoint_sum):.8f}')
    if label=='qutrit':
        assert (upper-endpoint_sum)/4<Q(859,1000)
print('The fresh tag test has not been conducted.')
