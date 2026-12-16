"""Mind and stone: every small machine, and every small world.

What tells a mind from a stone, as far as the law can say? Two questions are asked of a thing.
  How often can it look at its own looking?   Compare two answers. Compare two comparisons. And so on, storey by storey.
  Whose notes are they?                       Exchange what two alike have noted. Does it show in how they go on?
This script counts, so that nobody has to take the theorems in `formal/InsideKernel/Asking.lean` on trust.

  1. All machines with up to four states and two answers: which of them find out whether two different answers have come?
  2. The smallest machine for every storey, up to storey 7.
  3. Four rows of tones and a waltz: at which storey does each come to rest, and which storey notices a break?
  4. A world of four places: every habit that is open to someone without a compass and without a ruler, and every habit with one mark
     more whose steps can be undone.
  5. The same world: how much two alike need in store with their own notes, and with the notes exchanged.
  6. Every ring of three to seven places: which habit finds where it is good, and what the exchange of notes does there.
  7. Same or different by adding up: it never works.
  8. What a note tells of yesterday and of tomorrow, in balance and out of it.

Every number that a theorem fixes is checked against it, and the script stops if one of them is wrong.

Run:  python mind_and_stone.py        (a minute or two, nothing but Python is needed)
"""
import itertools
import math
import random
import time
from collections import Counter
from fractions import Fraction

START = time.time()


def head(text):
    print(f"\n{text}\n{'-' * len(text)}")


# ---------------------------------------------------------------- 1. every small machine
head("1. Every machine with up to four states and two answers")
WORDS = [w for n in range(8) for w in itertools.product((0, 1), repeat=n)]
DIFFER = [len(set(w)) == 2 for w in WORDS]
everything, kinds = 0, set()
for n in range(1, 5):
    finds = 0
    for table in itertools.product(range(n), repeat=2 * n):     # table[2 s + a]: where answer a leads from state s
        says = [None] * n
        for w, d in zip(WORDS, DIFFER):
            s = 0
            for a in w:
                s = table[2 * s + a]
            if says[s] is None:
                says[s] = d
            elif says[s] != d:
                break
        else:
            finds += 1
            order, todo = {0: 0}, [0]                           # the same machine under other names counts once
            for s in todo:
                for a in (0, 1):
                    t = table[2 * s + a]
                    if t not in order:
                        order[t] = len(order)
                        todo.append(t)
            kinds.add(tuple(order[table[2 * s + a]] for s in todo for a in (0, 1)))
    machines = n ** (2 * n) * 2 ** n                            # every table with every choice of states that say yes
    everything += machines
    print(f"  {n} states: {machines:>9,} machines, {finds} find out")
    assert finds == (0, 0, 0, 6)[n - 1]
print(f"  In all {everything:,}. The six are one machine under six names (`finder_needs`, `finder_is_one`).")
assert everything == 1_054_474 and len(kinds) == 1


# ---------------------------------------------------------------- 2. storeys
def smallest(k):
    """states of the smallest machine that tells whether storey k was ever surprised, two answers"""
    def hear(s, a):                                             # s: the last entry at storeys 0, 1, ..., as far as there is one
        if s == "yes":
            return s
        new = [a]
        for old in s:
            new.append(new[-1] ^ old)
        if len(new) == k + 1:
            if new.pop():
                return "yes"
        return tuple(new)
    states, todo = {(): 0}, [()]
    for s in todo:
        for a in (0, 1):
            t = hear(s, a)
            if t not in states:
                states[t] = len(states)
                todo.append(t)
    name = {s: int(s == "yes") for s in states}                 # merge whatever no going on can tell apart
    while True:
        seen = {s: (name[s], name[hear(s, 0)], name[hear(s, 1)]) for s in states}
        number = {v: i for i, v in enumerate(sorted(set(seen.values())))}
        if len(number) == len(set(name.values())):
            return len(number)
        name = {s: number[seen[s]] for s in states}


head("2. The smallest machine for every storey")
for k in range(1, 8):
    m = smallest(k)
    print(f"  storey {k}: {m:>3} states = 2^{k + 1}")
    assert m == 2 ** (k + 1)
print("  One more yes-or-no mark for every storey (`storey_needs`, `storey_is_enough`).")


# ---------------------------------------------------------------- 3. rows of tones
def change(row):
    return [a ^ b for a, b in zip(row, row[1:])]


