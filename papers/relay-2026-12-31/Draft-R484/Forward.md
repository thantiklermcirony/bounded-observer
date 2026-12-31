# A forward-only test that can rule out a memory

**Daniel John Murray · R484 · Written proof and model checks**

[Main result](Main.md) · [Symmetric walk and threshold](Clock.md) · [Calculation](forward.py) · [Results](forward.txt)

A button may have no reverse button. Its average action can have rotating modes or nonorthogonal eigenvectors. The raw return in [Clock](Clock.md) can then go up as well as down. The observer can still make a monotone test, by comparing two independent outputs. One pays in temporary carriers and potentially severe sampling cost.

## A norm with no backward motion

Use the alternating cycle $A$ of [Clock](Clock.md), $r=2k-1$ and the same projection $P$ as in [the paper](Main.md). Define

```math
 a_*=\frac{\|P^{\otimes r} A\|_2^2}{\|A\|_2^2}
     =\frac{W_k}{D\prod_{j=1}^{k-1}(D^2-j^2)} .
```

This identity uses only the norm calculation and the block structure. It is independent of the clock. Let $M$ use any strictly positive weights on the specified generators and **include identity with positive weight**. Then $`\kappa=\|M-P\|_{2\to2}<1`$. Equality on a unit vector perpendicular to the fixed space would require all the conjugated vectors to coincide by the equality case of the triangle inequality. One conjugation is identity, so the original vector would be fixed. Compactness gives the strict gap on a nonempty complement. On the zero complement take $\kappa=0$.

Consider the squared norm

```math
 b_t=\frac{\|(M^t)^{\otimes r} A\|_2^2}{\|A\|_2^2}.
```

It cannot increase because $M$ is contractive. Decompose the operator space in each slot into fixed and orthogonal parts. Each resulting tensor subspace is preserved. As in the alternating trace argument, components of $A$ with just one orthogonal slot vanish by closure of the commutant under products and adjoint. Thus

```math
              a_*\le b_t\le a_*+(1-a_*)\kappa^{4t}.
```

Every decaying component has at least two contractions, followed by squaring the norm. Without the identity step the lower bound and monotonicity still hold, but convergence can fail.

To read the norm, use the [local permutation synthesis](../Draft-R483/Bundle.md) to prepare the signed operator $A\otimes A$ on two copies of $r$ slots. It is real symmetric because $A^T=(-1)^{k-1}A$. Move all slots with **independent** words. Multiply the signs of the $r$ disjoint swaps between corresponding outputs. For $Y=(M^t)^{\otimes r}A$, contraction gives $`\mathrm{Tr}(Y^2)=(-1)^{k-1}\|Y\|_2^2`$ since the adjoint parity is preserved by conjugations and real averages. Restore the preparation factors, parity and norm. No inverse motion has been used. This assay needs $2r$ travelling slots and any additional local resources for the signed preparation.

If $\tau_k$ is the least positive value in [Clock](Clock.md), a statistically valid upper bound below $\tau_k$ rules out a protected $k$-memory. For example, for independent scores bounded in absolute value by $B$ a one-sided Hoeffding upper endpoint is the sample mean plus $B\sqrt{2\log(1/\delta)/N}$. For the synthesis bound there one may take $`B=\sqrt{B_A}\,D^r`$ by paying for only the preparation and replacing the final effect by disjoint swaps. Use a preselected time or compensate for selection across times. A large reading alone does not certify permanence.

## Finite length with exact means

More generally take $Q=\sum_{t=0}^{D^2-1} c_t M^t$ with real coefficients summing to one. The two orthogonal subspaces are still invariant, and $Q$ fixes the first. Thus the same squared norm with $Q$ in every slot is at least $`a_*`$. It attains $`a_*`$ for the [main paper's polynomial](Main.md). Equivalently, even without a positive identity weight,

```math
       a_*=\min_{\sum c_t=1}
          \frac{\|Q^{\otimes r}A\|_2^2}{\|A\|_2^2}.
```

This finite minimization is not generally convex. The main calibration supplies one exact minimizer. A *trial* polynomial chosen from noisy data still supplies an upper bound provided it sums to one and the actual score is estimated on independent validation data. Inflate the absolute bound by $(\sum|c_t|)^{2r}$. The result uses independent random times and signed weights for every slot.

The [test](forward.py) compares raw returns and two-copy norms on small models. It includes a periodic clock and an explicit increase in the raw return. No sampling claim is based on a simulation.
