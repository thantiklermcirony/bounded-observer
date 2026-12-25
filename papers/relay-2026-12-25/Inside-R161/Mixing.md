# Can the observer prepare a useful state by random motion?

**R161 · Stopped walks, trace calibration and finite observation limits**

[The return criterion](README.md) · [Exact examples](mixing.py) · [Results](mixing.txt)

Imagine starting from one known state and tossing a coin after each pulse. A stop sends the system to the detector. A continuation sends it through another randomly chosen pulse. In a fixed finite system this is enough to give positive weight to every reachable direction. Whether the detector can compare those directions depends on a further property. Can they both contribute in the **same run**?

Below we give a protocol that guarantees both properties without knowing the dimension. Its cost is a tail of arbitrarily long histories. We also give a separate test of averaging to a trace, and show why apparent convergence can be misleading. The fixed schedule in the [main argument](README.md) is more economical for the specified affine problem. The stopped walk works for a general finite list of controls, with no special ordering.

## 1. One recorded path

Take a pure starting state $\psi$ and finitely many Hermitian controls $H_j$ on a finite complex space. Let $\mathcal U$ be the span of all products of the $H_j$ applied to $\psi$, including the empty product. It reduces the controls. In the affine problem one can take the controls at zero and at the basis settings. Assume that the final interrogations also preserve $\mathcal U$.

Use one tick $\tau>0$ with the independently justified bound

$$
\tau(\lambda_{\max}(H_j)-\lambda_{\min}(H_j))<\pi
$$

for every control. Write $V_j=\exp(-i\tau H_j)$. The pulse alphabet contains all $V_j$ with positive probabilities. Draw its letters independently with a common distribution. Other letters, if present, must preserve $\mathcal U$. Stop before each draw with probability $1-z$, where $`0<z<1`$. Thus the preparation length $K$ has law $(1-z)z^k$ for $k=0,1,\ldots$. The mean length is $z/(1-z)$. Keep the path in a classical register. Write $W$ for its unitary product and $v_W=W\psi$.

Interrogate by $U$, undo the path with $W^\dagger$, and check return to $\psi$. This needs inverse pulses and a reliable source test. Each trial uses one path and has conditional success probability $|\langle v_W,Uv_W\rangle|^2$. Arbitrary overall phases of the forward and reverse products are harmless. The apparatus must preserve the internal state during setting changes.

**Faithfulness.** The average state $\rho_z=\mathbb E |v_W\rangle\langle v_W|$ is strictly positive on $\mathcal U$. The tick bound separates the eigenphases of each control on distinct energies. Interpolation on that finite set expresses $H_j$ as a polynomial in $V_j$, and conversely. Thus the span of the prepared vectors is all of $\mathcal U$. Each finite word has positive probability. A zero quadratic form for $\rho_z$ forces orthogonality to every one of them.

**Joint visibility.** For any finite collection of nonzero projections on $\mathcal U$, each **pair** has positive joint probability weight

```math
\mathbb E\bigl[\|P v_W\|^2\|Q v_W\|^2\bigr]>0.
```

Here $P,Q$ need not commute with the controls. Choose one word in just the $V_j$ seeing $P$ and another seeing $Q$, and concatenate their lists of letters. First allow a separate real duration at each position. Setting the other word's durations to zero recovers each individual witness. Choose a nonzero scalar component of $P v$ at its witness and one of $Qv$ at its own. Each component is a nonzero analytic function of the durations, so their product is nonzero somewhere. For example the first stays nonzero on an open box, and vanishing of the second throughout that box would force it to vanish identically.

