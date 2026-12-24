[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R114/Menu/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# How much does the list of possible waves matter?

[R114](../README.md) · [Clock theorem](../Finite/README.md) · [Launch equations](../Replay/README.md) · [Exact examples](../../../../papers/observation-2026-12-24/Inside-R114/Menu/check.py) · [Results](../../../../papers/observation-2026-12-24/Inside-R114/Menu/check.txt)

**A fixed launch can be tested against every alternative on a finite menu.** The number of readings depends on how the occupied frequencies sit among the possibilities. A rival may use every available mode. No observation of individual peaks enters the test.

Let the menu of possible $z=k^2$ be finite and ordered. Keep the calibrated bounds in [the clock theorem](../Finite/README.md) with $P_0$ and $M_1$ bounded away from zero. Let $S$ be the actual occupied nodes. Imagine putting a plus, a minus or a blank at each menu entry. A minus is allowed **only on $S$**. A plus is allowed everywhere. Let $d$ be the greatest number of sign changes after removing blanks. Equivalently, take the longest alternating subsequence allowed, then subtract one from its length. The signs describe rival weight minus actual weight.

**Theorem.** For the specified truth, $d+4$ distinct, sufficiently early, exact cumulative readings suffice to rule out every different admissible parameter tuple and spectrum on the menu. At an interior launch this count is sharp even for identifying $\eta$ alone. Here interior means that $\xi,\lambda,\eta$ and the bounds on $P_0,M_1$ have room for small changes. We allow zero weights at unused nodes. The truth is fixed as the thresholds vary. Only the rival changes. The common early interval can depend on the calibrated class and menu. This is a count of the early measurements in [Finite](../Finite/README.md), with the same unobserved remainder.

| Same seven occupied nodes $k=0,10,\ldots,60$ | $d$ | Early readings |
|---|---:|---:|
| Only the seven nodes allowed | 6 | 10 |
| Any integer $0\le k\le60$ | 12 | 16 |
| Any integer $0\le k\le107$ | 13 | 17 |

For the middle row each endpoint is occupied. Thirteen alternating signs fit by inserting six positive signs between the seven negative ones. Fourteen would require a spare node beyond an endpoint. In the last row an additional positive sign fits after 60. The upper bounds include the R112 weights with the R113 material. Sharpness at those weights applies with interior controls. No sharpness at a saturated coupling or fraction is implied.

## 1. Why the signs give an upper bound

For a nonzero signed difference vector $v$ having $j\le d$ sign changes, place a root in each gap where the nonzero signs switch. Choose the overall sign so the polynomial of degree $j$ matches all nonzero signs. Its weighted sum against $v$ is strictly positive. Therefore the first $d+1$ moments cannot all vanish. In fact

```math
 \|v\|_1\le C\max_{0\le i\le d}|\Delta M_i|.
```

Normalize the left side to one. These vectors, with nonnegative entries outside the fixed $S$, form a compact set on which the right-hand maximum has a positive minimum. This argument uses the finite menu, and the constant can depend badly on it.

For $d\ge1$ take the independent indices $1,\ldots,5$ followed by $2n+2$ for $2\le n\le d$. These $d+4$ coefficients of the cumulative duration determine the controls and moments through $d$ by [the launch inverse](../Replay/README.md) and [the moment calculation](../Moments/README.md). Their differences therefore control the full weight vector difference. Use one normalized wave per menu entry, including absent ones. The finite smooth equations imply the derivative and remainder bounds of Section 2 of [Finite](../Finite/README.md), now directly in these weights. Sections 3 and 4 there give the upper bound. If $d=0$ there is only one possible node, positive since $M_1>0$. The third coefficient fixes $M_0$ and hence $M_1$. The fourth then fixes $\eta$ with nonzero slope, so the same argument uses indices $1,2,3,4$.

## 2. Why fewer can fail for this very launch

For $d\ge2$ take $d+1$ alternating nodes $z_i$. The weights $1/\prod_{j\ne i}(z_i-z_j)$ have alternating signs. Choose their global sign so negative entries are on occupied nodes. They annihilate all monomials below degree $d$ and give a nonzero sum at degree $d$. Add a sufficiently small positive multiple of these signed weights to the truth. The rival has **strictly positive** weights on every chosen node, matches all moments through $d-1$, and differs at $d$. Start with the same $\xi,\lambda,\eta$.

Vary $d$ chosen rival weights, leaving the truth fixed. The derivative to moments through $d-1$ is an invertible Vandermonde matrix. Vary also the three rival controls, adjusting $P_0$ by the constraint. The $d+3$ lower selected coefficient differences are independent local coordinates, and the final one is nonzero at this initial match. Section 5 of [Finite](../Finite/README.md) applies with $Q=2d+2$, including the argument that $\eta$ changes. For **every** set of $d+3$ distinct sufficiently early marks there is a rival reproducing the readings of this fixed truth.

For $d=1$ make the same signed perturbation on two nodes. It preserves $M_0$ but changes $M_1$. Adjust the rival coupling slightly to preserve $(F_0+\eta E_0)M_1$, with $E_0=P_0^2/a_0^2$. This matches through index four and separates at five. Vary one positive rival weight and its three controls to parametrize the four lower coefficients. The fourth has nonzero slope in $\eta$. The fixed point argument gives exact matches with the coupling difference remaining nonzero by continuity.

For $d=0$ keep the one weight initially fixed but change the coupling slightly. The first three coefficients match and the fourth differs. Vary the rival weight, $\xi$ and $\lambda$ while retaining the changed coupling. Use Section 5 with $Q=4$ and these three independent lower terms.

## 3. What this adds

For a proposed support one can calculate how many marks rule out all alternatives on the menu. To plan without any support information, use the worst count over the proposed class. A shorter menu is information supplied by the experimenter. The derivative counts in [Moments](../Moments/README.md) refer to a different observable.

Even a deterministic policy choosing the next early threshold from previous exact answers cannot evade this lower bound *if* it observes the same curve throughout and has no other data. Run the policy on the fixed truth. Choose a rival matching those particular thresholds. Inductively, identical answers give identical next choices and the same stopping point. This describes queries to the curve. The material construction itself sets up its partition before the run.

These statements give no noise tolerance or numerical size of the early interval. The code computes alternating subsequences and checks the signed witnesses directly. It never infers exact equality at positive thresholds from a numerical near match.
