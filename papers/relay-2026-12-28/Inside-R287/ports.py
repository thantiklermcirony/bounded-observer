"""R287. All short comparisons in one fixed schedule with a one-pair buffer.

Use one stationary run of 2S+5 raw contacts, then independently prepare
another run for statistics. No independence between contacts is needed.
The two paired slots per cell are u=00, h=01, k=10, d=11. Write
P(v,w) for projection onto (|v>-|w>)/sqrt(2), with identity on any
unused suffix. All comparisons below are unconditional probabilities.
Skip means a zero for that comparison, never a smaller denominator.

One local fermionic operation
-----------------------------
Every final difference has two active pair slots, one occupied and
one empty, in opposite orders. Any other slots of the two cells are
spectators with the same prescribed occupations on both words. Read
the spectators in the occupation basis. Only if they agree with the
prescription, compare the active slots. Keep one active slot intact
from the first cell until the second arrives, then apply the same
balanced real Hadamard to the two A modes and to the two B modes.
Flag a mismatch between their two occupied-port sets. Equivalently,
write L=A_l^dagger B_l^dagger and R=A_r^dagger B_r^dagger. Then L+R
is unchanged, whereas L-R becomes a sum of crossed pairs. Empty and
full never mismatch. This implements precisely the minus projector on
the paired code. All hops mix equal energies. Reordering a whole pair
across paired spectators or other paired contacts gives positive sign.
Known delays and phase conventions must be aligned in both arms.

This assumes the four-letter emitted alphabet. With possible unpaired
states one must first resolve paired versus off-code without revealing
the pair bits on pass. The passive mismatch alone is not that filter.
No high-charge cutoff or separate readout of a stored active bit is
allowed before mixing.

Schedule
--------
1. Reserve the first 2S+1 contacts. Compare the two slots of the first
cell. Total count one gives the h versus k test. Count zero identifies
a=u, count two identifies a=d. In the latter two cases let b be the
opposite extreme and do the following when S>=1.

The two words at index j are a^j b^(j-1) followed by ba versus hh.
At j=1 do NOT read the whole second cell. Read its common spectator
for b and h. The passing subspace is exactly {b,h}, leaving the
j=1 interference intact. Compare its active slot with the next one's
if that one's spectator is also correct. On spectator failure the
second cell is a or k. Resolve these, continuing only for a.

For j>=2 read the length j of the initial a run, stopping if above S.
The first non-a must be b and the full b run in the required common
prefix has length j-1. Check those j-1 prescribed letters, without
looking ahead into the active pair. Now compare ba with hh as above.
In particular j=2 and j=1 cannot interfere with one another. The
shorter j on a fixed side requires b or h at j+1, whereas any longer
one requires a there. All 2S+1 projectors in this part therefore have
orthogonal word support. The routing measurements preserve each required
coherence and give its probability, even for a state entangled with the
rest. All unused contacts in the reservation are ignored.

2. Use the next two cells for hu versus uh, and the final two for hd
versus dh. Each uses one active slot per cell. Count how many h letters
occur on these four contacts as well. For a comparison with a, when
both spectators match, the possible letters are {h,a}. The conserved
total of the two active bits is the number of h for a=u and its
complement in two for a=d. With a wrong spectator read occupations
without mixing. Thus the h count commutes with the actual readout,
and its expectation divided by four is the stationary p_h. Earlier
measurements may disturb conditional states. The later marginals are
unchanged when summing all earlier outcomes, with no feedback into
the source. The fixed locations of the later tests matter.

Resources
---------
This deterministic schedule uses one fixed balanced coupler setting
with classical switching of ports, timing and bypasses. If runs must
be short, the three reservations can instead use separate stationary
preparations. The coherent register across any cut is at most one
paired slot, two fermionic modes with a two-dimensional occupied code
and charge width one. Raw contacts, number detectors, a delay and
classical records are real resources. Clock, run length, branch, flag
index and h count need O(log(S+2)) live classical bits if the record
is processed online. The sample totals are separate.

One coherent pair is necessary for an exact cross-contact minus
projector on arbitrary inputs. For a refined first-step map K and
the continuing effect F, exactness on the range and kernel of P implies
F(K tensor I)=(K tensor I)P. This follows from positivity of F and
I-F and summing the nonnegative errors over the refinements. Thus
K^* K tensor I commutes with P. Acting on its rank-one ray forces K
to be a scaled isometry on the two first letters, or zero there.
Some branch is nonzero. Under charge conservation dephase any initial
reference by covariance of P and refine by discarded charge. Those
letters differ by one charge, which must persist across the cut. If
both hu/uh and hd/dh were required on the SAME two contacts, the two
arguments share h and force a scaled isometry on u,h,d, width two.
Separating them avoids this. This lower bound concerns exact specified
effects on arbitrary states, not all possible identification schemes.

Statistics
----------
Let q be the probability of any flag in the whole schedule. Then
max p_i <= q and sum p_i <= 3q for the 2S+3 desired probabilities.
On n independent identically prepared runs with no flags, the one-sided
upper confidence limit for q is 1-alpha^(1/n) at level 1-alpha. This
simultaneously covers all p_i without a factor for S. If a flag occurs
that all-dark rule is inapplicable. For arbitrary observations the
bounded sample means of all 2S+3 flags and the h fraction have joint
additive radius sqrt(log(2(2S+4)/alpha)/(2n)) by Hoeffding and union.
A known additive systematic bound must be added. For example, with
certified per-test sensitivity at least eta>0 the all-dark limit on
each true rate is divided by eta. Include failed acquisitions or
declare an inconclusive run under a prespecified sampling plan.

Stationarity alone gives no independent-run guarantee. A width-zero
source may draw a hidden sign once and emit (h +/- k)/sqrt(2) forever.
With negative sign probability b, the first comparison has rate b but
the chance of seeing no flags over arbitrarily many windows is 1-b.
Independent preparations must reset hidden memory too, or a separate
dependence bound is needed. Exact zeros cannot be certified by finite
sampling. Selecting a ladder from p_h assumes the exact classification
or a separate stability estimate. The last table gives the cost of
resolving the adjacent pure-ladder rate gap by this simple estimator.
It does not resolve arbitrary mixtures with infinitesimal weights.
"""

