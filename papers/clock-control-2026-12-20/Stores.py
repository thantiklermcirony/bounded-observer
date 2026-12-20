"""Autonomous local tick for Stores.md. Run beside Tides.py using Python 3."""
from fractions import Fraction as Q
from itertools import product
from collections import defaultdict
from Tides import tidal, div

tau = Q(1, 2)
dt, v = tau/4, Q(1, 2)
d, eps = v*dt, Q(1, 480)
N, M = 90, 240
edges = range(-4, 4)
stores = (-2, 0, 2)
axes = (1, 2, 3)
shape = (7, 11, -11, -7)
assert eps*N/d == 3 and 2*eps*M == 1 and 2*d == Q(1, 8)


def gate(p, l, m, shift=None, f=N, b=M):
    # The same conserved sector contains (p+k,l+k,m-k) for lo <= k <= hi.
    lo = max(-p, -l, m-2*b)
    hi = min(2*f-p, 2*f-l, m)
    if shift is None:
        k = 2*f-p-l                   # outer involution
        if k < lo or k > hi:
            k = 0
    else:
        k = lo+(shift-lo) % (hi-lo+1) # cyclic translation in sector
    return p+k, l+k, m-k


def check_gates():
    f, b = 3, 5
    total = 0
    for s in [None]+list(range(-12, 13)):
        for p, l, m in product(range(2*f+1), range(2*f+1), range(2*b+1)):
            x, y, r = gate(p, l, m, s, f, b)
            assert x-y == p-l and x+y+2*r == p+l+2*m
            assert min(x, y, r) >= 0 and max(x, y) <= 2*f and r <= 2*b
            assert gate(x, y, r, None if s is None else -s, f, b) == (p,l,m)
            total += 1
    print(total, "small-sector gate inversions, energy and momentum checks")


def ready(word, sign, gain):
    # Each link holds one incoming packet per direction. One padded zero block.
    return ({i:(N,N) for i in edges}, {i:M for i in stores},
            (tuple(word)+(0,), sign, gain, 0))


def charges(state):
    links, m, _ = state
    return (sum(p+l for p,l in links.values())+2*sum(m.values()),
            sum(p-l for p,l in links.values()))


def tick(state, ring=False):
    links, old, (tape, sign, gain, c) = state
    new, m = {}, {}
    for i in range(-3, 4):
        p, l = links[i-1][0], links[i][1]
        if i in old:
            s = sign*gain*shape[c]*(tape[0]+tape[-1]) if i == 0 else None
            p,l,m[i] = gate(p,l,old[i],s)
        new[i,0], new[i-1,1] = p,l
    # Ring continues each stream. On the cut line each end reflects locally.
    p, l = links[3][0], links[-4][1]
    if ring:
        new[-4,0], new[3,1] = p,l
    else:
        new[-4,0], new[3,1] = l,p
    if c == 3:
        tape = tape[1:]+tape[:1]
    return ({i:(new[i,0],new[i,1]) for i in edges}, m,
            (tape, sign, gain, (c+1) % 4))


