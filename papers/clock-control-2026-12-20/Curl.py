"""Exact staggered curls, walk response and axial tests. See Curl.md.

Run python -B Curl.py beside Quiet.py. All kernels are finite integer
arrays on the unwrapped grid. Fractions are used for the final readings.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import factorial

import Quiet as q
from Order import c


axes = (1, 2, 3)
ports = q.types
copies = tuple(product(axes, repeat=2))
zero = q.O
L = {zero: 6, **{d: -1 for d in q.dirs if d != zero}}


def twice_curl(J):
    """Return 2 C = curl J + (curl J)^t, using all nine ordered copies."""
    out = defaultdict(int)
    for (x, b, j), v in J.items():
        # Expand a mixed component of the input into both ordered entries.
        for r, s in {(b, j), (j, b)}:
            for a, i, t in [(1, 2, 3), (2, 3, 1), (3, 1, 2)]:
                if r == t:
                    axis, sign = i, 1
                elif r == i:
                    axis, sign = t, -1
                else:
                    continue
                # d_i samples at +e_i minus -e_i. A point impulse lands
                # at -e_i with coefficient +1 and at +e_i with -1.
                for step in (-1, 1):
                    y = c.add(x, axis, -step)
                    out[y, a, s] += v*sign*step
                    out[y, s, a] += v*sign*step

    # Check TT and register the curl at its complementary parity.
    div, tr = defaultdict(int), defaultdict(int)
    col = {}
    for (y, a, b), v in q.clean(out).items():
        assert v == out[y, b, a]
        parity = tuple(1-j for j in c.parity(a, b)[1:])
        assert y[0] == 0 and tuple(j % 2 for j in y[1:]) == parity
        cell = tuple(j//2 for j in y[1:])
        col[(a, b), cell] = v
        if a == b:
            tr[y] += v
        for step in (-1, 1):
            div[c.add(y, a, -step), b] += v*step
    assert not q.clean(div) and not q.clean(tr)
    return col


def test_nulls(H):
    # Apply a finite linear combination to the translated columns of 2 C.
    def drive(f):
        out = defaultdict(int)
        for (slot, x), coeff in f.items():
            for (copy, y), v in H[slot].items():
                out[copy, q.plus(x, y)] += v*coeff
        return q.clean(out)

    assert not drive({((i, i), zero): 1 for i in axes})
    for component in axes:
        # Symmetrized gradient of one vector component at its half-cell.
        site = c.add(c.zero, component, 1)
        f = defaultdict(int)
        for a, b in ports:
            for i, j in ((a, b), (b, a)):
                if j == component:
                    for step in (-1, 1):
                        y = c.add(site, i, -step)
                        assert tuple(t % 2 for t in y) == c.parity(a, b)
                        f[(a, b), tuple(t//2 for t in y[1:])] += step
        assert q.clean(f) and not drive(f)
    print("All six curl columns are symmetric, transverse and traceless.")
    print("Complementary parities, three elementary gradients and local trace checked.")


def lap(col):
    # Columns indexed by output port and cell.
    out = defaultdict(int)
    for (b, x), v in col.items():
        for step, w in L.items():
            out[b, q.plus(x, step)] += v*w
    return q.clean(out)


def gram(H, N2):
    # A detector translated by r has tensor H_b(y-r) at output location y.
    # Thus all translates are included by collecting every difference y-x.
    left = defaultdict(list)
    for b in ports:
        for (copy, x), w in H[b].items():
            left[copy].append((b, x, w))
    assert set(left) == set(copies)
    G = {}
    for a in ports:
        col = defaultdict(int)
        for (copy, y), v in H[a].items():
            for b, x, w in left[copy]:
                col[b, q.minus(y, x)] += v*w
        G[a] = q.clean(col)
        # G = (2 C)* (2 C). Quiet.numerator stores N2 = 2 N.
        assert G[a] == {k: 2*v for k, v in lap(N2[a]).items()}
    print("C* C = L N on all 36 port pairs, including every translate.")
    return G


def scalar_walk(ticks):
    # One copy implements L P_(n-1)/4. The copy name is immaterial.
    label = (1, 1)
    real, imag = q.prepare({label: {(label, d): 2*w for d, w in L.items()}}, label)
    W = defaultdict(list)
    for (a, x, j), v in imag.items():
        W[a, j].append((label, x, v))
    assert not q.observe(real, imag, W)
    prev, now = {}, {(label, d): v for d, v in L.items()}
    for n in range(1, ticks+1):
        real, imag = q.evolve(real), q.evolve(imag)
        observed = q.observe(real, imag, W)
        # Quiet stores the imaginary amplitude in units of 1/32 and
        # evolves 4^n times the amplitude. The slope is observed/(16*4^n).
        assert observed == {k: 16*v for k, v in now.items()}
        yield n, {x: v//16 for (a, x), v in observed.items()}
        prev, now = now, q.advance(prev, now)


def apply_scalar(col, kernel):
    out = defaultdict(int)
    for (b, (i, j, k)), v in col.items():
        for (x, y, z), w in kernel.items():
            out[b, (i+x, j+y, k+z)] += v*w
    return q.clean(out)


def compare(G, N2, ticks):
    # Nine independent copies give scalar kernel times identity on ordered
    # components. Translation commutes with C. Compute C* (walk) C by
    # convolving the actual scalar walk readings with the direct Gram map.
    prev = {a: {} for a in ports}
    now = {a: lap(lap(N2[a])) for a in ports}
    first = {}
    count = 0
    for n, kernel in scalar_walk(ticks):
        for a in ports:
            got = apply_scalar(G[a], kernel)
            # got scales the response by 4*4^n. now uses 2*4^n.
            assert got == {k: 2*v for k, v in now[a].items()}, (a, n)
            count += len(got)
            if n == 1:
                first[a] = got
            prev[a], now[a] = now[a], q.advance(prev[a], now[a])
    print("Nine scalar copies. Walk slopes equal P_(n-1) L^2 N / 4 through tick", ticks)
    print("Nonzero input, output, position and tick entries:", count)
    return first


def axis(col, slot, axis):
    out = defaultdict(int)
    for (b, x), v in col.items():
        if b == slot:
            out[x[axis]] += v
    return q.clean(out)


def cosine(row, m):
    # cos(kappa) = 1-m/2. Rows are real even Laurent polynomials.
    assert all(row[-j] == v for j, v in row.items())
    table = [Q(1), 1-m/2]
    for t in range(2, max(row)+1):
        table.append((2-m)*table[-1]-table[-2])
    return sum(v*table[abs(j)] for j, v in row.items())


def axial(N2, G, first):
    # N/4, C* C/4 and C* L C/4 at tick one, from full 3D stencils.
    # Both 11 along axis two and the mixed 23 along axis one.
    for a, i, c0 in [((1, 1), 1, Q(1, 8)), ((2, 3), 0, Q(1, 2))]:
        for p, table, divisor in [(2, N2, 8), (3, G, 16), (4, first, 16)]:
            row = axis(table[a], a, i)
            assert all(not sum(v*j**k for j, v in row.items()) for k in range(2*p))
            lead = Q((-1)**p*sum(v*j**(2*p) for j, v in row.items()),
                     divisor*factorial(2*p))
            assert lead == c0
            m1, m2 = Q(1, 16), Q(1, 4)
            s1, s2 = (cosine(row, m)/divisor for m in (m1, m2))
            assert s1 == c0*m1**p and s2 == c0*m2**p and s2/s1 == 4**p
            print("Port %d%d axis %d, order %d. At m=1/16 and 1/4:" %
                  (*a, i+1, 2*p), s1, s2, "ratio", s2/s1)



def pulse_check():
    # Exact comparisons with the free commutator at all integer lags.
    # U_n = sin(n theta)/sin(theta), including negative lags.
    trials=0
    double=0
    tables=[]
    for m in (Q(1,16),Q(1,4),Q(1),Q(4),Q(8),Q(12)):
        u={0:Q(0),1:Q(1),-1:Q(-1)}
        for n in range(1,16):
            u[n+1]=2*(1-m/8)*u[n]-u[n-1]
            u[-n-1]=-u[n+1]
        assert all(u[n+1]-2*u[n]+u[n-1]==-m*u[n]/4 for n in range(-15,16))
        tables.append((m,u))
    for s in product((-1,0,1),repeat=6):
        if not any(s):
            continue
        # Synthetic division by (1-z)^2 from low to high degrees.
        h=[]
        for j,w in enumerate(s):
            h.append(w+(2*h[-1] if j>=1 else 0)-(h[-2] if j>=2 else 0))
        accepted=sum(s)==0 and sum(j*w for j,w in enumerate(s))==0
        assert accepted==(h[-2:]==[0,0])
        trials+=1
        if accepted:
            double+=1
            for m,u in tables:
                def matched(w,n):
                    return sum(a*b*u[n+i-j] for i,a in enumerate(w) for j,b in enumerate(w))
                for n in range(12):
                    assert matched(s,n)==m*m*matched(h[:-2],n)/16
    print('Nonzero six-tick ternary lists:',trials,'double zero:',double)
    print('Matched residual-filter identities:',double*len(tables)*12)
    for p in (2,3,4):
        assert Q(4**p,8)/Q(1,8)==4**p
    print('Sampled m=1 and 4, unfiltered spatial numerator ratios: 16, 64, 256.')


def correlated_control():
    from Witness import Band
    # Second temporal difference in the 11 axial sector. The period is 12.
    V=Band(0)
    K=Band(0)
    C=Band(0)
    errors=Q(3)  # one covariance and twice the variance
    root3=Band(3).root()
    modes=[2-root3,Band(1),Band(2),Band(3),2+root3,Band(4)]
    print('j    r    a    b    predicted variance')
    for j,(m,r) in enumerate(zip(modes,(5,4,6,5,5,4)),1):
        ct=1-m/8
        st=(1-ct*ct).root()
        # Use the cosine recurrence so the endpoint c=-1/2 is exact.
        old,c=Band(1),ct
        prev_t,t=Band(0),st
        for _ in range(1,r):
            old,c=c,2*ct*c-old
            prev_t,t=t,2*ct*t-prev_t
        assert c.norm_upper()<=Q(1,2)
        sign=1 if t.lo>0 else -1
        d=sign*t*t*t
        a=sign*(1-2*c*c)/d
        b=sign*c/(2*d)
        v=m*m/(16*st)*(m*m/16)
        # Recompute derivatives independently using the recurrence.
        prev,now=Band(0),m*m*m*m/128
        for n in range(1,2*r+1):
            if n==r:
                first=now
            if n==2*r:
                second=now
            prev,now=now,2*ct*now-prev
        k=a*first+b*second
        assert (k-2*v).encloses(0) and (k-2*v).norm_upper()<Q(1,10**24)
        factor=Q(2 if j<6 else 1,12)
        V+=factor*v
        K+=factor*k
        C+=factor*(-1)**j*v
        errors+=factor*(a.norm_upper()+b.norm_upper())
        print(j,r,a.bracket(8),b.bracket(8),v.bracket(9))
    assert C.lo>Q(384,10**7) and C.hi<Q(385,10**7)
    assert (2*V-K).encloses(0) and errors<Q(9,2)
    assert C.lo>2*errors*Q(4,10**6)
    print('Mean idle variance',V.bracket(14),'mean opposite covariance',C.bracket(14))
    print('Error multiplier < 4.5. A simultaneous error of 0.000004 survives an adverse shift.')


def same_sensor():
    from Witness import Band
    L=48
    q=48
    n=120
    # 2 cos(pi/24) by two halvings from 2 cos(pi/6).
    m=2-(2+(2+Band(3).root()).root()).root()
    c=1-m/8
    t=(1-c*c).root()
    # The list 1,-2,1 at both ends and the free 11 numerator m^2/8.
    sine,cosine=Band(0),Band(1)
    pulses={}
    for i in range(1,n+q):
        sine,cosine=sine*c+cosine*t,cosine*c-sine*t
        if i==q:
            step=2-2*cosine
        if i==n:
            first=m*m*m*sine/(32*t)
        if abs(n-i)<q:
            a=(m*m*m*m*sine/(128*t))
            # Outward decimal rounding limits integer sizes in the final sum.
            scale=10**20
            pulses[i]=Band(Q((a.lo*scale)//1,scale),Q(-((-a.hi*scale)//1),scale))
    comb=sum((q-abs(n-i))*a for i,a in pulses.items())
    direct=step*first
    assert len(pulses)==95 and sum(q-abs(n-i) for i in pulses)==q**2
    assert (comb-direct).encloses(0) and (comb-direct).norm_upper()<Q(1,10**15)
    residual=m*m*m*m/2+2*m*m*(m-m*m/4)/5
    limit=8*Q(49,100)*residual
    assert comb.lo>Q(9578,10**9) and limit.hi<Q(7989,10**9)
    print('Side',L,'double difference, 95 lags from',min(pulses),'through',max(pulses))
    print('Matched triangle',comb.bracket(14),'upper bound under assumptions',limit.bracket(14))
    assert comb.lo-limit.hi>2*q*q*Q(3,10**10)
    print('Slope error 3e-10 survives adverse shift given the exact idle conditions.')

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    H = {a: twice_curl(q.profile(a)) for a in ports}
    test_nulls(H)
    N2 = q.numerator()
    G = gram(H, N2)
    first = compare(G, N2, 8)
    axial(N2, G, first)
    pulse_check()
    correlated_control()
    same_sensor()
