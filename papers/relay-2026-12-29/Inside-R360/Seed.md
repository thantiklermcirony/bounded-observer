# What if the observers already share a past?

**R360 · Extension to free classical coordination · Written proof and rational certificate**

[Early protocol](Early.md) · [Late protocol](Late.md) · [Certificate](seed.py) · [Output](seed.txt)

Observers usually have shared records before an experiment starts. What if the two sides have any amount of **classical** shared information for free? Charge only their subsequent interaction, using the same budget $\theta$ in every branch. The classical variable is independent of the freely selected settings. Conditioned on it, both sides start in a product state. Pre-existing shared entanglement is excluded. If a pre-entangled pair is free, even the endpoint below can cost zero.

Consider unbiased signs for questions $`x,y\in\{0,1\}`$, with product means $E_{xy}=q(-1)^{xy}$ and $q\ge0$. The CHSH sum is $S=E_{00}+E_{01}+E_{10}-E_{11}=4q$. At $q=1/\sqrt2$ the results are

| What the two devices could share initially | Questions accessible during contact | Questions chosen after contact |
|---|---:|---:|
| Independent resources | $\pi/8$ | $\pi/4$ |
| Unlimited shared classical information | About 0.21199012 | $\pi/4$ |

Thus the ratio of the two minimum budgets grows from two to about **3.705**. This concerns the integrated norm of interaction under unrestricted control across the specified split. It is not a ratio of durations for a fixed machine.

## 1. Reducing the whole table to one sum

Averaging over classical branches cannot increase the best $S$. Conversely, shared random bits allow either protocol to convert any attainable sum into this exact unbiased table at $q=S/4$. Choose uniform independent bits $u,v$ shared by the sides. Ask the original procedure questions $x\oplus u,y\oplus v$. Multiply the two output signs respectively by $(-1)^{vx+uv}$ and $(-1)^{uy}$. The signed product at each question pair now averages the four original signed products. A further fair shared flip of both answers sets each mean to zero. Local randomization can reduce any nonnegative visibility to a smaller one. These procedures cost no interaction in this version. Only the settings on the same side are used for local relabelling.

## 2. Late choices

Put $\alpha=\min(\theta,\pi/4)$. The exact maximum is

$$S_{\rm late}=2\sqrt{1+\sin^2(2\alpha)}.$$

To see this, condition on a shared label. Keep a local purification and dilate the binary observables as in [Late](Late.md). Within each side the two Hermitian involutions have a common decomposition into blocks of dimension one or two. Indeed, either involution exchanges the conjugate eigenspaces of their unitary product. Pair orthonormal basis vectors through that exchange, and diagonalize on the real-eigenvalue spaces where the involutions coincide up to sign.

For each pair of local blocks write $p_j$ for its squared state weight and $s_j\in[1/2,1]$ for the largest squared Schmidt coefficient of its normalized vector, omitting zero weights. The CHSH operator is block diagonal. Its absolute expectation per block is at most

$$F(s_j)=2\sqrt{1+4s_j(1-s_j)}.$$

A one-dimensional block on either side gives at most two, as does a scalar observable in a two-dimensional block since the local signs then commute. For nontrivial two-level signs use the Pauli representation. In Schmidt coordinates the product matrix is $\mathrm{diag}(\ell,-\ell,1)$, $\ell=2\sqrt{s_j(1-s_j)}$. The sum and difference of the two unit measurement vectors on the right are orthogonal, with squared lengths adding to four. By Cauchy–Schwarz the sum is at most twice the root of the sum of the squared lengths of the images of two orthogonal unit vectors, at most $2\sqrt{1+\ell^2}$. Equality uses the longitudinal and one transverse direction with the two lengths in ratio $1:\ell$.

The full largest squared Schmidt coefficient $c^2$ satisfies $c^2\le\sum_j p_j s_j$. Indeed the coefficient matrix split into blocks has operator norm at most the Frobenius norm of the matrix of block operator norms, by the block triangle inequality. Their squares are $p_j s_j$. If $\theta\le\pi/4$, the latter sum is at least $\cos^2\theta$ by deletion of the interaction. Since $F$ is concave and decreasing on $[1/2,1]$, Jensen bounds the average by $F(\cos^2\theta)$. Above $\pi/4$ just use $F(1/2)$. A single Schmidt pair at angle $\alpha$, the optimizing directions and the shared relabelling attain the bound. The bound holds even when the per-branch means are biased.

