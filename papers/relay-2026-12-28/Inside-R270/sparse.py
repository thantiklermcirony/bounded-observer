"""Independent absolute-site propagation for the asynchronous flight audit."""

from cmath import exp
from math import acos, fsum, sin, sqrt


def packet(n, origin, speed):
    """Build a positive-band source using its explicit eigenvector."""
    c, s = 0.8, 0.6
    k = acos(speed*s/(c*sqrt(1-speed**2)))
    w = exp(1j*k)
    eigenvalue = sqrt(1-(c*sin(k))**2) + 1j*c*sin(k)
    spin = (s*w, eigenvalue-c*w)
    width = 1.1*sqrt(n)
    radius = min(int(1.5*width), (n-1)//3)
    source = {}
    for j in range(-radius, radius+1):
        dx = 2*j
        for i in (0, 1):
            source[origin+dx, i] = spin[i]*exp(-1j*k*dx-(dx/(2*width))**2)
    scale = sqrt(norm(source))
    return {key: amp/scale for key, amp in source.items()}


def norm(state):
    return fsum(abs(z)**2 for z in state.values())


def transitions(pulse):
    """List outgoing (displacement, direction, amplitude) for each input."""
    edges = [[], []]
    for i, column in enumerate(((0.8, 0.6), (0.6, -0.8))):
        for j, amp in enumerate(column):
            edges[i].append((1-2*j, j, sqrt(1-pulse**2)*amp))
            if pulse:
                edges[i].append((0, 1-j, 1j*pulse*amp))
    return edges


def advance(state, edges, first):
    out = {}
    for (x, i, y, j), amp in state.items():
        for dx, direction, factor in edges[i if first else j]:
            key = (x+dx, direction, y, j) if first else (x, i, y+dx, direction)
            out[key] = out.get(key, 0j) + factor*amp
    return out


def evolution(n, u, v, lag, f, g, mult):
    left, right = packet(n, -n, u), packet(n, n, v)
    state = {(x, i, y, j): a*b for (x, i), a in left.items()
             for (y, j), b in right.items()}
    assert min(y-x for x, _, y, _ in state) > lag+1
    e1, e2 = transitions(f), transitions(g)
    # Holding the second factor fixed during the lag is equivalent to a late launch.
    for _ in range(lag):
        state = advance(state, e1, True)
    totals = [0.0, 0.0]
    for _ in range(n*mult):
        # First merge all paths to each output, then measure the pair.
        state = advance(advance(state, e1, True), e2, False)
        remaining = {}
        for key, amp in state.items():
            x, _, y, _ = key
            gap = y-x
            assert gap >= 0
            if gap <= 1:
                totals[gap] += abs(amp)**2
            else:
                remaining[key] = amp
        miss = norm(remaining)
        assert abs(sum(totals)+miss-1) < 2e-12
        yield state, (totals[0], totals[1], miss)
        state = remaining


def check_dense(flights):
    assert flights.C == 0.8 and flights.H == 0.42
    print("N lag end/N arm  gap0         gap1         miss")
    for n, lag, u, v in ((8, 3, 0.6, 0), (8, 4, 0, -0.6), (7, 3, 0.6, -0.6)):
        for arm in (0, 1, 2):
            h = 0.42/(2*n)
            f, g = h*(arm == 1), h*(arm == 2)
            for _, observed in evolution(n, u, v, lag, f, g, 2):
                pass
            dense = flights.exact(n, u, v, lag, arm, mult=2)
            assert max(abs(x-y) for x, y in zip(observed, dense)) < 2e-12
            if arm == 0:
                assert observed[1-lag % 2] == 0
            print(f"{n}  {lag}    2    {arm}   " + " ".join(f"{x:.10f}" for x in observed))
    print("Nine independent sparse versus array comparisons passed within 2e-12.")


def check_parity():
    n, lag = 7, 3
    f, g = 0.30/(2*n), -0.55/(2*n)
    forward = evolution(n, 0.6, -0.6, lag, f, g, 2)
    flipped = evolution(n, 0.6, -0.6, lag, -f, -g, 2)
    ticks = 0
    for (a, first), (b, second) in zip(forward, flipped):
        ticks += 1
        assert a.keys() == b.keys()
        for key, amp in a.items():
            x, _, y, _ = key
            expected = -amp if (lag + y-x) % 2 else amp
            assert abs(b[key]-expected) < 2e-12
        assert max(abs(x-y) for x, y in zip(first, second)) < 2e-12
    assert ticks == 2*n and min(first) > 0
    print("Both pulses reversed, all pre-projection amplitudes checked over 14 ticks.")
    print("Two active pulses, gap0 gap1 miss", *(f"{x:.10f}" for x in first))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    import flights
    check_dense(flights)
    check_parity()