The product is a finite exponential sum. At each position its frequencies are sums of two eigenvalues of that position's control. They have spread strictly below $2\pi/\tau$. Merge equal frequencies. Values at nonnegative integer multiples of $\tau$ in every position determine all coefficients by the invertible Vandermonde matrix in each variable. Thus the product is nonzero at some such tick choice. Repeating or omitting letters realizes it as one finite word of positive probability. No estimate of the dimension or of the necessary number of repetitions was used. The stronger tick condition for sums is sharp as a universal guarantee. At equality take Pauli controls $X,Z$ and $\tau=\pi/2$. From the first computational basis state their pulses only preserve or swap the two basis vectors up to phase. Both basis states occur, the algebra is irreducible and the average state is faithful. Yet the two $Z$ eigenprojections never both have weight on one path. Even an infinite walk misses the gap in a $Z$ interrogation.

The single-path statistic is

$$
S(U)=\mathbb E|\langle v_W,Uv_W\rangle|^2.
$$

In general it exceeds $|\mathrm{Tr}(\rho_z U)|^2$ by the variance of the complex amplitude. Use the **same path** for the two phase labels in the probability expansion. For spectral projections $P_j$ of the measured generator their weights are $`\mathbb E[\|P_j v_W\|^2\|P_l v_W\|^2]`$. This is a mathematical expansion of one return bit. No joint energy readout is needed.

For the early test of [R161](README.md), let $X=1-\cos(\kappa(\alpha_j-\alpha_l))$ for slope labels drawn conditionally independently given the path. Write $\mu_j=\mathbb E X^j$. Under the main phase bound, $\mu_1>0$ and $\mu_1\mu_3=\mu_2^2$ give a single nonzero gap because every pair can contribute. The probability of crossing between slope groups is $q=\mu_1^2/\mu_2$. For the late random delay the within-group maximum is $1-q$. Joint visibility applies also to the spectral projections of the intercept compressed inside a slope group. Two distinct intercepts there give a strictly positive loss. This recovers the weighted test on the reachable space. For the infinite path ensemble one may take limits word by word and then average by bounded convergence.

**Why faithfulness alone is weaker.** Use labels $-1,0,1$ and prepare any of four equal-amplitude states, uniformly. Use either adjacent pair of labels with either relative sign. Their average state has diagonal $(1/4,1/2,1/4)$ and is faithful. Yet no path ever compares the outer labels. The third-moment defect vanishes exactly for this experiment. Sampling labels independently from the average state instead would give a positive defect. [The calculation](mixing.txt) records both numbers. This example concerns the gap criterion on one ray.

## 2. What a finite history budget can certify

The stopped protocol has finite expected length and no finite maximum. An implementation that substitutes any valid readout on the tail $K>L$ changes an average bit probability by at most $z^{L+1}$. If both the forward and reverse pulse calls count, the mean number before and after the interrogation together is $2z/(1-z)$. Storing an unrestricted path still requires an unbounded worst-case memory. A hard cap requires a tail allowance.

For a fixed candidate gap coordinate $a$, the nonnegative cost

$$
R(a)=\mathbb E[X(X-a)^2]=\mu_3-2a\mu_2+a^2\mu_1
$$

uses the first three return probabilities. Fix a path $w$ of length $m$ with letter probabilities $p_j$ in its successive positions. It has mass $\pi_w=(1-z)z^m\prod_{j=1}^m p_j$. An upper bound $R(a)\le\delta$ implies, for any $b,\eta>0$,

$$
\Pr[X\ge b,\ |X-a|\ge\eta\mid W=w]\le
\frac{\delta}{\pi_w b\eta^2}.
$$

Here $W=w$ denotes the specified recorded word, even if another word has the same product. This follows by retaining only its nonnegative contribution. If the word is appended after a fresh stopped preparation, replace $\pi_w$ by $z^m\prod_j p_j$, since this is the probability of that suffix after at least $m$ draws. Conditional on this event the preceding word has its original law. Thus the bound can cover an additional specified intervention without a dimension estimate or a mixing rate. Rare interventions can make it vacuous. A finite experiment needs an upper confidence limit for the cost, including timing, truncation and finite-setting errors. An observed small value without those allowances is insufficient.

## 3. When a long random walk produces a trace

