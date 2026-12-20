# The area correction and the claims that depend on it

[Original note](../one-law-2026-12-17/AREA_WITH_ECHOES.md) · [Counterexamples and repair](../inside-2026-12-20/CORRECTION.md) · [Crossing loops](AreaRuns.md) · [Parallel review](AreaReview.md) · [Preparation time](AreaDepth.md) · [Lean algebra](AreaCorrection.lean) · [Replay](AreaCheck.py) · [Results](AreaCheck.txt)

**21 December 2026.** This is the local correction record for the edition under preparation. It combines the original counterexamples, the parallel review of the area rule by Claude and a further exact calculation of crossing factors. The archived One Law paper stays in its original form. The working corrections and open-point list now point here. No change to the public site is implied.

## Which information is measured?

In the finite link model, **[F] both theorems under L alone fail**. L factorizes weights, which are squared magnitudes. A sign or a phase can change interference measurements without changing a single weight. For two linked bit records, amplitudes $(1,1,1,1)/2$ give zero entanglement and $(1,1,1,-1)/2$ give one bit. The observed joint probability table in that basis is identical. The [finite relay construction](../inside-2026-12-20/CORRECTION.md) embeds this distinction in a web with private turns.

**Closed loops.** Assume two connected sides, full flatness on all cycles, only the specified one-link weights once the loops close, orthogonal link records and a pure state. Let $e$ give the relative frames of the shared vertices. Each side determines $e$, and every admissible pair of interiors with matching $e$ glues. Conditional probabilities then factor. Ordinary mutual information in these records equals the classical entropy $H(e)$. Tracing one side of the pure state gives a direct sum of blocks with weights $p_e$, so

$$
 S(R)=H(e)+\sum_{e:p_e>0} p_e S(\rho_{R|e}).
$$

Under these assumptions the classical count is a floor for the entanglement. Exact equality requires rank one in **every occupied block**. For example, factor the entire complex amplitude into one factor for each link and one for each loop subject to the flatness conditions. This suffices since each loop has fixed product. To recover L as well, give the link factors squared magnitudes depending only on their echoes and the loop factors squared magnitudes permitted by L. Extra support restrictions must respect the factorization. A factorization of this kind is sufficient and need not be necessary.

For a block with a nonzero entry at $(i,j)$ one can test rank one by comparing $M_{rc}M_{ij}$ with $M_{rj}M_{ic}$ for every $r,c$. This is sensitive to phases. Fixing a zero pivot can lose the test. Private turn invariance makes the labels uniform within orbits of left multiplication $K e_i$ when the first frame is held fixed. In standard group terminology these sets are right cosets. A speed label that merges two such cosets need not reproduce the count.

**Open loops.** Keep all phases and zero support in the amplitude factors. Count products of uninterrupted pieces of each crossing loop, with the actual range of each product. A starting point can split a run. One may retain both parts on that side or use the intact runs on the other side for that loop. [The rank proof](AreaRuns.md) allows the choice to vary by loop and includes strict positive examples. Two occurrences of one path do not always compress into a single product. An area bound further requires control of how many records are needed per physical area. Proportionality to that area would be stronger still.

## Where the claims change

These references identify the passages of the 17 December originals. They qualify applications of the echo extension. They leave results proved independently or conditional on an area premise under their own hypotheses.

| Passage | How to read it |
|---|---|
| [Area with echoes](../one-law-2026-12-17/AREA_WITH_ECHOES.md), lines 5–36 and both proofs | Withdraw the two implications of L. Use the occupied-block criterion and crossing-run bound above. The numerical checks choose positive roots. |
| [Why area](../one-law-2026-12-17/WHY_AREA.md), lines 5–7, 101–103 and [Echoes](../one-law-2026-12-17/ECHOES.md), line 112 | Restrict the proposed echo extension to sufficient amplitude and support conditions. The earlier equal-superposition argument has stronger premises. |
| [One area](../one-law-2026-12-17/ONE_AREA.md), lines 18, 41 and [One account](../one-law-2026-12-17/ONE_ACCOUNT.md), line 95 | A bound does not give a constant per link. Additivity needs a separate argument. |
| [Why gravity](../one-law-2026-12-17/WHY_GRAVITY.md), lines 40, 60 | The derivation using E2 as a premise remains conditional. There is no derivation of E2 from L. |
| [The closed law](../one-law-2026-12-17/THE_CLOSED_LAW.md), lines 70, 87, 92 and [The closed kernel](../one-law-2026-12-17/THE_CLOSED_KERNEL.md), line 225 | The older route needs a stronger premise on amplitudes. Its reference to a local weight rule is insufficient. |
| [Why loops agree](../one-law-2026-12-17/WHY_LOOPS_AGREE.md), line 114 | The explicit assumption stands. |
| [Open points](../from-inside-2026-12-17/WHAT_IS_LEFT.md), lines 11, 18, 39 and [Corrections](../from-inside-2026-12-17/CORRECTIONS.md) | The reading on 18 December missed a mathematical error. Keep that dated result and the new correction together. |

## Independent checks and remaining question

[AreaCorrection.lean](AreaCorrection.lean) adapts the twenty statements in the parallel draft. It checks algebra on matrices, signs, minors, uniform entropy sums and ranks. The full web interpretation and entropy theorem are on paper. [AreaCheck.py](AreaCheck.py) replays twenty parts of the parallel calculation, including 120 seeded closed webs, matrix products, the original example, open loops and a four-link ring. Its numerical comparisons use tolerances. [AreaRuns.py](AreaRuns.py) separately certifies five spectra by integer and rational tests. The [small-deficit bound](AreaDepth.md#3-how-much-can-a-nearly-pure-block-hide) sharpens the upper estimate in section 3 of the original correction. The last numerical check in the review illustrates two distinct effects. A single sign comparing six possible values can add 2.281036 bits. A positive factor can change the probabilities of the edge labels themselves, so the entropy of the labels must be recomputed after the factor is applied.

In the ring, each link shares one bit with either of two other links, yet only one bit with the pair together. In the signed chains the sharing adds exactly, but the count of separated pairs need not equal the number of boundary observers. The [Lean theorem about additive sharing](../one-law-2026-12-17/formal/InsideKernel/Outside.lean) concerns the cut defined by sharing. Deriving the relation between that cut and the observer boundary remains open.
