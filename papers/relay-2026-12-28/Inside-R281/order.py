"""R281. Can a bank with one state per energy emit an entangled pair?

Yes. The order of four contacts matters. This is a generic source model.

The bank starts at energy 4. Only one state exists at each energy 0..4.
A port is an empty, two-level mode used once. A0,A1 cost 1 and B0,B1
cost 3. In the time order of the emissions, the j-th pulse takes
    |e,0> to c[j,e]|e,0> + s[j,e]|e-w,1>.
The two amplitudes have squared lengths summing to one, and s vanishes
below threshold. Complete the unused column in each allowed sector to
a unitary. There are no records, extra degrees of freedom or later
contacts with the departed modes. The times and amplitudes are supplied.
The bank senses only its current energy at that tick.

For fermions give bank level e parity (-1)^e. Every pulse is even since
the costs are odd. Append emitted modes in time order, then express the
state in the fixed order A0,A1,B0,B1, multiplying by the sign of the
occupied permutation. The physical abundance of degenerate modes and
the permitted pulses are assumptions. The commuting-qubit alternative
below uses the same time-ordered coefficients without the fermion signs.

No BB or four-particle history fits. The only two-particle sectors are
AA with probability a and AB with probability r. Write M_ij for the
amplitude A_i B_j in the fixed order. All AB histories end at energy
zero, so the AB block after tracing out the bank is |M><M|, with
r = sum |M_ij|^2. Its homogeneous half-concurrence is D = |det M|.
When r>0 the conditional concurrence is 2D/r. Nonzero D is enough
to violate the R280 free-mixture test at a hard cutoff. It does not
imply that the bank stored a second state at one energy.

For any initial bank density matrix supported up to energy 4, including
coherence between levels where allowed, only level 4 can feed AB. Its
initial population multiplies the whole AB block and D, leaving the
conditional concurrence unchanged whenever the event occurs. Coherence
between initial energies is unnecessary. Coherence among indistinguishable
emission paths from the same initial energy is important.

1. Unrestricted energy-selective pulses. Number the ports of each
type in the order encountered. At AABB or BBAA the matrix M has rank
at most one. After the first two ticks there is only one bank state
on the single-emission histories of that pair. Its next amplitudes
are common to both routes. The permutation sign is also common.

At the four other orders the first two letters are of opposite types.
In this case EVERY complex M and every a>=0 with a+r<=1 are possible.
Use the leftover probability on vacuum. In fact the same construction
works for grouped orders exactly if rank M <= 1. To prove it, remove
the fermion signs and arrange the target coefficients as a matrix of
prefixes by suffixes at each cut, grouping rows by residual energy.
Each group must have rank at most one. Conversely normalized row
directions determine the future of each occupied energy. Their
coefficients along the next two child directions are the normalized
pulse amplitudes. This constructs the source by backwards factorization.
The first cut has no collisions. At the second cut mixed types give
four distinct energies. Grouped types give just the rank test above.
At the third cut the residual energy fixes the parity so only one
last bit is compatible with an even total particle count. No further
constraint remains. Hence the sharp D at a fixed a,r is r/2 for mixed
first contacts, and zero otherwise. One sufficient mechanism for a
unit-probability Bell pair is a balanced first contact and a second
contact emitting exactly when the first emitted. The two later ports
emit whenever affordable. This needs one energy-selective decision.

2. A stricter rule. At every affordable level of the same port choose
the SAME real nonnegative c,s, and below threshold leave the bank
unchanged. Let x,y be the firing probabilities of A0,B0 respectively
and z,w those of the third and fourth ports. Define
    H = sqrt(x(1-x)y(1-y) z w).
For the four orders starting with different types the exact formulas are

    order     a                    D for fermions          D commuting
    ABAB      x(1-y)z              H(1+sqrt(1-z))          H(1-sqrt(1-z))
    BAAB      x(1-y)z              H(1-sqrt(1-z))          H(1-sqrt(1-z))
    ABBA      x(1-y)(1-z)w         0                       0
    BABA      x(1-y)(1-z)w         2H                      0

Indeed the products |M00 M11| and |M01 M10| are H and H sqrt(1-z)
when A is third. When B is third both are H, since B1 cannot fire
after B0. The permutation signs of the two products differ exactly
in alternating orders. These formulas concern the stated pulse
convention. Allowing different phases changes the interference.

Sharp absolute D at fixed a, allowing single particles or vacuum.
When A is third fix z and a. Then x(1-y)=a/z implies
sqrt((1-x)y) <= 1-sqrt(a/z), attained at x=1-y=sqrt(a/z). Use w=1.
For the minus sign the maximum is sqrt(a)(1-sqrt(a)) at z=1.
For the plus sign put u=sqrt(1-z). Differentiating the remaining
factor (1+u)(1-sqrt(a/(1-u^2))) gives 1-sqrt(a)(1+u)/(1-u^2)^(3/2).
The maximum is sqrt(a) u(1+u), where a=(1-u)^3(1+u). It is attained
at x=1-y=1-u, z=1-u^2, w=1. For BABA maximize
    D^2=4(1-x)y[x(1-y)w-a].
Use w=1, y=(x-a)/(2x) to get (1-x)(x-a)^2/x. Differentiating gives
2x^2=x+a at the maximum. Thus D=2 sqrt(x)(1-x)^(3/2), attained
with y=1-x, z=(1-x)/x. All endpoint cases follow directly or by
continuity. In particular no flat commuting schedule entangles AB at
a=0. The alternating fermion schedule BABA reaches D=1/2 at a=0,
r=1, x=y=1/2 and z=w=1. Even setting every pulse to half strength
in probability gives D=1/4, a=1/16, r=9/16 for BABA.

3. What supplied the interaction? Flat time-ordered coefficients are
NOT independent free-fermion hopping. For the deterministic BABA
example the accessible bank levels are 0,1,3,4, represented exactly
by the occupations of a low and a high fermion. A spectator level 2
can be left unused. Use the six-mode order A0,A1,B0,B1,low,high and
start with both bank modes full. Rotate high into B0 with negative
balanced sine, low into A0 with positive balanced sine, then empty
high into B1 and low into A1. In just the high-to-B1 rotation multiply
the forward transfer by exp(i theta n_low), and its reverse by the
conjugate. This is one occupancy-dependent hopping phase, conserving
both energy and number. In fixed order the matrix is exactly
    M = [[-1,1],[-1,exp(i theta)]]/2.
The high annihilator sees an extra minus sign if the low mode is
occupied. At theta=0 the four pulses are passive and D=0. At theta=pi
the extra phase cancels that sign and implements the flat BABA example
on every reached input. The concurrence is |sin(theta/2)|. All four
occupation probabilities stay 1/4 throughout. This explicit realization
needs no initial energy superposition. It needs coherent paths and
one interaction beyond the passive class. It is not a claim that
fermionic statistics alone produce an entangled pair from a Slater state.
"""

