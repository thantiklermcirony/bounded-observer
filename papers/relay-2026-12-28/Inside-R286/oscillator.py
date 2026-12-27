"""R286. One reversible pass with the same paired alphabet in and out.

Result
------
In the R285 zero-ideal-flag task, for 1<=w<=D the order D^3/w is
attainable with O(log D) carried bits or qubits INCLUDING the clock.
All contacts enter and leave once in the same paired alphabet
00,01,10,11. No fresh ancillary inputs or intermediate measurements
are needed. The carrier has charges 0,...,w. All additional registers
are neutral and initialized just once. A single fixed unitary of
controller and current contact, followed at the specified horizon
by one binary measurement, suffices. The gate is allowed to depend
on D,w. This counts live state. Exact gate precision, synthesis,
static description, routing and the initial supply of contacts are
separate resources. Prior cells are never consulted again.

The mechanism is to finish a small likelihood gain, make both ideal
arms agree up to a fixed factor, then move the obsolete counter data
into later outgoing cells by a reversible change of basis. The next
gain can use clean counters. No controller forgets a block average.

Key packing operation
---------------------
Suppose at the start of a packing interval the carrier is in levels
s=0,1 and the neutral counters to be cleared form one integer
0<=r<M. Superpositions and entanglement are allowed. Do the following
on each fresh cell, identically in the two comparison arms.

The ideal charge-one letter is the symmetric combination of 01,10.
Mark its antisymmetric complement as a definitive flag. This costs
no ideal probability. For the remaining three input states use
n=0,1,2 for their charges. At total charge q=s+n equal to 0 or 3
do nothing. For q=1 or 2 there are TWO possible inputs per r, one
for each s. There are THREE output basis states per residual r'
in that sector because both physical charge-one letters are available.
Encode by integer division

    2r+s = 3r' + j,   j=0,1,2.

Use the following ordered output lists (new carrier, output bits)

    q=1   (0,01) (0,10) (1,00)
    q=2   (0,11) (1,01) (1,10).

This is an injection by division with remainder. Complete the
remaining M columns in each sector by any orthonormal complement.
Equivalently use the unused M output labels for the marked-out
input directions in the unitary completion. The flag register
itself is handled separately below. On levels above one extend by
identity. The physical paired output alphabet has not been enlarged.

At a q=1 or 2 step, r'-1 <= (2/3)(r-1). Once r<=1 it needs at most
two more such steps to reach zero. Indeed the only hold at one has
s=1 and j=0, so it sets s'=0. Intervening q=0,3 steps cannot change
s. Zero stays zero. On a direct history of a closed width-D source
there is at least one q=1 or 2 step in every D+1 consecutive cells.
Otherwise s is constant throughout them, and the incoming cells
are all 00 or all 11. Either violates the source charge range.
This argument applies on the support of the input, before any
interference. The symmetry check mixes only equal-charge letters.

Consequently a packing interval of

    E = (D+1) (2 ceil(log2 M)+2) contacts

suffices, since (2/3)^2 < 1/2. Put any still nonzero r after the
interval in the inconclusive space. This may happen on the ideal.
It cannot happen on a surviving direct source history. The carrier
may finish in either charge, with coherence. Copy that charge by
controlled XOR into a now clean neutral start bit for the next gain.

One gain
--------
Let d=2D+2, v=max(1,w-1), n=128d^2, H=4d^2, M0=n+d/2. Use
v+1 logical levels 0,...,v beginning at logical zero. The carrier
starts at s=0 initially or at s in {0,1} after packing. For w>=2
give logical j physical level s+j. For w=1 and s=1 use physical
level 1-j and reverse the occupancy convention of each incoming
and outgoing bit in the logical description. No physical particle
is created by this relabeling. A logical conserving rotation still
conserves physical charge, and the ideal phase becomes its inverse
up to the common phase. Keep the start label for this entire gain.

Direct is identity on each bit, converted performs the rotations
below. The counters are updated coherently from the outgoing bits
on BOTH arms. For each of the three stages start a separate logical
sign sum at zero with signs +1 on one and -1 on zero. Divert a
prefix with absolute sign sum greater than d into the inconclusive
space immediately after the offending bit. This never happens on a
direct rival. Every interval of complete cells has absolute sign sum
at most 2D, with at most two more signs on partial cells.

As in R285 Construction, R_j describes the squared ideal amplitude
at logical level j relative to direct on a specified surviving
outgoing bit word, excluding the prior arm weights. Start with
R_0=1, R_j=0 otherwise. In sector (j,1),(j+1,0) any nonnegative
redistribution of these two weights preserving their sum is made
by rotating their positive square roots. Do this on all sectors
simultaneously. After the bit exits, the chosen outputs for that
bit give the new R. Their phases agree within each sector since the
total charge is fixed. The sectors at the extremes have one state.
All digital counters used to choose the next rotation are functions
only of previous outgoing bits and start label. Thus this analysis
by outgoing words is valid with no measurement. Fill and clear use
the Pascal rule derived below.

1. Fill for n contacts. With o ones and z zeros thus far, use

    R_j = sum_(k=j)^v choose(z,j) choose(M0-o+k-j,k-j)
                         / ((v+1) choose(M0+k,k)).

This is the average of v+1 reversed Pascal plans starting at
logical zero and aiming at k. For each k run the clearing formula
of step 3 on holes k-j with ones and zeros interchanged. Average
the squared flows over k in each sector BEFORE rotating the one
ideal vector. There is no physical plan label. At the end the k=j
term alone gives R_j >= (1-p)/(v+1), where

    p=3v/(256d).

Indeed o,z>=n-d/2 and the worst binomial ratio is at j=v. Pair
the factors in increasing order. Each loses at most (d+v)/(M0+1)
and v<=d/2. The same loss estimate holds for clearing.

2. Integrate once for H bits. Let c be the current sign sum in
this stage. Set g=c/(8d^3) BEFORE the next sign y. Move signed
mass u_j g from (j,1) to (j+1,0), where

    u_j=min(j+1,v-j)/(v+1),    u_-1=u_v=0.

Update A by adding c and then c by adding y. After t bits,

    P=sum g=A/(8d^3),   G=-sum gy=(t-c^2)/(16d^3),
    R_j=R_j(fill)+(u_(j-1)-u_j)P/2+(u_(j-1)+u_j)G/2.

The identity for G follows by squaring c at every step. The level
changes are -u_j g on a one and u_(j-1) g on a zero. On every
surviving prefix |P|<=1/2 and G>=-1/(16d). Consequently
R_j >= (1-p-1/4)/(v+1)-1/(32d) > 1/(2(v+1)).
This exceeds |u_j g|<=1/(16d^2), proving feasibility by induction.
At H bits G>=3/(16d), so the total weight V is at least
1-p+3v/(64d) since sum u_j>=v/4.

3. Clear for n contacts. Write B_j for the individual weights just
after step 2. Now o,z count the ones and zeros within clearing.
At level j>=1 move mass j R_j/(M0-z+j) from (j,0) to (j-1,1).
Thus after any surviving prefix

    R_j=sum_(k=j)^v B_k choose(o,k-j) choose(M0-z+j,j)
                       / choose(M0+k,k).

Indeed for zero, multiply by (M0-z)/(M0-z+j). For one add the
incoming term from j+1 using Pascal's identity. These operations
are feasible because z<=M0. Terminal R_0 is at least (1-p)V and

    (1-p)(1-p+3v/(64d)) >= Rstar = 1+v/(64d).

4. On converted, divert all levels other than logical zero into
the inconclusive space. At zero rotate a fraction Rstar/R_0 of
the ideal squared amplitude into the continuing space and the
rest into the inconclusive space. Direct continues unchanged. All
active terminal carriers are back at their physical starting s.
The two active ideal vectors now differ by exactly sqrt(Rstar)
before the priors on EVERY surviving outgoing word. Their phases
agree since the initial and final charges coincide. This is a
vector identity, including the neutral counters. The start bit
distinguishes different physical starting levels. Therefore both
arms can undergo the identical packing operation, preserving that
factor even when the old word and the carrier remain entangled.

Final binary test
-----------------
Repeat K=ceil(640 d/v) gains using K-1 packing intervals. All
stages use one common pair of coherent arms. No intertrial reset
or readout is performed. The squared factor R=Rstar^K exceeds
78^2 since log(1+x)>=x/(1+x) and v/d<=1/2. With a=78 choose
initial direct and converted amplitudes (sqrt(a),1)/sqrt(1+a).
On the final active subspace accept the arm ray (sqrt(a),sqrt(R))
normalized, flag its complement. Flag all definitive flags and
accept all inconclusive records. The ideal never flags for any
phase and hence on its entire linear span.

On the active part of a purified rival write x,y for the unweighted
final vectors of the two arms. Miss there is at most

  ||a x+sqrt(R)y||^2/((1+a)(a+R))
       <= 2a (||x||^2+||y||^2)/(1+a)^2

by Cauchy and R>=a^2. Inconclusive mass comes only from converted
and has coefficient 1/(1+a), no larger. Each unweighted arm has
total squared norm at most one. Thus miss <= 4a/(1+a)^2 < 1/20.
This proof requires neither independence of trials nor a product
state on the rival. It uses only the legal support of each fresh
interval and the absence of feedback to the source.

Reversible bookkeeping
----------------------
The four numerical counters are the fill ones count, signed c,
signed A, and clearing ones count. Their ranges, with room for
the first violation, give the packed dimension including the
start bit

    M=2 (2n+1)^2 (2d+3) (2Hd+1).

Use modular additions controlled by each outgoing bit, keeping
the bit unchanged after it controls the updates. In the middle
add old c to A before changing c. The global clock supplies stage
time. Prefix rotations use their pre-step counters and act only
on the converted carrier and current bit. Any unreachable index
can use identity. No table of real values is carried. The exact
rotations are fixed controlled gates indexed by polynomially many
integer addresses, rather than operations assumed to overwrite
intermediate arithmetic in the controller.

Use one initially blank status with distinct flag and inconclusive
labels for each marking opportunity. Swap blank with that fresh
label controlled on the indicated predicate. For attenuation use
the corresponding two-state rotation, controlled also on the arm.
Predicates act on controls not changed by the mark. Earlier status
labels never enter future operations. This uses one finite register,
not a new physical ancilla per marking. The symmetric input check
in packing uses the antisymmetric projector as control before any
change of basis. Off the paired alphabet, if the physical cell is
larger, handle an unpaired input similarly and leave it unchanged.

For L=K(2n+H/2)+(K-1)E contacts, 1+16L status values suffice.
Use a clock of L+1 states. At clock t the composition of all gates
for one cell is a unitary U_t on the same registers and the cell.
The sum of |t+1><t| tensor U_t with cyclic clock shift is a single
charge-preserving unitary. All markers, carrier, clock, counters
and arms together use at most

    2(w+1) M (1+16L) (L+1)

dimensions. The base-two logarithm is O(log D). As E=O(D log D)
and v>=w/2, L=O(D^3/w). Information removed from the live counters
remains in outgoing cells. This is a one-pass construction with
an externally specified final observation, not an infinite reset
cycle for free.
"""

