"""Exact checks of the two-station finite countermodel. Python standard library."""
from itertools import product

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

N = 18
bits = (0, 1)
words = range(8)
single = (0, 1, 2, 4)
maj = tuple(int(x.bit_count() >= 2) for x in words)


def ready(cues, masks, cut=0, phase=0):
    assert len(cues) == len(masks) > 0
    # Packet phase, target clock, two tapes, word, memory, answer rail,
    # source work bit, target write inhibitor.
    return 0, phase, tuple(cues), tuple(masks), 0, 0, 0, 0, cut


def tick(state):
    p, t, s, e, d, m, a, r, cut = state
    if p in (0, 4, 13, 17):
        d ^= 7 * s[0]
        if p == 17:
            s = s[1:] + s[:1]
    elif p in (1, 3, 14, 16):
        d ^= e[0]
        if p == 16:
            e = e[1:] + e[:1]
    elif p in (2, 15):
        m ^= maj[d] * (1 - cut)
    elif p in (6, 11):
        a ^= m * int(t == p)
    elif p == 8:
        a ^= s[0]
    elif p == 9:
        r ^= 1 - a
        a ^= s[0]
    return (p + 1) % N, (t + 1) % N, s, e, d, m, a, r, cut


def run(state, steps):
    for _ in range(steps):
        state = tick(state)
    return state


def clock_only(state):
    """Extra test operation outside the single-update dynamics."""
    return (state[0], (state[1] + 1) % N) + state[2:]


def bijection():
    # For each fixed pair of phases the successor phase is fixed and unique.
    # Check every possible input of the remaining registers, including
    # unprepared memory, every mask, all relative phases and either inhibitor.
    total = 0
    for p, t in product(range(N), repeat=2):
        outputs = set()
        for s, e, d, m, a, r, c in product(bits, words, words, bits, bits, bits, bits):
            y = tick((p, t, (s,), (e,), d, m, a, r, c))
            assert y[0] == (p + 1) % N and y[1] == (t + 1) % N
            assert (y[0] - y[1]) % N == (p - t) % N
            assert y not in outputs
            outputs.add(y)
        assert len(outputs) == 2048
        total += len(outputs)
    print("One-cell tapes, full directed state count", total)
    print("Permutation and phase-offset invariant pass. Two directions", total ** 2)


def interventions():
    good = bad = 0
    for s, e in product(bits, words):
        x = ready([s], [e])
        before = run(x, 6)
        flip = maj[e]
        assert before[4:8] == (0, s ^ flip, 0, 0)
        assert run(x, 9)[6] == flip
        y = run(x, N)
        assert y[:7] == x[:7] and y[7:] == (1 - flip, 0)
        good += 1 - flip
        bad += flip
    print("Correct and wrong routes over both cues and all 8 masks", good, bad)
    for e in single:
        for s in bits:
            x = ready([s], [e])
            y = ready([s], [e], cut=1)
            assert run(x, 6)[5] == s and run(y, 6)[5] == 0
            assert run(x, 10)[7] == 1 and run(y, 10)[7] == 1 - s
            # Counterfactual change of just the record before the action.
            b = run(x, 6)
            changed = b[:5] + (1 - b[5],) + b[6:]
            assert run(changed, 4)[7] == 0
            for phase in range(1, N):
                z = ready([s], [e], phase=phase)
                assert run(z, 6)[5] == s and run(z, 10)[7] == 1 - s
    print("Cut, wrong memory and all 17 clock offsets checked on each valid input.")
    x = run(ready([1], [4]), 6)
    y = tick(clock_only(x))
    z = clock_only(tick(x))
    assert y[:6] == z[:6] and y[7:] == z[7:] and y[6] == 0 and z[6] == 1
    assert y[:2] == (7, 8)
    print("Extra tick before vs after action. Same phase pair", y[:2],
          "work bits", run(y, 3)[7], run(z, 3)[7])


def pairs():
    tapes = tuple(ready(s, e) for s in product(bits, repeat=2)
                  for e in product(single, repeat=2))
    count = 0
    for initial in product(tapes, repeat=2):
        link1, link2 = initial
        for j in range(2):
            for _ in range(N):
                link1, link2 = tick(link1), tick(link2)
                for k, link in enumerate((link1, link2)):
                    if link[0] == 6:
                        assert link[4:7] == (0, initial[k][2][j], 0)
                    if link[0] == 9:
                        assert link[6] == 0
                    if link[0] == 10:
                        assert link[7] == 1 - j
        assert (link1, link2) == initial
        count += 1
    print("Two-cell tapes, all", count, "paired preparations return after 36 ticks.")


if __name__ == "__main__":
    bijection()
    interventions()
    pairs()
