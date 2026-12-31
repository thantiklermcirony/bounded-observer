"""R551. Python 3.11 sparse simulation. No third-party packages.

Every input of the four marked targets is paired with a different sealed
basis state, so we evolve one sector at a time and average amplitudes for
the launch projection. The two notebooks are separate factors.
"""
from collections import defaultdict, Counter
from fractions import Fraction as F
from itertools import product
from math import sqrt, prod

D = 4
KEEP = 3
COPIES = 2
H, S1, S2, FLIP, ARM, MARK = (1 << i for i in range(6))
Z = (1, 1j, -1, -1j)
CLOCK = (1, 1j, -1, -1j)
OPPOSITE = (1, 1j, -1, 1j)
IDENTITY = (1, 1, 1, 1)


def close(a, b):
    if abs(a-b) > 2e-11:
        raise AssertionError((a, b))


def norm(state):
    return sum(v.real*v.real + v.imag*v.imag for v in state.values())


def hadamard(state, bit):
    # Leave out 1/sqrt(2). Six such operations per direction, divided by 8.
    out = defaultdict(complex)
    for (r, w, tags), z in state.items():
        out[r & ~bit, w, tags] += z
        out[r | bit, w, tags] += -z if r & bit else z
    return {k: v for k, v in out.items() if v}


def swap(w, i, j):
    v = list(w)
    v[i], v[j] = v[j], v[i]
    return tuple(v)


def route(r, w, station, gate, diag, backwards):
    left = 3 * station
    if gate in (0, 2, 6, 8):
        return (swap(w, left, left+1) if r & ARM else w), 1
    if gate in (1, 7):
        i = left + int(gate == 1)
        v = list(w)
        v[i] = (v[i] + (-1 if backwards else 1)) % D
        return tuple(v), 1
    if gate in (3, 5):
        bit = (S1, S2)[station]
        j = (1 if r & bit else 0) if r & H else 2
        return swap(w, left, left+j), 1
    assert gate == 4
    phase = diag[w[left]]
    return w, phase.conjugate() if backwards else phase


def gate_apply(state, gate, stations, backwards):
    if gate == 0:
        for bit in (H, S1, S2, FLIP, ARM):
            state = hadamard(state, bit)
        return state
    if gate == 20:
        return hadamard(state, ARM)
    result = {}
    for (r, w, tags), z in state.items():
        if 1 <= gate <= 18:
            station, local = divmod(gate-1, 9)
            w, phase = route(r, w, station, local, stations[station], backwards)
            z *= phase
        elif gate == 19:
            if r & FLIP and r & ARM:
                z = -z
        elif gate == 21:
            sign_change = bool(r & H) and bool(r & S1) == bool(r & S2)
            if bool(r & ARM) ^ bool(r & FLIP) ^ sign_change:
                r ^= MARK
        else:
            raise AssertionError(gate)
        assert (r, w, tags) not in result
        result[r, w, tags] = z
    return result


def circuit(state, stations, backwards=False):
    gates = range(21, -1, -1) if backwards else range(22)
    for gate in gates:
        state = gate_apply(state, gate, stations, backwards)
    state = {k: v/8 for k, v in state.items() if v}
    close(norm(state), 1)
    return state


def memory_step(tag, outcome):
    # State 0 is blank. Outcome 0 success, 1 failure.
    if tag == 0:
        return 1 + outcome * KEEP
    old, position = divmod(tag-1, KEEP)
    if old != outcome:
        return tag
    return 0 if position+1 == KEEP else tag+1


def copy(state):
    out = {}
    for (r, w, tags), value in state.items():
        outcome = int(bool(r & MARK))
        new_tags = tuple(memory_step(t, outcome) for t in tags)
        assert (r, w, new_tags) not in out
        out[r, w, new_tags] = value
    return out