from itertools import combinations, product
from math import ceil, cos, log, log1p, pi, sqrt

import numpy as np


BITS = dict(zip("uhkd", product((0, 1), repeat=2)))


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=2e-12, atol=2e-12)


def ports():
    # Signed determinants in order A_l,B_l,A_r,B_r. Within the paired
    # code this checks all matrix elements, including relative phase.
    mixer = np.kron(np.array([[1, 1], [1, -1]])/sqrt(2), np.eye(2))
    code = [(), (0, 1), (2, 3), (0, 1, 2, 3)]
    effects = np.zeros((2, 4, 4))
    for count in range(5):
        for modes in combinations(range(4), count):
            row = np.array([np.linalg.det(mixer[np.ix_(modes, col)])
                            if len(col) == count else 0 for col in code])
            match = all((j in modes) == (j+1 in modes) for j in (0, 2))
            effects[int(not match)] += np.outer(row, row)
    minus = np.array([0, 1, -1, 0])/sqrt(2)
    close(effects[1], np.outer(minus, minus))
    close(effects.sum(axis=0), np.eye(4))


def active(letter, extreme):
    # Slot where h and this extreme differ. Other slot is the spectator.
    bit = int(extreme == "u")
    return (BITS[letter][bit] if BITS[letter][1-bit] == BITS["h"][1-bit]
            else None)


def long_path(word, size):
    """Return the recorded flag channel, signed input arm and unused suffix."""
    a = word[0]
    if a in "hk":
        return "hk", 1 if a == "h" else -1, word[1:]
    if not size:
        return
    b = "d" if a == "u" else "u"
    j = 1
    if active(word[1], b) is None:
        if word[1] != a:
            return
        j = 2
        while j <= size and word[j] == a:
            j += 1
        if j > size or word[j:2*j-1] != b*(j-1):
            return
    x = active(word[2*j-1], b)
    y = active(word[2*j], a)
    if x is not None and y is not None and x != y:
        return (a, j), (1 if x else -1), word[2*j+1:]


def check_long(size):
    terms = {"hk": ("h", "k")}
    for a, b in (("u", "d"), ("d", "u")):
        for j in range(1, size+1):
            prefix = a*j+b*(j-1)
            terms[a, j] = (prefix+b+a, prefix+"hh")
    # Every fixed suffix labels an independent two-arm row. Check all
    # columns of those rows, rather than sampling sources or phases.
    length = 2*size+1
    arms = {key: [0, 0] for key in terms}
    for bits in product(BITS, repeat=length):
        word = "".join(bits)
        result = long_path(word, size)
        if result is None:
            continue
        key, sign, tail = result
        arm = 0 if word == terms[key][0]+tail else 1
        assert word == terms[key][arm]+tail
        expected = -1 if key != "hk" and key[0] == "d" else 1
        assert sign == expected*(-1)**arm
        arms[key][arm] += 1
    for key, (v, w) in terms.items():
        assert len(v) == len(w)
        assert arms[key] == [4**(length-len(v))]*2
    return 4**length


def check_short():
    for a in "ud":
        tested = set()
        for l, r in product(BITS, repeat=2):
            x, y = active(l, a), active(r, a)
            if x is None or y is None:
                continue
            nh = x+y if a == "u" else 2-x-y
            assert nh == (l+r).count("h")
            if x != y:
                tested.add(l+r)
        assert tested == {"h"+a, a+"h"}


def dark(error, alpha):
    n = ceil(log(alpha)/log1p(-error))
    assert n*log1p(-error) <= log(alpha) < (n-1)*log1p(-error)
    return n


def hold(size):
    return 1/(4*cos(pi/(2*(size+2)))**2)


def main():
    ports()
    check_short()
    total = sum(check_long(s) for s in range(5))
    print(f"Signed beam splitter, both short tests and {total} long words verified.")
    print("95% joint plan, half of the error budget on each bound.")
    n1 = dark(0.001, 0.025)
    n2 = ceil(log(2/0.025)/(2*0.005**2))
    print(f"Zero flags for max rate <=0.001  {n1} independent runs")
    print(f"Hold fraction within 0.005      {n2} independent runs")
    print(f"Same schedule for both          {max(n1, n2)} independent runs")
    print("Pure neighbors only, 95% hold radius one third of the gap.")
    print(" S  tests  contacts/run     hold gap     sufficient runs")
    for s in (1, 2, 4, 8, 16):
        gap = hold(s-1)-hold(s)
        n = ceil(log(40)/(2*(gap/3)**2))
        print(f"{s:2} {2*s+3:6} {2*s+5:13} {gap:12.8f} {n:19}")


if __name__ == "__main__":
    main()
