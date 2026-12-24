# What can a memory test certify when the source states are unknown?

[R91 overview](../README.md) · [Private challenge](../Inside/README.md) · [Scoring script](check.py) · [Synthetic example](results.txt)

**The input dimension can replace prior knowledge of the two bases.** On a system of dimension at most 17, exact answers to both sets of 17 labels and uniform answers when one set is read in the other setting force a reversible quantum channel. The prepared states may initially be unspecified, even mixed. The argument finds two orthonormal bases from the behavior of the apparatus.

The dimension assumption matters. With input dimension **33**, a channel that measures once and stores only a classical pair can reproduce the perfect statistics in both directions. That dimension is the smallest possible for this kind of simulation, even if only one crossed direction is checked. A separate robust bound below still rules out that simulation through dimension 32 in a finite design example.

## 1. Who knows which label?

For each preparation choice $b=Z,X$, the source supplies a density matrix $\rho_{bi}$ for label $i=1,\ldots,d$. Each label has the same weight. The names $Z,X$ are instructions to the source and detector. They do not assume that either set is orthogonal, that their overlap is known or that a particular energy or phase basis was prepared.

One fixed channel $\mathcal N$ receives only this input. After handoff, one of two fixed $d$-outcome measurements $M_{bj}$ is selected on the output. The decoder can learn the **requested measurement**, never the source label or an extra preparation flag. The three tables $Z\to Z$, $X\to X$ and $Z\to X$ must use the same states, channel and measurement for each repeated instruction. Use private randomized ordering. Include every trial. Map any missing or ambiguous response to a label by a prespecified rule, or treat it as an error for the same-setting upper bounds while using the same preassigned outcome in the crossed table.

Count the full input including all relevant modes. No side information, retained source register, entanglement shared in advance with the decoder or shared random setting may let the channel and detector adapt to a particular hidden preparation outside this model. The repeated-trial calculation additionally assumes stable independent trials. A source and detector that change their joint behavior between tables need not obey the bounds.

Define the effective input measurements $E_{bj}=\mathcal N^\dagger(M_{bj})$ and write

$$
e_{bi}=1-\mathrm{Tr}(E_{bi}\rho_{bi}),\quad
e_b=\frac1d\sum_i e_{bi},\quad
C_{ij}=\mathrm{Tr}(E_{Xj}\rho_{Zi}),\quad
t=\max_i\mathrm{TV}(C_i,\mathbf u),
$$

where $\mathbf u$ is the uniform distribution on $d$ outcomes and $\mathrm{TV}$ is half the $\ell_1$ distance. The desired guarantee is the existence of one quantum recovery $\mathcal R$ with small normalized diamond error $`\frac12\|\mathcal R\mathcal N-\mathrm{id}\|_\diamond`$. It applies to arbitrary inputs, including those entangled with another register. It does not supply a laboratory recipe for implementing an unknown decoder.

## 2. Recovering orthonormal bases from nearly correct labels

Assume input dimension $D\le d$ and $s_b:=d e_b<1$ for both settings. Suppress $b$ temporarily. Choose a unit top eigenvector $v_i$ of each $E_i$, with eigenvalue $\lambda_i$. Form $L$ with columns $\sqrt{\lambda_i}v_i$. Then

$$
LL^\dagger\le\sum_i E_i=I,\qquad
\sum_i(1-\lambda_i)\le\sum_i e_i=s .
$$

In particular $D\ge\sum_i\lambda_i\ge d-s>d-1$, so $D=d$. The positive matrix $I-L^\dagger L$ has trace at most $s$. Thus in $L=US$, $U$ is unitary, $S=\sqrt{L^\dagger L}$ and

```math
\sqrt{1-s}\,I\le S\le I,\qquad r:=1-\sqrt{1-s}.
```

The ideal basis vectors are $U|i\rangle$ with projectors $P_i$. Three estimates control how much the replacement costs.

**Ideal error.** The original detector succeeds on $P_i$ with probability at least $S_{ii}^2$. Since $I-S=(I-S^2)(I+S)^{-1}$ and these factors commute, $\mathrm{Tr}(I-S)\le s/(1+\sqrt{1-s})=r$. Averaging the squares gives

```math
e'_b:=1-\frac1d\sum_i\mathrm{Tr}(E_{bi}P_{bi})
\le g_b:=\frac{2r_b-r_b^2/d}{d}
=e_b+\frac{(1-1/d)r_b^2}{d}.
```

Thus the additional cost is second order in small error at fixed dimension.

**Measurement error.** For every subset $A$ of answers, $`\|E_A-P_A\|_{\rm op}\le s`$, where a subscript denotes the sum over that subset. In $U$ coordinates the effect dominates $S\Pi_A S$ for the coordinate projector $\Pi_A$. On a unit vector $x$ write $`a=\|\Pi_A x\|`$. The expectation of $P_A-E_A$ is at most $`a^2-(a-r)_+^2\le2r-r^2=s`$ since $`\|I-S\|\le r`$. Apply the same argument to the complement for the other sign. This directly bounds the output TV distance on every input.

