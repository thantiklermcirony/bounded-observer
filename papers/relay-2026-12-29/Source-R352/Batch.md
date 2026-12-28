# One blank register for many systems

**R352 companion · Equal coverage, correlations and the cost of independence**

[Guide](README.md) · [Single preparation](Blank.md) · [Common source](../Inside-R352/Source.md) · [Exact checks](batch.py) · [Output](batch.txt)

One preparation can make all sites look identical to either observer while leaving correlations between sites. Those correlations can save a substantial amount of blank memory. In the example below, reaching 65% coverage for each observer costs asymptotically **0.18872 bits per site** if identical marginals suffice and **0.58496 bits per site** for exact independent copies.

## 1. What is supplied

On a system of dimension $d\ge2n$, take rank-$`n`$ projections $P,Q$ with $PQP=c^2P$ and $QPQ=c^2Q$, $0\le c\le1$. Use $N$ systems in $(I/d)^{\otimes N}$ and one $K$-level register in a pure state. Apply an arbitrary joint unitary, then discard the register. We charge $\log K$ for the blank register, with natural logarithms unless bits are specified. The model allows the unitary to depend on the two spaces. It assigns no cost to implementing it. No postselection, extra pure ancilla or external randomization is assumed.

Let $D=d^N$. Write $\bar P=N^{-1}\sum_i P_i$ and similarly for $Q$, where the index denotes a site. The objective is

```math
M_N(K)=\max_\rho\min\{\mathrm{Tr}(\rho\bar P),\mathrm{Tr}(\rho\bar Q)\}.
```

The two readings can be made on separate batches. No joint reading of incompatible projections is assumed.

## 2. Exact finite optimum with equal marginals

The one-site operator $H=(P+Q)/2$ has a basis with the following scores.

| Eigenvalue | Multiplicity |
|---|---:|
| $h_+=(1+c)/2$ | $n$ |
| $h_-=(1-c)/2$ | $n$ |
| $0$ | $d-2n$ |

Merge equal levels. Each basis vector can give **both** observers its own score. For $`0<c<1`$ choose paired unit vectors $p_j$ in the first space and $q_j=Qp_j/c$ in the second. Normalize their sums and differences. For $c=0$ use sums and differences of arbitrarily paired orthonormal bases. For $c=1$ use the common range and its complement.

List all $D$ product strings in this basis. Their scores $x$ are the averages of their $N$ letters. For example a count triple $(u,v,w)$ with sum $N$ contributes

$$
x=\frac{u h_++v h_-}{N},\qquad
\frac{N!}{u!v!w!}n^{u+v}(d-2n)^w
$$

strings, taking $0^0=1$. Let $m_x$ be the total at each distinct score. Repeat **each string $K$ times**, sort the resulting scores $x_1\ge\cdots\ge x_{DK}$, and take

$$
\boxed{M_N(K)=D^{-1}\sum_{j=1}^{D} x_j.}
$$

The initial joint density is a rank-$`D`$ projector divided by $D$. A unitary can send its range to any other $D$-dimensional subspace. The smaller coverage is bounded above by the mean of the two, whose operator is $\bar H\otimes I_K$. In its eigenbasis a projector has diagonal between zero and one summing to $D$. Filling the largest scores first is optimal, as in [the finite filling lemma](Fill.lean). Choosing product strings and register labels attains the bound since the two coverages then agree.

**All one-site density matrices can also agree exactly.** Within each score, collect each string and its cyclic shifts into an orbit, separately for each register label. At a tie select whole orbits until the last, and fill any remainder with orthonormal Fourier modes of that orbit. A mode is a cyclic-shift eigenvector and therefore has identical marginals. These marginals are diagonal because distinct strings of the same type differ at two or more positions. Its score for either observer is unchanged. This works even when $D$ is not divisible by $K$ or $N$.

**Inverse formula.** For $`n/d<t\le h_+`$ the smallest register is

