# What a moving majority can certify

[Guide](README.md) · [Calculation](majority.py) · [Synthetic checks](majority.txt)

Every comparison system can move. Suppose the observer sees which systems changed *relative to each other* and can also test imperfect signs of motion on individual systems. When can the observer estimate what would happen alongside a protected reference?

There are two answers. The finite bound permits arbitrary correlated motion. A sharper limit uses the stronger assumption that the apparatus has consistent exchangeable extensions to arbitrarily many slots. It applies to a specified set of retained observations. Other controls can reveal more.

## 1. Two settings

Use $n$ real two-level slots. Write $X$ for the interchange, $Z=\mathrm{diag}(1,-1)$ and $R=XZ$. One unknown real completely positive trace-preserving map $E$ acts on the slots together. For $R_i$ acting on slot $i$ with identities elsewhere, set
$$
g_i=2^{-n}\mathrm{Tr}(R_i^T E(R_i)),\qquad
p=\frac1n\sum_i\frac{1-g_i}{2}.
$$
The gain $g_i$ is the skew coefficient of the reduced map with the other slots maximally mixed. The average gain is $1-2p$. Permutation symmetry makes this the individual gain.

As in the local R505 note *Can all the comparison systems be moving?*, apply a uniform independent choice from $I,X,Z,R$ on each slot immediately before the call and its inverse afterward. The operation under test is common to both settings, with no side information about the masks. Repeatable reads, joint control, unbiased private choices and an accurate final read are supplied. All outcomes count.

