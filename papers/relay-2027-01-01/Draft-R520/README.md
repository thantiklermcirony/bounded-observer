# How many observations belong together?

**Daniel John Murray · Bounded Observer R520 · 31 December 2026 · Local research edition**

A link always loses one independent distinction. A second link keeps all three. If their hidden settings can change after five uses, the two links can agree on **every possible experiment**, even if observations continue indefinitely. A sixth use in the same setting can break that agreement.

This is a worst-case result under specified access to the link. “Six” counts the width of a block with an unchanged setting. It says nothing by itself about how many blocks give a confident decision.

## The main result

For $k$ distinctions and at most $m$ possible hidden maps on either side, the least sufficient number of uses within a block is

$$
\min(2k,2m-1).
$$

If all transfers are promised to have nonnegative determinant in calibrated square coordinates, replace $2k$ by $k$. The [full law](Settings.md) handles unequal caps, proves a finite separation under a retention margin, and constructs pairs of channels meeting the bound. [A second proof by phases](Rank.md) covers unrestricted hidden support. Classical and quantum examples give the same obstruction.

## Which results depend on quantum theory?

| Question | Result and assumptions |
|---|---|
| Can an observer even tell that all distinctions survived? | [Settings](Settings.md) and [Rank](Rank.md) give the exact use threshold for the stated alternatives with repeated linear observations. This needs no spatial geometry. |
| Can an instrument keep working if the hidden setting changes? | [Blind](Blind.md) gives finite sign tests under history-dependent drift, assuming a common context within each trial and private random choices. |
| What is the statistical price in one concrete example? | [Power](Power.md) computes the optimum for two particular qubit-channel ensembles with a reference, six slots per block and independent redraws. |
| What if the clocks of R519 only approximately return? | [Return](Return.md) and [Sign](Sign.md) derive uniform bounds on a repeated positive trace-preserving map in any finite complex dimension. [Kraus](Kraus.md) gives a sharp four-level bound under complete positivity. |
| Can the labs still identify the same part? | [Pair](Pair.md) gives a sufficient error window for nearby clock factors and propagates the uncertainty across a tested link. It requires a calibrated four-level model. |

The first branch prices repeatability. The second tells us what we can infer **if** repeatability is available. A near return averaged over an unmonitored changing instrument does not justify applying the single-map theorem. The controls, the constancy of the hidden map within a block and the observer's ability to retain the right records still need a physical account.

[Proof ledger and reproduction](Kernels.md) · [Target statements](Questions.in) · [Checksums](SHA256SUMS.txt)

This work includes written proofs, formal supporting results, executable examples and proposed experiments. No hardware data or independent scientific review is reported.