from math import cos, pi, sin, sqrt

import numpy as np


COST = (1, 1, 3, 3)
ORDERS = ("AABB", "BBAA", "ABAB", "BAAB", "ABBA", "BABA")


def check(actual, expected):
    np.testing.assert_allclose(actual, expected, atol=3e-12, rtol=3e-12)


def ports(order):
    return tuple((0 if name == "A" else 2) + order[:i].count(name)
                 for i, name in enumerate(order))


def cost(mask):
    return sum(w for i, w in enumerate(COST) if mask & (1 << i))


def middle(out):
    return np.array([[out[(1 << i) | (1 << (2+j))] for j in range(2)]
                     for i in range(2)])


def scores(out):
    check(np.vdot(out, out), 1.)
    check(out[12:], np.zeros(4))
    m = middle(out)
    return np.abs(out[3])**2, np.vdot(m, m).real, abs(np.linalg.det(m))


def chronological(order, rule, fermion=True):
    """Only one angle pair per port and remaining energy. No history controls."""
    paths = {0: 1.}
    for j in ports(order):
        new = {}
        for mask, amplitude in paths.items():
            e = 4 - cost(mask)
            c, s = rule(j, e)
            assert abs(abs(c)**2 + abs(s)**2 - 1) < 1e-11
            new[mask] = c * amplitude
            if e >= COST[j]:
                sign = (-1)**((mask >> (j+1)).bit_count()) if fermion else 1
                new[mask | (1 << j)] = sign * s * amplitude
            else:
                assert abs(s) < 1e-12
        paths = new
    return np.array([paths.get(i, 0.) for i in range(16)], complex)


