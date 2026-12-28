# What did it cost to produce these answers?

**R360 · Written result · Questions available during contact**

Two separated readers later compare their records. How much interaction between the two halves of the experiment was needed? Their answer depends on when their questions became available. A choice made after the last contact constrains the physical explanation of the same table.

## 1. Accounting

Take finite complex quantum systems across a specified split, with independent starting states. Retain all preparation devices, waste, internal memories and mediators on their assigned sides. Purify mixed local inputs locally. Include the cost of creating any shared resource since this product start. The setting choices are free local inputs independent of the apparatus. There is no common random seed, correlated clock schedule, other shared source, loss or postselection. The comparison is per preparation under one fixed protocol. We use one output pair per run.

Allow arbitrary local operations, implemented unitarily with local auxiliaries. Count all cross interaction using

```math
H(t)=H_L(t)\otimes I+I\otimes H_R(t)+J(t),\qquad
\theta=\int\|J(t)\|_{\rm op}\,dt/\hbar.
```

Minimize over implementations and allowed decompositions. Fix the split throughout. We supply the tensor factors, the quantum law, control time and allowed operations. There is no spatial metric in this definition. The price is dimensionless. It measures integrated interaction strength, with no specified conversion to joules, metres or seconds.

If a common hidden bit is free, two readers can simply print it. Their answers are unbiased and perfectly correlated at zero charged action. This counterexample is a reason to trace the entire preparation.

## 2. A single pair of records

For a finite joint distribution $P$ write $T_{ij}=\sqrt{P_{ij}}$ entry by entry. Then

$$\boxed{\theta_{\min}(P)=\arccos \sigma_{\max}(T)}.$$

In the interaction picture obtained by deleting $J$, the pure state moves on the real unit sphere with speed at most $`\|J\|_{\rm op}/\hbar`$. For $\theta\le\pi/2$ its absolute overlap with the local evolution alone is at least $\cos\theta$. Larger prices satisfy the lower bound automatically. Under any common final product readout, the absolute overlap is at most the classical affinity $\sum_{ij}\sqrt{P_{ij}q_i r_j}$ by applying Cauchy–Schwarz to each outcome. Here $q,r$ are the two local distributions when $J$ is deleted. Maximizing over them gives the top singular value, since absolute values of maximizing unit vectors can only help.

Conversely, prepare nonnegative maximizing unit vectors $u,v$ locally. Rotate $u\otimes v$ to the unit vector with coefficients $T_{ij}$ through their angle $\alpha$. On the plane spanned by the starting vector $e$ and normalized orthogonal component $w$ of the target, use $i\alpha(|w\rangle\langle e|-|e\rangle\langle w|)$ for unit time in units $\hbar=1$. Its norm is $\alpha$. Use zero interaction for coincident vectors. Reading the two labels realizes the distribution exactly.

For two outcomes each the squared singular values sum to one, so

$$\theta_{\min}=\tfrac12\arcsin(2|\sqrt{P_{00}P_{11}}-\sqrt{P_{01}P_{10}}|).$$

The covariance of the two indicator bits is $P_{00}P_{11}-P_{01}P_{10}$. The sum of the radicals is at most $1/2$ by the arithmetic–geometric mean inequality. Hence $\theta_{\min}\ge\tfrac12\arcsin(4|\mathrm{Cov}|)$, sharp at balanced marginals.

For the [R359 replacement table](../Inside-R359/Contact.md) by itself this costs about 0.118 radians. R359 imposes the entire family of preparations, the supply substitution and the same physical delivery operation. Its 0.905 lower bound concerns that more constrained question.

## 3. Questions known before the interaction

For local settings $x,y$ and conditional tables $P^{xy}$ the exact least common budget is

```math
\arccos\left[\max_{\{q^x,r^y\}}\min_{x,y}
\sum_{a,b}\sqrt{P^{xy}_{ab}q^x_a r^y_b}\right].
```

Deleting the interaction leaves a single family of local responses. The converse uses classical orthogonal question registers, prepares the maximizing local distributions and controls a direct sum of the plane rotations by the two labels together. Its norm is the largest block angle. Joint access to both settings during contact is essential. The result allows communication during this interval.

For unbiased signs $a,b=\pm1$ let $`P^{xy}_{ab}=(1+ab C_{xy})/4`$. The uniform directions maximize every block at once, giving

$$\boxed{\theta_{\rm early}=\tfrac12\arcsin\max_{x,y}|C_{xy}|}.$$

What changes if neither question exists until after the interaction? See [Late](Late.md).

## Connections

[Lapidoth and Pfister, equations 122–126](https://arxiv.org/pdf/1607.02330#page=16) relate the same singular value to order-one-half Rényi dependence. [Rudnicki](https://arxiv.org/abs/2107.11877) relates optimal rotations and geometric entanglement to quantum speed limits. The setting protocol and the cut whose interactions are charged have to be specified to interpret such quantities physically. No priority claim is made.