**State error.** In $U$ coordinates let $Y=U^\dagger\sqrt{\rho_i}$ and let $\Pi$ project away from coordinate $i$. The sum of the effects for the other labels dominates $S\Pi S$ there. Hence $`\|\Pi S Y\|_2\le\sqrt{e_i}`$ in Hilbert–Schmidt norm. As $`\|S-(1-r/2)I\|\le r/2`$ and $`\|Y\|_2=1`$,

```math
\frac12\|\rho_i-P_i\|_1
\le\sqrt{1-\mathrm{Tr}(P_i\rho_i)}
=\|\Pi Y\|_2\le f_i:=\frac{\sqrt{e_i}+r/2}{1-r/2}.
```

The first inequality follows by decomposing the mixed state into pure states, applying the two-vector trace distance formula and concavity of the square root. The root mean square of the $f_i$ is bounded by $f_b=(\sqrt{e_b}+r_b/2)/(1-r_b/2)$ by the triangle inequality.

## 3. Measuring whether the two inferred bases are complementary

Let $B_{ij}=\mathrm{Tr}(P_{Zi}P_{Xj})$. It is doubly stochastic. Write $\sigma$ for its second singular value, including multiplicity, and $\Gamma=1-\sigma$. One crossed direction is enough. Changing the prepared state and then the measurement yields

$$
\mathrm{TV}(B_i,C_i)\le f_{Zi}+s_X .
$$

Here are two ways to convert this into a singular-value bound.

* **Row contraction.** Define $\tau(A)=\max_{i,k}\mathrm{TV}(A_i,A_k)$ for a stochastic matrix. It bounds the $\ell_1$ contraction on zero-sum row vectors by splitting such a vector into normalized positive and negative parts. Hence $\tau(AB)\le\tau(A)\tau(B)$. The zero-sum eigenvector of $BB^\top$ for eigenvalue $\sigma^2$ gives $\sigma^2\le\tau(BB^\top)\le\tau(B)$. For two distinct rows $\sqrt{e_{Zi}}+\sqrt{e_{Zk}}\le\sqrt{2s_Z}$. Therefore
  $$
  \sigma\le \sqrt{2t+2s_X+\frac{\sqrt{2s_Z}+r_Z}{1-r_Z/2}}.
  $$
  If the reverse table is also available, separately bounding $\tau(B^\top)$ can improve this result.
* **Frobenius norm.** A zero-sum vector with half $\ell_1$ norm $v$ has squared $\ell_2$ norm at most $2v^2$, by bounding the two signs separately. Let $J$ have entries $1/d$. Since $`\sigma=\|B-J\|_{\rm op}\le\|B-J\|_F`$, the root-mean-square state estimate gives
  $$
  \sigma\le\sqrt{2d}\,(t+f_Z+s_X).
  $$

Use the least of both bounds and one as $\bar\sigma$. A vacuous bound does not demonstrate failure of the channel. At exact success and exact crossed uniformity, the inferred projectors are the prepared states, the effects are those same projectors, and $B=J$.

## 4. The channel conclusion

For $\bar\delta=(g_Z+g_X)/2$ and $\bar\sigma<1$, the two-basis recovery bound yields

```math
\frac12\|\mathcal R\mathcal N-\mathrm{id}\|_\diamond
\le \min\left(1,\frac{d(2\bar\delta-\bar\delta^2)}{1-\bar\sigma}\right).
```

For completeness the argument for orthonormal inputs is included here. On the support of $Q=\mathcal N(I)$ use the recovery $\mathcal R(Y)=\mathcal N^\dagger(Q^{-1/2}YQ^{-1/2})$, completed trace-preservingly off that support. The recovered channel $\mathcal T=\mathcal R\mathcal N$ is trace preserving, unital and self-adjoint in Hilbert–Schmidt inner product.

For one inferred basis write $A_i=\mathcal N(P_i)$. Cauchy–Schwarz on the lists $Q^{-1/4}A_i Q^{-1/4}$ and $Q^{1/4}M_i Q^{1/4}$ gives

```math
d^2(1-e'_b)^2\le
\Big(\sum_i\mathrm{Tr}\, P_i\mathcal T(P_i)\Big)
\Big(\sum_i\mathrm{Tr}\, M_i Q^{1/2}M_i Q^{1/2}\Big).
```

The second factor is at most $d$ by $M_i\le I$ and $\sum_i M_i=I$. For a Kraus list $K_a$ of $\mathcal T$ this means $`\sum_a\|(I-\mathcal D_b)K_a\|_2^2\le d(2e'_b-(e'_b)^2)`$, where $\mathcal D_b$ is the Hilbert–Schmidt projector onto the diagonal matrices of basis $b$. Indeed the squared norm of the diagonal part sums to the first factor.