def physical_bank(order, rule):
    """Direct 80-state unitary pulses on ports and the five-level bank."""
    energies = np.array([cost(m)+e for m in range(16) for e in range(5)])
    state = np.eye(80, dtype=complex)[:, 4]
    for j in ports(order):
        gate = np.eye(80, dtype=complex)
        for mask in range(16):
            if mask & (1 << j):
                continue
            for e in range(5):
                c, s = rule(j, e)
                i = 5*mask + e
                if e < COST[j]:
                    gate[i, i] = c
                    continue
                k = 5*(mask | (1 << j)) + e - COST[j]
                # Bank lowering is odd, with the parity of all earlier ports
                # in canonical order. Creation on j crosses ports below j.
                phase = (-1)**(mask.bit_count() + (mask % (1 << j)).bit_count())
                s *= phase
                gate[np.ix_([i, k], [i, k])] = [[c, -np.conj(s)], [s, np.conj(c)]]
        check(gate.conj().T @ gate, np.eye(80))
        check(gate * energies[None, :], energies[:, None] * gate)
        state = gate @ state
    check(np.linalg.norm(state[energies != 4]), 0.)
    result = state.reshape(16, 5).sum(axis=1)
    check(result, chronological(order, rule))
    return result


def fit(order, target):
    """Factor the desired charged histories backwards, rejecting excess rank."""
    seq = ports(order)
    future = {}
    amplitudes = np.zeros(16, complex)
    for word in range(16):
        used = [j for k, j in enumerate(seq) if word & (1 << (3-k))]
        mask = sum(1 << j for j in used)
        crossings = sum(i > j for k, i in enumerate(used) for j in used[k+1:])
        amplitudes[word] = (-1)**crossings * target[mask]
    check(np.linalg.norm(amplitudes), 1.)
    future[0, 4] = amplitudes
    for e in range(5):
        future[4, e] = np.ones(1, complex)
    pulses = {}
    for t in reversed(range(4)):
        j = seq[t]
        if t:
            rows = amplitudes.reshape(1 << t, -1)
            for prefix, row in enumerate(rows):
                e = 4 - sum(COST[seq[i]] for i in range(t)
                            if prefix & (1 << (t-1-i)))
                if np.linalg.norm(row) < 1e-13:
                    continue
                if e < 0:
                    raise ValueError("Energy budget exceeded")
                ray = future.setdefault((t, e), row/np.linalg.norm(row))
                if np.linalg.norm(row - np.vdot(ray, row)*ray) > 1e-11:
                    raise ValueError("Different futures at one energy")
        for e in range(5):
            if (t, e) not in future:
                continue
            pair = []
            for bit, part in enumerate(np.split(future[t, e], 2)):
                child = future.get((t+1, e-bit*COST[j]), np.zeros_like(part))
                weight = np.vdot(child, part)
                check(weight*child, part)
                pair.append(weight)
            pulses[j, e] = tuple(pair)
    return lambda j, e: pulses.get((j, e), (1., 0.))


def flat(order, x, y, z, w):
    seq = ports(order)
    levels = {0: x, 2: y, seq[2]: z, seq[3]: w}
    assert len(levels) == 4

    def rule(j, e):
        p = levels[j] if e >= COST[j] else 0.
        return sqrt(1-p), sqrt(p)

    return rule


def optimum(order, a, fermion):
    if order[2] == "A":
        if fermion and order == "ABAB":
            lo, hi = 0., 1.
            for _ in range(60):
                u = (lo+hi)/2
                if (1-u)**3*(1+u) > a:
                    lo = u
                else:
                    hi = u
            u = 1. if a == 0 else (0. if a == 1 else (lo+hi)/2)
            return sqrt(a)*u*(1+u), (1-u, u, 1-u*u, 1.)
        return sqrt(a)*(1-sqrt(a)), (sqrt(a), 1-sqrt(a), 1., 1.)
    x = (1 + sqrt(1+8*a))/4
    peak = 2*sqrt(x)*(1-x)**1.5 if fermion and order == "BABA" else 0.
    return peak, (x, 1-x, (1-x)/x, 1.)