There is a distinct use of random control. To reach a state commuting with all controls, take independent lazy steps on the density matrix,

$$
\mathcal L(X)=\frac12 X+\frac1{4s}\sum_{j=1}^s
 (V_j X V_j^\dagger+V_j^\dagger X V_j).
$$

The pulses and their inverses are chosen equally often in distribution. Each step stays idle with probability $1/2$. In Hilbert–Schmidt inner product, $\mathcal L$ is self-adjoint with spectrum in $[0,1]$ because its non-idle part is a self-adjoint average of isometries. For Hermitian $X$,

```math
2\langle X,(I-\mathcal L)X\rangle
=\mathrm{Tr}(X^2)-s^{-1}\sum_j\mathrm{Tr}(X V_j X V_j^\dagger)
=\frac1{2s}\sum_j\|X-V_j X V_j^\dagger\|_2^2.
```

The fixed space is exactly the commutant of the controls. Thus $\mathcal L^k\rho_0$ converges to its orthogonal projection $\rho_\infty$ onto that space, with $\rho_0=|\psi\rangle\langle\psi|$. This state is faithful on $\mathcal U$. Indeed its kernel there would have a projection commuting with the controls. Its expected weight would then equal its weight in $\rho_0$, namely zero. A reducing subspace orthogonal to $\psi$ is orthogonal to its entire orbit.

The expectation $\mathrm{Tr}(\rho_\infty A)$ is tracial on the generated algebra by commutation and cyclicity. In an irreducible sector this gives $I/N$ as the state, since any nonscalar Hermitian element of the commutant would have a proper reducing eigenspace. For clarity, suppose the algebra is presented in blocks $\bigoplus_\alpha M_{n_\alpha}\otimes I_{m_\alpha}$ on the cyclic space. Its commutant consists of blocks $I_{n_\alpha}\otimes Y_\alpha$, by testing the matrix units. Orthogonal projection then gives

```math
\rho_\infty=\bigoplus_\alpha\frac{I_{n_\alpha}}{n_\alpha}\otimes
  \mathrm{Tr}_{n_\alpha}(P_\alpha \rho_0 P_\alpha).
```

On this algebra the trace is a mixture of normalized block traces with weights $`\|P_\alpha\psi\|^2`$. A random walk made from the same controls preserves those weights exactly. The expectation agrees with the normalized full trace on the algebra only when they equal $n_\alpha m_\alpha/N$ for every block. Equality of the state itself with $I/N$ additionally requires the multiplicity matrix in each block to be proportional to the identity. Even either trace equality gives no general right to replace the single-path statistic with the squared trace. The joint-visibility route bypasses that substitution.

### A test using two classical records

For any state $\sigma$ prepared by a mixture of control words starting at $\psi$, define the overlap deficit

$$
D=\mathrm{Tr}(\sigma^2)-s^{-1}\sum_j\mathrm{Tr}(\sigma V_j\sigma V_j^\dagger).
$$

Draw two histories independently from that mixture. For the first term run one history and undo the other, then test return to $\psi$. For the second insert one uniformly chosen pulse before undoing the second history. Averaging gives the displayed terms by the pure-state overlap formula. The experiment uses one system at a time and no controlled superposition of words.

Here histories use only the $V_j$, their inverses and idles. Every mixture of these histories has the same fixed-space projection as $\rho_0$ since it agrees on the commutant. Therefore $D=0$ **if and only if** $\sigma=\rho_\infty$. To turn small $D$ into a distance bound, let $\gamma$ be a justified positive lower bound on $1-\lambda$ for nonfixed eigenvalues of $\mathcal L$. On the nonfixed space the spectral theorem gives

```math
\|\sigma-\rho_\infty\|_2^2\le D/(2\gamma),\qquad
\|\mathcal L^k\rho_0-\rho_\infty\|_2
\le (1-\gamma)^k\|\rho_0-\rho_\infty\|_2.
```

