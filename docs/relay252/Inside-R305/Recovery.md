[Reading edition](../README.md) · [R305 overview](../R305.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R305/Recovery.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R305/index.html)

# When a correct label certifies quantum recovery

Daniel John Murray · R305 · 27 December 2026 UTC · [Guide](README.md) · [Ring](Ring.md) · [Singular-value check](../../../papers/relay-2026-12-28/Inside-R305/singular.py) · [Result](../../../papers/relay-2026-12-28/Inside-R305/singular.txt)

Imagine that the same reader must pass three tests. First, identify one of 70 named configurations. Second, preserve a uniform quantum correlation with a reference. Third, preserve even the most fragile correlation the examiner could choose. Which tests agree?

The answer depends on the record the reader makes. For a single binary count, the second test equals the best guessing score in the **hardest orthonormal alphabet**. A pair of eigenvectors determines the third. We can compute both from the count probabilities of special inputs without simulating any hidden environment after the count.

## 1 · What is given

For each outcome $b$ the remaining system is described by **one** linear map $V_b$ on the $K$-dimensional input. The classical outcome survives, with effects $E_b=V_b^\dagger V_b$ summing to identity. The receiver may apply any trace-preserving quantum operation conditional on that outcome. Discarding additional inaccessible information in a branch changes this problem. We return to finite collection at the end.

Write $S_b=\sqrt{E_b}$. Reversing the isometric part of the polar decomposition gives the recovered channel $\rho\mapsto\sum_b S_b\rho S_b$. Extend the inverse on unused output directions by any channel, for example by preparing a fixed state there. Call this the polar recovery.

Fidelity here is the **squared** overlap with the desired pure joint state of input and an isolated reference, $F=\langle\Psi|\rho_{\rm out}|\Psi\rangle$. For a general recovery with Kraus maps $R_{b\ell}$ and reduced input $\rho$, the fidelity is

$$
 F(\rho,R)=\sum_{b,\ell}|\mathrm{Tr}(\rho R_{b\ell}V_b)|^2.
$$

For each fixed $\rho$ the maximum is $`\sum_b\|V_b\rho\|_1^2`$ with the trace norm. Indeed, the Euclidean norm of the vector of amplitudes in one branch is its largest absolute inner product with a unit vector. The corresponding linear combination of recovery Kraus maps is a contraction by Cauchy–Schwarz and trace preservation. The trace norm bounds its overlap with $V_b\rho$. Reversing the polar isometry of $V_b\rho$ attains the bound in one Kraus map, with completion on the unused complement.

Consequently the maximally entangled input $\rho=I/K$ has optimal fidelity

```math
 F_{\rm full}=\sum_b (\mathrm{Tr}\,S_b/K)^2.
```

This is the Choi-state test. It is distinct from the mean fidelity over unentangled pure states. Even for noncommuting effects there is an exact variational formula for the worst entangled input,

```math
 F_*=\max_R\min_\rho F(\rho,R)=\min_\rho\sum_b\|S_b\rho\|_1^2.
```

The finite-dimensional convex minimax theorem applies since the payoff is convex and continuous in the density matrix (sum of squares of absolute linear forms) and affine and continuous in the family of recovery channels represented by Choi matrices. Both domains are compact and convex. The trace norm is invariant under the polar isometry. This argument does not require the pointwise optimal maps for different inputs to agree.