def six_modes(theta):
    """Independent number and energy preserving fermion circuit."""
    costs = (1, 1, 3, 3, 1, 3)
    energies = [sum(w for i, w in enumerate(costs) if mask & (1 << i))
                for mask in range(64)]
    numbers = [mask.bit_count() for mask in range(64)]
    state = np.eye(64, dtype=complex)[:, 48]
    for j, angle in ((2, -pi/4), (0, pi/4), (3, pi/2), (1, pi/2)):
        source = 4 + (j >= 2)
        gate = np.eye(64, dtype=complex)
        for mask in range(64):
            if mask & (1 << j) or not mask & (1 << source):
                continue
            dest = mask ^ (1 << j) ^ (1 << source)
            between = sum((mask >> k) & 1 for k in range(j+1, source))
            s = (-1)**between * sin(angle)
            if j == 3 and mask & 16:
                s *= np.exp(1j*theta)
            gate[np.ix_([mask, dest], [mask, dest])] = [
                [cos(angle), -np.conj(s)], [s, cos(angle)]]
        check(gate.conj().T @ gate, np.eye(64))
        for charge in (energies, numbers):
            check(gate * np.array(charge)[None, :], np.array(charge)[:, None] * gate)
        state = gate @ state
    check(np.linalg.norm(state[16:]), 0.)
    return state[:16]


def main():
    rng = np.random.default_rng(281)
    print("One state per energy. Four ports, no later contact with emitted modes.")
    print("Port order             targets realized       targets rejected")
    for order in ORDERS:
        grouped = order[0] == order[1]
        accepted, rejected = 0, 0
        for trial in range(12):
            target = np.zeros(16, complex)
            target[[0, 3, 5, 6, 9, 10]] = rng.normal(size=6) + 1j*rng.normal(size=6)
            if trial % 2:
                target[10] = target[6]*target[9]/target[5]
            target /= np.linalg.norm(target)
            try:
                rule = fit(order, target)
            except ValueError:
                assert grouped and trial % 2 == 0
                rejected += 1
                continue
            check(physical_bank(order, rule), target)
            accepted += 1
        assert accepted == (6 if grouped else 12)
        if not grouped:
            second = ports(order)[1]

            def decision(j, e):
                if e < COST[j] or (j == second and e == 4):
                    return 1., 0.
                if j == ports(order)[0]:
                    return sqrt(.5), sqrt(.5)
                return 0., 1.

            check(scores(physical_bank(order, decision)), [0., 1., .5])
        print("%6s                   %2d                    %2d" % (order, accepted, rejected))

    print("Flat real pulses, firing probability 1/2 on every affordable contact")
    print("order        AA         AB      fermion D    commuting D")
    for order in ORDERS[2:]:
        for idx, (x, y, z, w) in enumerate(np.vstack(([.5]*4, rng.random((100, 4))))):
            rule = flat(order, x, y, z, w)
            h = sqrt(x*(1-x)*y*(1-y)*z*w)
            for fermion in (True, False):
                a, r, det = scores(chronological(order, rule, fermion))
                if order[2] == "A":
                    check(a, x*(1-y)*z)
                    sign = 1 if fermion and order == "ABAB" else -1
                    check(det, h*(1+sign*sqrt(1-z)))
                else:
                    check(a, x*(1-y)*(1-z)*w)
                    check(det, 2*h if fermion and order == "BABA" else 0.)
                bound, _ = optimum(order, a, fermion)
                assert det <= bound + 1e-12
            if idx == 0:
                real = scores(physical_bank(order, rule))
                print("%6s    %.6f   %.6f    %.6f     %.6f" % (order, *real, det))
        for a in np.linspace(0, 1, 21):
            for fermion in (True, False):
                bound, params = optimum(order, a, fermion)
                actual = scores(chronological(order, flat(order, *params), fermion))
                check([actual[0], actual[2]], [a, bound])
    print("800 random determinant checks and 168 fixed-AA boundary checks passed.")

    print("Six fermion modes, one occupation-dependent transfer phase")
    print("theta/pi    AA          AB         D          concurrence")
    for theta in np.linspace(0., pi, 5):
        out = six_modes(theta)
        m = middle(out)
        check(m, np.array([[-1, 1], [-1, np.exp(1j*theta)]])/2)
        check(abs(m)**2, np.full((2, 2), .25))
        a, r, det = scores(out)
        check(2*det, abs(sin(theta/2)))
        print("%7.2f     %.6f    %.6f   %.6f    %.6f" % (theta/pi, a, r, det, 2*det/r))
    check(out, physical_bank("BABA", flat("BABA", .5, .5, 1., 1.)))


if __name__ == "__main__":
    main()