from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, sqrt

import numpy as np


def schedule(D, w):
    assert 1 <= w <= D
    d, v = 2*D+2, max(1, w-1)
    n, H = 128*d*d, 4*d*d
    M = 2*(2*n+1)**2*(2*d+3)*(2*H*d+1)
    E = (D+1)*(2*(M-1).bit_length()+2)
    K = (640*d+v-1)//v
    L = K*(2*n+H//2)+(K-1)*E
    dimension = 2*(w+1)*M*(1+16*L)*(L+1)
    return d, v, n, H, M, E, K, L, (dimension-1).bit_length()


def pack(s, r, n):
    q = s+n
    if q == 0 or q == 3:
        return s, r, 3*(q == 3)
    out = {1: ((0, 1), (0, 2), (1, 0)),
           2: ((0, 3), (1, 1), (1, 2))}
    next_r, j = divmod(2*r+s, 3)
    t, bits = out[q][j]
    return t, next_r, bits


def check_packing():
    for size in range(1, 20):
        images = set()
        for s, r, n in product(range(2), range(size), range(3)):
            t, a, b = pack(s, r, n)
            assert a < size and t+b.bit_count() == s+n
            assert (t, a, b) not in images
            images.add((t, a, b))
            if s+n in (1, 2):
                assert 3*(a-1) <= 2*(r-1)
        # Check the rotation on the physical input alphabet, including
        # both members of the mixed-occupation sector.
        U = np.zeros((8*size, 8*size))
        def ix(s, r, b):
            return 4*(s*size+r)+b
        for s, r, n in product(range(2), range(size), range(3)):
            t, a, b = pack(s, r, n)
            if n == 1:
                for x in (1, 2):
                    U[ix(t, a, b), ix(s, r, x)] = 1/sqrt(2)
            else:
                U[ix(t, a, b), ix(s, r, 3*(n == 2))] = 1
        for s in (0, 1):
            unused = [(t, a, b) for t, a, b in
                      product(range(2), range(size), range(4))
                      if t+b.bit_count() == s+1 and (t, a, b) not in images]
            assert len(unused) == size
            for r, z in enumerate(unused):
                U[ix(*z), ix(s, r, 1)] = 1/sqrt(2)
                U[ix(*z), ix(s, r, 2)] = -1/sqrt(2)
        np.testing.assert_allclose(U.T@U, np.eye(8*size), atol=1e-14)
    # Enumerate reachable triples. Test arbitrary legal starts, including
    # those with no mixed input letters, without enumerating all words.
    checks = 0
    for D in range(1, 6):
        for M in (2, 5, 17, 64):
            live = set(product(range(D+1), range(2), range(M)))
            for _ in range((D+1)*(2*(M-1).bit_length()+2)):
                live = {(i+1-n, *pack(s, r, n)[:2])
                        for i, s, r in live for n in range(3)
                        if 0 <= i+1-n <= D}
            assert live and all(r == 0 for i, s, r in live)
            checks += 1
    print('19 sector unitary completions and', checks, 'bounded packing tests')


def fill(v, M0, o, z):
    return [sum(Q(comb(z, j)*comb(M0-o+k-j, k-j), (v+1)*comb(M0+k, k))
                for k in range(j, v+1)) for j in range(v+1)]


def clear(V, M0, o, z):
    return [sum(V[k]*Q(comb(o, k-j)*comb(M0-z+j, j), comb(M0+k, k))
                for k in range(j, len(V))) for j in range(len(V))]


def check_pascal():
    # The two next profiles are compatible iff adjacent sector sums
    # agree, with singleton sectors fixed. This also tests compiled fill.
    count = 0
    for v in range(1, 6):
        for M0 in (6, 11):
            for o, z in product(range(6), repeat=2):
                V = [Q(j+1, v+1) for j in range(v+1)]
                for f in (lambda i,j: fill(v, M0, i, j),
                          lambda i,j: clear(V, M0, i, j)):
                    R, one, zero = f(o, z), f(o+1, z), f(o, z+1)
                    assert zero[0] == R[0] and one[v] == R[v]
                    assert all(R[j]+R[j+1] == one[j]+zero[j+1]
                               for j in range(v))
                    count += 1
    print('Exact Pascal sector identities', count)


def check_middle():
    seen = 0
    for D, w in ((1, 1), (2, 2), (4, 4)):
        d, v, n, H, *_ = schedule(D, w)
        M0 = n+d//2
        R = fill(v, M0, n+d//2, n-d//2)
        u = [Q(min(j+1, v-j), v+1) for j in range(v)]+[Q(0)]
        for signs in product((-1, 1), repeat=8):
            c, A, out = 0, 0, R.copy()
            for t, y in enumerate(signs, start=1):
                g = Q(c, 8*d**3)
                out = [mass+g*(-u[j] if y == 1 else u[j-1])
                       for j, mass in enumerate(out)]
                A += c
                c += y
                if abs(c) > d:
                    break
                P, G = Q(A, 8*d**3), Q(t-c*c, 16*d**3)
                assert all(out[j] == R[j]+(u[j-1]-u[j])*P/2
                           +(u[j-1]+u[j])*G/2 for j in range(v+1))
            else:
                seen += 1
    print('Short exact integrator checks', seen)


def main():
    check_packing()
    check_pascal()
    check_middle()
    assert Q(4*78, 79**2) < Q(1, 20)
    assert sum(Q(9**i, factorial(i)) for i in range(16)) > 78**2
    print('Sufficient budgets with static exact control')
    print(' D   w   gains   packing cells    total contacts    log2 dimension ceiling')
    for D, w in ((1, 1), (2, 1), (4, 4), (8, 3), (32, 16), (64, 64), (256, 1)):
        d, v, n, H, M, E, K, L, bits = schedule(D, w)
        p, Rstar = Q(3*v, 256*d), 1+Q(v, 64*d)
        assert (1-p)*(1-p+Q(3*v, 64*d)) >= Rstar
        assert K*(Rstar-1) >= 9*Rstar
        M0 = n+d//2
        if D <= 32:
            starts = fill(v, M0, n+d//2, n-d//2)
            assert min(starts) >= (1-p)/(v+1)
            # The least G, and either extreme of the integral P.
            u = [Q(min(j+1, v-j), v+1) for j in range(v)]+[Q(0)]
            for P in (Q(-1, 2), Q(1, 2)):
                G = Q(3, 16*d)
                V = [starts[j]+(u[j-1]-u[j])*P/2+(u[j-1]+u[j])*G/2
                     for j in range(v+1)]
                assert min(V) > 0
                assert clear(V, M0, n-d//2, n+d//2)[0] >= Rstar
        print(f'{D:3d} {w:3d} {K:7d} {E:15d} {L:17d} {bits:18d}')


if __name__ == '__main__':
    main()