```math
K_{\rm mean}(N,t)=
\left\lceil\max_{z<t}\frac{D(t-z)}{\sum_{x>z}m_x(x-z)}\right\rceil ,
```

where $z$ ranges over the distinct scores. Indeed $`z+(K/D)\sum_x m_x(x-z)_+`$ bounds the optimum above and attains it at the last occupied score. For $t\le n/d$ one level suffices. Above $h_+$ the target is impossible.

## 3. A spectral threshold and the asymptotic cost

Let $X$ be a score drawn from the $d$ one-site letters uniformly, and let $S_N$ be the sum of $N$ independent such draws. This distribution counts modes of the input. It does not prescribe independent outputs. The largest probability of a spectral reading $\bar H\ge t$ is exactly

```math
\min\{1,K\,\Pr(S_N\ge Nt)\}.
```

This follows by filling the threshold subspace of the joint system first. It is a separate measurement from either coverage test. Even a good mean need not give a high probability of clearing the threshold. The minimum register to eliminate **spectral** failure is $K_{\rm all}=\lceil1/\Pr(S_N\ge Nt)\rceil$.

Define

```math
\Lambda(s)=\log\frac{n e^{s h_+}+n e^{s h_-}+d-2n}{d},
\qquad I(t)=\sup_{s\ge0}\{st-\Lambda(s)\}.
```

For each fixed interior target $`n/d<t<h_+`$, the positive solution of $\Lambda'(s)=t$ gives the supremum. Both costs obey

$$
\boxed{\log K_{\rm mean}=NI(t)+\tfrac12\log N+O(1),\qquad
\log K_{\rm all}=NI(t)+\tfrac12\log N+O(1).}
$$

At the endpoint $t=h_+$, let $g=n$ if $c>0$ and $g=2n$ if $c=0$. Both finite costs are exactly $\lceil(d/g)^N\rceil$. The rate is $I(h_+)=\log(d/g)$ and the logarithmic correction disappears. If the spectrum is constant, the baseline is already the maximum.

### Why the extra factor is a square root

Tilt the counting distribution by multiplying the probability of each letter by $\exp(sX-\Lambda(s))$. Under this new law $Z=S_N-Nt$ has mean zero. Going back to the original counting measure introduces the factor $\exp(-NI(t)-sZ)$.

Two elementary bounds suffice under the tilted law. Every interval of length one has probability $O(N^{-1/2})$ for $Z$. Also, for some constant $L>0$, $\Pr(0\le Z\le L)$ is at least a positive constant times $N^{-1/2}$. To see both, select two different levels of positive probability with spacing $L$. Reveal which sites are in that pair and reveal all values outside it. The remaining variable is a shifted binomial with step $L$ and a fixed success probability strictly between zero and one.

Except on an event of probability $O(1/N)$, the number of unrevealed sites exceeds a fixed positive fraction of $N$ by Chebyshev's inequality. The maximum binomial mass is then $O(N^{-1/2})$, and each mass within any fixed multiple of $\sqrt N$ counts of its mean is bounded below by a positive constant times $N^{-1/2}$. These estimates follow directly from Stirling's formula. The conditional mean of $Z$ has variance at most $\mathrm{Var}(Z)=O(N)$, so with probability bounded below it lies within $C\sqrt N$ of zero for a sufficiently large constant $C$, with the same lower bound on unrevealed sites. A binomial point in $[0,L]$ is then within that central range. This proves the two bounds without assuming commensurate scores.

The second bound gives $\Pr(S_N\ge Nt)\ge C_1 e^{-NI(t)}/\sqrt N$ under the original law, proving the upper bound for $K_{\rm all}$. For the lower bound even on the mean, let $q$ be the diagonal distribution on output strings. Each mass is at most $K/D$ by the projector bound. Meeting the target implies

```math
1\le \mathbb E_q(1+Z)_+
\le K e^{-NI(t)}\mathbb E_{\rm tilt}\big[e^{-sZ}(1+Z)_+\big].
```