On the traceless space the overlap norm between the two diagonal subspaces is $\sigma$, by their cross Gram matrix $B$ restricted to zero-sum coefficients. The map adding one vector from each traceless diagonal space has squared norm at most $1+\sigma$ by Cauchy–Schwarz. Its product with its adjoint is the sum of the two projections there. Thus the sum of the squared distances of $K$ to the two diagonal spaces is at least $`(1-\sigma)\|K-\mathrm{Tr}(K)I/d\|_2^2`$.

Finally a self-adjoint channel has a Hermitian Kraus list. Average a Kraus list with its adjoint list and take the Hermitian real and imaginary parts. For these Hermitian $K_a$,

$$
\mathrm{id}-\mathcal T=\tfrac12\sum_a [K_a,[K_a,\cdot]] .
$$

The diamond norm of a single commutator is at most the eigenvalue range by subtracting the midpoint and using the trace-norm product inequality, also on any extension. The squared range is at most twice the squared Hilbert–Schmidt norm after centering by the trace. Combining the two basis estimates and concavity of $2e-e^2$ proves the claim. In particular zero errors with a positive gap certify exact correction on the entire input space.

## 5. A sharp dimension loophole

**A classical simulation.** In a classical register of size $d^2$, store a pair $(i,j)$. For a $Z$ challenge set its first coordinate to the label and choose the second uniformly. For an $X$ challenge reverse the roles. Reading the requested coordinate gives perfect answers on both matched settings and uniform answers on both crossed settings. Dephasing the register completely does no harm to these statistics.

**Even dimension $2d-1$ suffices with quantum preparations and purely classical storage.** In the coordinate space of pairs, prepare the normalized row and column vectors

$$
|r_i\rangle=\frac1{\sqrt d}\sum_j |i,j\rangle,\qquad
|c_j\rangle=\frac1{\sqrt d}\sum_i |i,j\rangle.
$$

Use only their linear span as the input space. Each family is orthonormal, and the two spans intersect in the line of constant arrays. The input therefore has dimension $2d-1$. Embed it into the coordinate space, measure the pair once and store the classical answer. Equivalently compress the coordinate projectors to the input subspace to obtain a joint POVM. This reproduces both crossed tables. The channel breaks entanglement, so no decoder can recover an arbitrary state entangled with a second system. The number of classical output values can exceed the dimension of the input.

**Why this dimension is necessary.** The following stronger claim only needs a joint POVM $G_{ij}$ for the two effective measurements, meaning that its two marginals are $E_{Zi}$ and $E_{Xj}$. In particular any channel that measures and prepares a new state has such a joint measurement. Conditional on the intermediate classical result, sample both detector responses independently and retain the pair of answers.

Suppose both matched errors vanish and some crossed column $j$ is positive in every row. Choose a unit vector $z_i$ in the support of each $\rho_{Zi}$ with positive probability on $E_{Xj}$. Such vectors exist by positivity of $C_{ij}$. On that support $E_{Zi}$ acts as identity and all other $Z$ effects vanish. Hence the $z_i$ are orthogonal and $E_{Xj}$ has strictly positive quadratic form on their span. Indeed on $\sum_i a_i z_i$ the form equals $\sum_i |a_i|^2\langle z_i|G_{ij}|z_i\rangle$ since each $G_{ij}$ annihilates the other rows. In contrast, choosing a unit vector from each of the $d-1$ supports of $\rho_{Xk}$ with $k\ne j$ gives orthogonal vectors in the kernel of $E_{Xj}$. The two spans intersect only at zero. Their dimensions add to $2d-1$.

This threshold counts input dimension for a joint measurement simulation. It does not certify recovery for all dimensions below $2d-1$. For example, even one additional unused input level could lose all coherence with the tested subspace while leaving every tested probability unchanged.

### Robust exclusion of joint measurements

The argument survives errors without assuming $D\le d$. Define

$$
x=d e_X,\qquad \gamma=1/d-t-(4d+1)d e_Z.
$$

If $0\le x<1$, $\gamma>0$, and
$$
\sqrt\gamma\big(\sqrt{1-x}-\sqrt x\big)>3\sqrt x,
$$
then compatibility still requires $D\ge2d-1$.

To prove it, assume a joint measurement and use its isometry $Wv=\bigoplus_{i,j}\sqrt{G_{ij}}v$. The output is arranged in orthogonal rows and columns. Fix any column $j$. For each $i$ choose a unit vector $z_i$ whose expectation of $G_{ij}-4d(I-E_{Zi})$ is at least $\gamma$. Such a vector exists since the state $\rho_{Zi}$ has expectation at least $C_{ij}-(4d+1)e_{Zi}\ge\gamma$. Write $g_i$ for its probability at cell $(i,j)$. Then $g_i\ge\gamma$, and the norm squared outside row $i$ is at most $g_i/(4d)$.

