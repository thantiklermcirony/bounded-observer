# The price of a conclusive event

**Daniel John Murray · Bounded Observer · R339 · Restricted minimum and reset accounting**

[Guide](README.md) · [Signed preparation](Clicks.md) · [Combinatorial checks](resources.py) · [Output](resources.txt)

How many copies of an unknown $D$-level generator are required for one outcome that is impossible on every passing spectrum and possible on every failing spectrum? This asks for a single event of positive probability. Testing a relation among **separately estimated probabilities** is a different task.

## 1. An exact copy threshold

For even $D=2m\ge4$ the minimum is **$m+2$ copies** under the following restrictions.

* In an energy basis, operations may depend on the energies of the occupied labels only. They preserve the multiset of those labels. Couplings to a slot's generator, permutations, and arbitrary pointer dynamics independent of the unknown spectrum satisfy this promise. Products, coherent controls and intermediate measurements using these operations are allowed. There is no oracle for the mean, trace, determinant or an unoccupied level.
* Probabilities are sums over the occupation sectors. This holds if all final effects preserve occupations, or if the preparation is block diagonal across occupations. Preparation and readout cannot carry advance information about the missing energies. Any postselection must be counted as part of the joint event.
* All scalar spectra and all two-energy spectra with equal multiplicities must have zero event probability. All other spectra must have strictly positive probability. There is no accuracy floor demanded of that probability.

**Lower bound.** Choose two energies of multiplicities $m+1,m-1$. For $r\le m+1$ take any occupied sector. If it samples only one energy, a scalar spectrum agrees on the sector. If it samples both, it uses at most $m$ distinct indices from either group. Complete the unseen entries to equal multiplicities in the same basis. In both cases a passing spectrum agrees with all actions in that sector. Its event probability is zero, so every nonnegative sector contribution is zero. This holds in particular for the sector under consideration. Summing shows the unbalanced spectrum is invisible. Using a different passing completion for each sector is legitimate precisely because the event is a zero of a sum of nonnegative numbers.

**Construction.** Use $r=m+2$ slots and prepare the maximally mixed state on their alternating subspace, $\Pi_r/\binom D r$. An energy-basis measurement would sample an ordered tuple of distinct indices uniformly. Compare the first slot with each other slot using commuting pointer flips driven by $H_1-H_j$. Use the two strengths $g,\sqrt2g$ from [Clicks](Clicks.md) at each comparison and require at least one flip in **every** comparison. Scalar drift can be taken large enough to make individual copy rates positive. At any time $t>0$ this event has positive probability on a tuple precisely when every other slot has energy different from the first.

A level with multiplicity $k$ has $D-k$ alternatives. It can lead such a tuple precisely when $D-k\ge m+1$, or $k\le m-1$. Thus the event is impossible exactly when every occupied energy level in the spectrum has multiplicity at least $m$. These are precisely the scalar and balanced cases. With a known small-angle window one pointer per comparison suffices. The short-time signal here starts at order $t^{2(m+1)}$ instead of the fourth order achievable with all $D$ slots in [Clicks](Clicks.md).

For odd $D\ge3$ only scalar spectra pass, so two copies suffice by comparing a single difference and one fails by the scalar completion argument. For $D=2$ every centered square is scalar. The classification prices copies for this particular reference-free, occupation-preserving task. It is not a universal lower bound on measurements of quantum spectra.

## 2. Preparation and its audit

The alternating projector is the signed average of all slot permutations. It commutes with the total bare generator. Applied to independent maximally mixed slots its success probability is $\binom D r/D^r$. For $D=r=4$ this is $1/256$. A coherent construction with deterministic input can instead prepare the desired alternating superposition by other means, at a cost not included in this count. For instance a pure product of the four distinct basis labels passed through the same filter succeeds with probability $1/24$.

For $r=D$, checking the alternating projection again before the hold leaves an accepted rank-one state unchanged. A failing test rejects that launch. The measurement can itself prepare the state. A separate diagnostic uses pair exchanges. Let $P_{ij}$ swap slots, and ask how often the projection $(I+P_{ij})/2$ succeeds on independently prepared audit samples. On any state with uniform random transposition failure probability $e$,

$$
1-\mathrm{Tr}(\rho\Pi_D)\le (D-1)e .
$$

**Proof.** Write $E_{ij}=(I+P_{ij})/2$ and $`L=\sum_{i<j} E_{ij}`$. Its kernel is exactly the alternating subspace because the transpositions generate the permutation group. For the sum $T$ of the three projections on a triple of slots one has

$$
T^2-\tfrac32 T=\tfrac92\Pi_{\rm sym,3}\ \ge0.
$$

Expand the products. The three diagonal transposition squares give the identity three times, and the six ordered pairs of distinct transpositions give the two three-cycles three times each. This yields the stated multiple of the six-term symmetrizer. In $L^2$, products on disjoint pairs commute and are positive. The remaining cross terms occur once in the triple sums $T^2-T$. Each projection belongs to $D-2$ triples. Hence $L^2\ge L+(D-2)L/2=DL/2$. Every positive eigenvalue is at least $D/2$, proving the bound after taking the expectation and using $\mathrm{Tr}(\rho L)=\binom D2 e$.

It is sharp. Use the $D$ orthonormal states obtained by restricting the alternating sum to permutations with the last label in position $j$, normalizing each. Transpositions act on these states by the negative of the position permutation. On coefficient lists with zero sum, $L$ acts as $D/2$ by direct summation. Mixing with the fully alternating state attains every leakage from zero to one.

On a passing spectrum the positive effect for a forbidden event annihilates the alternating line. Its false-event probability is therefore at most the leakage, without a square-root loss. This tests preparation only. It assumes trusted exchanges and stable, representative audit preparations. In a four-slot test a symmetric outcome rate below 0.001 bounds this source of false events by 0.003, before counting statistical error. Sampled rates should be replaced with an upper confidence bound.

## 3. A reversible world still needs blanks

Both carrier energy and the joint state under the static generator are well defined throughout a hold. For a coherent run with no readout, reversing the interaction uncomputes the pointer if such reversal is available. Once a result has been copied, restoring all inputs and keeping an independent permanent record is another task.

For a mixed input of rank $r_0$ on the full reusable apparatus, $n$ independently possible, perfectly distinguishable new records added in a product state with that same restored apparatus would give rank at least $nr_0$. A unitary on that closed space preserves rank. Conditional restoration to exactly the same state with a classical, decohered result and no correlations therefore needs somewhere for the lost correlations or entropy to go. A merely coherent superposition of labels is different. More generally $b$ independent retained binary results with every string possible require at least $2^b$ distinguishable record states. A reversible erasure that sends all those states to one fixed blank must send their distinctions into orthogonal environmental states, by preservation of inner products. No temperature, heat bath or cost in joules is assumed.

These bounds leave autonomous initial preparation, coupling, disposal and refresh as physical questions. A transient reliable record is studied in [Window](Window.md).
