[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Sky/Contact.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What it costs to share a phase convention

[Guide](README.md) · [Joint response](Quarter.md) · [Construction](../../collection/Clock-Sky/turns.py) · [Results](../../collection/Clock-Sky/turns.txt) · [Lean identities](../../collection/Clock-Sky/Turns.lean)

**Operational question.** Ten clocks lie on a chain. Every clock turns perfectly. Each neighbouring pair must agree on an interaction phase, using the conventions at its two ends. Starting with independently prepared real clock planes, how quickly can the entire chain pass the comparison?

## 1. [P] A sharp answer under local preparation rules

There are $n\ge 2$ sites in an ordinary real tensor product. Each output has a fixed skew orthogonal turn $J_i$ with $J_i^2=-I$. We permit local ancillas and $d$ layers of disjoint nearest-neighbour real gates. Product inputs, mixtures of product inputs and purely local randomness are allowed. Any adaptive choices must propagate through the same gates, with a fixed schedule conditional on shared initial randomness. No nonlocal conditioning on later measurement outcomes or free postselection. A comparison at the end is a diagnostic whose own communication cost is counted separately. The probability below is the weight on the joint passing space **before** that diagnostic.

Write $S_{ij}=-J_iJ_j$ and call a negative outcome a defect after calibrating signs. These commuting binary questions satisfy $S_{ij}S_{jk}=S_{ik}$. They have a joint outcome distribution. For a direct phase comparison the physically revealing setting is a quarter-turn. Put

$$w=\max(1,2d),\qquad k=\left\lceil n/w\right\rceil.$$

Then, optimizing over all allowed preparations,

```math
\boxed{\Pr(\text{all pass})_{\max}=2^{1-k},\qquad
\min\mathbb E(\text{number of defective edges})=(k-1)/2.}
```

**Upper bound.** An input site's influence first spreads to at most two adjacent sites. Every later layer extends its interval by at most one place at each end. Select outputs $1,1+w,\ldots$ through $n$. No two have a common input ancestor. Their state factors conditional on the initial mixture. In real quantum theory each local state $\rho$ is symmetric, so $\mathrm{tr}(\rho J)=0$. The projector that all selected turns agree is the product of $(I+S)/2$ over the chain connecting the selected outputs. Every nonempty term in the expansion has a leaf with a single $J$, hence vanishing expectation. This gives $2^{1-k}$. Passing every original edge implies passing these selected comparisons. Each interval between consecutive selected sites has probability one half of odd parity. Such an interval contains at least one defect if parity is odd. The intervals have disjoint edges, giving the expectation bound.

**Attainment.** Split into contiguous blocks of width at most $w$. For one real plane per site let $J|0\rangle=|1\rangle$ and $J|1\rangle=-|0\rangle$. A gate with one blank implements the isometry

$$|0\rangle\mapsto (|00\rangle-|11\rangle)/\sqrt2,\qquad
|1\rangle\mapsto (|01\rangle+|10\rangle)/\sqrt2.$$

The columns are orthonormal. Call the map $W$. Then $WJ=J_1W=J_2W$. This is an encoding into two sites, with no independent copies of an unknown state. Prepare the central pair and extend outward on both ends in parallel. A block of $m>1$ sites uses $\lceil m/2\rceil$ layers. Singletons do nothing. All internal edges pass. The $k$ independent blocks have unbiased boundary comparisons with joint success $2^{1-k}$ by the same leaf calculation, using one representative per block. Both bounds are tight.

| Layers on ten sites | Independent blocks in the construction | Best possible joint success | Minimum mean defective edges |
|---:|---:|---:|---:|
| 0 | 10 | 1/512 | 4.5 |
| 1 | 5 | 1/16 | 2 |
| 2 | 3 | 1/4 | 1 |
| 3 or 4 | 2 | 1/2 | 0.5 |
| 5 | 1 | 1 | 0 |

**A finite calibration budget.** If every link has the same interaction increment $D$ and worst-case amplitude uncertainty $\epsilon$ per calibration, the [path bound](Quarter.md) implies

$$\epsilon\ge|\sin D|\sqrt{(k-1)/(8(n-1))}.$$

For ten sites and two layers at $D=\pi/2$ this lower bound is $1/6$. It is necessary. We do not assert simultaneous attainment of all error bounds. A weaker assumption that a state lies within trace distance $\tau$ of the allowed output set gives joint success at most $2^{1-k}+\tau$, capped at one.

## 2. [P] Why observational independence is insufficient

For two real planes compare $I/4$ with $\Omega=(I-J\otimes J)/4$. Both give identical statistics for **all** local product readings with real symmetric effects, since each trace against $J$ vanishes. But the former passes the joint diagnostic with probability one half and the latter with probability one. Assuming independent input factors solely on the strength of those local statistics is invalid. The all-site normalized passing projector similarly hides the shared convention from product effects.

A single reversed edge on a triangle makes the product of the three signed tests $-I$, ruling out joint success on any state with those fixed tests. This obstruction differs from insufficient preparation time. On a line local signs can always be changed consistently.

## 3. Verification and limits

The state-vector calculation tests all sizes two through ten at every depth through guaranteed success, 53,395 matching schedules for the disjoint-ancestor argument and 240 random circuits. It tests the hidden reference and the frustrated triangle explicitly. Formal algebra checks selected operator identities, inequalities and recursions. The causal argument, counting and construction above are written proofs. This result concerns building a specified reference in a real tensor representation. The ordinary complex tensor product already shares its scalar convention. The bound does not impose a delay on ordinary quantum computers or the universe.

See the [research background](Sources.md) for the existing work on shared references and real quantum networks.