For $v=\sum_i a_iWz_i$, the norm of its column-$`j`$ part is at least $`\frac12\sqrt\gamma\|a\|_2`$. The intended cells have combined norm $(\sum_i |a_i|^2 g_i)^{1/2}$ and the sum of all outside-row components has norm at most half this by Cauchy–Schwarz. The same decomposition by entire rows gives $`\|v\|\le\frac32\|a\|_2`$.

For $k\ne j$ choose $y_k$ with correct $X$ probability at least $1-e_{Xk}$. For $w=\sum_{k\ne j} b_k Wy_k$, the intended columns have combined norm at least $`\sqrt{1-x}\|b\|_2`$. The total outside-column contribution, including all of column $j$, has norm at most $`\sqrt{x}\|b\|_2`$ by Cauchy–Schwarz. Thus $`\|w\|\ge(\sqrt{1-x}-\sqrt{x})\|b\|_2`$. Both lists are independent internally. If $v=w\ne0$, comparison of the ratio of column-$`j`$ norm to full norm forces $\sqrt\gamma/3\le\sqrt x/(\sqrt{1-x}-\sqrt x)$, a contradiction.

## 6. A finite design with an explicit confidence statement

Use $n$ independent trials per source label in each of the three arms, $3dn$ launches in total. The scoring script implements $d=17$. All constants and assignments should be fixed before viewing outcomes.

For one matched arm let $N=dn$, $k$ be its wrong answers, $\hat e=k/N$, and $\ell=8.5/N$. Use the following upper confidence limit, capped at one,

```math
e^+=
\begin{cases}
\ell,& k=0,\\
\hat e+\ell+\sqrt{\ell^2+2\ell\hat e},& k>0 .
\end{cases}
```

The failure probability is at most $e^{-8.5}$ per arm, with the exponential here denoting Euler's function. For independent Bernoulli trials with possibly different means averaging to $p$, the probability of no errors is at most $\exp(-Np)$. Also $\Pr(\hat e\le p-u)\le\exp(-Nu^2/(2p))$ for $0\le u\le p$ by the negative exponential moment bound $\log\mathbb E\exp(-a(K-Np))\le Np(e^{-a}-1+a)\le Npa^2/2$ for $a\ge0$. Inverting the latter gives the positive-count expression. The failure set of counts for fixed $p$ is an initial segment by monotonicity. Use the no-error bound if it contains only zero and the lower-tail bound at its largest count otherwise.

For each crossed row, TV equals the largest probability difference over all subsets of labels. Apply a one-sided Hoeffding bound to each of the at most $2^d$ subset indicators, then take a union over rows. Consequently
$$
t\le \max_i\mathrm{TV}(\widehat C_i,\mathbf u)+\sqrt{13.6/n}
$$
except with probability at most $`d\,2^d\exp(-27.2)`$. The bound follows by centering the Bernoulli log moment generating function, whose second derivative is a tilted variance at most $1/4$, and optimizing the resulting quadratic exponent. Independence between the three bounds is unnecessary. Their combined failure probability is at most $2\exp(-8.5)+17\cdot2^{17}\exp(-27.2)<0.000411$.

### Synthetic illustration

Take $n=34{,}000$, or 1,734,000 scheduled launches. Suppose both matched arms have zero errors and every crossed row is within 0.015 TV of uniform. The script uses synthetic rows with 2,000 counts per label before moving 510 counts between two cells. No observations were collected.

| Quantity | Simultaneous bound, rounded outward |
| --- | ---: |
| Each matched mean error | $\le 1/68{,}000$ |
| Maximum crossed row TV from uniform | $\le 0.035$ |
| Second singular value by contraction | $\le 0.304938$ |
| Second singular value by Frobenius norm | $\le 0.228268$ |
| Inferred basis gap | $\ge 0.771732$ |
| Normalized diamond error of a recovery, if $D\le17$ | $\le 0.000648$ |

Without a 17-dimensional cap, the same hypothetical counts still exclude every joint measurement model with $D\le32$ by Section 5. The two conclusions answer different questions. A trustworthy dimension bound and fixed causal interface remain physical assumptions.

Run `python -B check.py` for the [synthetic replay](results.txt). For the same design at another sample size use `python -B check.py --counts counts.json`. The JSON file must contain a positive integer `n`, the total matched error counts `z_miss` and `x_miss` out of $17n$ each, and `zx`, a list of 17 rows of 17 nonnegative integer counts each summing to $n$. Integer square roots and rational arithmetic round the bounds outward. Scoring counts cannot verify isolation, dimension, timing, independence or trial accounting. These analytical results have no Lean verification in this folder.
