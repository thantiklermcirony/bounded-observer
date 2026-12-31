# Proof of the three stopping boundaries

**R466 · [Statement](Main.md) · [Measurements](Observation.md) · [Worked examples](Trial.md)**

## 1. What can be hidden?

Write $C$ for the positive product cone in the statement. It is closed. Its trace-one section is the convex hull of the compact set of products of two real rank-one unit projectors. For completeness, in dimension $D=3d(d+1)$, linear dependence reduces any positive conic combination to at most $D$ terms. Subtract a multiple of a dependence until one coefficient vanishes, reversing the sign first if necessary. For unit-trace generators their coefficients sum to the trace of the combination. Thus sections of bounded trace are compact. This also gives finite polynomial constraints for membership. The minimum defining $\Lambda$ exists. A feasible common completion is obtained by replacing each $A_a$ by $`\|A_a\|I`$. A bounded objective bounds $G$ because it is positive semidefinite.

Consider worlds whose output probabilities for every fixed finite wave test converge to those of the target. Suppose their tensors converge to $T'$, passing to a subsequence if needed. At fixed $h$, finite digital quadrature of [the tent](Observation.md) with mesh error parameter $\eta$ has the same limit at all its observed settings. In the approximating worlds the exact residual above their own tent belongs to $C$. Consequently
$$
 \mathrm{dist}(T'-T_h,C)\le
 6(4\sqrt3 B\eta+6B^2h^2)
$$
by the two deterministic approximation bounds. Take $\eta$ and $h$ to zero. Thus $T'-T\in C$ and $\mathrm{tr}(T'-T)\le B-L$.

Conversely, given any $H\in C$ of trace at most $B-L$, decompose it into at most $D$ unit rank-one products with positive weights. Approximate each spatial direction by a normalized nonzero integer vector $z/|z|$. Realize a term with weight $c$ and internal unit vector $u$ by a new displacement $v=mz$ and
$$
 A=\frac{c}{|v|^2}uu^\mathsf{T}.
$$
Choose independent large multiples $m$ of $N$, avoiding duplicate bonds. This preserves the trace exactly, changes nothing in the untwisted incidence and makes $`\mathrm{tr}\,A`$ tend to zero. The resulting tensors approach $T+H$. These constructions assume the available hardware includes enough unused port coordinates and no exact active-count promise.

For any twist or winding counter a translation is unitary. Stacking the new rows changes the generator in operator norm by at most $2\sqrt{\sum_{\rm new}t_a}$. Integrating the difference of the two unitary flows over one tick bounds the step difference by the same amount. Replacing one query at a time bounds the change in the probability of any event by this amount times the number of calls. This applies also to controls and adaptive readouts by purification or trace-distance contraction. In particular the mere choice of much finer settings cannot amplify the difference in one step. See [the earlier hybrid argument](../Draft-R465/Limit.md).

The same bound works if the old couplings are multiplied by a scalar tending to one, by adding $2|1-\text{scalar}|\sqrt{\sum_{\rm old}t_a}$ to the generator error. This allowance is essential at some boundaries.

## 2. Full-law recovery

For the [confidence ball](Observation.md) set

```math
 \Delta_n=B-\mathrm{tr}\,Y_n+3d\rho_n .
```

On coverage $0\le\mathrm{tr}(T-T_h)\le\Delta_n$. Since a positive matrix lies between zero and its trace times the identity, the estimate
$$
 Y_n+\tfrac12\Delta_n I_{3d}
$$
has operator error at most $\rho_n+\Delta_n/2$. It therefore satisfies the requested product-vector error. Issue it when $\Delta_n\ge0$ and this bound is at most $\epsilon$. The bound tends almost surely to $s/2$. If $s<2\epsilon$ the test eventually passes. At $B=2\epsilon$ the fixed center $BI_{3d}/2$ works for all worlds, including the zero law.

For the converse take $s\ge2\epsilon$ and $L>0$. One alternative has all old $A_a$ scaled by $1-\eta$, with $0<\eta<1$. A second starts with this same scaled device and adds a hidden axis link of trace contribution $s+\eta L$ in a single polarization. Their full laws differ in the target norm by $s+\eta L>2\epsilon$. Make $\eta$ arbitrarily small and the winding arbitrarily large. Both alternatives approach the target in observations at every fixed horizon.

By a given horizon every returned estimate fails on at least one alternative, since the two acceptable balls are disjoint. The probability of returning by then under the target is at most $2\alpha$ plus the two probability discrepancies from the hybrid argument. Take the observational limit at this horizon, then let the horizon grow. The probability of ever returning under the target is at most $2\alpha$. This also explains the strict inequality at equality. If $L=0$ and $s>2\epsilon$, use the zero law and a hidden rank-one contribution directly. The two ends $T$ and $`T+s\,ee^\mathsf{T}\otimes uu^\mathsf{T}`$ for unit $e,u$ likewise establish the claimed radius.

## 3. Can all components share a cone?