def lap_check(stations, targets):
    blank = (0,)*COPIES
    launch = {(0, targets, blank): 1}
    state = launch
    branches = {}
    for lap in range(1, KEEP+2):
        state = circuit(state, stations)
        if lap == 1:
            judged = state
        state = circuit(copy(state), stations, backwards=True)
        if lap == KEEP+1:
            assert state == launch
            break
        branch = [defaultdict(complex), defaultdict(complex)]
        for (r, w, tags), z in state.items():
            # For these monomial gates the inverse restores all six labels.
            assert w == targets and len(set(tags)) == 1
            outcome, pos = divmod(tags[0]-1, KEEP)
            assert pos+1 == lap
            branch[outcome][r] += z
        if lap == 1:
            branches = branch
        else:
            assert branches == branch
    xs, xf = branches
    e = norm(xs)
    close(norm(xf), 1-e)
    close(sum(z.conjugate()*xf.get(k, 0) for k, z in xs.items()), 0)
    close(xs.get(0, 0), e)
    close(xf.get(0, 0), 1-e)
    # A local-on-work Householder maps the success direction to launch.
    # Compute both branch overlaps after this reflection.
    unit = [xs.get(k, 0)/sqrt(e) for k in range(64)]
    u = [z-int(k == 0) for k, z in enumerate(unit)]
    den = sum((z.conjugate()*z).real for z in u)
    def recovered(vector):
        if den < 1e-20:
            return vector.get(0, 0)
        a = sum(u[k].conjugate()*z for k, z in vector.items())/den
        return vector.get(0, 0)-2*u[0]*a
    close(recovered(xs), sqrt(e))
    close(recovered(xf), 0)
    return judged, e, recovered(xs), recovered(xf)


def check_device(name, diag):
    # Q diagonal from Q = (BA)^* AB with B the forward cyclic shift.
    y = [(diag[(j+1) % D]*diag[j].conjugate()).imag for j in range(D)]
    mean = sum(y)/D
    histogram = Counter()
    transcript = Counter()
    a, b = 0j, 0j
    for l1, r1, l2, r2 in product(range(D), repeat=4):
        targets = (l1, r1, 0, l2, r2, 0)
        judged, e, success, failure = lap_check((CLOCK, diag), targets)
        close(e, .75+(y[l2]+y[r2])/8)
        histogram[F(e)] += 1
        a += success
        b += failure
        for (r, _, _), z in judged.items():
            transcript[r & 31] += F(z.real*z.real + z.imag*z.imag)/D**4
    # All 16 choice labels and the raw output bit are retained in this check.
    for r in range(32):
        active = bool(r & H)
        flip = bool(r & FLIP)
        toggle = active and bool(r & S1) == bool(r & S2)
        failed = bool(r & ARM) ^ flip ^ toggle
        success_prob = F(1+mean)/2 if active else F(1)
        assert transcript[r] == ((1-success_prob) if failed else success_prob)/16
    p = sum(w*c for w, c in histogram.items())/D**4
    assert p == (3+F(mean))/4
    optimum = (abs(a)**2+abs(b)**2)/D**8
    close(optimum, (sum(sqrt(w)*c for w, c in histogram.items())/D**4)**2)
    t = 2*p-1
    lower = ((1-t)**2/sqrt(2) + t*(1-t)*sqrt(3) + t*t)**2
    assert lower-1e-12 <= optimum <= float(p)+1e-12
    print(name, "success", p, "plain", p*p+(1-p)**2, "sealed optimum", f"{optimum:.12f}")
    print("  effect counts", ", ".join(f"{w} x {histogram[w]}" for w in sorted(histogram)))
    return transcript


def capacities():
    count = 0
    for size in range(3, 9):
        for readers in range(1, 6):
            actual = max(min(prod(a), prod(size-1-v for v in a))
                         for a in product(range(1, size-1), repeat=readers))
            exact = ((size-1)//2)**((readers+1)//2) * (size//2)**(readers//2)
            assert actual == exact
            count += 1
    for outcome in (0, 1):
        tags = list(range(2*KEEP+1))
        for _ in range(KEEP+1):
            tags = [memory_step(t, outcome) for t in tags]
            assert len(set(tags)) == 2*KEEP+1
        assert tags == list(range(2*KEEP+1))
    print("Joint notebook capacities checked", count)


if __name__ == "__main__":
    print(f"{2*22+1} clock positions, {COPIES} notebooks, {KEEP} valid laps, {(2*22+1)*(KEEP+1)} ticks to return")
    print("Nominal dimension", 45*64*D**10*(2*KEEP+1)**COPIES)
    check_device("Aligned", CLOCK)
    upper = check_device("Commuting second station", IDENTITY)
    lower = check_device("Split second station", OPPOSITE)
    assert upper == lower
    print("All route and raw sign probabilities agree in the last two devices")
    print("Full returns verified separately in", 3*D**4, "sealed input sectors")
    capacities()
