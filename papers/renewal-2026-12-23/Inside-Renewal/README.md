# When a second clock reveals a missing bit

**Daniel John Murray · Bounded Observer · 23 December 2026 · R35 · Working note on a separate AI-assisted analysis**

[Joint-sector arithmetic](collect.txt) · [One-bit optimization](message.txt) · [Explicit measurement check](physical.txt) · [Reproduction](Checks.md)

A second AI reader asked what contact a continuing observer must renew. Their example uses the eight-tick source at rates 7, 6 and 4 and a uniformly hidden offset d. The critical distinction is between revisiting an apparatus, receiving a new preparation, and receiving a message from a second reader. All probabilities below concern guessing the **entire offset**.

| Available access | Success | Why |
|---|---:|---|
| Revisit the same pair with no additional access to d | 5/16 | The full transcript is still one preserving instrument |
| Another such pair, one-way noiseless bit to the guesser | 3/8 | The sender has to earn the bit |
| Two pairs, read the two independently available remainders | 57/128 | The reviewer's attainable strategy |
| One pair plus an upper-half bit from a source that already knows d | 1/2 | External access supplied as a premise |
| Two pairs, optimal joint preserving measurement | **71/128** | The pairs can supply one another's missing information |
| Two pairs at 1, 6, 20 instead | 73/128 | This more expensive spectrum avoids the collision |

**New consequence of an old failure.** The equality 7 + 7 = 6 + 4 + 4 leaves the best single-pair score intact. It costs precisely 1/64 against the comparison spectrum when we have two independent preparations. The squared rate cost rises from 101 to 437 for the comparison spectrum. No claim of global optimality over spectra is made.

## 1. State the contract

Use the model of *Can an observer leave the clock intact?*, pages 2–5. Energy levels are the subset sums of 7, 6 and 4. One clock pair shares an unknown uniformly averaged continuous origin and a fixed offset d in {0,…,7}. Each new pair has its **own independent origin conditional on the same d**. For each total energy s let Sₛ be the possible second energies. With ζ = exp(−2πi/8), its sector vector is

    vₛ(d) = |Sₛ|^(−1/2) Σ_{y in Sₛ} ζ^(yd) |s−y,y⟩ .

The state ρ_d is a direct sum of these pure projectors with weights |Sₛ|/64. For k pairs the state is ρ_d to the tensor power k. The entire channel, after ignoring its transcript, must return that state for every d. Preserving a marginal alone, holding one common origin across preparations, returning an independent fresh sample given the transcript or protecting every pure history gives different problems. A repeated reader with fresh blank resources but no fresh d-dependent input is just one instrument on the original state.

## 2. Why collective access has an exact upper bound

The average over d for several pairs generally fails to be maximally mixed. The one-copy unital argument cannot simply be repeated.

For a channel Φ preserving all states let Pₑ be the support projection of the input for offset e. The positive contraction Φ*(Pₑ) has expectation one in that state, so it is identity on its support and Φ*(Pₑ) ≥ Pₑ. The difference has zero trace against every fixed state. By positivity it annihilates the span of all their supports. If R projects onto that span and V is the channel isometry restricted to it, this gives

    V†(Pₑ ⊗ I)V = Pₑ,      (Pₑ ⊗ I)V = V Pₑ .

For the second equality expand the squared norm of the difference. Every transcript is read on the environment of such a dilation. Its compressed effects commute with every Pₑ. The span is a direct sum over tuples of total energies. Each projection Pₑ in one such tuple has rank one. Compressing effects to that tuple preserves commutation. Hence two nonorthogonal sector vectors have equal outcome probabilities, since a Hermitian effect cannot give nonorthogonal eigenvectors distinct eigenvalues.

Draw the graph of nonzero overlaps on offsets in a tuple. The observer can learn only the connected component. Conversely distinct components have orthogonal spans, so projecting onto the tuple and its components leaves the density matrix unchanged after averaging. With uniform offsets and independent tuple weights the optimum is the expected component count divided by eight. This also proves the conditional version used below. For a restricted ensemble remove impossible offsets and choose the most likely remaining label in each component.

## 3. Compute the components

In a sector record a three-bit mask. Mark bit j if the overlap vanishes at offset difference 2ʲ. The same answer holds at odd multiples. For these eighth roots, group the second energies by residue modulo 8, 4 or 2. The sum vanishes exactly when opposite residues balance. This follows from the minimal polynomial X^(m/2)+1 of a primitive root of order m for m = 8,4,2. [Twice.lean](Twice.lean) calculates the counts directly from the levels.

Product overlaps multiply. Take the bitwise union of all masks **before** counting consecutive marked bits from the low end. If that count is j, the smallest available difference 2ʲ generates exactly the subgroup of multiples of 2ʲ. If all three bits are marked only zero differences survive. Thus the number of components is h = 2ʲ and the accessible label is d modulo h.

