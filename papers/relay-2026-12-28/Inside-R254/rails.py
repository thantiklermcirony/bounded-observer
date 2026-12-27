"""Two autonomous reversible laboratories. Run with python -B rails.py."""
from copy import deepcopy
from dataclasses import dataclass
from fractions import Fraction
from itertools import product


P = 512                    # nine-bit clock addresses
STOP = 300                 # elapsed local counts from the launch
VALID = 8                  # word = timestamp | valid | three copies of bit
PAIRS = ((1, 1), (1, 2), (2, 1), (2, 2))  # FF FS SF SS
NO_WAITS = ((0, 0), (0, 0))  # one row per sender, columns F and S
ZERO = (0,) * 12


def majority(word):
    return int((word & 7).bit_count() >= 2)


def reply(raw, now):
    if raw & VALID:
        return (now << 4) | VALID | (7 * majority(raw))
    return 0


@dataclass
class Route:
    owner: int
    turn: int
    fault_sites: tuple
    wire: list
    source: list
    peer: list
    spare_source: list
    spare_peer: list

    def ports(self, clocks, reverse):
        """Two disjoint endpoint gates and two interior fault gates."""
        i, j = clocks[self.owner], clocks[1 - self.owner]
        w, k = self.wire, self.turn
        w[0], self.source[i] = self.source[i], w[0]
        if reverse:
            w[k] ^= reply(self.peer[j], j)
        w[k], self.peer[j] = self.peer[j], w[k]
        if not reverse:
            w[k] ^= reply(self.peer[j], j)
        for site, mask in self.fault_sites:
            if w[site] & VALID:
                w[site] ^= mask


def readout(routes, start):
    """Total function on all source tape patterns, including malformed ones."""
    delays, stamps, bits = [], [], []
    for route in routes:
        arrivals = [(i, w) for i, w in enumerate(route.source) if w & VALID]
        if len(arrivals) != 1:
            return ZERO
        i, w = arrivals[0]
        delays.append((i - start) % P)
        stamps.append(w >> 4)
        bits.append(majority(w))
    # SF versus FF keeps the return carrier fixed.
    def separation(x, y):
        return min((x-y) % P, (y-x) % P)

    num = separation(stamps[2], stamps[0])
    den = separation(delays[2], delays[0])
    return (1, *delays, *bits, num, den, int(delays[1] == delays[2]))


@dataclass
class World:
    clocks: list
    rates: tuple
    starts: tuple
    routes: list
    results: list

    def bank(self, lab, reverse):
        if (self.clocks[lab] - self.starts[lab]) % P != STOP:
            return
        own = [r for r in self.routes if r.owner == lab]

        def save():
            data = readout(own, self.starts[lab])
            self.results[lab] = tuple(x ^ y for x, y in zip(self.results[lab], data))

        if not reverse:
            save()
        for r in self.routes:
            if r.owner == lab:
                r.source, r.spare_source = r.spare_source, r.source
            else:
                r.peer, r.spare_peer = r.spare_peer, r.peer
        if reverse:
            save()

    def tick(self, reverse=False):
        if reverse:
            for i in range(2):
                self.clocks[i] = (self.clocks[i] - self.rates[i]) % P
            for r in self.routes:
                r.wire.append(r.wire.pop(0))
            for i in range(2):
                self.bank(i, True)
        for r in self.routes:
            r.ports(self.clocks, reverse)
        if not reverse:
            for i in range(2):
                self.bank(i, False)
            for r in self.routes:
                r.wire.insert(0, r.wire.pop())
            for i in range(2):
                self.clocks[i] = (self.clocks[i] + self.rates[i]) % P


def prepare(m, rates, faults, bits, waits=NO_WAITS, shift=0):
    # shift is the change of B's launch and clock origin in the delay control.
    clocks = [479, (19 - rates[1] * shift) % P]
    launches = (1, 3 + shift)
    starts = tuple((c + r*t) % P for c, r, t in zip(clocks, rates, launches))
    routes = []
    for i in range(2):
        for a, b in PAIRS:
            u, v = waits[i][a-1], waits[1-i][b-1]
            turn = a*m + u
            wire = [0] * (turn + b*m + v)
            sites = ((u+a, faults[0]), (turn+v+b, faults[1]))
            source = [0] * P
            source[starts[i]] = VALID | (7 * bits[i])
            routes.append(Route(i, turn, sites, wire, source, [0]*P,
                                source.copy(), [0]*P))
    return World(clocks, rates, starts, routes, [ZERO, ZERO]), launches


