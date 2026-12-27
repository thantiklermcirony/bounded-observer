# When coherent motion beats a joint path model

R292 · [Starting assumptions](Flow.md) · [Exact construction](optimal.py) · [Certificate](optimal.txt) · [Leakage proof](tails.py) · [Trial arithmetic](tails.txt)

## The same two calibrations [P]

On a cycle with at least 17 labels, set both calibrated displacement laws to

$$
 p_x=q_x=(25-x^2)^2/3333\qquad (-4\le x\le4),
$$

with zero probability elsewhere. Use the complete, uniformly mixed populations and common unitaries of [the starting model](Flow.md). Ask how often the uninterrupted operation can advance by one.

| Class or bound | Success probability |
|---|---:|
| Best joint distribution of additive steps with these marginals | 81.24812481% |
| Explicit coherent construction | 83.79839126% |
| Upper bound for every hidden width and phase | 84.64067179% |

The joint-distribution maximum is $\sum_x\min(p_x,q_{1-x})=2708/3333$. Match that mass first, then couple the leftovers. This comparison requires that the two classical step marginals persist when the intermediate record is omitted. A contextual model that changes its behavior between calibration and test need not respect this bound.

For the coherent example use 3,333 internal channels per reading, operating simultaneously in orthogonal sectors. Besides shifts, insert pairs of rotations. In a two-channel component take $U=D_u L D_v$ and $V=D_w L D_{-u}$, with $D$ a conditional shift and $L$ a plane rotation of squared sine $t$. The middle shifts cancel in the product. The two rotation amplitudes combine before squaring, giving squared sine $4t(1-t)$. A companion with exchanged and internally transposed stages balances the two calibrations. The [integer channel counts and rational squared sines](optimal.py) give exactly $95343723/113777510$ success.

For the upper bound, for each total shift $z$ take the Gram matrix of all paths $V_{z-x} U_x$ in the normalized trace inner product. Their sum at fixed $z$ is the endpoint amplitude. The entries of its Gram matrix $G_z$ therefore sum to $r_z$. Summing $G_z$ over $z$ with indices aligned by the first step gives $\mathrm{diag}(p)$, since components of $`V^* V`$ at nonzero displacement vanish. Align by the second step and one gets $\mathrm{diag}(q)$ by cyclicity and $`U U^*=I`$. Thus any two real symmetric matrices $A,B$ with

```math
 [A_{xx'}+B_{z-x,z-x'}-\mathbf 1_{\{z=1\}}]_{x,x'}\succeq0
```

on the feasible paths of each $z$ give $r_1\le\sum_x p_x A_{xx}+\sum_y q_y B_{yy}$. The indicator is subtracted from **every** entry. The [certificate](optimal.py) verifies all 17 inequalities by rational Schur complements. This leaves a gap of about 0.843 percentage points. No claim that the upper value is attainable follows.

## Which single laws can exist? [P]

On positive displacement support $S$ take integer-valued $f$ which preserve equal pair sums. Whenever $a+b=c+e$ modulo the ring size, require $f(a)+f(b)=f(c)+f(e)$. A finite realization with arbitrary hidden width exists exactly when $\sum_x f(x)p_x$ is rational for every such $f$.

For necessity twist the displacement blocks by $\exp(it f(x))$. Equal differences have equal phase differences, so the unitary identities survive. The determinant winds by $Nd\sum_x f(x)p_x$ turns. For sufficiency start from a nearby rational law preserving these means and rotate pairs of channels to correct the remaining differences along equal-pair switches. The [full proof](optimal.py) gives the construction, including available channel counts.

Consecutive support without modular collisions requires only rational mean, since all second differences of $f$ vanish. On support where all unordered pair sums are distinct, every mass must be rational. Exact rationality is untestable with finite event frequencies alone.

## A stronger finite test for nearly bounded steps [P, H]

Use $h=4$, $N\ge17$. Compute the signed movement inside $[-4,4]$ and score an outside movement as zero. Denote the sum of these two truncated population means by $\mu$ and the sum of the two outside probabilities by $e$. Then

$$
 r_1\le(8+\mu+106e)/9 .
$$

The [proof](tails.py) uses near-Hermiticity of the displacement-weighted generators of phase changes. First-order terms in the leaked amplitudes cancel in the trace. The resulting error is linear in the leaked **probabilities**, including when a small hidden sector behaves arbitrarily. A retained one-rail counterexample rules out a generally smaller order. The coefficient 106 is a rounded upper bound.

**One proposed design.** Commit to two calibration batches of 20,000 and an uninterrupted batch of 1,000. Require independent trials, the complete uniform ensemble, a common calibrated label convention, the same maps without intervention and no excluded trials. In the two calibration batches combined require at most eight outside counts and a nonpositive sum of the interior scores. Challenge the joint model only if those conditions hold and the final batch records **at least 930** advances by one. With ideal calibration the full conjunction has probability below 0.000888 under the null. The [exact calculation](tails.txt) uses a product bound on the calibration counts and a binomial tail on the independent endpoint batch. The zero-tail alternative and the [earlier test](Flow.md) are separate designs, excluded from this decision. No data were collected.

For the nominal parabolic example the coherent result above is well below the rejection threshold. The joint-model test concerns a failure of the upper bound. It is a different question from resolving the separation between coherent motion and a common classical path model.