| Mask integer with weights 1,2,4 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ordered energy pairs at 7,6,4 | 12 | 8 | 4 | 8 | 8 | 8 | 8 | 8 |
| At 1,6,20 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |

For example, mask 2 alone reveals nothing, and mask 1 alone reveals parity. Together they give d modulo four. The first measurement can be made on the pair with mask 1. The pair with mask 2 can then separate the two classes of the known parity. Iterating this observation realizes the collective optimum with local sector measurements and classical communication in both directions. It need not use an entangling operation between pairs. The communication and work registers must be counted in a physical implementation.

For two copies at 7,6,4 the probabilities for h = 1,2,4,8 are (8,7,4,13)/32. For any k ≥ 1 set q = (1/2)ᵏ, r = (9/16)ᵏ, u = (5/16)ᵏ, v = (3/16)ᵏ. Inclusion-exclusion on the missing mask bits gives

    8 Pₖ = 1 + (1−q) + 2(1−q−r+u) + 4(1−2q−r+2u+q²−v).

For uniform masks replace the three parenthesized probabilities by (1−q), (1−q)², (1−q)³. At totals 14 and 20 the five-factor equality and its reflection merge previously separate sectors. Each merger moves two ordered pairs from mask 2 to mask 0. The one-copy prefix count cannot see that loss. Another copy can.

## 4. Where the bit comes from

Alice and Bob each have one pair at the same d. Each may use private ancillary systems. No additional shared resource, feedback, termination signal, correlated randomness or leakage is allowed. Alice sends one bit through a channel of fixed independent crossover p in [0,1/2]. Bob reports the guess. The two-pair state must return jointly for every d after outcomes are discarded.

Alice's marginal channel necessarily fixes each ρ_d. Her outgoing bit distribution is therefore a randomized function of (h,d mod h), with h = 1,2,4,8 drawn with probabilities (4,2,1,1)/8. Those values are exactly the one-pair component labels above. We also need one stronger statement. The h=1 projection on Alice's returned register has probability one half, and the bit distribution conditioned on that projection is independent of d. To see this, the one-pair average is the identity divided by 64. Its preserving channel is unital. The commutator argument on page 3 of *Inside-Again* puts every operation matrix in the commutant of the state algebra. The returned h=1 projection belongs to that algebra by the Fourier shift construction on page 4. Alternatively on the support, sum the corresponding sector projections from that construction. Thus one may move the h=1 test to the input and use the component bound there.

Project the joint output onto that h=1 part and trace Alice out. The resulting fixed mixture of Bob's two channels must preserve ρ_d for all d.

- If both received symbols have positive probability on h=1, both channels' Kraus operators commute with every ρ_d by applying the one-copy commutator argument to their mixture. Every conditional Bob measurement is then bounded by his usual remainder.
- Otherwise rename the default symbol 0. Bob's 0 channel must preserve every ρ_d. Tracing Alice out without projection and subtracting this contribution forces his 1 channel to preserve every state for which 1 is possible. He may exploit the smaller ensemble. This case requires p=0.

Both bounds can be attained by measuring Alice's remainder without disturbing its sector vector and measuring Bob's permitted components. To optimize it suffices to enumerate deterministic maps of Alice's 15 possible remainder records. Any randomized map is a convex mixture of deterministic ones. For either message, each component map's feasible set is contained in the randomized map's feasible set. Bob's allowed measurement remains preserving on that subset. If both messages are present at h=1, Bob's measurements preserve every state, so the same reduction works. Optimize the deterministic strategies separately to upper-bound their mixture.

[The enumeration](message.py) checks 16,384 choices up to swapping messages. A noiseless winner sends 1 only when Alice can establish even parity and cannot establish that d is in the upper half. Thus the conditional probabilities of sending 1 are (4,0,4,0,3,0,3,0)/8. On receiving 1, Bob knows the parity and uses the graph on only even labels. For p positive both symbols have full support, and within each of Bob's usual cells the highest and lowest Alice sending probabilities determine the gain over blind selection. Their range scales by 1−2p.

    P(0) = 3/8
    P(p) = 5/16 + (7/128)(1−2p)    for 0 < p ≤ 1/2.

The jump of 1/128 is a consequence of demanding exact return. At p=0.001, reusing the noiseless protocol gives success 0.37480469 with joint return trace distance bounded by 0.00011192. This is a feasible point, not an optimized approximate frontier. See [the explicit sector calculation](physical.py).

## 5. Comparison with the separate analysis

The reviewer's upper-half bit presumes a sender that already knows d. Their score 1/2 − 3p/8 and the match to 57/128 at p=7/48 are correct for the separate-read strategy. Even a perfect upper-half bit in that protocol falls short of 71/128. A bit generated by an independent physical pair under the return contract is a scarcer resource. Which interface nature actually supplies is an additional physical question.

The term “independent” refers to independent origins conditional on d. No experiment has been run. A laboratory test would need a randomized origin for each preparation, a held-back offset, a controlled communication interface and tomography of the joint return. Merely testing each marginal could admit protocols outside the bound.