One can take $0<\gamma\le1$. For the geometric stopping rule on this lazy walk replace the last factor $(1-\gamma)^k$ by $(1-z)/(1-z+z\gamma)$ by summing the geometric series. These are Hilbert–Schmidt bounds. A trace-norm conversion generally costs a dimension factor.

**Failure without a rate.** On one qubit take two Hermitian involutions with Bloch axes separated by $0<\theta<\pi/2$. Conjugation reflects the Bloch vector about the respective axis. With unit axes $a,b$, the lazy map on Bloch vectors is $(aa^\top+bb^\top)/2$, with eigenvalues $(1\pm\cos\theta)/2,0$. Here the walk argument uses the two given unitaries directly, with no use of the tick hypothesis of Section 1. From a pure state on the bisector, after $k$ steps the squared distance to $I/2$ is $(1-\gamma)^{2k}/2$, while the deficit is $\gamma(1-\gamma)^{2k}$ for $\gamma=(1-\cos\theta)/2$. At $k=20$ and $\gamma=10^{-6}$ the distance squared is nearly $0.5$ and the deficit below one millionth. These controls have no nontrivial common reducing subspace. A small overlap deficit alone can be deceptive even at dimension two.

## 4. A weak coupling can hide a large physical difference

Use two copies of a spin with Pauli matrices $X,Z$. In the copy basis take

```math
H_\epsilon(p)=
\begin{pmatrix}1&0\\0&2\end{pmatrix}\otimes(p_1X+p_2Z)
+\epsilon X\otimes I .
```

Begin in the first copy with spin in the positive $Z$ state. At zero coupling the reachable space is one spin and the common squared slope law holds. At any positive coupling the algebra is irreducible. The square of the first slope isolates the two copy projections, the slopes generate each spin algebra, and the coupling links the copies. Even after subtracting an arbitrary scalar slope, the mean squared values on the two copies differ by three. The squared operator is therefore at least $3/2$ in operator norm from every scalar.

For a recorded path with total absolute duration $L$ including interrogation and inverse controls, the return probability differs from the uncoupled model by at most $\min(1,\epsilon^2 L^2)$. To see this, work in the interaction picture of the uncoupled sequence. The perturbation is off-diagonal in the copy label with norm $\epsilon$ at every instant, including reversed pulses. The first-order contribution between the initial and final first-copy states vanishes. Iterating the integral equation twice leaves a double integral with integrand norm at most $\epsilon^2$, using unitarity for the remaining evolution. The amplitude difference is at most $\epsilon^2 L^2/2$. Passing to squared moduli costs at most two. Averaging gives the same bound in expectation. For $K$ one-tick pulses and interrogation bounded by $T$, one can use $L\le 2K\tau+T$ with $\mathbb E K^2=z(1+z)/(1-z)^2$. Thus no fixed finite precision here guarantees a small operator defect.

**Numerical illustration.** To isolate the cost, [mixing.py](mixing.py) repeats just the zero-setting pulse $K$ times, with $z=1/2$. This special preparation illustrates the early statistic on the first axis. At each $K$ the weights of the outer two slopes sum to $h=\sin^2(K\epsilon\tau)$. The conditional early return at multiplier $j$ is $[(1-h)\cos(j\kappa)+h\cos(2j\kappa)]^2$. The code uses $\cos\kappa=24/25$ and computes the first two moments of $h$ exactly by the geometric series. At $\sin^2(\epsilon\tau)=10^{-6}$ the determinant $\mu_1\mu_3-\mu_2^2$ is about $2.85$ billionths while the operator defect stays fixed.

The obstruction complements the adaptive energy-readout example of [R157](https://github.com/thantiklermcirony/bounded-observer/blob/ffd108ac45eb369673b9b77d527885f00a60d45e/papers/relay-2026-12-25/Inside-R157/Limit.md). Here it concerns a recorded preparation, interrogation, reversal and return bit. The [transcript](mixing.txt) uses invented models and exact rational comparisons. The general results above are written proofs.
