[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R140/Window/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Where did the sign go?

[Model](../Pair/README.md) · [Kernel and spectrum](../Transport/README.md) · [Numerical check](../../../../papers/signal-2026-12-25/Inside-R140/Window/check.py) · [Transcript](../../../../papers/signal-2026-12-25/Inside-R140/Window/check.txt)

Two detectors can see precisely the same photons and disagree about whether there was any information. One sums all the path differences. The other first separates the matched wave shapes. Two differences of $+1$ and $-1$ make the first detector abstain. Either difference suffices for the second.

## 1. Best possible unambiguous reading after discarding a finite pump

Assume equal prior probabilities for the two signs, no mistakes permitted, one definite-number pump and unrestricted joint daughter measurements within each total $K$. The two branches have equal block probabilities $p_k$. Each nonempty block is pure because the discarded pump has a unique state at $N-k$. The negative branch is the positive one with the balanced $a$ labels interchanged by $S$. With normalized positive-branch block $\phi_k$, the **minimum inconclusive probability** is

```math
Q_*=\sum_k p_k |\langle\phi_k|S|\phi_k\rangle|.
```

To prove it, a measurement can first resolve the orthogonal blocks. Within one block, the two conclusive outcomes cannot contribute to the overlap. The inconclusive effect contributes at most the geometric mean of the two failure probabilities by Cauchy–Schwarz, bounded by their average. Equality follows by mapping the two states isometrically to outputs with squared amplitude $1-|d|$ on distinct success labels and $|d|$ on one shared failure label with relative phase chosen to give overlap $d$. This preserves the Gram matrix. This is the familiar two-state [unambiguous discrimination principle](https://arxiv.org/abs/quant-ph/0007063).

Only $D_r=0$ can contribute since exchanging the $a$ labels sends every other occupied subspace to an orthogonal one. Thus $`Q_*`$ is at most the total tie probability $Q$. It can be smaller. The [finite ring calculation](../../../../papers/signal-2026-12-25/Inside-R140/Pair/check.txt) evaluates both without assuming weak depletion. At $N=5,T=6$, the total tie is 0.229538 and optimum failure is 0.200757. A joint optimal measurement need not be available to a simple counter.

## 2. The matched waves are sufficient in the ideal limit

For a prescribed source, or its total-count dephasing, let $\lambda_j=s_j(\beta_T)^2$ for one path. The two species have a matched basis by singular decomposition of the pair amplitude. To see this at finite cutoff, the vacuum evolved by the quadratic law is annihilated by linear combinations of one species and the other's creators. Inverting the annihilation blocks (their squared singular values are at least one) gives relations $r\psi=Z a^\dagger\psi$, $a\psi=Z^t r^\dagger\psi$ with $`\|Z\|<1`$ by the canonical commutators. The normalized solution is proportional to $\exp(r^\dagger Z a^\dagger)|0\rangle$ in index notation. Diagonalizing $Z$ gives independent paired amplitudes $`\sqrt{1-z_j}\,z_j^{n/2}`$ in number $n$ with $z_j=\lambda_j/(1+\lambda_j)$. Both paths use the same spatial modes. Summable means justify the count limit by truncation.

In the balanced basis, read the path difference **within each mode** on each side. Use any nonzero difference and its partner. With an agreed ordering the two sides can use the first such index and compare the signs. There is no error. If all differences vanish, the states have identical amplitudes on that subspace. Those amplitudes contribute nonnegatively to every block overlap. The preceding lower bound is attained, even after dephasing. Summing the equal-occupation probabilities of two independent geometric variables in each mode gives

```math
\boxed{Q_*=\prod_{j\ge0}(1+2\lambda_j)^{-1}.}
```

Resolving the first $m$ modes alone already gives the corresponding partial product. The [critical spectrum](../Transport/README.md) gives $\lambda_j/T^2\to c_j=1/[\pi^4(2j+1)^2]$ for every fixed $j$. Hence for any fixed $m$ the partial failure is asymptotic to $`T^{-2m}\prod_{j<m}(2c_j)^{-1}`$. Full optimal failure goes to zero faster than every inverse power. This argument does **not** give an exponential rate. It requires calibrated matched modes at each chosen read time, lossless collection and the ideal linear model. Finite depletion can spoil the mode-by-mode rule even when the overall rule is exact. Its optimal bound in §1 still applies. For fixed regulators its difference from the dephased ideal optimum is at most $2e(T)$ of [Cost](../Cost/README.md), by testing the dephased states against the norm-one observable $\sum_k \epsilon_k P_k S$, with block signs maximizing the respective real overlaps.

## 3. A constant for the detector that only keeps totals

For either sign let $K_+,K_-$ denote the two independent $r$ counts in the ideal balanced basis, each a sum of independent geometric variables of means $\lambda_j$. Fourier inversion of their difference gives

```math
 Q=\Pr(K_+=K_-)=\frac1{2\pi}\int_{-\pi}^{\pi}
 \prod_j(1+4\lambda_j(1+\lambda_j)\sin^2(u/2))^{-1}\,du.
```

Put $u=t/T^2$. Convergence of $\lambda_j/T^2$ in sum norm gives convergence of the logarithm of the product at fixed $t$, using $\log(1+x)\le x$ on nonnegative tails. On the dilating interval the first mode alone dominates the integrand by $1/(1+a t^2)$ for some $a>0$ at large $T$, since $|\sin(u/2)|\ge |u|/\pi$. Dominated convergence yields

```math
\lim T^2Q=C=\frac{1}{2\pi}\int_{\mathbb R}\prod_{j\ge0}(1+c_j^2t^2)^{-1}dt
=8\pi\int_0^\infty\frac{x\,dx}{\cosh x+\cos x}
\simeq43.1980665.
```

For the last equality use the cosh product in Transport at conjugate arguments $\sqrt{\pm it}/(2\pi)$, valid by compact convergence or continuation. The denominator product is $(\cosh x+\cos x)/2$ for $t=2\pi^2 x^2\ge0$. As $\mathbb E K\sim T^2/(4\pi^2)$ on two paths,

```math
\boxed{Q\,\mathbb E K\longrightarrow C/(4\pi^2)\simeq 1.0942198.}
```

This limit prices an information loss of **this detector**. The matched-mode detector evades it with exactly the same incident state. The [numerical check](../../../../papers/signal-2026-12-25/Inside-R140/Window/check.txt) uses two grids on $[-1/2,3/2]^2$ in scaled coordinates, the exact kernel on that window and numerical quadrature. It also checks the constant with a separately integrated 2,000-factor product. The last digits of very small probabilities depend on spatial resolution and the window. All times are dimensionless.

## 4. A stress test with losses

Suppose each daughter is counted independently with the same efficiency $0<\eta<1$. Measured differences no longer have guaranteed signs. Nevertheless the total-count rule has vanishing probability of **error or abstention** in the ideal large-time limit. Condition on true counts. Each detected difference has variance $\eta(1-\eta)K$ and mean $\eta D$ for its own true difference. For $|D_r|>L$, Chebyshev and a union bound give at most $2(1-\eta)\mathbb E K/(\eta L^2)$ for a bad outcome in that region. Elsewhere condition on all but the first geometric mode in $K_+$. Its maximum point mass gives a bound $(2\lfloor L\rfloor+1)/(1+\lambda_0)$. Taking $L=T^{4/3}$ makes the sum $O_\eta(T^{-2/3})$. This is an upper bound. Unequal efficiencies between paths can introduce a bias proportional to $K$ and this proof then fails. Loss also invalidates the zero-error guarantee of the matched-mode protocol.