def trial(m, rates, faults, bits, waits=NO_WAITS, shift=0):
    world, launches = prepare(m, rates, faults, bits, waits, shift)
    initial = deepcopy(world)
    for _ in range(P):
        world.tick()
    # Working state restored after one period. No free erase of the archives.
    assert world.clocks == initial.clocks
    records = []
    for r, before in zip(world.routes, initial.routes):
        assert (r.wire, r.source, r.peer) == (before.wire, before.source, before.peer)
        i = r.owner
        j = 1-i
        at_peer = (initial.clocks[j] + rates[j]*(launches[i] + r.turn)) % P
        at_home = (world.starts[i] + rates[i]*len(r.wire)) % P
        raw = (VALID | (7 * bits[i])) ^ faults[0]
        back = reply(raw, at_peer) ^ faults[1]
        assert sum(map(bool, r.spare_peer)) == sum(map(bool, r.spare_source)) == 1
        assert r.spare_peer[at_peer] == raw and r.spare_source[at_home] == back
        records.append((at_peer, raw, at_home, back))
    for i, data in enumerate(world.results):
        times = tuple(rates[i] * ((a+b)*m + waits[i][a-1] + waits[1-i][b-1])
                      for a, b in PAIRS)
        assert data[:9] == (1, *times, *([bits[i]]*4))
        ff, fs, sf, ss = times
        if sf == ff:
            assert data[9:11] == (0, 0)
        else:
            assert Fraction(data[9], data[10]) == Fraction(rates[1-i], rates[i])
        assert data[11] == (fs == sf)
        if waits == NO_WAITS:
            assert ff < fs == sf < ss
        assert ff + ss == fs + sf
    saved = (world.starts, tuple(records), tuple(world.results))
    for _ in range(P):
        world.tick(reverse=True)
    assert world == initial
    return saved


def dense_check():
    # Exercise both bank gates and the inverse on nonblank arbitrary words.
    w, _ = prepare(5, (3, 5), (4, 2), (0, 1))
    w.clocks = [(s + STOP) % P for s in w.starts]
    w.results = [(1, 4, 3, 9, 11, 1, 0, 1, 0, 5, 11, 1)] * 2
    for k, r in enumerate(w.routes):
        for j, row in enumerate((r.wire, r.source, r.peer, r.spare_source, r.spare_peer)):
            row[:] = [(971*t + 53*k + 19*j + 11) % (16*P) for t in range(len(row))]
    start = deepcopy(w)
    w.tick()
    w.tick(reverse=True)
    assert w == start
    w.tick(reverse=True)
    w.tick()
    assert w == start


def main():
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    dense_check()
    print("Forward/inverse on dense wire and tape data passed.")
    cases = 0
    for m, rates, faults in product((2, 7, 13), ((3, 5), (5, 3)),
                                    product((0, 1, 2, 4), repeat=2)):
        trial(m, rates, faults, (0, 1))
        cases += 1
    print(f"{cases} complete periods and inverses passed, eight trips each.")
    print("All 16 outbound/return fault pairs passed for both payload values.")
    ex = trial(7, (3, 5), (1, 4), (1, 0))
    for lab, data in zip("AB", ex[2]):
        print(lab, "FF FS SF SS", *data[1:5], "peer/local rate",
              Fraction(data[9], data[10]), "bit", data[5])
    skew = trial(7, (3, 5), (1, 4), (1, 0), waits=((6, 0), (8, 0)))
    assert skew[2][0][1:5] == (84, 81, 87, 84)
    print("Equal pure echoes, unequal mixed echoes at A:", *skew[2][0][1:5])
    same = trial(7, (3, 5), (1, 4), (1, 0), waits=((7, 0), (7, 0)))
    assert same[2][0][1:5] == (84, 84, 84, 84)
    print("All four echoes tied: no rate estimate from their differences.")
    a = trial(7, (3, 5), (1, 4), (1, 0), waits=((1, 1), (1, 1)))
    b = trial(7, (3, 5), (1, 4), (1, 0), waits=((2, 2), (0, 0)), shift=1)
    assert a == b
    print("Waits (1,1) and (2,0) with shifted B clock: identical event records.")
    print("After 512 steps working state restored. Occupied archive slots: 16.")
    print("Primary plus spare tape bits:", 2 * 16 * P * 13)
    print("Separate result bits:", 2 * (1 + 4*9 + 4 + 2*9 + 1))


if __name__ == "__main__":
    main()