Thus the exact late price is zero for $q\le1/2$, then $\tfrac12\arcsin\sqrt{4q^2-1}$ through $q=1/\sqrt2$. Larger $q$ is impossible. At the endpoint the free past makes no difference to this price.

## 3. Early choices

Take $0\le\theta<\pi/4$. Write $C=\cos(2\theta)$, $T=\sin(2\theta)$. Delete the interaction in one branch. The local signs have some means $a_x,b_y\in[-1,1]$, so the four success probabilities for the condition $ab=(-1)^{xy}$ are $(1+z)/2$ with $z=(-1)^{xy}a_x b_y$.

The maximal signed product at a given $z$ after the interaction is

```math
G(z)=\begin{cases}Cz+T\sqrt{1-z^2}&z\le C,\\1&z\ge C.\end{cases}
```

Indeed the angle to the success subspace is $\tfrac12\arccos z$. The available action reduces it by at most $\theta$. This follows from the two-outcome affinity bound in [Early](Early.md). Rotate directly between the normalized success and failure components to achieve it, choosing a direction in a missing subspace if necessary. Orthogonal question registers combine all four rotations by a direct sum of norm at most the budget. We can choose initial product readout amplitudes to realize the given local means.

The function $G$ is increasing up to $C$ and constant afterwards. For nonzero local means the four signs of $z$ have odd negative parity. With three negatives, flipping a row or column of two negatives improves or preserves the sum. A single negative can be placed last by renaming rows and columns and compensating local signs. Zero means follow by continuity. The row and column not meeting the negative cell each contain only favorable entries. Raise their local magnitudes to one. For the two remaining magnitudes $a,b$ there is no benefit above $C$, since their positive entries already saturate and reducing them improves the negative entry. Consequently

$$
S_{\rm early}(\theta)=\max_{0\le a,b\le C}
\left[1+C(a+b-ab)+T\left(\sqrt{1-a^2}+\sqrt{1-b^2}+\sqrt{1-a^2b^2}\right)\right].
$$

For $\theta\ge\pi/4$ the value is four, attainable from zero biases. This compact maximization and the relabelling give the exact criterion for any visibility. There is no assumed symmetry $a=b$.

## 4. A certified interval at the endpoint

Write $t=\tan\theta$, so $C=(1-t^2)/(1+t^2)$ and $T=2t/(1+t^2)$. The [rational calculation](seed.py) shows

$$0.21522385<\tan\theta_{\rm early,min}<0.21522386
\qquad(q=1/\sqrt2).$$

At the lower value the proof covers $[0,C]^2$ with 367 rectangles. In each rectangle, for $r=a,b,ab$ use its value $r_0$ at the center and bound

$$\sqrt{1-r^2}\le\frac{1-r_0r}{\sqrt{1-r_0^2}}.$$

This follows by Cauchy–Schwarz for two unit vectors. Round the positive denominator down by integer squaring. The resulting upper bound is affine in each coordinate separately. All four corners in every rectangle give a sum strictly below $2\sqrt2$. At the upper value a single pair $a=0.145107,b=0.882387$ suffices, rounding the radicals down. The sum strictly exceeds the target. Continuity and monotonicity in the action budget prove the bracket. Only the final angular conversions are floating point.

## Scope and prior work

The block reduction has long been used for two binary observables, including by [Masanes](https://arxiv.org/abs/quant-ph/0512100). The two-qubit connection between entanglement and the CHSH maximum is treated by [Verstraete and Wolf](https://arxiv.org/abs/quant-ph/0112012). The calculation here compares two information timings under the same interaction budget. It establishes no priority. The observables are freely available ideal controls and the initial state class is stipulated. Determining whether a physical apparatus really has that initial state, or retains an uncharged quantum memory, is a separate problem.