Expand the Kraus matrices in products of these four letters. Different words have orthogonal conjugation signs under the masks, so averaging cancels all cross terms. Each word survives with weight the sum of squares of its expansion coefficients. These weights sum to one by trace preservation. Every $g_i$ is preserved. This is [Pauli averaging](https://arxiv.org/abs/1907.13022). A word represents the averaged channel. It need not be a microscopic error history.

For a word, mark every slot carrying $X$ or $Z$. Let $K$ count marked slots and $J$ count letters $R$. Exactly the marked slots reverse their $R_i$. Thus $p=\mathbb E[K/n]$.

- **Relative readings.** Jointly measure $R_1R_i$ for $2\le i\le n$ before and after the masked call. These are commuting real symmetric signs. Use their common spectral projections. Each change says whether exactly one of slots $1,i$ is marked. If $c$ comparisons changed, then $K$ equals either $c$ or $n-c$. Retain $L=\min(c,n-c)=\min(K,n-K)$. This is the same complement ambiguity as in a repetition code.
- **Local readings.** In separate trials choose $X$ or $Z$ independently and uniformly for each slot, then read that same sign before and after the masked call. Retain the number $H$ of changed local signs. Conditional on the word, $H=J+\mathrm{Bin}(K,1/2)$, since $R$ always flips the local sign and a marked letter flips it on one of the two axes.

These laws allow arbitrary prior states. Each word either preserves or reverses each tested sign, irrespective of which eigenspace the first read selected. The proof requires the prescribed channel across the call.

## 2. A sharp finite correction

Put $m_n=\mathbb E[L/n]$, write $x_+=\max(x,0)$ and let
$$
F_k=\mathbb E\frac{\binom Hk}{\binom nk}
$$
for $1\le k\le n$. This is the chance that all members of a uniformly chosen subset of $k$ distinct slots change their local signs. Use zero for $\binom Hk$ when $`H<k`$.

**For $n=2k-1$ and $k\ge2$,**
$$
\boxed{m_n\le p\le m_n+2^k C_{k-1}F_k},\qquad
C_j=\frac1{j+1}\binom{2j}j.
$$
The constants $C_j$ are the Catalan numbers. The first corrections are $4F_2$ for three slots and $16F_3$ for five. In R505's three-slot notation $m_3$ equals the sum of the three pair change probabilities divided by six, since either zero or two pair signs change.

**Proof.** The missing part is $`\mathbb E[(2K/n-1)_+]`$. Given the word, an all-marked subset flips all its local signs with probability $2^{-k}$. Hence $F_k\ge 2^{-k}\mathbb E[\binom Kk/\binom nk]$. For $K=k+s$ with $s\ge0$, $\binom{k+s}k\ge1+2s$ by Pascal's identity. Consequently

```math
(2K/n-1)_+\le\frac1n\binom Kk=C_{k-1}\frac{\binom Kk}{\binom nk}.
```

Equality throughout occurs for exactly $k$ letters $X$ and identities elsewhere, even with their positions uniformly randomized. The opposite endpoint can give exactly the same two count histograms. Use $k-1$ letters $X$ and make one of the remaining letters an independent fair choice between $I$ and $R$, then randomize positions. Both laws have $L=k-1$ and $H\sim\mathrm{Bin}(k,1/2)$. Yet $p$ ranges from $(k-1)/n$ to $k/n$, filling the full bound by mixing. This proves sharpness even with the two count histograms. These examples need not extend to arbitrarily many slots.

For a differentiable family starting at identity, if $F_k(s)=o(s)$ at short durations, the initial average gain loss is $`2m'_n(0)`$. Thus five slots can tolerate simultaneous double reflections at first order provided triple changes are negligible to first order. A finite observation at one duration alone cannot establish this limit.

**A second bound with bounded trial scores.** Jensen's inequality conditional on the word gives

```math
p-m_n\le \min\{\mathbb E(4H/n-1)_+,\ \mathbb E(4(n-H)/n-1)_+\}.
```

Both $H$ and $n-H$ have conditional mean at least $K/2$. Each correction is at most three per trial. This avoids a rapidly growing prefactor on rare counts. Intersect the bounds with $[0,1]$.

**Using the full count histograms.** For fixed $n$ take variables $w_{jr}\ge0$ for $K=j,J=r$, with $0\le j+r\le n$ and $j,r$ nonnegative integers. Match the observed probabilities by
$$
\Pr(L=l)=\sum_{\min(j,n-j)=l}w_{jr},\qquad
\Pr(H=h)=\sum_{j,r}w_{jr}2^{-j}\binom{j}{h-r}.
$$
Binomial coefficients vanish outside their range. Minimize and maximize $\sum_{j,r}jw_{jr}/n$ under these linear constraints. Both endpoints are attainable in this finite class. Choose a word with $j$ letters $X$, $r$ letters $R$ and remaining identities, then uniformly permute its slots. This realizes any feasible weights and both count histograms. Finite sampling calls for probability intervals in these constraints. An additional demand for infinite consistency can shrink the range.

## 3. Consistency at every size

Now assume there is one permutation-equivariant hierarchy, consistent under deletion of any output slot and the corresponding input slot in the full matrix algebra. Complexify the real channels. Each normalized Choi matrix is a state on input-output pairs. These states form a consistent exchangeable family, so the [process de Finetti theorem](https://arxiv.org/abs/quant-ph/0307198) gives a mixture of tensor powers of complex one-slot channels. Real Kraus matrices for the joint maps do not require real latent channels. A [real-only state version can fail](https://arxiv.org/abs/quant-ph/0104088). After applying independent masks, the latent word letters are conditionally independent and identical. The same conclusion for word probabilities follows by classical de Finetti on the consistent averaged words.

In one latent component set
$$
\theta=\Pr(X\text{ or }Z),\quad d=\Pr(R)+\theta/2,\quad g=1-2\theta,\quad q=\theta(1-\theta)=(1-g^2)/4 .
$$
The letter probabilities are the Pauli weights after averaging. For complex Kraus coefficients the weights use squared moduli, since $R$ differs from the complex Pauli $Y$ by a phase. Conditional on the component, $K$ is binomial with parameter $\theta$, and $H$ is binomial with parameter $d$. In particular $p=\mathbb E\theta$ and $F_k=\mathbb E d^k$. Small **average** $d$ alone cannot exclude rare common jumps.

The majority statistic reads a polynomial in the accessible even moments,
$$
m_{2k-1}=\mathbb E\sum_{j=1}^{k-1} C_{j-1}q^j
\ \longrightarrow\ \mathbb E\min(\theta,1-\theta).
$$
Indeed its conditional mean is a polynomial in $\theta$ of degree at most $2k-1$ invariant under $\theta\mapsto1-\theta$, hence a polynomial in $q$ of degree at most $k-1$. Near zero it equals $\theta+O(\theta^k)$ because a majority requires at least $k$ marks. These conditions fix the first $k-1$ terms of $(1-\sqrt{1-4q})/2$ by the binomial expansion. Convergence also follows by the conditional law of large numbers and boundedness.

If $d\le1/4-\epsilon$ almost surely for $\epsilon>0$, the first bounded correction in section 2 is at most $3e^{-2n\epsilon^2}$ by the binomial tail bound. At $d\le1/4$, monotonicity reduces the worst case to $d=1/4$. The positive part of a centered variable has expectation half its mean absolute deviation, so the correction is at most $\sqrt3/(2\sqrt n)$. These assumptions concern the support of a mixing law. The corrections themselves can be estimated directly without a support promise.

## 4. The exact remaining gap for these settings

Allow the two tests on disjoint groups in the **same** call. Keep the relative change counts and local change counts, discarding choices of axis and the original signs. With arbitrarily many slots this determines the joint distribution of
$$
a=\min(\theta,1-\theta),\qquad d.
$$
For example, using $j$ disjoint pairs and $h$ more local slots, the chance all pair comparisons and all local signs change is $\mathbb E[(2q)^j d^h]$. These moments determine the law on a compact rectangle by polynomial approximation. Equivalently use the limit of $L/n$ and $H/n$ on growing disjoint groups. Conversely all these count distributions depend only on $a,d$, because replacing $\theta$ by $1-\theta$ complements all marks in distribution.

Set $b=2\min(d,1-d)$. Feasibility requires $\theta\le b$, since the probabilities of $R$ and $I$ are $d-\theta/2$ and $1-d-\theta/2$. Thus $a\le b$ almost surely and

```math
\boxed{\mathbb E a\le p\le
\mathbb E\left[a+(1-2a)\mathbf1_{\{1-a\le b\}}\right].}
```

For the lower endpoint take $\theta=a$ everywhere. For the upper endpoint choose $1-a$ whenever feasible and $a$ otherwise. Give each of $X,Z$ probability $\theta/2$ and the other letters the probabilities above. These real Pauli channels and their mixtures of tensor powers realize both endpoints with precisely the same retained observations. Convex mixtures realize the intervening values. This is sharp for the declared count data at a fixed duration. Extra measurements or constraints linking different durations can reduce the ambiguity.

**A sharp adversary even with more readings.** Fix $`1/4<d\le1/2`$ and take $\theta=1-2d$ or $2d$ in the symmetric letter construction. The gains on $X,Z$ are both $1-2d$ in either case. The gains on $R$ are opposite, $\pm(4d-1)$. Every real symmetric input on any number of slots is spanned by words with an even number of $R$ factors. The two tensor-power channels therefore agree on all these inputs. The gap in $p$ is $4d-1$, attaining the first bounded correction as $n$ grows. The channel with negative skew gain need not belong to a continuous real one-slot semigroup.

**Finite approximation to the sharp count limit.** In one call use two disjoint blocks of size $n$, recording $\hat a=L/n$ and $\hat d=H/n$. Put $\hat b=2\min(\hat d,1-\hat d)$ and define

```math
U=\hat a+(1-2\hat a)\mathbf1_{\{1-\hat a\le\hat b+3\epsilon\}} .
```

Conditional binomial concentration gives $|\hat a-a|\le\epsilon$ and $|\hat d-d|\le\epsilon$ except with probability at most $4e^{-2n\epsilon^2}$. On this event a feasible upper branch passes the relaxed test. Hence
$$
\mathbb E\hat a\le p\le\mathbb E U+\epsilon+4e^{-2n\epsilon^2}.
$$
The lower bound uses concavity of the minimum. Taking $\epsilon=n^{-1/3}$ makes both endpoints converge to the displayed sharp limits, including mass exactly on the branch boundary. For a fixed component with $1-a>b$ the relaxed test eventually fails with probability tending to one. For $1-a\le b$ it passes with probability tending to one. Bounded convergence then applies. This argument needs the infinite extension promise.

In independent repetitions of any fixed trial plan, a predeclared family of $M$ estimated means in intervals of lengths $B_i$ has simultaneous errors at most $B_i\sqrt{\log(2M/\alpha)/(2N_i)}$ with probability at least $1-\alpha$, for $N_i$ trials per mean by [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830). In the last display one can use $B_i=1$ for both means. The slots within a call do not count as independent repetitions. Calibration error, shared drift between calls and imperfect control require additional treatment.

All examples in [the calculation](majority.py) are synthetic. No hardware study or priority claim is made.
