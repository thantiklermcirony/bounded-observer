# Could a lookup table do it?

**Daniel John Murray · Bounded Observer R542 · Proposed two-setting test**

[Record theorem](Relation.md) · [Projectors and exact tails](witness.py) · [Output](witness.txt)

**Yes, for the site results alone.** Draw two independent uniform digits $x,y$ and set $z=q-x-y$ modulo three. This gives the entire ideal site histogram and all the pair histograms. Calling those histograms evidence for a uniquely quantum mechanism would be an error. We can ask a sharper question in a calibrated quantum experiment.

## Two alternative reads on fresh trials

Fix the intended message $q$ before the measurement choice. Use the three identical matched good rings of [Relation](Relation.md). For each prepared triple choose one of two settings with a fresh fair bit after preparation.

* **Position.** Read all three sites. Pass if their sum is $q$ modulo three.
* **Energy.** Read each mode. Pass if the three results are all different, equivalently if the three energies sum to zero.

Each setting uses three local basis measurements. This assumes the site bases and their phase relations are calibrated. It is a different experiment from the [separated readers without a timing reference](Bank.md). The setting must be statistically independent of the prepared state conditional on prior history. A common hidden history that lets the source predict the choice invalidates the test. Count every scheduled trial. A missing read is a failure.

Let $S_q$ be the site pass projector, $E$ the zero-energy projector, and $F_q$ the projector onto the span of $A_q,B_q$. Directly from the cyclic orbits,

$$
 S_q E=E S_q=F_q,\qquad S_q+E\le I+F_q.
$$

The first equality holds because the six permutations comprise two complete simultaneous-shift orbits. It requires no stationarity of the state being tested. If the two pass probabilities sum to $s$, the weight in the target subspace is at least $s-1$.

**Sharp bound.** Every normalized vector in this two-dimensional space has one-ring density $I/3$ on every cut. Each of the two basis vectors does, and the cross terms vanish on tracing out the other two rings since opposite orders share no ordered pair. Hence every such vector has three equal squared Schmidt coefficients. The squared overlap with any state vector of Schmidt rank at most $k$ on that cut is at most $k/3$, by projecting the single-ring side onto its at most $k$-dimensional support. Applying this to the normalized projection of the candidate into $F_q$ bounds the candidate's weight there by $k/3$. The bound extends by convexity even when the cut varies from term to term.

| Condition on each component of a mixture | Maximum mean pass probability |
|---|---:|
| Product across some one-versus-two cut | $2/3$ |
| Schmidt rank at most two across some cut | $5/6$ |
| Ideal target subspace | $1$ |

The first two bounds are tight. Keep respectively one or two of the three equally weighted terms of $A_q$ and renormalize. The energy test always passes and the position test passes with probability $k/3$. Exceeding $2/3$ witnesses genuine tripartite entanglement under this measurement model. Exceeding $5/6$ excludes even mixtures of components of rank at most two on a cut. Neither condition alone tests pair privacy. Test that separately, for example by pair tomography on independent preparations from each message.

## Concrete controls and a proposed decision rule

* A diagonal mixture of the nine allowed site tuples gives position success 1 and energy success $2/9$. A mode product $|0,1,2\rangle$ gives $1/3$ and 1. The target reaches 1 on both.
* Mix an ideal state with the maximally mixed state on 27 dimensions, keeping ideal fraction $v$. Then $s=(5+13v)/9$. The two mean thresholds are crossed for $v>7/13$ and $v>10/13$ respectively. These numbers describe this noise model only.
* Choose one primary null, a fixed sample of 100 trials and a one-sided false-positive level of 1 percent before collecting data. For the product-across-a-cut null, **78 passes** suffice. The exact upper tail is 0.00906430 rounded. At 77 it is 0.01635514. If a separately justified calibration allowance increases the conditional mean cap by 0.01, use 79. For the stronger rank-at-most-two null the unadjusted threshold is 92. These are alternative tests. Multiple testing and optional stopping require a new analysis.

The tail is bounded by the binomial tail with the stated cap, even if preparations drift, provided the conditional null and fair setting requirement hold on **every** trial given all past data. Couple each successive pass indicator to a new uniform random variable falling below its conditional pass probability. Replacing each such probability by the cap dominates the total path by path. The [calculation](witness.py) computes exact rational tails and checks the projectors numerically. It does not simulate a laboratory finding.

This is a trusted-measurement entanglement witness in the tradition of [Tóth and Gühne](https://arxiv.org/abs/quant-ph/0405165). A classical box told which basis was chosen can print two convincing tables. This protocol does not exclude that possibility without trust in the measurements. Standard quantum mechanics predicts these same bounds. A positive experiment would support the specified implementation of a shared record. It would leave the physical necessity of the underlying dynamics open.
