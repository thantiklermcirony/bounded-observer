# Can two short records rule out a long one?

R292 · [Without an order](Order.md) · [Calculation](flow.py) · [Results](flow.txt) · [Stronger bounds](Bounds.md)

R291 constrained a clock by its generator. Here the two pieces are tested separately. We use no Hamiltonian, energy bound, metric in space, continuity, preparation of phases or direct control over hidden labels. The premise is a common finite representation, three ordered lists of $N$ questions each of rank $d$ partitioning the same dimension $Nd$, and two composable unitary evolutions $U,V$. The lists can be identified by choosing bases. The actual experiment must use the same maps without an intermediate readout. The two calibrations must reproduce each map on a complete, uniformly mixed set of inputs, including any controller state counted. These assumptions are substantive.

The visible labels are cyclically ordered. Take $N>4h$, $h\ge1$. Let $p_x,q_y$ be the frequencies of displacements in the separate calibrations, with uniformly sampled starting labels. Let $r_z$ be the displacement law in the uninterrupted experiment $VU$. Use signed shortest representatives, taking the positive one in a tie. We never assume independent displacements or classical trajectories.

## Exact statement

If both measured laws are supported on $[-h,h]$, then the mean signed advancement of the uninterrupted experiment is **exactly the sum of the two means**. Its probability of moving forward by one obeys

$$
 r_1\le\frac{2h+\sum_x x(p_x+q_x)}{2h+1}.
$$

In particular, if both means vanish and $h=4$, at most eight trials in nine can succeed in population. The bound is sharp with these premises. Take nine internal labels $x=-4,\ldots,4$ which are preserved. The first map moves by $x$ and the second by $1-x$ except for $x=-4$, which moves by $-4$ again. Each operation permutes the whole space. Each separate law is uniform and unbiased. Eight labels move forward by one, the ninth moves back by eight. Changing the second movement to $-x$ gives the same separate tables but zero forward successes. The two-stage statistics constrain the full record without determining it.

## Why interference does not spoil the sum

Use the normalized trace inner product and split $U=\sum_x U_x$ into its displacement blocks. A block here contains every transition from $j$ to $j+x$ as $j$ varies. Distinct components are orthogonal. We have $`p_x=\|U_x\|_2^2`$ and likewise for $V$ and $W=VU$. For real weights $f$ write $f[U]=\sum_x f(x)U_x$. The signed quantities

$$
 H(x,y)=\Re\langle W,V_y U_x\rangle
$$

have row sums $p_x$ and column sums $q_y$ by unitarity. On each cyclic diagonal $x+y=z$ the sum is $r_z$ by the block decomposition of $W$. Individual entries need not be positive. If the two laws are supported as above, the actual components outside the support vanish, and every retained path obeys ordinary signed addition because $`2h<N/2`$. Summing these three identities with displacement weights proves the mean law. Since every miss moves by at least $-2h$ in signed order, the claimed success ceiling follows.

On four labels with $h=1$, two movements by $-1$ are recorded together as $+2$ in our tie convention. The unwrapped mean claim fails at that boundary.

## Finite tails

Put $f(x)=x$ within $[-h,h]$ and zero outside, and $g(z)=z$ within $[-2h,2h]$ and zero outside. Write $b,c$ for the square roots of the respective tail probabilities of $U,V$ beyond $h$. Write $\mu=\sum_x f(x)(p_x+q_x)$. Then

```math
 \left|\sum_z g(z)r_z-\mu\right|
 \le E=3h(b+c)+\sqrt{\sum_z g(z)^2}\,bc,\qquad
 r_1\le\frac{2h+\mu+E}{2h+1}.
```

To verify this, write $U_0',V_0'$ for their central parts and $U_e,V_e$ for the tails. The exact product rule $g[V_0'U_0']=V_0'f[U]+f[V]U_0'$ follows from the support. For the remaining terms subtract $Vf[U]+f[V]U$ from $g[W]$ and pair with $W$. The error terms are

$$
 g[VU_e]+g[V_eU]-g[V_eU_e]-V_e f[U]-f[V]U_e .
$$

The first two inner products cost at most $2h(b+c)$ combined by orthogonality. The last two cost at most $h(b+c)$ by cyclicity and Cauchy–Schwarz. In the mixed term transfer the multiplier to $W$. Its operator norm is at most $\sqrt{\sum_z g(z)^2}$ since $`\sum_z W_z^*W_z=I`$. Trace Cauchy–Schwarz gives the remaining term. Finally $g(z)\ge-2h$ and $g(1)=1$.

For $h=4$, if each truncated mean is at most 0.005 and each outside probability at most one in a million, the ceiling is below **89.267%**. These are true population premises. A finite-sample protocol must budget simultaneous errors in the two predictions and the final readout. No data or independent experimental claim enter here.

## What is new relative to the simple overlap check?

Choosing the polar links of a target one-step unitary $S$ gives $r_1\le\Re\langle S,VU\rangle$ because the singular values of each correct block lie between zero and one. Splitting by displacement gives the upper bound $\sum_x\sqrt{p_x q_{1-x}}$ by Cauchy–Schwarz. With weights proportional to $(25-x^2)^2$ on the nine labels this gives $96/101$. The mean law improves it to $8/9$. Conditional shifts realize $2708/3333$ and zero with precisely those separate laws. A [coherent construction](Bounds.md) now exceeds both of these values. The exact maximum for that nonuniform example is open.

The [calculation](flow.py) checks coherent products, noisy tails, sharp examples and a failure at wrap. No general optimality for prescribed finite tables or derivation of the cyclic order is claimed. The population claim can be challenged with the following fixed-size design. The [improved finite test](Bounds.md) is preferable for a new design. The original conservative rule below is retained for comparison.

## One finite test using only three batches

Fix $h=4$ and $N\ge17$. Freeze both stages and the uniform preparation before the experiment. Require independently validated readout, no exclusions, and independent trials with a common law in each batch. Calibrations start afresh on the full uniform population at each stage. The endpoint batch starts only at the beginning with no intermediate readout. A failed practical calibration, missing readings or an unsupported stationarity assumption makes the test inconclusive.

Use 20,000 trials of each separate stage. In each require zero observations outside $[-4,4]$ and a nonpositive sample mean of the truncated displacement $f$. In a separate 1,000-trial uninterrupted batch require at least **981** forward-by-one outcomes. Challenge the joint model only if **all** conditions hold.

The false challenge probability is below 0.001 under the stated ideal conditions. If either tail probability exceeds $0.0186^2$, seeing zero tails in that batch has probability below $\exp(-20000\cdot0.0186^2)<0.001$. If either truncated population mean exceeds 0.106, its nonpositive sample mean has probability below $\exp(-2\cdot20000\cdot 0.106^2/64)<0.001$ by the one-sided bounded-variable Hoeffding bound. Whenever a premise fails, the full event is contained in this unlikely event for that failed premise. Otherwise the population inequality gives $r_1<0.963$. The endpoint binomial tail is then below 0.000721. The script verifies the arithmetic using rational bounds. This argument controls the single pre-specified conjunction. It does not give simultaneous confidence intervals or allow repeated selection of configurations after inspecting data.

There is a concrete alternative that can pass. Let a controller keep an untested clock phase or use different dynamics during calibration and the full operation. Both isolated stages could return the input each time, while the full operation shifts every input. A violation can expose a preparation, reset or composition failure of this sort. It would not on its own distinguish the Bounded Observer programme from standard unitary theory.