head("3. Where a row of tones comes to rest")
for name, beat in (("AAAA", (0,)), ("ABAB", (0, 1)), ("AABB", (0, 0, 1, 1)), ("AAAB", (0, 0, 0, 1)), ("AAB, a waltz", (0, 0, 1))):
    row = [beat[i % len(beat)] for i in range(64)]
    rest, r = None, row
    for k in range(1, 41):
        r = change(r)
        if not any(r):
            rest = k
            break
    broken = row[:-1] + [1 - row[-1]]
    b, wakes = broken, None
    for k in range(1, 41):
        b = change(b)
        if rest and k >= rest and b[-1] and not any(b[:-1]):
            wakes = k
            break
    print(f"  {name:13s} repeats after {len(beat)}; " + (f"at rest from storey {rest} on, and storey {wakes} is the first to wake when it breaks"
                                                         if rest else "no storey up to 40 is ever at rest"))
    assert rest == {"AAAA": 1, "ABAB": 2, "AABB": 3, "AAAB": 4}.get(name) and wakes == rest
print("  A row comes to rest exactly if it repeats after 1, 2, 4, 8, ... (`tower_rests_on_twos`, `a_waltz_never_rests`).")
print("  AABB and AAAB repeat after the same time. Whoever only keeps the last four tones treats them alike. A tower does not.")


# ---------------------------------------------------------------- walking round a ring
def step(food, turn, s):
    """s: place, way (1 or -1), what was kept"""
    x, h, k = s
    a = food[x]
    h = -h if turn(a, k) else h
    return (x + h) % len(food), h, a


def mean_for_ever(food, turn, s):
    """what one finds on average in the long run"""
    seen, got = {}, []
    while s not in seen:
        seen[s] = len(got)
        got.append(food[s[0]])
        s = step(food, turn, s)
    loop = got[seen[s]:]
    return Fraction(sum(loop), len(loop))


def starts(food):
    return [(x, h, k) for x in range(len(food)) for h in (1, -1) for k in sorted(set(food))]


HABITS = list(itertools.product((0, 1), repeat=3))              # turn if it was better before, the same, worse before


def habit(h):
    return lambda a, k: h[0] if a < k else h[1] if a == k else h[2]


def named(h):
    when = [w for w, yes in zip(("better before", "the same", "worse before"), h) if yes]
    return "always turn" if len(when) == 3 else "turn when it was " + " or ".join(when) if when else "never turn"


LOOK_BACK, STONE, TURNS = habit((1, 0, 0)), habit((0, 0, 0)), habit((1, 1, 1))

# ---------------------------------------------------------------- 4. a world of four places
FOUR = (2, 1, 0, 1)
head("4. Four places in a ring, with 2, 1, 0, 1 to eat. The mean is 1")
there = []
for h in HABITS:
    got = [mean_for_ever(FOUR, habit(h), s) for s in starts(FOUR)]
    print(f"  {named(h):52s} on average {float(sum(got) / len(got)):.2f}, from the worst start {float(min(got)):.2f}")
    if min(got) > 1:
        there.append(h)
assert there == [(1, 0, 0), (1, 1, 0)]
print("  Only those get there who turn when it was better before and go on when it is better now (`only_looking_back_gets_there`).")
ways = 0
for marks in (2, 4):                                            # the way alone, and the way with one mark more
    for rule in itertools.product(itertools.permutations(range(marks)), repeat=3):
        total, worst = Fraction(0), None
        for x0, m0 in itertools.product(range(4), range(marks)):
            x, m, seen, got = x0, m0, {}, []
            while (x, m) not in seen:
                seen[x, m] = len(got)
                got.append(FOUR[x])
                m = rule[FOUR[x]][m]
                x = (x + (1 if m % 2 else -1)) % 4
            assert seen[x, m] == 0                              # every step can be undone, so the walk closes where it began
            mean = Fraction(sum(got), len(got))
            total += mean
            worst = mean if worst is None else min(worst, mean)
        assert total == 4 * marks and worst <= 1
        ways += 1
print(f"  {ways:,} habits whose steps inside can all be undone: from everywhere together each finds exactly the mean, and none of them")
print("  does better than the mean from its worst start (`nobody_beats_the_mean_from_everywhere`).")


# ---------------------------------------------------------------- 5. whose notes are they?
def least_store(food, turn, s, burn, gain, steps=400):
    """the least one needs in store to go on for ever; None if nothing is enough"""
    left = low = 0
    for _ in range(steps):
        left += gain * food[s[0]] - burn
        low = min(low, left)
        s = step(food, turn, s)
    return -low if left > 0 else None