Partition $[-1,\infty)$ into unit intervals. The first bound and the convergent exponential sum give an expectation $O(N^{-1/2})$. Since $K_{\rm mean}\le K_{\rm all}$ this proves both estimates.

## 4. Three kinds of reliability

**Operational counts.** A spectral threshold does not guarantee that every trial of either observer succeeds. There is nevertheless a useful frequency guarantee. Use $K_{\rm all}$ and the orbit construction. Except for at most one partial orbit, the selected modes of each orbit form its full projector, a diagonal mixture of product strings. The partial orbit has total weight at most $N/D$. Conditional on a full-orbit string, separate tests of $P$ at each site are independent binary trials with average success probability at least $t$. Their frequency has variance at most $1/(4N)$. Thus the probability of a frequency below $t-\varepsilon$ is at most

$$
\frac{1}{4N\varepsilon^2}+\frac{N}{D}.
$$

The same holds for $Q$ on a fresh batch. This guarantee uses a chosen construction. Mean coverage alone gives no such concentration. A mixture of all-high and all-low strings, for instance, can leave the entire batch on the low side with constant probability.

**Exact independent outputs.** The [single-source packing result](Blank.md) applied to $\sigma^{\otimes N}$ gives a cost per site tending to $\log(d\lambda_{\max}(\sigma))$. For the best common state meeting $t$ replace $\lambda_{\max}$ by

```math
\lambda_\ast(t)=
\begin{cases}
t/n & t\le1/2,\\
(t-h_-)/(nc)& t>1/2 .
\end{cases}
```

The second case requires $c>0$. This independent rate strictly exceeds $I(t)$ at every interior target. Indeed for the optimal one-site probabilities $q$ in the score basis,

$$
I(t)\le\sum_j q_j\log(d q_j)\le\log(d\max_j q_j).
$$

The first inequality follows from nonnegative relative entropy to the tilt, with equality only for that tilt. The second is equality only for uniform nonzero weights. An interior tilt is positive and nonuniform.

**Approximating an independent output.** Vanishing trace distance to the fixed product of tilted one-site states costs just $I(t)$ per site, even while meeting the average target exactly. To see this, condition the tilted product law on $|Z|\le N^{3/4}$. The excluded mass is $O(N^{-1/2})$ by the variance bound. The conditional mean of $Z$ is $O(N^{1/4})$ by Cauchy–Schwarz applied to the discarded tail. Mix in a conditional tilted law on a width-$`L`$ interval around $+\sqrt N$ or $-\sqrt N$ on the opposite side, so the final mean of $Z$ is zero. The same central binomial argument as above gives this interval mass at least a constant times $N^{-1/2}$. A mixing weight $O(N^{-1/4})$ suffices.

The resulting diagonal state is permutation invariant and converges in trace distance to the tilted product. Each string probability is at most $D^{-1}\exp(NI(t)+o(N))$ by the tilt formula and the conditioning factors. The [packing construction](Blank.md) realizes it within one register level of the ceiling of $D$ times its largest probability. The lower bound already follows from the mean requirement. This existence argument does not use a free classical randomizer.

## 5. Worked example

Take $n=2,d=4,c=3/5$ and $t=13/20$. High and low scores are $4/5$ and $1/5$. The tilt puts total probability $3/4$ on the high band. The mean rate in bits is $(3/4)\log_2(3/2)-1/4$. Exact independence costs $\log_2(3/2)$.

With two systems and $K=2$, choose both available labels for each high-high string and one for each high-low or low-high string. The two marginals agree, giving each observer coverage $13/20$. Testing $P$ on both sites succeeds twice with probability $2/5$, different from the independent $(13/20)^2=169/400$. Spectral failure has probability one half. Eliminating it takes four levels. Exact independence needs at least three.

The [script](batch.py) uses exact integer multiplicities and rational comparisons for 288 finite cases, including spectral ties, and checks identical site marginals by an independent enumeration of cyclic orbits. It computes the example out to 256 sites. Only the printed logarithms are rounded. The asymptotic estimates and the orbit argument are paper proofs.
