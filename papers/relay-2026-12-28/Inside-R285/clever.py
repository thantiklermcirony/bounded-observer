"""R285. A reader attaining the sublinear-width detection order.

Result
------
Use the zero-ideal-flag model of width.py. For integer charge aperture
1 <= w <= D on the reader, Theta((D+2)^3/w) releases are necessary and
sufficient for fixed nontrivial guaranteed detection against a closed
source of aperture D. This includes the case of arbitrary neutral memory
and causal classical control. For w=o(D) use the lower bound in width.py.
For w/D bounded below use the R284 unrestricted Omega(D^2) bound. These
give the uniform order by taking subsequences of w/D. Both lower bounds
apply even to stationary rivals. The construction below permits any
initial state of the rival. Constants here are deliberately loose.

Idea. Coherently superpose two ways of producing a classical occupation
record. One simply reads the bits. The other temporarily stores up to
w particles in units of one pair, and can turn a one into a zero or
the reverse. On every record a closed source could make by direct
counting, arrange for the SECOND way to have at least nine times as
much ideal probability as the first. This can happen because these
records are rare under the ideal. No normalized rival can pay the
factor nine in amplitude squared on all such records. A comparison
of the two ways inside each record flags the resulting disagreement
without ever flagging the ideal.

One pass and its two coherent branches
---------------------------------------
Test each arriving release for membership in the paired code, flagging
the orthogonal complement. Read its two bits in order. A bit is one
occupied A,B pair or vacuum. Writing y_t=+1 for one and -1 for zero,
every direct record from the closed device satisfies

    |sum_{a<t<=b} y_t| <= d = 2D+2              for all intervals.   (1)

On complete releases the sum is twice the charge decrease. At most
two single bits need be trimmed. The paired component of any coherent
source state has support only on such records by permanent release.

Start a charge register at s=0 with levels 0,...,w. Take a neutral
branch qubit with probabilities 3/4 direct and 1/4 converted, in a pure
superposition. Keep the branch coherent. Both branches emit an output
bit on the same physical port, which is measured to give each public
y_t. On direct, the bit is unchanged. On converted, run the causal
randomized rule below using coherent square roots of its probabilities.
Keep orthogonal neutral labels of input letters and random choices
in the reader. They must not be read by any other system. This is
possible by controlled copying of basis labels, preserving phases in
the joint state. The register changes by input bit minus output bit
in occupation units. Thus these are isometries conserving charge,
with unitary completions in each sector using neutral workspace. Old
physical outputs never return. Unlimited neutral memory is allowed.
The test does not require a phase reference across different charges.

Given a particular output prefix y, define R_s as the sum of conversion
probabilities over all original input prefixes and conversion routes
giving that y and current s, conditional on using the converted branch.
Assign unit weight to EACH original bit string. Equivalently R_s is
the probability of (y,s) for independent fair input bits, divided by
2^(-length). This number is determined by the public prefix and the
rule. It may exceed one. The goal is R_0 >= 9 at the end on every y
obeying (1). Only these records need a final interference measurement.

Initialization and clearing
----------------------------
Let L=8dw and B=2L+2d. The first and last B bits are used for
initialization and clearing. Both use the following elementary fact.
To store j pairs choose j distinct ranks uniformly among ranks 1,...,L
of incoming ONES. Upon encountering any chosen rank, output a zero
and store the particle pair. Use the other bits unchanged. This is
causal and never stores more than j. For any specified output word
of length B obeying (1), at least L ones occur. Consider its prefix
ending at the (L-j)-th one. There are at least L-j-d zeros there.
Choose any j of these zeros and change them back into ones. Their
input ranks are at most L. This gives a distinct preimage and a
successful conversion with the chosen ranks. Thus the sum of weights
ending with j stored pairs on this word is at least

    choose(L-j-d,j)/choose(L,j) >= 1-j(j+d)/(L-j+1) >= 3/4.

The last bounds follow from the product and j<=w<=d/2. For j=0
use identity. The identical proof interchanging ones and zeros
clears j stored pairs. Actual rules on words lacking enough selected
ranks merely leave the partial charge in the register.

Initially choose j uniformly in 0,...,w and perform the storage rule.
Each s thus starts the middle part with R_s >= 3/(4(w+1)) on (1).
At the end apply the clearing rule separately at each charge s.
The resulting R_0 is at least 3/4 times the sum of the preceding
R_s on (1). Use orthogonal labels also for these different routes.

Balancing the middle part
--------------------------
Take an even T >= 1536 d^3/w middle bits. All positions below are
relative to the start of this part. Let z_t=sum_{j=1}^t y_j with
z_t=0 for t<=0, H=4d^2. Before seeing the next output set

    g_t = (z_(t-1) - (1/H) sum_{j=1}^H z_(t-1-j))/(8d^3).

On edge i to i+1 of the reader ladder let

    u_i = min(i+1,w-i)/(w+1)    for i=0,...,w-1,
    u_-1 = u_w = 0,    gamma_i = u_i g_t.

For gamma_i positive, if at i with an incoming one, convert to
zero and go up with probability gamma_i/R_i. For gamma_i negative,
if at i+1 with an incoming zero, convert to one and go down with
probability -gamma_i/R_(i+1). Otherwise pass the bit unchanged.
Compute R_i from the prefix BEFORE this bit. There is at most one
candidate transition for each incoming bit and level. If any required
probability is invalid, use identity on the entire step. This fallback
never occurs along (1), as proved below. All probabilities are causal
functions of the public record and current input and charge.

For a recorded one, R_s changes by -gamma_s. Indeed the input-one
route at s loses the upward weight, while the input-zero route from
s+1 supplies the downward weight. For a recorded zero, R_s changes
by gamma_(s-1). Thus after any middle prefix of r bits

    R_s(r) = R_s(0) + (u_(s-1)-u_s) P/2 + (u_(s-1)+u_s) G/2,
    P = sum_{t=1}^r g_t,          G = -sum_{t=1}^r g_t y_t.        (2)

The lagged average in g makes P small while confinement forces G to
grow. Each lag-j sum of differences of z telescopes to the last j
values, with absolute sum bound jd. Also

    -sum z_(t-1)y_t = (r-z_r^2)/2.

If b_t is the average subtracted from z_(t-1), then |b_t|<=d and
|b_(t+1)-b_t|<=d/H by (1). Summation by parts yields
sum b_t y_t >= -d^2-r d^2/H. Consequently

    |P| <= (H+1)/(16d^2) <= 17/64,
    G >= r/(32d^3) - 3/(16d).

Now u_i<=1/2 and successive u differ by at most 1/(w+1). With
w+1<=d, (2) gives R_s(r) >= (3/4-17/128-3/32)/(w+1) > 1/(2(w+1)).
Since |gamma_i|<=1/(16d^2), induction makes every required transition
valid. No assumptions about stochastic independence of y were used.
Summing (2) removes P. Using sum_i u_i>=w/4 and then clearing gives

    R_0(final) >= (3/4)[3/4 + (w/4)(48/w-3/(16d))] > 9.

Why this gives detection
-------------------------
On records satisfying (1) and ending with the register empty,
write |d_y> for the direct neutral route and |c_y> for the normalized
sum of converted neutral routes with amplitudes square roots of route
probabilities. They are orthogonal because the branch is retained.
Write R=R_0(final). Every contributing input string has the very same
total number of ones as y. The ideal product with ANY shared phase
therefore leaves a neutral vector proportional to

    sqrt(3) |d_y> + sqrt(R) |c_y>.

Flag the orthogonal unit vector

    (sqrt(R) |d_y> - sqrt(3) |c_y>)/sqrt(R+3).

All other final outcomes are unflagged. The test is exactly dark on
the ideal for each record. Knowledge of the phase and coherent access
to the public record are unnecessary. Charge is definite in this
comparison. In particular, replacing coherent route labels by ordinary
classical randomization would invalidate this proof.

For a normalized paired rival, purify if necessary and take the direct
sum over records. The direct component projected onto these flags has
norm at least sqrt(3/4) sqrt(9/12) = 3/4 since all its records obey (1).
The converted component has projected norm at most sqrt(1/4) sqrt(3/12)
=1/4 by contraction, including any nonzero final charges and other
records. The reverse triangle inequality gives flag probability at
least 1/4. Unpaired weight flags already in the local code check.
This argument holds for every conditional state of the source, so 11
successive windows reduce the miss to (3/4)^11 < 0.05 without resets.
Each window uses B+T/2 complete releases. Fresh reader memory can
start empty even after an incomplete clearing by discarding the old
register permanently. The bound prices transported charge, omitting
neutral workspace, control precision, external timing and gate count.

Optional compression of the carried memory
-------------------------------------------
The full neutral labels simplify the proof but need not cross each cut.
For a specified public prefix, retain the direct ray and one ideal
converted ray per s with R_s>0. The latter is the normalized vector of
square roots of all partial route weights with that prefix and charge.
It is known from the program. Every contributing ideal input prefix
has the public number of ones plus s. Its unknown phase is therefore
one common factor on that ray. After each step project onto this direct
sum, immediately flag the complement and coherently encode the retained
rays as single basis labels of their respective charges. Neither the
branch nor s is measured. In the next step the known inverse encoding
can be applied with fresh neutral workspace. The ideal is unchanged.
For an arbitrary paired rival the entire direct component still survives
on its unique ray for every prefix. The converted component reaching
the last comparison still has norm at most 1/2, because each inserted
projection is contractive and does not mix the branches. Thus exactly
the same reverse triangle bound applies. At most w+2 coherent dimensions
need cross a cut, with unrestricted classical records and programmed
operations. This does not bound the cost of computing those operations.

The checks below use exact fractions, direct enumeration of bit
conversions, and a numerical isometry and coherent interference test
on short words. The large stated constants are proved by the
inequalities above. No exhaustive experiment at that length is needed.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, sqrt

import numpy as np


def u(w, i):
    return Q(min(i+1, w-i), w+1) if 0 <= i < w else Q(0)


def shift(rank_count, j, word, value):
    """Sum over the possible incoming selected ranks for a fixed output."""
    n = len(word)
    total = 0
    for ids in combinations([t for t in range(n) if word[t] != value], j):
        inv = list(word)
        for t in ids:
            inv[t] = value
        ranks = [sum(bit == value for bit in inv[:t+1]) for t in ids]
        total += all(r <= rank_count for r in ranks)
    return Q(total, comb(rank_count, j))


def check_ranks():
    checked = 0
    for L in (3, 5):
        for value in (0, 1):
            for j in range(3):
                routes = {}
                for x in product((0, 1), repeat=7):
                    sites = [t for t, bit in enumerate(x) if bit == value]
                    for ranks in combinations(range(L), j):
                        if any(r >= len(sites) for r in ranks):
                            continue
                        y = list(x)
                        for r in ranks:
                            y[sites[r]] = 1-value
                        y = tuple(y)
                        routes[y] = routes.get(y, 0)+1
                for y in product((0, 1), repeat=7):
                    assert shift(L, j, y, value) == Q(routes.get(y, 0), comb(L, j))
                    checked += 1
    return checked


def update(R, g, y):
    """Enumerate the two one-bit input possibilities at each charge."""
    w = len(R)-1
    new = [Q(0)]*len(R)
    for s, mass in enumerate(R):
        up = max(0, u(w, s)*g)/mass
        down = max(0, -u(w, s-1)*g)/mass
        assert max(up, down) <= 1
        for bit, p in ((1, up), (-1, down)):
            if bit == y:
                new[s] += mass*(1-p)
            elif p:
                new[s+bit] += mass*p
    return new


def check_paths(w, d, word):
    H = 4*d*d
    z = [0]
    R = [Q(3, 4*(w+1))]*(w+1)
    P = G = Q(0)
    trail = 0
    for t, y in enumerate(word, 1):
        g = Q(H*z[-1]-trail, H*8*d**3)
        trail += z[-1]-(z[-1-H] if len(z) > H else 0)
        z.append(z[-1]+y)
        P += g
        G -= g*y
        R = update(R, g, y)
        assert abs(P) <= Q(17, 64)
        assert G >= Q(t, 32*d**3)-Q(3, 16*d)
        for s in range(w+1):
            a, b = u(w, s-1), u(w, s)
            assert R[s] == Q(3, 4*(w+1))+(a-b)*P/2+(a+b)*G/2
            assert R[s] > Q(1, 2*(w+1))
    assert max(z)-min(z) <= d
    return R


def coherent_check():
    """Shortened, independently enumerated one-register instrument.

    Warm by keeping the first input bit in the register, emitting zero.
    Run four controlled steps and then emit the stored bit, retaining
    the final input bit. This shortened model checks the interference
    and route normalization. It makes no factor-nine promise.
    """
    n = 6
    inputs = list(product((0,1), repeat=n))
    records = {}
    for x in inputs:
        routes = [((0,), x[0], Q(1), [Q(1), Q(1)])]
        for bit in x[1:-1]:
            more = []
            for y, s, mass, R in routes:
                g = Q(1 if y[-1] == 0 else -1, 4)
                p = max(0, (bit-s)*g/2)/R[s]
                for out, prob in ((bit,1-p), (s,p)):
                    if prob:
                        next_R = update(R, g, 2*out-1)
                        more.append((y+(out,), s+bit-out, mass*prob, next_R))
            routes = more
        assert sum(a for _,_,a,_ in routes) == 1
        for y, s, prob, _ in routes:
            if x[-1] == 0:
                key = y+(s,)
                assert sum(x) == sum(key)
                records.setdefault(key, []).append((inputs.index(x), prob))
    F = np.zeros((2**n, 2**n))
    for y, paths in records.items():
        R = float(sum(p for _, p in paths))
        row = np.zeros(2**n)
        row[inputs.index(y)] += sqrt(.75*R/(R+3))
        for x, p in paths:
            row[x] -= sqrt(.75/(R*(R+3)))*float(p)
        F += np.outer(row, row)
    eig = np.linalg.eigvalsh(F)
    assert eig[0] > -1e-12 and .01 < eig[-1] <= 1+1e-12
    for k in range(n+1):
        assert np.max(abs(F @ np.array([sum(x) == k for x in inputs]))) < 1e-12
    for i,j in zip(*np.nonzero(abs(F) > 1e-12)):
        assert max(abs(np.cumsum(np.subtract(inputs[i], inputs[j])))) <= 1


def main():
    print(check_ranks(), "rank preimage counts agree with direct conversion.")
    coherent_check()
    print("64-history coherent comparison, all ideal sectors dark and bandwidth one.")
    for word in product((-1, 1), repeat=8):
        check_paths(2, 8, word)
    for w in (1, 2):
        for length in (1, 2, 4):
            check_paths(w, 4, ([1]*length+[-1]*length)*60)
    print("262 exact recurrence checks, including prefixes longer than the averaging lag.")
    print("D    w    releases per window    certified final R_0 floor")
    for D,w in [(1,1),(4,1),(4,4),(16,2),(32,4),(100,9)]:
        d = 2*D+2
        L = 8*d*w
        T = 2*((768*d**3+w-1)//w)
        B = 2*L+2*d
        warm = min(Q(comb(L-j-d,j),comb(L,j)) for j in range(w+1))
        assert warm >= Q(3,4)
        gain = Q(T,32*d**3)-Q(3,16*d)
        minimum = warm*(warm+gain*sum(u(w,i) for i in range(w)))
        assert minimum > 9
        print(f"{D:3} {w:4} {B+T//2:22} {float(minimum):27.5f}")
    assert Q(3,4)**11 < Q(1,20)


if __name__ == "__main__":
    main()