head("5. Two alike at the same place. At each step one eats 4 for each helping and burns 5")
A, B = (1, 1, 2), (1, -1, 0)
for who, turn in (("turn when it was better before", LOOK_BACK), ("never turn", STONE), ("always turn", TURNS)):
    need = [least_store(FOUR, turn, s, 5, 4) for s in (A, B, (A[0], A[1], B[2]), (B[0], B[1], A[2]))]
    say = [f"goes on for ever from {n} in store" if n is not None else "runs out, whatever it has in store" for n in need]
    print(f"  Two who {who}. With its own note the one {say[0]}, the other {say[1]}.")
    print(f"    With the notes exchanged the one {say[2]}, the other {say[3]}.")
    assert need == {LOOK_BACK: [1, 1, 7, 7], STONE: [None] * 4, TURNS: [1, None, 1, None]}[turn]
print("  So with anything from 1 to 6 in store the first two go on for ever, and the exchange ends both (`exchange_their_notes`).")
print("  The others keep the same notes and never look at them. Some of them last and some do not, and for none of them does the")
print("  exchange change anything (`who_does_not_look_does_not_care`).")


# ---------------------------------------------------------------- 6. every small ring
def rings(n, most):
    """every ring of n places that is not the same everywhere; turned round or seen in a mirror it counts once"""
    for f in itertools.product(range(most + 1), repeat=n):
        if len(set(f)) > 1:
            turned = [f[i:] + f[:i] for i in range(n)]
            if f == min(turned + [t[::-1] for t in turned]):
                yield f


def tops(f):
    """stretches of places that are better than what lies on either side"""
    n, c = len(f), 0
    for i in range(n):
        if f[i] != f[i - 1]:
            j = i
            while f[(j + 1) % n] == f[i]:
                j += 1
            c += f[i - 1] < f[i] > f[(j + 1) % n]
    return c


def settled(food, turn):
    """all states that somebody is still in after a long time"""
    now = set(starts(food))
    while True:
        then = {step(food, turn, s) for s in now}
        if then == now:
            return sorted(now)
        now = then


def found(food, turn, s, steps):
    g = 0
    for _ in range(steps):
        g += food[s[0]]
        s = step(food, turn, s)
    return g


head("6. Every ring of three to seven places with 0 to 3 to eat")
beats, reach, exchange, stone, worlds = Counter(), Counter(), Counter(), Counter(), Counter()
for n in range(3, 8):
    for f in rings(n, 3):
        one = tops(f) == 1
        worlds[one] += 1
        mean = Fraction(sum(f), n)
        for h in HABITS:
            got = [mean_for_ever(f, habit(h), s) for s in starts(f)]
            beats[h, (sum(got) > mean * len(got)) - (sum(got) < mean * len(got))] += 1
        home = settled(f, LOOK_BACK)
        reach[one] += {f[x] for x, _, _ in home} >= {max(f)} and all(
            max(f[y[0]] for y in itertools.accumulate(range(2 * n), lambda s, _: step(f, LOOK_BACK, s), initial=s)) == max(f) for s in home)
        for turn, count in ((LOOK_BACK, exchange), (STONE, stone)):
            own, cost = settled(f, turn), 0
            for p, q in itertools.combinations(own, 2):
                if p[2] != q[2]:
                    mixed = (p[0], p[1], q[2]), (q[0], q[1], p[2])
                    d = sum(found(f, turn, s, 12 * n) for s in (p, q)) - sum(found(f, turn, s, 12 * n) for s in mixed)
                    cost += d
                    count["pair", one, (d > 0) - (d < 0)] += 1
            count["world", one, (cost > 0) - (cost < 0)] += 1
print(f"  {sum(worlds.values()):,} worlds, {worlds[True]} with one top and {worlds[False]:,} with more. Against the mean, over all starts:")
for h in HABITS:
    print(f"    {named(h):52s} better in {beats[h, 1]:>5,}, as good in {beats[h, 0]:>5,}, worse in {beats[h, -1]:>5,}")
print(f"  Looking back, one ends up at the best place from every start in {reach[True]} of the {worlds[True]} worlds with one top,")
print(f"  and in {reach[False]} of the {worlds[False]:,} with more: there one can get stuck at a lesser top.")
print("  Exchange the notes of two who look back and have walked for long. Together they then find")
for one in (True, False):
    e = [exchange["world", one, s] for s in (1, 0, -1)]
    print(f"    {'one top:   ' if one else 'more tops: '} less in {e[0]}, as much in {e[1]}, more in {e[2]} worlds;"
          f" pairs that gain: {exchange['pair', one, -1]:,} of {sum(exchange['pair', one, s] for s in (1, 0, -1)):,}")
