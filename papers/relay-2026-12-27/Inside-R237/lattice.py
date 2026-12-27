"""R237. Independent finite checks for Lattice.md. Run with Python 3.10+."""
from collections import deque
from itertools import product
from math import asin, cos, expm1, log1p, pi, sin, sqrt


def graph_checks():
    # Enumerate edge-chain counts, including repeated edges, by dynamic programming.
    total = 0
    for d, side in [(1, 9), (2, 4), (3, 3)]:
        sites = list(product(range(side), repeat=d))
        edges = [frozenset((x, y)) for x in sites for y in sites
                 if x < y and sum(abs(a-b) for a, b in zip(x, y)) == 1]
        degree = max(sum(x in edge for edge in edges) for x in sites)
        for o in [sites[0], (side//2,) * d]:
            dist = {o: 0}
            queue = deque([o])
            while queue:
                x = queue.popleft()
                for edge in edges:
                    if x in edge:
                        for y in edge:
                            if y not in dist:
                                dist[y] = dist[x]+1
                                queue.append(y)
            for r in range(1, max(dist.values())+1):
                inside = [edge for edge in edges if max(map(dist.get, edge)) < r]
                cut = [edge for edge in edges if sorted(map(dist.get, edge)) == [r-1, r]]
                prev = {frozenset([o]): 1}
                for m in range(1, 12):
                    def count(edge):
                        return sum(n for f, n in prev.items() if edge & f)
                    n = sum(map(count, cut))
                    assert (n > 0) == (m >= r and (r > 1 or m == 1))
                    assert n <= degree * (2*degree)**(m-1)
                    prev = {edge: count(edge) for edge in inside}
                    total += 1
    print("Edge-chain checks on paths, squares and cubes:", total)


def evolve(state, dt, w):
    # Single excitation. H = adjacency of the path + w n_last, hbar = J = 1.
    # Use the Taylor series only for modest ||H dt||, with a residual check.
    assert abs(dt) * (2+abs(w)) <= 2.1
    term = list(state)
    result = list(state)
    for k in range(1, 41):
        y = [0] + term + [0]
        term = [(-1j*dt/k) * (y[i]+y[i+2]) for i in range(len(term))]
        term[-1] += (-1j*dt/k) * w*y[-2]
        result = [a+b for a, b in zip(result, term)]
    assert sum(map(abs, term)) < 1e-31
    assert abs(sum(abs(z)**2 for z in result)-1) < 1e-12
    return result


def tail(m, x):
    y, s = 1., 0.
    for k in range(1, 101):
        y *= x/k
        if k >= m:
            s += y
    assert y < 1e-50
    return s/2


def chain_checks():
    # One excitation shared coherently between ends. Receiver measures n_first.
    # A hidden bit changes the last-site detuning only. Duhamel integral
    # uses actual active states and the off observable evolved backwards.
    print("XY path  N  T     |delta p|     shell bound   first-moment cap")
    for size in range(2, 9):
        N, T, steps = 2, 0.2, 128
        initial = [1/sqrt(2)] + [0]*(size-2) + [(1+1j)/2]
        w = 1/N**2
        p = [abs(evolve(initial, T, z)[0])**2 for z in (0, w)]
        integral = [0., 0., 0.]
        for i in range(steps+1):
            t = i*T/steps
            psi = evolve(initial, t, w)
            lag = T-t
            # For a real symmetric H, its exponential is symmetric, so
            # propagation from site 0 gives row 0 as well as column 0.
            prev = None
            for r in range(size):
                row = evolve([1]+[0]*r, lag, 0.) + [0]*(size-r-1)
                if prev is not None:
                    overlap = sum(x.conjugate()*y for x, y in zip(prev, row))
                    # Difference of rank-one projectors has squared norm 1-|z|^2.
                    assert 1-abs(overlap)**2 <= (tail(r, 8*lag)/2)**2 + 1e-13
                prev = row
            amp = sum(x*y for x, y in zip(row, psi))
            deriv = -2*w*(psi[-1].conjugate()*row[-1].conjugate()*amp).imag
            # R=0, only the outermost shell intersects W. Total charge is one.
            shell_cap = w * tail(size-1, 8*lag)
            assert abs(deriv) <= min(shell_cap, w) + 1e-14
            weight = (1 if i in (0, steps) else 4 if i % 2 else 2)*T/(3*steps)
            for j, value in enumerate([deriv, shell_cap, w]):
                integral[j] += weight*value
        assert abs(integral[0] - (p[1]-p[0])) < 1e-9
        print(f"{size:7d} {N:2d} {T:.1f}   {abs(p[1]-p[0]):.7g}   "
              f"{integral[1]:.7g}   {integral[2]:.7g}")


def gate_checks():
    # Track both computational branches and their exact phases in units of i.
    print("GHZ box  d   N   side   sites   layers(one way)   T at unit couplings")
    for d, N in [(1, 8), (1, 16), (2, 8), (2, 27), (3, 16), (3, 64)]:
        m = 1
        while m**(d+1) < N*N:
            m += 1
        origin = (0,)*d
        layers = []
        for axis in range(d):
            for step in range(m-1):
                entire = [(prefix+(step,)+(0,)*(d-axis-1),
                           prefix+(step+1,)+(0,)*(d-axis-1))
                          for prefix in product(range(m), repeat=axis)]
                assert len({p for pair in entire for p in pair}) == 2*len(entire)
                layers.append(entire)
        assert len(layers) == d*(m-1)
        for bit in (0, 1):
            for branch in (0, 1):
                ones = {origin} if branch else set()
                phase = 0
                for sign, order in [(-1, layers), (1, reversed(layers))]:
                    for layer in order:
                        for x, y in layer:
                            if x in ones:
                                ones ^= {y}
                                phase += sign
                    if sign < 0:
                        assert len(ones) == branch*m**d
                        phase += 2*bit*branch
                assert ones == ({origin} if branch else set())
                assert phase % 4 == 2*bit*branch
        tau = pi*N*N/(m**d)
        assert abs(tau*m**d/(N*N) - pi) < 1e-12
        print(f"{d:10d} {N:3d} {m:6d} {m**d:7d} {len(layers):16d}   "
              f"{pi*len(layers)+tau:.6f}")


def cascade():
    # Test the exact overlap recurrence, without simulating exponentially
    # many sites. Each level has 3h preparation, h sensing, 2h cleanup.
    # This clock assumes fixed large enough J for the chosen dimension.
    def to_u(x):
        return sqrt(-2*log1p(-2*sin(x/2)**2))

    def from_u(z):
        return 2*asin(sqrt(-expm1(-z*z/2)/2))

    print("Fading pulse recurrence, kappa E*/(2 hbar) = 1")
    print("d    N   log2(side)    success   u / linear lower sum")
    for d in [1, 2, 3]:
        for n in [8, 16, 32, 64]:
            x, lower = 0., 0.
            for k in range(80):
                h = 2**k
                z = to_u(x)
                merged = from_u(2**(d/2)*z)
                assert abs(cos(merged) - cos(x)**(2**d)) < 2e-14
                start = 6*(h-1) + 3*h
                dx = h**(d+1)/((1+start)*(1+start+h)*n*n)
                lower = lower*2**(d/2) + dx
                x = merged + dx
                assert x < pi/2
                assert to_u(x) >= lower*(1-2e-13)
                if x >= pi/6:
                    print(f"{d:1d} {n:4d} {k:10d}   {(1+sin(x))/2:.6f}   "
                          f"{to_u(x)/lower:.6f}")
                    break
            else:
                raise AssertionError("target not reached")


def mean_test():
    print("Non-neutral one-site readout at fixed mean charge")
    print("N   advantage    putative linear cap   square-root cap")
    for n in [4, 16, 64, 256]:
        adv = sqrt(1-1/n**2)/n
        assert pi/n**2 < adv < sqrt(2*pi)/n
        print(f"{n:3d} {adv:.8f}   {pi/n**2:.8f}            {sqrt(2*pi)/n:.8f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    graph_checks()
    chain_checks()
    gate_checks()
    mean_test()
    cascade()
    print("All finite checks passed.")