def run(word=(1,), sign=1, gain=2):
    state = ready(word,sign,gain)
    history = [state]
    energy = charges(state)
    for j in range(4*(len(word)+1)):
        links, m, _ = state
        assert links[3][0] == links[-4][1] == N
        state = tick(state)
        assert charges(state) == energy
        incoming = state[0]
        assert min(min(pair) for pair in incoming.values()) >= N-22
        assert min(state[1].values()) >= M-72
        # Independent check of outgoing command and delayed reservoir amounts.
        def pulse(j):
            return (sign*gain*word[j//4]*shape[j%4]
                    if 0 <= j < 4*len(word) else 0)
        def level(j):
            return sum(pulse(j-i) for i in range(j%4+1))
        assert incoming[0][0] == incoming[-1][1] == N+pulse(j)
        assert state[1][0] == M-level(j)-level(j-4)
        assert state[1][2] == state[1][-2] == M+level(j-2)
        history.append(state)
    assert state == history[0]
    return history


def program_tests():
    for word in product((-1,0,1),repeat=6):
        for gain in (1,2):
            run(word,1,gain)
    # Check that the ring seam and the two reflectors agree on the prepared orbit.
    for s in (1,-1):
        history = run(sign=s)
        for a,b in zip(history,history[1:]):
            assert tick(a,ring=True) == b
    print("729 six-entry words, two strengths. Complete cyclic return in 28 ticks.")


def marker_test():
    # Real signed basis states: the two operations for -22 are X then Z.
    a,b = run(sign=1),run(sign=-1)
    assert [j for j in range(9) if a[j][:2] == b[j][:2]] == [0,8]
    records, phases = [], []
    for s in (1,-1):
        history = run(sign=s)
        stream = [a[0][1][0]-N for a in history[:-1]]
        assert stream == [0,0]+[2*s*x for x in shape]+[0,0]
        r = 0
        pairs = []
        for b in (0,1):
            bit, phase = b,1
            for x in stream:
                if x in (14,-22):
                    bit ^= 1
                if x in (22,-22) and bit:
                    phase *= -1
            assert bit == b
            pairs.append(phase)
        assert pairs[0] == pairs[1]
        phases.append(pairs[0])
        for x in stream:
            if x == 14:
                r = (1,0,2)[r]
            if x == 22:
                r = (0,2,1)[r]
        records.append(r)
    assert records == [2,1] and phases == [-1,1]
    print("Branches + and -. Retained marks", records, "or clean echo phases", phases)

def time_average(history, edge, u, j, mode):
    # Integrated energy counts over a time kernel at fraction u along a link.
    # A front on a right-going packet arrives after u of one microtick.
    def weight(n):
        if mode == 1:
            return Q(1)/tau
        return max(Q(0), 1-abs(n*dt-j*tau)/tau)/tau
    if mode == 0:
        return sum(history[4*j][0][edge])-2*N
    result = 0
    slots = range(4*j,4*j+4) if mode == 1 else range(len(history)-1)
    for n in slots:
        w, z = weight(n), weight(n+1)
        if not w and not z:
            continue
        for which, cut in enumerate((u,1-u)):
            before = w*cut+(z-w)*cut**2/2
            after = (w+z)/2-before
            a = history[n][0][edge][which]-N
            b = history[n+1][0][edge][which]-N
            result += (-1)**(mode*which)*dt*(a*before+b*after)
    return result


def direct(i, j, sign):
    # Integrate the actual incoming and outgoing packet occupations.
    mixed = i != j
    history = run(sign=sign,gain=1 if mixed else 2)
    line = [1]+[int(k == i)+sign*int(mixed and k == j) for k in axes]
    center = {k:Q(mixed and k in (i,j),2) for k in axes}
    nodes = [(Q(1,4),Q(2,3)),(Q(1,2),Q(-1,3)),(Q(3,4),Q(2,3))]
    out = {}
    for a,b in product(range(4),repeat=2):
        if a>b or not (line[a] and line[b]):
            continue
        mode = (a != 0)+(b != 0)
        kinds = {k:(a == k)+(b == k) for k in axes}
        def sites(k):
            if not line[k]:
                return (0,)
            if kinds[k] == 2:
                return () if mixed else (0,)
            if kinds[k] == 1:
                return (1,) if mixed else (-1,1)
            return (0,2) if mixed else (-2,0,2)
        for t in range(2 if mode == 1 else 3):
            # Interior quadrature is exact. The spatial kernel times the integrated packet
            # density is at most quadratic on each link for the sampled ports.
            if a == b and a:
                values = [(Q(0),eps/d*time_average(history,0,Q(0),t,mode))]
            else:
                values = [((e+u)*d, eps*w*time_average(history,e,u,t,mode))
                          for e in range(-2,2) for u,w in nodes]
            if mode == 0:
                values.extend((e*d,2*eps*(m-M)) for e,m in history[4*t][1].items())
            for x in product(*(sites(k) for k in axes)):
                val = 0
                for s,amount in values:
                    w = amount
                    for k in axes:
                        gap = abs(Q(x[k-1],2)-center[k]-line[k]*s)
                        if kinds[k] == 0:
                            w *= max(0,1-gap)
                        if kinds[k] == 1:
                            w *= int(gap < Q(1,2))
                    val += w
                val *= v**mode*line[a]*line[b]
                if val:
                    out[((2*t+int(mode == 1),)+x,a,b)] = val
    return out


def ports():
    for i,j in product(axes,repeat=2):
        if i>j:
            continue
        actual = defaultdict(Q)
        for sign in ((1,-1) if i != j else (1,)):
            for key,x in direct(i,j,sign).items():
                actual[key] += x
        actual = {k:v for k,v in actual.items() if v}
        center = (2,)+tuple(int(i != j and k in (i,j)) for k in axes)
        gain = Q(1,120) if i == j else Q(11,7680)
        expected = tidal({(center,i,j):gain})
        assert actual == expected and not div(actual)
    print("All six stress columns match Tides exactly. Gains 1/120 and 11/7680.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    check_gates()
    program_tests()
    marker_test()
    ports()