print(f"  Exchange the notes of two who never turn: something changes for {stone['pair', True, 1] + stone['pair', True, -1] + stone['pair', False, 1] + stone['pair', False, -1]}"
      f" of {sum(v for k, v in stone.items() if k[0] == 'pair'):,} pairs.")
print("  So in these worlds a foreign note never helps where there is one top. Where there are more, it can free someone who is stuck.")
assert exchange["pair", True, -1] == 0 and reach[True] == worlds[True]
assert all(k[2] == 0 for k in stone)
CLIFF = (30, 29, 28, 27, 26, 0)
look = [mean_for_ever(CLIFF, LOOK_BACK, s) for s in starts(CLIFF)]
mixed = [found(CLIFF, LOOK_BACK, (1, 1, k), 72) for k in (30, 0)]
print(f"  None of this is a law for every world. Put a cliff next to the best place, {CLIFF}: looking back then finds")
print(f"  {float(sum(look) / len(look)):.2f} on average and the mean is {sum(CLIFF) / 6:.2f}. And a foreign note helps: {mixed[1]} instead of {mixed[0]} in 72 steps.")
assert sum(look) / len(look) < Fraction(sum(CLIFF), 6) and mixed[1] > mixed[0]

# ---------------------------------------------------------------- 7. same or different by adding up
head("7. Same or different by adding up")
random.seed(1)
hits = 0
for _ in range(200_000):
    a, b, edge = [random.gauss(0, 1) for _ in range(2)], [random.gauss(0, 1) for _ in range(2)], random.gauss(0, 1)
    hits += all((a[x] + b[y] > edge) == (x != y) for x in (0, 1) for y in (0, 1))
print(f"  200,000 random pairs of weights, each with a random edge: {hits} tell same from different (`same_or_different_must_meet`).")
assert hits == 0


# ---------------------------------------------------------------- 8. yesterday and tomorrow
def mul(a, b):
    n = range(len(a))
    return [[sum(a[i][k] * b[k][j] for k in n) for j in n] for i in n]


def tells(w, jump, note, world, later):
    """how much (in bits) the note tells of where the world is after the jumps, or was before them"""
    joint = Counter()
    for x in range(len(w)):
        for y in range(len(w)):
            joint[note[x], world[y]] += w[x] * jump[x][y] if later else w[y] * jump[y][x]
    left, right = Counter(), Counter()
    for (a, b), p in joint.items():
        left[a] += p
        right[b] += p
    return sum(p * math.log2(p / (left[a] * right[b])) for (a, b), p in joint.items() if p > 0)


head("8. What a note tells of yesterday and of tomorrow")
gaps = {True: [], False: []}
for trial in range(2000):
    balanced = trial % 2 == 0
    n = random.randint(3, 5)
    if balanced:                                                # what goes from x to y is as much as what comes back
        flow = [[0.0] * n for _ in range(n)]
        for x in range(n):
            for y in range(x + 1):
                flow[x][y] = flow[y][x] = random.random()
        w = [sum(r) for r in flow]
        jump = [[flow[x][y] / w[x] for y in range(n)] for x in range(n)]
    else:
        jump = [[random.random() ** 3 for _ in range(n)] for _ in range(n)]
        jump = [[v / sum(r) for v in r] for r in jump]
        w = [1.0] * n
        for _ in range(3000):
            w = [sum(w[x] * jump[x][y] for x in range(n)) for y in range(n)]
    w = [v / sum(w) for v in w]
    many = jump
    for _ in range(random.randint(0, 3)):
        many = mul(many, jump)
    note, world = [[random.randrange(2) for _ in range(n)] for _ in range(2)]
    gaps[balanced].append(abs(tells(w, many, note, world, True) - tells(w, many, note, world, False)))
for balanced in (True, False):
    g = sorted(gaps[balanced])
    print(f"  {'in balance' if balanced else 'out of it '}: {len(g):,} networks, the two differ by at most {g[-1]:.1e} bits, usually by {g[len(g) // 2]:.1e}")
assert max(gaps[True]) < 1e-12 < sorted(gaps[False])[500]
print("  In balance a note tells as much of tomorrow as of yesterday, and only there (`balance_iff_notes_tell_both_ways`).")
print(f"\nAll counts agree with the theorems. {time.time() - START:.0f} seconds.")