For context, compare [Gregoratti and Werner](https://arxiv.org/abs/quant-ph/0209025) on environment-assisted correction and [Bény and Oreshkov](https://arxiv.org/abs/0907.5391) on worst-case recovery and its environmental dual. The results below follow directly for the specified record. No claim of historical priority is needed.

## 2 · Which classical experiment matches the full quantum test?

Let $P(\mathcal B)$ be the best probability of naming a uniformly drawn member of a known orthonormal input basis $\mathcal B$. The measurement may be chosen for that basis. Polar recovery followed by the basis measurement gives

$$
 P(\mathcal B)\ \ge\ \sum_b \frac1K\sum_{i\in\mathcal B}
 \langle i|S_b|i\rangle^2\ \ge\ F_{\rm full}.
$$

The last gap is the sum of variances. Therefore equality requires each $S_b$ to have constant diagonal $`c_b=\mathrm{Tr}\,S_b/K`$ in this same basis. This is also sufficient. Cauchy–Schwarz applied after $S_b^{1/2}$ gives

$$
 S_b|i\rangle\langle i|S_b\preceq c_b S_b.
$$

Every guess measurement on the output pulls back by the polar isometry to one on the support of $S_b$. Multiply the inequality by its effect for guess $i$, trace, and sum over labels with weight $1/K$. Branch success is at most $c_b^2$. Summing proves equality.

For commuting effects, take the discrete Fourier basis of any common eigenbasis. Every coordinate has squared magnitude $1/K$, giving simultaneous constant diagonals. Conversely the eigenbasis itself is perfectly distinguishable. Thus

$$
 \boxed{\ \min_{\mathcal B}P(\mathcal B)=F_{\rm full},\qquad
 \max_{\mathcal B}P(\mathcal B)=1 \quad\text{for commuting effects}.\ }
$$

This includes every binary count because $E_0=I-E_1$. The two readings test different questions about a single physical process.

**Failure with four outcomes.** Take the qubit effects $E_b=(I+n_b\cdot\sigma)/4$, where $\sigma$ are Pauli matrices and $n_b$ point to the vertices of a regular tetrahedron. Each branch has rank one, so the outcome carries all the usable signal and $F_{\rm full}=1/2$. An alphabet of antipodal states along unit $u$ gives $P=1/2+\sum_b |n_b\cdot u|/8$. These four dot products sum to zero and their squares sum to $4/3$. Their absolute sum is at least $\sqrt{8/3}$ because positive and negative parts have equal total mass and each sum of squares is at most the square of its mass. Equality holds along a difference of two vertices. Hence the worst classical alphabet still scores **0.704124**. This rules out extending the equality to all counts. See [calculation](../../../papers/relay-2026-12-28/Inside-R305/frame.txt).

## 3 · Which pair exposes the worst error?

For commuting effects define the nonnegative unit vectors $`u_i=(\sqrt{e_{bi}})_b`$ from their eigenvalues on common eigenvector $i$. For any input let $p_i$ be the diagonal of its reduced state in this eigenbasis. Polar recovery gives

```math
 F=\left\|\sum_i p_i u_i\right\|^2.
```

For every $p$ a diagonal reduced state exists, purified as $\sum_i\sqrt{p_i}|i,i\rangle$. For this state the fixed-input optimum in §1 equals the last expression, since $\rho$ commutes with every $S_b$. Thus one polar recovery attains the worst-case optimum for all these tests and $`F_*`$ is the squared distance of zero to the convex hull of the $u_i$.

For a binary count let $\theta_i=\arcsin\sqrt{e_{1i}}$, so $u_i=(\cos\theta_i,\sin\theta_i)$. Let $\Delta=\theta_{\max}-\theta_{\min}$. Projection on the angular bisector of the two extremes is at least $\cos(\Delta/2)$ for every point. Equal weights on the endpoints attain it with zero transverse component. Therefore

```math
 \boxed{\ F_*=\frac{1+\cos\Delta}{2},\qquad
 \cos\Delta=\sqrt{e_{\min}e_{\max}}+\sqrt{(1-e_{\min})(1-e_{\max})}.\ }
```

Here $e$ refers to click probabilities on the eigenvectors. The two-dimensional drawing is a representation of those probabilities. No physical space or spatial metric was inferred from it.

## 4 · The operational error is exactly the deficit

For the same commuting model the least possible half diamond distance of the recovered channel to perfect transfer is $`1-F_*`$. This is the largest trace distance an examiner can reveal using any joint input and reference, minimized over decoders. The pure reference witness in §3 gives the lower bound for every decoder by testing its projector.

For the converse use polar recovery. By convexity it suffices to consider pure inputs. Write the joint input as $\sum_i\sqrt{p_i}|i\rangle|\phi_i\rangle$. The combined vectors are orthonormal on the support because the first factors are, even if the reference vectors are not. In this basis the ideal state minus the recovered state is

```math
 T_{ij}=\sqrt{p_i p_j}\,(1-u_i\cdot u_j).
```

It has zero trace and at most one positive eigenvalue since it is a rank-one projector minus a positive matrix. Thus half its trace norm equals its largest eigenvalue, including the zero case. All entries are nonnegative, so absolute values of components can only increase a Rayleigh quotient. For a nonnegative unit test vector $y$ write $w_i=\sqrt{p_i}y_i$, with $s=\sum_i w_i\le1$ by Cauchy–Schwarz. The quotient is

```math
 s^2-\left\|\sum_i w_i u_i\right\|^2\ \le\ s^2(1-F_*)\ \le\ 1-F_*.
```

Use the normalized weights if $s>0$, with zero immediate otherwise. This proves the equality including arbitrary reference dimensions.

## 5 · The eight-site test

Use the [eight-tick ring and collection convention](Ring.md). For the first count the two effects are complementary rank-35 projections in 70 dimensions. For the second, $V_1$ has at most 56 independent rows, so $e_{\min}=0$. Hence $\cos\Delta$ is the smallest singular value of $V_0$, about 0.0238266. The sums of singular values of $V_0,V_1$ give $F_{\rm full}$.

| Test | First packet | Second packet |
|---|---:|---:|
| Optimal label success for the named configurations | 0.51808559 to 0.51808560 | 0.77117165 to 0.77117167 |
| Full reference fidelity | 0.5 | 0.76791542 to 0.76791544 |
| Worst reference fidelity | 0.5 | 0.51191330 to 0.51191332 |
| Minimum half diamond error | 0.5 | 0.48808668 to 0.48808670 |

The entries at exactly one half refer to the granted remaining body or infinite collection. For 521 packets allow $4\cdot10^{-12}$ additional absolute uncertainty at these exact halves. The other enclosures already include that margin.

**Numerical argument.** [The replay](../../../papers/relay-2026-12-28/Inside-R305/singular.py) uses the integer propagation in [ring.py](../../../papers/relay-2026-12-28/Inside-R305/ring.py). A floating-point thin singular value decomposition proposes factors with grid $10^{-14}$. Integer squared Frobenius checks bound both column-frame Gram errors and the reconstruction error by $10^{-11}$ each, with proposed singular values ordered in $[0,1]$. Replacing the frames by exact isometries moves each by at most $10^{-11}$ in operator norm since $|\sqrt x-1|\le |x-1|$. These errors together with the branch construction error below $10^{-19}$ give operator error below $10^{-10}$. Singular value stability by the variational characterization gives that same error for every ordered value. Each trace divided by 70 is in $[0,1]$, so the sum of the two squared means changes by at most $4\cdot10^{-10}$. The script leaves extra margins.

**Finite collection.** Granting the remaining body at the count gives an upper bound on recoverability from the outgoing packets. Conversely the successful sector of the collection, recognized by total retained occupation, is $J\sqrt{I-F}$ with $0\preceq F\preceq\epsilon I$, $\epsilon<2\cdot10^{-12}$ by Ring. Undo $J$ and complete the failure sector arbitrarily. For a unit vector jointly with any reference the success vector moves by at most $\epsilon$. Its subnormalized density operator changes in trace norm by at most $2\epsilon$, and failure adds mass at most $\epsilon$. This remains true averaged over branches with their probabilities. Thus the extra trace distance is at most $2\epsilon$, also bounding changes in each tested probability after any further channel. The infinite collection achieves the granted values as a limit.

**An experiment that separates the claims.** Calibrate the binary count independently on its input space. From its measured effect choose a common eigenbasis, a Fourier basis of that eigenbasis and the two extreme eigenvectors. Freeze the count, decoder and basis choices before testing fresh preparations. Compare the eigenbasis and Fourier guessing rates under the polar decoder with the full reference overlap. Then prepare equal correlated amplitudes of the two extremes with an isolated reference qubit, decode, and measure the projector onto the original joint state. Include all count outcomes and failed collections. A two-level check with click eigenvalues 0.2 and 0.8 predicts unit eigenbasis success and 0.9 for both Fourier success and the reference tests. A separation between the two reference tests requires additional levels or unequal degeneracies. To test a claim of optimality independently, certify the effect and the single-map condition as well as implementation errors. A poor decoder alone can lower every measured score.

These predictions test an ideal quantum instrument and its calibration. No physical observation is reported. They do not select the ring dynamics, an actual horizon, or a unique theory of nature. For a test with a random choice among **noncommuting** counts, see [Delay](Delay.md).