Extend $\sigma$ to a symmetric block matrix by evaluating on $p\otimes u$. Removing the internal trace costs at most twice the operator error. For a positive residual of trace at most $\Delta$ the sharper cost is $(1-1/d)\Delta$, since each compressed eigenvalue lies between zero and the compressed trace. Hence a valid upper certificate for the split size is
$$
 \sigma(Y_n)+2\rho_n+(1-1/d)\Delta_n.
$$
Under the promise common or $\sigma(T)\ge\epsilon$, declare common if this is strictly below $\epsilon$ and $\Delta_n\ge0$. At a common world with $`s<d\epsilon/(d-1)`$ this eventually happens. Otherwise add one rank-one hidden axis contribution of trace $d\epsilon/(d-1)$. This gives exactly the promised split and converges in observations to the common world. At any fixed horizon a declaration of common would be an error on that alternative. As in part 2 the probability of ever declaring common on this target is at most $\alpha$.

## 4. Can a split be repaired?

Use the compact set

```math
 \mathcal F_B=\{X\in C:\ \exists G,\ G\otimes I-X\in C,\ d\mathrm{tr}\,G\le B\}.
```

For every common device its $T_h$ belongs to this set. Reject common as soon as the ball of radius $\rho_n$ around $Y_n$ misses the set. If $\Lambda(T)>B$, the positive distance from $T$ ensures eventual rejection. These finite tests may be expensive. For rational outward bounds and rational centers they can be expressed as real polynomial feasibility tests. Equivalently, to certify strict separation, cover the bounded coefficient and unit-vector domains in part 1 by successively finer finite boxes and exclude them using interval bounds. At stage $n$ allow successively finer precision as $n$ grows. The same compact search handles the supremum in part 3. No cost-efficient optimization algorithm is presumed.

Suppose instead $G\otimes I-T=H\in C$, $`d\mathrm{tr}\,G\le B`$. Approximating $H$ alone could leave a tiny split, invalidating an exact common alternative. To ensure exactness, scale the original $A_a$ by $1-\eta$ and take
$$
 H_\eta=(1-\eta)H+\eta B I_{3d}/(3d).
$$
The sum is exactly common, with a strictly positive metric and total trace at most $B$. This repair admits **exact integer directions**.

Indeed $I_{3d}$ is an interior point relative to $`\mathrm{Sym}_3\otimes\mathrm{Sym}_d`$. A supporting linear functional nonnegative on $C$ that vanishes on the identity vanishes on every unit product projector, by completing both vectors to orthonormal bases. These projectors span the space, which rules out a nonzero supporting functional. The cone generated by normalized integer spatial directions and arbitrary internal directions is convex and dense in $C$. It contains every interior point. Enclose the point strictly inside a small full-dimensional simplex in $C$ and approximate its vertices in the dense cone. The point remains inside for sufficiently close approximations. Thus $H_\eta$ is in that cone, and at most $D$ terms suffice. Realize them on whole-period multiples as before, without changing their tensor. Take the multipliers to infinity and $\eta$ to zero. An exact common alternative is now arbitrarily close in every finite wave experiment. The chance of ever rejecting common at the target is at most $\alpha$.

## 5. Which information changes the answer?

If there is strict budget slack above the optimal completion, a small positive multiple of the identity can be added to the repair without scaling the original couplings. At equality, a separate gift of the exact ordinary incidence can make a difference. Here is a case with $d=2$ and $N\ge5$. Two uncoupled polarizations have spatial tensors
$$
 T_1=I_3+(1,1,0)(1,1,0)^\mathsf{T},\qquad
 T_2=I_3+e_2e_2^\mathsf{T}.
$$
Use three axis ports with identity coupling, with squared strength two on the second component of the second axis, and a diagonal port acting only on the first component. A common completion requires $G\succeq T_1,T_2$. Conversely any such $G$ gives a repair in $C$ by keeping the two polarizations separate. The unique minimum-trace choice is $`G=T_2+(T_1-T_2)_+`$. To see uniqueness diagonalize the difference. Each diagonal of $G-T_2$ must dominate the positive part of the corresponding eigenvalue. At equality one of the two positive differences has zero diagonal at each index, forcing the off-diagonals there to vanish.

Here $\Lambda=2(4+\phi)$, $\phi=(1+\sqrt5)/2$. The second polarization of the minimizing repair is rank one with spatial direction $(\phi,1,0)$. No positive combination of integer-direction projectors can equal it, since every contributing direction must lie in its range. At this cap the original nonzero ports are pinned by their exact untwisted incidence. Any different lift has a coordinate of magnitude at least $N-1$, and each original port has trace at least one, so a change alone costs at least $16>B$. Hidden whole-period ports cannot perform that irrational repair exactly. This is why the statement permits only wave-query access, even at equality. [Numerical checks](hidden.txt)

Without a strict positivity promise a successful common test under a split gap still requires a separate nondegeneracy check to claim a wave cone. A positive lower bound on the minimum of $(p\otimes u)^\mathsf{T}Y_n(p\otimes u)$ for unit $p,u$, exceeding $\rho_n$, suffices because the tent residual is positive. Strict positivity of the entire $3d$ by $3d$ matrix would demand more.
